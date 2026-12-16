# Dziennik zmian

> 🌍 [English](../../../CHANGELOG.md) · Polski

Wszystkie istotne zmiany w tym projekcie są dokumentowane w tym pliku. Format jest zgodny z [Keep a Changelog](https://keepachangelog.com/pl/1.1.0/), a projekt stosuje [wersjonowanie semantyczne](https://semver.org/lang/pl/).

## [2.7.2] – 2026-12-16

### Naprawiono – czyste pakiety Windows, prawdziwe liczby osiągnięć i poprawny numer wersji
- **Python i Flutter już się nie nadpisują:** oba instalatory używały tego samego AppId, folderu i nazwy skrótu; instalacja jednego zastępowała drugi, a skrót mógł uruchomić złą aplikację. Edycja Python ma teraz własny AppId, folder i skrót *Steam Idle Automation (Python)*; edycja Flutter instaluje się jako *Steam Idle Automation (Flutter)* i usuwa pozostałości Pythona ze swojego folderu.
- **Jasne nazwy plików:** `…-Flutter-Setup.exe`, `…-Flutter-Portable.zip`, `…-Python-Setup.exe` i `…-Python-Portable.exe`.
- **Liczby osiągnięć ładują się dla całej biblioteki:** aplikacja Flutter pytała Steam o każdą grę osobno (ok. 1800 zapytań naraz); Steam ograniczał większość i te gry zostawały *otwarte (?)*. Teraz pyta o 100 gier na zapytanie jak aplikacja Python, ponawia ograniczone zapytania z przerwą i rozpoznaje gry bez osiągnięć (serwery dedykowane, narzędzia).
- **Poprawna wersja wszędzie:** tytuł okna i pasek boczny pokazywały na sztywno *v2.2* / *v2.3*; wersja pochodzi teraz z jednej stałej.
- **Testy:** 2 nowe testy Flutter (`ach_counts_test.dart`), łącznie 43.

## [2.7.1] – 2026-12-16

### Naprawiono – przebieg osiągnięć zawieszał się na grze odrzucanej przez Steam
- Jeśli Steam odmówi uruchomienia gry dla osiągnięć (np. *SteamAPI_InitFlat failed (code=1)*), aplikacja Flutter nie ponawia już tej gry w nieskończoność. Jest pomijana do końca przebiegu, kolejka przechodzi do następnej gry, a czytelny komunikat podaje typowe przyczyny (gra jest otwarta, wypożyczona przez Family Sharing lub brak licencji).

## [2.7.0] – 2026-12-15

### Dodano – Aplikacja Python: kolejność listy, karty statusu i klikalne kafelki w Free Packages
- **Kolejność listy** z tymi samymi 8 opcjami co w aplikacji Flutter: osiągnięcia (najwięcej/najmniej najpierw), nazwa A–Z / Z–A, AppID (najnowsze/najstarsze najpierw), status i losowo. Sortuje tylko to, co już wczytano – bez nowego skanu sklepu.
- **Karty statusu** nad tabelą Free Packages: *Wszystkie*, *Otwarte*, *Dodane* i *Pominięte*, każda z liczbą.
- **Klikalne kafelki:** *Trafienia* pokazuje wszystko, *Dodane* przechodzi do dodanych, *Pozostały czas* do otwartych.
- **Osobna kolejność skanu sklepu** (trafność, najnowsze, najlepsze recenzje), zapisywana jako `free_store_sort_by`. Stare ustawienia przenoszą się automatycznie, więc obie aplikacje rozumieją `free_sort_by` tak samo (kolejność listy).
- **Zapis zachowuje ustawienia drugiej aplikacji:** aplikacja Python nie usuwa już przy zapisie `config.json` kluczy znanych tylko aplikacji Flutter.
- **Testy:** 8 nowych testów (`test_free_view.py`), łącznie 154 testy Python.

## [2.6.0] – 2026-12-15

### Dodano – aplikacja Flutter po angielsku i niemiecku z wyborem języka
- **Wybór języka** w Ustawienia › Motywy: *Automatycznie (system)*, *Deutsch* lub *English*. Zmiana działa od razu, bez restartu, i jest zapisywana jako `language` w `config.json` (ten sam klucz co w aplikacji Python).
- **Automatycznie** dopasowuje się do języka systemu jak aplikacja Python: system niemiecki → niemiecki, każdy inny język → angielski.
- **Wszystko przetłumaczone:** około 430 tekstów – menu, przyciski, tabele, okna dialogowe, komunikaty, wiersze stanu, teksty objaśniające i okno zalet i wad. Statusy pakietów zapisane po niemiecku oraz komunikaty skanu sklepu też pokazują się w wybranym języku.
- **Testy:** 6 nowych testów (`l10n_test.dart`), w tym cała aplikacja po angielsku na wszystkich kartach bez przepełnień i powrót do niemieckiego w ustawieniach.

## [2.5.0] – 2026-12-15

### Dodano – Flutter: menu prawego przycisku, pełna lista pominiętych, teksty objaśniające, własny folder danych i kolejność skanu sklepu
- **Menu prawego przycisku** w tabelach czasu gry, osiągnięć i Free Packages: idluj teraz / zatrzymaj, odblokuj osiągnięcia teraz (z potwierdzeniem), wróć do kolejki, odbierz teraz, pomiń / przestań pomijać, otwórz stronę Steam, kopiuj AppID/SubID.
- **Lista pominiętych jak w aplikacji Python:** kategorie (ręcznie, odrzucone, brak gry podstawowej, brak darmowego SubID, już posiadane), wyszukiwanie po nazwie/AppID/SubID, otwórz stronę Steam, odblokuj i **Ponów wszystkie odrzucone**.
- **Teksty objaśniające:** aktywny tryb biblioteki (klucz API lub lokalny), okno **Zalety i wady** obu trybów, tekst na żywo dla trybu czasu gry (cel / na przebieg / bez końca) i podgląd tempa osiągnięć.
- **Własny folder danych:** wybór lokalizacji (Dokumenty, AppData, Portable, **własny folder**) teraz naprawdę działa i jest wspólny z aplikacją Python (`location.json`). Przy zmianie kopiowane są konfiguracja, postęp, historia Free Packages i pamięć podręczna; oryginały zostają.
- **Skan sklepu:** osobna kolejność (trafność, najnowsze, najlepiej oceniane) i opcjonalne hasło wyszukiwania (`free_search_term`, ten sam klucz co w aplikacji Python).
- **Testy:** 8 nowych testów (`stage2_test.dart`) oraz kontrole interfejsu dla menu kontekstowego, listy pominiętych i okna zalet/wad.

## [2.4.0] – 2026-12-15

### Poprawiono – Flutter: ustawienia, które były tylko zapisywane, teraz naprawdę działają (pipeline, partia, przerwy, czuwanie, auto-odświeżanie, czyszczenie) + potwierdzenia, „Pokaż listę” i „Sprawdź sesję”
- **Kolejka czasu gry działa dalej:** gdy gry się kończą, następne z kolejki startują automatycznie aż do opróżnienia kolejki (wcześniej przebieg mógł stanąć po pierwszej rundzie). Gry, które już osiągnęły cel, są oznaczane jako ukończone zamiast działać bez końca.
- **„Czuwanie / czekaj na nowe gry”** jest teraz respektowane: włączone = czeka na nowe gry, wyłączone = przebieg kończy się, gdy wszystko gotowe.
- **Auto-odświeżanie (min)** przeładowuje w tle bibliotekę Steam podczas przebiegu; nowe gry trafiają do kolejki, uruchomione gry nigdy nie są przerywane (także przy zapisywaniu ustawień).
- **Automatyczne czyszczenie resztek Steam** działa teraz po zakończeniu przebiegu czasu gry lub osiągnięć.
- **Pipeline Free Packages:** Odbierz → Przeładuj → Osiągnięcia → Czas gry → Pętla działa teraz według 5 przełączników; **Rozmiar partii** (0 = bez przerwy), **Przerwa między zapytaniami** i **Cooldown (min)** zastępują stałe wartości; linia informacyjna pokazuje powód i odliczanie między rundami.
- **Potwierdzenia** przed odblokowaniem osiągnięć, zresetowaniem postępu, restartem Steam i zamknięciem aplikacji, gdy gry działają.
- **„Pokaż listę”** (karty czasu gry i osiągnięć) pokazuje wszystkie otwarte gry z czasem gry/czasem działania lub otwartymi osiągnięciami oraz szacowany łączny czas.
- **„Sprawdź sesję”** w ustawieniach Free Packages sprawdza, czy ciasteczka logowania Steam są nadal ważne.
- **Testy:** 10 nowych testów (`run_control_test.dart`) oraz kontrole interfejsu dla okna listy i potwierdzenia.

## [2.3.1] – 2026-12-15

### Poprawiono – lista Free Packages: osiągnięcia, sortowanie, powód pauzy, nazwy, AppID i zaznaczenie
- **Liczba osiągnięć zamiast kresek:** nieznane liczby są automatycznie uzupełniane w tle – z kluczem API przez szybkie zapytanie zbiorcze, bez klucza przez publiczny endpoint Steam dla każdej gry. Gry bez odpowiedzi są sprawdzane ponownie zamiast zapisywać fałszywe `0`. `…` = wczytywanie, `—` = naprawdę brak osiągnięć.
- **Ścisłe sortowanie:** wszystkie 8 opcji sortuje dokładnie tak, jak wybrano (bez ukrytego „otwarte najpierw”); nazwy bez rozróżniania wielkości liter i bez początkowych cudzysłowów/symboli; nieznane liczby zawsze na końcu.
- **Powód pauzy:** linia informacyjna nad listą wyjaśnia, dlaczego skan sklepu (limit HTTP 429, błąd serwera lub sieci) albo Auto-Claim (limit Steam ok. 50 nowych darmowych licencji na godzinę, wygasłe logowanie) jest wstrzymany – z odliczaniem.
- **Czyste nazwy:** encje HTML takie jak `&amp;`, `&quot;` i `&#39;` są dekodowane i jednorazowo naprawiane w `free_cache.json`.
- **Kolumna AppID i zaznaczenie:** nowa kolumna AppID (SubID w podpowiedzi); kliknięcie od razu zaznacza wiersz, dwuklik otwiera stronę w Steam Store, kliknięcie paska bocznego, górnego paska lub ustawień usuwa zaznaczenie.
- **CI:** testy Flutter działają teraz także przy każdym pull requeście (końce linii źródeł Flutter z powrotem na LF).

## [2.3.0] – 2026-12-15

### Dodano – Statystyki na żywo Free Packages, filtry skanowania nad listą i 8 opcji sortowania
- **Ustawienia skanowania i presety bezpośrednio nad listą Free Packages (`main.dart`, `free_packages.dart`):** Szybkie presety, 6 filtrów typów i 3 filtry funkcji w zwijanym pasku zapisywanym na żywo i przekazywanym do Steam Store.
- **Statystyki i podsumowanie na żywo:** Klikalne karty KPI (**Załadowane**, **Otwarte**, **Dodane**, **Pominięte**, **ETA**), pasek postępu (`%` + faza) i zakładki statusu.
- **8 opcji sortowania + podświetlenie wiersza:** Sortowanie na żywo (Osiągnięcia ↓/↑, Nazwa A–Z/Z–A, AppID ↓/↑, Status, Losowo + tasowanie), zapisane w `free_sort_by`.

## [2.2.0] – 2026-12-15

### Dodano – Pamięć podręczna okładek w Dokumentach, pełny dziennik debugowania, wszystkie ustawienia i instalator Windows Flutter
- **Trwała pamięć podręczna okładek w `Documents/Steam Idle Automation/cover_cache/`:** 3 tryby (**Wyłączony** · **Tylko posiadane gry** · **Wszystkie z Darmowymi pakietami**), statystyki na żywo i przycisk **🔄 Odśwież zacięte obrazy**.
- **Pełny 3-poziomowy dziennik debugowania (`debug_log.dart`):** globalne przechwytywanie awarii z maskowaniem sekretów, podsumowanie ustawień w nagłówku, przełącznik **DEBUG w oknie**, otwieranie folderu i kopiowanie.
- **100 % ustawień ze starej aplikacji + automatyczny instalator Windows (`flutter-setup.exe`) i przenośny ZIP w GitHub Releases.**

## [2.1.0] – 2026-12-15

### 100 % parytetu funkcji i pełny zestaw testów regresyjnych dla Flutter + Dart
- **Niezależne zatrzymywanie + ⏸ Standby + ostrzeżenie puli 32/32:** `stopOwner()` oddziela Czas gry od Osiągnięć, z automatycznym wybudzaniem po 2,5 s.
- **Pełna obsługa lokalnych plików VDF bez klucza API (`appinfo.vdf`, `loginusers.vdf`, `localconfig.vdf`):** prawdziwe nazwy gier i lokalny czas gry.
- **Wszystkie 7 sortowań Osiągnięć + kompletny silnik Darmowych pakietów + adaptacyjne ETA + 3-poziomowy dziennik debugowania + czyszczenie/restart Steam + zawsze ciemny pasek tytułu Win11:** losowa głęboka sonda + 3× auto-skip, import SubID ze SteamDB, odblokowywanie pominiętych, odświeżanie sesji 24h, maskowanie sekretów i 12 automatycznych testów regresyjnych.

## [2.0.0] – 2026-12-15

### Dodano – Natywna edycja desktopowa 100 % Flutter + Dart (`flutter_preview/`)
- **Nowoczesny interfejs Flutter z 3 motywami przełączanymi na żywo:** **Steam Neon**, **Arcade Trophy** i **Minimal Studio**, kompaktowe tabele 38 px z dyskową pamięcią podręczną okładek Steam (`cover_cache.dart`), **MSI Afterburner OSD-Safe-Zone** oraz animacje tła wstrzymywane po zminimalizowaniu.
- **Silnik Steam w 100 % w Dart (`steam_worker.exe`):** Natywny worker `dart:ffi` dla czasu gry i osiągnięć (`ISteamUserStats`) ze wspólną pulą 32 slotów, pełna biblioteka Steam Web API + `packageinfo.vdf` z rzeczywistymi statystykami osiągnięć, Darmowe pakiety ze skanowaniem na żywo, przesyłaniem w czasie rzeczywistym, logowaniem Mini-Browser CDP i czyszczeniem Steam.

## [1.2.1] – 2026-12-14

### Poprawiono
- **Przebijanie kliknięcia przycisku zamknięcia (X) na zmaksymalizowane okno pod spodem w Windows 10/11 HiDPI i przy wielu monitorach (`src/steam_idle/app.py`):**
  - Włączono natywne **Per-Monitor V2 DPI Awareness** w Windows przed utworzeniem `tk.Tk()` oraz skalowanie geometrii okna i wysokości wierszy (`get_ui_scale()`), co usuwa błąd hit-testu w prawym górnym rogu (zamykanie zmaksymalizowanej przeglądarki pod spodem) i zapewnia ostry obraz na ekranach 4K.
  - Dodano blokadę ponownego wejścia (`_closing`) oraz opóźnienie `root.destroy()` o 50 ms w `on_close()`, aby Windows zdążył zakończyć cykl `WM_NCLBUTTONUP`.

## [1.2.0] – 2026-12-14

### Dodano i ulepszono
- **Przekazywanie w czasie rzeczywistym z Darmowych pakietów do Czasu gry i Osiągnięć (`src/steam_idle/app.py`, `src/steam_idle/i18n.py`):**
  - Każdy pakiet odebrany przez wątek **🎁 Free Packages** (ciągły pipeline, wczesna sonda cooldownu lub pojedyncze dodanie prawym przyciskiem myszy) trafia **natychmiast w czasie rzeczywistym (0 ms)** do list, liczników i ETA trybów **⏱ Playtime** oraz **🏆 Achievements** – nawet w stanie bezczynności, bez czekania na pamięć podręczną Steam Web API.
  - Aktywne harmonogramy dodają nową grę bezpośrednio do kolejki na żywo (z zachowaniem aktywnego sortowania Osiągnięć), a harmonogramy w trybie **⏸ Standby** budzą się automatycznie po krótkim 2,5-sekundowym opóźnieniu na synchronizację licencji w lokalnym kliencie Steam.
  - `_merge_live_library()` chroni świeżo dodane gry przed opóźnionymi odpowiedziami Steam Web API, a importy samych SubID automatycznie planują odświeżenie w tle.

## [1.1.0] – 2026-12-14

### Dodano i Ulepszono
- **Ciemny pasek tytułu Windows 10/11 nawet bez fokusu (`src/steam_idle/app.py`):** Natywne atrybuty DWM (`DWMWA_USE_IMMERSIVE_DARK_MODE`, `DWMWA_CAPTION_COLOR = #171a21`) dla okna głównego i wszystkich okien dialogowych.
- **Czyste listy rozwijane bez trwałego niebieskiego zaznaczenia (`src/steam_idle/app.py`):** Dopasowane kolory zaznaczenia `TCombobox` i automatyczne czyszczenie zaznaczenia po wyborze.
- **Pojedyncze uruchamianie / dodawanie prawym przyciskiem we wszystkich 3 trybach (`app.py`, `scheduler.py`):** **⏱ Czas gry**, **🏆 Osiągnięcia** i **🎁 Free Packages**.

## [1.0.0] – 2026-12-14

### Dodano – Pierwsze stabilne wydanie wieloplatformowe (Windows x64, macOS Apple Silicon ARM64, Linux x86_64 i ARM64)
- **Pełna obsługa macOS Apple Silicon (ARM64) oraz Linux (x86_64 + ARM64):**
  - **Wieloplatformowe wykrywanie Steamworks (`steamworks.py`):** automatycznie znajduje i weryfikuje `steam_api64.dll` (Windows PE64), `libsteam_api.dylib` (macOS Mach-O `arm64` / Universal2, w tym wewnątrz pakietów `.app`/`.bundle`) oraz `libsteam_api.so` (Linux ELF64 `x86_64` i `aarch64`).
  - **Foldery Steam, konfiguracja, czyszczenie i logowanie (`library.py`, `config.py`, `cleanup.py`, `steam_login.py`):** obsługa macOS (`~/Library/Application Support/Steam`) i Linuxa (natywny, Flatpak i Snap), restart Steam na macOS/Linux oraz czyszczenie POSIX mini-przeglądarki.
  - **Dopracowanie UI na macOS i Linuxie (`virtual_table.py`, `app.py`, `start.sh`):** prawy klik macOS (`<Button-2>` / `Ctrl+Klik`), płynne przewijanie trackpadem i X11, ikona PNG oraz skrypt `start.sh`.
- **Wieloplatformowe pakowanie i CI na 4 systemach:** generuje `.ico`/`.png`/`.icns` i automatycznie publikuje **8 plików**: Windows (`.exe` portable i instalator), macOS ARM64 (`.dmg`), Linux x86_64 i ARM64 (`.tar.gz` + `install.sh` i `.deb`), ZIP ze źródłami oraz pakiet GHCR.

## [0.27.1] – 2026-12-14

### Naprawiono
- **Tabela Osiągnięć i kolejka startowa są teraz zgodne 1:1 (brak przeskakiwania po uruchomieniu) (`src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Wcześniej gry zapisane w `achievements_done.json` z pozostałymi chronionymi/DLC osiągnięciami były pokazywane na górze jako **`○ otwarte`**, a po starcie pomijane, co powodowało nagłe przeskakiwanie listy.
  - Teraz mają własny status **`✔ sprawdzone (chronione)`** (`ROW_CHECKED`) poniżej naprawdę otwartych gier, dzięki czemu kolejność w tabeli i w kolejce jest identyczna.
- **Menu kontekstowe pod prawym przyciskiem w tabeli (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`):**
  - Prawy klik na sprawdzonej/ukończonej grze w **🏆 Osiągnięcia** pozwala wybrać **↻ Sprawdź ponownie osiągnięcia** (również na żywo w działającej kolejce), obok otwarcia strony Steam i skopiowania AppID.

## [0.27.0] – 2026-12-14

### Dodano
- **Konfigurowalna kolejność podglądu i odblokowywania osiągnięć (`src/steam_idle/config.py`, `src/steam_idle/scheduler.py`, `src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Nowa lista **Kolejność** bezpośrednio nad tabelą **🏆 Osiągnięcia** (zsynchronizowana w **Ustawienia → Dodatki**), zapisywana jako `achievements_order` w `config.json`, z **7 trybami sortowania**:
    - **📈 Postęp (najbliżej 100 %)** *(domyślnie)*
    - **🏆 Najwięcej osiągnięć najpierw (malejąco)**
    - **🏆 Najmniej osiągnięć najpierw (rosnąco)**
    - **🎯 Najwięcej otwartych osiągnięć najpierw**
    - **🔤 Nazwa (A → Z)** oraz **🔤 Nazwa (Z → A)**
    - **🎲 Losowo** – stabilne przy odświeżaniu, z przyciskiem **🔀 Wymieszaj ponownie**
  - **Zmiana kolejności na żywo i pełna synchronizacja:** Zmiana trybu natychmiast aktualizuje tabelę, podgląd kolejki i każdą **aktualnie działającą** kolejkę osiągnięć (`Scheduler.reorder_pending`) bez przerywania aktywnych gier.

## [0.26.2] – 2026-12-14

### Naprawiono
- **Nieudane losowe testy i sondy cooldownu natychmiast wracają na swoje oryginalne miejsce (koniec z zablokowanymi zielonymi wierszami) (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Wcześniej losowe sondy w `run_deep_sanity_probe()` ustawiały status `CLAIM_CLAIMING` (przypięte na górze na zielono) i nie resetowały go po niepowodzeniu, przez co odrzucone pakiety gromadziły się na szczycie listy.
  - Teraz nieudane losowe sondy (`CLAIM_ERROR` / `CLAIM_RATE_LIMITED`) oraz sondy cooldownu w tle natychmiast emitują `waiting`, przywracając każdy pakiet dokładnie na jego pierwotną posortowaną pozycję (`○ Oczekuje`).
  - Wyeliminowano wyścig między wątkiem roboczym a interfejsem w `_upsert_free_row(..., update_state=False)` oraz dodano czyszczenie pozostałych stanów `CLAIM_CHECKING` / `CLAIM_CLAIMING` po wznowieniu z cooldownu lub zatrzymaniu.
- **Czytelniejsze kolory statusów w tabeli Free Packages (`src/steam_idle/app.py`):**
  - **Bursztynowy (`#f0b429`)** oznacza teraz aktywne żądania (`⏳ Sprawdzanie…` / `▶ Dodawanie…`), natomiast **Zielony (`#a4d007`)** jest zarezerwowany wyłącznie dla pakietów **faktycznie dodanych** (`✔ Dodano`).

## [0.26.1] – 2026-12-14

### Ulepszono
- **Losowy test w całym katalogu chroniący przed blokami 3+ zablokowanych pakietów (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Przed ogłoszeniem cooldownu po 3 kolejnych błędach `HTTP 500` sprawdza do **2 nowych losowych pakietów z całej listy** (sukces dowodzi braku cooldownu i automatycznie pomija cały zablokowany blok po 3×); sondy cooldownu również losują z całego katalogu.

## [0.26.0] – 2026-12-14

### Dodano
- **Menu kontekstowe pod prawym przyciskiem myszy do ręcznego pomijania pakietów (`src/steam_idle/app.py`, `src/steam_idle/virtual_table.py`):**
  - Prawy przycisk na dowolnym wierszu w **🎁 Free Packages** pozwala kliknąć **⏭ Pomiń pakiet** (lub cofnąć), otworzyć stronę Steam lub skopiować AppID/SubID; działa na żywo nawet podczas cooldownu i trafia do kategorii **👤 Pominięto ręcznie** w oknie **`X pominięto ↗`**.

## [0.25.1] – 2026-12-14

### Ulepszono
- **Zawsze widoczne, większe paski przewijania o wysokim kontraście (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`):**
  - Minimalna wysokość suwaka 10 % nawet przy 25 000–100 000+ wierszach, stała szerokość ~19 px w stalowoniebieskim stylu z liniami chwytu, brak ucinania po prawej oraz stały pasek także w zakładce **📜 Dziennik**.

## [0.25.0] – 2026-12-14

### Dodano
- **Automatyczne pomijanie problematycznych darmowych pakietów po 3 potwierdzonych odrzuceniach (`src/steam_idle/freepackages.py`):**
  - Gdy pojedynczy pakiet zostanie odrzucony 3× poza prawdziwym cooldownem (potwierdzone udanym dodaniem kolejnego pakietu, np. blokada regionalna `HTTP 500`, konfigurowalne w **Ustawienia → Free Packages**), jest automatycznie pomijany, a sondy cooldownu rotują dalej.
- **Klikalny link «X pominięto ↗» pod «Dodano» (`src/steam_idle/app.py`):**
  - Otwiera szczegółową listę pominiętych pakietów z powodem, kategorią, wyszukiwaniem, podwójnym kliknięciem do sklepu Steam oraz przyciskami **↻ Spróbuj ponownie**.

## [0.24.0] – 2026-12-14

### Dodano
- **Konfigurowalne ciągłe logowanie debugowe (`src/steam_idle/debug_log.py`):**
  - **Trzy poziomy logowania** w **Ustawienia → Dodatki** oraz bezpośrednio na pasku zakładki **📜 Dziennik** (`off` bez pliku, `important` domyślny dla ważnych zdarzeń i błędów, oraz `all` pełny ślad wszystkich podsystemów wraz z `worker --debug`, HTTP, CDP, pulą 32 slotów i wyjątkami).
  - **Jeden ciągły plik z pustymi liniami po każdym restarcie:** Wszystkie wpisy dopisują się ciągle do `steam_idle.log` (bez nadpisywania), dodając **3 puste linie** i nagłówek sesji przy każdym uruchomieniu.
  - **Automatyczne ukrywanie sekretów** (klucz API, `sessionid`, `steamLoginSecure`) oraz ulepszony pasek zakładki **📜 Dziennik** (otwieranie pliku/folderu, podgląd debug na żywo, rozmiar pliku i czyszczenie).

## [0.23.1] – 2026-12-14

### Naprawiono
- **Pobieranie ciasteczek z Mini-Przeglądarki w Microsoft Edge na Windows 11 (`src/steam_idle/steam_login.py`):**
  - Naprawia przedwczesne anulowanie przez mechanizm relaunch Edge (`--edge-skip-compat-layer-relaunch`), monitoruje stan okna przez CDP, zamyka czysto przez `Browser.close` (bez osieroconych procesów) i kieruje na stronę główną Steam zamiast `/account/licenses/`.

## [0.23.0] – 2026-12-14

### Dodano
- **Wbudowany mini-przeglądarkowy login Steam i automatyczne odnawianie sesji 24 h (`src/steam_idle/steam_login.py`):**
  - **Przycisk jednego kliknięcia `🌐 Steam Login`** w **🎁 Free Packages** i **Ustawieniach** – koniec z ręcznym kopiowaniem `sessionid` i `steamLoginSecure` przez F12!
  - Otwiera czyste okno mini-przeglądarki (Edge/Chrome/Brave) na `store.steampowered.com/login/` z odizolowanym profilem (`steam_login_profile`), automatycznie pobiera i weryfikuje oba ciasteczka oraz zamyka okno.
  - **Automatyczne nocne odnawianie 24 h:** Po zaznaczeniu „Zapamiętaj mnie” pipeline w tle (`--headless=new`) odnawia wygasłe tokeny bez przerywania pracy. Dodano przycisk usuwania profilu.

## [0.22.0] – 2026-12-14

### Dodano
- **Podświetlanie wiersza kliknięciem i dwuklik otwierający stronę Steam (`VirtualTable`):**
  - Kliknięcie wiersza w **🎁 Free Packages**, **⏱ Czas gry** lub **🏆 Osiągnięcia** podświetla cały wiersz (`#2e5c8a`) i utrzymuje zaznaczenie na wybranej grze podczas przewijania i sortowania.
  - Dwuklik (lub `Enter`) otwiera stronę gry/pakietu w sklepie Steam (`/app/<appid>/` lub `/sub/<subid>/`).

### Naprawiono
- **Awaria `UnicodeEncodeError: 'charmap'` w pliku `.exe` (`entry.py` i `worker.py`):** Wymuszono UTF-8 (`errors="replace"`) dla `stdout`/`stderr`, dzięki czemu osiągnięcia z Unicode/emoji nie wywołują już okna błędu PyInstaller.
- **Pełne 100 % pokrycia katalogu Free Packages:** Deterministyczne stronicowanie `Released_DESC` usuwa 15–35 % duplikatów z sortowania Trafność i automatycznie uzupełnia starsze niepełne pamięci podręczne.
- **Nieblokujące powiadomienie o wygasłej sesji w nocy i odświeżanie `sessionid`:** Ponowna weryfikacja `verify_session()` przed zatrzymaniem i ostrzeżenie w pasku bez blokowania okna.

## [0.21.0] – 2026-12-14

### Naprawiono
- **Skanowanie Free Packages nie zatrzymuje się już po kilku tysiącach pozycji (`src/steam_idle/freepackages.py`):**
  - **Automatyczne wznawianie po `HTTP 429` z odliczaniem na żywo:** Natychmiast zapisuje pamięć podręczną, adaptacyjnie zwalnia tempo (`0,4 s` bazowo), cierpliwie przeczekuje limit Steam (`15 s → 30 s → 60 s …`) z odliczaniem na żywo i skanuje do 100 %.
  - **Odzyskiwanie po `5xx`, `IncompleteRead` i pustych stronach:** Obsługuje `http.client.HTTPException`, automatycznie ponawia przejściowe błędy sieci/JSON oraz puste strony w środku katalogu bez cichego przerywania.

## [0.20.0] – 2026-12-14

### Dodano
- **Automatyczne odświeżanie (przy starcie i w trakcie) + Tryb czuwania / pauzy dla nowych gier:**
  - **Świeża biblioteka przy starcie:** Kliknięcie **▶ Start** w **⏱ Czas gry** lub **🏆 Osiągnięcia** zawsze najpierw odświeża bibliotekę Steam (wraz z postępem osiągnięć).
  - **Okresowe odświeżanie w tle (`auto_refresh_minutes`, domyślnie `3 min`, `0 = wył.`):** Podczas działania lub czuwania biblioteka odświeża się w tle i od razu dopisuje nowe gry do kolejki.
  - **Natychmiastowe wybudzanie z Free Packages:** Gdy **🎁 Free Packages** odbierze nowe gry, automatyczne odświeżenie od razu wybudza **🏆 Osiągnięcia** i **⏱ Czas gry**.
  - **Tryb czuwania / pauzy (`watch_for_new_games`, domyślnie włączony):** Po ukończeniu wszystkich otwartych gier tryb przechodzi w **⏸ Standby** (bursztynowa plakietka + odliczanie) i czeka na nowe gry aż do ręcznego **■ Stop**. **Odśwież** działa teraz także w trakcie pracy.

## [0.19.0] – 2026-12-14

### Dodano
- **Wirtualizowane pełne tabele (`src/steam_idle/virtual_table.py`) – WSZYSTKIE pakiety przewijane płynnie w 60 FPS:**
  - **🎁 Free Packages:** Całkowicie usunięto dawny limit 450 widocznych wierszy. Każdy wczytany i zaimportowany pakiet (10 000–66 000+ pozycji) znajduje się teraz na przewijanej liście – Aktywne → wszystkie Oczekujące → wszystkie Dodane/Pominięte → wszystkie Posiadane – z nową kolumną pozycji **`#`** oraz wskaźnikiem widocznego zakresu na żywo.
  - **⏱ Czas gry i 🏆 Osiągnięcia:** Główna tabela biblioteki również korzysta z `VirtualTable`, zachowując płynność przy ponad 10 000 tytułów.
  - **Pamięć podręczna posiadanych tytułów:** Odczyty `packageinfo.vdf` są buforowane przez 30 s, dzięki czemu strumieniowanie ponad 66 000 pakietów nie zacina interfejsu.

## [0.18.0] – 2026-12-14

### Dodano
- **Adaptacyjne ETA we wszystkich 3 trybach (`eta.py` + `eta_stats.json`):**
  - **⏱ Czas gry:** Pozostały czas i przewidywana godzina/data zakończenia przed startem i na żywo (z uwzględnieniem wspólnej puli 32 slotów lub `∞`).
  - **🏆 Osiągnięcia:** Wyliczane z liczby otwartych osiągnięć, opóźnienia i zmierzonego narzutu na grę (`wstępne` → `uczy się` → `dokładne`).
  - **🎁 Free Packages:** Dedykowana karta **ETA** ze wstępnym szacunkiem, ochroną przed skokiem w pierwszych 90 s i wielodniowym uczeniem rytmu zapisywanym w `eta_stats.json` + ETA skanowania na żywo.

## [0.17.0] – 2026-12-13

### Dodano
- **Wspólna pula 32 slotów (`SteamSlotPool`) i niezależny start/stop:** **⏱ Czas gry**, **🏆 Osiągnięcia** i **🎁 Free Packages** można teraz uruchamiać i zatrzymywać osobno, z ostrzeżeniem na żywo przy `32 / 32`, że kolejne prawdziwe gry nie będą zliczać czasu.
- **Maks. godzin na przebieg `0 = wył.` i tryb nieskończony (`∞`):** Przy `0` działa tylko docelowy czas gry; przy obu wartościach `0` gry działają bez końca do ręcznego zatrzymania (z ostrzeżeniem).
- **Strumieniowanie na żywo WSZYSTKICH Free Packages + pamięć podręczna (`free_cache.json`):** Koniec z limitem 250 i `x/50` – pobiera, sortuje na żywo i zapisuje wszystkie pakiety w Dokumentach.

### Zmieniono
- **Usunięto stare pole „Odblokuj osiągnięcia“ z Ustawienia → Dodatki.**

## [0.16.0] – 2026-12-13

### Dodano
- **Automatyczny test zakończenia cooldownu (`free_cooldown_probe_enabled`, domyślnie co 60 s):**
  - Okresowo sprawdza pierwszy odrzucony pakiet podczas ruchomego limitu 50/godz. Steam i wznawia od razu po zwolnieniu limitu zamiast czekać pełne 61 minut.
- **Bezstratny restart od początku listy po cooldownie:** Wszystkie gry odrzucone podczas cooldownu są zachowywane i ponawiane od samego początku listy malejąco według liczby osiągnięć.

### Zmieniono
- **🎁 Free Packages przeniesione do Przeglądu (`⏱` / `🏆` / `🎁`):** Bardziej zwarty przegląd i filtry wyszukiwania; sesja webowa oraz ustawienia potoku przeniesione do **Ustawień**.

## [0.15.0] – 2026-12-13

### Dodano
- **Szczegółowy podgląd na żywo w 🎁 Darmowe pakiety:** 6-kolumnowa kolorowa tabela z powodem/szczegółem, pasek postępu i baner cooldownu.
- **Sortowanie `🏆 Najwięcej osiągnięć najpierw`:** pobiera dokładną liczbę osiągnięć i sortuje malejąco.
- **Przycisk ✔ Testuj sesję:** weryfikuje `sessionid` i `steamLoginSecure` na `store.steampowered.com/account/licenses/`.

### Naprawiono
- **Prawdziwa obsługa `CookieJar`:** naprawiono pętlę przekierowań 302 blokującą odczyt `AddFreeLicense(subid)`.
- **Niezawodne wykrywanie cooldownu (50/godz.):** rozpoznaje HTTP 429, kody 53/84 oraz 3 kolejne odrzucenia bez trwałego zapisywania ich w `claimed_free.json`.

## [0.14.0] – 2026-12-13

### Dodano
- **Zakładka 🎁 Darmowe pakiety i auto-pipeline (działa w tle bez pauzowania jak karta przeglądarki):**
  - Szczegółowe wyszukiwanie w sklepie Steam z presetami (**WSZYSTKIE**, **Bez dem**, **Bez dem + osiągnięcia**, **Gry + osiągnięcia**), filtrami typów, słowem kluczowym i podglądem.
  - Import list/skryptów ze **SteamDB** (`steamdb.info/freepackages/`) z automatycznym pomijaniem posiadanych pakietów przez `packageinfo.vdf`.
  - Łączy **1. Dodawanie darmowych pakietów (limit 50/godz. + automatyczna przerwa) → 2. Odświeżenie biblioteki → 3. Osiągnięcia → 4. Czas gry** z opcjonalną pętlą ciągłą; ciasteczka domyślnie tylko w RAM.

## [0.13.0] – 2026-12-13

### Dodano
- **Automatyczne czyszczenie pozostałości Steam (`cleanup_steam_leftovers`, domyślnie włączone):** po zakończeniu niezainstalowanej gry usuwa pusty folder `steamapps/shadercache/<appid>` (0 plików) i osierocony klucz rejestru `HKCU\Software\Valve\Steam\Apps\<appid>`, nie ruszając zainstalowanych gier.
- **Przyciski konserwacji w Ustawieniach:** **🧹 Wyczyść pozostałości Steam teraz** oraz **🔄 Uruchom ponownie Steam** (bez wylogowywania, aby natychmiast zresetować tymczasowy status «zainstalowane»).
- Czytelna wskazówka na pulpicie, w ustawieniach i w dzienniku, że niezainstalowane gry zajmują 0 bajtów i po restarcie Steam wracają do «Zainstaluj».

### Zmieniono
- Procesy w tle nie ustawiają już `SteamOverlayGameId`, dzięki czemu nakładka Steam nie podłącza się niepotrzebnie.

## [0.12.0] – 2026-12-13

### Dodano
- **Opcjonalny klucz API i SteamID64 (działa od razu bez konfiguracji):**
  - Bez klucza Steam Web API aplikacja automatycznie wykrywa aktywne konto z `config/loginusers.vdf` (lub `userdata/`), wczytuje całą bibliotekę z lokalnego klienta Steam i odczytuje zapisane osiągnięcia z `appcache/stats/*.bin` w <1 s.
  - Z kluczem API pozostaje aktywny **tryb hybrydowy** (Web API + lokalna pamięć podręczna) zapewniający dokładne czasy z chmury i pełne liczby osiągnięć.
- Wskaźnik **aktywnego trybu**, okno **ℹ️ Zalety i wady** w Ustawieniach oraz tabela porównawcza w `README.md`.

### Zmieniono
- Pierwsze uruchomienie bez klucza API nie wymusza już otwarcia zakładki Ustawienia – lokalna biblioteka ładuje się od razu.

## [0.11.0] – 2026-12-13

### Dodano
- Oddzielne ustawienie **Gry jednocześnie (1–32)** dla trybu osiągnięć (`achievements_max_parallel`, domyślnie: **1**), całkowicie niezależne od limitu czasu gry.
- Podgląd na żywo, okno potwierdzenia i kafelek **Uruchomione** pokazują teraz dedykowany limit dla osiągnięć.

## [0.10.1] – 2026-12-13

### Naprawiono
- Kliknięcie **Start** w widoku **🏆 Osiągnięcia** uruchamia teraz bezpośrednio tryb osiągnięć (zamiast wracać do czasu gry), a etykieta przycisku dopasowuje się automatycznie.
- Dodano podgląd na żywo w **Ustawienia → Tempo osiągnięć**, aby od razu było jasne działanie `Maks. na grę (0 = wszystkie)` i `Odstęp (sek.)`.
- Zbieranie czasu z włączonymi osiągnięciami pomija teraz gry bez otwartych osiągnięć, a osiągnięcia chronione po stronie serwera nie blokują już trwale ukończenia.

## [0.10.0] – 2026-12-13

### Dodano
- Pełny **przegląd osiągnięć** obok przeglądu godzin gry z przełącznikiem bezpośrednio na karcie Przegląd (**⏱ Czas gry** | **🏆 Osiągnięcia**):
  - Pokazuje całą bibliotekę (uruchomione, z otwartymi osiągnięciami, ukończone w 100%, bez osiągnięć, wykluczone i odfiltrowane) wraz z `odblokowane / łącznie`, paskiem postępu i statusem.
  - Ogólny pasek postępu osiągnięć pobierany w tle przez zbiorcze API Steam (`GetTopAchievementsForGames`) z aktualizacją na żywo przy każdym odblokowaniu.
- **Pokaż listę** dostosowuje się teraz do aktywnego trybu widoku (kolejka godzin lub gry z otwartymi osiągnięciami).

### Zmieniono
- Tryb **🏆 Tylko osiągnięcia** automatycznie pomija gry ukończone już w 100% (oraz z 0 osiągnięć) bez zbędnego uruchamiania workerów i przełącza widok na **🏆 Osiągnięcia**.

## [0.9.0] – 2026-12-13

### Dodano
- Regulacja tempa odblokowywania osiągnięć (zarówno w trybie **Tylko osiągnięcia**, jak i podczas zbierania czasu):
  - **Maks. na grę** (`--achievements-max`, `0 = wszystkie`): ogranicza liczbę osiągnięć odblokowywanych na grę w jednym przebiegu; gry z pozostałymi osiągnięciami nie są oznaczane jako ukończone w `achievements_done.json`.
  - **Odstęp (sek.)** (`--achievements-delay`, `0 = natychmiast`): czeka określoną liczbę sekund między osiągnięciami i wywołuje `StoreStats()` po każdym z osobna, zapewniając osobne znaczniki czasu przy natychmiastowej reakcji na Stop.
- Wybierany wspólny **Folder danych** w Ustawieniach (domyślnie: `Documents\Steam Idle Automation` – wspólny dla Instalatora, Portable `.exe` i wersji ze źródeł): **Dokumenty (wspólny)**, **Obok programu (portable)**, **AppData** lub **Własny folder…** z przyciskami **Przeglądaj** i **Otwórz** oraz automatycznym importem istniejących plików.

### Zmieniono
- Zakładka Ustawienia jest teraz przewijana, dzięki czemu przyciski Zapisz i Resetuj są zawsze dostępne na mniejszych ekranach i przy wysokim skalowaniu DPI.

## [0.8.2] – 2026-12-13

### Naprawiono
- Osiągnięcia działają teraz również z kopiami `steam_api64.dll` z SDK 1.35–1.49, które nie eksportują `SteamAPI_SteamUserStats_v011` ani `SteamUserStats()`: wrapper pobiera teraz `ISteamUserStats` przez `SteamClient()` → `SteamAPI_ISteamClient_GetISteamUserStats` z dokładną wersją ABI wykrytą na podstawie eksportów DLL.
- `load_stats()` czeka teraz, aż faktyczny stan osiągnięć użytkownika zostanie odebrany ze Steam (a nie tylko ich liczba), w razie potrzeby ponawia `StoreStats()` raz po przetworzeniu callbacków i pomija bardzo stare DLL bez płaskiego API podczas automatycznego wyszukiwania.

## [0.8.1] – 2026-12-13

### Naprawiono
- Przepływ wydań Windows uruchamia teraz test weryfikacyjny plików `.exe` przez `python packaging/build.py --smoke-test` (`subprocess.run`) zamiast PowerShell, dzięki czemu wersja portable `.exe` i instalator `Setup.exe` są niezawodnie przesyłane do GitHub Releases.

## [0.8.0] – 2026-12-13

### Dodano
- Lokalny czytnik pamięci podręcznej klienta Steam (`appcache/appinfo.vdf`, `appcache/packageinfo.vdf` i `userdata/<id>/config/localconfig.vdf`): wykrywa darmowe licencje, gry nieuruchamiane lub z niewielkim czasem gry oraz posiadane aplikacje/narzędzia pomijane przez Steam Web API – wraz z rzeczywistym lokalnym czasem gry i danymi o osiągnięciach.
- Gotowe pliki wykonywalne dla Windows – bez konieczności instalowania Pythona:
  - **Portable** (`SteamIdleAutomation-v0.8.0-portable.exe`): pojedynczy samodzielny plik `.exe`, zapisujący ustawienia, postęp i dziennik obok siebie.
  - **Instalator** (`SteamIdleAutomation-v0.8.0-setup.exe`): instalator Inno Setup ze skrótem w menu Start, opcjonalnym skrótem na pulpicie, deinstalatorem i zapisem danych użytkownika w `%APPDATA%\Steam Idle Automation`.
- Automatyczne wyszukiwanie `steam_api64.dll` w zainstalowanych grach Steam (z preferencją dla nowoczesnej 64-bitowej biblioteki DLL z obsługą osiągnięć; ręcznie skopiowana DLL obok programu nadal ma pierwszeństwo).
- Ikona aplikacji (`assets/icon.ico`), lokalny skrypt budowania (`packaging/build.py`) oraz automatyczne kompilacje Windows w GitHub Actions.

### Zmieniono
- Spakowane pliki `.exe` uruchamiają procesy robocze w tle przez `--worker` zamiast `python -m steam_idle.worker`.
- Podsumowanie biblioteki w dzienniku zlicza teraz wszystkie lokalnie wykryte aplikacje i narzędzia, nie tylko zainstalowane.

## [0.7.0] – 2026-12-13

### Dodano
- Więcej źródeł: darmowe licencje (`include_free_sub`), tytuły jeszcze niesprawdzone przez Valve, wszystkie aplikacje/narzędzia/programy zainstalowane w dowolnym folderze biblioteki Steam oraz własne AppID.
- Filtry w przeglądzie: Gry, Darmowe, Aplikacje i narzędzia, Własne AppID oraz wyszukiwanie po nazwie. Uruchamiane są tylko tytuły, które przejdą filtry.
- Przycisk 🔄 Odśwież; biblioteka wczytuje się automatycznie po otwarciu okna.

### Zmieniono
- Przegląd zawsze pokazuje całą bibliotekę: typ, godziny (rozegrane / cel), postęp w procentach i status (działa, czeka, otwarte, ukończone, wykluczone, odfiltrowane) każdego tytułu. Uruchomione tytuły są na górze.
- Ogólny pasek postępu obejmuje teraz całą bibliotekę (wykluczone i odfiltrowane tytuły się nie liczą).

### Naprawiono
- Komunikat o błędzie przy wczytywaniu biblioteki mógł zamknąć okno zamiast się wyświetlić.

## [0.6.0] – 2026-12-13

### Dodano
- Przycisk „🏆 Tylko osiągnięcia”: odblokowuje wszystkie osiągnięcia każdej gry, która je ma, bez nabijania czasu gry. Każda gra jest otwarta tylko kilka sekund, maksymalnie tyle naraz, ile ustawiono. Lista wykluczeń nadal obowiązuje; gry bez osiągnięć są pomijane.
- Osobny plik postępu `achievements_done.json`; lista ukończonych pokazuje odblokowane osiągnięcia dla każdej gry, a dziennik sumę z rundy.
- Opcja workera `--achievements-only`.

## [0.5.0] – 2026-12-13

### Zmieniono
- „Pomijaj powyżej” to teraz **docelowy czas gry**: każda gra działa tylko do lekkiego przekroczenia celu (+6 minut zapasu), np. 12,5 h i cel 13 h → działa 0,6 h. „Godziny na grę” to teraz górny limit jednej rundy.
- Kolejka zaczyna od gier najbliższych celu. Lista pokazuje, jak długo będzie działać każda gra, a szacowany pozostały czas uwzględnia czas każdej gry.
- Gra przerwana przez limit nie jest oznaczana jako ukończona i jest kontynuowana w następnej rundzie.

## [0.4.0] – 2026-12-13

### Dodano
- Podgląd na żywo: tabela uruchomionych gier ze statusem, czasem działania, pozostałym czasem i paskiem postępu; kafelki: uruchomione, oczekujące, ukończone i łączny pozostały czas; ogólny pasek postępu; listy „Następne” i „Ukończone w tej rundzie”.
- Nowoczesny ciemny wygląd z kartami (Przegląd, Ustawienia, Dziennik).

### Zmieniono
- Ustawienia są pogrupowane i opisane; pole testowego AppID jest wyraźnie oznaczone jako tylko dla przycisku Test, a przegląd informuje, że Start automatycznie wczytuje całą bibliotekę.

## [0.3.0] – 2026-12-13

### Dodano
- Interfejs graficzny (`start.bat`): pola na klucz API (ukryty), SteamID64, godziny na grę, liczbę gier jednocześnie, limit godzin, listę wykluczeń, osiągnięcia i język; przyciski Test, Pokaż listę, Start, Stop i Wyczyść listę ukończonych; dziennik na żywo i pasek stanu.
- Wczytywanie biblioteki przez `IPlayerService/GetOwnedGames`, łącznie z uruchamianymi grami free-to-play, z jasnymi komunikatami przy błędnym kluczu lub prywatnym profilu.
- Kolejka do 32 gier jednocześnie, pomijająca gry ukończone, wykluczone i długo grane; postęp w `done.json`, ustawienia w `config.json`.
- Szacowany łączny czas w widoku listy.
- Poprawne zamykanie wszystkich gier po kliknięciu Stop i przy zamykaniu okna.
- Pliki dziennika `steam_idle.log` (interfejs) i `test_worker.log` (skrypt testowy).

## [0.2.0] – 2026-12-13

### Dodano
- Proces w tle `steam_idle.worker`: rejestruje się w Steam z AppID gry przez `steam_api64.dll` (ctypes), działa przez ustalony czas i poprawnie się zamyka.
- Obsługa różnych wersji SDK (`SteamAPI_InitFlat`, `SteamAPI_Init`, `SteamInternal_SteamAPI_Init`; ISteamUserStats v010–v013 i stary dostęp; opcjonalne `RequestCurrentStats`).
- Opcjonalne odblokowanie wszystkich osiągnięć (`--achievements`, domyślnie wyłączone).
- Zatrzymanie przez plik stopu, nadzór procesu nadrzędnego lub Ctrl+C.
- `test_worker.bat`: test podwójnym kliknięciem z AppID 480 (Spacewar) przez 2 minuty.
- Testy automatyczne z udawanymi bibliotekami Steam i proces testowy.

## [0.1.1] – 2026-12-13

### Naprawiono
- Proces wydań pobiera teraz kod zwykłym gitem, ponieważ `actions/checkout` nie obsługuje repozytoriów SHA-256.

## [0.1.0] – 2026-12-13

### Dodano
- Szkielet projektu: README, licencja MIT, `.gitignore`, dziennik zmian.
- Automatyczny proces wydań i pakietów (GitHub Actions).
- Instrukcja instalacji i plan rozwoju.
- Tłumaczenia README i dziennika zmian na 16 języków (`docs/i18n/`).
