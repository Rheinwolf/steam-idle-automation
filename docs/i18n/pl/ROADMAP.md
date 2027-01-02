# Plan rozwoju

> 🌍 [English](../../ROADMAP.md) · [Deutsch](../de/ROADMAP.md) · [Français](../fr/ROADMAP.md) · [Español](../es/ROADMAP.md) · [Italiano](../it/ROADMAP.md) · [Português (BR)](../pt-BR/ROADMAP.md) · [Nederlands](../nl/ROADMAP.md) · **Polski** · [Русский](../ru/ROADMAP.md) · [Українська](../uk/ROADMAP.md) · [Türkçe](../tr/ROADMAP.md) · [日本語](../ja/ROADMAP.md) · [简体中文](../zh-CN/ROADMAP.md) · [繁體中文](../zh-TW/ROADMAP.md) · [한국어](../ko/ROADMAP.md) · [العربية](../ar/ROADMAP.md) · [हिन्दी](../hi/ROADMAP.md) · [Bahasa Indonesia](../id/ROADMAP.md) · [Tiếng Việt](../vi/ROADMAP.md) · [ไทย](../th/ROADMAP.md) · [বাংলা](../bn/ROADMAP.md) · [اردو](../ur/ROADMAP.md) · [Español (Latinoamérica)](../es-419/ROADMAP.md) · [Português (Portugal)](../pt-PT/ROADMAP.md) · [Bahasa Melayu](../ms/ROADMAP.md) · [Čeština](../cs/ROADMAP.md) · [Magyar](../hu/ROADMAP.md) · [Română](../ro/ROADMAP.md) · [Svenska](../sv/ROADMAP.md) · [Ελληνικά](../el/ROADMAP.md) · [Български](../bg/ROADMAP.md) · [Dansk](../da/ROADMAP.md) · [Suomi](../fi/ROADMAP.md) · [Norsk bokmål](../nb/ROADMAP.md) · [Hrvatski](../hr/ROADMAP.md) · [Slovenčina](../sk/ROADMAP.md) · [Lietuvių](../lt/ROADMAP.md) · [Slovenščina](../sl/ROADMAP.md) · [Latviešu](../lv/ROADMAP.md) · [Eesti](../et/ROADMAP.md) · [Gaeilge](../ga/ROADMAP.md)

[← Powrót do strony głównej](README.md)

Każda wersja i to, co przyniosła. Szczegóły są w [dzienniku zmian](CHANGELOG.md).

| Wersja | Zawartość | Status |
|---|---|---|
| 0.0.1 | Pierwszy commit: repozytorium z plikiem README | ✅ |
| 0.0.2 | Szkielet projektu, licencja, dokumentacja, tłumaczenia | ✅ |
| 0.0.3 | Poprawka: przepływ wydania dla repozytorium SHA-256 | ✅ |
| 0.0.4 | Proces w tle (`steam_api64.dll` przez `ctypes`, różne wersje SDK, opcjonalne osiągnięcia) | ✅ |
| 0.0.5 | Interfejs Tkinter, wczytywanie biblioteki, filtry, kolejka, plik postępu, `start.bat` | ✅ |
| 0.0.6 | Nowoczesny ciemny interfejs z podglądem na żywo: uruchomione gry, pozostały czas, paski postępu | ✅ |
| 0.0.7 | Docelowy czas gry: każda gra działa tylko do lekkiego przekroczenia celu, najkrótsze najpierw | ✅ |
| 0.0.8 | Tryb „Tylko osiągnięcia”: odblokowywanie osiągnięć bez nabijania czasu gry | ✅ |
| 0.0.9 | Cała biblioteka: darmowe licencje, zainstalowane aplikacje/narzędzia, własne AppID, filtry, postęp całej biblioteki | ✅ |
| 0.1.0 | Pełna lokalna biblioteka Steam (`appinfo.vdf` / `packageinfo.vdf` / `localconfig.vdf`), automatyczne wykrywanie `steam_api64.dll`, `.exe` portable i instalator | ✅ |
| 0.1.1 | Poprawka: szybki test wydania Windows w GitHub Actions | ✅ |
| 0.1.2 | Poprawka: osiągnięcia z bibliotekami DLL Steam SDK 1.35–1.49 (przez ISteamClient) | ✅ |
| 0.1.3 | Tempo osiągnięć (maks. na grę + odstęp w sek.) i wybierany wspólny folder danych (`Documents\Steam Idle Automation`) | ✅ |
| 0.1.4 | Pełny przegląd osiągnięć (`odblokowane / łącznie`, paski postępu, gry otwarte i ukończone, aktualizacje na żywo) | ✅ |
| 0.1.5 | Przycisk Start zna bieżący tryb, podgląd tempa osiągnięć | ✅ |
| 0.1.6 | Oddzielny limit gier jednocześnie dla osiągnięć (domyślnie 1), niezależny od czasu gry | ✅ |
| 0.1.7 | Opcjonalny klucz API (natychmiastowy tryb lokalny Steam + porównanie zalet i wad, tryb hybrydowy z kluczem) | ✅ |
| 0.1.8 | Automatyczne czyszczenie pozostałości Steam (puste foldery `shadercache` i rejestr dla niezainstalowanych gier), wskazówka w UI i restart Steam jednym kliknięciem | ✅ |
| 0.1.9 | **🎁 Darmowe pakiety i auto-pipeline:** szczegółowe wyszukiwanie i filtry (WSZYSTKIE / bez dem / osiągnięcia / import SteamDB) → dodawanie (pętla 50/godz. w tle) → odświeżenie → osiągnięcia → czas gry | ✅ |
| 0.2.0 | **🎁 Podgląd na żywo Free Packages i sortowanie wg liczby osiągnięć:** 6-kolumnowa tabela na żywo ze szczegółami, `🏆 Najwięcej osiągnięć najpierw`, poprawka CookieJar, test sesji i niezawodne wykrywanie cooldownu | ✅ |
| 0.2.1 | **🎁 Free Packages w Przeglądzie, porządek w Ustawieniach i auto-test cooldownu:** Kompaktowy widok w Przeglądzie (`⏱` / `🏆` / `🎁`), sesja i potok przeniesione do Ustawień, automatyczny test co 60 s i wznowienie od początku bez pominięć | ✅ |
| 0.2.2 | **Wspólna pula 32 slotów, niezależny start/stop, tryb `0 = wył.` / nieskończony oraz strumieniowanie na żywo WSZYSTKICH Free Packages + cache:** Niezależne sterowanie z ostrzeżeniem `32/32`, usunięte stare pole w Dodatkach i pamięć podręczna `free_cache.json` bez limitu `x/50` | ✅ |
| 0.2.3 | **Adaptacyjne ETA we wszystkich 3 trybach (`eta_stats.json`):** Pozostały czas i przewidywana data/godzina ukończenia dla Czasu gry, Osiągnięć i Free Packages (uczy się realnego rytmu przez godziny i dni, stale zwiększając dokładność) + ETA skanowania | ✅ |
| 0.2.4 | **Wirtualizowane pełne tabele (`VirtualTable`, 60 FPS dla 66 000+ wierszy):** Usunięto limit 450 wierszy – wszystkie Free Packages przewijalne z kolumną `#` i zakresem na żywo + wirtualizowana tabela biblioteki i bufor `packageinfo.vdf` | ✅ |
| 0.2.5 | **Auto-odświeżanie (start i na żywo) + Tryb czuwania:** Zawsze odświeża przy starcie, okresowo (domyślnie 3 min) oraz po Free Packages, a po zakończeniu czeka w **⏸ Standby** na nowe gry aż do ręcznego Stop | ✅ |
| 0.2.6 | **Niezawodny skaner 100% Free Packages:** Automatyczne wznawianie `HTTP 429` z odliczaniem i adaptacyjnym tempem oraz ponawianie przy `5xx` / `IncompleteRead` / pustych stronach dla pełnego skanu 10 000–66 000+ pakietów | ✅ |
| 0.2.7 | **Podświetlenie + Dwuklik Steam, Poprawka UTF-8 workera i Skan 100 %:** Klik podświetla wiersz, dwuklik otwiera Steam; naprawiony błąd `cp1252`; deterministyczne `Released_DESC` bez duplikatów + nieblokujące ostrzeżenie sesji | ✅ |
| 0.2.8 | **Wbudowany mini-przeglądarkowy login Steam i auto-odnawianie 24 h (`steam_login.py`):** Przycisk `🌐 Steam Login` automatycznie pobiera `sessionid` + `steamLoginSecure` bez F12 + ciche odnawianie 24 h w tle | ✅ |
| 0.2.9 | **Poprawka Edge Windows 11 dla Mini-Przeglądarki:** Usuwa wczesne anulowanie (`--edge-skip-compat-layer-relaunch`), śledzenie CDP, czyste zamykanie `Browser.close` i przekierowanie na stronę główną Steam | ✅ |
| 0.3.0 | **Ciągłe logowanie debugowe (`debug_log.py`):** 3 poziomy (**Wyłączone** / **Tylko ważne** / **Wszystko** z `worker --debug`, HTTP/CDP/pulą/błędami) w ciągłym `steam_idle.log` z pustymi liniami przy każdym restarcie, ukrywaniem sekretów i paskiem w **📜 Dziennik** | ✅ |
| 0.3.1 | **Bezpieczne autopomijanie po 3 odrzuceniach i klikalne okno «Pominięto ↗»:** Pomija zablokowane regionalnie pakiety po 3 potwierdzonych odrzuceniach poza cooldownem (rotujące sondy), zapisuje powody w `claimed_free.json` i udostępnia klikalne **`X pominięto ↗`** pod **Dodano** (filtr, szukanie, link Steam i **↻ Ponów**) | ✅ |
| 0.3.2 | **Zawsze widoczne, większe paski przewijania:** Minimalna wysokość suwaka 10 % (`virtual_table.py`) dla 25 000–100 000+ wierszy, stały styl ~19 px w kolorze stalowoniebieskim z uchwytem i stały pasek w **📜 Dziennik** | ✅ |
| 0.3.3 | **Menu PPM do ręcznego pomijania pakietów:** Prawy przycisk na wierszu w **🎁 Free Packages** pozwala pominąć/cofnąć, otworzyć Steam lub skopiować ID — działa na żywo podczas cooldownu i trafia do **👤 Pominięto ręcznie** w **`X pominięto ↗`** | ✅ |
| 0.3.4 | **Losowy test w całym katalogu przeciwko 3+ zablokowanym pakietom pod rząd:** Przed cooldownem po 3× `HTTP 500` sprawdza do 2 nowych losowych pakietów z całej listy (brak blokady nawet przy 10+ zablokowanych grach; losowe sondy) | ✅ |
| 0.3.5 | Nieudane losowe testy wracają na swoje miejsce (bez zawieszonych zielonych wierszy), czytelniejsze kolory tabeli | ✅ |
| 0.3.6 | Wybieralna kolejność osiągnięć (7 trybów + losowanie na żywo) | ✅ |
| 0.3.7 | Tabela osiągnięć odpowiada 1:1 kolejce startowej, prawy klik „sprawdź ponownie" | ✅ |
| 0.3.8 | Stabilna wersja wieloplatformowa: Windows x64, macOS Apple Silicon, Linux x86_64 i ARM64 | ✅ |
| 0.3.9 | Ciemny pasek tytułu Windows, czyste listy rozwijane, start/dodanie pojedynczych pozycji prawym klikiem | ✅ |
| 0.4.0 | Free Packages przekazują nowe gry na żywo do Czasu gry i Osiągnięć | ✅ |
| 0.4.1 | Poprawka: zamknięcie zmaksymalizowanego okna nie klika już w okno za nim | ✅ |
| 0.4.2 | Nowa edycja: natywna aplikacja desktopowa Flutter/Dart | ✅ |
| 0.4.3 | Edycja Flutter: wszystkie funkcje aplikacji Python oraz testy regresji | ✅ |
| 0.4.4 | Edycja Flutter: wszystkie ustawienia, pamięć okładek, pełny dziennik debugowania i instalator Windows | ✅ |
| 0.4.5 | Free Packages: statystyki na żywo, ustawienia skanu na miejscu, 8 sposobów sortowania | ✅ |
| 0.4.6 | Naprawiona lista Free Packages: osiągnięcia, sortowanie, powody pauzy, nazwy, AppID i zaznaczenie | ✅ |
| 0.4.7 | Flutter: ustawienia, które były tylko zapisywane, teraz naprawdę działają, pytania bezpieczeństwa, „Pokaż listę" i „Testuj sesję" | ✅ |
| 0.4.8 | Flutter: menu prawego kliku, pełna lista pominiętych, objaśnienia, własny folder danych, kolejność skanu sklepu | ✅ |
| 0.4.9 | Aplikacja Flutter po angielsku i niemiecku z przełącznikiem języka | ✅ |
| 0.5.0 | Aplikacja Python: kolejność listy Free Packages, karty stanu i klikalne kafelki | ✅ |
| 0.5.1 | Gry odrzucane przez Steam są pomijane podczas przebiegu osiągnięć | ✅ |
| 0.5.2 | Osobne instalatory dla Pythona i Fluttera, poprawne numery wersji | ✅ |
| 0.5.3 | Python/Tkinter i Flutter/Dart stają się dwoma osobnymi programami | ✅ |
| 0.5.4 | Cała biblioteka znowu jest znajdowana (nowa podzielona pamięć appinfo Steama) | ✅ |
| 0.5.5 | Kolejność czasu gry (najmniej pozostałego czasu najpierw) i niezawodne zatrzymanie przy celu | ✅ |
| 0.5.6 | Jedna lista w kolejności startu, karty osiągnięć, Flutter Portable jako jeden plik EXE | ✅ |
| 0.5.7 | 📱 Pilot w telefonie dla obu programów | ✅ |
| 0.5.8 | Wspólny Setup dla obu programów; każdy Setup jest też aktualizatorem | ✅ |
| 0.5.9 | Pole wyszukiwania w każdej kolumnie tabeli | ✅ |
| 0.6.0 | Prawdziwy limit darmowych licencji Steama, poprawka HTTP 403, wszystkie 84 kody wyników | ✅ |
| 0.6.1 | Wersje przenośne dla Linuksa (AppImage) i macOS (ZIP) | ✅ |
| 0.6.2 | Posiadane gry z konta Steam, sprawdzenie przed dodaniem, filtry ignorowanych/listy życzeń | ✅ |
| 0.6.3 | Chronione osiągnięcia są pomijane, ochrona zwrotu pieniędzy | ✅ |
| 0.6.4 | Ciasteczka logowania Steam w Menedżerze poświadczeń Windows | ✅ |
| 0.6.5 | 📱 Aplikacja na telefon dla Androida i iPhone'a | ✅ |
| 0.6.6 | Free Packages: tylko rozdawnictwa, wersje demo naprawdę wyłączone | ✅ |
| 0.6.7 | Widok osiągnięć dla każdej gry: odblokowanie lub zablokowanie pojedynczych osiągnięć | ✅ |
| 0.6.8 | Naturalne odblokowywanie: najczęstsze najpierw, losowe przerwy | ✅ |
| 0.6.9 | Tryb strażnika: automatycznie odbiera rozdawnictwa ograniczone czasowo | ✅ |
| 0.7.0 | Porządkowanie darmowych licencji | ✅ |
| 0.7.1 | Zbieranie kart kolekcjonerskich | ✅ |
| 0.7.2 | Idlowanie wstrzymuje się, gdy sam grasz | ✅ |
| 0.7.3 | Używa własnego steamclient64.dll Steama | ✅ |
| 0.7.4 | Aktywacja wielu kluczy Steam naraz | ✅ |
| 0.7.5 | Lista życzeń i alarm promocji | ✅ |
| 0.7.6 | Miejsce na dysku i instalacje | ✅ |
| 0.7.7 | Szyfrowany pilot w telefonie (TLS z przypinaniem certyfikatu) | ✅ |
| 0.7.8 | Menedżer zapisów gry | ✅ |
| 0.7.9 | Uruchomione gry nie pokazują już podwójnie bieżącego przebiegu | ✅ |
| 0.8.0 | Opcjonalne porządkowanie biblioteki, sprytniejsze sprzątanie darmowych licencji | ✅ |
| 0.8.1 | Wieloetapowa ocena pozostałego czasu, która uczy się twojego rytmu | ✅ |
| 0.8.2 | Certyfikaty ze sprawdzonych bibliotek (bez własnej kryptografii) | ✅ |
| 0.8.3 | Cel idlowania „cena za godzinę" | ✅ |
| 0.8.4 | Weryfikowane aktualizacje, bezpieczniejszy pilot, przejrzany skan kodu | ✅ |
| 0.8.5 | Panel statystyk z wartością konta | ✅ |
| 0.8.6 | Standardy społeczności, szablony i wiki w 17 językach | ✅ |
| 0.8.7 | Pełna wiki: 12 stron w 17 językach | ✅ |
| 0.8.8 | Wiki na razie wycofane | ✅ |
| 0.8.9 | Free Packages działają dalej po awarii internetu | ✅ |
| 0.9.0 | Pełna wiki: 12 stron w 17 językach | ✅ |
| 0.9.1 | Autostart z komputerem, wznawianie po restarcie, alarm offline w telefonie | ✅ |
| 0.9.2 | DLC i mody bez gry podstawowej są rozpoznawane | ✅ |
| 0.9.3 | Najpierw darmowe gry podstawowe, płatne gry pomijane, naprawione „Ponów pominięte" | ✅ |
| 0.9.4 | Ponawianie chronionych osiągnięć, okno ponownego wczytania Free Packages | ✅ |
| 0.9.5 | Pamięć Free Packages zapisywana czytelnie (jeden wpis w wierszu) | ✅ |
| 0.9.6 | Ponawianie chronionych osiągnięć z menu we własnej karcie | ✅ |
| 0.9.7 | Uczciwe liczniki podczas wyszukiwania, okna dialogowe otwierają się nad oknem aplikacji | ✅ |
| 0.9.8 | Jasny powód dla każdej strony sklepu bez darmowej licencji | ✅ |
| 0.9.9 | Setup najpierw zamyka działający program, zachowuje skrót na pulpicie, wygląd Design Alpha | ✅ |
| 1.0.0 | Wczesny dostęp rozpoznawany, Steam decyduje o limicie aktywacji | ✅ |
| 1.0.1 | Setup Design Alpha pokazuje na żywo listę kopiowanych plików | ✅ |
| 1.0.2 | Odporne na awarie zapisywanie w obu aplikacjach, blokada wydania | ✅ |
| 1.0.3 | Pakiety są dodawane w kolejności pokazanej na liście | ✅ |
| 1.0.4 | Każde wydanie buduje dokładnie ten commit, który je uruchomił | ✅ |
| 1.0.5 | Koniec z fałszywym „sesja wygasła" przy limicie Steama | ✅ |
| 1.0.6 | Strona ustawień w maksymalnie trzech kolumnach na szerokich ekranach | ✅ |
| 1.0.7 | Łączny pozostały czas dla wszystkich trzech trybów | ✅ |
| 1.0.8 | Cel łączony, zmiana celu na żywo w trakcie przebiegu | ✅ |
| 1.0.9 | Licznik osiągnięć jak w profilu Steam (do wyłączenia) | ✅ |
| 1.1.0 | 🤖 Asystenci AI (MCP): Claude, ChatGPT/Codex, Gemini CLI, Cursor … mogą odczytywać i (opcjonalnie) sterować programem | ✅ |
| 1.1.1 | „Połącz Claude Desktop" znajduje nowy folder danych Claude | ✅ |
| 1.1.2 | Działa dalej obok zegara (ikona w zasobniku z podglądem), zapamiętuje okno | ✅ |
| 1.1.3 | Sprawdzanie profilu Steam objaśnione w ustawieniach i możliwe do ponowienia; poprawiona liczba w profilu | ✅ |
| 1.1.4 | Mapa drogowa znowu kompletna, każde wydanie staje się wdrożeniem na GitHubie | ✅ |
| 1.1.5 | .exe dla Windows z własnym bootloaderem i szczegółami pliku (wydawca Rheinwolf), mniej fałszywych alarmów Defendera | ✅ |
| 1.1.6 | Każde wydanie dostaje też swój pakiet; stare wydania zapisane jako wdrożenia | ✅ |
| 1.1.7 | Każdy plik JSON czytelny i posortowany A–Z / 0–∞, nowe wpisy na swoim miejscu | ✅ |
| 1.1.8 | Natywne pobrania Windows ARM64 dla obu programów (worker Steam zostaje x64) | ✅ |
| 1.1.9 | Cache całego katalogu Steam (aktualizacja / odbudowa) i własny folder cache | ✅ |
| 1.2.0 | Katalog indeksuje każdą aplikację (dema, DLC, mody …) z danymi sklepu i oknem statystyk | ✅ |
| 1.2.1 | Jeden wspólny dziennik: wspólne zmiany zapisane raz | ✅ |
| 1.2.2 | Parowanie szyfrowane przez Windows, kody jednorazowe, odnajdywanie komputera, własne hasło TOTP, ekran startowy aplikacji | ✅ |
| 1.2.3 | Poprawka Flutter: szyfrowanie starych ustawień nie blokuje już config.json | ✅ |
| 1.2.4 | Jeden animowany instalator Windows dla obu programów (x64/ARM64), pojedyncze pliki w jednym ZIP | ✅ |
| 1.2.5 | Aktualizacja w kilka sekund bez instalatora: pobieranie w tle, jedno kliknięcie, gry działają dalej | ✅ |
| 1.2.6 | Program Flutter na Linuksie i macOS, osobny Setup dla Linuksa (.run) i macOS (.dmg) | ✅ |
| 1.2.7 | Logowanie do Steam przetrwa aktualizacje, zamknięcie okna nie blokuje już przycisku | ✅ |
| 1.2.8 | Sprawdzanie profilu Steam znów obejmuje cały katalog (najpierw liczby, 429 zwalnia) | ✅ |
| 1.2.9 | Własna steamclient64.dll Steam jest wszędzie domyślna (DLL z gry = opcja debugowania) | ✅ |
| 1.3.0 | Każde wdrożenie podaje swoją wersję, koniec z lukami | ✅ |
| 1.3.1 | Wszystkie pamięci podręczne w jednym pliku SQLite (steam_cache.db), zarządzanie w ustawieniach | ✅ |
| 1.3.2 | Pełne wydanie 1.3.1 dla Windows (testy Flutter także w Windows) | ✅ |
| 1.3.3 | Zawsze najnowszy SQLite w obu programach, wersja w zarządzaniu pamięcią podręczną | ✅ |
| 1.3.4 | Zarządzanie pamięcią podręczną na żywo i poprawne, pamięć Free Packages ze wszystkimi rodzajami | ✅ |
| 1.3.5 | Podglądowy instalator Windows dla każdego pull requesta (test przed wydaniem) | ✅ |
| 1.3.6 | Szyfrowanie AES-256 wszystkich sekretów w każdym systemie + paczka przeprowadzki (Argon2id) | ✅ |
| 1.3.7 | Edytor statystyk i osiągnięć (zmiana wartości jak SAM/SGI, kopie zapasowe, 20 opcji) | ✅ |
| 1.3.8 | Harmonogramy idlowania: kiedy działa każda funkcja (reguły, na funkcję, okres) | ✅ |
| 1.3.9 | Miejsca zapisów poza Steam Cloud z bazy Ludusavi | ✅ |
| 1.4.0 | Interfejs Pythona w 17 językach, podąża za językiem systemu | ✅ |
| 1.4.1 | Edytor zapisów (JSON/INI/XML/plist/SQLite/rejestr/hex, kopia przed każdą zmianą, 22 opcje) | ✅ |
| 1.4.2 | Natywna aplikacja na iPhone'a z Liquid Glass (iOS 26), nowe ikony, 26 opcji wyglądu | ✅ |
| 1.4.3 | Interfejs Flutter w 17 językach, podąża za językiem systemu | ✅ |
| 1.4.4 | Poprawka: okno Pythona zawieszało się przy „Sprawdź aktualizacje” | ✅ |
| 1.4.5 | Poprawka: Free Packages nie pokazuje już niewydanych gier („Wkrótce”) | ✅ |
| 1.4.6 | Pamięć podręczna i katalog Steam w jednym miejscu, sprawdzanie profilu nie zaczyna już od nowa od biblioteki | ✅ |
| 1.4.7 | Własna karta Zapisy gier: przeszukiwanie całej biblioteki, edycja, kopia lub otwarcie zapisu jednym kliknięciem; prawy przycisk → Edytuj zapis | ✅ |
| 1.4.8 | Poprawka: kółko myszy przewijało też okno za oknem dialogowym | ✅ |
| 1.4.9 | Karta Wyszukiwarka sklepu: cały katalog Steam, filtry, szablony, ukrywanie posiadanych gier | ✅ |
| 1.5.0 | Okno aktualizacji pokazuje wspólne zmiany; aktualizacja jednym kliknięciem przy instalacji dla wszystkich użytkowników | ✅ |
| 1.5.1 | Free Packages: filtr dokładny według ocen, tagów i języka, playtesty, pauza podczas gry | ✅ |
| 1.5.2 | Idle wstrzymuje się, gdy grasz na innym urządzeniu (np. Steam Deck) | ✅ |
| 1.5.3 | Kolekcje same się wypełniają według reguł (dema, 100 %, gatunek, tagi, ocena …), z podglądem i kopią zapasową | ✅ |
| 1.5.4 | Tempo odblokowywania jak przy prawdziwej grze: kolejność i przerwy ze wskaźników światowych lub publicznego profilu znajomego | ✅ |
| 1.5.5 | Wiersz poleceń i tryb serwera bez okna, do tego obraz Dockera ze Steam | ✅ |
| 1.5.6 | Asystenci AI także w programie Flutter; prawdziwa wtyczka Claude w każdym wydaniu; okno połączenia z lampkami | ✅ |
| 1.5.7 | Zapisy gry zwykłym językiem, menu kodów dla 20 gier, mody z ich własnego repozytorium GitHub (tylko gry offline) | ✅ |
| 1.5.8 | Nowe okno Pythona (Qt) z motywami, krążącym światłem i płynnym przewijaniem; klasyczne okno pozostaje dostępne | ✅ |
| 1.5.9 | Przełączanie między własnymi kontami Steam bez hasła; każde konto z własnymi listami i ustawieniami | ✅ |
| 1.6.0 | Jeden animowany Setup dla Linuksa: oba programy, x86_64 i ARM64 w jednym pliku | ✅ |
| 1.6.1 | Karty kolekcjonerskie, ekwipunek i rynek społeczności w jednym oknie: ceny, wartość w klejnotach, brakujące karty, sprzedaż tylko po twoim „tak” | ✅ |
| 1.6.2 | Pomocnik wydarzeń Steam: co wyprzedaż daje za darmo, co zostało, terminy i przypomnienia; kolejka odkryć na życzenie | ✅ |
| 1.6.3 | Zarządzanie zrzutami (kopia, przywracanie, eksport, dodawanie) i plikami Warsztatu, także resztkami po odinstalowanych grach | ✅ |
| 1.6.4 | Cel „tak długo, jak trwa ukończenie gry” (IGDB lub własne czasy) z kolumną w bibliotece | ✅ |
| 1.6.5 | Najszybsze 100 % w bibliotece, szukanie poradnika do każdego osiągnięcia, wykres twoich odblokowań | ✅ |
| 1.6.6 | Wykorzystuj wolne miejsca osiągnięć na czas gry | ✅ |
| 1.6.7 | Program Flutter: gotowy do użycia zaraz po aktualizacji, działające gry pozostają widoczne, okno na właściwym monitorze | ✅ |
| 1.6.8 | Brakujące obrazki gier ze Steam i SteamGridDB, obrazki na liście biblioteki w Pythonie | ✅ |
| 1.6.9 | Rodzina Steam: pożyczone gry z właścicielem i ostrożne zasady idle | ✅ |
| 1.7.0 | Wszystkie nowe funkcje przetestowane razem: poprawione wspólne miejsca, małe okna i pozostałe niemieckie teksty | ✅ |
| 1.7.1 | Okno aktualizacji z całą listą zmian w twoim języku; nieukończone wydania są pomijane | ✅ |
| 1.7.2 | Nowe okno: płynne przewijanie, filtry bez czekania, obrazki wczytane z wyprzedzeniem; gry działają dalej przy zmianie okna | ✅ |
| 1.7.3 | Setup aktualizuje, gdy gry są uruchomione | ✅ |
| 1.7.4 | Na życzenie obrazki całego sklepu Steam z wyprzedzeniem: rozmiar zmierzony wcześniej, pauza i kontynuacja | ✅ |
| 1.7.5 | Gry bez licencji liczą się jako sprawdzone, zamiast wiecznie pozostawać otwarte | ✅ |
| 1.7.6 | Numery wierszy po lewej na każdej liście gier, tylko dla orientacji podczas przewijania | ✅ |
| 1.7.7 | Automatyczne aktualizacje: wyłączone, tylko pobieranie albo samodzielna instalacja, o wybranych porach i bez pytania Windows | ✅ |
| 1.7.8 | Obrazy sklepu znów się ładują po przeprowadzce serwera obrazów Steam, a błędy podają prawdziwy powód | ✅ |
| 1.7.9 | Nowe okno jest uporządkowane i zwarte: osobne pozycje menu, ustawienia na środku, powiększenie list i okna | ✅ |
| 1.8.0 | Automatyczne aktualizacje nie czekają już na Free Packages, które potem działa dalej od miejsca, w którym było | ✅ |
| 1.8.1 | Free Packages działa po aktualizacji dalej także wtedy, gdy logowanie do Steam nie jest zapisane | ✅ |
| 1.8.2 | Czas gry jest liczony tylko raz: właściwe godziny po aktualizacji, zatrzymaniu i pauzie | ✅ |
| 1.8.3 | Wszystkie foldery w jednym przeglądzie: każdy na własne miejsce, bezpiecznie skopiowany i porównany | ✅ |
| 1.8.4 | Nowe darmowe pakiety przychodzą na żywo z listy zmian Steam i trafiają na początek kolejki | ✅ |
| 1.8.5 | Aktualizacje mogą zgłaszać się przez push zamiast być wyszukiwane; stała godzina wyszukiwania zniknęła | ✅ |
| 1.8.6 | Po aktualizacji okno wraca zmaksymalizowane i na swoim monitorze, nawet jeśli było zminimalizowane | ✅ |
| 1.8.7 | Ikona obok zegara jest widoczna, dopóki program działa | ✅ |
| 1.8.8 | Powiadomienia push na telefon, także przy zamkniętej aplikacji, oraz alarm, gdy komputer zamilknie | ✅ |
| 1.8.9 | Rynek kart: najwyższe zlecenie kupna, nowe ceny własnych ofert, tworzenie i otwieranie zestawów kart, naprawione logowanie do społeczności | ✅ |
| 1.9.0 | Czas ukończenia, Steam Deck i ProtonDB w wyszukiwarce sklepu i regułach kolekcji, szablony „Opanowane” i „Porzucone” | ✅ |
| 1.9.1 | Odznaki pokazują, które brakujące karty ma na stanie bot SteamCardExchange, z odnośnikiem (żadne oferty wymiany nie są wysyłane) | ✅ |
| 1.9.2 | Steam Deck: wtyczka Decky pokazuje stan idle w trybie gry oraz uruchamia i zatrzymuje komputer | ✅ |
| 1.9.3 | Ekwipunek jako główna strona: filtruj, chroń i sprzedaj wszystko, czego nie używasz | ✅ |
| 1.9.4 | Czujka: aplikacja sama zauważa, gdy Steam nie dolicza czasu gry lub pokazuje inne godziny | ✅ |
| 1.9.5 | Łowca rankingów na stronie statystyk: łączny czas gry, odliczanie na żywo do następnego celu, własny tytuł | ✅ |
| 1.9.6 | Co rano raport na telefonie: godziny, nowe darmowe gry, osiągnięcia i błędy od wczoraj | ✅ |
| 1.9.7 | Jeden przycisk zatrzymuje wszystko, drugi dodatkowo naprawdę zamyka program | ✅ |
| 1.9.8 | Podsumowanie roku: akta osobowe Twojego komputera z godzinami, zmianami i świadectwem pracy, tylko z zapisanych danych | ✅ |
| 1.9.9 | Komunikat, gdy sam uruchamiasz 33. grę; gra w idle może zwolnić miejsce | ✅ |
| 2.0.0 | Logowanie do Steam odnawia się na czas; gdy wygaśnie, czeka tylko Free Packages | ✅ |
| 2.0.1 | Łowca rankingów także w klasycznym oknie, wszędzie ten sam łączny czas gry, limit Steam wyjaśniony w twoim języku | ✅ |
| 2.0.2 | Dużo mniej pamięci: katalog Steam leży w RAM tylko raz, a na życzenie tylko jego aktywna część | ✅ |
| 2.0.3 | Logowanie do Steam z telefonu: jedno dotknięcie otwiera aplikację Steam, Free Packages działa dalej | ✅ |
| 2.0.4 | Szybszy start programu w Pythonie: najpierw okno, przegląd i uruchomione gry, reszta po kolei | ✅ |
| 2.0.5 | Aplikacja na iPhone'a: każda karta i gra otwiera stronę, wygląd iOS 27, aktywność na żywo, widżety, Siri; te same strony na Androidzie | ✅ |
| 2.0.6 | Aplikacja na iPhone'a nazywa się teraz *Idle Remote*, demo bez komputera, gotowa na TestFlight i AltStore PAL | ✅ |
| 2.0.7 | Płynne nowe okno programu Python: motywy, strony i listy reagują od razu, uruchomione gry są zielone | ✅ |
| 2.0.8 | Playlisty do 32 ulubionych gier, które działają do zatrzymania, oraz tryb tylko dla płatnych gier | ✅ |
| 2.0.9 | Podświetlenie komputera (RGB): klawiatura, mysz i wentylatory pokazują krążące światło okna | ✅ |
| 2.1.0 | Lista czasu gry z kartami Wszystkie, Otwarte, Gotowe i Pominięte, zawsze na żywo | ✅ |
| 2.1.1 | Wyszukiwanie tanich pakietów gier z ceną za nową grę; zaznaczone gry trafiają razem do koszyka Steam | ✅ |
| 2.1.2 | Steam Ladder w łowcy rankingów: twoje miejsce na świecie, w regionie i w kraju oraz kogo wyprzedzisz jako następnego | ✅ |
| 2.1.3 | Przenoszenie folderów: pasek cały czas się przesuwa; okna otwierają się tam, gdzie jest program; pełna lista zmian offline | ✅ |
| 2.1.4 | Jeden zbiór obrazków dla wszystkich okien; gry, lista życzeń, ekwipunek i ceny widoczne zaraz po starcie; wszystkie pamięci podręczne w jednej tabeli | ✅ |
| 2.1.5 | Podłączanie starego folderu danych po nowym Windows: rozpoznany i scalony, nic nie jest nadpisywane | ✅ |
| 2.1.6 | Pilot w telefonie poza domem bez VPN: przez skrzynkę na własnym darmowym koncie Cloudflare; Tailscale pozostaje opcją z pomocą krok po kroku | ✅ |
| 2.1.7 | Gry w idle same zwalniają miejsce, gdy uruchomisz grę, i zostają 32; bez 33 gier po aktualizacji | ✅ |
| 2.1.8 | Osiągnięcia są liczone podczas przebiegu tylko raz; czas gry i wiersz stanu pasują do otwartego widoku; klasyczne okno rysuje się bez zacięć | ✅ |
| 2.1.9 | Katalog pakietów: każdy pakiet ze Steam w bazie pamięci podręcznej, odświeżany dzięki liście zmian Steam | ✅ |
| 2.2.0 | Dziennik zmian: nieukończone wersje są oznaczone, a do każdej starszej można wrócić | ✅ |
| 2.2.1 | Tabela na karcie Osiągnięcia: biblioteka, darmowe pakiety i wszystkie gry na Steam, wraz z tym, co liczy profil Steam | ✅ |
| 2.2.2 | Zdalne sterowanie: lista adresów wyjaśnia Cloudflare i pokazuje, czy jest skonfigurowany | ✅ |
| 2.2.3 | Zdalne sterowanie: jedna karta na dom i poza domem, stały adres i używana droga | ✅ |
| 2.2.4 | Aplikacja na telefon: otwiera się od razu na głównym komputerze, listę można wyłączyć, widać drogę połączenia | ✅ |
| 2.2.5 | Nowy README: Odznaki, ikona i obrazy | ✅ |
| 2.2.6 | Aplikacja na telefon: przycisk Ping z milisekundami do komputera i z powrotem, lista zmian po dotknięciu wersji aplikacji | ✅ |
| 2.2.7 | Wspólne miejsca: wstrzymywana jest gra najdalej od celu, prawie ukończona nie czeka już po ponownym uruchomieniu | ✅ |
| 2.2.8 | Jedno okno programu na PC, to z Qt; klasyczne okno i program Flutter na PC dostają pożegnalne wydanie | ✅ |
| 2.2.9 | Jeden program na PC, część 1: Program Flutter nie jest już budowany | ✅ |
| 2.3.0 | Jeden program na PC, część 2: Usunięto kod źródłowy | ✅ |
| 2.3.1 | Jeden program na PC, część 3: Usunięto resztę | ✅ |
| 2.3.2 | Jeden program na PC: program Flutter nie jest już dołączony, aplikacje na telefon zostają | ✅ |
| 2.3.3 | Historia pingów: każdy pomiar jest zapisywany na komputerze, w obu kierunkach, i pokazywany w aplikacji na telefonie | ✅ |
| 2.3.4 | Nowe obrazy w README: Jeden program na PC | ✅ |
| 2.3.5 | Aktualizacje dobrze widoczne: przyciski na pasku tytułu, powiadomienie Windows z odliczaniem i karta, gdy okna nie ma | ✅ |
| 2.3.6 | Usterki z codziennego użycia: pliki w użyciu, gry odrzucane przez Steam i logowanie do rynku | ✅ |
| 2.3.7 | Powiadomienia prosto z aplikacji w telefonie, bez ntfy: od razu na Androidzie, przygotowane dla iPhone'a | ✅ |
| 2.3.8 | Ekwipunek zapamiętany na stałe: zawartość, ceny, historia cen i na życzenie cały rynek Steam | ✅ |
| 2.3.9 | Okno nie zawiesza się już przy otwieraniu listy zmian | ✅ |
| 2.4.0 | Historia każdego przedmiotu w ekwipunku: ile sztuk, za ile i kiedy | ✅ |
| 2.4.1 | Zostały tylko dwie nazwy: aplikacja na komputer i aplikacja na telefon | ✅ |
| 2.4.2 | Okno nie zacina się już podczas wczytywania ekwipunku; rynek Steam mówi, na co czeka | ✅ |
| 2.4.3 | Wszystkie ustawienia pamięci podręcznej aplikacji są uporządkowane w jednym miejscu | ✅ |
| 2.4.4 | Na życzenie historia cen każdego przedmiotu na rynku Steam oraz osobne odstępy aktualizacji dla twoich przedmiotów i całego rynku | ✅ |
| 2.4.5 | Osiągnięcia z brakującego DLC nie wstrzymują już sesji, a program pokazuje, w którym DLC jest reszta i ile kosztuje | ✅ |
| 2.4.6 | Free Packages szuka darmowych DLC do każdej gry i dodaje je zaraz po niej | ✅ |
| 2.4.7 | Free Packages znów liczy poprawnie: koniec z „niewczytanymi” pakietami, które już są na liście | ✅ |
| 2.4.8 | Aplikacja na telefon: dziennik jako mini terminal | ✅ |
| 2.4.9 | Łowca rankingów: porównanie samych płatnych gier, godziny na żywo na iPhonie | ✅ |
| 2.5.0 | Aplikacja na Androida: zbudowana od nowa w stylu Pixela | ✅ |
| 2.5.1 | Awaria internetu: gry działają dalej, potem aplikacja porównuje dane ze Steam, a tablica na telefonie pokazuje wynik | ✅ |
| 2.5.2 | Aplikacja na Androida aktualizuje się sama, tuż obok listy zmian; aplikacja na iPhone'a informuje o nowej wersji | ✅ |
| 2.5.3 | Mniej zawieszeń: Free Packages, ekwipunek i statystyki nie wstrzymują już okna | ✅ |
| 2.5.4 | Tempo odblokowywania według prawdziwych profili: kilka profili, podgląd i własny profil dla gry, spokojne noce | ✅ |
| 2.5.5 | Zapisy gier spoza Steam i bezpieczniejsze kopie zapisów z rejestru Windows | ✅ |
| 2.5.6 | Błyskawiczny start: okno otwiera się, gdy tylko przegląd jest gotowy, pozostałe strony dochodzą w spokojnej chwili | ✅ |
| 2.5.7 | Zarządzanie telefonami: lista wszystkich sparowanych telefonów, uprawnienia dla każdego (tylko podgląd, sterowanie, admin), wylogowanie pojedynczego | ✅ |
| 2.5.8 | Komunikator między komputerem a telefonami: czaty prywatne i grupowe, szyfrowane end-to-end | ✅ |
| 2.5.9 | Zestawy osiągnięć z paskami i własnym celem; ręczne odblokowywanie pomija to, co nieosiągalne | ✅ |
| 2.6.0 | Wiadomości na Discord, Telegram, Home Assistant lub własny adres, każde miejsce z własnym wyborem wiadomości i przyciskiem testu | ✅ |
| 2.6.1 | Lista obserwowanych przedmiotów z rynku Steam z alarmem cenowym na PC i telefonie | ✅ |
| 2.6.2 | Koniec z rzadką awarią przy otwieraniu lub zamykaniu okna | ✅ |
| 2.6.3 | Aplikacja na iPhone'a: komunikator działa w demo i informuje, gdy pęk kluczy jest zamknięty | ✅ |
| 2.6.4 | Pokazuje i zgłasza darmowe gry w Epic, GOG i Prime Gaming, z datą końca i linkiem do sklepu | ✅ |
| 2.6.5 | Wymiana zdublowanych kart jeden za jeden ze znajomymi | ✅ |
| 2.6.6 | Tryb samozniszczenia: cała biblioteka naraz | ✅ |
| 2.6.7 | Naprawiono: Błędne nagłówki w ustawieniach | ✅ |
| 2.6.8 | Podsumowanie roku ze stroną Steam Replay: liczby Steam obok liczb aplikacji | ✅ |
| 2.6.9 | Naprawiono: Tryb samozniszczenia na Macu | ✅ |
| 2.7.0 | Naprawiono: Jeden wpis na pasku zadań i w menu Start systemu Windows | ✅ |
| 2.7.1 | Naprawiono: Setup nie poddaje się już przez program, który dawno się zakończył | ✅ |
| 2.7.2 | Parowanie telefonu z dowolnego miejsca, przez dane komórkowe i z włączonym VPN | ✅ |
| 2.7.3 | iPhone pokazuje własną nazwę, a wybrane miejsca po przecinku działają wszędzie | ✅ |
| 2.7.4 | Dziennik na telefonie działa na żywo i jest tak długi, jak chcesz | ✅ |
| 2.7.5 | Aplikacja na Androida: powrót do starszej wersji i nowa nazwa | ✅ |
| 2.7.6 | Łączny czas gry z maksymalnie 20 miejscami po przecinku, podzielony aż do attosekundy | ✅ |
| 2.7.7 | Podsumowanie roku jest teraz także na telefonie | ✅ |
| 2.7.8 | Rozszerzenie przeglądarki pokazuje na stronach Steam, jak daleko jest tu gra | ✅ |
| 2.7.9 | Komputer nie zasypia podczas idlowania i może pójść spać, gdy wszystko się skończy | ✅ |
| 2.8.0 | Kostka wybiera z twojej biblioteki, w co dziś zagrasz | ✅ |
| 2.8.1 | Kalendarz premier pokazuje, kiedy wychodzą gry z twojej listy życzeń | ✅ |
| 2.8.2 | Aplikacja na telefon: Android 7.0 znów łączy się z GitHubem | ✅ |
| 2.8.3 | Aplikacja na telefon: Dziennik nie urywa się już podczas wczytywania | ✅ |
| 2.8.4 | Łowca rankingów: proste odliczanie, drugi cel i suma w dniach | ✅ |
| 2.8.5 | Odhaczanie awarii internetu, ich historia i wszystkie adresy IP | ✅ |
| 2.8.6 | Czujka: ile brakuje, dlaczego i jak to naprawić | ✅ |
| 2.8.7 | Aplikacja na telefon: Telefony z Androidem pokazują swój model | ✅ |
| 2.8.8 | Telefon może sparować kolejny telefon | ✅ |
| 2.8.9 | Pilot w telefonie: wszystko na jednej przejrzystej stronie, z jednym kodem QR | ✅ |
| 2.9.0 | Aplikacja na Androida: demo bez komputera, gotowa na Google Play | ✅ |
| 2.9.1 | Asystent konfiguracji: krok po kroku przez najważniejsze ustawienia | ✅ |
| 2.9.2 | Łowca rankingów: każde następne miejsce, także daleko poza pierwszą setką | ✅ |
| 2.9.3 | Aplikacja na telefon: długie wartości nie zgniatają już tekstu | ✅ |
| 2.9.4 | Lista telefonów: z kiedy jest aktualizacja zabezpieczeń Androida? | ✅ |
| 2.9.5 | Komunikator: te same ustawienia na wszystkich urządzeniach | ✅ |
| 2.9.6 | Powiadomienia: jedna wiadomość zamiast 29 i uporządkowane ustawienia | ✅ |
| 2.9.7 | Te same ustawienia na wszystkich urządzeniach, nie tylko w komunikatorze | ✅ |
| 2.9.8 | Ustawienia programu na telefonie | ✅ |
| 2.9.9 | Aplikacja na telefon: demo nie miesza się już z prawdziwym komputerem | ✅ |
| 3.0.0 | Ponowne zapytanie Steam Ladder jednym dotknięciem, na telefonie i na PC | ✅ |
| 3.0.1 | Łowca rankingów: miejsca i godziny na jednej liście, karty z liczbami na górze | ✅ |
| 3.0.2 | Tryb samozniszczenia: zainstalowane gry naprawdę, a żaden telefon go nie uruchomi | ✅ |
| 3.0.3 | Darmowe i płatne gry jedne po drugich, a pierwszą listę wybierasz sam | ✅ |
| 3.0.4 | Wszystkie pozostałe karty za jednym zamachem, z powiadomieniem o każdej nowej | ✅ |
| 3.0.5 | Listy tej samej wielkości w każdym trybie i tylko całe wiersze | ✅ |
| 3.0.6 | Jeden numer dla każdej zmiany oraz strona pomocy i kontaktu | ✅ |
| 3.0.7 | Małe świętowanie, gdy łączny czas gry osiągnie cel, na PC i na telefonie | ✅ |
| 3.0.8 | Kalkulator doganiania w rankingu czasu gry jednej gry | ✅ |
| 3.0.9 | Ile prądu kosztuje idlowanie | ✅ |
| 3.1.0 | Android: widżet na ekran główny | ✅ |
| 3.1.1 | Powiedz komputerowi, co ma robić: polecenia głosowe w aplikacji na telefon | ✅ |
| 3.1.2 | Porównaj swój czas gry ze znajomymi ze Steam | ✅ |
| 3.1.3 | iPhone: widżet dogania Androida | ✅ |
| 3.1.4 | Aplikacje na Androida i iPhone'a na równym poziomie | ✅ |
| 3.1.5 | Ustawienia telefonu w nowym układzie, od początku wszędzie takie same | ✅ |
| 3.1.6 | Przycisk Zapisz zamiast natychmiastowych zmian | ✅ |
| 3.1.7 | Czas gry składa się z bloków, na własnej stronie | ✅ |
| 3.1.8 | Zgłoszenia bezpieczeństwa sprawdzone, luki zamknięte | ✅ |
| 3.1.9 | Poprawki planów czasu gry i aplikacji na telefon | ✅ |
| 3.2.0 | Utracone 100 %: ukończone gry, które dostały nowe osiągnięcia | ✅ |
| 3.2.1 | Porównanie czasu gry ze znajomymi także na telefonie | ✅ |
| 3.2.2 | Ukrywanie pojedynczych gier na wszystkich listach | ✅ |
| 3.2.3 | Rozszerzenie przeglądarki: cena i najniższa cena w sklepie | ✅ |
| 3.2.4 | Nowości i opisy łatek Twoich własnych gier | ✅ |
| 3.2.5 | Sprzedaż całego ekwipunku we własnym tempie | ✅ |
| 3.2.6 | Porównaj swoje osiągnięcia z osiągnięciami znajomych ze Steam | ✅ |
| 3.2.7 | Kupowanie brakujących kart w jednym pakiecie | ✅ |
| 3.2.8 | Poprawki sprzedaży, znajomych, wiadomości i ukrytych gier | ✅ |
| 3.2.9 | Niewidoczny dla znajomych | ✅ |
| 3.3.0 | Zapłacone ceny | ✅ |
| 3.3.1 | Strażnik kart | ✅ |
| 3.3.2 | Poprawki strażnika kart, zatrzymywania i zmiany konta | ✅ |
| 3.3.3 | Ceny życzeń dla twojej listy życzeń | ✅ |
| 3.3.4 | Zapisy gier kopiują się same | ✅ |
| 3.3.5 | Twój poziom Steam i najtańsza droga w górę | ✅ |
| 3.3.6 | Bezpieczniejsze zapisy gier, poprawki wymarzonych cen i poziomu Steam | ✅ |
| 3.3.7 | Kontrola Steam zauważa, gdy Steam coś zmieni | ✅ |
| 3.3.8 | Zrzuty ekranu same trafiają do twojego folderu | ✅ |
| 3.3.9 | Bezpieczniejsze kopie zrzutów ekranu i delikatniejsza kontrola Steam | ✅ |
| 3.4.0 | Które gry mogą zniknąć, gdy dysk jest pełny | ✅ |
| 3.4.1 | Dziennik tego, w co naprawdę grasz | ✅ |
| 3.4.2 | „Zwolnij miejsce” i „Dziennik gry” mówią to samo, a nic nie znika bez pytania | ✅ |
| 3.4.3 | Gablota z najrzadszymi osiągnięciami | ✅ |
| 3.4.4 | Rozprawić się z kupką wstydu | ✅ |
| 3.4.5 | „Gablota z trofeami” wypełnia się bez trybu osiągnięć, a „Kupka wstydu” zna twoje prawdziwe tempo | ✅ |
| 3.4.6 | Pobieranie w Steam na oku | ✅ |
| 3.4.7 | Zobaczyć, których twoich gier nie można już kupić | ✅ |
| 3.4.8 | Idling zawsze wraca po pobieraniu, a „Zatrzymaj wszystko” dociera do każdego pytania do Steam | ✅ |
| 3.4.9 | Zobacz, których DLC brakuje twoim grom i ile kosztują | ✅ |
| 3.5.0 | Zobacz, zmieniaj i odzyskuj opcje uruchamiania wszystkich swoich gier | ✅ |
| 3.5.1 | Opcje uruchamiania pozostają całe, hasła ukryte, a żadnego DLC nie brakuje | ✅ |
| 3.5.2 | Ile osób gra teraz w twoje gry | ✅ |
| 3.5.3 | Zobacz zapisy gier w swoim Steam Cloud i skopiuj je na komputer | ✅ |
| 3.5.4 | Steam Cloud jest naprawdę kopiowana, a liczba graczy wie, co jest typowe | ✅ |
| 3.5.5 | Własne notatki, oceny i stany dla każdej gry | ✅ |
| 3.5.6 | Twoje gry z innych sklepów w porównaniu ze Steam | ✅ |
| 3.5.7 | Notatki nigdy nie są nadpisywane, a żaden launcher nie traci swoich gier | ✅ |
| 3.5.8 | Programy, które startują i kończą się z grami | ✅ |
| 3.5.9 | Obserwuj i zabezpieczaj mody z Warsztatu | ✅ |
| 3.6.0 | Każdy język to osobny plik | ✅ |
| 3.6.1 | Czcionka do wyboru: 60 w zestawie, ponad 1800 kolejnych na kliknięcie | ✅ |
| 3.6.2 | Języki zostają, mody z odłączonego dysku nie giną, programy uruchamiają się pewnie | ✅ |
| 3.6.3 | Pięć nowych języków: indonezyjski, wietnamski, tajski, bengalski i urdu | ✅ |
| 3.6.4 | Rozszerzenie przeglądarki: wartości rynkowe na stronach Steam | ✅ |
| 3.6.5 | Języki i czcionki zależą już tylko od swoich folderów | ✅ |
| 3.6.6 | Kostka czcionek: inna czcionka co kilka minut, godzin, dni, tygodni lub miesięcy | ✅ |
| 3.6.7 | Wieczór gier ze znajomymi ze Steam | ✅ |
| 3.6.8 | Ciche aktualizacje zachowują skrót na pulpicie, a nieudany Setup o tym mówi | ✅ |
| 3.6.9 | Trzy dialekty: bawarski, dolnoniemiecki i szwajcarski niemiecki | ✅ |
| 3.7.0 | Wieczór gier zna nowych znajomych, przeglądarka pyta spokojnie, systemy w dialekcie dostają niemiecki | ✅ |
| 3.7.1 | Cała aplikacja na telefon na żywo | ✅ |
| 3.7.2 | Oba czasy na telefonie: dla obecnych gier i ze wszystkimi darmowymi pakietami | ✅ |
| 3.7.3 | Logowanie do Steam telefonem znów działa, z ostrzeżeniem przed wygaśnięciem | ✅ |
| 3.7.4 | Nowa strona główna na GitHubie, czytelna od razu | ✅ |
| 3.7.5 | Poziom Steam i karty znów znajdują twoje odznaki | ✅ |
| 3.7.6 | Każda lista wypełnia okno, niezależnie od jego rozmiaru | ✅ |
| 3.7.7 | Pełny ekran ma widoczne wyjście, a drugie uruchomienie nie otwiera drugiego programu | ✅ |
| 3.7.8 | Nowy baner: węzeł bez końca ze stalowego drutu | ✅ |
| 3.7.9 | Odznaki na stronie głównej znów są uporządkowane | ✅ |
| 3.8.0 | Baner teraz się rusza | ✅ |
| 3.8.1 | Dialekty przenoszą się ze strony głównej do wiki | ✅ |
| 3.8.2 | Nowy język: hiszpański (Ameryka Łacińska) | ✅ |
| 3.8.3 | Jeden odrzucony pakiet nie wstrzymuje już wszystkich innych darmowych pakietów | ✅ |
| 3.8.4 | Sam ustawiasz, ile losowych pakietów sprawdzić po odmowie | ✅ |
| 3.8.5 | Wraca dwanaście drobiazgów ze starego okna | ✅ |
| 3.8.6 | Nowy język: portugalski (Portugalia) | ✅ |
| 3.8.7 | Nowy język: malajski | ✅ |
| 3.8.8 | Nowy język: czeski | ✅ |
| 3.8.9 | Nowy język: węgierski | ✅ |
| 3.9.0 | Nowy język: rumuński | ✅ |
| 3.9.1 | Nowy język: szwedzki | ✅ |
| 3.9.2 | Nowy język: grecki | ✅ |
| 3.9.3 | Nowy język: bułgarski | ✅ |
| 3.9.4 | Okno pozostaje w zasięgu, gdy monitory się wyłączają i włączają | ✅ |
| 3.9.5 | Nowy język: duński | ✅ |
| 3.9.6 | Nowy język: fiński | ✅ |
| 3.9.7 | Nowy język: norweski (bokmål) | ✅ |
| 3.9.8 | Kup brakujące karty: komputer odczytuje ceny wszystkich zestawów | ✅ |
| 3.9.9 | Tylko jedna aktywność na żywo na komputer na iPhonie | ✅ |
| 4.0.0 | Żywy węzeł na przeglądzie i nowa ikona aplikacji | ✅ |
| 4.0.1 | Kup brakujące karty: dokończ zaczęte zestawy i zobacz, co to daje dla poziomu Steam | ✅ |
| 4.0.2 | Aplikacja na telefon powiadamia o nowych wersjach | ✅ |
| 4.0.3 | Obrót telefonu niczego już nie gubi | ✅ |
| 4.0.4 | 404: nie znaleziono nowości | ✅ |
| 4.0.5 | Program już się nie zawiesza | ✅ |
| 4.0.6 | Dema zostają na zewnątrz i mają własne pole wyboru | ✅ |
| 4.0.7 | Steam Ladder: przełącznik dla patronów i cały ranking | ✅ |
| 4.0.8 | Nowy język: chorwacki | ✅ |
| 4.0.9 | Nowy język: słowacki | ✅ |
| 4.1.0 | Nowy język: litewski | ✅ |
| 4.1.1 | Nowy język: słoweński | ✅ |
| 4.1.2 | Nowy język: łotewski | ✅ |
| 4.1.3 | Nowy język: estoński | ✅ |
| 4.1.4 | Nowy język: irlandzki | ✅ |
