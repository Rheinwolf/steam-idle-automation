<!-- The banner is the heading. Safari gets the video, because it plays animated pictures in slow motion; GitHub serves .mov as a video, .mp4 not. All other browsers get the AVIF, and who has switched off animations the still WebP. The alternative text is for search engines and screen readers. -->
<h1 align="center"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="../../../assets/banner.webp">
  <source type="video/quicktime" srcset="../../../assets/banner.mov">
  <img src="../../../assets/banner.avif" alt="Steam Idle Automation. 32 games at once. Zero effort." width="100%">
</picture></h1>

<div align="center">

🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md) · [Bahasa Indonesia](../id/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md) · [Español (Latinoamérica)](../es-419/README.md) · [Português (Portugal)](../pt-PT/README.md) · [Bahasa Melayu](../ms/README.md) · [Čeština](../cs/README.md) · [Magyar](../hu/README.md) · [Română](../ro/README.md) · [Svenska](../sv/README.md) · [Ελληνικά](../el/README.md) · [Български](../bg/README.md) · [Dansk](../da/README.md) · [Suomi](../fi/README.md) · [Norsk bokmål](../nb/README.md) · [Hrvatski](../hr/README.md) · [Slovenčina](../sk/README.md) · [Lietuvių](../lt/README.md) · [Slovenščina](../sl/README.md) · [Latviešu](../lv/README.md) · **Eesti** · [Gaeilge](../ga/README.md)

</div>

## Koguge mänguaega mängimata

See programm kogub teie Steami mängudele mänguaega, **kuni 32 mängule korraga ja ühtegi neist käivitamata**. Te klõpsate Käivita, lähete kohvi järele ja teie teek töötab end ise läbi.

Sellele lisanduvad saavutused, tasuta mängud, kogumiskaardid, statistika ja rakendus teie telefoni. Kõik see elab korralikus aknas: ei mingit terminali, konfiguratsioonifaile ega informaatikadiplomit.

**[⬇️ Laadi alla](#allalaadimine)** · **[🚀 Esimesed sammud](https://github.com/Rheinwolf/steam-idle-automation/wiki/et-Getting-Started)** · **[📖 Viki](https://github.com/Rheinwolf/steam-idle-automation/wiki/et-Home)** · **[💬 Discord](https://discord.gg/tMVYPW7TgJ)**

> [!IMPORTANT]
> **Palun lugege see enne alustamist üks kord läbi**
>
> **Kes selle ehitas.** Kogu koodi kirjutab AI (Claude), ükski rida pole minu oma. Ideed, funktsioonid, kujundus ja testimine tulevad minult. Ma ei oska programmeerida ja naudin seda ikkagi tohutult. Ütlen seda avalikult, et saaksite ise otsustada, kas programmi usaldate. Kogu lähtekood on siin ja igaüks võib seda kontrollida.
>
> **Miks see olemas on.** Paljud sarnased tööriistad koosnevad peamiselt tekstist, terminalist ja konfiguratsioonifailidest. Mina tahtsin kasutajaliidest, millest igaüks kohe aru saab, koos kaugjuhtimisega telefonist ja kõige muuga, mis asja juurde kuulub.
>
> **Mida Steam sellest arvab.** Mitte midagi head. [Steami tellijalepingu](https://store.steampowered.com/subscriber_agreement/) punkt 4 keelab automaatsed programmid ja toob näiteks võltsitud mänguaja. Seega võib Valve kontot piirata või selle sulgeda, ka hoiatamata. Ka üksikutel mängudel võivad olla oma reeglid. Kasutage programmi ainult **oma** kontoga ja **mitte kunagi mängudega, millel on pettusevastane kaitse**: seal võib see lõppeda keelustamisega. Saavutuste avamine on vaikimisi välja lülitatud.
>
> **Vastutus ja litsents.** Kasutate programmi omal vastutusel, garantiid pole. Lähtekood on [MIT-litsentsi](../../../LICENSE) all: tohite seda kasutada, muuta ja jagada, kuni litsentsi tekst sellega kaasas käib. Valmis arvutiprogramm on selles oleva aknateegi tõttu GPLv3 all. See projekt pole seotud Valve Corporationiga. Steam ja Steami logo on Valve Corporationi kaubamärgid.
>
> **Abi on väga teretulnud.** Kuna ma ei oska programmeerida, loeb iga vihje topelt: viga, idee või kohmakas lause, sest ka tõlked kirjutab AI. Kõik võimalused leiate jaotisest [Kogukond](#kogukond).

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

## Allalaadimine

| Teie seade | See fail [väljalaskelehelt](https://github.com/Rheinwolf/steam-idle-automation/releases/latest) |
|---|---|
| **Windows** 10 · 11 | `…-Windows-Setup.exe` |
| **Mac** (Apple Silicon) | `…-macOS-Setup.dmg` |
| **Linux** · Steam Deck | `…-Linux-Setup.run` |
| **Android** | `…-Android.apk` |
| **iPhone · iPad** | `…-iOS-unsigned.ipa` |

Siis käivitage Steam, avage programm ja klõpsake **Test (2 min)**. Kui Steam näitab käivat mängu, on kõik korras ja ülejäänu teeb **▶ Käivita**. Programm ei küsi kunagi teie Steami parooli.

📖 [Installimine](https://github.com/Rheinwolf/steam-idle-automation/wiki/et-Installation)

# Mida see oskab

<sub>Mängud, nimed ja arvud kõigil piltidel on välja mõeldud.</sub>

## ⏱ Mänguaeg

Teie määrate sihi, programm töötab loendi läbi: kindel arv tunde, mängu tavaline läbimisaeg või kuni see on oma hinna välja teeninud. Kui käivitate ise mängu, annab see ruumi.

<img src="../../screenshots/et/playtime.webp" alt="Mänguaeg" width="100%">

📖 [Mänguaeg](https://github.com/Rheinwolf/steam-idle-automation/wiki/et-Playtime)

## 🏆 Saavutused

Vaadake, mis igast mängust veel puudu on, ja avage see, kui soovite. Tempo ja järjekorra otsustate teie, soovi korral sama rahulikult nagu päris mängijad, mitte kõik ühe sekundiga.

<img src="../../screenshots/et/achievements.webp" alt="Saavutused" width="100%">

📖 [Saavutused](https://github.com/Rheinwolf/steam-idle-automation/wiki/et-Achievements)

## 🎁 Tasuta mängud ja kogumiskaardid

Leiab tasuta Steami paketid ja lunastab need taustal, Steami piirangu sees. Annab teada tasuta mängudest Epicus, GOG-is ja Prime’is ning kogub soovi korral muu seas kogumiskaarte.

<img src="../../screenshots/et/free-packages.webp" alt="Tasuta mängud ja kogumiskaardid" width="100%">

📖 [Tasuta paketid](https://github.com/Rheinwolf/steam-idle-automation/wiki/et-Free-Packages)

## 📚 Häbihunnik

Kõik, mille ostsite ja mida kunagi ei puudutanud, koos ajaga, mis kuluks läbimängimiseks. Loevad ainult päris tunnid, idlemine arvatakse maha. Iseennast petta oleks niikuinii rumal.

<img src="../../screenshots/et/library.webp" alt="Häbihunnik" width="100%">

## 🎲 Mänguõhtu

Märkige, kes täna õhtul mängib, ja näete, millised mängud teil kõigil on, kellel mis puudub ja mis see maksab. Kui te kokkuleppele ei jõua, heidab programm liisku.

<img src="../../screenshots/et/friends.webp" alt="Mänguõhtu" width="100%">

## 📊 Statistika

Teie kogu mänguaeg, teie koht ja päev, mil jõuate järgmise verstapostini. Siit avate ka aasta ülevaate, mängupäeviku, puuduvad DLC-d ja üle tosina muu tööriista.

<img src="../../screenshots/et/statistics.webp" alt="Statistika" width="100%">

📖 [Lisatööriistad](https://github.com/Rheinwolf/steam-idle-automation/wiki/et-Extra-Tools)

## 📱 Androidi rakendus

Vaadake ja juhtige kõike diivanilt, kodus ja teel olles, krüptitult ja kontota. Vidina, teavituste ja aasta ülevaatega; oskab end ise värskendada.

<img src="../../screenshots/et/android.webp" alt="Androidi rakendus" width="100%">

📖 [Kaugjuhtimine telefonist](https://github.com/Rheinwolf/steam-idle-automation/wiki/et-Phone-Remote)

## 🍏 iPhone, iPad ja Mac

**iPhone ja iPad:** oma rakendus Apple’i klaasilmes, kõigega, mida näitab Androidi rakendus, lisaks Siri ja reaalajas tegevused. App Store’is seda pole. Installite selle programmiga [Sideloadly](https://sideloadly.io/) ja oma tasuta Apple ID-ga; Apple laseb sel siis käia 7 päeva korraga ja Sideloadly pikendab seda arvutist. Vidinad ja päris tõuketeated jäävad tasuta Apple ID-ga enamasti välja.

<img src="../../screenshots/et/iphone.webp" alt="iPhone, iPad ja Mac" width="100%">

**Mac:** sama programm mis Windowsis, Apple Siliconiga Macidele. Esimeseks käivitamiseks tehke sellel üks kord paremklõps ja valige **Open**, sest Apple ei tunne rakendust. Macis ei avalda Steam, millist mängu te ise mängite, seega puuduvad seal funktsioonid, mis seda ootavad.

## 🧭 Brauserilaiendus

Näitab otse Steami lehtedel, kui kaugel mäng on, mis see väärt on ja kas see käib. Käivitada ja peatada saate samuti sealt.

<img src="../../screenshots/et/browser.webp" alt="Brauserilaiendus" width="100%">

## 🤖 AI-abilised

Küsige Claude’ilt, ChatGPT-lt või teistelt: „Kui kaugel mu teek on?“ Lugeda tohivad need alles siis, kui selle sisse lülitate, ja juhtida alles pärast teist jah-sõna.

<img src="../../screenshots/et/assistants.webp" alt="AI-abilised" width="100%">

📖 [AI-abilised (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/et-AI-Assistants) · [Käsurida ja serverirežiim](https://github.com/Rheinwolf/steam-idle-automation/wiki/et-Command-Line-and-Server)

## 🎨 Välimus

Kümme kujundust või oma värvid, üle 1800 fondi, 41 keelt ja 3 murret. Kaasa arvatud alamsaksa, sest miks ka mitte.

<img src="../../screenshots/et/designs.webp" alt="Välimus" width="100%">

## 🔑 Kas mul on API võtit vaja?

Ei. Ilma võtmeta loeb programm teie teeki otse Steamist. [Tasuta võtmega](https://steamcommunity.com/dev/apikey) teab see ka teie teiste seadmete tunde, kui teie mängude üksikasjad on avalikud.

📖 [API võtmega või ilma?](https://github.com/Rheinwolf/steam-idle-automation/wiki/et-Getting-Started#api-võtmega-või-ilma) · [Andmed ja privaatsus](https://github.com/Rheinwolf/steam-idle-automation/wiki/et-Data-and-Privacy)

# Kuidas kõik algas

Esimene versioon oli täpselt üks tekstirida. See oli 13. detsembril 2026.

**0.0.6 · Esimene päris aken** · 13. detsember 2026

<img src="../../history/v0.0.6.webp" alt="Esimene päris aken" width="100%">

**0.6.5 · Telefonirakendus** · 19. detsember 2026

<img src="../../history/v0.6.5.webp" alt="Telefonirakendus" width="100%">

**1.5.8 · Uus aken** · 22. detsember 2026

<img src="../../history/v1.5.8.webp" alt="Uus aken" width="100%">

**3.6.8 · Liitub Discordi server** · 31. detsember 2026

<img src="../../history/v3.6.8.webp" alt="Liitub Discordi server" width="100%">

**📜 [Kogu lugu kõigi suurte värskenduste ja piltidega](HISTORY.md)** · [Teekaart](ROADMAP.md) · [Muudatuste logi](CHANGELOG.md)

# Kogukond

**[💬 Liituge Discordi serveriga](https://discord.gg/tMVYPW7TgJ)**: foorumid küsimustele, vigadele ja soovidele, lisaks iga värskendus teie keeles.

| 🐞 [Teata veast](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) | 💡 [Paku välja idee](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) | 🌍 [Paranda tõlget](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) |
|---|---|---|
| 🗨️ [Alusta arutelu](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general) | ❓ [KKK ja tõrkeotsing](https://github.com/Rheinwolf/steam-idle-automation/wiki/et-FAQ) | 🆘 [Abi ja kontakt](SUPPORT.md) |

Kehtib [käitumisjuhend](CODE_OF_CONDUCT.md). Lühidalt: olge kenad.

# Arendajatele

| 🛠️ [Kaasaaitamine](CONTRIBUTING.md) | 📘 [Arendaja juhend](https://github.com/Rheinwolf/steam-idle-automation/wiki/et-Developer-Guide) | 🔌 [Kaugjuhtimise API](../../REMOTE_API.md) |
|---|---|---|
| 🧭 [Brauseri API](../../BROWSER_API.md) | 🤖 [MCP](../../MCP.md) | 🔒 [Turvapoliitika](SECURITY.md) |
| ✍️ [Koodi allkirjastamise põhimõtted](CODE_SIGNING.md) | ♿ [Ligipääsetavus](ACCESSIBILITY.md) | 📖 [Viki](https://github.com/Rheinwolf/steam-idle-automation/wiki/et-Home) |

# Litsents

[MIT](../../../LICENSE) – selle lehe tõlked on mugavuse pärast; määrav on ingliskeelne versioon.

Pakitud Pythoni programm sisaldab ka PySide6 (LGPLv3) ja PySide6-Fluent-Widgetsi (GPLv3) ning antakse seetõttu edasi GPLv3 tingimustel. Selle hoidla lähtekood jääb MIT-litsentsi alla. QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).
