<!-- The banner is the heading. Safari gets the video, because it plays animated pictures in slow motion; GitHub serves .mov as a video, .mp4 not. All other browsers get the AVIF, and who has switched off animations the still WebP. The alternative text is for search engines and screen readers. -->
<h1 align="center"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="../../../assets/banner.webp">
  <source type="video/quicktime" srcset="../../../assets/banner.mov">
  <img src="../../../assets/banner.avif" alt="Steam Idle Automation. 32 gry naraz. Zero wysiłku." width="100%">
</picture></h1>

<div align="center">

🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · **Polski** · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md) · [Bahasa Indonesia](../id/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md) · [Español (Latinoamérica)](../es-419/README.md) · [Português (Portugal)](../pt-PT/README.md) · [Bahasa Melayu](../ms/README.md) · [Čeština](../cs/README.md) · [Magyar](../hu/README.md) · [Română](../ro/README.md) · [Svenska](../sv/README.md) · [Ελληνικά](../el/README.md) · [Български](../bg/README.md) · [Dansk](../da/README.md) · [Suomi](../fi/README.md) · [Norsk bokmål](../nb/README.md) · [Hrvatski](../hr/README.md) · [Slovenčina](../sk/README.md) · [Lietuvių](../lt/README.md) · [Slovenščina](../sl/README.md) · [Latviešu](../lv/README.md) · [Eesti](../et/README.md) · [Gaeilge](../ga/README.md)

</div>

## Zbieraj czas gry bez grania

Ten program zbiera czas gry w twoich grach na Steam, **do 32 naraz i bez uruchamiania choćby jednej z nich**. Klikasz Start, idziesz po kawę, a twoja biblioteka odrabia się sama.

Do tego dochodzą osiągnięcia, darmowe gry, karty kolekcjonerskie, statystyki i aplikacja na telefon. Wszystko w prawdziwym oknie: bez terminala, bez plików konfiguracyjnych i bez dyplomu z informatyki.

**[⬇️ Pobieranie](#pobieranie)** · **[🚀 Pierwsze kroki](https://github.com/Rheinwolf/steam-idle-automation/wiki/pl-Getting-Started)** · **[📖 Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/pl-Home)** · **[💬 Discord](https://discord.gg/tMVYPW7TgJ)**

> [!IMPORTANT]
> **Przeczytaj to raz, zanim zaczniesz**
>
> **Kto to zbudował.** Cały kod pisze AI (Claude), ani jedna linijka nie jest moja. Ode mnie pochodzą pomysły, funkcje, wygląd i testy. Nie umiem programować, a mimo to mam z tego ogromną frajdę. Mówię o tym otwarcie, bo decyzja, czy zaufać programowi, należy do ciebie. Cały kod źródłowy leży tutaj i każdy może go sprawdzić.
>
> **Dlaczego powstał.** Wiele podobnych narzędzi to głównie tekst, terminal i pliki konfiguracyjne. Chodziło mi o interfejs, który każdy od razu zrozumie, ze sterowaniem z telefonu i wszystkim, co do tego należy.
>
> **Co na to Steam.** Nic dobrego. Punkt 4 [Umowy użytkownika Steam](https://store.steampowered.com/subscriber_agreement/) zabrania zautomatyzowanych programów i jako przykład podaje udawany czas gry. Valve może więc ograniczyć lub zamknąć konto, także bez ostrzeżenia. Poszczególne gry też mogą mieć własne zasady. Używaj więc programu tylko na **własnym** koncie i **nigdy z grami, które mają zabezpieczenie przed oszustwami**: tam może się to skończyć banem. Odblokowywanie osiągnięć jest domyślnie wyłączone.
>
> **Odpowiedzialność i licencja.** Używasz programu na własne ryzyko, bez żadnej gwarancji. Kod źródłowy jest na [licencji MIT](../../../LICENSE): możesz go używać, zmieniać i przekazywać dalej, o ile dołączony jest tekst licencji. Gotowy program na PC jest na licencji GPLv3 z powodu zawartej w nim biblioteki okien. Projekt nie jest powiązany z Valve Corporation. Steam i logo Steam są znakami towarowymi Valve Corporation.
>
> **Każda pomoc jest mile widziana.** Ponieważ nie umiem programować, każda wskazówka liczy się podwójnie: błąd, pomysł albo krzywe zdanie, bo tłumaczenia też pisze AI. Wszystkie sposoby są w sekcji [Społeczność](#społeczność).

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

## Pobieranie

| Twoje urządzenie | Ten plik ze [strony wydań](https://github.com/Rheinwolf/steam-idle-automation/releases/latest) |
|---|---|
| **Windows** 10 · 11 | `…-Windows-Setup.exe` |
| **Mac** (Apple Silicon) | `…-macOS-Setup.dmg` |
| **Linux** · Steam Deck | `…-Linux-Setup.run` |
| **Android** | `…-Android.apk` |
| **iPhone · iPad** | `…-iOS-unsigned.ipa` |

Potem uruchom Steam, otwórz program i kliknij **Test (2 min)**. Jeśli Steam pokazuje uruchomioną grę, wszystko działa, a **▶ Start** załatwi resztę. Program nigdy nie pyta o hasło do Steam.

📖 [Instalacja](https://github.com/Rheinwolf/steam-idle-automation/wiki/pl-Installation)

# Co potrafi

<sub>Gry, nazwy i liczby na wszystkich obrazkach są zmyślone.</sub>

## ⏱ Czas gry

Ty ustalasz cel, program odhacza listę: stała liczba godzin, zwykły czas przejścia gry albo tyle, aż jej cena się zwróci. Gdy uruchomisz grę ręcznie, program zrobi jej miejsce.

<img src="../../../docs/screenshots/pl/playtime.webp" alt="Czas gry" width="100%">

📖 [Czas gry](https://github.com/Rheinwolf/steam-idle-automation/wiki/pl-Playtime)

## 🏆 Osiągnięcia

Zobacz, czego brakuje w każdej grze, i odblokuj to, jeśli chcesz. Tempo i kolejność ustalasz ty, na życzenie tak spokojnie jak prawdziwi gracze, a nie wszystko w sekundę.

<img src="../../../docs/screenshots/pl/achievements.webp" alt="Osiągnięcia" width="100%">

📖 [Osiągnięcia](https://github.com/Rheinwolf/steam-idle-automation/wiki/pl-Achievements)

## 🎁 Darmowe gry i karty kolekcjonerskie

Znajduje darmowe pakiety Steam i odbiera je w tle, w granicach limitu Steam. O darmowych grach w Epic, GOG i Prime da ci znać, a karty kolekcjonerskie na życzenie zbierze przy okazji.

<img src="../../../docs/screenshots/pl/free-packages.webp" alt="Darmowe gry i karty kolekcjonerskie" width="100%">

📖 [Free Packages](https://github.com/Rheinwolf/steam-idle-automation/wiki/pl-Free-Packages)

## 📚 Kupka wstydu

Wszystko, co zostało kupione i nigdy nietknięte, z czasem potrzebnym na przejście. Liczą się tylko prawdziwe godziny, idling jest odjęty. Oszukiwanie samego siebie byłoby zresztą głupie.

<img src="../../../docs/screenshots/pl/library.webp" alt="Kupka wstydu" width="100%">

## 🎲 Wieczór gier

Zaznacz, kto dziś gra, a zobaczysz, które gry macie wszyscy, komu czego brakuje i ile to kosztuje. Jeśli się nie dogadacie, program losuje.

<img src="../../../docs/screenshots/pl/friends.webp" alt="Wieczór gier" width="100%">

## 📊 Statystyki

Twój łączny czas gry, twoje miejsce i dzień, w którym osiągniesz następny etap. Stąd otworzysz też podsumowanie roku, dziennik gry, brakujące DLC i kilkanaście innych narzędzi.

<img src="../../../docs/screenshots/pl/statistics.webp" alt="Statystyki" width="100%">

📖 [Dodatkowe narzędzia](https://github.com/Rheinwolf/steam-idle-automation/wiki/pl-Extra-Tools)

## 📱 Aplikacja na Androida

Zobacz wszystko i steruj wszystkim z kanapy, w domu i w drodze, z szyfrowaniem i bez konta. Z widżetem, powiadomieniami i podsumowaniem roku; potrafi sama się aktualizować.

<img src="../../../docs/screenshots/pl/android.webp" alt="Aplikacja na Androida" width="100%">

📖 [Pilot w telefonie](https://github.com/Rheinwolf/steam-idle-automation/wiki/pl-Phone-Remote)

## 🍏 iPhone, iPad i Mac

**iPhone i iPad:** osobna aplikacja w szklanym stylu Apple ze wszystkim, co pokazuje aplikacja na Androida, do tego Siri i Aktywności na żywo. Nie ma jej w App Store. Instalujesz ją przez [Sideloadly](https://sideloadly.io/) ze swoim darmowym Apple ID; Apple pozwala jej wtedy działać po 7 dni, a Sideloadly odnawia ją z PC. Widżety i prawdziwe powiadomienia push z darmowym Apple ID zwykle nie działają.

<img src="../../../docs/screenshots/pl/iphone.webp" alt="iPhone, iPad i Mac" width="100%">

**Mac:** ten sam program co w Windows, dla Maców z Apple Silicon. Przy pierwszym uruchomieniu kliknij raz prawym przyciskiem i wybierz **Otwórz**, bo Apple nie zna tej aplikacji. Na Macu Steam nie zdradza, w co właśnie grasz, dlatego brakuje tam funkcji, które na to czekają.

## 🧭 Rozszerzenie przeglądarki

Pokazuje bezpośrednio na stronach Steam, jak daleko jest gra, ile jest warta i czy właśnie działa. Stamtąd można ją też uruchomić i zatrzymać.

<img src="../../../docs/screenshots/pl/browser.webp" alt="Rozszerzenie przeglądarki" width="100%">

## 🤖 Asystenci AI

Zapytaj Claude, ChatGPT albo innych: „Jak daleko jest moja biblioteka?” Czytać mogą dopiero, gdy to włączysz, a sterować tylko po drugim „tak”.

<img src="../../../docs/screenshots/pl/assistants.webp" alt="Asystenci AI" width="100%">

📖 [Asystenci AI (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/pl-AI-Assistants) · [Wiersz poleceń i tryb serwera](https://github.com/Rheinwolf/steam-idle-automation/wiki/pl-Command-Line-and-Server)

## 🎨 Wygląd

Dziesięć motywów albo własne kolory, ponad 1800 czcionek, 41 języki i 3 dialekty. W tym dolnoniemiecki, bo się dało.

<img src="../../../docs/screenshots/pl/designs.webp" alt="Wygląd" width="100%">

## 🔑 Czy potrzebuję klucza API?

Nie. Bez klucza program czyta bibliotekę bezpośrednio ze Steam. Z [darmowym kluczem](https://steamcommunity.com/dev/apikey) zna też godziny z twoich innych urządzeń, jeśli szczegóły gier są publiczne.

📖 [Z kluczem API czy bez?](https://github.com/Rheinwolf/steam-idle-automation/wiki/pl-Getting-Started#z-kluczem-api-czy-bez) · [Dane i prywatność](https://github.com/Rheinwolf/steam-idle-automation/wiki/pl-Data-and-Privacy)

# Jak to się zaczęło

Pierwsza wersja to była dokładnie jedna linijka tekstu. Było to 13 grudnia 2026.

**0.0.6 · Pierwsze prawdziwe okno** · 13 grudnia 2026

<img src="../../../docs/history/v0.0.6.webp" alt="Pierwsze prawdziwe okno" width="100%">

**0.6.5 · Aplikacja na telefon** · 19 grudnia 2026

<img src="../../../docs/history/v0.6.5.webp" alt="Aplikacja na telefon" width="100%">

**1.5.8 · Nowe okno** · 22 grudnia 2026

<img src="../../../docs/history/v1.5.8.webp" alt="Nowe okno" width="100%">

**3.6.8 · Serwer Discord opowiada** · 31 grudnia 2026

<img src="../../../docs/history/v3.6.8.webp" alt="Serwer Discord opowiada" width="100%">

**📜 [Cała historia ze wszystkimi dużymi aktualizacjami i obrazkami](HISTORY.md)** · [Plan rozwoju](ROADMAP.md) · [Dziennik zmian](CHANGELOG.md)

# Społeczność

**[💬 Dołącz do serwera Discord](https://discord.gg/tMVYPW7TgJ)**: fora na pytania, błędy i życzenia, a do tego każda aktualizacja w twoim języku.

| 🐞 [Zgłoś błąd](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=bug.yml) | 💡 [Zaproponuj pomysł](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=idea.yml) | 🌍 [Popraw tłumaczenie](https://github.com/Rheinwolf/steam-idle-automation-feedback/issues/new?template=translation.yml) |
|---|---|---|
| 🗨️ [Rozpocznij dyskusję](https://github.com/Rheinwolf/steam-idle-automation-feedback/discussions/new?category=general) | ❓ [FAQ i rozwiązywanie problemów](https://github.com/Rheinwolf/steam-idle-automation/wiki/pl-FAQ) | 🆘 [Pomoc i kontakt](SUPPORT.md) |

Obowiązuje [kodeks postępowania](CODE_OF_CONDUCT.md). W skrócie: bądźmy dla siebie mili.

# Dla programistów

| 🛠️ [Jak pomóc](CONTRIBUTING.md) | 📘 [Przewodnik dla programistów](https://github.com/Rheinwolf/steam-idle-automation/wiki/pl-Developer-Guide) | 🔌 [Remote API](../../REMOTE_API.md) |
|---|---|---|
| 🧭 [Browser API](../../BROWSER_API.md) | 🤖 [MCP](../../MCP.md) | 🔒 [Polityka bezpieczeństwa](SECURITY.md) |
| ✍️ [Zasady podpisywania kodu](CODE_SIGNING.md) | ♿ [Dostępność](ACCESSIBILITY.md) | 📖 [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/pl-Home) |

# Licencja

[MIT](../../../LICENSE) – prawnie wiążący jest wyłącznie angielski tekst licencji.

Gotowy program w Pythonie zawiera też PySide6 (LGPLv3) i PySide6-Fluent-Widgets (GPLv3), dlatego jest rozpowszechniany na warunkach GPLv3. Kod źródłowy w tym repozytorium pozostaje na licencji MIT. QR: [qrcodegen](../../../packaging/third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).

<sub>To jest tłumaczenie. Rozstrzygająca jest wersja angielska.</sub>
