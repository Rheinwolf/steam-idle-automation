# <img src="../../../assets/icon.png" alt="" width="64" align="center"> Steam Idle Automation

<!-- badges:start -->
[![Build](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/release.yml?branch=main&label=Build&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/release.yml?query=branch%3Amain)
[![Tests](https://img.shields.io/github/actions/workflow/status/Rheinwolf/steam-idle-automation/tests.yml?branch=main&label=Tests&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/actions/workflows/tests.yml?query=branch%3Amain)
[![Updated](https://img.shields.io/github/last-commit/Rheinwolf/steam-idle-automation/main?label=Updated&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/commits/main)
[![Downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![License](https://img.shields.io/github/license/Rheinwolf/steam-idle-automation?label=License&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/blob/main/LICENSE)

[![Languages](https://img.shields.io/badge/Languages-17-blue?logo=googletranslate&logoColor=white)](https://github.com/Rheinwolf/steam-idle-automation/tree/main/docs/i18n)
[![Platforms](https://img.shields.io/badge/Platforms-Windows%20%7C%20Linux%20%7C%20macOS%20%7C%20Android%20%7C%20iOS-8a2be2)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Wiki](https://img.shields.io/badge/Read-wiki-ff69b4?logo=github)](https://github.com/Rheinwolf/steam-idle-automation/wiki)

[![Stable](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?label=Stable&logo=github&color=blue)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: released](https://img.shields.io/github/release-date/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)
[![Stable: downloads](https://img.shields.io/github/downloads/Rheinwolf/steam-idle-automation/latest/total?label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)

[![Newest build](https://img.shields.io/github/v/release/Rheinwolf/steam-idle-automation?include_prereleases&sort=semver&label=Newest%20build&logo=github&color=orange)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: released](https://img.shields.io/github/release-date-pre/Rheinwolf/steam-idle-automation?label=Released&logo=github)](https://github.com/Rheinwolf/steam-idle-automation/releases)
[![Newest build: downloads](https://img.shields.io/github/downloads-pre/Rheinwolf/steam-idle-automation/latest/total?sort=semver&label=Downloads&logo=github&color=brightgreen)](https://github.com/Rheinwolf/steam-idle-automation/releases)
<!-- badges:end -->

> 🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · **Polski** · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md)

> ℹ️ To jest tłumaczenie. Wiążąca jest wersja angielska.

Zestaw narzędzi „wszystko w jednym” z interfejsem graficznym dla **Twojej własnej** biblioteki Steam: nalicza czas gry, odblokowuje osiągnięcia w wybranym tempie (opcjonalnie, domyślnie wyłączone), odbiera darmowe pakiety Steam i oferuje wiele innych pomocników Steam – bez faktycznego uruchamiania gier, bez terminala i bez ręcznej edycji plików konfiguracyjnych. To jeden program dla Windows, macOS (Apple Silicon) i Linux, plus opcjonalny pilot w telefonie (Android/iOS).

> ✅ **Aktualne wydanie ([GitHub Releases](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)) – Windows x64, macOS Apple Silicon (ARM64), Linux x86_64 i Linux ARM64.** Gotowe pakiety na wszystkie 4 platformy (Windows `.exe`, macOS ARM64 `.dmg`, Linux `.tar.gz` + `.deb`), biblioteka lokalna/API, czas gry, osiągnięcia (7 trybów kolejności), Free Packages z mini-przeglądarką i wspólny folder `Documents/Steam Idle Automation`.

<!-- tour:start -->
## 📸 Rzut oka do środka

<a href="../../../docs/screenshots/pl/playtime.webp"><img src="../../../docs/screenshots/pl/playtime.webp" alt="Czas gry" width="100%"></a>

**Czas gry:** Do 30 gier działa jednocześnie. Zielone wiersze są uruchomione, pasek pokazuje, ile brakuje do celu, a kafelki u góry mówią, kiedy wszystko będzie gotowe.

<table>
<tr>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/pl/achievements.webp"><img src="../../../docs/screenshots/pl/achievements.webp" alt="Osiągnięcia" width="100%"></a><br>
<b>Osiągnięcia</b><br>
Zobacz, ilu osiągnięć brakuje w każdej grze. Odblokowywanie jest domyślnie wyłączone; tempo i kolejność ustalasz sam(a).
</td>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/pl/free-packages.webp"><img src="../../../docs/screenshots/pl/free-packages.webp" alt="Darmowe pakiety" width="100%"></a><br>
<b>Darmowe pakiety</b><br>
Znajduje darmowe pakiety Steam i odbiera je w tle, w granicach limitu Steam. Filtry po prawej decydują, co dostaniesz.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/pl/statistics.webp"><img src="../../../docs/screenshots/pl/statistics.webp" alt="Statystyki" width="100%"></a><br>
<b>Statystyki</b><br>
Twój łączny czas gry z odliczaniem do następnego progu, twoja ranga i przybliżona data jego osiągnięcia.
</td>
<td width="50%" valign="top">
<a href="../../../docs/screenshots/pl/designs.webp"><img src="../../../docs/screenshots/pl/designs.webp" alt="Wyglądy" width="100%"></a><br>
<b>Wyglądy</b><br>
Dziesięć gotowych wyglądów albo własne kolory. Wystarczy jedno kliknięcie, okno zmienia się od razu.
</td>
</tr>
</table>

<sub>Kliknij obraz, aby go powiększyć. Gry i liczby na obrazach są zmyślone.</sub>
<!-- tour:end -->

## Jeden program na PC

Steam Idle Automation to **jeden program** dla Windows, macOS i Linux, wszędzie z tym samym oknem.

| | 🐍 **Steam Idle Automation** |
|---|---|
| Windows | `…-Setup.exe` / `…-Portable.exe` |
| Windows ARM64 | `…-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe` |
| macOS | `…-macos-arm64.dmg` / `…-macos-arm64-Portable.zip` |
| Linux | `…-linux-….tar.gz` / `.deb` / `-Portable.AppImage` |
| Dziennik zmian | [CHANGELOG.md](CHANGELOG.md) · [CHANGELOG-Python.md](CHANGELOG-Python.md) |

Tylko dwa pliki aktualizacji `…-Python-Tkinter-…-Update.zip` mają jeszcze starą nazwę, aby wersje do 5.0.8 znalazły swoją aktualizację. Samego Tkintera nie ma od 4.7.0.

**🧩 Jeden Setup na system:** Windows `…-Windows-Setup.exe` (animowany, sam wybiera x64 lub ARM64), Linux `…-Linux-Setup.run` (animowany, sam wybiera x86_64 lub ARM64, uruchom przez `sh <plik>`) i macOS `…-macOS-Setup.dmg`. Wszystkie pojedyncze pliki z tabeli powyżej (Setupy, Portable, pakiety) są w `…-All-Files.zip` na stronie wydania.

**🎒 Wersja przenośna na Linux i Maca:** `…-linux-x86_64-Portable.AppImage` (lub `-arm64-`) to JEDEN plik – nadaj mu prawo wykonywania (`chmod +x` albo *Właściwości → Zezwól na uruchamianie*) i kliknij dwukrotnie, bez instalacji. Na Macu rozpakuj `…-macos-arm64-Portable.zip` i uruchom `SteamIdleAutomation.app` (za pierwszym razem: prawy klik → **Otwórz**, bo aplikacja nie jest podpisana przez Apple).

Program sam szuka aktualizacji. Od 3.6.8 aktualizuje się w kilka sekund bez instalatora: pobiera `…-Update.zip` w tle, a **⟳ Update now** podmienia pliki, podczas gdy gry działają dalej.

**Program Flutter na PC został zakończony:** jego ostatnia wersja to v4.7.0 i pozostaje dostępna na [osobnej stronie](https://github.com/Rheinwolf/steam-idle-automation/releases/tag/last-flutter-pc-app). Zainstalowana kopia działa dalej, ale nie dostaje już aktualizacji. Ustawienia i postępy są wspólne: zainstaluj program z tego wydania i kontynuuj. Aplikacje na telefon zostają i są w każdym wydaniu.

## Co robi

- Wczytuje całą Twoją bibliotekę Steam przez Steam Web API (`IPlayerService/GetOwnedGames`, łącznie z uruchamianymi grami free-to-play).
- Dla każdej gry uruchamia niewidoczny proces w tle. Proces rejestruje się w Steam z AppID gry przez `steam_api64.dll` (Steamworks Flat API przez `ctypes`), dzięki czemu Steam pokazuje grę jako „uruchomioną” i nalicza czas gry.
- **Opcjonalnie:** odblokowuje wszystkie osiągnięcia gry (**domyślnie wyłączone**).
- Utrzymuje każdą grę przez ustawiany czas (domyślnie: 12 godzin), a potem poprawnie ją zamyka.
- Do 30 gier jednocześnie (limit Steam to 32), z możliwością zmiany.
- Pomija gry już ukończone (postęp jest zapisywany, więc możesz przerwać i kontynuować później), gry powyżej limitu godzin oraz listę wykluczeń (domyślnie gry wieloosobowe/z anti-cheatem, takie jak CS2, Dota 2, TF2, PUBG, Apex Legends, Rust, Rainbow Six Siege i GTA V).
- Okno dziennika na żywo, pasek stanu, ustawienia zapisywane w `config.json`, uruchamianie podwójnym kliknięciem `start.bat`.

## Wymagania

- Windows 10 lub 11
- [Python 3.10 lub nowszy](https://www.python.org/downloads/) (podczas instalacji zaznacz **„Add python.exe to PATH”**)
- Klient Steam – uruchomiony i zalogowany
- Klucz Steam Web API i Twój SteamID64 (patrz niżej)
- Kopia `steam_api64.dll` (patrz niżej – **nie** ma jej w tym repozytorium, ponieważ należy do Valve)

## Tryb lokalny (bez klucza API) vs klucz Steam Web API

| Aspekt | ⚡ Tylko lokalny klient Steam (bez klucza) | ✔ Klucz Steam Web API + lokalny cache *(zalecane)* |
|---|---|---|
| **Konfiguracja** | Brak – uruchamia się od razu, wykrywa konto z `loginusers.vdf` | Darmowy klucz z <https://steamcommunity.com/dev/apikey> |
| **Prywatny profil Steam** | ✅ Działa nawet przy prywatnych *Szczegółach gier* | ❌ Wymaga *Szczegóły gier → Publiczne* |
| **Kompletność biblioteki** | Wszystkie lokalnie zbuforowane gry, darmowe licencje, aplikacje i narzędzia (`packageinfo.vdf` / `appinfo.vdf`) | Pełne Web API + lokalny cache razem (nic nie znika) |
| **Dokładność czasu gry** | Lokalne czasy gry zsynchronizowane na **tym PC** (`localconfig.vdf`) | ✅ Dokładne **czasy w chmurze** ze wszystkich PC / Steam Deck |
| **Podgląd osiągnięć z góry** | Tylko gry już zapisane w `appcache/stats/*.bin` (pozostałe pokazują `?`) | ✅ Dokładne `odblokowane / łącznie` dla **każdej** gry (~3 s), automatycznie pomija 100% |
| **Idling i odblokowywanie** | ✅ 100% identyczne (przez działającego klienta Steam + `steam_api64.dll`) | ✅ 100% identyczne (przez działającego klienta Steam + `steam_api64.dll`) |

## Instalacja (krok po kroku)

1. **Pobierz:** na stronie projektu kliknij zielony przycisk **Code** → **Download ZIP** albo pobierz najnowszy ZIP z [Releases](https://github.com/Rheinwolf/steam-idle-automation/releases). Rozpakuj go do wybranego folderu.
2. **Zdobądź `steam_api64.dll`:** otwórz folder biblioteki Steam (np. `C:\Program Files (x86)\Steam\steamapps\common`), wyszukaj `steam_api64.dll` w folderze dowolnej zainstalowanej gry i **skopiuj** go do folderu narzędzia (obok `start.bat`).
3. **Uzyskaj klucz API:** otwórz <https://steamcommunity.com/dev/apikey>, zaloguj się, wpisz `localhost` jako nazwę domeny, zaakceptuj warunki i kliknij **Zarejestruj**. Zachowaj klucz w tajemnicy.
4. **Znajdź swój SteamID64:** w kliencie Steam kliknij swoją nazwę (prawy górny róg) → **Szczegóły konta**. 17-cyfrowa liczba zaczynająca się od `7656119…` to Twój SteamID64.
5. **Uruchom:** kliknij dwukrotnie `start.bat`. Wpisz klucz API i SteamID64, kliknij **Test (2 min)**, aby sprawdzić, czy Steam pokazuje grę jako uruchomioną, potem **Show list**, aby zobaczyć, które gry zostaną przetworzone i ile to potrwa, a na koniec **Start**. Okno możesz zamknąć w każdej chwili – uruchomione gry zostaną poprawnie zamknięte, a przy następnym uruchomieniu praca będzie kontynuowana od miejsca, w którym skończyłeś. `test_worker.bat` pozostaje dostępny do szybkiego testu bez interfejsu.

## 📱 Pilot w telefonie (nowość w 3.0.0)

Steruj programem z przeglądarki telefonu – bez sklepu z aplikacjami, bez konta, bez chmury.

1. **Na PC:** *Ustawienia → Pilot w telefonie → Włącz*. Pojawi się kod QR i 8-znakowy kod parowania.
2. **Na telefonie (ta sama sieć Wi-Fi):** zeskanuj kod QR aparatem. Przy pierwszym uruchomieniu Windows zapyta o zaporę – kliknij *Zezwól na dostęp*.
3. **Jak aplikacja:** iPhone: *Udostępnij → Do ekranu początkowego*; Android: *Zainstaluj aplikację*.

Dostajesz przegląd z postępem i pozostałym czasem, start/stop dla ⏱ Czasu gry, 🏆 Osiągnięć i 🎁 Free Packages, listy z wyszukiwaniem, pojedyncze gry jednym dotknięciem, liczbę gier równolegle, dziennik i powiadomienia (gra osiągnęła cel, dodano pakiety, przebieg zakończony).

- **Poza domem:** zainstaluj [Tailscale](https://tailscale.com/) na PC i telefonie i użyj adresu oznaczonego *Tailscale* (100.x.x.x).
- **Bezpieczeństwo:** domyślnie wyłączony. Każde żądanie wymaga kodu parowania, 10 błędnych kodów blokuje adres na minutę, *Nowy kod* rozłącza wszystkie telefony. Osiągnięcia startują dopiero po potwierdzeniu na telefonie.
- **Szyfrowanie (nowość w 3.2.1):** połączenie to HTTPS z certyfikatem tworzonym przez PC; aplikacja sprawdza jego odcisk z kodu QR, więc nikt po drodze nie podsłucha ani nie podszyje się pod PC. *Nowy certyfikat*: *nigdy*, *przy każdym uruchomieniu* lub *co X dni/tygodni* – sparowane telefony przejmują go same. Przeglądarka ostrzega raz na certyfikat (samopodpisany); to normalne.
- **Programiści:** API dla przyszłej natywnej aplikacji opisano w [docs/REMOTE_API.md](../../REMOTE_API.md).

### 📱 Aplikacja na telefon z Androidem i iPhone (nowość w 3.0.8)

Prawdziwa aplikacja zamiast strony w przeglądarce – te same funkcje, do tego skaner QR, kilka komputerów i powiadomienia w tle. Natywna aplikacja na każdy telefon: Kotlin z Material 3 Expressive od Google na Androidzie, SwiftUI z Liquid Glass na iPhonie (`mobile/`); każde wydanie zawiera ją z tym samym numerem wersji co program na PC.

- **Android:** pobierz `SteamIdleAutomation-vX.Y.Z-Android.apk` z wydania, otwórz i raz zezwól na *Instalowanie nieznanych aplikacji*. Aktualizacje instalują się na starą wersję.
- **iPhone:** pobierz `SteamIdleAutomation-vX.Y.Z-iOS-unsigned.ipa` i zainstaluj przez [Sideloadly](https://sideloadly.io/) z własnym Apple ID (za darmo). Apple pozwala takim aplikacjom działać 7 dni; Sideloadly odnawia je automatycznie, dopóki działa na PC.
- **Parowanie:** na PC włącz *Ustawienia → Pilot w telefonie*, w aplikacji stuknij *Dodaj PC → Skanuj kod QR*.
- **Powiadomienia – prosto z aplikacji w telefonie (4.7.5):** Aplikacja w telefonie utrzymuje własną linię z komputerem, w domu bezpośrednio, a poza domem przez twoją własną skrzynkę. Android pokazuje przy tym małe ciche powiadomienie, które możesz ukryć. Sam wybierasz, co jest zgłaszane. Prawdziwy push wymaga płatnego konta deweloperskiego Apple i klucza we własnej skrzynce Cloudflare. Do tego czasu to iOS decyduje, kiedy aplikacja może sprawdzić, więc wiadomość może się spóźnić.
- **Powiadomienia push na telefon (4.3.1):** gra osiągnęła cel, wszystko gotowe, coś się zatrzymało, dodano nowe darmowe pakiety. Wiadomość dociera teraz także poza domem, bez uruchomionej aplikacji w telefonie. Apple nie pozwala na push w aplikacjach zainstalowanych przez Sideloadly, dlatego wiadomości odbiera darmowa aplikacja *ntfy* (iPhone i Android). Włącz, wpisz raz prywatny kanał w ntfy, wyślij test.

## 🤖 Asystenci AI (MCP) (nowość w 3.5.3)

Zapytaj AI zamiast przeklikiwać listy: *„Jak daleko jest moja biblioteka?”*, *„Które 10 gier jest prawie gotowych?”*, *„Dlaczego Free Packages ma przerwę?”*, *„Jak działa cel cenowy?”* – a jeśli pozwolisz, *„Zatrzymaj czas gry”*.

Program mówi **MCP** (Model Context Protocol) – otwartym standardem, który rozumieją Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio i wiele innych. Jeden interfejs dla każdej AI – żadna nie potrzebuje własnego.

1. *Ustawienia → Asystenci AI (MCP) → Zezwól asystentom AI.*
2. Kliknij **Połącz Claude** → **Otwórz rozszerzenie w Claude** i potwierdź *Zainstaluj* w Claude. Inna aplikacja AI: **Inne aplikacje AI…**, wybierz ją i skopiuj pokazany tekst.
3. Okno pokazuje trzy lampki; trzecia robi się zielona, gdy Claude się zgłosi. Zapytaj Claude: *„Jak daleko jest moja biblioteka Steam?”*

- **Zawsze (tylko odczyt):** stan wszystkich trzech trybów z pozostałym czasem · przeszukiwanie dużych list (tysiące gier) wg nazwy, stanu, postępu, godzin lub otwartych osiągnięć · statystyki listy · znalezienie gry wszędzie · dziennik (sekrety odfiltrowane) · zdarzenia (przebieg zakończony, cel osiągnięty, dodane pakiety) · ta instrukcja w 17 językach.
- **Tylko z *Zezwól na sterowanie*:** start/stop Czasu gry, Osiągnięć i Free Packages · ponowne wczytanie biblioteki · gry jednocześnie · start/stop jednej gry. Osiągnięcia wymagają dodatkowo twojego *tak* na czacie: AI musi najpierw zapytać.
- **Domyślnie wyłączone.** Sterowanie to drugi, osobny przełącznik (pyta raz).
- Nasłuchuje **tylko na 127.0.0.1** – nic w twojej sieci ani w internecie go nie dosięgnie.
- Nigdy nie wydaje klucza Steam Web API, ciasteczek logowania, kodu telefonu ani jego sekretu. Linie dziennika są filtrowane.
- 📖 [Wiki: Asystenci AI (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/pl-AI-Assistants) · [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md) · [Claude plugin](https://github.com/Rheinwolf/steam-idle-automation/tree/main/integrations/claude-plugin)

## ⌨️ Wiersz poleceń i tryb serwera (nowość w 3.9.8)

Uruchamiaj, zatrzymuj i obserwuj wszystko poleceniami tekstowymi albo pozwól programowi działać bez okna, na przykład na domowym serwerze. Steam musi tam działać i być zalogowany. Może z tego korzystać tylko ten komputer i twoje konto użytkownika.

```bash
steam-idle status
steam-idle start playtime
steam-idle serve playtime
```

- **Obraz Dockera:** `ghcr.io/rheinwolf/steam-idle-automation:server` ze Steam i oknem w przeglądarce do logowania. Logujesz się samodzielnie. Logowanie i nabijanie czasu w kontenerze nie były jeszcze testowane z prawdziwym kontem.
- 📖 [Wiki: Wiersz poleceń i tryb serwera](https://github.com/Rheinwolf/steam-idle-automation/wiki/pl-Command-Line-and-Server)

## Plan rozwoju

| Wersja | Zawartość | Status |
|---|---|---|
| 0.1.0 | Szkielet projektu, licencja, dokumentacja, tłumaczenia | ✅ |
| 0.1.1 | Poprawka: przepływ wydania dla repozytorium SHA-256 | ✅ |
| 0.2.0 | Proces w tle (`steam_api64.dll` przez `ctypes`, różne wersje SDK, opcjonalne osiągnięcia) | ✅ |
| 0.3.0 | Interfejs Tkinter, wczytywanie biblioteki, filtry, kolejka, plik postępu, `start.bat` | ✅ |
| 0.4.0 | Nowoczesny ciemny interfejs z podglądem na żywo: uruchomione gry, pozostały czas, paski postępu | ✅ |
| 0.5.0 | Docelowy czas gry: każda gra działa tylko do lekkiego przekroczenia celu, najkrótsze najpierw | ✅ |
| 0.6.0 | Tryb „Tylko osiągnięcia”: odblokowywanie osiągnięć bez nabijania czasu gry | ✅ |
| 0.7.0 | Cała biblioteka: darmowe licencje, zainstalowane aplikacje/narzędzia, własne AppID, filtry, postęp całej biblioteki | ✅ |
| 0.8.0 | Pełna lokalna biblioteka Steam (`appinfo.vdf` / `packageinfo.vdf` / `localconfig.vdf`), automatyczne wykrywanie `steam_api64.dll`, `.exe` portable i instalator | ✅ |
| 0.8.1 | Poprawka: szybki test wydania Windows w GitHub Actions | ✅ |
| 0.8.2 | Poprawka: osiągnięcia z bibliotekami DLL Steam SDK 1.35–1.49 (przez ISteamClient) | ✅ |
| 0.9.0 | Tempo osiągnięć (maks. na grę + odstęp w sek.) i wybierany wspólny folder danych (`Documents\Steam Idle Automation`) | ✅ |
| 0.10.0 | Pełny przegląd osiągnięć (`odblokowane / łącznie`, paski postępu, gry otwarte i ukończone, aktualizacje na żywo) | ✅ |
| 0.10.1 | Przycisk Start zna bieżący tryb, podgląd tempa osiągnięć | ✅ |
| 0.11.0 | Oddzielny limit gier jednocześnie dla osiągnięć (domyślnie 1), niezależny od czasu gry | ✅ |
| 0.12.0 | Opcjonalny klucz API (natychmiastowy tryb lokalny Steam + porównanie zalet i wad, tryb hybrydowy z kluczem) | ✅ |
| 0.13.0 | Automatyczne czyszczenie pozostałości Steam (puste foldery `shadercache` i rejestr dla niezainstalowanych gier), wskazówka w UI i restart Steam jednym kliknięciem | ✅ |
| 0.14.0 | **🎁 Darmowe pakiety i auto-pipeline:** szczegółowe wyszukiwanie i filtry (WSZYSTKIE / bez dem / osiągnięcia / import SteamDB) → dodawanie (pętla 50/godz. w tle) → odświeżenie → osiągnięcia → czas gry | ✅ |
| 0.15.0 | **🎁 Podgląd na żywo Free Packages i sortowanie wg liczby osiągnięć:** 6-kolumnowa tabela na żywo ze szczegółami, `🏆 Najwięcej osiągnięć najpierw`, poprawka CookieJar, test sesji i niezawodne wykrywanie cooldownu | ✅ |
| 0.16.0 | **🎁 Free Packages w Przeglądzie, porządek w Ustawieniach i auto-test cooldownu:** Kompaktowy widok w Przeglądzie (`⏱` / `🏆` / `🎁`), sesja i potok przeniesione do Ustawień, automatyczny test co 60 s i wznowienie od początku bez pominięć | ✅ |
| 0.17.0 | **Wspólna pula 32 slotów, niezależny start/stop, tryb `0 = wył.` / nieskończony oraz strumieniowanie na żywo WSZYSTKICH Free Packages + cache:** Niezależne sterowanie z ostrzeżeniem `32/32`, usunięte stare pole w Dodatkach i pamięć podręczna `free_cache.json` bez limitu `x/50` | ✅ |
| 0.18.0 | **Adaptacyjne ETA we wszystkich 3 trybach (`eta_stats.json`):** Pozostały czas i przewidywana data/godzina ukończenia dla Czasu gry, Osiągnięć i Free Packages (uczy się realnego rytmu przez godziny i dni, stale zwiększając dokładność) + ETA skanowania | ✅ |
| 0.19.0 | **Wirtualizowane pełne tabele (`VirtualTable`, 60 FPS dla 66 000+ wierszy):** Usunięto limit 450 wierszy – wszystkie Free Packages przewijalne z kolumną `#` i zakresem na żywo + wirtualizowana tabela biblioteki i bufor `packageinfo.vdf` | ✅ |
| 0.20.0 | **Auto-odświeżanie (start i na żywo) + Tryb czuwania:** Zawsze odświeża przy starcie, okresowo (domyślnie 3 min) oraz po Free Packages, a po zakończeniu czeka w **⏸ Standby** na nowe gry aż do ręcznego Stop | ✅ |
| 0.21.0 | **Niezawodny skaner 100% Free Packages:** Automatyczne wznawianie `HTTP 429` z odliczaniem i adaptacyjnym tempem oraz ponawianie przy `5xx` / `IncompleteRead` / pustych stronach dla pełnego skanu 10 000–66 000+ pakietów | ✅ |
| 0.22.0 | **Podświetlenie + Dwuklik Steam, Poprawka UTF-8 workera i Skan 100 %:** Klik podświetla wiersz, dwuklik otwiera Steam; naprawiony błąd `cp1252`; deterministyczne `Released_DESC` bez duplikatów + nieblokujące ostrzeżenie sesji | ✅ |
| 0.23.0 | **Wbudowany mini-przeglądarkowy login Steam i auto-odnawianie 24 h (`steam_login.py`):** Przycisk `🌐 Steam Login` automatycznie pobiera `sessionid` + `steamLoginSecure` bez F12 + ciche odnawianie 24 h w tle | ✅ |
| 0.23.1 | **Poprawka Edge Windows 11 dla Mini-Przeglądarki:** Usuwa wczesne anulowanie (`--edge-skip-compat-layer-relaunch`), śledzenie CDP, czyste zamykanie `Browser.close` i przekierowanie na stronę główną Steam | ✅ |
| 0.24.0 | **Ciągłe logowanie debugowe (`debug_log.py`):** 3 poziomy (**Wyłączone** / **Tylko ważne** / **Wszystko** z `worker --debug`, HTTP/CDP/pulą/błędami) w ciągłym `steam_idle.log` z pustymi liniami przy każdym restarcie, ukrywaniem sekretów i paskiem w **📜 Dziennik** | ✅ |
| 0.25.0 | **Bezpieczne autopomijanie po 3 odrzuceniach i klikalne okno «Pominięto ↗»:** Pomija zablokowane regionalnie pakiety po 3 potwierdzonych odrzuceniach poza cooldownem (rotujące sondy), zapisuje powody w `claimed_free.json` i udostępnia klikalne **`X pominięto ↗`** pod **Dodano** (filtr, szukanie, link Steam i **↻ Ponów**) | ✅ |
| 0.25.1 | **Zawsze widoczne, większe paski przewijania:** Minimalna wysokość suwaka 10 % (`virtual_table.py`) dla 25 000–100 000+ wierszy, stały styl ~19 px w kolorze stalowoniebieskim z uchwytem i stały pasek w **📜 Dziennik** | ✅ |
| 0.26.0 | **Menu PPM do ręcznego pomijania pakietów:** Prawy przycisk na wierszu w **🎁 Free Packages** pozwala pominąć/cofnąć, otworzyć Steam lub skopiować ID — działa na żywo podczas cooldownu i trafia do **👤 Pominięto ręcznie** w **`X pominięto ↗`** | ✅ |
| 0.26.1 | **Losowy test w całym katalogu przeciwko 3+ zablokowanym pakietom pod rząd:** Przed cooldownem po 3× `HTTP 500` sprawdza do 2 nowych losowych pakietów z całej listy (brak blokady nawet przy 10+ zablokowanych grach; losowe sondy) | ✅ |
| 0.26.2 | Nieudane losowe testy wracają na swoje miejsce (bez zawieszonych zielonych wierszy), czytelniejsze kolory tabeli | ✅ |
| 0.27.0 | Wybieralna kolejność osiągnięć (7 trybów + losowanie na żywo) | ✅ |
| 0.27.1 | Tabela osiągnięć odpowiada 1:1 kolejce startowej, prawy klik „sprawdź ponownie" | ✅ |
| 1.0.0 | Stabilna wersja wieloplatformowa: Windows x64, macOS Apple Silicon, Linux x86_64 i ARM64 | ✅ |
| 1.1.0 | Ciemny pasek tytułu Windows, czyste listy rozwijane, start/dodanie pojedynczych pozycji prawym klikiem | ✅ |
| 1.2.0 | Free Packages przekazują nowe gry na żywo do Czasu gry i Osiągnięć | ✅ |
| 1.2.1 | Poprawka: zamknięcie zmaksymalizowanego okna nie klika już w okno za nim | ✅ |
| 2.0.0 | Nowa edycja: natywna aplikacja desktopowa Flutter/Dart | ✅ |
| 2.1.0 | Edycja Flutter: wszystkie funkcje aplikacji Python oraz testy regresji | ✅ |
| 2.2.0 | Edycja Flutter: wszystkie ustawienia, pamięć okładek, pełny dziennik debugowania i instalator Windows | ✅ |
| 2.3.0 | Free Packages: statystyki na żywo, ustawienia skanu na miejscu, 8 sposobów sortowania | ✅ |
| 2.3.1 | Naprawiona lista Free Packages: osiągnięcia, sortowanie, powody pauzy, nazwy, AppID i zaznaczenie | ✅ |
| 2.4.0 | Flutter: ustawienia, które były tylko zapisywane, teraz naprawdę działają, pytania bezpieczeństwa, „Pokaż listę" i „Testuj sesję" | ✅ |
| 2.5.0 | Flutter: menu prawego kliku, pełna lista pominiętych, objaśnienia, własny folder danych, kolejność skanu sklepu | ✅ |
| 2.6.0 | Aplikacja Flutter po angielsku i niemiecku z przełącznikiem języka | ✅ |
| 2.7.0 | Aplikacja Python: kolejność listy Free Packages, karty stanu i klikalne kafelki | ✅ |
| 2.7.1 | Gry odrzucane przez Steam są pomijane podczas przebiegu osiągnięć | ✅ |
| 2.7.2 | Osobne instalatory dla Pythona i Fluttera, poprawne numery wersji | ✅ |
| 2.8.0 | Python/Tkinter i Flutter/Dart stają się dwoma osobnymi programami | ✅ |
| 2.8.1 | Cała biblioteka znowu jest znajdowana (nowa podzielona pamięć appinfo Steama) | ✅ |
| 2.9.0 | Kolejność czasu gry (najmniej pozostałego czasu najpierw) i niezawodne zatrzymanie przy celu | ✅ |
| 2.9.1 | Jedna lista w kolejności startu, karty osiągnięć, Flutter Portable jako jeden plik EXE | ✅ |
| 3.0.0 | 📱 Pilot w telefonie dla obu programów | ✅ |
| 3.0.1 | Wspólny Setup dla obu programów; każdy Setup jest też aktualizatorem | ✅ |
| 3.0.2 | Pole wyszukiwania w każdej kolumnie tabeli | ✅ |
| 3.0.3 | Prawdziwy limit darmowych licencji Steama, poprawka HTTP 403, wszystkie 84 kody wyników | ✅ |
| 3.0.4 | Wersje przenośne dla Linuksa (AppImage) i macOS (ZIP) | ✅ |
| 3.0.5 | Posiadane gry z konta Steam, sprawdzenie przed dodaniem, filtry ignorowanych/listy życzeń | ✅ |
| 3.0.6 | Chronione osiągnięcia są pomijane, ochrona zwrotu pieniędzy | ✅ |
| 3.0.7 | Ciasteczka logowania Steam w Menedżerze poświadczeń Windows | ✅ |
| 3.0.8 | 📱 Aplikacja na telefon dla Androida i iPhone'a | ✅ |
| 3.0.9 | Free Packages: tylko rozdawnictwa, wersje demo naprawdę wyłączone | ✅ |
| 3.1.0 | Widok osiągnięć dla każdej gry: odblokowanie lub zablokowanie pojedynczych osiągnięć | ✅ |
| 3.1.1 | Naturalne odblokowywanie: najczęstsze najpierw, losowe przerwy | ✅ |
| 3.1.2 | Tryb strażnika: automatycznie odbiera rozdawnictwa ograniczone czasowo | ✅ |
| 3.1.3 | Porządkowanie darmowych licencji | ✅ |
| 3.1.5 | Zbieranie kart kolekcjonerskich | ✅ |
| 3.1.6 | Idlowanie wstrzymuje się, gdy sam grasz | ✅ |
| 3.1.7 | Używa własnego steamclient64.dll Steama | ✅ |
| 3.1.8 | Aktywacja wielu kluczy Steam naraz | ✅ |
| 3.1.9 | Lista życzeń i alarm promocji | ✅ |
| 3.2.0 | Miejsce na dysku i instalacje | ✅ |
| 3.2.1 | Szyfrowany pilot w telefonie (TLS z przypinaniem certyfikatu) | ✅ |
| 3.2.2 | Menedżer zapisów gry | ✅ |
| 3.2.3 | Uruchomione gry nie pokazują już podwójnie bieżącego przebiegu | ✅ |
| 3.2.4 | Opcjonalne porządkowanie biblioteki, sprytniejsze sprzątanie darmowych licencji | ✅ |
| 3.2.5 | Wieloetapowa ocena pozostałego czasu, która uczy się twojego rytmu | ✅ |
| 3.2.6 | Certyfikaty ze sprawdzonych bibliotek (bez własnej kryptografii) | ✅ |
| 3.2.7 | Cel idlowania „cena za godzinę" | ✅ |
| 3.2.8 | Weryfikowane aktualizacje, bezpieczniejszy pilot, przejrzany skan kodu | ✅ |
| 3.2.9 | Panel statystyk z wartością konta | ✅ |
| 3.3.0 | Standardy społeczności, szablony i wiki w 17 językach | ✅ |
| 3.3.1 | Free Packages działają dalej po awarii internetu | ✅ |
| 3.3.3 | Pełna wiki: 12 stron w 17 językach | ✅ |
| 3.3.4 | Autostart z komputerem, wznawianie po restarcie, alarm offline w telefonie | ✅ |
| 3.3.5 | DLC i mody bez gry podstawowej są rozpoznawane | ✅ |
| 3.3.6 | Najpierw darmowe gry podstawowe, płatne gry pomijane, naprawione „Ponów pominięte" | ✅ |
| 3.3.7 | Ponawianie chronionych osiągnięć, okno ponownego wczytania Free Packages | ✅ |
| 3.3.8 | Pamięć Free Packages zapisywana czytelnie (jeden wpis w wierszu) | ✅ |
| 3.3.9 | Ponawianie chronionych osiągnięć z menu we własnej karcie | ✅ |
| 3.4.0 | Uczciwe liczniki podczas wyszukiwania, okna dialogowe otwierają się nad oknem aplikacji | ✅ |
| 3.4.1 | Jasny powód dla każdej strony sklepu bez darmowej licencji | ✅ |
| 3.4.2 | Setup najpierw zamyka działający program, zachowuje skrót na pulpicie, wygląd Design Alpha | ✅ |
| 3.4.3 | Wczesny dostęp rozpoznawany, Steam decyduje o limicie aktywacji | ✅ |
| 3.4.4 | Setup Design Alpha pokazuje na żywo listę kopiowanych plików | ✅ |
| 3.4.5 | Odporne na awarie zapisywanie w obu aplikacjach, blokada wydania | ✅ |
| 3.4.6 | Pakiety są dodawane w kolejności pokazanej na liście | ✅ |
| 3.4.7 | Każde wydanie buduje dokładnie ten commit, który je uruchomił | ✅ |
| 3.4.8 | Koniec z fałszywym „sesja wygasła" przy limicie Steama | ✅ |
| 3.4.9 | Strona ustawień w maksymalnie trzech kolumnach na szerokich ekranach | ✅ |
| 3.5.0 | Łączny pozostały czas dla wszystkich trzech trybów | ✅ |
| 3.5.1 | Cel łączony, zmiana celu na żywo w trakcie przebiegu | ✅ |
| 3.5.2 | Licznik osiągnięć jak w profilu Steam (do wyłączenia) | ✅ |
| 3.5.3 | 🤖 Asystenci AI (MCP): Claude, ChatGPT/Codex, Gemini CLI, Cursor … mogą odczytywać i (opcjonalnie) sterować programem | ✅ |
| 3.5.4 | „Połącz Claude Desktop" znajduje nowy folder danych Claude | ✅ |
| 3.5.5 | Działa dalej obok zegara (ikona w zasobniku z podglądem), zapamiętuje okno | ✅ |
| 3.5.6 | Sprawdzanie profilu Steam objaśnione w ustawieniach i możliwe do ponowienia; poprawiona liczba w profilu | ✅ |
| 3.5.7 | Mapa drogowa znowu kompletna, każde wydanie staje się wdrożeniem na GitHubie | ✅ |
| 3.5.8 | .exe dla Windows z własnym bootloaderem i szczegółami pliku (wydawca Rheinwolf), mniej fałszywych alarmów Defendera | ✅ |
| 3.5.9 | Każde wydanie dostaje też swój pakiet; stare wydania zapisane jako wdrożenia | ✅ |
| 3.6.0 | Każdy plik JSON czytelny i posortowany A–Z / 0–∞, nowe wpisy na swoim miejscu | ✅ |
| 3.6.1 | Natywne pobrania Windows ARM64 dla obu programów (worker Steam zostaje x64) | ✅ |
| 3.6.2 | Cache całego katalogu Steam (aktualizacja / odbudowa) i własny folder cache | ✅ |
| 3.6.3 | Katalog indeksuje każdą aplikację (dema, DLC, mody …) z danymi sklepu i oknem statystyk | ✅ |
| 3.6.4 | Jeden wspólny dziennik: wspólne zmiany zapisane raz | ✅ |
| 3.6.5 | Parowanie szyfrowane przez Windows, kody jednorazowe, odnajdywanie komputera, własne hasło TOTP, ekran startowy aplikacji | ✅ |
| 3.6.6 | Poprawka Flutter: szyfrowanie starych ustawień nie blokuje już config.json | ✅ |
| 3.6.7 | Jeden animowany instalator Windows dla obu programów (x64/ARM64), pojedyncze pliki w jednym ZIP | ✅ |
| 3.6.8 | Aktualizacja w kilka sekund bez instalatora: pobieranie w tle, jedno kliknięcie, gry działają dalej | ✅ |
| 3.6.9 | Program Flutter na Linuksie i macOS, osobny Setup dla Linuksa (.run) i macOS (.dmg) | ✅ |
| 3.7.0 | Logowanie do Steam przetrwa aktualizacje, zamknięcie okna nie blokuje już przycisku | ✅ |
| 3.7.1 | Sprawdzanie profilu Steam znów obejmuje cały katalog (najpierw liczby, 429 zwalnia) | ✅ |
| 3.7.2 | Własna steamclient64.dll Steam jest wszędzie domyślna (DLL z gry = opcja debugowania) | ✅ |
| 3.7.3 | Każde wdrożenie podaje swoją wersję, koniec z lukami | ✅ |
| 3.7.4 | Wszystkie pamięci podręczne w jednym pliku SQLite (steam_cache.db), zarządzanie w ustawieniach | ✅ |
| 3.7.5 | Pełne wydanie 3.7.4 dla Windows (testy Flutter także w Windows) | ✅ |
| 3.7.6 | Zawsze najnowszy SQLite w obu programach, wersja w zarządzaniu pamięcią podręczną | ✅ |
| 3.7.7 | Zarządzanie pamięcią podręczną na żywo i poprawne, pamięć Free Packages ze wszystkimi rodzajami | ✅ |
| 3.7.8 | Podglądowy instalator Windows dla każdego pull requesta (test przed wydaniem) | ✅ |
| 3.7.9 | Szyfrowanie AES-256 wszystkich sekretów w każdym systemie + paczka przeprowadzki (Argon2id) | ✅ |
| 3.8.0 | Edytor statystyk i osiągnięć (zmiana wartości jak SAM/SGI, kopie zapasowe, 20 opcji) | ✅ |
| 3.8.1 | Harmonogramy idlowania: kiedy działa każda funkcja (reguły, na funkcję, okres) | ✅ |
| 3.8.2 | Miejsca zapisów poza Steam Cloud z bazy Ludusavi | ✅ |
| 3.8.3 | Interfejs Pythona w 17 językach, podąża za językiem systemu | ✅ |
| 3.8.4 | Edytor zapisów (JSON/INI/XML/plist/SQLite/rejestr/hex, kopia przed każdą zmianą, 22 opcje) | ✅ |
| 3.8.5 | Natywna aplikacja na iPhone'a z Liquid Glass (iOS 26), nowe ikony, 26 opcji wyglądu | ✅ |
| 3.8.6 | Interfejs Flutter w 17 językach, podąża za językiem systemu | ✅ |
| 3.8.7 | Poprawka: okno Pythona zawieszało się przy „Sprawdź aktualizacje” | ✅ |
| 3.8.8 | Poprawka: Free Packages nie pokazuje już niewydanych gier („Wkrótce”) | ✅ |
| 3.8.9 | Pamięć podręczna i katalog Steam w jednym miejscu, sprawdzanie profilu nie zaczyna już od nowa od biblioteki | ✅ |
| 3.9.0 | Własna karta Zapisy gier: przeszukiwanie całej biblioteki, edycja, kopia lub otwarcie zapisu jednym kliknięciem; prawy przycisk → Edytuj zapis | ✅ |
| 3.9.1 | Poprawka: kółko myszy przewijało też okno za oknem dialogowym | ✅ |
| 3.9.2 | Karta Wyszukiwarka sklepu: cały katalog Steam, filtry, szablony, ukrywanie posiadanych gier | ✅ |
| 3.9.3 | Okno aktualizacji pokazuje wspólne zmiany; aktualizacja jednym kliknięciem przy instalacji dla wszystkich użytkowników | ✅ |
| 3.9.4 | Free Packages: filtr dokładny według ocen, tagów i języka, playtesty, pauza podczas gry | ✅ |
| 3.9.5 | Idle wstrzymuje się, gdy grasz na innym urządzeniu (np. Steam Deck) | ✅ |
| 3.9.6 | Kolekcje same się wypełniają według reguł (dema, 100 %, gatunek, tagi, ocena …), z podglądem i kopią zapasową | ✅ |
| 3.9.7 | Tempo odblokowywania jak przy prawdziwej grze: kolejność i przerwy ze wskaźników światowych lub publicznego profilu znajomego | ✅ |
| 3.9.8 | Wiersz poleceń i tryb serwera bez okna, do tego obraz Dockera ze Steam | ✅ |
| 3.9.9 | Asystenci AI także w programie Flutter; prawdziwa wtyczka Claude w każdym wydaniu; okno połączenia z lampkami | ✅ |
| 4.0.0 | Zapisy gry zwykłym językiem, menu kodów dla 20 gier, mody z ich własnego repozytorium GitHub (tylko gry offline) | ✅ |
| 4.0.1 | Nowe okno Pythona (Qt) z motywami, krążącym światłem i płynnym przewijaniem; klasyczne okno pozostaje dostępne | ✅ |
| 4.0.2 | Przełączanie między własnymi kontami Steam bez hasła; każde konto z własnymi listami i ustawieniami | ✅ |
| 4.0.3 | Jeden animowany Setup dla Linuksa: oba programy, x86_64 i ARM64 w jednym pliku | ✅ |
| 4.0.4 | Karty kolekcjonerskie, ekwipunek i rynek społeczności w jednym oknie: ceny, wartość w klejnotach, brakujące karty, sprzedaż tylko po twoim „tak” | ✅ |
| 4.0.5 | Pomocnik wydarzeń Steam: co wyprzedaż daje za darmo, co zostało, terminy i przypomnienia; kolejka odkryć na życzenie | ✅ |
| 4.0.6 | Zarządzanie zrzutami (kopia, przywracanie, eksport, dodawanie) i plikami Warsztatu, także resztkami po odinstalowanych grach | ✅ |
| 4.0.7 | Cel „tak długo, jak trwa ukończenie gry” (IGDB lub własne czasy) z kolumną w bibliotece | ✅ |
| 4.0.8 | Najszybsze 100 % w bibliotece, szukanie poradnika do każdego osiągnięcia, wykres twoich odblokowań | ✅ |
| 4.0.9 | Wykorzystuj wolne miejsca osiągnięć na czas gry | ✅ |
| 4.1.0 | Program Flutter: gotowy do użycia zaraz po aktualizacji, działające gry pozostają widoczne, okno na właściwym monitorze | ✅ |
| 4.1.1 | Brakujące obrazki gier ze Steam i SteamGridDB, obrazki na liście biblioteki w Pythonie | ✅ |
| 4.1.2 | Rodzina Steam: pożyczone gry z właścicielem i ostrożne zasady idle | ✅ |
| 4.1.3 | Wszystkie nowe funkcje przetestowane razem: poprawione wspólne miejsca, małe okna i pozostałe niemieckie teksty | ✅ |
| 4.1.4 | Okno aktualizacji z całą listą zmian w twoim języku; nieukończone wydania są pomijane | ✅ |
| 4.1.5 | Nowe okno: płynne przewijanie, filtry bez czekania, obrazki wczytane z wyprzedzeniem; gry działają dalej przy zmianie okna | ✅ |
| 4.1.6 | Setup aktualizuje, gdy gry są uruchomione | ✅ |
| 4.1.7 | Na życzenie obrazki całego sklepu Steam z wyprzedzeniem: rozmiar zmierzony wcześniej, pauza i kontynuacja | ✅ |
| 4.1.8 | Gry bez licencji liczą się jako sprawdzone, zamiast wiecznie pozostawać otwarte | ✅ |
| 4.1.9 | Numery wierszy po lewej na każdej liście gier, tylko dla orientacji podczas przewijania | ✅ |
| 4.2.0 | Automatyczne aktualizacje: wyłączone, tylko pobieranie albo samodzielna instalacja, o wybranych porach i bez pytania Windows | ✅ |
| 4.2.1 | Obrazy sklepu znów się ładują po przeprowadzce serwera obrazów Steam, a błędy podają prawdziwy powód | ✅ |
| 4.2.2 | Nowe okno jest uporządkowane i zwarte: osobne pozycje menu, ustawienia na środku, powiększenie list i okna | ✅ |
| 4.2.3 | Automatyczne aktualizacje nie czekają już na Free Packages, które potem działa dalej od miejsca, w którym było | ✅ |
| 4.2.4 | Free Packages działa po aktualizacji dalej także wtedy, gdy logowanie do Steam nie jest zapisane | ✅ |
| 4.2.5 | Czas gry jest liczony tylko raz: właściwe godziny po aktualizacji, zatrzymaniu i pauzie | ✅ |
| 4.2.6 | Wszystkie foldery w jednym przeglądzie: każdy na własne miejsce, bezpiecznie skopiowany i porównany | ✅ |
| 4.2.7 | Nowe darmowe pakiety przychodzą na żywo z listy zmian Steam i trafiają na początek kolejki | ✅ |
| 4.2.8 | Aktualizacje mogą zgłaszać się przez push zamiast być wyszukiwane; stała godzina wyszukiwania zniknęła | ✅ |
| 4.2.9 | Po aktualizacji okno wraca zmaksymalizowane i na swoim monitorze, nawet jeśli było zminimalizowane | ✅ |
| 4.3.0 | Ikona obok zegara jest widoczna, dopóki program działa | ✅ |
| 4.3.1 | Powiadomienia push na telefon, także przy zamkniętej aplikacji, oraz alarm, gdy komputer zamilknie | ✅ |
| 4.3.2 | Rynek kart: najwyższe zlecenie kupna, nowe ceny własnych ofert, tworzenie i otwieranie zestawów kart, naprawione logowanie do społeczności | ✅ |
| 4.3.3 | Czas ukończenia, Steam Deck i ProtonDB w wyszukiwarce sklepu i regułach kolekcji, szablony „Opanowane” i „Porzucone” | ✅ |
| 4.3.4 | Odznaki pokazują, które brakujące karty ma na stanie bot SteamCardExchange, z odnośnikiem (żadne oferty wymiany nie są wysyłane) | ✅ |
| 4.3.5 | Steam Deck: wtyczka Decky pokazuje stan idle w trybie gry oraz uruchamia i zatrzymuje komputer | ✅ |
| 4.3.6 | Ekwipunek jako główna strona: filtruj, chroń i sprzedaj wszystko, czego nie używasz | ✅ |
| 4.3.7 | Czujka: aplikacja sama zauważa, gdy Steam nie dolicza czasu gry lub pokazuje inne godziny | ✅ |
| 4.3.8 | Łowca rankingów na stronie statystyk: łączny czas gry, odliczanie na żywo do następnego celu, własny tytuł | ✅ |
| 4.3.9 | Co rano raport na telefonie: godziny, nowe darmowe gry, osiągnięcia i błędy od wczoraj | ✅ |
| 4.4.0 | Jeden przycisk zatrzymuje wszystko, drugi dodatkowo naprawdę zamyka program | ✅ |
| 4.4.1 | Podsumowanie roku: akta osobowe Twojego komputera z godzinami, zmianami i świadectwem pracy, tylko z zapisanych danych | ✅ |
| 4.4.2 | Komunikat, gdy sam uruchamiasz 33. grę; gra w idle może zwolnić miejsce | ✅ |
| 4.4.3 | Logowanie do Steam odnawia się na czas; gdy wygaśnie, czeka tylko Free Packages | ✅ |
| 4.4.4 | Łowca rankingów także w klasycznym oknie, wszędzie ten sam łączny czas gry, limit Steam wyjaśniony w twoim języku | ✅ |
| 4.4.5 | Dużo mniej pamięci: katalog Steam leży w RAM tylko raz, a na życzenie tylko jego aktywna część | ✅ |
| 4.4.6 | Logowanie do Steam z telefonu: jedno dotknięcie otwiera aplikację Steam, Free Packages działa dalej | ✅ |
| 4.4.7 | Szybszy start programu w Pythonie: najpierw okno, przegląd i uruchomione gry, reszta po kolei | ✅ |
| 4.4.8 | Aplikacja na iPhone'a: każda karta i gra otwiera stronę, wygląd iOS 27, aktywność na żywo, widżety, Siri; te same strony na Androidzie | ✅ |
| 4.4.9 | Aplikacja na iPhone'a nazywa się teraz *Idle Remote*, demo bez komputera, gotowa na TestFlight i AltStore PAL | ✅ |
| 4.5.0 | Płynne nowe okno programu Python: motywy, strony i listy reagują od razu, uruchomione gry są zielone | ✅ |
| 4.5.1 | Playlisty do 32 ulubionych gier, które działają do zatrzymania, oraz tryb tylko dla płatnych gier | ✅ |
| 4.5.2 | Podświetlenie komputera (RGB): klawiatura, mysz i wentylatory pokazują krążące światło okna | ✅ |
| 4.5.3 | Lista czasu gry z kartami Wszystkie, Otwarte, Gotowe i Pominięte, zawsze na żywo | ✅ |
| 4.5.4 | Wyszukiwanie tanich pakietów gier z ceną za nową grę; zaznaczone gry trafiają razem do koszyka Steam | ✅ |
| 4.5.5 | Steam Ladder w łowcy rankingów: twoje miejsce na świecie, w regionie i w kraju oraz kogo wyprzedzisz jako następnego | ✅ |
| 4.5.6 | Przenoszenie folderów: pasek cały czas się przesuwa; okna otwierają się tam, gdzie jest program; pełna lista zmian offline | ✅ |
| 4.5.7 | Jeden zbiór obrazków dla wszystkich okien; gry, lista życzeń, ekwipunek i ceny widoczne zaraz po starcie; wszystkie pamięci podręczne w jednej tabeli | ✅ |
| 4.5.8 | Podłączanie starego folderu danych po nowym Windows: rozpoznany i scalony, nic nie jest nadpisywane | ✅ |
| 4.5.9 | Pilot w telefonie poza domem bez VPN: przez skrzynkę na własnym darmowym koncie Cloudflare; Tailscale pozostaje opcją z pomocą krok po kroku | ✅ |
| 4.6.0 | Gry w idle same zwalniają miejsce, gdy uruchomisz grę, i zostają 32; bez 33 gier po aktualizacji | ✅ |
| 4.6.1 | Osiągnięcia są liczone podczas przebiegu tylko raz; czas gry i wiersz stanu pasują do otwartego widoku; klasyczne okno rysuje się bez zacięć | ✅ |
| 4.6.2 | Katalog pakietów: każdy pakiet ze Steam w bazie pamięci podręcznej, odświeżany dzięki liście zmian Steam | ✅ |
| 4.6.3 | Dziennik zmian: nieukończone wersje są oznaczone, a do każdej starszej można wrócić | ✅ |
| 4.6.4 | Tabela na karcie Osiągnięcia: biblioteka, darmowe pakiety i wszystkie gry na Steam, wraz z tym, co liczy profil Steam | ✅ |
| 4.6.5 | Zdalne sterowanie: lista adresów wyjaśnia Cloudflare i pokazuje, czy jest skonfigurowany | ✅ |
| 4.6.6 | Zdalne sterowanie: jedna karta na dom i poza domem, stały adres i używana droga | ✅ |
| 4.6.7 | Aplikacja na telefon: otwiera się od razu na głównym komputerze, listę można wyłączyć, widać drogę połączenia | ✅ |
| 4.6.8 | Aplikacja na telefon: przycisk Ping z milisekundami do komputera i z powrotem, lista zmian po dotknięciu wersji aplikacji | ✅ |
| 4.6.9 | Wspólne miejsca: wstrzymywana jest gra najdalej od celu, prawie ukończona nie czeka już po ponownym uruchomieniu | ✅ |
| 4.7.0 | Jedno okno programu na PC, to z Qt; klasyczne okno i program Flutter na PC dostają pożegnalne wydanie | ✅ |
| 4.7.1 | Jeden program na PC: program Flutter nie jest już dołączony, aplikacje na telefon zostają | ✅ |
| 4.7.2 | Historia pingów: każdy pomiar jest zapisywany na komputerze, w obu kierunkach, i pokazywany w aplikacji na telefonie | ✅ |
| 4.7.3 | Aktualizacje dobrze widoczne: przyciski na pasku tytułu, powiadomienie Windows z odliczaniem i karta, gdy okna nie ma | ✅ |
| 4.7.4 | Usterki z codziennego użycia: pliki w użyciu, gry odrzucane przez Steam i logowanie do rynku | ✅ |
| 4.7.5 | Powiadomienia prosto z aplikacji w telefonie, bez ntfy: od razu na Androidzie, przygotowane dla iPhone'a | ✅ |
| 4.7.6 | Ekwipunek zapamiętany na stałe: zawartość, ceny, historia cen i na życzenie cały rynek Steam | ✅ |
| 4.7.7 | Okno nie zawiesza się już przy otwieraniu listy zmian | ✅ |
| 4.7.8 | Historia każdego przedmiotu w ekwipunku: ile sztuk, za ile i kiedy | ✅ |
| 4.7.9 | Zostały tylko dwie nazwy: aplikacja na komputer i aplikacja na telefon | ✅ |
| 4.8.0 | Okno nie zacina się już podczas wczytywania ekwipunku; rynek Steam mówi, na co czeka | ✅ |
| 4.8.1 | Wszystkie ustawienia pamięci podręcznej aplikacji są uporządkowane w jednym miejscu | ✅ |
| 4.8.2 | Na życzenie historia cen każdego przedmiotu na rynku Steam oraz osobne odstępy aktualizacji dla twoich przedmiotów i całego rynku | ✅ |
| 4.8.3 | Osiągnięcia z brakującego DLC nie wstrzymują już sesji, a program pokazuje, w którym DLC jest reszta i ile kosztuje | ✅ |
| 4.8.4 | Free Packages szuka darmowych DLC do każdej gry i dodaje je zaraz po niej | ✅ |
| 4.8.5 | Free Packages znów liczy poprawnie: koniec z „niewczytanymi” pakietami, które już są na liście | ✅ |
| 4.8.6 | Aplikacja na telefon: dziennik jako mini terminal | ✅ |
| 4.8.7 | Łowca rankingów: porównanie samych płatnych gier, godziny na żywo na iPhonie | ✅ |
| 4.8.8 | Aplikacja na Androida: zbudowana od nowa w stylu Pixela | ✅ |
| 4.8.9 | Awaria internetu: gry działają dalej, potem aplikacja porównuje dane ze Steam, a tablica na telefonie pokazuje wynik | ✅ |
| 4.9.0 | Aplikacja na Androida aktualizuje się sama, tuż obok listy zmian; aplikacja na iPhone'a informuje o nowej wersji | ✅ |
| 4.9.1 | Mniej zawieszeń: Free Packages, ekwipunek i statystyki nie wstrzymują już okna | ✅ |
| 4.9.2 | Tempo odblokowywania według prawdziwych profili: kilka profili, podgląd i własny profil dla gry, spokojne noce | ✅ |
| 4.9.3 | Zapisy gier spoza Steam i bezpieczniejsze kopie zapisów z rejestru Windows | ✅ |
| 4.9.4 | Błyskawiczny start: okno otwiera się, gdy tylko przegląd jest gotowy, pozostałe strony dochodzą w spokojnej chwili | ✅ |
| 4.9.5 | Zarządzanie telefonami: lista wszystkich sparowanych telefonów, uprawnienia dla każdego (tylko podgląd, sterowanie, admin), wylogowanie pojedynczego | ✅ |
| 4.9.6 | Komunikator między komputerem a telefonami: czaty prywatne i grupowe, szyfrowane end-to-end | ✅ |
| 4.9.7 | Zestawy osiągnięć z paskami i własnym celem; ręczne odblokowywanie pomija to, co nieosiągalne | ✅ |
| 4.9.8 | Wiadomości na Discord, Telegram, Home Assistant lub własny adres, każde miejsce z własnym wyborem wiadomości i przyciskiem testu | ✅ |
| 4.9.9 | Lista obserwowanych przedmiotów z rynku Steam z alarmem cenowym na PC i telefonie | ✅ |
| 5.0.0 | Koniec z rzadką awarią przy otwieraniu lub zamykaniu okna | ✅ |
| 5.0.1 | Aplikacja na iPhone'a: komunikator działa w demo i informuje, gdy pęk kluczy jest zamknięty | ✅ |
| 5.0.2 | Pokazuje i zgłasza darmowe gry w Epic, GOG i Prime Gaming, z datą końca i linkiem do sklepu | ✅ |
| 5.0.3 | Wymiana zdublowanych kart jeden za jeden ze znajomymi | ✅ |
| 5.0.4 | Tryb samozniszczenia: cała biblioteka naraz | ✅ |
| 5.0.5 | Naprawiono: Błędne nagłówki w ustawieniach | ✅ |
| 5.0.6 | Podsumowanie roku ze stroną Steam Replay: liczby Steam obok liczb aplikacji | ✅ |
| 5.0.7 | Naprawiono: Tryb samozniszczenia na Macu | ✅ |
| 5.0.8 | Naprawiono: Jeden wpis na pasku zadań i w menu Start systemu Windows | ✅ |
| 5.0.9 | Naprawiono: Setup nie poddaje się już przez program, który dawno się zakończył | ✅ |
| 5.1.0 | Parowanie telefonu z dowolnego miejsca, przez dane komórkowe i z włączonym VPN | ✅ |
| 5.1.1 | iPhone pokazuje własną nazwę, a wybrane miejsca po przecinku działają wszędzie | ✅ |
| 5.1.2 | Dziennik na telefonie działa na żywo i jest tak długi, jak chcesz | ✅ |
| 5.1.3 | Aplikacja na Androida: powrót do starszej wersji i nowa nazwa | ✅ |
| 5.1.4 | Łączny czas gry z maksymalnie 20 miejscami po przecinku, podzielony aż do attosekundy | ✅ |
| 5.1.5 | Podsumowanie roku jest teraz także na telefonie | ✅ |
| 5.1.6 | Rozszerzenie przeglądarki pokazuje na stronach Steam, jak daleko jest tu gra | ✅ |
| 5.1.7 | Komputer nie zasypia podczas idlowania i może pójść spać, gdy wszystko się skończy | ✅ |
| 5.1.8 | Kostka wybiera z twojej biblioteki, w co dziś zagrasz | ✅ |
| 5.1.9 | Kalendarz premier pokazuje, kiedy wychodzą gry z twojej listy życzeń | ✅ |
| 5.2.0 | Aplikacja na telefon: Android 7.0 znów łączy się z GitHubem | ✅ |
| 5.2.1 | Aplikacja na telefon: Dziennik nie urywa się już podczas wczytywania | ✅ |
| 5.2.2 | Łowca rankingów: proste odliczanie, drugi cel i suma w dniach | ✅ |
| 5.2.3 | Odhaczanie awarii internetu, ich historia i wszystkie adresy IP | ✅ |
| 5.2.4 | Czujka: ile brakuje, dlaczego i jak to naprawić | ✅ |
| 5.2.5 | Aplikacja na telefon: Telefony z Androidem pokazują swój model | ✅ |
| 5.2.6 | Telefon może sparować kolejny telefon | ✅ |
| 5.2.7 | Pilot w telefonie: wszystko na jednej przejrzystej stronie, z jednym kodem QR | ✅ |
| 5.2.8 | Aplikacja na Androida: demo bez komputera, gotowa na Google Play | ✅ |
| 5.2.9 | Asystent konfiguracji: krok po kroku przez najważniejsze ustawienia | ✅ |

## Społeczność

[Kodeks postępowania](CODE_OF_CONDUCT.md) · [Jak pomóc](CONTRIBUTING.md) · [Polityka bezpieczeństwa](SECURITY.md) · [Podpisywanie kodu](CODE_SIGNING.md) · [Dostępność](ACCESSIBILITY.md) · [Pomoc](SUPPORT.md) · [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/pl-Home)

## Zastrzeżenie

Ten projekt jest przeznaczony wyłącznie do użytku z **Twoim własnym** kontem Steam. Nabijanie czasu gry i odblokowywanie osiągnięć może być sprzeczne z duchem Umowy Subskrybenta Steam i zasadami poszczególnych gier. Nigdy nie używaj go z grami chronionymi przez anti-cheat. Używasz na własne ryzyko. Ten projekt nie jest powiązany z Valve Corporation. Steam i logo Steam są znakami towarowymi Valve Corporation.

## Licencja

[MIT](../../../LICENSE) – prawnie wiążący jest wyłącznie angielski tekst licencji.

Gotowy program w Pythonie zawiera też PySide6 (LGPLv3) i PySide6-Fluent-Widgets (GPLv3), dlatego jest rozpowszechniany na warunkach GPLv3. Kod źródłowy w tym repozytorium pozostaje na licencji MIT. QR: [qrcodegen](../../../third_party/qrcodegen/LICENSE.md) (Project Nayuki, MIT). RGB: [PyWinRT](https://github.com/pywinrt/pywinrt) (MIT).
