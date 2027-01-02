<!-- The banner is the heading. Safari gets the video, because it plays animated pictures in slow motion; GitHub serves .mov as a video, .mp4 not. All other browsers get the AVIF, and who has switched off animations the still WebP. The alternative text is for search engines and screen readers. -->
<h1 align="center"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="../../../assets/banner.webp">
  <source type="video/quicktime" srcset="../../../assets/banner.mov">
  <img src="../../../assets/banner.avif" alt="Steam Idle Automation. 32 her najednou. Nulová námaha." width="100%">
</picture></h1>

<div align="center">

🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · [Polski](../pl/README.md) · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md) · [Bahasa Indonesia](../id/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md) · [Español (Latinoamérica)](../es-419/README.md) · [Português (Portugal)](../pt-PT/README.md) · [Bahasa Melayu](../ms/README.md) · **Čeština** · [Magyar](../hu/README.md) · [Română](../ro/README.md) · [Svenska](../sv/README.md) · [Ελληνικά](../el/README.md) · [Български](../bg/README.md) · [Dansk](../da/README.md) · [Suomi](../fi/README.md) · [Norsk bokmål](../nb/README.md) · [Hrvatski](../hr/README.md) · [Slovenčina](../sk/README.md) · [Lietuvių](../lt/README.md) · [Slovenščina](../sl/README.md) · [Latviešu](../lv/README.md) · [Eesti](../et/README.md) · [Gaeilge](../ga/README.md)

</div>

## Sbírejte herní dobu bez hraní

Tento program sbírá herní dobu pro vaše hry na Steamu, **až pro 32 najednou a bez spuštění jediné z nich**. Kliknete na Spustit, dojdete si pro kávu a vaše knihovna se odpracuje sama.

K tomu achievementy, hry zdarma, sběratelské karty, statistiky a aplikace do telefonu. To všechno bydlí v pořádném okně: žádný terminál, žádné konfigurační soubory, žádný diplom z informatiky.

**[⬇️ Stáhnout](#stažení)** · **[🚀 První kroky](https://github.com/Rheinwolf/steam-idle-automation/wiki/cs-Getting-Started)** · **[📖 Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/cs-Home)** · **[💬 Discord](https://discord.gg/tMVYPW7TgJ)**

> [!IMPORTANT]
> **Než začnete, přečtěte si prosím jednou tohle**
>
> **Kdo to postavil.** Celý kód píše umělá inteligence (Claude), ani jediný řádek není můj. Nápady, funkce, vzhled a zkoušení jsou ode mě. Programovat neumím a stejně mě to nesmírně baví. Říkám to otevřeně, abyste se mohli sami rozhodnout, jestli programu věříte. Veškerý zdrojový kód je tady a zkontrolovat ho smí každý.
>
> **Proč to existuje.** Mnoho podobných nástrojů je hlavně text, terminál a konfigurační soubory. Chtělo to rozhraní, kterému každý hned rozumí, s dálkovým ovládáním v telefonu a vším, co k tomu patří.
>
> **Co si o tom myslí Steam.** Nic dobrého. Oddíl 4 [Smlouvy o užívání služby Steam](https://store.steampowered.com/subscriber_agreement/) automatické programy zakazuje a jako příklad uvádí předstíranou herní dobu. Valve proto může účet omezit nebo zrušit, i bez varování. Vlastní pravidla mohou mít i jednotlivé hry. Používejte proto program jen se **svým vlastním** účtem a **nikdy s hrami, které mají ochranu anti-cheat**: tam to může skončit banem. Odemykání achievementů je ve výchozím stavu vypnuté.
>
> **Odpovědnost a licence.** Program používáte na vlastní riziko, neexistuje žádná záruka. Zdrojový kód je pod [licencí MIT](../../../LICENSE): smíte ho používat, měnit a sdílet, dokud u něj zůstane text licence. Hotový program pro PC je kvůli knihovně oken uvnitř pod GPLv3. Tento projekt není nijak spojen se společností Valve Corporation. Steam a logo Steam jsou ochranné známky společnosti Valve Corporation.
>
> **Pomoc je velmi vítaná.** Protože neumím programovat, platí každé upozornění dvojnásob: chyba, nápad nebo kostrbatá věta, protože i překlady píše umělá inteligence. Všechny cesty najdete v části [Komunita](#komunita).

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

## Stažení

| Vaše zařízení | Tento soubor ze [stránky vydání](https://github.com/Rheinwolf/steam-idle-automation/releases/latest) |
|---|---|
| **Windows** 10 · 11 | `…-Windows-Setup.exe` |
| **Mac** (Apple Silicon) | `…-macOS-Setup.dmg` |
| **Linux** · Steam Deck | `…-Linux-Setup.run` |
| **Android** | `…-Android.apk` |
| **iPhone · iPad** | `…-iOS-unsigned.ipa` |

Potom spusťte Steam, otevřete program a klikněte na **Test (2 min)**. Pokud Steam ukazuje běžící hru, všechno funguje a o zbytek se postará **▶ Spustit**. Program se nikdy neptá na vaše heslo ke Steamu.

📖 [Instalace](https://github.com/Rheinwolf/steam-idle-automation/wiki/cs-Installation)

# Co umí

<sub>Hry, jména a čísla na všech obrázcích jsou vymyšlené.</sub>

## ⏱ Herní doba

Vy určíte cíl, program se propracuje seznamem: pevný počet hodin, obvyklá doba dohrání hry, nebo dokud nestála za svou cenu. Když sami spustíte hru, udělá jí místo.

<img src="../../screenshots/cs/playtime.webp" alt="Herní doba" width="100%">

📖 [Herní doba](https://github.com/Rheinwolf/steam-idle-automation/wiki/cs-Playtime)

## 🏆 Achievementy

Podívejte se, co které hře ještě chybí, a pokud chcete, odemkněte to. O tempu a pořadí rozhodujete vy, třeba tak pohodlně jako skuteční hráči, místo všeho během jediné sekundy.

<img src="../../screenshots/cs/achievements.webp" alt="Achievementy" width="100%">

📖 [Achievementy](https://github.com/Rheinwolf/steam-idle-automation/wiki/cs-Achievements)

## 🎁 Hry zdarma a sběratelské karty

Najde balíčky Steamu zdarma a přidává je na pozadí, v rámci limitu Steamu. Řekne vám o hrách zdarma na Epicu, GOG a Prime a cestou sbírá sběratelské karty, pokud chcete.

<img src="../../screenshots/cs/free-packages.webp" alt="Hry zdarma a sběratelské karty" width="100%">

📖 [Free Packages](https://github.com/Rheinwolf/steam-idle-automation/wiki/cs-Free-Packages)

## 📚 Hromada hanby

Všechno, co jste koupili a nikdy se toho nedotkli, i s časem potřebným k dohrání. Počítají se jen skutečné hodiny, idlování se odečítá. Podvádět sám sebe by stejně byla hloupost.

<img src="../../screenshots/cs/library.webp" alt="Hromada hanby" width="100%">

## 🎲 Herní večer

Zaškrtněte, kdo dnes večer hraje, a uvidíte, které hry máte všichni, komu která chybí a kolik stojí. Když se nedohodnete, program losuje.

<img src="../../screenshots/cs/friends.webp" alt="Herní večer" width="100%">

## 📊 Statistiky

Vaše celková herní doba, vaše příčka a den, kdy dosáhnete dalšího milníku. Odtud otevřete i ohlédnutí za rokem, herní deník, chybějící DLC a víc než tucet dalších nástrojů.

<img src="../../screenshots/cs/statistics.webp" alt="Statistiky" width="100%">

📖 [Další nástroje](https://github.com/Rheinwolf/steam-idle-automation/wiki/cs-Extra-Tools)

## 📱 Aplikace pro Android

Všechno vidíte a ovládáte z gauče, doma i na cestách, šifrovaně a bez účtu. S widgetem, oznámeními a ohlédnutím za rokem; umí se sama aktualizovat.

<img src="../../screenshots/cs/android.webp" alt="Aplikace pro Android" width="100%">

📖 [Ovládání z telefonu](https://github.com/Rheinwolf/steam-idle-automation/wiki/cs-Phone-Remote)

## 🍏 iPhone, iPad a Mac

**iPhone a iPad:** vlastní aplikace ve skleněném vzhledu Applu se vším, co ukazuje aplikace pro Android, navíc se Siri a živými aktivitami. V App Storu není. Nainstalujete ji pomocí [Sideloadly](https://sideloadly.io/) a svého bezplatného Apple ID; Apple ji pak nechá běžet vždy 7 dní a Sideloadly ji z PC obnovuje. Widgety a skutečné push zprávy zůstávají s bezplatným Apple ID většinou vypnuté.

<img src="../../screenshots/cs/iphone.webp" alt="iPhone, iPad a Mac" width="100%">

**Mac:** stejný program jako ve Windows, pro Macy s Apple Silicon. Při prvním spuštění na něj jednou klikněte pravým tlačítkem a zvolte **Otevřít**, protože Apple aplikaci nezná. Na Macu Steam neprozradí, kterou hru právě hrajete sami, takže tam chybí funkce, které na to čekají.

## 🧭 Rozšíření prohlížeče

Přímo na stránkách Steamu ukazuje, jak daleko hra je, jakou má hodnotu a jestli běží. Spouštět a zastavovat můžete i odtud.

<img src="../../screenshots/cs/browser.webp" alt="Rozšíření prohlížeče" width="100%">

## 🤖 Asistenti s umělou inteligencí

Zeptejte se Clauda, ChatGPT nebo jiných: „Jak daleko je moje knihovna?“ Číst smějí, až když to zapnete, a ovládat až po druhém souhlasu.

<img src="../../screenshots/cs/assistants.webp" alt="Asistenti s umělou inteligencí" width="100%">

📖 [Asistenti s umělou inteligencí (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/cs-AI-Assistants) · [Příkazová řádka a serverový režim](https://github.com/Rheinwolf/steam-idle-automation/wiki/cs-Command-Line-and-Server)

## 🎨 Vzhled

Deset designů nebo vlastní barvy, přes 1 800 písem, 41 jazyků a 3 nářečí. Včetně dolnoněmčiny, protože proč ne.

<img src="../../screenshots/cs/designs.webp" alt="Vzhled" width="100%">

## 🔑 Potřebuji klíč API?

Ne. Bez klíče čte program vaši knihovnu přímo ze Steamu. S [bezplatným klíčem](https://steamcommunity.com/dev/apikey) zná i hodiny z vašich ostatních zařízení, pokud jsou podrobnosti o vašich hrách veřejné.

📖 [S klíčem API, nebo bez něj?](https://github.com/Rheinwolf/steam-idle-automation/wiki/cs-Getting-Started#s-klíčem-api-nebo-bez-něj) · [Data a soukromí](https://github.com/Rheinwolf/steam-idle-automation/wiki/cs-Data-and-Privacy)

# Jak to všechno začalo

První verze byla přesně jeden řádek textu. To bylo 13. prosince 2026.

**0.0.6 · První skutečné okno** · 13. prosince 2026

<img src="../../history/v0.0.6.webp" alt="První skutečné okno" width="100%">

**0.6.5 · Aplikace do telefonu** · 19. prosince 2026

<img src="../../history/v0.6.5.webp" alt="Aplikace do telefonu" width="100%">

**1.5.8 · Nové okno** · 22. prosince 2026

<img src="../../history/v1.5.8.webp" alt="Nové okno" width="100%">

**3.6.8 · Přidává se server na Discordu** · 31. prosince 2026

<img src="../../history/v3.6.8.webp" alt="Přidává se server na Discordu" width="100%">

**📜 [Celý příběh se všemi velkými aktualizacemi a obrázky](HISTORY.md)** · [Plán vývoje](ROADMAP.md) · [Seznam změn](CHANGELOG.md)

# Komunita

**[💬 Přidejte se na server Discord](https://discord.gg/tMVYPW7TgJ)**: fóra pro otázky, chyby a přání, k tomu každá aktualizace ve vašem jazyce.

| 🐞 [Nahlásit chybu](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) | 💡 [Navrhnout nápad](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) | 🌍 [Opravit překlad](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) |
|---|---|---|
| 🗨️ [Začít diskusi](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general) | ❓ [Časté otázky a řešení potíží](https://github.com/Rheinwolf/steam-idle-automation/wiki/cs-FAQ) | 🆘 [Pomoc a kontakt](SUPPORT.md) |

Platí [pravidla chování](CODE_OF_CONDUCT.md). Zkráceně: buďte milí.

# Pro vývojáře

| 🛠️ [Jak přispět](CONTRIBUTING.md) | 📘 [Příručka pro vývojáře](https://github.com/Rheinwolf/steam-idle-automation/wiki/cs-Developer-Guide) | 🔌 [API pro dálkové ovládání](../../REMOTE_API.md) |
|---|---|---|
| 🧭 [API pro prohlížeč](../../BROWSER_API.md) | 🤖 [MCP](../../MCP.md) | 🔒 [Bezpečnostní zásady](SECURITY.md) |
| ✍️ [Zásady podepisování kódu](CODE_SIGNING.md) | ♿ [Přístupnost](ACCESSIBILITY.md) | 📖 [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/cs-Home) |

# Licence

[MIT](../../../LICENSE) – překlady této stránky jsou tu pro pohodlí; závazná je anglická verze.

Zabalený program v Pythonu obsahuje také PySide6 (LGPLv3) a PySide6-Fluent-Widgets (GPLv3), a proto se předává za podmínek GPLv3. Zdrojový kód v tomto repozitáři zůstává pod MIT. QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).
