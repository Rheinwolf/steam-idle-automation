<!-- The banner is the heading. Safari gets the video, because it plays animated pictures in slow motion; GitHub serves .mov as a video, .mp4 not. All other browsers get the AVIF, and who has switched off animations the still WebP. The alternative text is for search engines and screen readers. -->
<h1 align="center"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="../../../assets/banner.webp">
  <source type="video/quicktime" srcset="../../../assets/banner.mov">
  <img src="../../../assets/banner.avif" alt="Steam Idle Automation. 32 spel samtidigt. Noll ansträngning." width="100%">
</picture></h1>

<div align="center">

🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md) · [Bahasa Indonesia](../id/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md) · [Español (Latinoamérica)](../es-419/README.md) · [Português (Portugal)](../pt-PT/README.md) · [Bahasa Melayu](../ms/README.md) · [Čeština](../cs/README.md) · [Magyar](../hu/README.md) · [Română](../ro/README.md) · **Svenska** · [Ελληνικά](../el/README.md) · [Български](../bg/README.md) · [Dansk](../da/README.md) · [Suomi](../fi/README.md) · [Norsk bokmål](../nb/README.md) · [Hrvatski](../hr/README.md) · [Slovenčina](../sk/README.md) · [Lietuvių](../lt/README.md) · [Slovenščina](../sl/README.md) · [Latviešu](../lv/README.md) · [Eesti](../et/README.md) · [Gaeilge](../ga/README.md)

</div>

## Samla speltid utan att spela

Det här programmet samlar speltid till dina Steam-spel, **upp till 32 samtidigt och utan att starta ett enda av dem**. Du klickar på Starta, hämtar en kaffe, och biblioteket arbetar sig igenom sig självt.

Ovanpå det kommer prestationer, gratisspel, samlarkort, statistik och en app till telefonen. Allt bor i ett ordentligt fönster: ingen terminal, inga konfigurationsfiler, ingen datavetenskaplig examen.

**[⬇️ Hämta](#hämta)** · **[🚀 Kom igång](https://github.com/Rheinwolf/steam-idle-automation/wiki/sv-Getting-Started)** · **[📖 Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/sv-Home)** · **[💬 Discord](https://discord.gg/tMVYPW7TgJ)**

> [!IMPORTANT]
> **Läs det här en gång innan du börjar**
>
> **Vem som har byggt det.** En AI (Claude) skriver all kod, inte en enda rad är min. Idéerna, funktionerna, utformningen och testerna kommer från mig. Jag kan inte programmera, och har ändå enormt roligt med det. Jag säger det öppet, så att du själv kan avgöra om du litar på programmet. All källkod ligger här och vem som helst får granska den.
>
> **Varför det finns.** Många liknande verktyg består mest av text, en terminal och konfigurationsfiler. Jag ville ha ett gränssnitt som alla förstår direkt, med en fjärrkontroll i telefonen och allt som hör till.
>
> **Vad Steam tycker om det.** Inget gott. Avsnitt 4 i [Steams abonnentavtal](https://store.steampowered.com/subscriber_agreement/) förbjuder automatiserade program och nämner fejkad speltid som exempel. Valve kan därför begränsa eller stänga ett konto, även utan förvarning. Enskilda spel kan dessutom ha egna regler. Använd alltså programmet bara med **ditt eget** konto och **aldrig med spel som har fuskskydd**: där kan det leda till avstängning. Upplåsning av prestationer är avstängd från början.
>
> **Ansvar och licens.** Du använder programmet på egen risk, det finns ingen garanti. Källkoden har [MIT-licensen](../../../LICENSE): du får använda, ändra och dela den så länge licenstexten följer med. Det färdiga datorprogrammet har GPLv3 på grund av fönsterbiblioteket i det. Det här projektet har ingen koppling till Valve Corporation. Steam och Steams logotyp är varumärken som tillhör Valve Corporation.
>
> **Hjälp är mycket välkommen.** Eftersom jag inte kan programmera räknas varje tips dubbelt: en bugg, en idé eller en klumpig mening, för AI:n skriver även översättningarna. Alla vägar står under [Gemenskap](#gemenskap).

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

## Hämta

| Din enhet | Den här filen från [versionssidan](https://github.com/Rheinwolf/steam-idle-automation/releases/latest) |
|---|---|
| **Windows** 10 · 11 | `…-Windows-Setup.exe` |
| **Mac** (Apple Silicon) | `…-macOS-Setup.dmg` |
| **Linux** · Steam Deck | `…-Linux-Setup.run` |
| **Android** | `…-Android.apk` |
| **iPhone · iPad** | `…-iOS-unsigned.ipa` |

Starta sedan Steam, öppna programmet och klicka på **Test (2 min)**. Visar Steam ett spel som körs så fungerar allt, och **▶ Starta** sköter resten. Programmet frågar aldrig efter ditt Steam-lösenord.

📖 [Installation](https://github.com/Rheinwolf/steam-idle-automation/wiki/sv-Installation)

# Vad det kan

<sub>Spelen, namnen och siffrorna på alla bilder är påhittade.</sub>

## ⏱ Speltid

Du sätter målet, programmet arbetar sig igenom listan: fasta timmar, den vanliga tiden för att bli klar med ett spel, eller tills det var värt sitt pris. Startar du ett spel själv lämnar det plats.

<img src="../../screenshots/sv/playtime.webp" alt="Speltid" width="100%">

📖 [Speltid](https://github.com/Rheinwolf/steam-idle-automation/wiki/sv-Playtime)

## 🏆 Prestationer

Se vad som fortfarande saknas i varje spel, och lås upp det om du vill. Du bestämmer takt och ordning, om du vill lika makligt som riktiga spelare i stället för allt inom en sekund.

<img src="../../screenshots/sv/achievements.webp" alt="Prestationer" width="100%">

📖 [Prestationer](https://github.com/Rheinwolf/steam-idle-automation/wiki/sv-Achievements)

## 🎁 Gratisspel och samlarkort

Hittar gratispaket på Steam och löser in dem i bakgrunden, inom Steams gräns. Det tipsar om gratisspel hos Epic, GOG och Prime, och samlar in samlarkort på vägen om du vill.

<img src="../../screenshots/sv/free-packages.webp" alt="Gratisspel och samlarkort" width="100%">

📖 [Free Packages](https://github.com/Rheinwolf/steam-idle-automation/wiki/sv-Free-Packages)

## 📚 Skamhögen

Allt du har köpt och aldrig rört, med tiden du skulle behöva för att bli klar med det. Bara riktiga timmar räknas, idlandet dras av. Att lura sig själv vore ju ändå fånigt.

<img src="../../screenshots/sv/library.webp" alt="Skamhögen" width="100%">

## 🎲 Spelkväll

Kryssa i vilka som spelar i kväll, så ser du vilka spel ni alla äger, vem som saknar vad och vad det kostar. Kan ni inte enas drar programmet lott.

<img src="../../screenshots/sv/friends.webp" alt="Spelkväll" width="100%">

## 📊 Statistik

Din totala speltid, din placering och dagen då du når nästa milstolpe. Härifrån öppnar du också årsöversikten, speldagboken, DLC som saknas och över ett dussin verktyg till.

<img src="../../screenshots/sv/statistics.webp" alt="Statistik" width="100%">

📖 [Extra verktyg](https://github.com/Rheinwolf/steam-idle-automation/wiki/sv-Extra-Tools)

## 📱 Android-app

Se och styr allt från soffan, hemma och på språng, krypterat och utan konto. Med widget, aviseringar och årsöversikten; den kan uppdatera sig själv.

<img src="../../screenshots/sv/android.webp" alt="Android-app" width="100%">

📖 [Telefonfjärrkontroll](https://github.com/Rheinwolf/steam-idle-automation/wiki/sv-Phone-Remote)

## 🍏 iPhone, iPad och Mac

**iPhone och iPad:** en egen app i Apples glasutseende med allt som Android-appen visar, plus Siri och liveaktiviteter. Den finns inte i App Store. Du installerar den med [Sideloadly](https://sideloadly.io/) och ditt kostnadsfria Apple-ID; Apple låter den då köras 7 dagar i taget, och Sideloadly förnyar den från datorn. Widgetar och riktiga pushnotiser förblir oftast avstängda med ett kostnadsfritt Apple-ID.

<img src="../../screenshots/sv/iphone.webp" alt="iPhone, iPad och Mac" width="100%">

**Mac:** samma program som i Windows, för Mac-datorer med Apple Silicon. Högerklicka en gång på det vid första starten och välj **Öppna**, för Apple känner inte till appen. På en Mac avslöjar Steam inte vilket spel du spelar själv, så funktionerna som väntar på det saknas där.

## 🧭 Webbläsartillägg

Visar direkt på Steams sidor hur långt ett spel har kommit, vad det är värt och om det körs. Du kan också starta och stoppa därifrån.

<img src="../../screenshots/sv/browser.webp" alt="Webbläsartillägg" width="100%">

## 🤖 AI-assistenter

Fråga Claude, ChatGPT eller andra: ”Hur långt har mitt bibliotek kommit?” De får läsa först när du slår på det, och styra först efter ett andra ja.

<img src="../../screenshots/sv/assistants.webp" alt="AI-assistenter" width="100%">

📖 [AI-assistenter (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/sv-AI-Assistants) · [Kommandorad och serverläge](https://github.com/Rheinwolf/steam-idle-automation/wiki/sv-Command-Line-and-Server)

## 🎨 Utseenden

Tio utseenden eller dina egna färger, över 1 800 typsnitt, 41 språk och 3 dialekter. Lågtyska ingår, för att vi kunde.

<img src="../../screenshots/sv/designs.webp" alt="Utseenden" width="100%">

## 🔑 Behöver jag en API-nyckel?

Nej. Utan nyckel läser programmet ditt bibliotek direkt från Steam. Med den [kostnadsfria nyckeln](https://steamcommunity.com/dev/apikey) känner det också till timmarna från dina andra enheter, om dina speluppgifter är offentliga.

📖 [Med eller utan API-nyckel?](https://github.com/Rheinwolf/steam-idle-automation/wiki/sv-Getting-Started#med-eller-utan-api-nyckel) · [Data och integritet](https://github.com/Rheinwolf/steam-idle-automation/wiki/sv-Data-and-Privacy)

# Hur allt började

Den första versionen var exakt en textrad. Det var den 13 december 2026.

**0.0.6 · Det första riktiga fönstret** · 13 december 2026

<img src="../../history/v0.0.6.webp" alt="Det första riktiga fönstret" width="100%">

**0.6.5 · Telefonappen** · 19 december 2026

<img src="../../history/v0.6.5.webp" alt="Telefonappen" width="100%">

**1.5.8 · Det nya fönstret** · 22 december 2026

<img src="../../history/v1.5.8.webp" alt="Det nya fönstret" width="100%">

**3.6.8 · Discord-servern är med** · 31 december 2026

<img src="../../history/v3.6.8.webp" alt="Discord-servern är med" width="100%">

**📜 [Hela historien med alla stora uppdateringar och bilder](HISTORY.md)** · [Färdplan](ROADMAP.md) · [Ändringslogg](CHANGELOG.md)

# Gemenskap

**[💬 Gå med i Discord-servern](https://discord.gg/tMVYPW7TgJ)**: forum för frågor, buggar och önskemål, plus varje uppdatering på ditt språk.

| 🐞 [Rapportera en bugg](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) | 💡 [Föreslå en idé](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) | 🌍 [Rätta en översättning](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) |
|---|---|---|
| 🗨️ [Starta en diskussion](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general) | ❓ [Vanliga frågor och felsökning](https://github.com/Rheinwolf/steam-idle-automation/wiki/sv-FAQ) | 🆘 [Hjälp och kontakt](SUPPORT.md) |

[Uppförandekoden](CODE_OF_CONDUCT.md) gäller. Kortversionen: var trevlig.

# För utvecklare

| 🛠️ [Bidra](CONTRIBUTING.md) | 📘 [Utvecklarguide](https://github.com/Rheinwolf/steam-idle-automation/wiki/sv-Developer-Guide) | 🔌 [Fjärr-API](../../REMOTE_API.md) |
|---|---|---|
| 🧭 [Webbläsar-API](../../BROWSER_API.md) | 🤖 [MCP](../../MCP.md) | 🔒 [Säkerhetspolicy](SECURITY.md) |
| ✍️ [Policy för kodsignering](CODE_SIGNING.md) | ♿ [Tillgänglighet](ACCESSIBILITY.md) | 📖 [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/sv-Home) |

# Licens

[MIT](../../../LICENSE) – översättningarna av den här sidan är en hjälp; den engelska versionen gäller.

Det paketerade Python-programmet innehåller också PySide6 (LGPLv3) och PySide6-Fluent-Widgets (GPLv3) och lämnas därför vidare enligt villkoren i GPLv3. Källkoden i det här arkivet förblir MIT. QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).
