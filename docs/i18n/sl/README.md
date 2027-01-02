<!-- The banner is the heading. Safari gets the video, because it plays animated pictures in slow motion; GitHub serves .mov as a video, .mp4 not. All other browsers get the AVIF, and who has switched off animations the still WebP. The alternative text is for search engines and screen readers. -->
<h1 align="center"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="../../../assets/banner.webp">
  <source type="video/quicktime" srcset="../../../assets/banner.mov">
  <img src="../../../assets/banner.avif" alt="Steam Idle Automation. 32 games at once. Zero effort." width="100%">
</picture></h1>

<div align="center">

🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md) · [Bahasa Indonesia](../id/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md) · [Español (Latinoamérica)](../es-419/README.md) · [Português (Portugal)](../pt-PT/README.md) · [Bahasa Melayu](../ms/README.md) · [Čeština](../cs/README.md) · [Magyar](../hu/README.md) · [Română](../ro/README.md) · [Svenska](../sv/README.md) · [Ελληνικά](../el/README.md) · [Български](../bg/README.md) · [Dansk](../da/README.md) · [Suomi](../fi/README.md) · [Norsk bokmål](../nb/README.md) · [Hrvatski](../hr/README.md) · [Slovenčina](../sk/README.md) · [Lietuvių](../lt/README.md) · **Slovenščina** · [Latviešu](../lv/README.md) · [Eesti](../et/README.md) · [Gaeilge](../ga/README.md)

</div>

## Zbirajte čas igranja, ne da bi igrali

Ta program zbira čas igranja za vaše igre v Steamu, **do 32 hkrati in ne da bi zagnal eno samo od njih**. Kliknete Zaženi, si skuhate kavo in vaša knjižnica se predela sama.

K temu pridejo še dosežki, brezplačne igre, zbirateljske karte, statistika in aplikacija za telefon. Vse to živi v pravem oknu: brez terminala, brez konfiguracijskih datotek, brez diplome iz računalništva.

**[⬇️ Prenos](#prenos)** · **[🚀 Prvi koraki](https://github.com/Rheinwolf/steam-idle-automation/wiki/sl-Getting-Started)** · **[📖 Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/sl-Home)** · **[💬 Discord](https://discord.gg/tMVYPW7TgJ)**

> [!IMPORTANT]
> **Preden začnete, enkrat preberite tole**
>
> **Kdo je to naredil.** Vso kodo piše umetna inteligenca (Claude), niti ena vrstica ni moja. Ideje, funkcije, oblikovanje in preizkušanje so moji. Programirati ne znam in vseeno neznansko uživam. To povem odkrito, da se lahko sami odločite, ali programu zaupate. Vsa izvorna koda je tukaj in vsakdo jo sme preveriti.
>
> **Zakaj obstaja.** Veliko podobnih orodij je predvsem besedilo, terminal in konfiguracijske datoteke. Želel sem vmesnik, ki ga vsi takoj razumejo, z daljinskim upravljanjem na telefonu in vsem, kar sodi zraven.
>
> **Kaj si o tem misli Steam.** Nič dobrega. 4. člen [Steamove naročniške pogodbe](https://store.steampowered.com/subscriber_agreement/) prepoveduje avtomatizirane programe in kot primer navaja ponarejen čas igranja. Valve lahko zato omeji ali zapre račun, tudi brez opozorila. Tudi posamezne igre imajo lahko svoja pravila. Zato program uporabljajte samo s **svojim** računom in **nikoli z igrami, ki imajo zaščito proti goljufanju**: tam lahko pripelje do blokade. Odklepanje dosežkov je privzeto izklopljeno.
>
> **Odgovornost in licenca.** Program uporabljate na lastno odgovornost, jamstva ni. Izvorna koda je pod [licenco MIT](../../../LICENSE): smete jo uporabljati, spreminjati in deliti, dokler je priloženo besedilo licence. Dokončani program za računalnik je zaradi vgrajene knjižnice za okna pod GPLv3. Ta projekt ni povezan z družbo Valve Corporation. Steam in logotip Steam sta blagovni znamki družbe Valve Corporation.
>
> **Pomoč je zelo dobrodošla.** Ker ne znam programirati, vsak namig šteje dvojno: napaka, ideja ali okoren stavek, saj umetna inteligenca piše tudi prevode. Vse poti so pod [Skupnost](#skupnost).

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

## Prenos

| Vaša naprava | Ta datoteka s [strani izdaj](https://github.com/Rheinwolf/steam-idle-automation/releases/latest) |
|---|---|
| **Windows** 10 · 11 | `…-Windows-Setup.exe` |
| **Mac** (Apple Silicon) | `…-macOS-Setup.dmg` |
| **Linux** · Steam Deck | `…-Linux-Setup.run` |
| **Android** | `…-Android.apk` |
| **iPhone · iPad** | `…-iOS-unsigned.ipa` |

Nato zaženite Steam, odprite program in kliknite **Preizkus (2 min)**. Če Steam pokaže tekočo igro, vse deluje, **▶ Zaženi** pa opravi ostalo. Program nikoli ne vpraša po vašem geslu za Steam.

📖 [Namestitev](https://github.com/Rheinwolf/steam-idle-automation/wiki/sl-Installation)

# Kaj zna

<sub>Igre, imena in številke na vseh slikah so izmišljeni.</sub>

## ⏱ Čas igranja

Vi določite cilj, program predela seznam: stalno število ur, običajni čas za prehod igre ali dokler se ne splača njena cena. Če igro zaženete sami, naredi prostor.

<img src="../../screenshots/sl/playtime.webp" alt="Čas igranja" width="100%">

📖 [Čas igranja](https://github.com/Rheinwolf/steam-idle-automation/wiki/sl-Playtime)

## 🏆 Dosežki

Poglejte, kaj vsaki igri še manjka, in to po želji odklenite. O tempu in vrstnem redu odločate vi, če želite, tako umirjeno kot pravi igralci namesto vsega v eni sekundi.

<img src="../../screenshots/sl/achievements.webp" alt="Dosežki" width="100%">

📖 [Dosežki](https://github.com/Rheinwolf/steam-idle-automation/wiki/sl-Achievements)

## 🎁 Brezplačne igre in zbirateljske karte

Poišče brezplačne pakete Steam in jih prevzema v ozadju, znotraj Steamove omejitve. Pove vam za brezplačne igre pri Epicu, GOG-u in Primeu, po želji pa spotoma zbira še zbirateljske karte.

<img src="../../screenshots/sl/free-packages.webp" alt="Brezplačne igre in zbirateljske karte" width="100%">

📖 [Brezplačni paketi](https://github.com/Rheinwolf/steam-idle-automation/wiki/sl-Free-Packages)

## 📚 Kup sramote

Vse, kar ste kupili in se tega nikoli dotaknili, s časom, ki bi ga potrebovali za prehod. Štejejo samo resnične ure, idlanje je odšteto. Goljufati samega sebe bi bilo tako ali tako nesmiselno.

<img src="../../screenshots/sl/library.webp" alt="Kup sramote" width="100%">

## 🎲 Igralni večer

Odkljukajte, kdo nocoj igra, in vidite, katere igre imate vsi, komu kaj manjka in koliko stane. Če se ne morete zediniti, program žreba.

<img src="../../screenshots/sl/friends.webp" alt="Igralni večer" width="100%">

## 📊 Statistika

Vaš skupni čas igranja, vaša uvrstitev in dan, ko dosežete naslednji mejnik. Od tu odprete tudi pregled leta, dnevnik igranja, manjkajoče DLC-je in več kot ducat drugih orodij.

<img src="../../screenshots/sl/statistics.webp" alt="Statistika" width="100%">

📖 [Dodatna orodja](https://github.com/Rheinwolf/steam-idle-automation/wiki/sl-Extra-Tools)

## 📱 Aplikacija za Android

Vse vidite in upravljate s kavča, doma in zdoma, šifrirano in brez računa. Z gradnikom, obvestili in pregledom leta; posodobi se lahko sama.

<img src="../../screenshots/sl/android.webp" alt="Aplikacija za Android" width="100%">

📖 [Upravljanje s telefonom](https://github.com/Rheinwolf/steam-idle-automation/wiki/sl-Phone-Remote)

## 🍏 iPhone, iPad in Mac

**iPhone in iPad:** lastna aplikacija v Applovem steklenem videzu z vsem, kar pokaže aplikacija za Android, ter s Siri in dejavnostmi v živo. V App Storu je ni. Namestite jo s [Sideloadly](https://sideloadly.io/) in svojim brezplačnim Apple ID; Apple ji nato dovoli teči po 7 dni naenkrat, Sideloadly pa jo podaljšuje z računalnika. Gradniki in prava potisna obvestila z brezplačnim Apple ID večinoma ostanejo izklopljeni.

<img src="../../screenshots/sl/iphone.webp" alt="iPhone, iPad in Mac" width="100%">

**Mac:** isti program kot v Windows, za Mace z Apple Silicon. Ob prvem zagonu ga enkrat kliknite z desno tipko in izberite **Odpri**, ker Apple aplikacije ne pozna. Na Macu Steam ne izda, katero igro igrate sami, zato tam manjkajo funkcije, ki čakajo na to.

## 🧭 Razširitev brskalnika

Neposredno na Steamovih straneh pokaže, kako daleč je igra, koliko je vredna in ali teče. Od tam lahko tudi zaženete in ustavite.

<img src="../../screenshots/sl/browser.webp" alt="Razširitev brskalnika" width="100%">

## 🤖 Pomočniki UI

Vprašajte Claude, ChatGPT ali druge: »Kako daleč je moja knjižnica?« Brati smejo šele, ko to vklopite, upravljati pa šele po drugem pritrdilnem odgovoru.

<img src="../../screenshots/sl/assistants.webp" alt="Pomočniki UI" width="100%">

📖 [Pomočniki UI (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/sl-AI-Assistants) · [Ukazna vrstica in strežniški način](https://github.com/Rheinwolf/steam-idle-automation/wiki/sl-Command-Line-and-Server)

## 🎨 Videz

Deset videzov ali lastne barve, več kot 1.800 pisav, 41 jezikov in 3 narečja. Tudi spodnja nemščina, ker smo pač lahko.

<img src="../../screenshots/sl/designs.webp" alt="Videz" width="100%">

## 🔑 Ali potrebujem ključ API?

Ne. Brez ključa program vašo knjižnico prebere neposredno iz Steama. Z [brezplačnim ključem](https://steamcommunity.com/dev/apikey) pozna tudi ure z vaših drugih naprav, če so vaše podrobnosti o igrah javne.

📖 [S ključem API ali brez?](https://github.com/Rheinwolf/steam-idle-automation/wiki/sl-Getting-Started#s-ključem-api-ali-brez) · [Podatki in zasebnost](https://github.com/Rheinwolf/steam-idle-automation/wiki/sl-Data-and-Privacy)

# Kako se je vse začelo

Prva različica je bila natanko ena vrstica besedila. To je bilo 13. decembra 2026.

**0.0.6 · Prvo pravo okno** · 13. december 2026

<img src="../../history/v0.0.6.webp" alt="Prvo pravo okno" width="100%">

**0.6.5 · Aplikacija za telefon** · 19. december 2026

<img src="../../history/v0.6.5.webp" alt="Aplikacija za telefon" width="100%">

**1.5.8 · Novo okno** · 22. december 2026

<img src="../../history/v1.5.8.webp" alt="Novo okno" width="100%">

**3.6.8 · Pridruži se strežnik Discord** · 31. december 2026

<img src="../../history/v3.6.8.webp" alt="Pridruži se strežnik Discord" width="100%">

**📜 [Vsa zgodba z vsemi velikimi posodobitvami in slikami](HISTORY.md)** · [Načrt razvoja](ROADMAP.md) · [Seznam sprememb](CHANGELOG.md)

# Skupnost

**[💬 Pridružite se strežniku Discord](https://discord.gg/tMVYPW7TgJ)**: forumi za vprašanja, napake in želje ter vsaka posodobitev v vašem jeziku.

| 🐞 [Prijavi napako](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) | 💡 [Predlagaj idejo](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) | 🌍 [Popravi prevod](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) |
|---|---|---|
| 🗨️ [Začni razpravo](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general) | ❓ [Pogosta vprašanja in odpravljanje težav](https://github.com/Rheinwolf/steam-idle-automation/wiki/sl-FAQ) | 🆘 [Pomoč in stik](SUPPORT.md) |

Velja [kodeks ravnanja](CODE_OF_CONDUCT.md). Na kratko: bodite prijazni.

# Za razvijalce

| 🛠️ [Sodelovanje](CONTRIBUTING.md) | 📘 [Priročnik za razvijalce](https://github.com/Rheinwolf/steam-idle-automation/wiki/sl-Developer-Guide) | 🔌 [Oddaljeni API](../../REMOTE_API.md) |
|---|---|---|
| 🧭 [API za brskalnik](../../BROWSER_API.md) | 🤖 [MCP](../../MCP.md) | 🔒 [Varnostna politika](SECURITY.md) |
| ✍️ [Politika podpisovanja kode](CODE_SIGNING.md) | ♿ [Dostopnost](ACCESSIBILITY.md) | 📖 [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/sl-Home) |

# Licenca

[MIT](../../../LICENSE) – prevodi te strani so na voljo za lažje branje; velja angleška različica.

Zapakirani program Python vsebuje tudi PySide6 (LGPLv3) in PySide6-Fluent-Widgets (GPLv3) ter se zato posreduje pod pogoji GPLv3. Izvorna koda v tem repozitoriju ostane MIT. QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).
