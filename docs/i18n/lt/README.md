<!-- The banner is the heading. Safari gets the video, because it plays animated pictures in slow motion; GitHub serves .mov as a video, .mp4 not. All other browsers get the AVIF, and who has switched off animations the still WebP. The alternative text is for search engines and screen readers. -->
<h1 align="center"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="../../../assets/banner.webp">
  <source type="video/quicktime" srcset="../../../assets/banner.mov">
  <img src="../../../assets/banner.avif" alt="Steam Idle Automation. 32 games at once. Zero effort." width="100%">
</picture></h1>

<div align="center">

🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md) · [Bahasa Indonesia](../id/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md) · [Español (Latinoamérica)](../es-419/README.md) · [Português (Portugal)](../pt-PT/README.md) · [Bahasa Melayu](../ms/README.md) · [Čeština](../cs/README.md) · [Magyar](../hu/README.md) · [Română](../ro/README.md) · [Svenska](../sv/README.md) · [Ελληνικά](../el/README.md) · [Български](../bg/README.md) · [Dansk](../da/README.md) · [Suomi](../fi/README.md) · [Norsk bokmål](../nb/README.md) · [Hrvatski](../hr/README.md) · [Slovenčina](../sk/README.md) · **Lietuvių** · [Slovenščina](../sl/README.md) · [Latviešu](../lv/README.md) · [Eesti](../et/README.md) · [Gaeilge](../ga/README.md)

</div>

## Rinkite žaidimo laiką nežaisdami

Ši programa renka žaidimo laiką jūsų Steam žaidimams, **iki 32 vienu metu ir nepaleisdama nė vieno iš jų**. Paspaudžiate „Paleisti“, pasiimate kavos, o biblioteka darbuojasi pati.

Dar yra pasiekimai, nemokami žaidimai, kolekcinės kortelės, statistika ir programėlė telefonui. Visa tai telpa tikrame lange: jokio terminalo, jokių konfigūracijos failų, jokio informatikos diplomo.

**[⬇️ Atsisiųsti](#atsisiųsti)** · **[🚀 Pirmieji žingsniai](https://github.com/Rheinwolf/steam-idle-automation/wiki/lt-Getting-Started)** · **[📖 Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/lt-Home)** · **[💬 Discord](https://discord.gg/tMVYPW7TgJ)**

> [!IMPORTANT]
> **Prieš pradėdami kartą tai perskaitykite**
>
> **Kas tai sukūrė.** Visą kodą rašo DI (Claude), nė viena eilutė nėra mano. Idėjos, funkcijos, dizainas ir bandymai yra mano. Programuoti nemoku, bet vis tiek nepaprastai tuo mėgaujuosi. Sakau tai atvirai, kad patys nuspręstumėte, ar pasitikite programa. Visas pirminis kodas yra čia, ir kiekvienas gali jį patikrinti.
>
> **Kodėl ji yra.** Daug panašių įrankių – tai daugiausia tekstas, terminalas ir konfigūracijos failai. Norėjau sąsajos, kurią kiekvienas iškart supranta, su valdymu telefonu ir viskuo, kas prie to priklauso.
>
> **Ką apie tai mano Steam.** Nieko gero. [Steam abonento sutarties](https://store.steampowered.com/subscriber_agreement/) 4 skyrius draudžia automatizuotas programas ir kaip pavyzdį mini suklastotą žaidimo laiką. Todėl Valve gali apriboti arba uždaryti paskyrą, net be įspėjimo. Atskiri žaidimai irgi gali turėti savo taisykles. Taigi programą naudokite tik su **savo** paskyra ir **niekada su žaidimais, turinčiais anti-cheat apsaugą**: ten tai gali baigtis blokavimu. Pasiekimų atrakinimas iš pradžių išjungtas.
>
> **Atsakomybė ir licencija.** Programą naudojate savo rizika, garantijos nėra. Pirminiam kodui galioja [MIT licencija](../../../LICENSE): galite jį naudoti, keisti ir platinti, jei kartu lieka licencijos tekstas. Baigtai kompiuterio programai dėl joje esančios langų bibliotekos galioja GPLv3. Šis projektas nesusijęs su Valve Corporation. Steam ir Steam logotipas yra Valve Corporation prekių ženklai.
>
> **Pagalba labai laukiama.** Kadangi programuoti nemoku, kiekviena užuomina verta dvigubai: klaida, idėja ar nevykęs sakinys, nes vertimus irgi rašo DI. Visi keliai surašyti skyriuje [Bendruomenė](#bendruomenė).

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

## Atsisiųsti

| Jūsų įrenginys | Šis failas iš [leidimo puslapio](https://github.com/Rheinwolf/steam-idle-automation/releases/latest) |
|---|---|
| **Windows** 10 · 11 | `…-Windows-Setup.exe` |
| **Mac** (Apple Silicon) | `…-macOS-Setup.dmg` |
| **Linux** · Steam Deck | `…-Linux-Setup.run` |
| **Android** | `…-Android.apk` |
| **iPhone · iPad** | `…-iOS-unsigned.ipa` |

Tada paleiskite Steam, atidarykite programą ir spustelėkite **Bandyti (2 min.)**. Jei Steam rodo veikiantį žaidimą, viskas veikia, o **▶ Paleisti** padaro visa kita. Jūsų Steam slaptažodžio programa niekada neklausia.

📖 [Diegimas](https://github.com/Rheinwolf/steam-idle-automation/wiki/lt-Installation)

# Ką moka

<sub>Žaidimai, vardai ir skaičiai visuose paveikslėliuose išgalvoti.</sub>

## ⏱ Žaidimo laikas

Jūs nustatote tikslą, programa eina per sąrašą: fiksuotos valandos, įprastas žaidimo perėjimo laikas arba kol žaidimas atsiperka. Jei žaidimą paleidžiate patys, ji užleidžia vietą.

<img src="../../screenshots/lt/playtime.webp" alt="Žaidimo laikas" width="100%">

📖 [Žaidimo laikas](https://github.com/Rheinwolf/steam-idle-automation/wiki/lt-Playtime)

## 🏆 Pasiekimai

Pamatykite, ko kiekvienam žaidimui dar trūksta, ir, jei norite, atrakinkite. Tempą ir tvarką renkatės patys, jei patinka – taip neskubant, kaip tikri žaidėjai, o ne viską per vieną sekundę.

<img src="../../screenshots/lt/achievements.webp" alt="Pasiekimai" width="100%">

📖 [Pasiekimai](https://github.com/Rheinwolf/steam-idle-automation/wiki/lt-Achievements)

## 🎁 Nemokami žaidimai ir kolekcinės kortelės

Randa nemokamus Steam paketus ir pasiima juos fone, neviršydama Steam ribos. Ji praneša apie nemokamus žaidimus Epic, GOG ir Prime, o jei norite, pakeliui renka kolekcines korteles.

<img src="../../screenshots/lt/free-packages.webp" alt="Nemokami žaidimai ir kolekcinės kortelės" width="100%">

📖 [Nemokami paketai](https://github.com/Rheinwolf/steam-idle-automation/wiki/lt-Free-Packages)

## 📚 Gėdos krūva

Viskas, ką pirkote ir niekada nelietėte, su laiku, kurio reikėtų pereiti. Skaičiuojamos tik tikros valandos, idlinimas atimamas. Apgaudinėti save juk būtų kvaila.

<img src="../../screenshots/lt/library.webp" alt="Gėdos krūva" width="100%">

## 🎲 Žaidimų vakaras

Pažymėkite, kas šįvakar žaidžia, ir pamatysite, kuriuos žaidimus turite visi, kam ko trūksta ir kiek tai kainuoja. Jei nesusitariate, programa traukia burtus.

<img src="../../screenshots/lt/friends.webp" alt="Žaidimų vakaras" width="100%">

## 📊 Statistika

Bendras jūsų žaidimo laikas, reitingas ir diena, kurią pasieksite kitą ribą. Iš čia atsidaro ir metų apžvalga, žaidimų dienoraštis, trūkstami DLC ir dar per tuziną įrankių.

<img src="../../screenshots/lt/statistics.webp" alt="Statistika" width="100%">

📖 [Papildomi įrankiai](https://github.com/Rheinwolf/steam-idle-automation/wiki/lt-Extra-Tools)

## 📱 Android programėlė

Matykite ir valdykite viską nuo sofos, namuose ir kitur, užšifruotai ir be paskyros. Su valdikliu, pranešimais ir metų apžvalga; ji gali atsinaujinti pati.

<img src="../../screenshots/lt/android.webp" alt="Android programėlė" width="100%">

📖 [Valdymas telefonu](https://github.com/Rheinwolf/steam-idle-automation/wiki/lt-Phone-Remote)

## 🍏 iPhone, iPad ir Mac

**iPhone ir iPad:** atskira programėlė su Apple stiklo išvaizda ir viskuo, ką rodo Android programėlė, be to, su Siri ir Live Activities. App Store jos nėra. Įdiegiate ją su [Sideloadly](https://sideloadly.io/) ir savo nemokamu Apple ID; Apple tada leidžia jai veikti po 7 dienas, o Sideloadly ją pratęsia iš kompiuterio. Valdikliai ir tikri push pranešimai su nemokamu Apple ID dažniausiai neveikia.

<img src="../../screenshots/lt/iphone.webp" alt="iPhone, iPad ir Mac" width="100%">

**Mac:** ta pati programa kaip sistemoje Windows, skirta Mac su Apple Silicon. Pirmą kartą paleisdami spustelėkite ją dešiniuoju mygtuku ir pasirinkite **Open**, nes Apple programos nepažįsta. Mac kompiuteryje Steam neatskleidžia, kurį žaidimą žaidžiate patys, todėl funkcijų, kurios to laukia, ten nėra.

## 🧭 Naršyklės plėtinys

Tiesiai Steam puslapiuose rodo, kiek pažengęs žaidimas, kiek jis vertas ir ar veikia. Iš ten galima ir paleisti bei sustabdyti.

<img src="../../screenshots/lt/browser.webp" alt="Naršyklės plėtinys" width="100%">

## 🤖 DI asistentai

Paklauskite Claude, ChatGPT ar kitų: „Kiek pažengusi mano biblioteka?“ Skaityti jie gali tik jums tai įjungus, o valdyti – tik po antro „taip“.

<img src="../../screenshots/lt/assistants.webp" alt="DI asistentai" width="100%">

📖 [DI asistentai (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/lt-AI-Assistants) · [Komandų eilutė ir serverio režimas](https://github.com/Rheinwolf/steam-idle-automation/wiki/lt-Command-Line-and-Server)

## 🎨 Išvaizda

Dešimt dizainų arba savos spalvos, per 1 800 šriftų, 41 kalbos ir 3 tarmės. Su žemaičių vokiečių kalba, nes kodėl gi ne.

<img src="../../screenshots/lt/designs.webp" alt="Išvaizda" width="100%">

## 🔑 Ar man reikia API rakto?

Ne. Be rakto programa skaito jūsų biblioteką tiesiai iš Steam. Su [nemokamu raktu](https://steamcommunity.com/dev/apikey) ji žino ir valandas iš kitų jūsų įrenginių, jei jūsų žaidimų informacija vieša.

📖 [Su API raktu ar be jo?](https://github.com/Rheinwolf/steam-idle-automation/wiki/lt-Getting-Started#su-api-raktu-ar-be-jo) · [Duomenys ir privatumas](https://github.com/Rheinwolf/steam-idle-automation/wiki/lt-Data-and-Privacy)

# Kaip viskas prasidėjo

Pirmoji versija buvo lygiai viena teksto eilutė. Tai nutiko 2026 m. gruodžio 13 d.

**0.0.6 · Pirmasis tikras langas** · 2026 m. gruodžio 13 d.

<img src="../../history/v0.0.6.webp" alt="Pirmasis tikras langas" width="100%">

**0.6.5 · Telefono programėlė** · 2026 m. gruodžio 19 d.

<img src="../../history/v0.6.5.webp" alt="Telefono programėlė" width="100%">

**1.5.8 · Naujasis langas** · 2026 m. gruodžio 22 d.

<img src="../../history/v1.5.8.webp" alt="Naujasis langas" width="100%">

**3.6.8 · Prisijungia Discord serveris** · 2026 m. gruodžio 31 d.

<img src="../../history/v3.6.8.webp" alt="Prisijungia Discord serveris" width="100%">

**📜 [Visa istorija su visais dideliais naujinimais ir paveikslėliais](HISTORY.md)** · [Planas](ROADMAP.md) · [Pakeitimų sąrašas](CHANGELOG.md)

# Bendruomenė

**[💬 Prisijunkite prie Discord serverio](https://discord.gg/tMVYPW7TgJ)**: forumai klausimams, klaidoms ir pageidavimams, be to, kiekvienas naujinimas jūsų kalba.

| 🐞 [Pranešti apie klaidą](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) | 💡 [Pasiūlyti idėją](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) | 🌍 [Pataisyti vertimą](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) |
|---|---|---|
| 🗨️ [Pradėti diskusiją](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general) | ❓ [DUK ir trikčių šalinimas](https://github.com/Rheinwolf/steam-idle-automation/wiki/lt-FAQ) | 🆘 [Pagalba ir kontaktai](SUPPORT.md) |

Galioja [elgesio kodeksas](CODE_OF_CONDUCT.md). Trumpai: būkite malonūs.

# Kūrėjams

| 🛠️ [Prisidėti](CONTRIBUTING.md) | 📘 [Kūrėjo vadovas](https://github.com/Rheinwolf/steam-idle-automation/wiki/lt-Developer-Guide) | 🔌 [Nuotolinė API](../../REMOTE_API.md) |
|---|---|---|
| 🧭 [Naršyklės API](../../BROWSER_API.md) | 🤖 [MCP](../../MCP.md) | 🔒 [Saugumo politika](SECURITY.md) |
| ✍️ [Kodo pasirašymo politika](CODE_SIGNING.md) | ♿ [Prieinamumas](ACCESSIBILITY.md) | 📖 [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/lt-Home) |

# Licencija

[MIT](../../../LICENSE) – šio puslapio vertimai pateikiami patogumui; galioja angliška versija.

Supakuotoje Python programoje taip pat yra PySide6 (LGPLv3) ir PySide6-Fluent-Widgets (GPLv3), todėl ji platinama GPLv3 sąlygomis. Šios saugyklos pirminiam kodui ir toliau galioja MIT. QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).
