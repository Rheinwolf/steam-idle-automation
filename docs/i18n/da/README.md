<!-- The banner is the heading. Safari gets the video, because it plays animated pictures in slow motion; GitHub serves .mov as a video, .mp4 not. All other browsers get the AVIF, and who has switched off animations the still WebP. The alternative text is for search engines and screen readers. -->
<h1 align="center"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="../../../assets/banner.webp">
  <source type="video/quicktime" srcset="../../../assets/banner.mov">
  <img src="../../../assets/banner.avif" alt="Steam Idle Automation. 32 spil på én gang. Ingen anstrengelse." width="100%">
</picture></h1>

<div align="center">

🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md) · [Bahasa Indonesia](../id/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md) · [Español (Latinoamérica)](../es-419/README.md) · [Português (Portugal)](../pt-PT/README.md) · [Bahasa Melayu](../ms/README.md) · [Čeština](../cs/README.md) · [Magyar](../hu/README.md) · [Română](../ro/README.md) · [Svenska](../sv/README.md) · [Ελληνικά](../el/README.md) · [Български](../bg/README.md) · **Dansk** · [Suomi](../fi/README.md) · [Norsk bokmål](../nb/README.md) · [Hrvatski](../hr/README.md) · [Slovenčina](../sk/README.md) · [Lietuvių](../lt/README.md) · [Slovenščina](../sl/README.md) · [Latviešu](../lv/README.md) · [Eesti](../et/README.md) · [Gaeilge](../ga/README.md)

</div>

## Saml spilletid uden at spille

Dette program samler spilletid til dine Steam-spil, **op til 32 på én gang og uden at starte et eneste af dem**. Du klikker på Start, henter en kop kaffe, og dit bibliotek arbejder sig selv igennem.

Dertil kommer præstationer, gratis spil, byttekort, statistik og en app til din telefon. Det hele bor i et ordentligt vindue: ingen terminal, ingen konfigurationsfiler, ingen datalogiuddannelse.

**[⬇️ Download](#download)** · **[🚀 Kom godt i gang](https://github.com/Rheinwolf/steam-idle-automation/wiki/da-Getting-Started)** · **[📖 Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/da-Home)** · **[💬 Discord](https://discord.gg/tMVYPW7TgJ)**

> [!IMPORTANT]
> **Læs dette én gang, før du begynder**
>
> **Hvem der har bygget det.** En AI (Claude) skriver al koden, ikke en eneste linje er min. Ideerne, funktionerne, designet og afprøvningen kommer fra mig. Jeg kan ikke programmere og har det alligevel enormt sjovt med det. Jeg siger det åbent, så du selv kan afgøre, om du stoler på programmet. Hele kildekoden ligger her, og enhver må gennemgå den.
>
> **Hvorfor det findes.** Mange lignende værktøjer er mest tekst, en terminal og konfigurationsfiler. Jeg ville have en brugerflade, som alle forstår med det samme, med en fjernbetjening på telefonen og alt, hvad der hører til.
>
> **Hvad Steam synes om det.** Intet godt. Afsnit 4 i [Steam-abonnentaftalen](https://store.steampowered.com/subscriber_agreement/) forbyder automatiserede programmer og nævner forfalsket spilletid som eksempel. Valve kan derfor begrænse eller lukke en konto, også uden varsel. Enkelte spil kan desuden have deres egne regler. Brug derfor kun programmet med **din egen** konto og **aldrig med spil, der har anti-cheat-beskyttelse**: Dér kan det føre til en udelukkelse. Oplåsning af præstationer er slået fra som standard.
>
> **Ansvar og licens.** Du bruger programmet på eget ansvar, der gives ingen garanti. Kildekoden er under [MIT-licensen](../../../LICENSE): Du må bruge, ændre og dele den, så længe licensteksten følger med. Det færdige pc-program er under GPLv3 på grund af vinduesbiblioteket i det. Dette projekt er ikke tilknyttet Valve Corporation. Steam og Steam-logoet er varemærker tilhørende Valve Corporation.
>
> **Hjælp er meget velkommen.** Fordi jeg ikke kan programmere, tæller hvert tip dobbelt: en fejl, en idé eller en klodset sætning, for AI'en skriver også oversættelserne. Alle vejene står under [Fællesskab](#fællesskab).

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

## Download

| Din enhed | Denne fil fra [udgivelsessiden](https://github.com/Rheinwolf/steam-idle-automation/releases/latest) |
|---|---|
| **Windows** 10 · 11 | `…-Windows-Setup.exe` |
| **Mac** (Apple Silicon) | `…-macOS-Setup.dmg` |
| **Linux** · Steam Deck | `…-Linux-Setup.run` |
| **Android** | `…-Android.apk` |
| **iPhone · iPad** | `…-iOS-unsigned.ipa` |

Start derefter Steam, åbn programmet, og klik på **Test (2 min)**. Hvis Steam viser et kørende spil, virker alt, og **▶ Start** klarer resten. Programmet spørger aldrig om din Steam-adgangskode.

📖 [Installation](https://github.com/Rheinwolf/steam-idle-automation/wiki/da-Installation)

# Hvad det kan

<sub>Spillene, navnene og tallene på alle billeder er opdigtede.</sub>

## ⏱ Spilletid

Du sætter målet, programmet arbejder sig gennem listen: faste timer, den sædvanlige tid til at gennemføre et spil, eller til det var sin pris værd. Starter du selv et spil, gør det plads.

<img src="../../screenshots/da/playtime.webp" alt="Spilletid" width="100%">

📖 [Spilletid](https://github.com/Rheinwolf/steam-idle-automation/wiki/da-Playtime)

## 🏆 Præstationer

Se, hvad hvert spil stadig mangler, og lås det op, hvis du vil. Du bestemmer tempo og rækkefølge, om du vil lige så afslappet som rigtige spillere i stedet for alt inden for ét sekund.

<img src="../../screenshots/da/achievements.webp" alt="Præstationer" width="100%">

📖 [Præstationer](https://github.com/Rheinwolf/steam-idle-automation/wiki/da-Achievements)

## 🎁 Gratis spil og byttekort

Finder gratis Steam-pakker og henter dem i baggrunden, inden for Steams grænse. Det giver dig besked om gratis spil hos Epic, GOG og Prime og samler byttekort undervejs, hvis du har lyst.

<img src="../../screenshots/da/free-packages.webp" alt="Gratis spil og byttekort" width="100%">

📖 [Gratispakker](https://github.com/Rheinwolf/steam-idle-automation/wiki/da-Free-Packages)

## 📚 Skammens bunke

Alt, hvad du har købt og aldrig rørt, med den tid, du skulle bruge på at gennemføre det. Kun rigtige timer tæller, idling trækkes fra. At snyde sig selv ville jo være fjollet.

<img src="../../screenshots/da/library.webp" alt="Skammens bunke" width="100%">

## 🎲 Spilaften

Sæt flueben ved dem, der spiller med i aften, så ser du, hvilke spil I alle ejer, hvem der mangler hvad, og hvad det koster. Hvis I ikke kan blive enige, trækker programmet lod.

<img src="../../screenshots/da/friends.webp" alt="Spilaften" width="100%">

## 📊 Statistik

Din samlede spilletid, din rang og den dag, hvor du når næste milepæl. Herfra åbner du også årets tilbageblik, spildagbogen, manglende DLC'er og over et dusin andre værktøjer.

<img src="../../screenshots/da/statistics.webp" alt="Statistik" width="100%">

📖 [Ekstra værktøjer](https://github.com/Rheinwolf/steam-idle-automation/wiki/da-Extra-Tools)

## 📱 Android-app

Se og styr alt fra sofaen, derhjemme og på farten, krypteret og uden konto. Med widget, notifikationer og årets tilbageblik; den kan opdatere sig selv.

<img src="../../screenshots/da/android.webp" alt="Android-app" width="100%">

📖 [Telefonfjernbetjening](https://github.com/Rheinwolf/steam-idle-automation/wiki/da-Phone-Remote)

## 🍏 iPhone, iPad og Mac

**iPhone og iPad:** en app for sig i Apples glaslook med alt, hvad Android-appen viser, plus Siri og Live Activities. Den er ikke i App Store. Du installerer den med [Sideloadly](https://sideloadly.io/) og dit gratis Apple-id; Apple lader den så køre i 7 dage ad gangen, og Sideloadly fornyer den fra pc'en. Widgets og rigtige push-notifikationer er for det meste slået fra med et gratis Apple-id.

<img src="../../screenshots/da/iphone.webp" alt="iPhone, iPad og Mac" width="100%">

**Mac:** det samme program som på Windows, til Mac-computere med Apple Silicon. Højreklik på det én gang ved første start, og vælg **Åbn**, fordi Apple ikke kender appen. På en Mac røber Steam ikke, hvilket spil du selv spiller, så de funktioner, der venter på det, mangler dér.

## 🧭 Browserudvidelse

Viser direkte på Steams sider, hvor langt et spil er, hvad det er værd, og om det kører. Du kan også starte og stoppe derfra.

<img src="../../screenshots/da/browser.webp" alt="Browserudvidelse" width="100%">

## 🤖 AI-assistenter

Spørg Claude, ChatGPT eller andre: »Hvor langt er mit bibliotek?« De må først læse, når du slår det til, og først styre efter et andet ja.

<img src="../../screenshots/da/assistants.webp" alt="AI-assistenter" width="100%">

📖 [AI-assistenter (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/da-AI-Assistants) · [Kommandolinje og servertilstand](https://github.com/Rheinwolf/steam-idle-automation/wiki/da-Command-Line-and-Server)

## 🎨 Udseende

Ti designs eller dine egne farver, over 1.800 skrifttyper, 41 sprog og 3 dialekter. Plattysk er med, for det kunne vi jo.

<img src="../../screenshots/da/designs.webp" alt="Udseende" width="100%">

## 🔑 Skal jeg have en API-nøgle?

Nej. Uden nøgle læser programmet dit bibliotek direkte fra Steam. Med den [gratis nøgle](https://steamcommunity.com/dev/apikey) kender det også timerne fra dine andre enheder, hvis dine spildetaljer er offentlige.

📖 [Med eller uden API-nøgle?](https://github.com/Rheinwolf/steam-idle-automation/wiki/da-Getting-Started#med-eller-uden-api-nøgle) · [Data og privatliv](https://github.com/Rheinwolf/steam-idle-automation/wiki/da-Data-and-Privacy)

# Sådan begyndte det hele

Den første version var præcis én linje tekst. Det var den 13. december 2026.

**0.0.6 · Det første rigtige vindue** · 13. december 2026

<img src="../../history/v0.0.6.webp" alt="Det første rigtige vindue" width="100%">

**0.6.5 · Telefonappen** · 19. december 2026

<img src="../../history/v0.6.5.webp" alt="Telefonappen" width="100%">

**1.5.8 · Det nye vindue** · 22. december 2026

<img src="../../history/v1.5.8.webp" alt="Det nye vindue" width="100%">

**3.6.8 · Discord-serveren kommer med** · 31. december 2026

<img src="../../history/v3.6.8.webp" alt="Discord-serveren kommer med" width="100%">

**📜 [Hele historien med alle store opdateringer og billeder](HISTORY.md)** · [Køreplan](ROADMAP.md) · [Ændringslog](CHANGELOG.md)

# Fællesskab

**[💬 Kom med på Discord-serveren](https://discord.gg/tMVYPW7TgJ)**: fora til spørgsmål, fejl og ønsker, plus hver opdatering på dit sprog.

| 🐞 [Meld en fejl](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) | 💡 [Foreslå en idé](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) | 🌍 [Ret en oversættelse](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) |
|---|---|---|
| 🗨️ [Start en diskussion](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general) | ❓ [Spørgsmål og svar samt fejlfinding](https://github.com/Rheinwolf/steam-idle-automation/wiki/da-FAQ) | 🆘 [Hjælp og kontakt](SUPPORT.md) |

[Adfærdskodeksen](CODE_OF_CONDUCT.md) gælder. Kort version: Vær sød.

# For udviklere

| 🛠️ [Bidrag](CONTRIBUTING.md) | 📘 [Udviklervejledning](https://github.com/Rheinwolf/steam-idle-automation/wiki/da-Developer-Guide) | 🔌 [Fjernbetjenings-API](../../REMOTE_API.md) |
|---|---|---|
| 🧭 [Browser-API](../../BROWSER_API.md) | 🤖 [MCP](../../MCP.md) | 🔒 [Sikkerhedspolitik](SECURITY.md) |
| ✍️ [Politik for kodesignering](CODE_SIGNING.md) | ♿ [Tilgængelighed](ACCESSIBILITY.md) | 📖 [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/da-Home) |

# Licens

[MIT](../../../LICENSE) – oversættelser af denne side er en service; den engelske version er den gældende.

Det pakkede Python-program indeholder også PySide6 (LGPLv3) og PySide6-Fluent-Widgets (GPLv3) og gives derfor videre på GPLv3's vilkår. Kildekoden i dette repository forbliver MIT. QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).
