<!-- The banner is the heading. Safari gets the video, because it plays animated pictures in slow motion; GitHub serves .mov as a video, .mp4 not. All other browsers get the AVIF, and who has switched off animations the still WebP. The alternative text is for search engines and screen readers. -->
<h1 align="center"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="../../../assets/banner.webp">
  <source type="video/quicktime" srcset="../../../assets/banner.mov">
  <img src="../../../assets/banner.avif" alt="Steam Idle Automation. 32 játék egyszerre. Nulla erőfeszítés." width="100%">
</picture></h1>

<div align="center">

🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md) · [Bahasa Indonesia](../id/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md) · [Español (Latinoamérica)](../es-419/README.md) · [Português (Portugal)](../pt-PT/README.md) · [Bahasa Melayu](../ms/README.md) · [Čeština](../cs/README.md) · **Magyar** · [Română](../ro/README.md) · [Svenska](../sv/README.md) · [Ελληνικά](../el/README.md) · [Български](../bg/README.md) · [Dansk](../da/README.md) · [Suomi](../fi/README.md) · [Norsk bokmål](../nb/README.md) · [Hrvatski](../hr/README.md) · [Slovenčina](../sk/README.md) · [Lietuvių](../lt/README.md) · [Slovenščina](../sl/README.md) · [Latviešu](../lv/README.md) · [Eesti](../et/README.md) · [Gaeilge](../ga/README.md)

</div>

## Játékidő gyűjtése játék nélkül

Ez a program játékidőt gyűjt a Steam-játékaidnak, **egyszerre akár 32-nek, anélkül, hogy egyet is elindítana**. Az Indításra kattintasz, hozol egy kávét, és a könyvtárad végigdolgozza magát.

Ehhez jönnek a teljesítmények, az ingyenes játékok, a játékkártyák, a statisztikák és egy alkalmazás a telefonodra. Mindez egy rendes ablakban lakik: nincs terminál, nincsenek konfigurációs fájlok, és informatikus diploma sem kell.

**[⬇️ Letöltés](#letöltés)** · **[🚀 Első lépések](https://github.com/Rheinwolf/steam-idle-automation/wiki/hu-Getting-Started)** · **[📖 Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/hu-Home)** · **[💬 Discord](https://discord.gg/tMVYPW7TgJ)**

> [!IMPORTANT]
> **Ezt olvasd el egyszer, mielőtt belevágsz**
>
> **Ki készítette.** Az összes kódot egy MI (Claude) írja, egyetlen sor sem az enyém. Az ötletek, a funkciók, a kinézet és a kipróbálás tőlem származnak. Nem tudok programozni, és ennek ellenére borzasztóan élvezem. Azért mondom el nyíltan, hogy magad dönthesd el, megbízol-e a programban. A teljes forráskód itt van, bárki ellenőrizheti.
>
> **Miért létezik.** Sok hasonló eszköz főleg szövegből, terminálból és konfigurációs fájlokból áll. Olyan felületet akartam, amelyet mindenki azonnal megért, távirányítóval a telefonon és mindennel, ami hozzátartozik.
>
> **Mit szól hozzá a Steam.** Semmi jót. A [Steam Előfizetői Szerződés](https://store.steampowered.com/subscriber_agreement/) 4. pontja tiltja az automatizált programokat, és példaként a megtévesztő játékidőt említi. A Valve ezért korlátozhat vagy megszüntethet egy fiókot, akár figyelmeztetés nélkül is. Egyes játékoknak saját szabályaik is lehetnek. A programot ezért csak a **saját** fiókoddal használd, és **soha ne csalásellenes védelemmel ellátott játékokkal**: ott kitiltás lehet a vége. A teljesítmények feloldása alapból ki van kapcsolva.
>
> **Felelősség és licenc.** A programot saját felelősségedre használod, garancia nincs. A forráskódra az [MIT-licenc](../../../LICENSE) érvényes: használhatod, módosíthatod és megoszthatod, amíg a licenc szövege vele marad. A kész PC-s program a benne lévő ablakkönyvtár miatt a GPLv3 alá tartozik. Ez a projekt nem áll kapcsolatban a Valve Corporationnel. A Steam és a Steam logó a Valve Corporation védjegye.
>
> **A segítséget nagyon szívesen fogadom.** Mivel nem tudok programozni, minden jelzés duplán számít: egy hiba, egy ötlet vagy egy esetlen mondat, mert a fordításokat is az MI írja. Az összes út a [Közösség](#közösség) alatt van.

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

## Letöltés

| Az eszközöd | Ez a fájl a [kiadási oldalról](https://github.com/Rheinwolf/steam-idle-automation/releases/latest) |
|---|---|
| **Windows** 10 · 11 | `…-Windows-Setup.exe` |
| **Mac** (Apple Silicon) | `…-macOS-Setup.dmg` |
| **Linux** · Steam Deck | `…-Linux-Setup.run` |
| **Android** | `…-Android.apk` |
| **iPhone · iPad** | `…-iOS-unsigned.ipa` |

Ezután indítsd el a Steamet, nyisd meg a programot, és kattints ide: **Teszt (2 perc)**. Ha a Steam futó játékot mutat, minden működik, a többit a **▶ Indítás** elintézi. A program soha nem kéri a Steam-jelszavadat.

📖 [Telepítés](https://github.com/Rheinwolf/steam-idle-automation/wiki/hu-Installation)

# Mit tud

<sub>A képeken látható játékok, nevek és számok mind kitaláltak.</sub>

## ⏱ Játékidő

Te adod meg a célt, a program végigdolgozza a listát: megadott órák, egy játék szokásos végigjátszási ideje, vagy amíg meg nem érte az árát. Ha te indítasz el egy játékot, helyet ad neki.

<img src="../../screenshots/hu/playtime.webp" alt="Játékidő" width="100%">

📖 [Játékidő](https://github.com/Rheinwolf/steam-idle-automation/wiki/hu-Playtime)

## 🏆 Teljesítmények

Megnézheted, mi hiányzik még az egyes játékokból, és ha akarod, feloldhatod. A tempóról és a sorrendről te döntesz, akár olyan ráérősen is, mint az igazi játékosok, nem pedig minden egyetlen másodperc alatt.

<img src="../../screenshots/hu/achievements.webp" alt="Teljesítmények" width="100%">

📖 [Teljesítmények](https://github.com/Rheinwolf/steam-idle-automation/wiki/hu-Achievements)

## 🎁 Ingyenes játékok és játékkártyák

Megtalálja az ingyenes Steam-csomagokat, és a háttérben begyűjti őket, a Steam korlátján belül. Szól az Epic, a GOG és a Prime ingyenes játékairól, és ha szeretnéd, menet közben játékkártyákat is gyűjt.

<img src="../../screenshots/hu/free-packages.webp" alt="Ingyenes játékok és játékkártyák" width="100%">

📖 [Free Packages](https://github.com/Rheinwolf/steam-idle-automation/wiki/hu-Free-Packages)

## 📚 Szégyenkupac

Minden, amit megvettél, de soha hozzá sem nyúltál, azzal az idővel, amennyi a végigjátszásához kellene. Csak a valódi órák számítanak, a pörgetés levonva. Magadat becsapni amúgy is butaság lenne.

<img src="../../screenshots/hu/library.webp" alt="Szégyenkupac" width="100%">

## 🎲 Játékest

Jelöld be, kik játszanak ma este, és látod, mely játékok vannak meg mindannyiótoknak, kinek mi hiányzik, és mennyibe kerül. Ha nem tudtok megegyezni, a program sorsol.

<img src="../../screenshots/hu/friends.webp" alt="Játékest" width="100%">

## 📊 Statisztikák

Az összes játékidőd, a helyezésed és a nap, amelyen eléred a következő mérföldkövet. Innen nyithatod meg az évvisszatekintőt, a játéknaplót, a hiányzó DLC-ket és még több mint egy tucat eszközt.

<img src="../../screenshots/hu/statistics.webp" alt="Statisztika" width="100%">

📖 [További eszközök](https://github.com/Rheinwolf/steam-idle-automation/wiki/hu-Extra-Tools)

## 📱 Androidos alkalmazás

Láss és irányíts mindent a kanapéról, otthon és útközben, titkosítva és fiók nélkül. Widgettel, értesítésekkel és évvisszatekintővel; magát is tudja frissíteni.

<img src="../../screenshots/hu/android.webp" alt="Androidos alkalmazás" width="100%">

📖 [Telefonos távirányító](https://github.com/Rheinwolf/steam-idle-automation/wiki/hu-Phone-Remote)

## 🍏 iPhone, iPad és Mac

**iPhone és iPad:** saját alkalmazás az Apple üveges kinézetével, mindennel, amit az androidos alkalmazás mutat, plusz Siri és élő tevékenységek. Nincs fent az App Store-ban. A [Sideloadlyval](https://sideloadly.io/) és az ingyenes Apple ID-ddal telepíted; az Apple így egyszerre 7 napig engedi futni, a Sideloadly pedig a PC-ről megújítja. Ingyenes Apple ID-val a widgetek és az igazi push értesítések többnyire kimaradnak.

<img src="../../screenshots/hu/iphone.webp" alt="iPhone, iPad és Mac" width="100%">

**Mac:** ugyanaz a program, mint Windowson, Apple Silicon processzoros Macekhez. Az első indításhoz kattints rá egyszer jobb gombbal, és válaszd a **Megnyitás** pontot, mert az Apple nem ismeri az alkalmazást. Macen a Steam nem árulja el, mivel játszol éppen, ezért az erre váró funkciók ott hiányoznak.

## 🧭 Böngészőbővítmény

Közvetlenül a Steam oldalain megmutatja, hol tart egy játék, mennyit ér, és fut-e. Onnan is indíthatsz és leállíthatsz.

<img src="../../screenshots/hu/browser.webp" alt="Böngészőbővítmény" width="100%">

## 🤖 MI-asszisztensek

Kérdezd meg a Claude-ot, a ChatGPT-t vagy mást: „Hol tart a könyvtáram?” Olvasni csak akkor tudnak, ha bekapcsoltad, irányítani pedig csak egy második igen után.

<img src="../../screenshots/hu/assistants.webp" alt="MI-asszisztensek" width="100%">

📖 [MI-asszisztensek (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/hu-AI-Assistants) · [Parancssor és kiszolgálómód](https://github.com/Rheinwolf/steam-idle-automation/wiki/hu-Command-Line-and-Server)

## 🎨 Kinézet

Tíz dizájn vagy saját színek, több mint 1800 betűtípus, 41 nyelv és 3 nyelvjárás. Az alnémet is benne van, mert miért ne.

<img src="../../screenshots/hu/designs.webp" alt="Kinézet" width="100%">

## 🔑 Kell hozzá API-kulcs?

Nem. Kulcs nélkül a program egyenesen a Steamből olvassa be a könyvtáradat. Az [ingyenes kulccsal](https://steamcommunity.com/dev/apikey) a többi eszközöd óráit is ismeri, ha a játékadataid nyilvánosak.

📖 [API-kulccsal vagy nélküle?](https://github.com/Rheinwolf/steam-idle-automation/wiki/hu-Getting-Started#api-kulccsal-vagy-nélküle) · [Adatok és adatvédelem](https://github.com/Rheinwolf/steam-idle-automation/wiki/hu-Data-and-Privacy)

# Hogyan kezdődött

Az első verzió pontosan egy sor szöveg volt. Ez 2026. december 13-án történt.

**0.0.6 · Az első igazi ablak** · 2026. december 13.

<img src="../../history/v0.0.6.webp" alt="Az első igazi ablak" width="100%">

**0.6.5 · A telefonos alkalmazás** · 2026. december 19.

<img src="../../history/v0.6.5.webp" alt="A telefonos alkalmazás" width="100%">

**1.5.8 · Az új ablak** · 2026. december 22.

<img src="../../history/v1.5.8.webp" alt="Az új ablak" width="100%">

**3.6.8 · A Discord-szerver is beszáll** · 2026. december 31.

<img src="../../history/v3.6.8.webp" alt="A Discord-szerver is beszáll" width="100%">

**📜 [Az egész történet az összes nagy frissítéssel és képekkel](HISTORY.md)** · [Ütemterv](ROADMAP.md) · [Változásnapló](CHANGELOG.md)

# Közösség

**[💬 Csatlakozz a Discord-szerverhez](https://discord.gg/tMVYPW7TgJ)**: fórumok kérdéseknek, hibáknak és kívánságoknak, és minden frissítés a te nyelveden.

| 🐞 [Hiba jelentése](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) | 💡 [Ötlet javaslata](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) | 🌍 [Fordítás javítása](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) |
|---|---|---|
| 🗨️ [Beszélgetés indítása](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general) | ❓ [GYIK és hibaelhárítás](https://github.com/Rheinwolf/steam-idle-automation/wiki/hu-FAQ) | 🆘 [Segítség és kapcsolat](SUPPORT.md) |

A [magatartási kódex](CODE_OF_CONDUCT.md) érvényes. Röviden: légy kedves.

# Fejlesztőknek

| 🛠️ [Közreműködés](CONTRIBUTING.md) | 📘 [Fejlesztői útmutató](https://github.com/Rheinwolf/steam-idle-automation/wiki/hu-Developer-Guide) | 🔌 [Távirányító API](../../REMOTE_API.md) |
|---|---|---|
| 🧭 [Böngésző API](../../BROWSER_API.md) | 🤖 [MCP](../../MCP.md) | 🔒 [Biztonsági szabályzat](SECURITY.md) |
| ✍️ [Kódaláírási szabályzat](CODE_SIGNING.md) | ♿ [Akadálymentesség](ACCESSIBILITY.md) | 📖 [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/hu-Home) |

# Licenc

[MIT](../../../LICENSE) – az oldal fordításai a kényelmedet szolgálják; az angol változat a mérvadó.

A becsomagolt Python-program a PySide6-ot (LGPLv3) és a PySide6-Fluent-Widgets csomagot (GPLv3) is tartalmazza, ezért a GPLv3 feltételei szerint adjuk tovább. A tárhelyben lévő forráskód MIT marad. QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).
