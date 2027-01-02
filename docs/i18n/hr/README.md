<!-- The banner is the heading. Safari gets the video, because it plays animated pictures in slow motion; GitHub serves .mov as a video, .mp4 not. All other browsers get the AVIF, and who has switched off animations the still WebP. The alternative text is for search engines and screen readers. -->
<h1 align="center"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="../../../assets/banner.webp">
  <source type="video/quicktime" srcset="../../../assets/banner.mov">
  <img src="../../../assets/banner.avif" alt="Steam Idle Automation. 32 igre istodobno. Nula truda." width="100%">
</picture></h1>

<div align="center">

🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md) · [Bahasa Indonesia](../id/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md) · [Español (Latinoamérica)](../es-419/README.md) · [Português (Portugal)](../pt-PT/README.md) · [Bahasa Melayu](../ms/README.md) · [Čeština](../cs/README.md) · [Magyar](../hu/README.md) · [Română](../ro/README.md) · [Svenska](../sv/README.md) · [Ελληνικά](../el/README.md) · [Български](../bg/README.md) · [Dansk](../da/README.md) · [Suomi](../fi/README.md) · [Norsk bokmål](../nb/README.md) · **Hrvatski** · [Slovenčina](../sk/README.md) · [Lietuvių](../lt/README.md) · [Slovenščina](../sl/README.md) · [Latviešu](../lv/README.md) · [Eesti](../et/README.md) · [Gaeilge](../ga/README.md)

</div>

## Skupljaj vrijeme igranja bez igranja

Ovaj program skuplja vrijeme igranja za tvoje Steam igre, **do 32 istodobno i bez pokretanja ijedne od njih**. Klikneš Pokreni, odeš po kavu, a biblioteka se odrađuje sama.

Uz to dolaze postignuća, besplatne igre, kolekcionarske kartice, statistika i aplikacija za telefon. Sve to živi u pravom prozoru: bez terminala, bez konfiguracijskih datoteka, bez diplome iz informatike.

**[⬇️ Preuzimanje](#preuzimanje)** · **[🚀 Prvi koraci](https://github.com/Rheinwolf/steam-idle-automation/wiki/hr-Getting-Started)** · **[📖 Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/hr-Home)** · **[💬 Discord](https://discord.gg/tMVYPW7TgJ)**

> [!IMPORTANT]
> **Pročitaj ovo jednom prije početka**
>
> **Tko je ovo napravio.** Sav kod piše AI (Claude), ni jedan jedini redak nije moj. Ideje, funkcije, dizajn i testiranje dolaze od mene. Ne znam programirati, a svejedno u tome neizmjerno uživam. To kažem otvoreno, da na temelju toga odlučiš hoćeš li vjerovati programu. Sav izvorni kod je ovdje i svatko ga smije provjeriti.
>
> **Zašto postoji.** Mnogi slični alati uglavnom su tekst, terminal i konfiguracijske datoteke. Moja je želja bila sučelje koje svatko odmah razumije, s daljinskim upravljačem na telefonu i svime što uz to ide.
>
> **Što Steam misli o tome.** Ništa dobro. Odjeljak 4 [ugovora za Steam pretplatnike](https://store.steampowered.com/subscriber_agreement/) zabranjuje automatizirane programe i kao primjer navodi lažirano vrijeme igranja. Valve zato može ograničiti ili zatvoriti račun, i bez upozorenja. I pojedine igre mogu imati vlastita pravila. Zato program koristi samo s **vlastitim** računom i **nikad s igrama koje imaju zaštitu protiv varanja**: ondje može dovesti do zabrane. Otključavanje postignuća je prema zadanim postavkama isključeno.
>
> **Odgovornost i licencija.** Program koristiš na vlastitu odgovornost, jamstva nema. Izvorni kod je pod [licencijom MIT](../../../LICENSE): smiješ ga koristiti, mijenjati i dijeliti dok uz njega ostaje tekst licencije. Gotov program za računalo je pod GPLv3 zbog biblioteke prozora u njemu. Ovaj projekt nije povezan s tvrtkom Valve Corporation. Steam i logotip Steam zaštitni su znakovi tvrtke Valve Corporation.
>
> **Pomoć je vrlo dobrodošla.** Budući da ne znam programirati, svaka se napomena računa dvostruko: greška, ideja ili nespretna rečenica, jer i prijevode piše AI. Svi su putovi pod [Zajednica](#zajednica).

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

## Preuzimanje

| Tvoj uređaj | Ova datoteka sa [stranice izdanja](https://github.com/Rheinwolf/steam-idle-automation/releases/latest) |
|---|---|
| **Windows** 10 · 11 | `…-Windows-Setup.exe` |
| **Mac** (Apple Silicon) | `…-macOS-Setup.dmg` |
| **Linux** · Steam Deck | `…-Linux-Setup.run` |
| **Android** | `…-Android.apk` |
| **iPhone · iPad** | `…-iOS-unsigned.ipa` |

Zatim pokreni Steam, otvori program i klikni **Test (2 min)**. Ako Steam pokaže igru koja radi, sve je u redu, a **▶ Pokreni** obavlja ostalo. Program nikad ne pita za tvoju Steam lozinku.

📖 [Instalacija](https://github.com/Rheinwolf/steam-idle-automation/wiki/hr-Installation)

# Što može

<sub>Igre, imena i brojevi na svim slikama su izmišljeni.</sub>

## ⏱ Vrijeme igranja

Ti postaviš cilj, a program odrađuje popis: zadani sati, uobičajeno vrijeme prelaska igre ili dok se ne isplati po cijeni. Ako igru pokreneš ručno, program joj oslobađa mjesto.

<img src="../../screenshots/hr/playtime.webp" alt="Vrijeme igranja" width="100%">

📖 [Vrijeme igranja](https://github.com/Rheinwolf/steam-idle-automation/wiki/hr-Playtime)

## 🏆 Postignuća

Pogledaj što kojoj igri još nedostaje i otključaj ako želiš. O tempu i redoslijedu odlučuješ ti, po želji ležerno kao pravi igrači umjesto svega u jednoj sekundi.

<img src="../../screenshots/hr/achievements.webp" alt="Postignuća" width="100%">

📖 [Postignuća](https://github.com/Rheinwolf/steam-idle-automation/wiki/hr-Achievements)

## 🎁 Besplatne igre i kolekcionarske kartice

Pronalazi besplatne Steam pakete i preuzima ih u pozadini, unutar Steamova ograničenja. Javlja ti besplatne igre na Epicu, GOG-u i Primeu, a po želji usput skuplja kolekcionarske kartice.

<img src="../../screenshots/hr/free-packages.webp" alt="Besplatne igre i kolekcionarske kartice" width="100%">

📖 [Besplatni paketi](https://github.com/Rheinwolf/steam-idle-automation/wiki/hr-Free-Packages)

## 📚 Gomila srama

Sve što je kupljeno i nikad taknuto, s vremenom potrebnim da se prijeđe. Broje se samo stvarni sati, idlanje se oduzima. Varati samoga sebe ionako bi bilo glupo.

<img src="../../screenshots/hr/library.webp" alt="Gomila srama" width="100%">

## 🎲 Večer igranja

Označi tko večeras igra i vidiš koje igre svi imate, kome što nedostaje i koliko stoji. Ako se ne možete dogovoriti, program izvlači ždrijebom.

<img src="../../screenshots/hr/friends.webp" alt="Večer igranja" width="100%">

## 📊 Statistika

Tvoje ukupno vrijeme igranja, tvoje mjesto i dan kada dosežeš sljedeći cilj. Odavde otvaraš i godišnji pregled, dnevnik igranja, DLC-ove koji nedostaju i još više od desetak alata.

<img src="../../screenshots/hr/statistics.webp" alt="Statistika" width="100%">

📖 [Dodatni alati](https://github.com/Rheinwolf/steam-idle-automation/wiki/hr-Extra-Tools)

## 📱 Android aplikacija

Gledaj i upravljaj svime s kauča, kod kuće i u pokretu, šifrirano i bez računa. S widgetom, obavijestima i godišnjim pregledom; može se sama ažurirati.

<img src="../../screenshots/hr/android.webp" alt="Android aplikacija" width="100%">

📖 [Telefonski daljinski upravljač](https://github.com/Rheinwolf/steam-idle-automation/wiki/hr-Phone-Remote)

## 🍏 iPhone, iPad i Mac

**iPhone i iPad:** vlastita aplikacija u Appleovu staklenom izgledu sa svime što pokazuje Android aplikacija, a k tome Siri i Aktivnosti uživo. Nije u App Storeu. Instaliraš je [Sideloadlyjem](https://sideloadly.io/) i svojim besplatnim Apple ID-om; Apple joj tada dopušta rad po 7 dana, a Sideloadly je obnavlja s računala. Widgeti i prave push obavijesti s besplatnim Apple ID-om uglavnom ostaju isključeni.

<img src="../../screenshots/hr/iphone.webp" alt="iPhone, iPad i Mac" width="100%">

**Mac:** isti program kao na Windowsima, za Macove s Apple Siliconom. Pri prvom pokretanju jednom klikni desnom tipkom i odaberi **Otvori** jer Apple aplikaciju ne poznaje. Na Macu Steam ne otkriva koju igru upravo igraš, pa ondje nedostaju funkcije koje to čekaju.

## 🧭 Proširenje preglednika

Izravno na Steamovim stranicama pokazuje dokle je igra stigla, koliko vrijedi i radi li. I odande je možeš pokrenuti i zaustaviti.

<img src="../../screenshots/hr/browser.webp" alt="Proširenje preglednika" width="100%">

## 🤖 AI pomoćnici

Pitaj Claude, ChatGPT ili druge: „Dokle je stigla moja biblioteka?” Smiju čitati tek kad to uključiš, a upravljati tek nakon drugog pristanka.

<img src="../../screenshots/hr/assistants.webp" alt="AI pomoćnici" width="100%">

📖 [AI pomoćnici (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/hr-AI-Assistants) · [Naredbeni redak i način poslužitelja](https://github.com/Rheinwolf/steam-idle-automation/wiki/hr-Command-Line-and-Server)

## 🎨 Izgled

Deset dizajna ili vlastite boje, više od 1800 fontova, 41 jezika i 3 dijalekta. Donjonjemački je tu jer smo mogli.

<img src="../../screenshots/hr/designs.webp" alt="Izgled" width="100%">

## 🔑 Treba li mi API ključ?

Ne. Bez ključa program tvoju biblioteku čita izravno iz Steama. S [besplatnim ključem](https://steamcommunity.com/dev/apikey) zna i sate s tvojih drugih uređaja, ako su pojedinosti tvojih igara javne.

📖 [S API ključem ili bez njega?](https://github.com/Rheinwolf/steam-idle-automation/wiki/hr-Getting-Started#s-api-ključem-ili-bez-njega) · [Podaci i privatnost](https://github.com/Rheinwolf/steam-idle-automation/wiki/hr-Data-and-Privacy)

# Kako je sve počelo

Prva je verzija bila točno jedan redak teksta. Bilo je to 13. prosinca 2026.

**0.0.6 · Prvi pravi prozor** · 13. prosinca 2026.

<img src="../../history/v0.0.6.webp" alt="Prvi pravi prozor" width="100%">

**0.6.5 · Aplikacija za telefon** · 19. prosinca 2026.

<img src="../../history/v0.6.5.webp" alt="Aplikacija za telefon" width="100%">

**1.5.8 · Novi prozor** · 22. prosinca 2026.

<img src="../../history/v1.5.8.webp" alt="Novi prozor" width="100%">

**3.6.8 · Pridružuje se Discord poslužitelj** · 31. prosinca 2026.

<img src="../../history/v3.6.8.webp" alt="Pridružuje se Discord poslužitelj" width="100%">

**📜 [Cijela priča sa svim velikim ažuriranjima i slikama](HISTORY.md)** · [Plan razvoja](ROADMAP.md) · [Popis promjena](CHANGELOG.md)

# Zajednica

**[💬 Pridruži se Discord poslužitelju](https://discord.gg/tMVYPW7TgJ)**: forumi za pitanja, greške i želje, a uz to svako ažuriranje na tvojem jeziku.

| 🐞 [Prijavi grešku](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) | 💡 [Predloži ideju](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) | 🌍 [Ispravi prijevod](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) |
|---|---|---|
| 🗨️ [Započni raspravu](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general) | ❓ [Česta pitanja i rješavanje problema](https://github.com/Rheinwolf/steam-idle-automation/wiki/hr-FAQ) | 🆘 [Pomoć i kontakt](SUPPORT.md) |

Vrijedi [kodeks ponašanja](CODE_OF_CONDUCT.md). Kratka verzija: budimo ljubazni.

# Za razvojne programere

| 🛠️ [Doprinos](CONTRIBUTING.md) | 📘 [Vodič za razvojne programere](https://github.com/Rheinwolf/steam-idle-automation/wiki/hr-Developer-Guide) | 🔌 [Remote API](../../REMOTE_API.md) |
|---|---|---|
| 🧭 [Browser API](../../BROWSER_API.md) | 🤖 [MCP](../../MCP.md) | 🔒 [Sigurnosna politika](SECURITY.md) |
| ✍️ [Pravila potpisivanja koda](CODE_SIGNING.md) | ♿ [Pristupačnost](ACCESSIBILITY.md) | 📖 [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/hr-Home) |

# Licenca

[MIT](../../../LICENSE) – prijevodi ove stranice služe samo kao pomoć; mjerodavna je engleska verzija.

Zapakirani Python program sadrži i PySide6 (LGPLv3) i PySide6-Fluent-Widgets (GPLv3) te se zato dijeli pod uvjetima GPLv3. Izvorni kod u ovom repozitoriju ostaje MIT. QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).
