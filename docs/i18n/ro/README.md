<!-- The banner is the heading. Safari gets the video, because it plays animated pictures in slow motion; GitHub serves .mov as a video, .mp4 not. All other browsers get the AVIF, and who has switched off animations the still WebP. The alternative text is for search engines and screen readers. -->
<h1 align="center"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="../../../assets/banner.webp">
  <source type="video/quicktime" srcset="../../../assets/banner.mov">
  <img src="../../../assets/banner.avif" alt="Steam Idle Automation. 32 de jocuri deodată. Zero efort." width="100%">
</picture></h1>

<div align="center">

🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md) · [Bahasa Indonesia](../id/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md) · [Español (Latinoamérica)](../es-419/README.md) · [Português (Portugal)](../pt-PT/README.md) · [Bahasa Melayu](../ms/README.md) · [Čeština](../cs/README.md) · [Magyar](../hu/README.md) · **Română** · [Svenska](../sv/README.md) · [Ελληνικά](../el/README.md) · [Български](../bg/README.md) · [Dansk](../da/README.md) · [Suomi](../fi/README.md) · [Norsk bokmål](../nb/README.md) · [Hrvatski](../hr/README.md) · [Slovenčina](../sk/README.md) · [Lietuvių](../lt/README.md) · [Slovenščina](../sl/README.md) · [Latviešu](../lv/README.md) · [Eesti](../et/README.md) · [Gaeilge](../ga/README.md)

</div>

## Adună timp de joc fără să joci

Acest program adună timp de joc pentru jocurile tale Steam, **până la 32 deodată și fără să pornească vreunul**. Apeși Pornește, îți iei o cafea, iar biblioteca se descurcă singură.

Pe lângă asta vin realizări, jocuri gratuite, cartonașe de schimb, statistici și o aplicație pentru telefon. Totul stă într-o fereastră adevărată: fără terminal, fără fișiere de configurare, fără facultate de informatică.

**[⬇️ Descărcare](#descărcare)** · **[🚀 Primii pași](https://github.com/Rheinwolf/steam-idle-automation/wiki/ro-Getting-Started)** · **[📖 Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/ro-Home)** · **[💬 Discord](https://discord.gg/tMVYPW7TgJ)**

> [!IMPORTANT]
> **Citește asta o dată înainte să începi**
>
> **Cine a construit asta.** O AI (Claude) scrie tot codul, niciun rând nu este al meu. Ideile, funcțiile, designul și testarea vin de la mine. Nu știu să programez și totuși îmi place enorm. O spun deschis, ca să poți hotărî singur dacă ai încredere în program. Tot codul sursă este aici și oricine îl poate verifica.
>
> **De ce există.** Multe instrumente asemănătoare sunt mai ales text, un terminal și fișiere de configurare. Eu am vrut o interfață pe care o înțelege oricine imediat, cu telecomandă pe telefon și tot ce ține de ea.
>
> **Ce crede Steam despre asta.** Nimic bun. Secțiunea 4 din [Acordul de abonare Steam](https://store.steampowered.com/subscriber_agreement/) interzice programele automate și dă ca exemplu timpul de joc falsificat. Valve poate deci să restricționeze sau să închidă un cont, chiar și fără avertisment. Și unele jocuri pot avea propriile reguli. Așa că folosește programul doar cu **propriul** tău cont și **niciodată cu jocuri care au protecție antitrișare**: acolo poate duce la blocare. Deblocarea realizărilor este oprită implicit.
>
> **Răspundere și licență.** Folosești programul pe propriul risc, nu există garanție. Codul sursă este sub [licența MIT](../../../LICENSE): îl poți folosi, modifica și distribui cât timp textul licenței rămâne alături. Programul gata făcut pentru PC este sub GPLv3, din cauza bibliotecii de ferestre din el. Acest proiect nu este afiliat cu Valve Corporation. Steam și sigla Steam sunt mărci ale Valve Corporation.
>
> **Ajutorul este foarte binevenit.** Pentru că nu știu să programez, fiecare indiciu contează dublu: o eroare, o idee sau o frază stângace, fiindcă și traducerile le scrie AI-ul. Toate căile sunt la [Comunitate](#comunitate).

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

## Descărcare

| Dispozitivul tău | Acest fișier de pe [pagina versiunilor](https://github.com/Rheinwolf/steam-idle-automation/releases/latest) |
|---|---|
| **Windows** 10 · 11 | `…-Windows-Setup.exe` |
| **Mac** (Apple Silicon) | `…-macOS-Setup.dmg` |
| **Linux** · Steam Deck | `…-Linux-Setup.run` |
| **Android** | `…-Android.apk` |
| **iPhone · iPad** | `…-iOS-unsigned.ipa` |

Apoi pornește Steam, deschide programul și apasă **Test (2 min)**. Dacă Steam arată un joc pornit, totul funcționează, iar **▶ Pornește** face restul. Programul nu îți cere niciodată parola Steam.

📖 [Instalare](https://github.com/Rheinwolf/steam-idle-automation/wiki/ro-Installation)

# Ce poate

<sub>Jocurile, numele și numerele din toate imaginile sunt inventate.</sub>

## ⏱ Timp de joc

Tu stabilești ținta, programul ia lista la rând: ore fixe, timpul obișnuit de terminare a unui joc sau până când și-a meritat prețul. Dacă pornești tu un joc, îi face loc.

<img src="../../screenshots/ro/playtime.webp" alt="Timp de joc" width="100%">

📖 [Timp de joc](https://github.com/Rheinwolf/steam-idle-automation/wiki/ro-Playtime)

## 🏆 Realizări

Vezi ce îi mai lipsește fiecărui joc și deblochează, dacă vrei. Tu hotărăști ritmul și ordinea, la nevoie la fel de tihnit ca jucătorii adevărați, nu totul într-o secundă.

<img src="../../screenshots/ro/achievements.webp" alt="Realizări" width="100%">

📖 [Realizări](https://github.com/Rheinwolf/steam-idle-automation/wiki/ro-Achievements)

## 🎁 Jocuri gratuite și cartonașe de schimb

Găsește pachete Steam gratuite și le revendică în fundal, în limita Steam. Îți spune despre jocurile gratuite de la Epic, GOG și Prime și, dacă vrei, adună pe drum și cartonașe de schimb.

<img src="../../screenshots/ro/free-packages.webp" alt="Jocuri gratuite și cartonașe de schimb" width="100%">

📖 [Pachete gratuite](https://github.com/Rheinwolf/steam-idle-automation/wiki/ro-Free-Packages)

## 📚 Mormanul rușinii

Tot ce ai cumpărat și nu ai atins niciodată, cu timpul de care ai avea nevoie ca să termini. Contează doar orele adevărate, idle-ul se scade. Să te păcălești singur ar fi oricum caraghios.

<img src="../../screenshots/ro/library.webp" alt="Mormanul rușinii" width="100%">

## 🎲 Seară de jocuri

Bifează cine joacă în seara asta și vezi ce jocuri aveți cu toții, cui îi lipsește ce și cât costă. Dacă nu vă înțelegeți, programul trage la sorți.

<img src="../../screenshots/ro/friends.webp" alt="Seară de jocuri" width="100%">

## 📊 Statistici

Timpul tău de joc total, rangul tău și ziua în care atingi următorul prag. De aici deschizi și retrospectiva anului, jurnalul de joc, DLC-urile lipsă și încă peste o duzină de instrumente.

<img src="../../screenshots/ro/statistics.webp" alt="Statistici" width="100%">

📖 [Instrumente suplimentare](https://github.com/Rheinwolf/steam-idle-automation/wiki/ro-Extra-Tools)

## 📱 Aplicația Android

Vezi și controlezi totul de pe canapea, acasă și pe drum, criptat și fără cont. Cu widget, notificări și retrospectiva anului; se poate actualiza singură.

<img src="../../screenshots/ro/android.webp" alt="Aplicația Android" width="100%">

📖 [Telecomandă de pe telefon](https://github.com/Rheinwolf/steam-idle-automation/wiki/ro-Phone-Remote)

## 🍏 iPhone, iPad și Mac

**iPhone și iPad:** o aplicație proprie în aspectul de sticlă Apple, cu tot ce arată aplicația Android, plus Siri și activități live. Nu este în App Store. O instalezi cu [Sideloadly](https://sideloadly.io/) și Apple ID-ul tău gratuit; Apple o lasă apoi să ruleze câte 7 zile, iar Sideloadly o reînnoiește de pe PC. Widgeturile și notificările push adevărate rămân de obicei oprite cu un Apple ID gratuit.

<img src="../../screenshots/ro/iphone.webp" alt="iPhone, iPad și Mac" width="100%">

**Mac:** același program ca pe Windows, pentru Mac-uri cu Apple Silicon. La prima pornire, dă o dată clic dreapta pe el și alege **Open**, pentru că Apple nu cunoaște aplicația. Pe Mac, Steam nu spune ce joc joci chiar tu, așa că funcțiile care așteaptă asta lipsesc acolo.

## 🧭 Extensie de browser

Arată direct pe paginile Steam cât de departe este un joc, cât valorează și dacă rulează. Îl poți porni și opri și de acolo.

<img src="../../screenshots/ro/browser.webp" alt="Extensie de browser" width="100%">

## 🤖 Asistenți AI

Întreabă-l pe Claude, ChatGPT sau pe alții: „Cât de departe este biblioteca mea?” Au voie să citească doar după ce pornești asta și să controleze abia după un al doilea da.

<img src="../../screenshots/ro/assistants.webp" alt="Asistenți AI" width="100%">

📖 [Asistenți AI (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/ro-AI-Assistants) · [Linie de comandă și mod server](https://github.com/Rheinwolf/steam-idle-automation/wiki/ro-Command-Line-and-Server)

## 🎨 Aspect

Zece designuri sau propriile tale culori, peste 1.800 de fonturi, 41 de limbi și 3 dialecte. Inclusiv germana de jos, pentru că se putea.

<img src="../../screenshots/ro/designs.webp" alt="Aspect" width="100%">

## 🔑 Am nevoie de o cheie API?

Nu. Fără cheie, programul îți citește biblioteca direct din Steam. Cu [cheia gratuită](https://steamcommunity.com/dev/apikey) știe și orele de pe celelalte dispozitive ale tale, dacă detaliile tale despre jocuri sunt publice.

📖 [Cu sau fără cheie API?](https://github.com/Rheinwolf/steam-idle-automation/wiki/ro-Getting-Started#cu-sau-fără-cheie-api) · [Date și confidențialitate](https://github.com/Rheinwolf/steam-idle-automation/wiki/ro-Data-and-Privacy)

# Cum a început totul

Prima versiune era exact un rând de text. Asta a fost pe 13 decembrie 2026.

**0.0.6 · Prima fereastră adevărată** · 13 decembrie 2026

<img src="../../history/v0.0.6.webp" alt="Prima fereastră adevărată" width="100%">

**0.6.5 · Aplicația de telefon** · 19 decembrie 2026

<img src="../../history/v0.6.5.webp" alt="Aplicația de telefon" width="100%">

**1.5.8 · Noua fereastră** · 22 decembrie 2026

<img src="../../history/v1.5.8.webp" alt="Noua fereastră" width="100%">

**3.6.8 · Se alătură serverul Discord** · 31 decembrie 2026

<img src="../../history/v3.6.8.webp" alt="Se alătură serverul Discord" width="100%">

**📜 [Toată povestea cu toate actualizările mari și cu imagini](HISTORY.md)** · [Foaie de parcurs](ROADMAP.md) · [Jurnalul modificărilor](CHANGELOG.md)

# Comunitate

**[💬 Vino pe serverul Discord](https://discord.gg/tMVYPW7TgJ)**: forumuri pentru întrebări, erori și dorințe, plus fiecare actualizare în limba ta.

| 🐞 [Raportează o eroare](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) | 💡 [Propune o idee](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) | 🌍 [Corectează o traducere](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) |
|---|---|---|
| 🗨️ [Începe o discuție](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general) | ❓ [Întrebări frecvente și depanare](https://github.com/Rheinwolf/steam-idle-automation/wiki/ro-FAQ) | 🆘 [Ajutor și contact](SUPPORT.md) |

Este valabil [codul de conduită](CODE_OF_CONDUCT.md). Pe scurt: poartă-te frumos.

# Pentru dezvoltatori

| 🛠️ [Contribuții](CONTRIBUTING.md) | 📘 [Ghidul dezvoltatorului](https://github.com/Rheinwolf/steam-idle-automation/wiki/ro-Developer-Guide) | 🔌 [API-ul telecomenzii](../../REMOTE_API.md) |
|---|---|---|
| 🧭 [API-ul pentru browser](../../BROWSER_API.md) | 🤖 [MCP](../../MCP.md) | 🔒 [Politica de securitate](SECURITY.md) |
| ✍️ [Politica de semnare a codului](CODE_SIGNING.md) | ♿ [Accesibilitate](ACCESSIBILITY.md) | 📖 [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/ro-Home) |

# Licență

[MIT](../../../LICENSE) – traducerile acestei pagini sunt oferite pentru comoditate; contează versiunea în engleză.

Programul Python împachetat conține și PySide6 (LGPLv3) și PySide6-Fluent-Widgets (GPLv3) și de aceea este distribuit sub termenii GPLv3. Codul sursă din acest depozit rămâne MIT. QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).
