<!-- The banner is the heading. Safari gets the video, because it plays animated pictures in slow motion; GitHub serves .mov as a video, .mp4 not. All other browsers get the AVIF, and who has switched off animations the still WebP. The alternative text is for search engines and screen readers. -->
<h1 align="center"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="../../../assets/banner.webp">
  <source type="video/quicktime" srcset="../../../assets/banner.mov">
  <img src="../../../assets/banner.avif" alt="Steam Idle Automation. 32 spill samtidig. Null innsats." width="100%">
</picture></h1>

<div align="center">

🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md) · [Bahasa Indonesia](../id/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md) · [Español (Latinoamérica)](../es-419/README.md) · [Português (Portugal)](../pt-PT/README.md) · [Bahasa Melayu](../ms/README.md) · [Čeština](../cs/README.md) · [Magyar](../hu/README.md) · [Română](../ro/README.md) · [Svenska](../sv/README.md) · [Ελληνικά](../el/README.md) · [Български](../bg/README.md) · [Dansk](../da/README.md) · [Suomi](../fi/README.md) · **Norsk bokmål** · [Hrvatski](../hr/README.md) · [Slovenčina](../sk/README.md) · [Lietuvių](../lt/README.md) · [Slovenščina](../sl/README.md) · [Latviešu](../lv/README.md) · [Eesti](../et/README.md) · [Gaeilge](../ga/README.md)

</div>

## Samle spilletid uten å spille

Dette programmet samler spilletid for Steam-spillene dine, **opptil 32 på én gang og uten å starte et eneste av dem**. Du klikker på Start, henter en kaffe, og biblioteket arbeider seg gjennom seg selv.

I tillegg kommer prestasjoner, gratisspill, samlekort, statistikk og en app til telefonen. Alt bor i et ordentlig vindu: ingen terminal, ingen konfigurasjonsfiler, ingen informatikkutdanning.

**[⬇️ Last ned](#last-ned)** · **[🚀 Kom i gang](https://github.com/Rheinwolf/steam-idle-automation/wiki/nb-Getting-Started)** · **[📖 Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/nb-Home)** · **[💬 Discord](https://discord.gg/tMVYPW7TgJ)**

> [!IMPORTANT]
> **Les dette én gang før du begynner**
>
> **Hvem som har bygd dette.** En KI (Claude) skriver all koden, ikke en eneste linje er min. Ideene, funksjonene, designet og testingen kommer fra meg. Jeg kan ikke programmere, og har det enormt gøy med det likevel. Jeg sier det åpent, så du selv kan avgjøre om du stoler på programmet. All kildekoden ligger her, og hvem som helst kan kontrollere den.
>
> **Hvorfor det finnes.** Mange lignende verktøy er mest tekst, en terminal og konfigurasjonsfiler. Jeg ville ha et grensesnitt som alle forstår med en gang, med en fjernkontroll på telefonen og alt som hører til.
>
> **Hva Steam synes om det.** Ikke noe godt. Avsnitt 4 i [Steams abonnementsavtale](https://store.steampowered.com/subscriber_agreement/) forbyr automatiserte programmer og nevner forfalsket spilletid som eksempel. Valve kan derfor begrense eller stenge en konto, også uten advarsel. Enkelte spill kan dessuten ha egne regler. Bruk derfor programmet bare med **din egen** konto og **aldri med spill som har antijuksbeskyttelse**: der kan det føre til utestengelse. Opplåsing av prestasjoner er slått av som standard.
>
> **Ansvar og lisens.** Du bruker programmet på egen risiko, det er ingen garanti. Kildekoden er under [MIT-lisensen](../../../LICENSE): du kan bruke, endre og dele den så lenge lisensteksten følger med. Det ferdige PC-programmet er under GPLv3 på grunn av vindusbiblioteket inni. Dette prosjektet er ikke tilknyttet Valve Corporation. Steam og Steam-logoen er varemerker som tilhører Valve Corporation.
>
> **Hjelp er hjertelig velkommen.** Fordi jeg ikke kan programmere, teller hvert tips dobbelt: en feil, en idé eller en klønete setning, for KI-en skriver oversettelsene også. Alle veiene står under [Fellesskap](#fellesskap).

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

## Last ned

| Enheten din | Denne filen fra [utgivelsessiden](https://github.com/Rheinwolf/steam-idle-automation/releases/latest) |
|---|---|
| **Windows** 10 · 11 | `…-Windows-Setup.exe` |
| **Mac** (Apple Silicon) | `…-macOS-Setup.dmg` |
| **Linux** · Steam Deck | `…-Linux-Setup.run` |
| **Android** | `…-Android.apk` |
| **iPhone · iPad** | `…-iOS-unsigned.ipa` |

Start så Steam, åpne programmet og klikk på **Test (2 min)**. Viser Steam et spill som kjører, virker alt, og **▶ Start** gjør resten. Programmet spør aldri om Steam-passordet ditt.

📖 [Installasjon](https://github.com/Rheinwolf/steam-idle-automation/wiki/nb-Installation)

# Hva det kan

<sub>Spillene, navnene og tallene i alle bildene er oppdiktet.</sub>

## ⏱ Spilletid

Du setter målet, programmet arbeider seg gjennom listen: faste timer, den vanlige tiden det tar å fullføre et spill, eller til det var verdt prisen. Starter du et spill selv, gjør det plass.

<img src="../../screenshots/nb/playtime.webp" alt="Spilletid" width="100%">

📖 [Spilletid](https://github.com/Rheinwolf/steam-idle-automation/wiki/nb-Playtime)

## 🏆 Prestasjoner

Se hva hvert spill fortsatt mangler, og lås det opp hvis du vil. Du bestemmer tempo og rekkefølge, gjerne like bedagelig som virkelige spillere i stedet for alt på ett sekund.

<img src="../../screenshots/nb/achievements.webp" alt="Prestasjoner" width="100%">

📖 [Prestasjoner](https://github.com/Rheinwolf/steam-idle-automation/wiki/nb-Achievements)

## 🎁 Gratisspill og samlekort

Finner gratis Steam-pakker og løser dem inn i bakgrunnen, innenfor Steams grense. Det sier fra om gratisspill hos Epic, GOG og Prime, og samler kort underveis hvis du vil.

<img src="../../screenshots/nb/free-packages.webp" alt="Gratisspill og samlekort" width="100%">

📖 [Gratispakker](https://github.com/Rheinwolf/steam-idle-automation/wiki/nb-Free-Packages)

## 📚 Skambunken

Alt du har kjøpt og aldri rørt, med tiden du ville trengt for å fullføre det. Bare virkelige timer teller, idling trekkes fra. Å jukse seg selv ville uansett vært dumt.

<img src="../../screenshots/nb/library.webp" alt="Skambunken" width="100%">

## 🎲 Spillkveld

Kryss av for hvem som spiller i kveld, så ser du hvilke spill alle eier, hvem som mangler hva, og hva det koster. Blir dere ikke enige, trekker programmet lodd.

<img src="../../screenshots/nb/friends.webp" alt="Spillkveld" width="100%">

## 📊 Statistikk

Den samlede spilletiden din, plasseringen din og dagen du når neste milepæl. Herfra åpner du også året i tilbakeblikk, spilldagboken, manglende DLC-er og over et dusin andre verktøy.

<img src="../../screenshots/nb/statistics.webp" alt="Statistikk" width="100%">

📖 [Ekstra verktøy](https://github.com/Rheinwolf/steam-idle-automation/wiki/nb-Extra-Tools)

## 📱 Android-app

Se og styr alt fra sofaen, hjemme og på farten, kryptert og uten konto. Med widget, varsler og året i tilbakeblikk; den kan oppdatere seg selv.

<img src="../../screenshots/nb/android.webp" alt="Android-app" width="100%">

📖 [Telefonfjernkontroll](https://github.com/Rheinwolf/steam-idle-automation/wiki/nb-Phone-Remote)

## 🍏 iPhone, iPad og Mac

**iPhone og iPad:** en egen app i Apples glassutseende med alt Android-appen viser, pluss Siri og liveaktiviteter. Den er ikke i App Store. Du installerer den med [Sideloadly](https://sideloadly.io/) og din gratis Apple-ID; Apple lar den så kjøre i 7 dager om gangen, og Sideloadly fornyer den fra PC-en. Widgeter og ekte push-varsler forblir stort sett av med en gratis Apple-ID.

<img src="../../screenshots/nb/iphone.webp" alt="iPhone, iPad og Mac" width="100%">

**Mac:** det samme programmet som på Windows, for Mac-er med Apple Silicon. Ved første start høyreklikker du på det én gang og velger **Åpne**, fordi Apple ikke kjenner programmet. På en Mac røper ikke Steam hvilket spill du selv spiller, så funksjonene som venter på det, mangler der.

## 🧭 Nettleserutvidelse

Viser rett på Steams sider hvor langt et spill er kommet, hva det er verdt, og om det kjører. Du kan starte og stoppe derfra også.

<img src="../../screenshots/nb/browser.webp" alt="Nettleserutvidelse" width="100%">

## 🤖 KI-assistenter

Spør Claude, ChatGPT eller andre: «Hvor langt er biblioteket mitt kommet?» De får lese først når du slår det på, og styre først etter et nytt ja.

<img src="../../screenshots/nb/assistants.webp" alt="KI-assistenter" width="100%">

📖 [KI-assistenter (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/nb-AI-Assistants) · [Kommandolinje og servermodus](https://github.com/Rheinwolf/steam-idle-automation/wiki/nb-Command-Line-and-Server)

## 🎨 Utseende

Ti design eller dine egne farger, over 1 800 skrifter, 41 språk og 3 dialekter. Plattysk er med, for det kunne vi jo.

<img src="../../screenshots/nb/designs.webp" alt="Utseende" width="100%">

## 🔑 Trenger jeg en API-nøkkel?

Nei. Uten nøkkel leser programmet biblioteket ditt rett fra Steam. Med [gratisnøkkelen](https://steamcommunity.com/dev/apikey) kjenner det også timene fra de andre enhetene dine, hvis spilldetaljene dine er offentlige.

📖 [Med eller uten API-nøkkel?](https://github.com/Rheinwolf/steam-idle-automation/wiki/nb-Getting-Started#med-eller-uten-api-nøkkel) · [Data og personvern](https://github.com/Rheinwolf/steam-idle-automation/wiki/nb-Data-and-Privacy)

# Hvordan det hele begynte

Den første versjonen var nøyaktig én linje tekst. Det var 13. desember 2026.

**0.0.6 · Det første ordentlige vinduet** · 13. desember 2026

<img src="../../history/v0.0.6.webp" alt="Det første ordentlige vinduet" width="100%">

**0.6.5 · Telefonappen** · 19. desember 2026

<img src="../../history/v0.6.5.webp" alt="Telefonappen" width="100%">

**1.5.8 · Det nye vinduet** · 22. desember 2026

<img src="../../history/v1.5.8.webp" alt="Det nye vinduet" width="100%">

**3.6.8 · Discord-serveren blir med** · 31. desember 2026

<img src="../../history/v3.6.8.webp" alt="Discord-serveren blir med" width="100%">

**📜 [Hele historien med alle store oppdateringer og bilder](HISTORY.md)** · [Veikart](ROADMAP.md) · [Endringslogg](CHANGELOG.md)

# Fellesskap

**[💬 Bli med på Discord-serveren](https://discord.gg/tMVYPW7TgJ)**: forum for spørsmål, feil og ønsker, pluss hver oppdatering på språket ditt.

| 🐞 [Meld en feil](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) | 💡 [Foreslå en idé](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) | 🌍 [Rett en oversettelse](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) |
|---|---|---|
| 🗨️ [Start en diskusjon](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general) | ❓ [Spørsmål og svar og feilsøking](https://github.com/Rheinwolf/steam-idle-automation/wiki/nb-FAQ) | 🆘 [Hjelp og kontakt](SUPPORT.md) |

[Retningslinjene for oppførsel](CODE_OF_CONDUCT.md) gjelder. Kortversjonen: vær hyggelig.

# For utviklere

| 🛠️ [Bidra](CONTRIBUTING.md) | 📘 [Utviklerveiledning](https://github.com/Rheinwolf/steam-idle-automation/wiki/nb-Developer-Guide) | 🔌 [Fjernkontroll-API](../../REMOTE_API.md) |
|---|---|---|
| 🧭 [Nettleser-API](../../BROWSER_API.md) | 🤖 [MCP](../../MCP.md) | 🔒 [Sikkerhetsregler](SECURITY.md) |
| ✍️ [Regler for kodesignering](CODE_SIGNING.md) | ♿ [Tilgjengelighet](ACCESSIBILITY.md) | 📖 [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/nb-Home) |

# Lisens

[MIT](../../../LICENSE) – oversettelser av denne siden er en service; den engelske versjonen er den gjeldende.

Det pakkede Python-programmet inneholder også PySide6 (LGPLv3) og PySide6-Fluent-Widgets (GPLv3) og gis derfor videre på vilkårene i GPLv3. Kildekoden i dette repositoriet forblir MIT. QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).
