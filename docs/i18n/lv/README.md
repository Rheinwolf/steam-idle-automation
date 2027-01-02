<!-- The banner is the heading. Safari gets the video, because it plays animated pictures in slow motion; GitHub serves .mov as a video, .mp4 not. All other browsers get the AVIF, and who has switched off animations the still WebP. The alternative text is for search engines and screen readers. -->
<h1 align="center"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="../../../assets/banner.webp">
  <source type="video/quicktime" srcset="../../../assets/banner.mov">
  <img src="../../../assets/banner.avif" alt="Steam Idle Automation. 32 games at once. Zero effort." width="100%">
</picture></h1>

<div align="center">

🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md) · [Bahasa Indonesia](../id/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md) · [Español (Latinoamérica)](../es-419/README.md) · [Português (Portugal)](../pt-PT/README.md) · [Bahasa Melayu](../ms/README.md) · [Čeština](../cs/README.md) · [Magyar](../hu/README.md) · [Română](../ro/README.md) · [Svenska](../sv/README.md) · [Ελληνικά](../el/README.md) · [Български](../bg/README.md) · [Dansk](../da/README.md) · [Suomi](../fi/README.md) · [Norsk bokmål](../nb/README.md) · [Hrvatski](../hr/README.md) · [Slovenčina](../sk/README.md) · [Lietuvių](../lt/README.md) · [Slovenščina](../sl/README.md) · **Latviešu** · [Eesti](../et/README.md) · [Gaeilge](../ga/README.md)

</div>

## Krājiet spēles laiku, nespēlējot

Šī programma krāj spēles laiku jūsu Steam spēlēm, **līdz 32 vienlaikus un nepalaižot nevienu no tām**. Jūs noklikšķināt uz “Sākt”, aizejat pēc kafijas, un jūsu bibliotēka tiek galā pati.

Klāt vēl nāk sasniegumi, bezmaksas spēles, kolekcijas kārtis, statistika un lietotne tālrunim. Tas viss dzīvo kārtīgā logā: bez termināļa, bez konfigurācijas failiem, bez datorzinātņu diploma.

**[⬇️ Lejupielādēt](#lejupielāde)** · **[🚀 Pirmie soļi](https://github.com/Rheinwolf/steam-idle-automation/wiki/lv-Getting-Started)** · **[📖 Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/lv-Home)** · **[💬 Discord](https://discord.gg/tMVYPW7TgJ)**

> [!IMPORTANT]
> **Lūdzu, pirms sākat, vienreiz izlasiet šo**
>
> **Kas to uzbūvēja.** Visu kodu raksta MI (Claude), neviena rindiņa nav mana. Idejas, funkcijas, dizains un testēšana nāk no manis. Es neprotu programmēt, un man tas tik un tā sagādā milzu prieku. Es to saku atklāti, lai jūs paši varētu izlemt, vai programmai uzticaties. Viss pirmkods ir šeit, un ikviens to drīkst pārbaudīt.
>
> **Kāpēc tā pastāv.** Daudzi līdzīgi rīki lielākoties ir teksts, terminālis un konfigurācijas faili. Es gribēju saskarni, ko ikviens uzreiz saprot, ar tālvadību no tālruņa un visu, kas tai pieder klāt.
>
> **Ko par to domā Steam.** Neko labu. [Steam abonēšanas līguma](https://store.steampowered.com/subscriber_agreement/) 4. punkts aizliedz automatizētas programmas un kā piemēru min viltotu spēles laiku. Tāpēc Valve var ierobežot vai slēgt kontu, pat bez brīdinājuma. Arī atsevišķām spēlēm var būt savi noteikumi. Tāpēc lietojiet programmu tikai ar **savu** kontu un **nekad ar spēlēm, kurām ir anti-cheat aizsardzība**: tur tas var beigties ar bloķēšanu. Sasniegumu atbloķēšana pēc noklusējuma ir izslēgta.
>
> **Atbildība un licence.** Programmu lietojat uz savu atbildību, garantijas nav. Pirmkodam ir [MIT licence](../../../LICENSE): drīkstat to lietot, mainīt un kopīgot, kamēr licences teksts paliek klāt. Gatavajai datora programmai tajā esošās logu bibliotēkas dēļ ir GPLv3. Šis projekts nav saistīts ar Valve Corporation. Steam un Steam logotips ir Valve Corporation preču zīmes.
>
> **Palīdzība ir ļoti gaidīta.** Tā kā es neprotu programmēt, katrs padoms skaitās divreiz: kļūda, ideja vai neveikls teikums, jo arī tulkojumus raksta MI. Visi ceļi ir sadaļā [Kopiena](#kopiena).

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

## Lejupielāde

| Jūsu ierīce | Šis fails no [laidienu lapas](https://github.com/Rheinwolf/steam-idle-automation/releases/latest) |
|---|---|
| **Windows** 10 · 11 | `…-Windows-Setup.exe` |
| **Mac** (Apple Silicon) | `…-macOS-Setup.dmg` |
| **Linux** · Steam Deck | `…-Linux-Setup.run` |
| **Android** | `…-Android.apk` |
| **iPhone · iPad** | `…-iOS-unsigned.ipa` |

Pēc tam palaidiet Steam, atveriet programmu un noklikšķiniet uz **Tests (2 min)**. Ja Steam rāda darbojošos spēli, viss strādā, un pārējo paveic **▶ Sākt**. Programma nekad neprasa jūsu Steam paroli.

📖 [Instalēšana](https://github.com/Rheinwolf/steam-idle-automation/wiki/lv-Installation)

# Ko tā prot

<sub>Spēles, vārdi un skaitļi visos attēlos ir izdomāti.</sub>

## ⏱ Spēles laiks

Jūs nosakāt mērķi, programma iziet cauri sarakstam: noteiktas stundas, parastais spēles iziešanas laiks vai tik ilgi, līdz spēle ir atpelnījusi savu cenu. Ja spēli palaižat pats, tā atbrīvo vietu.

<img src="../../screenshots/lv/playtime.webp" alt="Spēles laiks" width="100%">

📖 [Spēles laiks](https://github.com/Rheinwolf/steam-idle-automation/wiki/lv-Playtime)

## 🏆 Sasniegumi

Skatiet, kas katrai spēlei vēl trūkst, un, ja gribat, atbloķējiet to. Tempu un secību nosakāt jūs – ja vēlaties, tikpat nesteidzīgi kā īsti spēlētāji, nevis visu vienā sekundē.

<img src="../../screenshots/lv/achievements.webp" alt="Sasniegumi" width="100%">

📖 [Sasniegumi](https://github.com/Rheinwolf/steam-idle-automation/wiki/lv-Achievements)

## 🎁 Bezmaksas spēles un kolekcijas kārtis

Atrod bezmaksas Steam pakotnes un aktivizē tās fonā, ievērojot Steam ierobežojumu. Pastāsta par bezmaksas spēlēm veikalos Epic, GOG un Prime un, ja gribat, pa ceļam savāc kolekcijas kārtis.

<img src="../../screenshots/lv/free-packages.webp" alt="Bezmaksas spēles un kolekcijas kārtis" width="100%">

📖 [Bezmaksas pakotnes](https://github.com/Rheinwolf/steam-idle-automation/wiki/lv-Free-Packages)

## 📚 Kauna kaudze

Viss, ko nopirkāt un nekad neaiztikāt, ar laiku, kas vajadzīgs, lai to izietu. Skaitās tikai īstas stundas, idlošana ir atņemta. Krāpt pašam sevi tik un tā būtu muļķīgi.

<img src="../../screenshots/lv/library.webp" alt="Kauna kaudze" width="100%">

## 🎲 Spēļu vakars

Atzīmējiet, kas šovakar spēlē, un redzēsiet, kuras spēles pieder jums visiem, kam kas trūkst un cik tas maksā. Ja nevarat vienoties, programma izlozē.

<img src="../../screenshots/lv/friends.webp" alt="Spēļu vakars" width="100%">

## 📊 Statistika

Jūsu kopējais spēles laiks, jūsu rangs un diena, kad sasniegsiet nākamo robežu. No šejienes atverat arī gada pārskatu, spēļu dienasgrāmatu, trūkstošos DLC un vēl vairāk nekā duci rīku.

<img src="../../screenshots/lv/statistics.webp" alt="Statistika" width="100%">

📖 [Papildu rīki](https://github.com/Rheinwolf/steam-idle-automation/wiki/lv-Extra-Tools)

## 📱 Android lietotne

Skatiet un vadiet visu no dīvāna, mājās un ceļā, šifrēti un bez konta. Ar logrīku, paziņojumiem un gada pārskatu; tā prot sevi atjaunināt.

<img src="../../screenshots/lv/android.webp" alt="Android lietotne" width="100%">

📖 [Tālvadība no tālruņa](https://github.com/Rheinwolf/steam-idle-automation/wiki/lv-Phone-Remote)

## 🍏 iPhone, iPad un Mac

**iPhone un iPad:** sava lietotne Apple stikla izskatā ar visu, ko rāda Android lietotne, un vēl Siri un Live Activities. App Store veikalā tās nav. To instalējat ar [Sideloadly](https://sideloadly.io/) un savu bezmaksas Apple ID; Apple tad ļauj tai darboties pa 7 dienām, un Sideloadly to atjauno no datora. Logrīki un īsti push paziņojumi ar bezmaksas Apple ID lielākoties nedarbojas.

<img src="../../screenshots/lv/iphone.webp" alt="iPhone, iPad un Mac" width="100%">

**Mac:** tā pati programma kā sistēmā Windows, Mac datoriem ar Apple Silicon. Pirmajai palaišanai vienreiz noklikšķiniet uz tās ar labo pogu un izvēlieties **Open**, jo Apple programmu nepazīst. Mac datorā Steam neatklāj, kuru spēli spēlējat pats, tāpēc funkcijas, kas to gaida, tur trūkst.

## 🧭 Pārlūka paplašinājums

Tieši Steam lapās rāda, cik tālu ir spēle, cik tā vērta un vai tā darbojas. Sākt un apturēt varat arī no turienes.

<img src="../../screenshots/lv/browser.webp" alt="Pārlūka paplašinājums" width="100%">

## 🤖 MI palīgi

Pajautājiet Claude, ChatGPT vai citiem: “Cik tālu ir mana bibliotēka?” Lasīt tie drīkst tikai tad, kad to ieslēdzat, bet vadīt – tikai pēc otrā “jā”.

<img src="../../screenshots/lv/assistants.webp" alt="MI palīgi" width="100%">

📖 [MI palīgi (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/lv-AI-Assistants) · [Komandrinda un servera režīms](https://github.com/Rheinwolf/steam-idle-automation/wiki/lv-Command-Line-and-Server)

## 🎨 Izskats

Desmit dizaini vai savas krāsas, vairāk nekā 1800 fontu, 41 valodas un 3 dialekti. Arī lejasvācu, jo kāpēc gan ne.

<img src="../../screenshots/lv/designs.webp" alt="Izskats" width="100%">

## 🔑 Vai man vajag API atslēgu?

Nē. Bez atslēgas programma jūsu bibliotēku nolasa tieši no Steam. Ar [bezmaksas atslēgu](https://steamcommunity.com/dev/apikey) tā zina arī stundas no citām jūsu ierīcēm, ja jūsu spēļu informācija ir publiska.

📖 [Ar API atslēgu vai bez tās?](https://github.com/Rheinwolf/steam-idle-automation/wiki/lv-Getting-Started#ar-api-atslēgu-vai-bez) · [Dati un privātums](https://github.com/Rheinwolf/steam-idle-automation/wiki/lv-Data-and-Privacy)

# Kā viss sākās

Pirmā versija bija tieši viena teksta rinda. Tas bija 2026. gada 13. decembrī.

**0.0.6 · Pirmais īstais logs** · 2026. gada 13. decembris

<img src="../../history/v0.0.6.webp" alt="Pirmais īstais logs" width="100%">

**0.6.5 · Tālruņa lietotne** · 2026. gada 19. decembris

<img src="../../history/v0.6.5.webp" alt="Tālruņa lietotne" width="100%">

**1.5.8 · Jaunais logs** · 2026. gada 22. decembris

<img src="../../history/v1.5.8.webp" alt="Jaunais logs" width="100%">

**3.6.8 · Pievienojas Discord serveris** · 2026. gada 31. decembris

<img src="../../history/v3.6.8.webp" alt="Pievienojas Discord serveris" width="100%">

**📜 [Viss stāsts ar visiem lielajiem atjauninājumiem un attēliem](HISTORY.md)** · [Ceļvedis](ROADMAP.md) · [Izmaiņu žurnāls](CHANGELOG.md)

# Kopiena

**[💬 Pievienojieties Discord serverim](https://discord.gg/tMVYPW7TgJ)**: forumi jautājumiem, kļūdām un vēlmēm, kā arī katrs atjauninājums jūsu valodā.

| 🐞 [Ziņot par kļūdu](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) | 💡 [Ieteikt ideju](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) | 🌍 [Labot tulkojumu](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) |
|---|---|---|
| 🗨️ [Sākt diskusiju](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general) | ❓ [BUJ un problēmu novēršana](https://github.com/Rheinwolf/steam-idle-automation/wiki/lv-FAQ) | 🆘 [Palīdzība un saziņa](SUPPORT.md) |

Ir spēkā [rīcības kodekss](CODE_OF_CONDUCT.md). Īsumā: esiet jauki.

# Izstrādātājiem

| 🛠️ [Kā piedalīties](CONTRIBUTING.md) | 📘 [Izstrādātāja rokasgrāmata](https://github.com/Rheinwolf/steam-idle-automation/wiki/lv-Developer-Guide) | 🔌 [Tālvadības API](../../REMOTE_API.md) |
|---|---|---|
| 🧭 [Pārlūka API](../../BROWSER_API.md) | 🤖 [MCP](../../MCP.md) | 🔒 [Drošības politika](SECURITY.md) |
| ✍️ [Koda parakstīšanas politika](CODE_SIGNING.md) | ♿ [Piekļūstamība](ACCESSIBILITY.md) | 📖 [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/lv-Home) |

# Licence

[MIT](../../../LICENSE) – šīs lapas tulkojumi ir ērtībai; noteicošā ir angļu versija.

Sapakotā Python programma satur arī PySide6 (LGPLv3) un PySide6-Fluent-Widgets (GPLv3), tāpēc tā tiek nodota tālāk saskaņā ar GPLv3 noteikumiem. Pirmkodam šajā repozitorijā paliek MIT. QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).
