# Steam Idle Automation

> 🌍 [English](../../../README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [Español](../es/README.md) · [Italiano](../it/README.md) · [Português (BR)](../pt-BR/README.md) · [Nederlands](../nl/README.md) · **Polski** · [Русский](../ru/README.md) · [Українська](../uk/README.md) · [Türkçe](../tr/README.md) · [日本語](../ja/README.md) · [简体中文](../zh-CN/README.md) · [繁體中文](../zh-TW/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [हिन्दी](../hi/README.md)

> ℹ️ To jest tłumaczenie. Wiążąca jest wersja angielska.

Zestaw narzędzi „wszystko w jednym” z interfejsem graficznym dla **Twojej własnej** biblioteki Steam: nalicza czas gry, odblokowuje osiągnięcia w wybranym tempie (opcjonalnie, domyślnie wyłączone), odbiera darmowe pakiety Steam i oferuje wiele innych pomocników Steam – bez faktycznego uruchamiania gier, bez terminala i bez ręcznej edycji plików konfiguracyjnych. Dostępny jako dwa niezależne programy – Python/Tkinter (Windows, macOS Apple Silicon i Linux) oraz Flutter/Dart (Windows) – plus opcjonalny pilot w telefonie (Android/iOS).

> ✅ **Aktualne wydanie ([GitHub Releases](https://github.com/Rheinwolf/steam-idle-automation/releases/latest)) – Windows x64, macOS Apple Silicon (ARM64), Linux x86_64 i Linux ARM64.** Gotowe pakiety na wszystkie 4 platformy (Windows `.exe`, macOS ARM64 `.dmg`, Linux `.tar.gz` + `.deb`), biblioteka lokalna/API, czas gry, osiągnięcia (7 trybów kolejności), Free Packages z mini-przeglądarką i wspólny folder `Documents/Steam Idle Automation`.

## Dwa niezależne programy

Steam Idle Automation to **dwa niezależne programy**, które możesz instalować, używać i aktualizować osobno albo obok siebie:

| | 🐍 **Python/Tkinter** | 🎯 **Flutter/Dart** |
|---|---|---|
| Nazwa | Steam Idle Automation vX.X (Python/Tkinter) | Steam Idle Automation vX.X (Flutter/Dart) |
| Windows | `…-Python-Tkinter-Setup.exe` / `…-Python-Tkinter-Portable.exe` | `…-Flutter-Dart-Setup.exe` / `…-Flutter-Dart-Portable.exe` / `…-Flutter-Dart-Portable.zip` |
| macOS / Linux | `…-Python-Tkinter-macos-arm64.dmg` / `-Portable.zip`, `…-Python-Tkinter-linux-….tar.gz/.deb/-Portable.AppImage` | – |
| Dziennik zmian | [CHANGELOG-Python.md](CHANGELOG-Python.md) | [CHANGELOG-Flutter.md](CHANGELOG-Flutter.md) |

**🧩 Oba naraz (Windows):** `…-Combo-Setup.exe` to JEDEN Setup dla obu programów. Instaluje lub aktualizuje każdy dokładnie tak jak jego własny Setup – własna nazwa, folder, skrót, deinstalator i sprawdzanie aktualizacji. Odznacz ten, którego nie chcesz. Uruchom go później ponownie, aby zaktualizować oba.

**🎒 Wersja przenośna na Linux i Maca:** `…-Python-Tkinter-linux-x86_64-Portable.AppImage` (lub `-arm64-`) to JEDEN plik – nadaj mu prawo wykonywania (`chmod +x` albo *Właściwości → Zezwól na uruchamianie*) i kliknij dwukrotnie, bez instalacji. Na Macu rozpakuj `…-Python-Tkinter-macos-arm64-Portable.zip` i uruchom `SteamIdleAutomation.app` (za pierwszym razem: prawy klik → **Otwórz**, bo aplikacja nie jest podpisana przez Apple).

Każde wydanie zawiera oba programy ze wspólnym numerem wersji. Każdy program sam szuka aktualizacji, pokazuje tylko swoje zmiany i pobiera tylko własny Setup. Ustawienia i postęp (`Dokumenty/Steam Idle Automation`) są wspólne.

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

Steruj oboma programami z przeglądarki telefonu – bez sklepu z aplikacjami, bez konta, bez chmury.

1. **Na PC:** *Ustawienia → Pilot w telefonie → Włącz*. Pojawi się kod QR i 8-znakowy kod parowania.
2. **Na telefonie (ta sama sieć Wi-Fi):** zeskanuj kod QR aparatem. Przy pierwszym uruchomieniu Windows zapyta o zaporę – kliknij *Zezwól na dostęp*.
3. **Jak aplikacja:** iPhone: *Udostępnij → Do ekranu początkowego*; Android: *Zainstaluj aplikację*.

Dostajesz przegląd z postępem i pozostałym czasem, start/stop dla ⏱ Czasu gry, 🏆 Osiągnięć i 🎁 Free Packages, listy z wyszukiwaniem, pojedyncze gry jednym dotknięciem, liczbę gier równolegle, dziennik i powiadomienia (gra osiągnęła cel, dodano pakiety, przebieg zakończony).

- **Poza domem:** zainstaluj [Tailscale](https://tailscale.com/) na PC i telefonie i użyj adresu oznaczonego *Tailscale* (100.x.x.x).
- **Bezpieczeństwo:** domyślnie wyłączony. Każde żądanie wymaga kodu parowania, 10 błędnych kodów blokuje adres na minutę, *Nowy kod* rozłącza wszystkie telefony. Osiągnięcia startują dopiero po potwierdzeniu na telefonie.
- **Szyfrowanie (nowość w 3.2.1):** połączenie to HTTPS z certyfikatem tworzonym przez PC; aplikacja sprawdza jego odcisk z kodu QR, więc nikt po drodze nie podsłucha ani nie podszyje się pod PC. *Nowy certyfikat*: *nigdy*, *przy każdym uruchomieniu* lub *co X dni/tygodni* – sparowane telefony przejmują go same. Przeglądarka ostrzega raz na certyfikat (samopodpisany); to normalne.
- **Programiści:** API dla przyszłej natywnej aplikacji opisano w [docs/REMOTE_API.md](../../REMOTE_API.md).

### 📱 Aplikacja na telefon z Androidem i iPhone (nowość w 3.0.8)

Prawdziwa aplikacja zamiast strony w przeglądarce – te same funkcje, do tego skaner QR, kilka komputerów i powiadomienia w tle. Jeden kod Flutter dla obu telefonów (`mobile/`); każde wydanie zawiera ją z tym samym numerem wersji co programy na PC.

- **Android:** pobierz `SteamIdleAutomation-vX.Y.Z-Android.apk` z wydania, otwórz i raz zezwól na *Instalowanie nieznanych aplikacji*. Aktualizacje instalują się na starą wersję.
- **iPhone:** pobierz `SteamIdleAutomation-vX.Y.Z-iOS-unsigned.ipa` i zainstaluj przez [Sideloadly](https://sideloadly.io/) z własnym Apple ID (za darmo). Apple pozwala takim aplikacjom działać 7 dni; Sideloadly odnawia je automatycznie, dopóki działa na PC.
- **Parowanie:** na PC włącz *Ustawienia → Pilot w telefonie*, w aplikacji stuknij *Dodaj PC → Skanuj kod QR*.

## 🤖 Asystenci AI (MCP) (nowość w 3.5.3)

Zapytaj AI zamiast przeklikiwać listy: *„Jak daleko jest moja biblioteka?”*, *„Które 10 gier jest prawie gotowych?”*, *„Dlaczego Free Packages ma przerwę?”*, *„Jak działa cel cenowy?”* – a jeśli pozwolisz, *„Zatrzymaj czas gry”*.

Program mówi **MCP** (Model Context Protocol) – otwartym standardem, który rozumieją Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio i wiele innych. Jeden interfejs dla każdej AI – żadna nie potrzebuje własnego.

1. *Ustawienia → Asystenci AI (MCP) → Zezwól asystentom AI.*
2. Kliknij **Połącz Claude Desktop** – albo **Inne aplikacje AI…**, wybierz aplikację i skopiuj pokazany tekst.
3. Całkowicie zamknij aplikację AI i uruchom ją ponownie. Zapytaj: *„Jak daleko jest Steam Idle Automation?”*

- **Zawsze (tylko odczyt):** stan wszystkich trzech trybów z pozostałym czasem · przeszukiwanie dużych list (tysiące gier) wg nazwy, stanu, postępu, godzin lub otwartych osiągnięć · statystyki listy · znalezienie gry wszędzie · dziennik (sekrety odfiltrowane) · zdarzenia (przebieg zakończony, cel osiągnięty, dodane pakiety) · ta instrukcja w 17 językach.
- **Tylko z *Zezwól na sterowanie*:** start/stop Czasu gry, Osiągnięć i Free Packages · ponowne wczytanie biblioteki · gry jednocześnie · start/stop jednej gry. Osiągnięcia wymagają dodatkowo twojego *tak* na czacie: AI musi najpierw zapytać.
- **Domyślnie wyłączone.** Sterowanie to drugi, osobny przełącznik (pyta raz).
- Nasłuchuje **tylko na 127.0.0.1** – nic w twojej sieci ani w internecie go nie dosięgnie.
- Nigdy nie wydaje klucza Steam Web API, ciasteczek logowania, kodu telefonu ani jego sekretu. Linie dziennika są filtrowane.
- 📖 [Wiki: Asystenci AI (MCP)](https://github.com/Rheinwolf/steam-idle-automation/wiki/pl-AI-Assistants) · [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md) · [Claude Skill](https://github.com/Rheinwolf/steam-idle-automation/tree/main/integrations/claude-skill)


## Plan rozwoju

| Wersja | Zawartość | Status |
|---|---|---|
| 0.1.0 | Szkielet projektu, licencja, dokumentacja, tłumaczenia | ✅ |
| 0.2.0 | Proces w tle (`steam_api64.dll` przez `ctypes`, różne wersje SDK, opcjonalne osiągnięcia) | ✅ |
| 0.3.0 | Interfejs Tkinter, wczytywanie biblioteki, filtry, kolejka, plik postępu, `start.bat` | ✅ |
| 0.4.0 | Nowoczesny ciemny interfejs z podglądem na żywo: uruchomione gry, pozostały czas, paski postępu | ✅ |
| 0.5.0 | Docelowy czas gry: każda gra działa tylko do lekkiego przekroczenia celu, najkrótsze najpierw | ✅ |
| 0.6.0 | Tryb „Tylko osiągnięcia”: odblokowywanie osiągnięć bez nabijania czasu gry | ✅ |
| 0.7.0 | Cała biblioteka: darmowe licencje, zainstalowane aplikacje/narzędzia, własne AppID, filtry, postęp całej biblioteki | ✅ |
| 0.8.0 | Pełna lokalna biblioteka Steam (`appinfo.vdf` / `packageinfo.vdf` / `localconfig.vdf`), automatyczne wykrywanie `steam_api64.dll`, `.exe` portable i instalator | ✅ |
| 0.9.0 | Tempo osiągnięć (maks. na grę + odstęp w sek.) i wybierany wspólny folder danych (`Documents\Steam Idle Automation`) | ✅ |
| 0.10.0 | Pełny przegląd osiągnięć (`odblokowane / łącznie`, paski postępu, gry otwarte i ukończone, aktualizacje na żywo) | ✅ |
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
| 1.0.0 | Dopracowanie i pełna instrukcja | ✅ |

## Społeczność

[Kodeks postępowania](CODE_OF_CONDUCT.md) · [Jak pomóc](CONTRIBUTING.md) · [Polityka bezpieczeństwa](SECURITY.md) · [Dostępność](ACCESSIBILITY.md) · [Pomoc](SUPPORT.md) · [Wiki](https://github.com/Rheinwolf/steam-idle-automation/wiki/pl-Home)

## Zastrzeżenie

Ten projekt jest przeznaczony wyłącznie do użytku z **Twoim własnym** kontem Steam. Nabijanie czasu gry i odblokowywanie osiągnięć może być sprzeczne z duchem Umowy Subskrybenta Steam i zasadami poszczególnych gier. Nigdy nie używaj go z grami chronionymi przez anti-cheat. Używasz na własne ryzyko. Ten projekt nie jest powiązany z Valve Corporation. Steam i logo Steam są znakami towarowymi Valve Corporation.

## Licencja

[MIT](../../../LICENSE) – prawnie wiążący jest wyłącznie angielski tekst licencji.
