<!-- The banner is the heading. Safari gets the video, because it plays animated pictures in slow motion; GitHub serves .mov as a video, .mp4 not. All other browsers get the AVIF, and who has switched off animations the still WebP. The alternative text is for search engines and screen readers. -->
<h1 align="center"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="../../../assets/banner.webp">
  <source type="video/quicktime" srcset="../../../assets/banner.mov">
  <img src="../../../assets/banner.avif" alt="Steam Idle Automation. 32 games at once. Zero effort." width="100%">
</picture></h1>

<div align="center">

🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md) · [Bahasa Indonesia](../id/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md) · [Español (Latinoamérica)](../es-419/README.md) · [Português (Portugal)](../pt-PT/README.md) · [Bahasa Melayu](../ms/README.md) · [Čeština](../cs/README.md) · [Magyar](../hu/README.md) · [Română](../ro/README.md) · [Svenska](../sv/README.md) · [Ελληνικά](../el/README.md) · [Български](../bg/README.md) · [Dansk](../da/README.md) · [Suomi](../fi/README.md) · [Norsk bokmål](../nb/README.md) · [Hrvatski](../hr/README.md) · **Slovenčina** · [Lietuvių](../lt/README.md) · [Slovenščina](../sl/README.md) · [Latviešu](../lv/README.md) · [Eesti](../et/README.md) · [Gaeilge](../ga/README.md)

</div>

## Zbierajte herný čas bez hrania

Tento program zbiera herný čas pre vaše hry na Steame, **až pre 32 naraz a bez spustenia jedinej z nich**. Kliknete na Spustiť, zájdete si po kávu a vaša knižnica sa odpracuje sama.

K tomu achievementy, bezplatné hry, zberateľské karty, štatistiky a aplikácia do telefónu. Všetko býva v poriadnom okne: žiadny terminál, žiadne konfiguračné súbory, žiadny diplom z informatiky.

**[⬇️ Stiahnuť](#stiahnuť)** · **[🚀 Prvé kroky](https://github.com/Rheinwolf/steam-idle-automation/wiki/sk-Getting-Started)** · **[📖 Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/sk-Home)** · **[💬 Discord](https://discord.gg/tMVYPW7TgJ)**

> [!IMPORTANT]
> **Skôr než začnete, prečítajte si, prosím, toto**
>
> **Kto to postavil.** Všetok kód píše umelá inteligencia (Claude), ani jeden riadok nie je odo mňa. Odo mňa sú nápady, funkcie, dizajn a testovanie. Programovať neviem a aj tak ma to nesmierne baví. Hovorím to otvorene, aby ste sa mohli sami rozhodnúť, či programu dôverujete. Celý zdrojový kód je tu a skontrolovať ho smie každý.
>
> **Prečo existuje.** Mnohé podobné nástroje sú najmä text, terminál a konfiguračné súbory. Cieľom bolo rozhranie, ktorému hneď rozumie každý, s ovládaním z telefónu a so všetkým, čo k tomu patrí.
>
> **Čo si o tom myslí Steam.** Nič dobré. Oddiel 4 [Zmluvy so Steam predplatiteľom](https://store.steampowered.com/subscriber_agreement/) zakazuje automatizované programy a ako príklad uvádza predstieraný herný čas. Valve preto môže účet obmedziť alebo zrušiť, aj bez varovania. Vlastné pravidlá môžu mať aj jednotlivé hry. Používajte preto program len so **svojím vlastným** účtom a **nikdy s hrami, ktoré majú ochranu proti podvádzaniu**: tam to môže skončiť banom. Odomykanie achievementov je predvolene vypnuté.
>
> **Zodpovednosť a licencia.** Program používate na vlastné riziko, záruka neexistuje. Zdrojový kód je pod [licenciou MIT](../../../LICENSE): smiete ho používať, meniť a šíriť, kým pri ňom zostane text licencie. Hotový program pre PC je kvôli knižnici okien vnútri pod GPLv3. Tento projekt nie je spojený so spoločnosťou Valve Corporation. Steam a logo Steam sú ochranné známky spoločnosti Valve Corporation.
>
> **Pomoc je veľmi vítaná.** Keďže neviem programovať, každý podnet sa ráta dvakrát: chyba, nápad alebo neohrabaná veta, lebo aj preklady píše umelá inteligencia. Všetky cesty sú v časti [Komunita](#komunita).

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

## Stiahnuť

| Vaše zariadenie | Tento súbor zo [stránky vydania](https://github.com/Rheinwolf/steam-idle-automation/releases/latest) |
|---|---|
| **Windows** 10 · 11 | `…-Windows-Setup.exe` |
| **Mac** (Apple Silicon) | `…-macOS-Setup.dmg` |
| **Linux** · Steam Deck | `…-Linux-Setup.run` |
| **Android** | `…-Android.apk` |
| **iPhone · iPad** | `…-iOS-unsigned.ipa` |

Potom spustite Steam, otvorte program a kliknite na **Test (2 min)**. Ak Steam ukáže bežiacu hru, všetko funguje a o zvyšok sa postará **▶ Spustiť**. Program sa nikdy nepýta na vaše heslo do Steamu.

📖 [Inštalácia](https://github.com/Rheinwolf/steam-idle-automation/wiki/sk-Installation)

# Čo vie

<sub>Hry, mená a čísla na všetkých obrázkoch sú vymyslené.</sub>

## ⏱ Herný čas

Vy určíte cieľ, program prejde zoznam: pevný počet hodín, zvyčajný čas prejdenia hry, alebo kým nestála za svoju cenu. Keď sami spustíte hru, uvoľní miesto.

<img src="../../screenshots/sk/playtime.webp" alt="Herný čas" width="100%">

📖 [Herný čas](https://github.com/Rheinwolf/steam-idle-automation/wiki/sk-Playtime)

## 🏆 Achievementy

Pozrite sa, čo každej hre ešte chýba, a ak chcete, odomknite to. O tempe a poradí rozhodujete vy, ak chcete, tak pohodovo ako skutoční hráči namiesto všetkého za jednu sekundu.

<img src="../../screenshots/sk/achievements.webp" alt="Achievementy" width="100%">

📖 [Achievementy](https://github.com/Rheinwolf/steam-idle-automation/wiki/sk-Achievements)

## 🎁 Bezplatné hry a zberateľské karty

Nájde bezplatné balíky Steam a na pozadí ich vyzdvihne, v rámci limitu Steamu. Povie vám o bezplatných hrách na Epic, GOG a Prime a ak chcete, popri tom zbiera zberateľské karty.

<img src="../../screenshots/sk/free-packages.webp" alt="Bezplatné hry a zberateľské karty" width="100%">

📖 [Bezplatné balíky](https://github.com/Rheinwolf/steam-idle-automation/wiki/sk-Free-Packages)

## 📚 Hromada hanby

Všetko, čo ste kúpili a nikdy sa toho nedotkli, aj s časom, ktorý by ste na dohranie potrebovali. Počítajú sa len skutočné hodiny, idlovanie sa odpočíta. Klamať samých seba by bolo aj tak hlúpe.

<img src="../../screenshots/sk/library.webp" alt="Hromada hanby" width="100%">

## 🎲 Herný večer

Zaškrtnite, kto dnes večer hrá, a uvidíte, ktoré hry máte všetci, komu čo chýba a koľko to stojí. Ak sa neviete dohodnúť, program losuje.

<img src="../../screenshots/sk/friends.webp" alt="Herný večer" width="100%">

## 📊 Štatistiky

Váš celkový herný čas, vaše umiestnenie a deň, keď dosiahnete ďalší míľnik. Odtiaľto otvoríte aj Ohliadnutie za rokom, herný denník, chýbajúce DLC a viac než desiatku ďalších nástrojov.

<img src="../../screenshots/sk/statistics.webp" alt="Štatistiky" width="100%">

📖 [Nástroje navyše](https://github.com/Rheinwolf/steam-idle-automation/wiki/sk-Extra-Tools)

## 📱 Aplikácia pre Android

Všetko vidíte a ovládate z gauča, doma aj na cestách, šifrovane a bez účtu. S widgetom, upozorneniami a ohliadnutím za rokom; vie sa aktualizovať sama.

<img src="../../screenshots/sk/android.webp" alt="Aplikácia pre Android" width="100%">

📖 [Ovládanie z telefónu](https://github.com/Rheinwolf/steam-idle-automation/wiki/sk-Phone-Remote)

## 🍏 iPhone, iPad a Mac

**iPhone a iPad:** vlastná aplikácia v sklenenom vzhľade od Apple so všetkým, čo ukazuje aplikácia pre Android, navyše Siri a živé aktivity. V App Store nie je. Nainštalujete ju cez [Sideloadly](https://sideloadly.io/) a svoje bezplatné Apple ID; Apple ju potom nechá bežať vždy 7 dní a Sideloadly ju z PC obnovuje. Widgety a skutočné push upozornenia s bezplatným Apple ID väčšinou nefungujú.

<img src="../../screenshots/sk/iphone.webp" alt="iPhone, iPad a Mac" width="100%">

**Mac:** rovnaký program ako vo Windows, pre Macy s Apple Silicon. Pri prvom spustení naň raz kliknite pravým a zvoľte **Otvoriť**, lebo Apple aplikáciu nepozná. Na Macu Steam neprezradí, ktorú hru práve sami hráte, preto tam funkcie, ktoré na to čakajú, chýbajú.

## 🧭 Rozšírenie prehliadača

Priamo na stránkach Steamu ukazuje, ako ďaleko hra je, akú má hodnotu a či beží. Odtiaľ ju môžete aj spustiť a zastaviť.

<img src="../../screenshots/sk/browser.webp" alt="Rozšírenie prehliadača" width="100%">

## 🤖 Asistenti AI

Spýtajte sa Claude, ChatGPT alebo iných: „Ako ďaleko je moja knižnica?“ Čítať smú, až keď to zapnete, a ovládať až po druhom áno.

<img src="../../screenshots/sk/assistants.webp" alt="Asistenti AI" width="100%">

📖 [Asistenti AI (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/sk-AI-Assistants) · [Príkazový riadok a režim servera](https://github.com/Rheinwolf/steam-idle-automation/wiki/sk-Command-Line-and-Server)

## 🎨 Vzhľad

Desať dizajnov alebo vlastné farby, vyše 1 800 písiem, 41 jazykov a 3 nárečia. Vrátane dolnonemčiny, lebo prečo nie.

<img src="../../screenshots/sk/designs.webp" alt="Vzhľad" width="100%">

## 🔑 Potrebujem kľúč API?

Nie. Bez kľúča číta program vašu knižnicu priamo zo Steamu. S [bezplatným kľúčom](https://steamcommunity.com/dev/apikey) pozná aj hodiny z vašich ostatných zariadení, ak sú podrobnosti o vašich hrách verejné.

📖 [S kľúčom API alebo bez neho?](https://github.com/Rheinwolf/steam-idle-automation/wiki/sk-Getting-Started#s-kľúčom-api-alebo-bez-neho) · [Údaje a súkromie](https://github.com/Rheinwolf/steam-idle-automation/wiki/sk-Data-and-Privacy)

# Ako to celé začalo

Prvá verzia bola presne jeden riadok textu. Bolo to 13. decembra 2026.

**0.0.6 · Prvé skutočné okno** · 13. decembra 2026

<img src="../../history/v0.0.6.webp" alt="Prvé skutočné okno" width="100%">

**0.6.5 · Aplikácia do telefónu** · 19. decembra 2026

<img src="../../history/v0.6.5.webp" alt="Aplikácia do telefónu" width="100%">

**1.5.8 · Nové okno** · 22. decembra 2026

<img src="../../history/v1.5.8.webp" alt="Nové okno" width="100%">

**3.6.8 · Pridáva sa server Discord** · 31. decembra 2026

<img src="../../history/v3.6.8.webp" alt="Pridáva sa server Discord" width="100%">

**📜 [Celý príbeh so všetkými veľkými aktualizáciami a obrázkami](HISTORY.md)** · [Plán vývoja](ROADMAP.md) · [Zoznam zmien](CHANGELOG.md)

# Komunita

**[💬 Pridajte sa na server Discord](https://discord.gg/tMVYPW7TgJ)**: fóra pre otázky, chyby a želania a k tomu každá aktualizácia vo vašom jazyku.

| 🐞 [Nahlásiť chybu](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) | 💡 [Navrhnúť nápad](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) | 🌍 [Opraviť preklad](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) |
|---|---|---|
| 🗨️ [Začať diskusiu](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general) | ❓ [Časté otázky a riešenie problémov](https://github.com/Rheinwolf/steam-idle-automation/wiki/sk-FAQ) | 🆘 [Pomoc a kontakt](SUPPORT.md) |

Platí [kódex správania](CODE_OF_CONDUCT.md). V skratke: buďte milí.

# Pre vývojárov

| 🛠️ [Prispievanie](CONTRIBUTING.md) | 📘 [Príručka pre vývojárov](https://github.com/Rheinwolf/steam-idle-automation/wiki/sk-Developer-Guide) | 🔌 [Rozhranie ovládania](../../REMOTE_API.md) |
|---|---|---|
| 🧭 [Rozhranie prehliadača](../../BROWSER_API.md) | 🤖 [MCP](../../MCP.md) | 🔒 [Bezpečnostné zásady](SECURITY.md) |
| ✍️ [Zásady podpisovania kódu](CODE_SIGNING.md) | ♿ [Prístupnosť](ACCESSIBILITY.md) | 📖 [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/sk-Home) |

# Licencia

[MIT](../../../LICENSE) – preklady tejto stránky sú tu pre pohodlie; záväzná je anglická verzia.

Zabalený program v Pythone obsahuje aj PySide6 (LGPLv3) a PySide6-Fluent-Widgets (GPLv3), a preto sa šíri za podmienok GPLv3. Zdrojový kód v tomto repozitári zostáva pod MIT. QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).
