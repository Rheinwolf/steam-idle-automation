<!-- The banner is the heading. Safari gets the video, because it plays animated pictures in slow motion; GitHub serves .mov as a video, .mp4 not. All other browsers get the AVIF, and who has switched off animations the still WebP. The alternative text is for search engines and screen readers. -->
<h1 align="center"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="../../../assets/banner.webp">
  <source type="video/quicktime" srcset="../../../assets/banner.mov">
  <img src="../../../assets/banner.avif" alt="Steam Idle Automation. 32 games tegelijk. Nul moeite." width="100%">
</picture></h1>

<div align="center">

🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · **Nederlands** · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md) · [Bahasa Indonesia](../id/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md) · [Español (Latinoamérica)](../es-419/README.md) · [Português (Portugal)](../pt-PT/README.md) · [Bahasa Melayu](../ms/README.md) · [Čeština](../cs/README.md) · [Magyar](../hu/README.md) · [Română](../ro/README.md) · [Svenska](../sv/README.md) · [Ελληνικά](../el/README.md) · [Български](../bg/README.md) · [Dansk](../da/README.md) · [Suomi](../fi/README.md) · [Norsk bokmål](../nb/README.md) · [Hrvatski](../hr/README.md) · [Slovenčina](../sk/README.md) · [Lietuvių](../lt/README.md) · [Slovenščina](../sl/README.md) · [Latviešu](../lv/README.md) · [Eesti](../et/README.md) · [Gaeilge](../ga/README.md)

</div>

## Verzamel speeltijd zonder te spelen

Dit programma verzamelt speeltijd voor je Steam-games, **tot 32 tegelijk en zonder er ook maar één te starten**. Je klikt op Start, haalt een kop koffie, en je bibliotheek werkt zichzelf af.

Daar komen achievements, gratis games, ruilkaarten, statistieken en een app voor je telefoon bij. Alles zit in een echt venster: geen terminal, geen configuratiebestanden, geen informaticastudie.

**[⬇️ Downloaden](#downloaden)** · **[🚀 Aan de slag](https://github.com/Rheinwolf/steam-idle-automation/wiki/nl-Getting-Started)** · **[📖 Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/nl-Home)** · **[💬 Discord](https://discord.gg/tMVYPW7TgJ)**

> [!IMPORTANT]
> **Lees dit één keer voordat je begint**
>
> **Wie dit heeft gebouwd.** Een AI (Claude) schrijft alle code, geen enkele regel is van mij. De ideeën, de functies, het ontwerp en het testen komen van mij. Programmeren kan ik niet, maar ik heb er enorm veel plezier in. Dat zeg ik openlijk, zodat je zelf kunt beslissen of je het programma vertrouwt. Alle broncode staat hier, iedereen mag die controleren.
>
> **Waarom het bestaat.** Veel vergelijkbare tools bestaan vooral uit tekst, een terminal en configuratiebestanden. Ik wilde een venster dat iedereen meteen begrijpt, met afstandsbediening op de telefoon en alles erop en eraan.
>
> **Wat Steam ervan vindt.** Niets goeds. Artikel 4 van de [Steam-abonneeovereenkomst](https://store.steampowered.com/subscriber_agreement/) verbiedt geautomatiseerde programma's en noemt voorgewende speeltijd als voorbeeld. Valve mag een account daarom beperken of sluiten, ook zonder waarschuwing. Ook losse games kunnen eigen regels hebben. Gebruik het programma dus alleen met **je eigen** account en **nooit met games die anti-cheatbeveiliging hebben**: daar kan het tot een ban leiden. Achievements ontgrendelen staat standaard uit.
>
> **Aansprakelijkheid en licentie.** Je gebruikt het programma op eigen risico, zonder garantie. De broncode valt onder de [MIT-licentie](../../../LICENSE): je mag die gebruiken, aanpassen en doorgeven, zolang de licentietekst erbij blijft. Voor het kant-en-klare pc-programma geldt de GPLv3 vanwege de vensterbibliotheek die erin zit. Dit project is niet verbonden aan Valve Corporation. Steam en het Steam-logo zijn handelsmerken van Valve Corporation.
>
> **Hulp is van harte welkom.** Omdat ik niet kan programmeren, telt elke tip dubbel: een fout, een idee of een kromme zin, want ook de vertalingen schrijft de AI. Alle manieren staan onder [Community](#community).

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

## Downloaden

| Je apparaat | Dit bestand van de [releasepagina](https://github.com/Rheinwolf/steam-idle-automation/releases/latest) |
|---|---|
| **Windows** 10 · 11 | `…-Windows-Setup.exe` |
| **Mac** (Apple Silicon) | `…-macOS-Setup.dmg` |
| **Linux** · Steam Deck | `…-Linux-Setup.run` |
| **Android** | `…-Android.apk` |
| **iPhone · iPad** | `…-iOS-unsigned.ipa` |

Start daarna Steam, open het programma en klik op **Test (2 min)**. Toont Steam een draaiende game, dan werkt alles, en **▶ Start** doet de rest. Het programma vraagt nooit om je Steam-wachtwoord.

📖 [Installatie](https://github.com/Rheinwolf/steam-idle-automation/wiki/nl-Installation)

# Wat het kan

<sub>De games, namen en getallen op alle afbeeldingen zijn verzonnen.</sub>

## ⏱ Speeltijd

Jij bepaalt het doel, het programma werkt de lijst af: vaste uren, de gebruikelijke tijd om een game uit te spelen, of tot de prijs eruit is. Start je zelf een game, dan maakt het plaats.

<img src="../../../docs/screenshots/nl/playtime.webp" alt="Speeltijd" width="100%">

📖 [Speeltijd](https://github.com/Rheinwolf/steam-idle-automation/wiki/nl-Playtime)

## 🏆 Prestaties

Zie wat er bij elke game nog ontbreekt en ontgrendel het als je wilt. Tempo en volgorde bepaal jij, desgewenst zo rustig als echte spelers in plaats van alles binnen een seconde.

<img src="../../../docs/screenshots/nl/achievements.webp" alt="Prestaties" width="100%">

📖 [Prestaties](https://github.com/Rheinwolf/steam-idle-automation/wiki/nl-Achievements)

## 🎁 Gratis games en ruilkaarten

Vindt gratis Steam-pakketten en haalt ze op de achtergrond binnen, binnen de limiet van Steam. Het meldt gratis games bij Epic, GOG en Prime en verzamelt desgewenst meteen de ruilkaarten.

<img src="../../../docs/screenshots/nl/free-packages.webp" alt="Gratis games en ruilkaarten" width="100%">

📖 [Free Packages](https://github.com/Rheinwolf/steam-idle-automation/wiki/nl-Free-Packages)

## 📚 Stapel der schaamte

Alles wat je kocht en nooit aanraakte, met de tijd die je nodig hebt om het uit te spelen. Alleen echte uren tellen, het idlen gaat eraf. Jezelf voor de gek houden zou ook raar zijn.

<img src="../../../docs/screenshots/nl/library.webp" alt="Stapel der schaamte" width="100%">

## 🎲 Spelavond

Vink aan wie er vanavond meespeelt en je ziet welke games jullie allemaal hebben, wie wat mist en wat het kost. Komen jullie er niet uit, dan loot het programma.

<img src="../../../docs/screenshots/nl/friends.webp" alt="Spelavond" width="100%">

## 📊 Statistieken

Je totale speeltijd, je rang en de dag waarop je de volgende mijlpaal haalt. Vanaf hier open je ook het jaaroverzicht, het speeldagboek, ontbrekende DLC's en ruim een dozijn andere tools.

<img src="../../../docs/screenshots/nl/statistics.webp" alt="Statistieken" width="100%">

📖 [Extra hulpmiddelen](https://github.com/Rheinwolf/steam-idle-automation/wiki/nl-Extra-Tools)

## 📱 Android-app

Vanaf de bank alles zien en bedienen, thuis en onderweg, versleuteld en zonder account. Met widget, meldingen en jaaroverzicht; bijwerken kan hij zichzelf.

<img src="../../../docs/screenshots/nl/android.webp" alt="Android-app" width="100%">

📖 [Telefoonbediening](https://github.com/Rheinwolf/steam-idle-automation/wiki/nl-Phone-Remote)

## 🍏 iPhone, iPad en Mac

**iPhone en iPad:** een eigen app in de glasstijl van Apple met alles wat de Android-app ook toont, plus Siri en live-activiteiten. Hij staat niet in de App Store. Je installeert hem met [Sideloadly](https://sideloadly.io/) en je gratis Apple ID; Apple laat hem dan telkens 7 dagen draaien en Sideloadly vernieuwt hem vanaf de pc. Widgets en echte pushmeldingen blijven met een gratis Apple ID meestal uit.

<img src="../../../docs/screenshots/nl/iphone.webp" alt="iPhone, iPad en Mac" width="100%">

**Mac:** hetzelfde programma als onder Windows, voor Macs met Apple Silicon. Klik de eerste keer één keer met rechts en kies **Open**, omdat Apple de app niet kent. Welke game je zelf speelt, verraadt Steam op de Mac niet, dus daar ontbreken de functies die daarop wachten.

## 🧭 Browserextensie

Toont direct op de pagina's van Steam hoe ver een game is, wat hij waard is en of hij draait. Starten en stoppen kan daar ook.

<img src="../../../docs/screenshots/nl/browser.webp" alt="Browserextensie" width="100%">

## 🤖 AI-assistenten

Vraag Claude, ChatGPT of anderen: “Hoe ver is mijn bibliotheek?” Lezen mogen ze pas als jij het inschakelt, bedienen alleen na een tweede ja.

<img src="../../../docs/screenshots/nl/assistants.webp" alt="AI-assistenten" width="100%">

📖 [AI-assistenten (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/nl-AI-Assistants) · [Opdrachtregel en servermodus](https://github.com/Rheinwolf/steam-idle-automation/wiki/nl-Command-Line-and-Server)

## 🎨 Uiterlijk

Tien ontwerpen of je eigen kleuren, meer dan 1.800 lettertypen, 41 talen en 3 dialecten. Inclusief Platduits, omdat het kon.

<img src="../../../docs/screenshots/nl/designs.webp" alt="Uiterlijk" width="100%">

## 🔑 Heb ik een API-sleutel nodig?

Nee. Zonder sleutel leest het programma je bibliotheek rechtstreeks uit Steam. Met de [gratis sleutel](https://steamcommunity.com/dev/apikey) kent het ook de uren van je andere apparaten, als je gamedetails openbaar zijn.

📖 [Met of zonder API-key?](https://github.com/Rheinwolf/steam-idle-automation/wiki/nl-Getting-Started#met-of-zonder-api-key) · [Gegevens en privacy](https://github.com/Rheinwolf/steam-idle-automation/wiki/nl-Data-and-Privacy)

# Hoe het allemaal begon

De eerste versie was precies één regel tekst. Dat was op 13 december 2026.

**0.0.6 · Het eerste echte venster** · 13 december 2026

<img src="../../../docs/history/v0.0.6.webp" alt="Het eerste echte venster" width="100%">

**0.6.5 · De telefoon-app** · 19 december 2026

<img src="../../../docs/history/v0.6.5.webp" alt="De telefoon-app" width="100%">

**1.5.8 · Het nieuwe venster** · 22 december 2026

<img src="../../../docs/history/v1.5.8.webp" alt="Het nieuwe venster" width="100%">

**3.6.8 · De Discord-server vertelt mee** · 31 december 2026

<img src="../../../docs/history/v3.6.8.webp" alt="De Discord-server vertelt mee" width="100%">

**📜 [Het hele verhaal met alle grote updates en afbeeldingen](HISTORY.md)** · [Roadmap](ROADMAP.md) · [Wijzigingslogboek](CHANGELOG.md)

# Community

**[💬 Kom op de Discord-server](https://discord.gg/tMVYPW7TgJ)**: forums voor vragen, fouten en wensen, plus elke update in jouw taal.

| 🐞 [Fout melden](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) | 💡 [Idee voorstellen](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) | 🌍 [Vertaling verbeteren](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) |
|---|---|---|
| 🗨️ [Discussie starten](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general) | ❓ [FAQ en probleemoplossing](https://github.com/Rheinwolf/steam-idle-automation/wiki/nl-FAQ) | 🆘 [Hulp en contact](SUPPORT.md) |

De [gedragscode](CODE_OF_CONDUCT.md) geldt. Kort gezegd: wees aardig.

# Voor ontwikkelaars

| 🛠️ [Bijdragen](CONTRIBUTING.md) | 📘 [Ontwikkelaarsgids](https://github.com/Rheinwolf/steam-idle-automation/wiki/nl-Developer-Guide) | 🔌 [Remote API](../../REMOTE_API.md) |
|---|---|---|
| 🧭 [Browser API](../../BROWSER_API.md) | 🤖 [MCP](../../MCP.md) | 🔒 [Beveiligingsbeleid](SECURITY.md) |
| ✍️ [Beleid voor codeondertekening](CODE_SIGNING.md) | ♿ [Toegankelijkheid](ACCESSIBILITY.md) | 📖 [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/nl-Home) |

# Licentie

[MIT](../../../LICENSE) – alleen de Engelse licentietekst is juridisch bindend.

Het kant-en-klare Python-programma bevat ook PySide6 (LGPLv3) en PySide6-Fluent-Widgets (GPLv3) en wordt daarom onder de voorwaarden van de GPLv3 verspreid. De broncode in deze repository blijft MIT. QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).

<sub>Dit is een vertaling. De Engelse versie is leidend.</sub>
