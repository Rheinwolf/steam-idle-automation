# Dziennik zmian – Steam Idle Automation (Aplikacja na komputer)

> 🌍 [English](../../CHANGELOG-Python.md) · Polski

Wersja, której tu brakuje, nie zawiera zmian w tym programie.

## [4.1.4] – 2027-01-02

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

## [4.1.3] – 2027-01-02

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

## [4.1.2] – 2027-01-02

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

## [4.1.1] – 2027-01-02

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

## [4.1.0] – 2027-01-02

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

## [4.0.9] – 2027-01-02

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

## [4.0.8] – 2027-01-02

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

## [4.0.7] – 2027-01-02

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +4 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [4.0.6] – 2027-01-02

### Nowość – Dema zostają na zewnątrz i mają własne pole wyboru
- **Aplikacje, narzędzia i dema osobno:** wszędzie tam, gdzie wybierało się je razem, każde ma teraz własne pole. Dema są domyślnie wyłączone, a gdy coś je włączy, pojawia się mała uwaga.
- **Prawdziwe sprawdzenie:** to dane Steam mówią, co jest demem, a nie nazwa. Dopóki dema są wyłączone, żadne nie dostaje czasu gry, niezależnie od sposobu uruchomienia. Tytuły, których Steam nie określa, też czekają, i widać, ile ich jest.
- **Darmowe pakiety:** każdy pakiet jest przed dodaniem sprawdzany, czy to demo.
- **Tests:** +15 (`tests/test_demo_check.py`)

## [4.0.5] – 2027-01-02

### Naprawiono – Program już się nie zawiesza
- **Koniec zastoju:** od wersji 4.0.0 żywy węzeł i wczytywanie obrazków gier mogły czekać na siebie bez końca. Okno się zawieszało, procesor pracował prawie na 100 %, a aplikacja na telefon uznawała komputer za offline. Teraz żadne nie czeka na drugie.
- **Węzeł wyłączony z tego powodu?** Możesz go znowu włączyć.
- **Tests:** +2 (`tests/test_picture_standstill.py`)

## [4.0.4] – 2027-01-02

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

## [4.0.3] – 2027-01-02

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +5 (`tests/test_break_it.py`)

## [4.0.2] – 2027-01-02

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +12 (`tests/test_version_news.py`, `tests/test_remote_relay.py`)

## [4.0.1] – 2027-01-02

### Nowość – Kup brakujące karty: dokończ zaczęte zestawy i zobacz, co to daje dla poziomu Steam
- **Najpierw dokończyć to, co zaczęte:** lista pokazuje teraz tylko to, czego brakuje do następnej odznaki każdego zestawu, więc z 22 kart na zestaw robi się garść. Obliczenie do wybranego poziomu odznaki jest o jedno dotknięcie dalej.
- **Sortowanie po twojemu:** najmniej brakujących kart, najtańsze, najczęściej grane albo według nazwy, teraz także w telefonie.
- **Co to daje:** strona mówi, ilu odznak i mniej więcej ilu pieniędzy wymaga następny poziom Steam oraz ile XP dają razem wszystkie otwarte zestawy. Kompletne zestawy i karty, które mogą jeszcze wypaść za darmo, są liczone osobno.
- **Tests:** +9 (`tests/test_card_buy.py`, `tests/test_card_round.py`, `tests/test_steam_level.py`, `tests/test_qt_card_buy.py`)

## [4.0.0] – 2027-01-02

### Nowość – Żywy węzeł na przeglądzie
- **Jedno spojrzenie mówi, co działa:** każda uruchomiona gra to punkt światła wędrujący po stalowych drutach, pomarańczowy dla godzin i niebieski dla osiągnięć. Zielony punkt jest w drodze, gdy dodawane są darmowe pakiety. Dopóki coś działa, sam węzeł kołysze się w przestrzeni; gdy nic nie działa, stoi nieruchomo jak zimna stal i nie zużywa mocy obliczeniowej.
- **Nowości jako światło:** każde nowe osiągnięcie wysyła przez cały węzeł niebieski pierścień światła, każdy nowy darmowy pakiet zielony.
- **Wybór należy do ciebie:** w ustawieniach w części „Motyw” węzeł może się poruszać, stać w miejscu albo być wyłączony. W małym oknie przenosi się na kafelek „Działa teraz”, więc lista nie traci żadnego wiersza.
- **Tests:** +20 (`tests/test_qt_knot.py`)

## [3.9.9] – 2027-01-02

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

## [3.9.8] – 2027-01-02

### Naprawiono – Kup brakujące karty: komputer odczytuje ceny wszystkich zestawów
- **Wszystkich, nie tylko pierwszych dziesięciu:** komputer odczytuje teraz po kolei ceny wszystkich pasujących zestawów, niezależnie od tego, czy telefon jest otwarty. Pyta Steam wystarczająco wolno, więc długa lista trwa kilka godzin. Po ponownym uruchomieniu kontynuuje tam, gdzie przerwał.
- **Stara cena pozostaje widoczna, z datą:** wcześniej znikała po sześciu godzinach i znów była „cena nieznana”. Koszyk nadal nigdy nie jest wypełniany według starych cen; komputer najpierw pyta Steam jeszcze raz.
- **Widać, ile już zrobione:** komputer i telefon pokazują na przykład „120 z 507” i mówią, dlaczego jakiejś ceny jeszcze brakuje.
- **Tests:** +24 (`tests/test_card_round.py`, `tests/test_qt_card_buy.py`)

## [3.9.7] – 2027-01-02

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

## [3.9.6] – 2027-01-02

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

## [3.9.5] – 2027-01-01

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

## [3.9.4] – 2027-01-01

### Naprawiono – Okno pozostaje w zasięgu, gdy monitory się wyłączają i włączają
- **Z powrotem na miejscu:** gdy monitory się wyłączają lub włączają, Windows rzuca oknem na wszystkie strony. Około trzech sekund po tym, jak wszystko się uspokoi, program odstawia je tam, gdzie było, na ten sam monitor.
- **Pasek tytułu zostaje na ekranie:** niektóre strony robiły okno wyższe niż monitor i rosło ono w górę, aż nikt nie mógł już dosięgnąć paska tytułu. Teraz żadna strona tego nie zrobi.
- **Przytrzymany F11 liczy się raz:** wcześniej przełączał do 31 razy na sekundę między pełnym ekranem a oknem, a pasek zadań migotał razem z nim.
- **Tests:** +12 (`tests/test_in_reach.py`)

## [3.9.3] – 2027-01-01

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

## [3.9.2] – 2027-01-01

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

## [3.9.1] – 2027-01-01

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

## [3.9.0] – 2027-01-01

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

## [3.8.9] – 2027-01-01

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

## [3.8.8] – 2027-01-01

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

## [3.8.7] – 2027-01-01

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

## [3.8.6] – 2027-01-01

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

## [3.8.5] – 2027-01-01

### Nowość – Wraca dwanaście drobiazgów ze starego okna
- **Najpierw pyta:** „Usuń profil logowania” teraz najpierw pyta. A gdy usuwasz katalog Steam, pytanie uprzedza, że ponowne wczytanie trwa około pół godziny.
- **Już nie milczy:** jeśli nie da się zapisać ustawień, komunikat zostaje, aż się uda, a program próbuje ponownie co minutę. W logu jest teraz, kiedy praca przechodzi w czuwanie i dlaczego start jeszcze czeka na ceny lub czasy ukończenia.
- **Darmowe pakiety:** wyłącz „Używaj wyszukiwarki Steam Store” w sekcji „Typy”, a przetwarzana będzie tylko wklejona lista SteamDB. Pod listą widać, które wiersze są na ekranie.
- **Wyjaśnienia i klawisz:** wróciły podpowiedzi na przyciskach startu, przy kopiach zapasowych, w wyszukiwarce sklepu i nad ikoną w zasobniku. Klawisz Delete usuwa grę z listy, a log znów zapisuje więcej zmian.
- **Tests:** +14 (`tests/test_qt_back_from_tk.py`, `tests/test_qt_playlists.py`)

## [3.8.4] – 2027-01-01

### Nowość – Sam ustawiasz, ile losowych pakietów sprawdzić po odmowie
- **Losowe pakiety do sprawdzenia po odmowie:** po odmowie decyduje 1, 2, 3, 5 lub 10 losowych pakietów albo tyle, ile trzeba, aż któryś przejdzie. Domyślnie 2. Znajdziesz to w ustawieniach darmowych pakietów.
- **Jedno ustawienie zamiast trzech:** „Aż któryś przejdzie” próbuje dalej także w czasie przerwy, w coraz dłuższych odstępach od 1 do 10 minut i zawsze z innym pakietem. Zastępuje dawny test w czasie przerwy, jego odstęp i automatyczne pomijanie po błędach.
- **Tests:** +5 (`tests/test_random_checks.py`)

## [3.8.3] – 2027-01-01

### Naprawiono – Jeden odrzucony pakiet nie wstrzymuje już wszystkich innych darmowych pakietów
- **Kolejka znów się rusza:** gdy Steam odrzucał pakiet, program pytał o powód drugi raz, trafiał na stronę logowania i brał to za limit aktywacji Steam. Teraz liczy się pierwsza odpowiedź Steam. Po odmowie decydują dwa losowe pakiety: jeśli jeden przejdzie, odpada tylko ten odrzucony, a jeśli nie, program robi przerwę. Każde sprawdzenie losuje inne.
- **Wróciły słowa Steam:** przy pakiecie widać, co Steam naprawdę odpowiedział. Jeśli brakuje produktu podstawowego, pakiet od razu trafia do pominiętych, bez przerwy.
- **Tests:** +12 (`tests/test_claim_dead_package.py`)

## [3.8.2] – 2027-01-01

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

## [3.8.1] – 2027-01-01

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

## [3.8.0] – 2027-01-01

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

## [3.7.9] – 2027-01-01

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

## [3.7.8] – 2027-01-01

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

## [3.7.7] – 2026-12-31

### Naprawiono – Pełny ekran ma widoczne wyjście, a drugie uruchomienie nie otwiera drugiego programu
- **Drzwi z klamką:** po F11 przycisk maksymalizacji przełączał tylko między pełnym ekranem a oknem zmaksymalizowanym. Teraz na pasku tytułu jest „Wyjdź z pełnego ekranu”. Na zewnątrz prowadzą też Esc, dwukrotne kliknięcie, przycisk maksymalizacji i przeciągnięcie paska tytułu, z powrotem do poprzedniego rozmiaru.
- **Jeden wystarczy:** jeśli program już działa, kolejne uruchomienie pokazuje jego okno na wierzchu, zamiast otwierać drugi program, który jeszcze raz uruchomi te same gry. Jeśli właśnie się zamyka, nowy czeka. W logu jest teraz, kto go uruchomił i jak zmienia się okno.
- **Koniec kurczenia się:** okno zamknięte jako zmaksymalizowane traciło przy każdym uruchomieniu około 16 pikseli. Teraz zachowuje rozmiar.
- **Tests:** +19 (`tests/test_full_screen.py`, `tests/test_one_window.py`, `tests/test_qt_background.py`)

## [3.7.6] – 2026-12-31

### Zmieniono – Każda lista wypełnia okno, niezależnie od jego rozmiaru
- **Koniec z martwą przestrzenią:** każda duża lista sięga teraz do dolnej krawędzi, w Czasie gry, Osiągnięciach, Free Packages i na wszystkich innych stronach, przy każdym rozmiarze okna. Dotąd najpełniejsza strona narzucała wysokość pozostałym, a niżej leżał ugór.
- **Powiększenie zostaje w ramie:** większe lub mniejsze zmienia tylko wiersze, tekst i obrazki. Rama listy się nie rusza. Wiersze nadal nigdy nie są ucięte.
- **Trzy opcje mniej:** ta sama wysokość, wybór list, które ją dzielą, i stała liczba wierszy zniknęły. Stare wartości w ustawieniach już nic nie robią.
- **Tests:** +2, −4 (`tests/test_list_size.py`)

## [3.7.5] – 2026-12-31

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +9 (`tests/test_card_farming.py`, `tests/test_card_buy.py`, `tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.7.4] – 2026-12-31

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +2 (`tests/test_readme_badges.py`, `tests/test_roadmap.py`)

## [3.7.3] – 2026-12-31

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +6 (`tests/test_phone_login.py`, `tests/test_login_pause.py`, `tests/test_steam_login.py`)

## [3.7.2] – 2026-12-31

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +4 (`tests/test_eta_text.py`, `tests/test_qt_tools.py`)

## [3.7.1] – 2026-12-31

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +11 (`tests/test_remote_live.py`)

## [3.6.8] – 2026-12-31

### Naprawiono – Ciche aktualizacje zachowują skrót na pulpicie, a nieudany Setup o tym mówi
- **Pulpit zostaje taki, jaki jest:** gdy Setup dla Windows działa bez okna, na przykład ze skryptu lub menedżera pakietów, aktualizacja nie usuwa już skrótu z pulpitu. Skrót usunięty przez ciebie też nie wraca. Aktualizacje z poziomu programu nigdy nie miały tego błędu.
- **Porażka nazywa się porażką:** jeśli instalacja się nie uda, Setup dla Windows bez okna kończy się teraz kodem błędu, zamiast zgłaszać sukces. Okno Setupu w Linuksie robi to samo.

- **Tests:** +4 (`tests/test_combo_installer.py`, `tests/test_desktop_setups.py`)

## [3.6.7] – 2026-12-31

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +31 (`tests/test_game_night.py`, `tests/test_qt_night.py`)

## [3.6.6] – 2026-12-30

### Nowość – Kostka czcionek: inna czcionka co kilka minut, godzin, dni, tygodni lub miesięcy
- **Niespodzianka według planu:** z opcją „Zmieniaj czcionkę losowo” w „Czcionki” okno losuje nową czcionkę co 20 minut, co 3 dni albo raz w miesiącu, jak wolisz. Fabrycznie jest to wyłączone.
- **Twoje zasady:** wybierasz, które czcionki biorą udział (dołączone, ulubione, te na tym komputerze albo wszystkie), jakie rodzaje i czy zmienia się wszystko, tylko nagłówki, czy każda część osobno. Żadna nie wraca, zanim nie wystąpią wszystkie.
- **Zawsze jest droga powrotna:** „Przywróć moją czcionkę” w powiadomieniu, w menu zasobnika albo Ctrl+Shift+F od razu przywraca twoją czcionkę. Te przyciski są zawsze pisane zwykłą czcionką, nawet gdy kostka wylosuje hieroglify.
- **Nie przeszkadza:** biorą udział tylko czcionki, które potrafią zapisać twój język, nic nie jest pobierane z internetu, a zmiana czeka, gdy piszesz, przewijasz lub odpowiadasz na pytanie. Idlowanie niczego nie zauważa.
- **Sprawdzaj czcionki na własnym tekście:** w „Czcionki” twój tekst próbny może być w każdym wierszu listy („Także na liście”), a do tego są gotowe próbki liter i znaków podobnych, jak 0 i O. Najlepsze dostają gwiazdkę.
- **Osobne strony:** ustawienia kończą się teraz stroną „Czcionki”, a pod nią „Języki”. Języki pobierasz i usuwasz od razu tam, bez dodatkowego okna, a dialekty dostaną własną listę.

- **Tests:** +44 (`tests/test_font_shuffle.py`, `tests/test_qt_font_dice.py`, `tests/test_qt_languages.py`)

## [3.6.5] – 2026-12-30

### Nowość – Języki i czcionki zależą już tylko od swoich folderów
- **Wrzucasz i jest:** włóż plik językowy do `languages` albo czcionkę do `fonts`, a po następnym uruchomieniu możesz je wybrać. Usuniesz plik i znika. Niczego więcej nie trzeba zmieniać.
- **Brak to nie dramat:** to, co uszkodzone lub czego nie ma, jest po cichu pomijane, notuje to tylko dziennik. Gdy brakuje wybranego języka, program mówi po angielsku, a w ostateczności w dowolnym znalezionym; gdy brakuje czcionki, bierze standardową. Uruchamia się nawet przy obu pustych folderach.
- **Każdy plik mówi sam za siebie:** plik językowy podaje swoją nazwę, kierunek pisma i zapis liczb. Centralnej listy już nie ma, więc jeden plik nie wywróci pozostałych.
- **Twoje pliki zostają:** Setup, aktualizacje i pobieranie ich nie ruszają. Jeśli zmienisz plik językowy programu, twoja wersja trafia do folderu danych, zanim aktualizacja ją zastąpi.
- **Prosto do folderu:** „Zarządzaj językami” ma nowy przycisk „Otwórz folder”. Języki są teraz ułożone alfabetycznie, z angielskim na początku.

- **Tests:** +19 (`tests/test_fonts.py`, `tests/test_language_store.py`, `tests/test_portable_builds.py`, `tests/test_qt_languages.py`)

## [3.6.4] – 2026-12-30

### Dodano – Rozszerzenie przeglądarki: wartości rynkowe na stronach Steam
- **Ile są warte przedmioty:** w wyszukiwarce rynku i w twoim ekwipunku mała etykieta na każdym przedmiocie pokazuje, ile dostaniesz za niego po opłatach i ile sztuk masz. Wartości pochodzą z tego, co program już wie, więc pełna strona nie kosztuje Steam ani jednego zapytania. „≈” oznacza przybliżoną wartość z listy całego rynku.
- **Przedmiot, którego strona jest otwarta:** cena, kwota po opłatach, ile sztuk masz, zmiana w ciągu 30 dni i roku, zakres z ostatniego roku i sprzedaż z ostatnich 24 godzin.
- **Twój ekwipunek:** strona ekwipunku pokazuje, ile masz przedmiotów i ile przyniosą po opłatach.
- **Odznaki:** na stronie odznaki jedno kliknięcie pobiera koszt brakujących kart do następnego i do najwyższego poziomu. Kolejny przycisk otwiera stronę zakupu Steam z tymi kartami.
- **Tylko podgląd:** rozszerzenie nigdy niczego nie kupuje, nie sprzedaje ani nie potwierdza, robisz to samodzielnie na Steam. Każdą część można wyłączyć, a ty wybierasz, jaką kwotę pokazują etykiety i od jakiej kwoty się pojawiają.

- **Tests:** +14 (`tests/test_market_lookup.py`, `tests/test_browser_link.py`)

## [3.6.3] – 2026-12-30

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +11 (`tests/test_qt_rtl.py`, `tests/test_language_complete.py`, `tests/test_combo_installer.py`, `tests/test_desktop_setups.py`, `tests/test_roadmap.py`)

## [3.6.2] – 2026-12-30

### Naprawiono – Języki zostają, mody z odłączonego dysku nie giną, programy uruchamiają się pewnie
- **Uszkodzony plik językowy ustępuje miejsca:** program bierze wtedy następny dobry, zamiast pokazywać luki. Jedno nieudane pobieranie nie wstrzymuje już pozostałych, błąd jest zgłaszany raz, a nie w kółko, a usunięcie wyświetlanego języka nie powoduje już awarii okna.
- **„Programy do twoich gier” się nie zacina:** program, który nie chce się uruchomić, nie zatrzymuje już innych, a ten, który właśnie się zamyka, uruchamia się ponownie do następnej gry. Wyczyszczona historia pozostaje pusta. W Linuksie działają też skróty i proste skrypty.
- **Odłączony to nie zniknięty:** „Mody z Warsztatu” nie zgłasza już modów jako zaginionych tylko dlatego, że brakuje dysku. Mod, który się nie mieści albo nie da się odczytać, nie przerywa już kopiowania pozostałych.
- **„Czcionki” niczego nie zapomina:** czcionki z apostrofem w nazwie działają, czcionka na odłączonym dysku pozostaje wybrana, a pełny dysk nie kosztuje cię już listy pobranych czcionek.
- **Zajęty znaczy tylko zajęty:** jeśli „Kupka wstydu”, „Dziennik gry”, „Pobieranie w Steam” albo historia grania przez chwilę nie mogą odczytać swojego pliku, nie wstawiają już w jego miejsce starszej kopii. W Windows okno rzadziej czeka, gdy coś jest zapisywane.

- **Tests:** +35 (`tests/test_companions.py`, `tests/test_diary.py`, `tests/test_downloads.py`, `tests/test_fonts.py`, `tests/test_language_store.py`, `tests/test_mods.py`, `tests/test_pile.py`, `tests/test_play_history.py`, `tests/test_qt_companions.py`, `tests/test_qt_fonts.py`, `tests/test_window_never_queues.py`)

## [3.6.1] – 2026-12-30

### Nowość – Czcionka do wyboru: 60 w zestawie, ponad 1800 kolejnych na kliknięcie
- **Każda część ma swoją czcionkę:** w „Wygląd” → „Czcionki” wybierasz, czym pisany jest tekst, nagłówki, listy i kod. Okno zmienia się od razu, a jedno kliknięcie przywraca zwykłą czcionkę.
- **Lista, która udźwignie tysiące:** każda nazwa jest napisana własną czcionką, nawet przed wczytaniem. Szukaj, filtruj według rodzaju, pochodzenia i pisma i wypróbuj własne zdanie w dowolnym rozmiarze.
- **Wczytuj tylko to, co ci się podoba:** 60 rodzin jest w zestawie. Ponad 1800 wolnych z Google Fonts wczytasz pojedynczo przyciskiem „Wczytaj”, zawsze sprawdzone i z licencją.
- **Własna kolekcja:** przez „Własne foldery” wskazujesz programowi swoje foldery z czcionkami. Są tylko odczytywane, nic się w nich nie zmienia ani nie kopiuje.
- **Żadnych pustych kwadracików:** czego czcionka nie umie napisać, na przykład po arabsku, w hindi czy po japońsku, pisze inna, odpowiednia. Dla 19 pism dołączone są małe czcionki Noto, gdyby twój system ich nie miał.

- **Tests:** +27 (`tests/test_fonts.py`, `tests/test_qt_fonts.py`)

## [3.6.0] – 2026-12-30

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +27 (`tests/test_language_store.py`, `tests/test_qt_languages.py`, `tests/test_desktop_setups.py`, `tests/test_combo_installer.py`)

## [3.5.9] – 2026-12-30

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +57 (`tests/test_mods.py`, `tests/test_qt_mods.py`)

## [3.5.8] – 2026-12-30

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +55 (`tests/test_companions.py`, `tests/test_qt_companions.py`)

## [3.5.7] – 2026-12-30

### Naprawiono – Notatki nigdy nie są nadpisywane, a żaden launcher nie traci swoich gier
- **Nikt nie nadpisze twojej notatki:** zanim „Notatki o grach” cokolwiek zapisze, sprawdza, co jest teraz w pliku. Jeśli inny komputer albo telefon zmienił w tym czasie notatkę, program o tym mówi, a twój tekst zostaje w oknie.
- **Zamknięte znaczy zapisane:** okno notatki zamyka się dopiero wtedy, gdy notatka naprawdę jest zapisana. Chwilowo zajęty plik ani inne konto Steam nie kosztują cię już tekstu i nigdy nie trafia on na niewłaściwe konto.
- **Przypomnienia liczą dobrze:** uśpienie i przestawiony zegar nie psują już czasu gry, a przepisana notatka pokazuje się ponownie.
- **Jeden uszkodzony plik nikogo nie zatrzyma:** jeśli któregoś pliku launchera nie da się odczytać, „Gry z innych sklepów” i tak pokazuje wszystko z pozostałych i zachowuje resztę z poprzedniego razu. Dotąd mogły zniknąć wszystkie gry tego launchera.
- **Nowe to tylko nowe:** launcher odczytany po raz pierwszy, inny sposób porównywania albo drugi komputer z tym samym folderem nie przynoszą już wiadomości o grach, które masz od lat.
- **Ukryte zostaje ukryte:** ukryta gra nie pojawia się już w „Gry z innych sklepów”, gdy pochodzi tylko z biblioteki rodzinnej albo twoja biblioteka jeszcze się wczytuje. Godziny mają teraz miejsce po przecinku, więc pół godziny to już nie „0 h”.

- **Tests:** +24 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`, `tests/test_remote_relay.py`, `tests/test_other_shops.py`)

## [3.5.6] – 2026-12-30

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +30 (`tests/test_other_shops.py`, `tests/test_qt_shops.py`)

## [3.5.5] – 2026-12-30

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +34 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`)

## [3.5.4] – 2026-12-30

### Naprawiono – Steam Cloud jest naprawdę kopiowana, a liczba graczy wie, co jest typowe
- **Kopie naprawdę robią się same:** kto otwierał „Zapisy gier w Steam Cloud” co kilka dni, ciągle odkładał automatyczne kopiowanie. A po błędzie, zatrzymaniu lub zamknięciu programu rusza ono dalej po kilku godzinach albo przy następnym starcie, a nie dopiero po dniach.
- **Jedna zepsuta strona nikogo nie zatrzyma:** jeśli Steam nie może pokazać plików jednej gry, wszystkie inne i tak są kopiowane. A gdy Steam przebuduje stronę, program nie twierdzi już, że kopia jest kompletna.
- **Dwa konta, dwa foldery:** jeśli dwa konta na jednym komputerze mają tę samą grę, każde dostaje własny folder. Dotąd jedno mogło wypchnąć zapisy drugiego ze starszych wersji.
- **Dziwne nazwy, głębokie foldery:** pliki z polskimi znakami lub spacjami w adresie docierają, a bardzo długie ścieżki w Windows też.
- **Bez wiecznego czekania:** dysk sieciowy, który nigdy nie odpowiada, nie trzyma już komputera włączonego. A gra otwarta, gdy Steam jest jeszcze pytany, pokazuje teraz swoje pliki zamiast pustej listy.
- **„Liczba graczy” uczy się także przy rzadkim sprawdzaniu:** przy sprawdzaniu co pięć dni lub rzadziej nigdy nie było wiadomo, co jest typowe. Gry bez odpowiedzi nie wstrzymują już pozostałych, a gra, która budzi się od zera, jest na samej górze.
- **Wyłączone znaczy wyłączone:** jeśli wyłączysz „Liczba graczy” podczas sprawdzania, kończy się ono od razu. Duże biblioteki nie zatrzymują już okna przy zapisie, a przy zamykaniu nic nie ginie.

- **Tests:** +24 (`tests/test_players.py`, `tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.3] – 2026-12-30

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +47 (`tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.2] – 2026-12-30

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +38 (`tests/test_players.py`, `tests/test_qt_players.py`)

## [3.5.1] – 2026-12-30

### Naprawiono – Opcje uruchamiania pozostają całe, hasła ukryte, a żadnego DLC nie brakuje
- **Hasła zostają na komputerze:** „Opcje uruchamiania” ukrywa je teraz przed telefonem także wtedy, gdy stoją w pojedynczych cudzysłowach, po średniku lub w adresie internetowym.
- **Dochodzi tylko to, czego brakuje:** szablon `-novid -nojoy` nie wpisuje już `-novid` dwa razy. Zmienne takie jak `PROTON_LOG=1` zostają na samym początku, inaczej gra by nie ruszyła.
- **Nic nie znika przez pomyłkę:** gdy edytujesz kilka gier z różnymi opcjami i naciśniesz OK przy pustym wierszu, wszystko zostaje bez zmian. Usuwanie nie rusza już gier, które tego nigdy nie miały.
- **Gotowe od razu:** opcje uruchamiania otwierają się także przed wczytaniem biblioteki. To, co zmienisz w samym Steam, zostanie zauważone nawet wtedy, gdy inna zmiana jeszcze czeka.
- **„DLC do twoich gier” na serwerze:** bez okna strona zawsze zgłaszała brak połączenia ze Steam. Teraz twoje DLC widać także tam.
- **Każde DLC się liczy:** gry z ponad 500 DLC były ucinane, Train Simulator ma ich prawie 900. A przy tysiącach promocji okno nie zastyga już na kilka sekund.
- **Bez fałszywych alarmów:** po zmianie kraju sklepu nie każde DLC jest już zgłaszane jako nowa promocja. Opcja zmieniona w trakcie sprawdzania nie ginie.

- **Tests:** +13 (`tests/test_addons.py`, `tests/test_gone.py`, `tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.5.0] – 2026-12-30

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +40 (`tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.4.9] – 2026-12-30

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +34 (`tests/test_addons.py`, `tests/test_qt_addons.py`)

## [3.4.8] – 2026-12-30

### Naprawiono – Idling zawsze wraca po pobieraniu, a „Zatrzymaj wszystko” dociera do każdego pytania do Steam
- **Ustępowanie zawsze się kończy:** gdy folder Steam przestał odpowiadać, na przykład wyłączony dysk sieciowy, idling mógł pozostać wstrzymany na zawsze. Teraz ustawiony czas maksymalny obowiązuje w każdym przypadku.
- **„Pobieranie w Steam” przeoczy mniej:** mała aktualizacja, która zaczęła się i skończyła między dwoma sprawdzeniami, jest teraz na liście. Ignorowane gry i tak liczą się przy ocenie, czy Steam jest zajęty, a cofnięty zegar nie myli już prędkości.
- **Opcje działają od razu:** wyłączenie obserwowania kończy też wstrzymanie idlingu i nie trzyma już komputera w gotowości. Czas przechowywania listy obowiązuje natychmiast, a ręczne sprawdzenie pokazuje wynik także przy wyłączonym obserwowaniu.
- **„Zatrzymaj wszystko” dociera wszędzie:** zatrzymują się też pytania dla „Już nie do kupienia”. Zmiana innej opcji nie wznawia już pytań o twój poziom Steam. Podczas zmiany konta i w trybie offline sklep ma spokój.
- **„Już nie do kupienia” pyta rzadziej:** jeśli sklep pominie grę w odpowiedzi, kolejne pytanie pada najwcześniej po godzinie, a nie co 30 sekund. Sklep, który zna tylko kilka twoich gier, nie jest już brany za zmieniony.
- **Notatki zostają:** jeśli gry na krótko zabraknie w bibliotece, dzień jej zniknięcia ze sklepu jest przechowywany przez 90 dni.

- **Tests:** +18 (`tests/test_downloads.py`, `tests/test_gone.py`, `tests/test_steam_level.py`, `tests/test_qt_stop_all.py`)

## [3.4.7] – 2026-12-30

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +27 (`tests/test_gone.py`, `tests/test_qt_gone.py`)

## [3.4.6] – 2026-12-30

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +50 (`tests/test_downloads.py`, `tests/test_qt_downloads.py`)

## [3.4.5] – 2026-12-30

### Naprawiono – „Gablota z trofeami” wypełnia się bez trybu osiągnięć, a „Kupka wstydu” zna twoje prawdziwe tempo
- **„Gablota z trofeami” nie zostaje już pusta:** znała tylko gry, których osiągnięcia policzył wcześniej tryb osiągnięć. Teraz pyta o każdą grę, a o niedawno grane pyta ponownie przy każdym sprawdzeniu.
- **Pierwsze też się liczy:** pierwsze osiągnięcie w grze i wszystko z gry dopiero zaczętej pojawia się teraz wśród najnowszych i w powiadomieniach. Wcześniej tylko w grach, które już jakieś miały.
- **Mniej fałszywych alarmów:** jedna gra, o której Steam nic nie mówi, nie sprawia już, że profil wygląda na prywatny. Pusta biblioteka nie opróżnia już gabloty, a gra z pięćdziesięcioma osiągnięciami na 0,0 % nie ukrywa pozostałych.
- **„Zatrzymaj wszystko” obowiązuje:** zmiana opcji nie wznawia już pytań do Steam. To, co odczytano przed zatrzymaniem, i tak zostanie zgłoszone.
- **„Kupka wstydu” rozdziela konta:** jeśli zmienisz SteamID podczas odczytu listy, godziny jednego konta nie trafią już do notatek drugiego.
- **Prawdziwsze tempo:** to, w co grasz na Steam Decku lub innym komputerze, liczy się teraz w „Kupka wstydu”. Nowo włączone gry od razu dostają czas przejścia, a czas wpisany podczas odczytu już nie ginie.

- **Tests:** +20 (`tests/test_trophies.py`, `tests/test_pile.py`)

## [3.4.4] – 2026-12-30

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +41 (`tests/test_pile.py`, `tests/test_qt_pile.py`)

## [3.4.3] – 2026-12-30

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +28 (`tests/test_trophies.py`, `tests/test_qt_trophies.py`)

## [3.4.2] – 2026-12-30

### Naprawiono – „Zwolnij miejsce” i „Dziennik gry” mówią to samo, a nic nie znika bez pytania
- **Wszędzie te same prawdziwe godziny:** „Zwolnij miejsce”, „Dziennik gry” i „W co dziś zagram?” odejmują teraz idling w ten sam sposób. Gra idlowana od wczytania biblioteki miała wcześniej za mało prawdziwych godzin albo wyglądała na dopiero co graną.
- **Najpierw grana, potem idlowana:** Steam pamięta tylko ostatnią datę. „Zwolnij miejsce” pyta teraz dziennik, kiedy naprawdę grano, i taka gra nie jest już proponowana jako zapomniana.
- **Zawsze najpierw pytanie:** obie listy zainstalowanych gier pytają, zanim przekażą cokolwiek Steam, nawet gdy jest kopia. Niepełna kopia zapisów już się nie liczy. Steam nadal pyta potem sam.
- **„Zatrzymaj wszystko” obowiązuje:** otwarta strona w telefonie nie uruchamia już od razu odczytu. Lista starsza niż dziesięć minut jest odczytywana ponownie, gdy na nią patrzysz, a biblioteka znana Steam pod dwiema nazwami liczy się raz.
- **Dziennik** znajduje konto także wtedy, gdy staje się znane później, od razu usuwa zbyt stare sesje i wypełnia się, gdy tylko biblioteka jest wczytana.
- **Telefony:** telefon, który nie może widzieć strony, nie może też już używać jej przycisków. Dotyczy to „Zwolnij miejsce”, „Dziennik gry”, zapisów, zrzutów ekranu, poziomu Steam, kontroli Steam, cen i listy życzeń.

- **Tests:** +22 (`tests/test_real_hours_v342.py`, `tests/test_room.py`, `tests/test_diary.py`, `tests/test_qt_room.py`, `tests/test_phone_parity.py`)

## [3.4.1] – 2026-12-30

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +38 (`tests/test_diary.py`, `tests/test_qt_diary.py`)

## [3.4.0] – 2026-12-30

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +29 (`tests/test_room.py`, `tests/test_qt_room.py`)

## [3.3.9] – 2026-12-30

### Naprawiono – Bezpieczniejsze kopie zrzutów ekranu i delikatniejsza kontrola Steam
- **Nic nigdy nie jest zastępowane:** kopia powstaje obok swojego miejsca, jest porównywana z oryginałem i dopiero wtedy dostaje nazwę. Jeśli w tej samej chwili inny program umieści tam plik o tej nazwie, zostają oba.
- **Jeden uszkodzony obraz niczego nie zatrzyma:** zrzut, którego nie da się odczytać, albo gra, której folder nie przyjmuje plików, nie wstrzymuje już obrazów z innych gier. Pełny dysk jest teraz podawany jako przyczyna.
- **Folder:** „Skopiuj brakujące ponownie” najpierw sprawdza, czy folder jest dostępny, zanim o czymkolwiek zapomni. Folder wewnątrz folderu Steam jest rozpoznawany także pod inną nazwą, na przykład przez dowiązanie.
- **Kontrola Steam pyta delikatnie:** między dwoma zapytaniami zawsze jest przerwa. Jeśli Steam powie, że to za dużo, ten adres ma spokój przez 15 minut, nawet gdy uruchomisz kontrolę ręcznie.
- **Drugie spojrzenie** pyta tylko o to, co budziło wątpliwości, a nie o wszystko od nowa. Pytanie przerwane w połowie nie liczy się już jako „Steam coś zmienił”.
- **„Zatrzymaj wszystko”** utrzymuje kontrolę Steam zatrzymaną, nawet jeśli zaraz potem zmienisz jedną z jej opcji.

- **Tests:** +20 (`tests/test_shot_guard.py`, `tests/test_steam_check.py`)

## [3.3.8] – 2026-12-30

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +32 (`tests/test_shot_guard.py`, `tests/test_qt_shot_guard.py`)

## [3.3.7] – 2026-12-30

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +41 (`tests/test_steam_check.py`, `tests/test_qt_steam_check.py`)

## [3.3.6] – 2026-12-30

### Naprawiono – Zapisy, które pozostają bezpieczne
- **Najpierw sprawdzona, potem liczona:** każda gotowa kopia jest czytana jeszcze raz, zanim zostanie zachowana. Pusta lub uszkodzona nie uchodzi już za kopię, a pliki, których nie dało się odczytać, są wymieniane.
- **Przywracanie: wszystko albo nic:** najpierw sprawdzana jest kopia, a twoje zapisy są podmieniane dopiero wtedy, gdy gotowy jest każdy plik. Pełny dysk nie zostawia już połowy zapisu.
- **Porządki:** właśnie zrobiona kopia zawsze zostaje, niepełne nie wypierają już pełnych, a dwa konta Steam na jednym komputerze nie wypierają się nawzajem.
- **Wyłączanie i przenoszenie:** komputer zasypia lub wyłącza się dopiero, gdy właśnie zakończona gra ma kopię. Gdy folder kopii jest przenoszony, nowe kopie czekają.
- **„Zatrzymaj wszystko”** kończy teraz także kopię uruchomioną ręcznie, po grze, przy której właśnie jest. Zatrzymane sprawdzanie poziomu Steam nie zaczyna się już od nowa po pół minuty.
- **Wymarzone ceny:** gry rozdawane za darmo są zgłaszane, życzenie ustawione przed pierwszą znaną ceną zachowuje wartość, a po zmianie kraju znów dowiadujesz się o ofertach. Długie listy życzeń dostają najniższą cenę każdej gry.
- **Poziom Steam:** jeśli na stronie Steam zalogowane jest inne konto, jego karty nie mieszają się już z twoim poziomem.

- **Tests:** +33 (`tests/test_save_safety.py`, `tests/test_save_guard.py`, `tests/test_wish_prices.py`, `tests/test_steam_level.py`)

## [3.3.5] – 2026-12-30

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +31 (`tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.3.4] – 2026-12-30

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +25 (`tests/test_save_guard.py`, `tests/test_qt_save_guard.py`)

## [3.3.3] – 2026-12-30

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +32 (`tests/test_wish_prices.py`, `tests/test_qt_wish_prices.py`)

## [3.3.2] – 2026-12-29

### Naprawiono – Zatrzymane zostaje zatrzymane
- **Strażnik kart:** gry zatrzymane ręcznie lub przez „Zatrzymaj wszystko” naprawdę odpoczywają, aż przybędzie kart. Wcześniej strażnik mógł od razu uruchomić je ponownie.
- **„Zatrzymaj wszystko” i zamykanie** kończą teraz także sprawdzanie utraconych 100 % i odczyt zapłaconych cen. Przerwany przebieg jest nadrabiany później, zamiast uchodzić za wykonany, a powiadomienie o terminie zwrotu już nie ginie.
- **Zmiana konta Steam:** zapłacone ceny i karty jednego konta nie pojawiają się już na drugim, a twój status u znajomych wraca, zanim Steam się zamknie.
- **Ochrona zwrotu:** jeśli strażnik działa dalej po zmianie konta, nadal zostawia w spokoju gry, które możesz jeszcze zwrócić.
- **Uczciwy komunikat:** jeśli strażnik pominął gry, nie twierdzi już, że zebrano wszystkie karty.

- **Tests:** +12 (`tests/test_card_watch.py`, `tests/test_engine_accounts.py`, `tests/test_paid_prices.py`, `tests/test_perfect_games.py`, `tests/test_friend_status.py`, `tests/test_qt_stop_all.py`)

## [3.3.1] – 2026-12-29

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +20 (`tests/test_card_watch.py`, `tests/test_qt_card_watch.py`)

## [3.3.0] – 2026-12-29

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +32 (`tests/test_paid_prices.py`, `tests/test_qt_paid.py`)

## [3.2.9] – 2026-12-29

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +34 (`tests/test_friend_status.py`)

## [3.2.8] – 2026-12-29

### Naprawiono – Sprzedaż nie jest już przerywana
- **Sprzedaż ekwipunku:** dopóki przedmioty są wystawiane, komputer pozostaje włączony, aktualizacje czekają, a przed zamknięciem pojawia się pytanie. Przed zmianą konta Steam sprzedaż jest poprawnie kończona.
- **Pozostały czas sprzedaży:** stoi w miejscu, gdy wstrzymasz sprzedaż lub musisz najpierw potwierdzić oferty. Wcześniej dalej malał.
- **Ukryte gry nie trafiają do powiadomień:** wiadomości i utracone 100 % już ich nie wymieniają, a liczby na przyciskach zgadzają się z listami.
- **Osiągnięcia znajomych:** znajomi, którzy ukrywają godziny, są znów odczytywani w całości, więc nowe osiągnięcia się pojawiają. Pusta odpowiedź Steam nie oznacza już „brak osiągnięć”.
- **Wiadomości:** stary wpis można znów oznaczyć jako nieprzeczytany, także przy tysiącach wpisów.

- **Tests:** +17 (`tests/test_between_versions.py`)

## [3.2.7] – 2026-12-29

### Naprawiono – Lista zmian znów pokazuje właściwe teksty
- **Po przejściu ze starej wersji 5.x:** okno pokazywało teksty dawnych wersji, które kiedyś miały ten sam numer. Program sam rozpoznaje teraz takie pozostałości i wczytuje właściwe teksty. Automatyczne aktualizacje też nie pozostają już wyłączone przez starą notatkę.
- **Informacja „pokazana po angielsku”** pojawia się tylko przy wersjach, w których coś naprawdę jest po angielsku.
- **Nowy przycisk „Usuń i zbuduj od nowa”** pod listą wersji: usuwa tylko zapisane teksty listy zmian i wczytuje je ponownie. Nie rusza ustawień ani czasów gry, a bez internetu zostają stare teksty.
- **Tests:** +51 (`tests/test_card_buy.py`, `tests/test_changelog.py`, `tests/test_qt_card_buy.py`, `tests/test_release_workflow.py`, `tests/test_version_back.py`)

## [3.2.6] – 2026-12-29

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +54 (`tests/test_friend_achievements.py`, `tests/test_qt_friend_achievements.py`, `tests/test_remote_friend_ach.py`)

## [3.2.4] – 2026-12-29

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +26 (`tests/test_game_news.py`, `tests/test_game_news_desk.py`, `tests/test_qt_news.py`)

## [3.2.3] – 2026-12-29

### Dodano – Rozszerzenie przeglądarki: cena i najniższa cena w sklepie
- **Cena i najniższa cena:** na stronie sklepu gry, której jeszcze nie masz, ramka pokazuje dzisiejszą cenę, najniższą cenę w historii z datą i różnicę między nimi. Przy najniższej cenie robi się zielona. Potrzebny jest do tego twój własny darmowy klucz IsThereAnyDeal w ustawieniach cen programu.
- **Bez klucza:** ramka pokazuje najniższą cenę, jaką widział sam program, i od kiedy ją śledzi. Nie twierdzi, że to najniższa w historii.
- **Do ustawienia:** wyłącz to w programie lub w rozszerzeniu, pokazuj też przy własnych grach i wybierz, jak blisko najniższej ceny ramka ma być zielona.
- **Waluty:** ceny w złotych, frankach, dolarach kanadyjskich i wielu innych są teraz rozpoznawane, a nie brane za euro lub dolary amerykańskie.
- **Tests:** +11 (`tests/test_price_lookup.py`, `tests/test_browser_link.py`)

## [3.1.9] – 2026-12-29

### Naprawiono – Plany czasu gry już się nie zawieszają
- **Bloki z „Jak mówi playlista”:** jeśli celem playlisty była cena za godzinę lub ukończenie gry, blok czekał bez końca i nic się nie uruchamiało. Teraz działa, a ustawienia pokazują pasujące opcje.
- **Nowy cel dotyczy każdej gry:** po zwiększeniu godzin, zmianie planu lub ponownym losowaniu gry, które już przeszły, pozostawały „gotowe”. Teraz działają dalej aż do nowego celu.
- **Starsze aplikacje na telefon i wiersz poleceń:** zmiana godzin zmienia tylko godziny. Wcześniej blok mógł zmienić rodzaj.
- **Bez okna (serwer):** plan z telefonu z ceną jako celem od razu wczytuje teraz ceny.
- **Kalkulator doganiania:** linki Steam ze znakiem „=” są przyjmowane.

- **Tests:** +7 (`tests/test_plans.py`, `tests/test_remote_settings.py`, `tests/test_chase.py`)

## [3.1.8] – 2026-12-28

### Bezpieczeństwo – Zgłoszenia bezpieczeństwa sprawdzone, luki zamknięte
- **Foldery (Linux):** ścieżka względna w `XDG_CONFIG_HOME` lub `XDG_DATA_HOME` jest teraz ignorowana, jak nakazuje standard. Wcześniej ustawienia i klucz mogły trafić do folderu, z którego uruchomiono program.
- **Ścieżki z zewnątrz:** foldery ze zmiennych systemowych, folder Steam i biblioteka Steam przechodzą teraz przez jedną wspólną kontrolę, która przyjmuje tylko pełne ścieżki. Twoje dane zostają na swoim miejscu.
- **Przeglądarka logowania (Linux, macOS):** przed logowaniem zamykana jest tylko pozostała po tym programie przeglądarka logowania. Wcześniej mogło to dotknąć także inny program z podobną ścieżką w poleceniu.
- **AppImage:** wiersz poleceń uruchamia się ponownie tylko z prawdziwego pliku `.AppImage`.
- **Wtyczka Steam Deck:** zamknięto dwie zgłoszone luki w narzędziu do budowania. Sama wtyczka się nie zmieniła.

- **Tests:** +10 (`tests/test_env_paths.py`)

## [3.1.2] – 2026-12-27

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +35 (`tests/test_friend_hours.py`, `tests/test_qt_friends.py`)

## [3.1.1] – 2026-12-27

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +21 (`tests`)

## [3.0.9] – 2026-12-27

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +17 (`tests/test_power_cost.py`)

## [3.0.8] – 2026-12-27

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +31 (`tests`)

## [3.0.7] – 2026-12-27

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +52 (`tests`)

## [3.0.6] – 2026-12-27

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +5 (`tests/test_count_versions.py`)

## [3.0.5] – 2026-12-27

### Nowość – Listy tej samej wielkości w każdym trybie i tylko całe wiersze
- **Jedna wielkość:** listy czasu gry, osiągnięć i darmowych pakietów mają teraz dokładnie tę samą wysokość, więc przy przełączaniu nic nie skacze. Na życzenie dotyczy to wszystkich stron z dużą listą.
- **Powiększenie, które się dopasowuje:** każdy krok pokazuje dokładnie jeden wiersz więcej lub mniej, a wiersze wypełniają listę. Na dole żaden wiersz nie jest już ucięty, niezależnie od wielkości okna.
- **Wiersz po wierszu:** przewijanie zawsze zatrzymuje się na całym wierszu, teraz także po przeciągnięciu paska. Koniec listy też jest całym wierszem.
- **W jednym miejscu:** *Ustawienia → Wygląd → Rozmiar list i całe wiersze*. Wybierzesz tam też stałą liczbę wierszy dla wszystkich trybów, wiersze na krok powiększenia i wiersze na ząbek kółka.
- **Tests:** +8 (`tests/test_list_size.py`)

## [3.0.4] – 2026-12-27

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +14 (`tests/test_card_farming.py`, `tests/test_engine_extras.py`, `tests/test_qt_free.py`)

## [3.0.3] – 2026-12-27

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +35 (`tests`)

## [3.0.2] – 2026-12-27

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +10 (`tests/test_real_games.py`), +4 (`tests/test_qt_boom.py`)

## [3.0.1] – 2026-12-27

### Zmienione – Łowca rankingów: miejsca i godziny na jednej liście, karty z liczbami na górze
- **Jedna lista zamiast dwóch:** następne miejsca i cele w godzinach są na jednej liście, posortowanej według godzin. Każdy wiersz pokazuje miejsce i godziny obok siebie. Przy celu takim jak 20 000 h widać też, na które miejsce prowadzi (≈ = szacunek).
- **Łatwiej czytać do końca:** co drugi wiersz jest cieniowany, a wiersz pod myszą się wyróżnia. *Ustawienia → Łowca rankingów → Cieniowanie listy miejsc i celów na przemian* oferuje wiersze, kolumny, oba lub nic.
- **Najpierw przegląd:** karty z tytułami, łącznym czasem gry, wartością konta i osiągnięciami są teraz nad łowcą rankingów. Można to wyłączyć (*Pokazuj karty z liczbami nad łowcą rankingów*).
- **Lepszy szacunek:** szybki lub wolny awans nie zniekształca już miejsc tuż pod top 100, a każdy wiersz liczy z tempem podanym nad listą.
- **Tests:** +6 (`tests/test_rank_places.py`, `tests/test_qt_rank.py`)

## [3.0.0] – 2026-12-27

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +11 (`tests`)

## [2.9.8] – 2026-12-27

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +16 (`tests/test_remote_settings.py`), +2 (`tests/test_qt_settings.py`)

## [2.9.7] – 2026-12-27

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +4 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`)

## [2.9.6] – 2026-12-27

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +14 (`tests/test_note_bundle.py`)

## [2.9.5] – 2026-12-26

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +14 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`), +1 (`tests/test_qt_chat.py`)

## [2.9.4] – 2026-12-26

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +1 (`tests/test_phones.py`)

## [2.9.2] – 2026-12-26

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +10 (`tests/test_rank_places.py`), +1 (`tests/test_qt_rank.py`)

## [2.9.1] – 2026-12-26

### Dodano – Asystent konfiguracji: krok po kroku przez najważniejsze ustawienia
- **Przy pierwszym uruchomieniu** zadaje po jednym pytaniu w dziewięciu krótkich krokach: język, konto Steam, czas gry, wygląd, telefon, AI, obrazy i co ma się stać po zamknięciu okna. Dobre propozycje są już wybrane lub oznaczone jako „zalecane”.
- **Nic nie jest obowiązkowe:** „Pomiń” zamyka go w każdej chwili, a wszystko można później zmienić w ustawieniach. Osobom, które już używają programu, nie przeszkadza. Znajdziesz go w każdej chwili w ustawieniach, w sekcji „Ogólne”.
- **Arabski:** kółka wyboru są teraz po prawej stronie, a ich tekst nie jest już ucinany.
- **Tests:** +27 (`tests/test_setup_guide.py`, `tests/test_qt_setup_guide.py`)

## [2.9.0] – 2026-12-26

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +1 (`tests/test_release_workflow.py`)

## [2.8.9] – 2026-12-26

### Zmienione – Pilot w telefonie: wszystko na jednej przejrzystej stronie, z jednym kodem QR
- **Trzy kroki od góry do dołu:** włącz, wybierz, gdzie chcesz używać telefonu, i sparuj go. Tuż poniżej są sparowane telefony. Wszystko, co rzadkie, jest uporządkowane w sekcji „Zaawansowane”.
- **„Tylko w domu” albo „W domu i poza domem”:** Cloudflare nie jest już drugim światem obok Twojego Wi-Fi, tylko do niego dochodzi. W domu wszystko nadal działa przez Wi-Fi.
- **Jeden kod QR zamiast dwóch:** strona zawsze pokazuje ten, który pasuje do Twojego wyboru. Przy „W domu i poza domem” skanujesz go raz, potem telefon sam przełącza się między Wi-Fi a skrzynką.

## [2.8.8] – 2026-12-26

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +2 (`tests/test_phones.py`)

## [2.8.6] – 2026-12-26

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +10 (`tests/test_tripwire.py`)

## [2.8.5] – 2026-12-26

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +24 (`tests/test_net_history.py`)

## [2.8.4] – 2026-12-26

### Zmienione – Łowca rankingów: proste odliczanie, drugi cel i suma w dniach
- **Odliczanie bez kafelków:** czas do następnego etapu jest teraz zapisany tak jak łączny czas gry, w jednej prostej linii: 3 dni · 21 h · 47 min · 49 s. Cały obszar jest bardziej zwarty.
- **Dwa cele naraz:** obok następnego etapu biegnie drugie odliczanie do odległego celu, 100 000 godzin, jeśli nie ustawisz inaczej (*Ustawienia → Łowca rankingów → Drugi cel obok, w godzinach*, 0 = wyłączone). W wąskim oknie stoją jedno pod drugim.
- **Suma w dniach:** pod łącznym czasem gry widać „= łącznie 730,4 dni”. To ten sam czas po przeliczeniu, nic do dodania. Na życzenie jest podzielony na dni, godziny, minuty i sekundy albo wyłączony (*Przelicz poniżej łączny czas gry na dni*).
- **Tests:** +3 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.8.1] – 2026-12-26

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +34 (`tests/test_release_calendar.py`, `tests/test_release_calendar_window.py`)

## [2.8.0] – 2026-12-26

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +32 (`tests/test_game_dice.py`, `tests/test_qt_dice.py`)

## [2.7.9] – 2026-12-26

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +44 (`tests/test_pc_power.py`)

## [2.7.8] – 2026-12-26

### Dodano – Rozszerzenie przeglądarki pokazuje na stronach Steam, jak daleko jest tu gra
- **Ramka na stronie gry:** w sklepie, w społeczności i przy kartach widzisz godziny, cel, osiągnięcia i to, czy gra działa. Jedno kliknięcie uruchamia ją lub zatrzymuje. Jeśli jest na Twojej darmowej liście, ramka też to mówi.
- **Małe znaczniki na obrazkach:** w wyszukiwarce, na listach i na stronie głównej każda gra z Twojej biblioteki ma swoje godziny. ▶ = działa, ✓ = cel osiągnięty.
- **Ikona w przeglądarce:** pokazuje, ile gier działa. Po kliknięciu widzisz je, zatrzymujesz pojedyncze oraz uruchamiasz lub zatrzymujesz czas gry.
- **Jak ją zdobyć:** Ustawienia → Rozszerzenie przeglądarki → „Skonfiguruj rozszerzenie” pokazuje trzy kroki. Działa w Chrome, Edge, Brave, Opera, Vivaldi i Firefox. Nie ma jej jeszcze w sklepach przeglądarek, więc wczytujesz ją z folderu; po aktualizacji programu odnawia się sama. Firefox zapomina ją po zamknięciu.
- **Prywatność:** rozmawia tylko z programem na tym samym komputerze, własnym kluczem. Nie widzi haseł ani logowania do Steam i nie może odblokować osiągnięć. Jeśli chcesz, może tylko patrzeć.
- **Tests:** +27 (`tests/test_browser_link.py`, `tests/test_browser_extension.py`, `tests/test_qt_browser.py`, `tests/test_release_workflow.py`, `tests/test_changelog_shared.py`)

## [2.7.7] – 2026-12-26

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +9 (`tests/test_remote_review.py`)

## [2.7.6] – 2026-12-26

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +5 (`tests/test_rank_digits.py`)

## [2.7.4] – 2026-12-26

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +8 (`tests/test_log_feed.py`, `tests/test_remote_relay.py`)

## [2.7.3] – 2026-12-26

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +1 (`tests/test_remote_server.py`)

## [2.7.2] – 2026-12-26

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +4 (`tests/test_phones.py`)

## [2.7.1] – 2026-12-25

### Naprawiono – Setup nie poddaje się już przez program, który dawno się zakończył
- **Pozostałości nie zatrzymują już Setupu:** czasem Windows trzyma zakończony program na liście do następnego restartu. Setup próbował go zamknąć, nie mógł i przerywał, niczego nie zmieniając. Teraz zauważa, że program jest zakończony, i działa dalej.
- **Błąd wygląda jak błąd:** ostatnia strona pokazuje krzyżyk, pisze „Niepowodzenie” zamiast „Gotowe” oraz podaje przyczynę i co zrobić.
- **Krótsze nazwy plików:** pobierane pliki nie mają już w nazwie „Python-Tkinter”. Zachowują to tylko dwa pliki aktualizacji, bo szukają ich starsze wersje. Strona wydania pokazuje je bez tego dopisku.
- **Nowe instalacje** trafiają do folderu „Steam Idle Automation”. Istniejące zostają na swoim miejscu.
- **Tests:** +5 (`tests/test_updater.py`, `tests/test_release_workflow.py`, `installer_ui/test/setup_test.dart`), `packaging/ci_live_setup.ps1`

## [2.7.0] – 2026-12-25

### Naprawiono – Jeden wpis na pasku zadań i w menu Start systemu Windows
- **Koniec z pozostałościami w ustawieniach paska zadań:** wpisy takie jak „SteamIdleAutomation.exe.sia-old7” są usuwane. Pochodziły z aktualizacji starego okna. Wpisy innych programów pozostają nietknięte.
- **Ikona pozostaje włączona:** jeśli włączono ją w ustawieniach paska zadań, a Windows o tym zapomni, program włączy ją ponownie. Jeśli ją wyłączysz, pozostanie wyłączona. Nowe ustawienie: „Utrzymuj ikonę włączoną w ustawieniach paska zadań”.
- **Jeden skrót o nazwie „Steam Idle Automation”:** bez „Python/Tkinter” w menu Start, na pulpicie i w „Zainstalowanych aplikacjach”. Zainstalowane kopie same zmieniają nazwy. Odinstalowanie przez „Zainstalowane aplikacje”.
- **Tests:** +16 (`tests/test_tray_places.py`, `tests/test_start_menu.py`, `tests/test_qt_background.py`, `tests/test_app_names.py`)

## [2.6.9] – 2026-12-25

### Naprawiono – Tryb samozniszczenia na Macu
- **Pamięć Maca jest widoczna:** czerwone ostrzeżenie i dziennik pokazują teraz także na Macu wolną i całkowitą pamięć oraz obciążenie procesora. Wcześniej była tam tylko kreska, a limit „Hamulec awaryjny” nigdy nie działał.
- **Po awarii:** aplikacja także na Macu rozpoznaje, czy uruchomiono ponownie cały komputer, czy zawiesiła się tylko aplikacja.
- **Tests:** +1 (`tests/test_self_destruct.py`)

## [2.6.8] – 2026-12-25

### Dodano – Steam Replay w podsumowaniu roku
- **Szósta strona, „Steam Replay”:** podsumowanie roku pokazuje teraz także to, co policzył sam Steam: godziny, gry, osiągnięcia, dni z rzędu, godziny na miesiąc i najczęściej grane gry, obok zapisów aplikacji.
- **Nic nie jest szacowane:** Steam liczy od 1 stycznia do 14 grudnia na wszystkich twoich urządzeniach, aplikacja tylko to, co uruchomiła na tym komputerze. Strona o tym mówi. Jeśli Steam nie poda liczb, zobaczysz dlaczego, a przycisk otworzy Replay na stronie Steam.
- **Uczciwa uwaga:** odczyt sprawdzono na prawdziwych publicznych Replay. Prywatny Replay wymaga logowania do Steam lub klucza Web API; to sprawdzono dotąd tylko na symulowanym Steam.
- **Tests:** +17 (`tests/test_steam_replay.py`, `tests/test_qt_review.py`)

## [2.6.7] – 2026-12-25

### Naprawiono – Błędne nagłówki w ustawieniach
- **Wróciły właściwe nazwy:** „Sparowane telefony” nazywało się „Historia cen”, a „Logowanie do Steam przez telefon” nazywało się „Playlisty”, z niewłaściwym objaśnieniem. Dwie części aplikacji używały tej samej nazwy wewnętrznej dla różnych tekstów.
- **To się nie powtórzy:** nowy test znajduje nazwy wewnętrzne użyte dwa razy.
- **Tryb samozniszczenia:** po zamknięciu czerwonego ostrzeżenia jego klucz startowy od razu traci ważność. Dotąd działał, dopóki okno nie zniknęło.
- **Tests:** +2 (`tests/test_i18n_consistency.py`)

## [2.6.6] – 2026-12-25

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +31 (`tests/test_self_destruct.py`, `tests/test_qt_boom.py`)

## [2.6.5] – 2026-12-25

### Dodano – Wymiana zdublowanych kart ze znajomymi
- **„Wymiana kart” w ekwipunku:** program porównuje twoje zdublowane karty z publicznymi ekwipunkami znajomych i pokazuje wymiany jeden za jeden, zawsze ta sama gra i ten sam rodzaj. Inne osoby dodasz ich linkiem wymiany.
- **Tylko patrzy:** program nigdy nie wysyła, nie przyjmuje ani nie potwierdza oferty. Pokazuje dokładną listę i otwiera stronę wymiany Steam w przeglądarce; ofertę składasz, wysyłasz i potwierdzasz samodzielnie. Wiadomość na czat jest gotowa do skopiowania.
- **„Wymiana kart” w ustawieniach:** co każdy może dostać, ile sztuk zostaje, karty foliowane, ukończone odznaki, limit ceny, pomijane gry i przerwa między ekwipunkami. W wąskim oknie ekwipunek pokazuje teraz listę zamiast uciętych kart.
- **Tests:** +35 (`tests/test_card_swap.py`, `tests/test_qt_card_swap.py`)

## [2.6.4] – 2026-12-25

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +27 (`tests/test_giveaways.py`, `tests/test_giveaways_window.py`)

## [2.6.2] – 2026-12-25

### Naprawiono – Rzadka awaria przy otwieraniu lub zamykaniu okna
- **Pamięć jest zawsze sprzątana we właściwym miejscu:** Od 2.2.8 przy otwartym oknie sprząta tylko wątek, który je rysuje. Przy starcie i zamykaniu mógł to jeszcze zrobić inny wątek i rozebrać okno, które do niego nie należy. Teraz zasada obowiązuje od pierwszego okna do samego końca.
- **Dlaczego to ważne przy aktualizacjach:** Gdy stara wersja się zamyka, przekazuje pracę nowej. Awaria w tej chwili mogłaby to przekazanie uniemożliwić.
- **Tests:** +1 (`tests/test_qt_sweep.py`)

## [2.6.1] – 2026-12-25

### Dodano – Lista obserwowanych z alarmem cenowym dla rynku Steam
- **„Obserwowane” w ekwipunku:** dodawaj przedmioty prawym przyciskiem, z ekwipunku lub całego rynku, albo linkiem strony rynku. Dla każdego wybierasz najniższą i najwyższą wymarzoną cenę, zmianę w procentach, okres i własny odstęp.
- **Tylko informuje:** alarm nigdy niczego nie kupuje ani nie sprzedaje i pyta Steam bez twojego logowania. Odzywa się raz, jest gotowy ponownie, gdy cena się cofnie, i trafia na PC oraz telefon. W czasie ciszy czeka na jej koniec.
- **„Alarm cenowy” w ustawieniach:** jak często sprawdza, która cena się liczy, ile sprawdzeń z rzędu potrzeba, przypomnienia, cisza i przerwa między pytaniami. Gdy dla Steam to za dużo, sam zwalnia.
- **Tests:** +27 (`tests/test_market_watch.py`)


## [2.6.0] – 2026-12-25

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +35 (`tests/test_outlets.py`, `tests/test_outlets_windows.py`)

## [2.5.9] – 2026-12-25

### Zestawy osiągnięć z celami
- **Karta „Zestawy”:** Kliknij grę prawym przyciskiem → osiągnięcia → „Zestawy”. Każda aktualizacja, DLC lub klasa, którą Steam podaje jako zestaw, ma własny wiersz z paskiem, tym, czego brakuje, i tym, co nieosiągalne.
- **Cel dla zestawu:** 50%, liczba albo 0, by go nie ruszać. „Odblokuj do celu” odblokowuje dokładnie tyle, domyślnie najpierw najczęstsze.
- **Tryb automatyczny się tego trzyma:** Gdy wszystkie zestawy są u celu, gra zostaje odhaczona, a miejsce dostaje następna. Nowy cel otwiera ją ponownie.
- **Ręcznie też:** Osiągnięcia z brakującego DLC i zarchiwizowane mają znak 🧩 i są pomijane przy ręcznym odblokowywaniu, tak jak dotąd w trybie automatycznym.
- **Uczciwy wynik:** Po zapisie program sprawdza jeszcze raz i podaje, ile Steam pominął, odrzucił lub cofnął.
- **Tests:** +27 (`tests/test_ach_sets.py`)

## [2.5.8] – 2026-12-25

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +41 (`tests/test_chat.py`, `tests/test_chat_desk.py`, `tests/test_chat_texts.py`, `tests/test_qt_chat.py`)

## [2.5.7] – 2026-12-25

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +23 (`tests/test_phones.py`)

## [2.5.6] – 2026-12-25

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +12 (`tests/test_qt_late_pages.py`)

## [2.5.5] – 2026-12-25

### Dodano – Zapisy gier spoza Steam, bezpieczniejszy rejestr
- **Gry spoza Steam:** Karta zapisów znajduje teraz także zapisy gier, które dodano do Steam ręcznie, oraz gier w podanych folderach. Szuka ich w bazie Ludusavi (około 2700 gier, których nie ma na Steam, oraz te, które istnieją też gdzie indziej).
- **Własne gry:** Dla wszystkiego, czego nie zna żadna lista, wpisz nazwę i wskaż foldery lub pliki. Tworzenie kopii i przywracanie działa jak w każdej innej grze. Całe dyski i foldery takie jak Dokumenty są odrzucane.
- **Bezpieczne przywracanie rejestru:** Przed przywróceniem powstaje teraz także kopia obecnych kluczy rejestru, a pytanie wymienia te klucze. Zapisywane są tylko klucze, które baza przypisuje tej grze; cała reszta kopii jest pomijana. Jeśli część kopii jest uszkodzona, nic nie zostanie zmienione.
- **Koniec z uciętymi wartościami:** Gry na silniku Unity zapisują niektóre liczby w nietypowej postaci, którą kopie dotąd ucinały w połowie. Teraz zostają zachowane bajt po bajcie. Nowe opcje: także klucze dla wszystkich użytkowników, zachowanie nowszych wartości lub dokładne przywrócenie, limit rozmiaru. Zapisy w rejestrze gier działających przez Proton w Linuksie nie są jeszcze obsługiwane.
- **Tests:** +28 (`tests/test_other_saves.py`), +3 (`tests/test_qt_saves.py`)


## [2.5.4] – 2026-12-25

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +27 (`tests/test_pace_templates.py`)


## [2.5.3] – 2026-12-25

### Naprawiono – Okno stało w miejscu, choć pracowało tylko tło
- **Free Packages:** Strona wciąż od nowa czytała długą listę pakietów Steam w samym oknie. Teraz dzieje się to w tle i tylko wtedy, gdy Steam zmienił listę.
- **Ekwipunek i statystyki:** Ceny po opłatach są liczone raz na cenę zamiast raz na wiersz. Statystyki są liczone obok okna.
- **Żadna gra nie ginie przy aktualizacji:** Jeśli Windows lub program czyszczący opróżnił folder tymczasowy, pojedynczych gier nie dało się przekazać nowej wersji. Teraz folder jest po prostu tworzony ponownie.
- **Dziennik wskazuje winnego:** Jeśli okno nie odpowiada dłużej niż 1,5 sekundy, dziennik zapisuje też, która inna część programu była zajęta.
- **Tests:** +1 (`tests/test_free_dlc.py`), +2 (`tests/test_library.py`), +1 (`tests/test_self_update.py`), +2 (`tests/test_window_never_queues.py`)

## [2.5.1] – 2026-12-25

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +22 (`tests/test_net_watch.py`)

## [2.4.9] – 2026-12-25

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +3 (`tests/test_rank_hunter.py`, `tests/test_remote_details.py`), +1 (`tests/test_qt_rank.py`)

## [2.4.8] – 2026-12-25

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +3 (`tests/test_log_feed.py`)

## [2.4.7] – 2026-12-25

### Naprawiono – „19 jeszcze niewczytanych”, choć wszystko już było
- **Poprawne liczenie:** Pakiety ze strumienia na żywo i darmowe DLC były na liście, ale nie w liczbie *wczytanych*. Strona domagała się więc pakietów, których żadne kliknięcie nie mogło wczytać. Teraz liczy się wszystko, co jest na liście, a czegoś brakuje tylko wtedy, gdy wyszukiwanie naprawdę się nie skończyło.
- ***Wczytaj WSZYSTKO* odpowiada:** Podczas dodawania pakietów lub czekania na Steam kliknięcie nie pokazywało niczego. Teraz krótki komunikat podaje wynik.
- **Tests:** +3 (`tests/test_free_engine.py`)

## [2.4.6] – 2026-12-24

### Nowość – Każda gra przynosi swoje darmowe DLC
- **Najpierw gra, zaraz za nią DLC:** przy każdej dodanej grze program pyta Steam, które z jej DLC są darmowe, i ustawia je jako następne. Gra podstawowa już wtedy jest, więc „wymaga gry podstawowej” im się nie zdarza.
- **Gry, które już masz:** są przeglądane w tle i ponownie po 14 dniach. Znaleziska są na liście z liczbą osiągnięć. To, co kosztuje, odpada.
- **Darmowe, ale tylko przez Steam:** niektóre darmowe DLC nie mają pakietu w sieci i może je dodać tylko sam Steam. Zostają wśród pominiętych, prawy przycisk otwiera je w Steam, a na życzenie program robi to sam.
- **Ty decydujesz:** dziewięć opcji w nowym polu *Darmowe DLC do twoich gier*: które gry, co idzie na początek, co dodawać bez startu, powiadomienia i jak często sprawdzać ponownie.
- **Tests:** +26 (`tests/test_free_dlc.py`)

## [2.4.5] – 2026-12-24

### Naprawiono – Zacięcie na 244 z 1001: reszta należy do DLC
- **Sesja idzie dalej:** Steam nie odblokowuje osiągnięć z DLC, którego nie ma na koncie, a program i tak pukał do każdych drzwi. Teraz najpierw pyta Steam, pomija je, odhacza grę, gdy cała reszta jest gotowa, i oddaje miejsce następnej. Pomijane są też osiągnięcia zarchiwizowane przez twórcę.
- **„Brakujące DLC”:** przycisk nad listą osiągnięć pokazuje każde takie DLC z grą, liczbą osiągnięć i ceną. Darmowe otwiera się w Steam jednym kliknięciem; program sam nigdy niczego nie kupuje ani nie dodaje.
- **Wraca sama:** gdy DLC jest już na koncie, 10 minut po otwarciu go w Steam albo po 7 dniach gra znów jest otwarta. Wszystko można ustawić lub wyłączyć.
- **Bez przerwy po odmowie:** gdy Steam odrzuci osiągnięcie, program nie czeka już przed następnym.
- **Tests:** +27 (`tests/test_dlc_sets.py`)

## [2.4.4] – 2026-12-24

### Dodano – Historia cen całego rynku
- **„Historia cen całego rynku” (domyślnie wyłączone):** wczytuje, ile kosztował każdy z około 460 000 przedmiotów, odkąd istnieje: najpierw twoje, powoli i bez twojego logowania. Trwa to mniej więcej sześć do siedmiu tygodni działania i zajmuje około pół gigabajta; program oblicza jedno i drugie przed startem. Idzie dalej po każdym ponownym uruchomieniu, można to wstrzymać i czeka, gdy wczytuje się ekwipunek albo lista rynku. Zakres, kolejność, okres, tempo i rozmiar da się ustawić.
- **„Jak często aktualizować”:** twoje przedmioty (codziennie) i cały rynek (co 7 dni, wcześniej 30) mają teraz osobne odstępy, od codziennie do raz w roku albo tylko ręcznie. Zanim cały rynek będzie wczytywany codziennie, program ostrzega liczbami: około 14 GB pobierania miesięcznie.
- **Wczytane raz, uzupełniane za darmo:** potem każda aktualizacja listy rynku dopisuje nową cenę. Widok rynku ma kolumnę 30 dni, a wykres otwiera się bez ponownego pytania Steam.
- **Tests:** +26 (`tests/test_market_history.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.3] – 2026-12-24

### Zmieniono – Wszystkie ustawienia pamięci podręcznej w jednym miejscu
- **Wszystko w Ustawieniach → „Pamięć podręczna i katalog Steam”:** opcje ekwipunku, historii, cen rynkowych, pakietów gier, ProtonDB, czasu przejścia, odsetków osiągnięć, rodziny, rankingów, pingów i obrazów były rozrzucone po innych stronach i oknach. Teraz są tutaj, uporządkowane tematycznie; wszystkie twoje wartości pozostają bez zmian.
- **Szybko do znalezienia:** przyciski u góry prowadzą do każdego tematu. Wyszukiwarka znajduje też historię twoich przedmiotów, a wynik prowadzi prosto we właściwe miejsce.
- **Historię łatwiej wczytać:** obok jej opcji są przyciski, by ją pokazać, odczytać ekwipunek teraz i wczytać historię cen. W starych miejscach pozostaje przycisk prowadzący do ustawień pamięci podręcznej.
- **Tests:** +2 (`tests/test_qt_settings.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.2] – 2026-12-24

### Naprawiono – Zacięcia podczas wczytywania ekwipunku
- **Koniec z przestojami:** przy dużym ekwipunku okno potrafiło raz po raz stawać na kilka sekund, gdy wczytywały się ceny lub ich historia. W naszym pomiarze z 1137 wierszami lista wypełnia się teraz około 14 razy szybciej, a gdy otwarta jest inna strona, nic nie jest liczone.
- **Rynek Steam mówi, dlaczego czeka:** robi przerwę, gdy ekwipunek odpytuje Steam, ale pokazywał tylko pytanie o gry z rynkiem. Teraz widać, że czeka i że nic nie przepada.
- **Od razu dalej po ponownym uruchomieniu:** rusza natychmiast od zapisanego miejsca, bez ponownego pobierania listy gier.
- **Tests:** +2 (`tests/test_inventory.py`), +1 (`tests/test_market_catalog.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.1] – 2026-12-24

- **Jaśniejsze ustawienia:** „Samo wczytuj wszystko ponownie” nazywa się teraz „Aktualizuj automatycznie”, przy rynku Steam i przy pakietach. Na rynku Steam nic nie jest usuwane. Karta rynku mówi też, którą grę właśnie czyta: zaczyna od samego Steam.
- **Tests:** +10 (`tests/test_app_names.py`), +1 (`tests/test_market_catalog.py`)

## [2.4.0] – 2026-12-24

### Dodano – Dziennik ekwipunku
- **Każdy przedmiot ma historię (domyślnie wyłączona):** po włączeniu każde wczytanie ekwipunku zapisuje z datą i godziną, co jest nowe, co zniknęło, czego jest więcej lub mniej oraz co podrożało lub staniało. Jeśli Steam nie wyda ekwipunku jakiejś gry, nie liczy się on jako zniknięty. Wcześniejszego czasu nie da się odtworzyć.
- **„Historia”:** nowy widok pokazuje wszystkie zmiany; „Co było danego dnia” pokazuje, co było dowolnego dnia i ile było wtedy warte. Kliknięcie przedmiotu prawym przyciskiem i „Liczba i cena w czasie” pokazuje wykres, listę i eksport do CSV.
- **Sam wybierasz, jak długo:** 3, 7, 14 lub 30 dni, 3 lub 6 miesięcy, 1 rok, wszystko albo własna liczba dni; dla wszystkich przedmiotów albo dla jednego. Przy krótszym czasie program pyta, zanim usunie starsze wpisy. Ekwipunek może być czytany samoczynnie co 24 godziny, żeby nie brakowało żadnego dnia.
- **Wykresy** cen i wartości mają teraz także 3, 7 i 14 dni oraz 6 miesięcy.

### Naprawiono – Rzadka awaria
- **Szukanie zawieszenia mogło samo wywołać awarię:** Od v2.3.9 dziennik zapisuje, gdzie okno się zawiesiło. Przy sprawdzaniu do połowy narysowana część okna mogła istnieć zbyt długo, a program mógł ulec awarii. Teraz tylko odczytuje.
- **Tests:** +21 (`tests/test_inventory_log.py`), +4 (`tests/test_qt_inventory.py`), +1 (`tests/test_window_never_queues.py`)

## [2.3.9] – 2026-12-24

### Naprawiono – Okno czekało na pamięć podręczną
- **Lista zmian bez przestoju:** była już w pamięci podręcznej, ale przy otwieraniu okno musiało czekać, aż inna część programu skończy zapisywać dużą listę. Krótko po starcie mogło to trwać kilka sekund. Teraz jest odczytywana obok okna.
- **Odczyt nie czeka już na zapis:** dotyczy to wszystkich list w pamięci podręcznej, na przykład cen, pakietów i biblioteki.
- **Dziennik mówi, gdzie się zacięło:** jeśli okno nie odpowiada dłużej niż 1,5 sekundy, dziennik zapisuje, co właśnie robiło.
- **Tests:** +6 (`tests/test_window_never_queues.py`)

## [2.3.8] – 2026-12-24

### Dodano – Ekwipunek pamięta wszystko
- **Zawartość i ceny zostają:** strona Ekwipunek otwiera się od razu z ostatnim znanym stanem, także bez internetu i bez logowania. Stare ceny szarzeją, zamiast znikać. Nic nie jest sprzedawane według starej ceny; najpierw program pyta Steam ponownie.
- **„Historia cen”:** kliknięcie prawym przyciskiem na przedmiot pokazuje wykres z liczbą sprzedanych sztuk; jest też kolumna z trendem 30 dni i eksport do CSV. „Wartość w czasie” pokazuje, ile twój ekwipunek był wart dzień po dniu.
- **„Cały rynek” (domyślnie wyłączone):** zapisuje około 460 000 przedmiotów z ceną i ofertami w pamięci podręcznej i pozwala je przeszukiwać. Pyta powoli i bez twojego logowania, pamięta miejsce i można to wstrzymać. Wszystkie limity da się ustawić.
- **Tests:** +16 (`tests/test_price_history.py`), +22 (`tests/test_market_catalog.py`), +2 (`tests/test_qt_inventory.py`)

## [2.3.7] – 2026-12-24

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +3 (`tests/test_remote_relay.py`, `tests/test_remote_server.py`), +1 (`tests/test_phone_texts.py`)

## [2.3.6] – 2026-12-24

### Naprawiono – Znalezione w dzienniku codziennego użycia
- **Plik w użyciu nie jest już uznawany za uszkodzony:** gdy program antywirusowy lub synchronizujący na chwilę blokował plik ustawień, program brał starszą kopię zapasową. Teraz chwilę czeka i czyta plik jeszcze raz.
- **Gry odrzucane przez Steam:** bez licencji na Twoim koncie kończyły się błędem przy każdym uruchomieniu. Jeśli Steam odrzuci grę dwa razy, choć jest online, zostaje ona teraz na pewien czas pominięta i sprawdzona ponownie później.
- **Ekwipunek i rynek:** jeśli Społeczność Steam nie rozpoznaje Twojego logowania, strona ekwipunku pokazuje teraz przycisk, który do niego prowadzi. Program nie czeka też już w kółko do 20 sekund.
- **Pomocnik wydarzeń:** po ostatniej grze z listy daje Steam chwilę na dodanie przedmiotu z wyprzedaży, zanim zakończy na dany dzień.
- **Tests:** +3 (`tests/test_safe_store.py`), +2 (`tests/test_event_helper.py`), +2 (`tests/test_together.py`), +1 (`tests/test_community_login.py`), +1 (`tests/test_licence.py`), +1 (`tests/test_qt_inventory.py`)

## [2.3.5] – 2026-12-24

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +16 (`tests/test_qt_update_seen.py`)

## [2.3.3] – 2026-12-24

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +12 (`tests/test_ping_history.py`)

## [2.3.2] – 2026-12-24

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

## [2.2.8] – 2026-12-24

### Zmieniono – Tylko jedno okno
- **Klasycznego okna już nie ma:** było rysowane w Tkinterze i zacinało się. Kto go używał, po aktualizacji bez żadnych działań dostaje nowe okno (Qt); ustawienia i działające gry zostają. Wrócić można przez starsze wersje w oknie aktualizacji albo dzięki pożegnalnemu wydaniu.
- **Teraz także w nowym oknie:** przycisk do darmowego klucza IsThereAnyDeal, „32/32 pełne” u góry, wskazówka przy kluczu API o złej długości, komunikat, gdy zapis się nie uda, i więcej wierszy w dzienniku.
- **Rzadka awaria zaraz po starcie:** pamięć jest teraz sprzątana tylko w wątku, który rysuje okno, nigdy w trakcie rysowania. To była najbardziej prawdopodobna przyczyna.
- **Tests:** +5 (`tests/test_farewell.py`), +5 (`tests/test_qt_sweep.py`)

## [2.2.7] – 2026-12-24

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +4 (`tests/test_slot_share.py`)

## [2.2.6] – 2026-12-24

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

## [2.2.4] – 2026-12-24

### Naprawiono – Wyszukiwanie pakietów
- **Stare pakiety znikają:** Gdy katalog pakietów był po raz pierwszy kompletny, wyszukiwarka mogła dalej pokazywać nieaktualne pakiety. Teraz znikają od razu.
- **Tests:** +1 (`tests/test_steam_packages.py`)

## [2.2.3] – 2026-12-24

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

## [2.2.2] – 2026-12-24

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

## [2.2.1] – 2026-12-24

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +11 (`tests/test_ach_reach.py`)

## [2.2.0] – 2026-12-24

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +29 (`tests/test_version_back.py`, `tests/test_qt_background.py`)

## [2.1.9] – 2026-12-24

### Naprawiono
- **Ustawienia w nowym oknie:** opcje pod zwiniętym blokiem *Zaawansowane* znikały razem z nim, na przykład tabela pamięci podręcznych. Znów są widoczne.

- **Tests:** +30 (`tests/test_steam_packages.py`, `tests/test_steam_packages_ui.py`)

## [2.1.8] – 2026-12-24

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +16 (`tests/test_live_hours.py`, `tests/test_calm_window.py`)

## [2.1.7] – 2026-12-24

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +7 (`tests/test_limit_watch.py`)

## [2.1.6] – 2026-12-24

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +22 (`tests/test_remote_relay.py`, `tests/test_relay_setup.py`, `tests/test_relay_windows.py`)

## [2.1.5] – 2026-12-23

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +30 (`tests/test_folder_merge.py`, `tests/test_folder_connect_tk.py`, `tests/test_qt_settings.py`)

## [2.1.4] – 2026-12-23

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** `tests/test_kept.py`, `tests/test_store_pictures.py`, `tests/test_pictures.py`, `tests/test_cache_manager.py`

## [2.1.3] – 2026-12-23

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +8 (`tests/test_dialog_place_and_counts.py`, `tests/test_changelog.py`, `tests/test_folder_move.py`)

## [2.1.2] – 2026-12-23

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Testy:** +5 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.1.1] – 2026-12-23

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +26 (`tests/test_bundles.py`, `tests/test_cart.py`, `tests/test_bundles_tab.py`)

## [2.1.0] – 2026-12-23

### Nowość – Filtrowanie listy czasu gry
- **Karty nad listą czasu gry:** *Wszystkie*, *Otwarte*, *Gotowe* i *Pominięte*, każda z liczbą gier, tak jak w Osiągnięciach i Free Packages. W oknie klasycznym i nowym.
- **Zawsze na żywo:** gra, która osiągnie cel, sama przechodzi z *Otwarte* do *Gotowe*. Wybrana kolejność zostaje, a czas gry i osiągnięcia pamiętają każde swoją kartę.
- **Tests:** +3 (`tests/test_playtime_tabs.py`)

## [2.0.9] – 2026-12-23

### Nowość – Podświetlenie komputera w kolorach okna
- **Klawiatura, mysz, wentylatory i pamięć biorą udział:** pokazują te same ruchome kolory co krążące światło okna, w tym samym rytmie. Powolna kometa płynie od diody do diody, zamiast przeskakiwać.
- **Dwie drogi, nic do instalowania:** przez OpenRGB, jeśli już go używasz (włącz tam „SDK Server”), w przeciwnym razie przez dynamiczne oświetlenie Windows, które działa tylko, gdy okno jest na wierzchu.
- **Poprzednie podświetlenie wraca:** po wyłączeniu opcji, po zamknięciu programu, a po awarii przy następnym uruchomieniu. Kolory nigdy nie są zapisywane w pamięci urządzeń.
- **Domyślnie wyłączone, z wieloma opcjami:** efekt, kolory, kierunek, tempo, jasność, jedno światło przez wszystkie urządzenia albo całe okrążenie na każdym, tylko gdy działają gry, i pole wyboru dla każdego urządzenia. W obu oknach.
- Eksperymentalne: jeszcze nie testowano z prawdziwymi urządzeniami RGB. Niezależnie od tego, czy u ciebie działa, napisz nam o tym w zgłoszeniu na GitHubie.
- **Tests:** +24 (`tests/test_rgb_sync.py`, `tests/test_qt_rgb.py`)

## [2.0.8] – 2026-12-23

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Testy:** +28 (`tests/test_playlists.py`, `tests/test_qt_playlists.py`)

## [2.0.7] – 2026-12-23

### Ulepszono – Nowe okno działa płynnie
- **Motywy i strony:** nowy motyw nie zamraża już okna. To, co widzisz, zmienia się od razu, reszta podąża za tym. Strony i menu otwierają się bez wolnej animacji, a duże grupy ustawień budują się stopniowo.
- **Biegnące światło:** wolna kometa sunie teraz równomiernie, zamiast poruszać się skokami.
- **Listy:** wszystkie uruchomione gry są zielone. Kliknięcie w puste miejsce usuwa zaznaczenie, a zaznaczenie zostaje przy swojej grze, gdy lista się skraca lub wydłuża. Enter otwiera zaznaczoną grę, menu gry informuje o brakującej licencji, a skopiowanie AppID jest potwierdzane.
- **Testy:** +15 (`tests/test_qt_quick.py`)

## [2.0.6] – 2026-12-23

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +17 (`tests/test_apple_connect.py`)

## [2.0.5] – 2026-12-23

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +7 (`tests/test_remote_details.py`)

## [2.0.4] – 2026-12-23

### Ulepszono – Najpierw okno, potem reszta
- **Okno nie zawiesza się już po starcie:** niewidoczna strona ustawień była budowana przy każdym starcie i blokowała okno, dopóki czytana była biblioteka. Teraz dzieje się to dopiero po otwarciu strony. W teście z biblioteką czytaną 8 sekund najdłuższe zawieszenie spadło z 8 sekund do pół sekundy (Linux).
- **Po kolei:** najpierw uruchomione gry i przegląd. Logowanie do Steam, katalog Steam i sprawdzanie profilu następują pojedynczo. Biblioteka nie czeka też już do 20 sekund na niewidoczną przeglądarkę, która odnawia logowanie. W ustawieniach ogólnych można wybrać *Wszystko naraz* i ustawić przerwy.
- **Naprawiono – start tuż przed aktualizacją przepadał:** jeśli po naciśnięciu Start program uruchomił się ponownie z powodu aktualizacji, gdy biblioteka była jeszcze czytana, nowa wersja o tym nie wiedziała. Teraz to ona uruchamia gry. Po aktualizacji biblioteka jest czytana raz zamiast dwa razy.
- **Naprawiono – zamknięte okno naprawdę się kończy:** na jednym komputerze program klasycznego okna po zamknięciu pozostawał niewidoczny i godzinami trzymał zarezerwowane 2 GB. Teraz kończy się zaraz po zapisaniu, tak jak nowe okno.
- **Testy:** +19 (`tests/test_start_order.py`, `tests/test_qt_start_order.py`, `tests/test_window_choice.py`)

## [2.0.3] – 2026-12-23

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +22 (`tests/test_phone_login.py`, `tests/test_phone_login_windows.py`)

## [2.0.2] – 2026-12-23

### Ulepszone – Jedna czwarta pamięci
- **Dużo mniej RAM:** z całym katalogiem Steam (317 000 aplikacji) okno zajmowało 1393 MB, teraz 331 MB (zmierzone w Linuksie).
- **Ty wybierasz:** w „Pamięć podręczna i katalog Steam” są *Automatycznie*, *Wszystko w RAM* i *Tylko aktywna część* (210 MB w tym samym teście). *Automatycznie* trzyma wszystko od 24 GB RAM; granicę i liczbę aplikacji, które zostają, można ustawić. Przy *Tylko aktywna część* wyszukiwanie w sklepie z filtrami trwa kilka sekund.
- **Lżejsze procesy gier:** mały proces każdej gry nie wczytuje już ustawień. Przy 32 grach naraz to się sumuje.
- **Testy:** +18 (`tests/test_catalog_memory.py`, `tests/test_qt_stop_all.py`)

### Naprawiono
- **Nowe okno i tryb serwera:** odpowiedź „Tak” na pytanie o zakończenie działającego trybu serwera dawała tylko komunikat, że się zakończył. Teraz naprawdę się kończy.

## [2.0.1] – 2026-12-23

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Testy:** +16 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.0.0] – 2026-12-23

### Naprawiono – Qt
- **Nowe okno (Qt) zawiesza się znacznie rzadziej:** praca w tle ustępuje miejsca, gdy okno się rysuje.
- **Tests:** +30 (`tests/test_login_pause.py`, `tests/test_give_way.py`, `tests/test_free_engine.py`)

## [1.9.9] – 2026-12-23

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Tests:** +11 (`tests/test_limit_watch.py`)

## [1.9.8] – 2026-12-23

### Nowość – Podsumowanie roku
- **Akta osobowe Twojego komputera:** przycisk *Podsumowanie roku* na stronie statystyk otwiera teczkę z pięcioma kartami: Karta pracy, Zmiany, Zadania, Pochwały, Opinia. Każdą kartę można zapisać jako obrazek.
- **Tylko to, co potwierdzone:** liczy zapisane sesje i czasy odblokowania ze Steam, niczego nie szacuje i podaje, od którego dnia są dane. Przy pierwszym uruchomieniu odczytuje starsze sesje z własnego dziennika programu. Przy kilku kontach Steam pomija to, bo dziennik nie mówi, czyja była sesja.
- **Sześć opcji:** na przykład liczba gier na liście, ukrywanie nazw gier albo rzeczowe zdania zamiast przymrużenia oka.
- **Tests:** +37 (`tests/test_play_history.py`, `tests/test_qt_review.py`, `tests/test_review_open.py`, `tests/test_qt_review_window.py`)

## [1.9.7] – 2026-12-23

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Testy:** +29 (`tests/test_stop_all.py`, `tests/test_qt_stop_all.py`)

## [1.9.6] – 2026-12-23

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Testy:** +18 (`tests/test_morning_report.py`, `tests/test_morning_windows.py`, `tests/test_qt_morning.py`)

## [1.9.5] – 2026-12-23

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Testy:** +26 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [1.9.4] – 2026-12-23

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Testy:** +17 (`tests/test_tripwire.py`)

## [1.9.3] – 2026-12-23

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Testy:** +29 (`tests/test_inventory.py`, `tests/test_qt_inventory.py`, `tests/test_inventory_tab.py`)

## [1.9.2] – 2026-12-23

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Testy:** +38 (`tests/test_steam_deck.py`, `tests/test_remote_server.py`, `tests/test_release_workflow.py`)

## [1.9.1] – 2026-12-23

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Testy:** +15 (`tests/test_trade_stock.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.9.0] – 2026-12-23

### Naprawiono – Lista pamięci podręcznych
- Kliknięcie nazw tagów lub nazw z Warsztatu na liście pamięci podręcznych znów pokazuje, do czego służy dana pamięć, zamiast niczego.
- **Testy:** +24 (`tests/test_game_facts.py`, `tests/test_collection_rules.py`, `tests/test_qt_store.py`, `tests/test_qt_tools.py`)

## [1.8.9] – 2026-12-23

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Testy:** +21 (`tests/test_community_login.py`, `tests/test_market.py`, `tests/test_market_window.py`, `tests/test_qt_market.py`)

## [1.8.8] – 2026-12-23

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Testy:** +30 (`tests/test_phone_push.py`, `tests/test_push_windows.py`, `tests/test_remote_server.py`)

## [1.8.7] – 2026-12-23

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Testy:** +5 (`tests/test_window_tray.py`, `tests/test_qt_background.py`)

## [1.8.6] – 2026-12-23

### Naprawiono – Okno zostaje na swoim monitorze
- **Po aktualizacji przy zminimalizowanym oknie:** małe okno mogło potem otworzyć się na głównym monitorze. Teraz najpierw trafia na swoje miejsce, a dopiero potem jest minimalizowane.
- **Przeniesione lub ukryte:** zmaksymalizowane okno przeniesione na inny monitor skrótem Win + Shift + strzałka następnym razem otworzy się tam, a okno ukryte obok zegara zachowuje ostatnie miejsce.
- **Testy:** +5 (`tests/test_restart_responsive.py`)

## [1.8.5] – 2026-12-23

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Testy:** +9 (`tests/test_update_auto.py`)

## [1.8.4] – 2026-12-23

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Testy:** +40 (`tests/test_steam_stream.py`, `tests/test_free_live.py`, `tests/test_free_engine.py`, `tests/test_cache_store.py`, `tests/test_engine_catalog.py`)

## [1.8.3] – 2026-12-22

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Testy:** +29 (`tests/test_folder_move.py`, `tests/test_qt_settings.py`)

## [1.8.2] – 2026-12-22

### Naprawiono – Czas gry jest liczony tylko raz
- **Po zatrzymaniu lub pauzie:** sesja nie jest już dodawana do godzin, które Steam zdążył zaktualizować. Wcześniej takie gry uchodziły za ukończone i były pomijane przy następnym starcie, aż do ponownego uruchomienia programu.
- **Testy:** +7 (`tests/test_live_hours.py`)

## [1.8.1] – 2026-12-22

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Testy:** +4 (`tests/test_steam_login.py`, `tests/test_restart_responsive.py`, `tests/test_qt_free.py`)

## [1.8.0] – 2026-12-22

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Testy:** +9 (`tests/test_free_engine.py`, `tests/test_self_update.py`, `tests/test_update_auto.py`, `tests/test_qt_background.py`, `tests/test_restart_responsive.py`)

## [1.7.9] – 2026-12-22

### Zmieniono – Uporządkowane nowe okno z powiększeniem
- **Każde zadanie ma własną pozycję w menu:** czas gry, osiągnięcia i *Darmowe pakiety* stoją teraz obok siebie, w grupach *Idlowanie*, *Gry* i *Wyniki*. Menu pokazuje nazwy i liczbę działających gier.
- **Przełączenie naprawdę przełącza:** po kliknięciu osiągnięć stara lista czasu gry nie zostaje już na ekranie, gdy program jest zajęty. Pola wyszukiwania znów stoją nad swoimi kolumnami.
- **Powiększenie:** listy można powiększyć lub zmniejszyć przyciskami obok wyszukiwania, Ctrl + kółko myszy albo Ctrl + i Ctrl − (70–250 %). Można też powiększyć całe okno (80–200 %, po ponownym uruchomieniu).
- **Ustawienia jak w Windows:** zwarte, na środku i podzielone na pięć działów zamiast rozciągnięte na cały ekran. Aktualizacje mają własną stronę.
- **Testy:** +10 (`tests/test_qt_smooth.py`, `tests/test_qt_settings.py`)

## [1.7.8] – 2026-12-22

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Testy:** +6 (`tests/test_store_pictures.py`)

## [1.7.7] – 2026-12-22

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Testy:** +27 (`tests/test_update_auto.py`, `tests/test_qt_background.py`)

## [1.7.6] – 2026-12-22

### Nowość – Numery wierszy na każdej liście gier
- **Numery po lewej stronie:** listy *Czas gry* i *Osiągnięcia* liczą teraz swoje wiersze, tak jak robiło to już Free Packages: zwykłe numery pokazują podczas przewijania, w którym miejscu listy jesteś. Po każdej zmianie kolejności, karty lub wyszukiwania liczenie zaczyna się znów od 1.
- **Tylko orientacja:** numery niczego nie sortują; kolejność nadal ustala menu. Kliknięcie „#” niczego nie zmienia, a bezużyteczne pole wyszukiwania nad nim we Free Packages zniknęło.
- **Można wyłączyć:** nowa opcja w ustawieniach obu okien, zapisywana jako `row_numbers` w `config.json`.
- **Tests:** +9 (`tests/test_row_numbers.py`, `tests/test_pairing_v365.py`)

## [1.7.5] – 2026-12-22

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

- **Testy:** +13 (`tests/test_licence.py`)

## [1.7.4] – 2026-12-22

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).
- **Testy:** +38 (`tests/test_store_pictures.py`, `tests/test_store_pictures_ui.py`)

## [1.7.3] – 2026-12-22

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).
- **Testy:** +15 (`tests/test_setup_live.py`, `tests/test_desktop_setups.py`, `tests/test_qt_background.py`)

## [1.7.2] – 2026-12-22

### Naprawiono – Nowe okno działa płynnie i pokazuje swoje listy
- **Filtry znów pokazują swoje gry:** *Jeszcze otwarte*, *Gotowe* i inne filtry osiągnięć po kliknięciu były puste. *Free Packages*, menedżer miejsca i rynek miały ten sam błąd. Zmiana trwa teraz kilka setnych sekundy.
- **Przewijanie zbudowane od nowa:** jeden ruch, który od razu podąża za kółkiem i nie trwa dłużej, gdy program jest zajęty. Płynnie przewijają też gładziki i swobodne kółka. Wiersze są rysowane raz, a potem tylko przesuwane.
- **Obrazki już czekają:** zapisane obrazki całej biblioteki trafiają po uruchomieniu do pamięci. Brakujące są pobierane w tle ze Steam.
- **Czas gry i osiągnięcia przełączają się od razu,** a wolna odpowiedź Steam po nieudanej grze nie wstrzymuje już okna.
- **Do ustawienia:** odczucie płynięcia, narysowane wiersze, czytanie z wyprzedzeniem, pobieranie z wyprzedzeniem i pamięć na obrazki (`qt_scroll_style`, `qt_row_cache`, `qt_pic_*` w `config.json`).
- **Testy:** +19 (`tests/test_qt_smooth.py`), +2 (`tests/test_together.py`)

## [1.7.1] – 2026-12-22

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).
- **Testy:** +14 (`tests/test_changelog.py`, `tests/test_qt_background.py`)

## [1.7.0] – 2026-12-22

### Naprawiono – Małe okna
- **Nowe okno:** w wąskim oknie rzędy przycisków przechodzą do drugiego wiersza, panel filtrów się zwija, a nazwy gier pozostają czytelne, zamiast kurczyć się do trzech liter.
- **Klasyczne okno:** pasek stanu na dole i przyciski importu SteamDB były wypchnięte poza obraz i znów są widoczne. Rzędy przycisków przechodzą do drugiego wiersza, a filtry *Free Packages* w niskim oknie zwijają się do jednego wiersza (kliknięcie tytułu je otwiera).
- **Wiersz poleceń i serwer:** zmienione ustawienia rodziny i celu są zauważane także podczas wczytywania biblioteki.
- **Testy:** +2 (`tests/test_slot_share.py`), +2 (`tests/test_together.py`), +2 (`tests/test_button_rows.py`), +3 (`tests/test_small_windows.py`), +2 (`tests/test_qt_ui.py`)

## [1.6.9] – 2026-12-22

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).
- **Testy:** +28 (`tests/test_family.py`, `tests/test_qt_family.py`)

## [1.6.8] – 2026-12-22

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).
- **Testy:** +22 (`tests/test_pictures.py`, `tests/test_qt_pictures.py`, `tests/test_remote_server.py`)

## [1.6.6] – 2026-12-22

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).
- **Testy:** +20 (`tests/test_slot_share.py`)

## [1.6.5] – 2026-12-22

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).
- **Testy:** +16 (`tests/test_ach_extras.py`)

## [1.6.4] – 2026-12-22

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).
- **Testy:** +20 (`tests/test_beat_times.py`, `tests/test_qt_tools.py`)

## [1.6.3] – 2026-12-22

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).
- **Testy:** +27 (`tests/test_media_library.py`, `tests/test_qt_media.py`)

## [1.6.2] – 2026-12-22

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).
- **Testy:** +35 (`tests/test_event_helper.py`, `tests/test_event_desk.py`, `tests/test_event_windows.py`)

## [1.6.1] – 2026-12-22

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).
- **Testy:** +24 (`tests/test_market.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.6.0] – 2026-12-22

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).
- **Testy:** +4 (`tests/test_desktop_setups.py`)

## [1.5.9] – 2026-12-21

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).
- **Testy:** +31 (`tests/test_account_switch.py`)

## [1.5.8] – 2026-12-22

### Zmieniono – Nowe okno (Qt)
- **Płynnie i nowocześnie:** program otwiera się z nowym oknem. Listy przewijają się płynnie i zatrzymują na całych wierszach, a wygląd jest taki sam w Windows, macOS i Linuksie. Przeniesiono wszystkie strony i wszystkie opcje.
- **Motywy i krążące światło:** gotowe motywy lub własne kolory oraz kolorowe światło krążące wokół okna, kart lub tabeli. Wszystko można ustawić i wyłączyć.
- **Bez nakładki graficznej:** okno rysuje się bez Direct3D i OpenGL, więc MSI Afterburner i RivaTuner się w nim nie pojawiają.
- **Klasyczne okno na razie zostaje:** *Klasyczne okno* na dole po lewej uruchamia z nim program ponownie, a *Nowe okno (Qt)* w jego ustawieniach prowadzi z powrotem. Uruchomione gry działają dalej.
- **Warto wiedzieć:** pobierany plik jest większy, bo zawiera Qt. Gdzie nowe okno nie może się otworzyć (na przykład macOS starszy niż 14), samo otwiera się klasyczne.
- **Naprawiono – po pauzie:** gdy program wstrzymał pracę, bo grasz, używane jest inne urządzenie albo wymagał tego harmonogram, wstrzymane gry kończyły się zaraz po ponownym uruchomieniu i wypadały z sesji. Teraz działają dalej.
- **Testy:** +155 (`tests/test_qt_*.py`, `tests/test_window_choice.py`, `tests/test_engine_*.py`, `tests/test_free_engine.py`, `tests/test_eta_text.py`, `tests/test_safe_store.py`)

## [1.5.7] – 2026-12-21

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).
- **Testy:** +27 (`tests/test_game_cheats.py`, `tests/test_macos_workflows.py`)

## [1.5.6] – 2026-12-21

### Naprawiono – Ponowny start po aktualizacji
- **Okna można używać od razu:** katalog sklepu i lista cen są wczytywane w tle. Wcześniej program po starcie mógł przez około dziesięć sekund pokazywać „nie odpowiada”.
- **Działające gry nie wyglądają już na zatrzymane:** dopóki nowa wersja ich nie przejmie, program o tym informuje. *Start* jest wtedy zablokowany, więc żadna gra nie działa podwójnie.
- **Właściwy monitor:** zmaksymalizowane okno otwiera się na monitorze, na którym było, a nie na głównym.
- **Testy:** +36 (`tests/test_mcp_plugin.py`, `tests/test_release_workflow.py`, `tests/test_restart_responsive.py`)

## [1.5.5] – 2026-12-21

### Dodano – Wiersz poleceń i tryb serwera
- **Pisanie zamiast klikania:** `steam-idle status`, `start`, `stop`, `list`, `log`, `config` i inne sterują działającym programem, z `--json` i kodami wyjścia dla skryptów.
- **Tryb serwera:** `steam-idle serve` działa bez żadnego okna, z tymi samymi ustawieniami, harmonogramami, pauzami, pilotem w telefonie i dostępem AI. Czeka na Steam, robi pauzę, gdy go nie ma, i kończy się porządnie.
- **Obraz Dockera:** `ghcr.io/rheinwolf/steam-idle-automation:server` ze Steam i oknem w przeglądarce do logowania. Logujesz się samodzielnie. Logowanie i nabijanie czasu w kontenerze nie były jeszcze testowane z prawdziwym kontem.
- **Regulowane:** nowa grupa *Wiersz poleceń i tryb serwera* (`cli_*`, `server_*` w `config.json`). Osiągnięcia za każdym razem wymagają `--yes`.
- **Testy:** +24 (`tests/test_server_mode.py`)

## [1.5.4] – 2026-12-21

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).
- **Testy:** +20 (`tests/test_unlock_pacing.py`)

## [1.5.3] – 2026-12-21

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).
- **Testy:** +13 (`tests/test_collection_rules.py`)

## [1.5.2] – 2026-12-21

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).
- **Testy:** +28 (`tests/test_other_device.py`)

## [1.5.1] – 2026-12-21

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).
- **Testy:** +37 (`tests/test_changelog_shared.py`, `tests/test_free_filter.py`, `tests/test_macos_workflows.py`, `tests/test_release_workflow.py`)

## [1.5.0] – 2026-12-21

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).
- **Testy:** +12 (`tests/test_mcp.py`, `tests/test_self_update.py`, `tests/test_updater.py`)

## [1.4.8] – 2026-12-21

### Naprawiono – Kółko myszy przewijało dwa okna naraz
- **Przewija się tylko okno pod myszą:** przy otwartej karcie *Ustawienia* kółko w drugim oknie (zapisy gier, osiągnięcia, listy, każde okno dialogowe) przewijało też stronę ustawień w tle. Strona reagowała na każdy ruch kółka w całym programie. Teraz przewija się tylko wtedy, gdy mysz jest nad nią; pole tekstowe lub lista na stronie, które mogą jeszcze się przewijać, zatrzymują kółko, a lista rozwijana lub pole liczbowe nie przesuwają już strony przy zmianie wartości.
- **Tests:** +11 (`tests/test_wheel_scope.py`)

## [1.4.7] – 2026-12-21

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).
- **Testy:** +10 (`tests/test_save_browser.py`, `tests/test_savegames.py`)

## [1.4.6] – 2026-12-21

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).
- **Tests:** +8 (`tests/test_cache_central_v389.py`)

## [1.4.4] – 2026-12-21

### Naprawione – Okno zawieszało się przy „Sprawdź aktualizacje”
- **Koniec z zawieszaniem:** gdy Windows nie pozwala programowi pisać we własnym folderze (zwykle instalacja dla wszystkich użytkowników w Program Files), *Sprawdź aktualizacje* – oraz automatyczne sprawdzanie co 6 godzin – zawieszało całe okno, gdy tylko znaleziono nową wersję. Gry działały dalej w tle, aż do zamknięcia programu. Przyczyną był test zapisu wbudowanego aktualizatora: Windows odpowiada „odmowa dostępu”, a funkcja plików tymczasowych Pythona uznaje to za „nazwa zajęta” i próbuje kolejnej nazwy – nawet około dwóch miliardów razy. Test zapisuje teraz jeden plik próbny i odpowiada od razu.
- **Ważne dla 1.3.8–1.4.3:** zainstaluj 1.4.4 raz za pomocą `…-Windows-Setup.exe` ze strony wydań; okno aktualizacji starej wersji znów by się zawiesiło.
- **Testy:** +4 (`tests/test_self_update.py`)

## [1.4.2] – 2026-12-21

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

## [1.4.1] – 2026-12-21

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).
- **Testy:** +22 (`tests/test_save_editor.py`)

## [1.4.0] – 2026-12-21

### Dodano – Program mówi w 17 językach
- **15 nowych języków:** francuski, hiszpański, włoski, portugalski (Brazylia), niderlandzki, polski, rosyjski, ukraiński, turecki, japoński, chiński (uproszczony), chiński (tradycyjny), koreański, arabski i hindi dołączają do angielskiego i niemieckiego – wszystkie około 1530 tekstów programu, z tymi samymi symbolami zastępczymi (test sprawdza każdy z nich).
- **Podąża za językiem systemu:** *Ustawienia → Język* zaczyna od *Auto / System* (zalecane). Program używa wtedy języka wyświetlania Windows (na macOS/Linux ustawień regionalnych systemu) i wraca do angielskiego, jeśli tego języka nie ma wśród 17. Każdy język można też wybrać ręcznie; `config.json` zapisuje go jako `language` (puste = automatycznie). Zmiana działa po ponownym uruchomieniu, a program o tym informuje.
- **Liczby i teksty Steam pasują:** języki zapisujące 1,5 dostają przecinek dziesiętny, a strony Steam i nazwy osiągnięć są pobierane w wybranym języku (hindi używa angielskiego, bo Steam nie ma hindi).
- Arabski jest wyświetlany od lewej do prawej, bo Tkinter nie ma układu od prawej do lewej. Program Flutter nadal mówi po angielsku i niemiecku.
- **Testy:** +11 (`tests/test_i18n_detect.py`)

## [1.3.9] – 2026-12-21

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).
- **Testy:** +12 (`tests/test_ludusavi.py`)

## [1.3.8] – 2026-12-21

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).
- **Testy:** +18 (`tests/test_schedule.py`)

## [1.3.7] – 2026-12-21

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).
- **Testy:** +18 (`tests/test_stats_editor.py`)

## [1.3.6] – 2026-12-21

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).
- **Testy:** +17 (`tests/test_key_vault_v379.py`, `tests/test_transfer_pack.py`, `tests/test_pairing_v365.py`, `tests/test_credstore.py`, `tests/test_000_key_isolation.py`)

## [1.3.5] – 2026-12-21

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).
- **Testy:** +2 (`tests/test_preview_setup.py`)

## [1.3.4] – 2026-12-21

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).
- **Testy:** +7 (`tests/test_free_all_kinds.py`, `tests/test_cache_store.py`)

## [1.3.3] – 2026-12-21

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).
- **Testy:** +4 (`tests/test_sqlite_vendor.py`, `tests/test_cache_store.py`)

## [1.3.2] – 2026-12-21

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).

## [1.3.1] – 2026-12-21

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).
- **Testy:** +21 (`tests/test_cache_store.py`, `tests/test_cache_manager.py`, `tests/test_catalog.py`)

## [1.3.0] – 2026-12-21

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).
- **Testy:** +1 (`tests/test_release_workflow.py`)

## [1.2.9] – 2026-12-21

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).
- **Testy:** +1 (`tests/test_steamclient.py`)

## [1.2.8] – 2026-12-21

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).
- **Testy:** +3 (`tests/test_catalog.py`)

## [1.2.7] – 2026-12-21

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).
- **Testy:** +2 (`tests/test_steam_login.py`)

## [1.2.6] – 2026-12-20

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).
- **Testy:** +4 (`tests/test_desktop_setups.py`)

## [1.2.5] – 2026-12-20

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).
- **Testy:** +18 (`tests/test_self_update.py`)

## [1.2.4] – 2026-12-20

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).
- **Testy:** +7 (`tests/test_combo_installer.py`, `tests/test_release_workflow.py`, `tests/test_updater.py`)

## [1.2.2] – 2026-12-20

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).
- **Testy:** +19 (`tests/test_pairing_v365.py`)

## [1.2.1] – 2026-12-20

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).
- **Testy:** +3 (`tests/test_changelog_shared.py`)

## [1.2.0] – 2026-12-20

Brak własnych zmian – zobacz [wspólny dziennik zmian](CHANGELOG.md).
- **Testy:** +6 (`tests/test_catalog.py`, `tests/test_ach_potential.py`)

## [1.1.9] – 2026-12-20

### Dodano – Pamięć podręczna całego katalogu Steam, cache we własnym folderze
- **Cały katalog Steam (opcjonalnie, domyślnie wyłączone):** *Ustawienia → Zapisuj w cache cały katalog Steam* pobiera listę aplikacji i liczbę osiągnięć **każdej aplikacji na Steam** (klucz Web API + SteamID64) i wykonuje sprawdzenie profilu Steam („Steam is learning about this game”) dla każdej gry z osiągnięciami – najpierw twoje gry. Nowa gra jest wtedy znana już w chwili, gdy się pojawi. Zapisane, posortowane od 0 do ∞, w `steam_catalog.json`.
- **Aktualizacja lub odbudowa:** *Aktualizuj katalog* pyta tylko o nowe i zmienione aplikacje (także automatycznie raz dziennie); *Odbuduj katalog …* po pytaniu usuwa `steam_catalog.json` i `profile_features_cache.json` i zaczyna od zera. Pierwsze pełne sprawdzenie profilu trwa około dwóch dni w tle (jedna strona sklepu co 2,5 sekundy), potem dochodzą tylko nowe gry.
- **Free Packages** korzysta z liczby osiągnięć z katalogu i nie pyta już o nią Steam.
- **Folder cache:** wszystkie pamięci podręczne są teraz we własnym folderze, oddzielone od ustawień i postępu – domyślnie `<folder danych>\cache`, w ustawieniach można wybrać dowolny inny. Istniejące pliki cache są tam przenoszone raz, nic nie jest nadpisywane ani pobierane ponownie; aktualizacje nigdy ich nie ruszają. Oba programy używają tego samego folderu (klucz `cache_dir` w `config.json`).
- **Testy:** +6 Python (`tests/test_catalog.py`), +4 Flutter (`test/catalog_test.dart`)

## [1.1.8] – 2026-12-20

### Dodano – Natywne pobrania Windows ARM64
- **Windows ARM64:** nowe pliki dla laptopów ARM (np. Snapdragon X): `…-Python-Tkinter-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe`. Okno działa jako natywny kod ARM64 zamiast w emulacji x64 systemu Windows.
- **Część Steam zostaje x64:** Valve udostępnia bibliotekę Steam (`steam_api64.dll`) tylko dla x64, a program ARM64 nie może jej wczytać. Dlatego mały worker na grę zostaje x64 i działa w emulacji Windows, tak jak sam Steam na laptopach ARM. Jest dołączony do pliku ARM64 jako `steam_worker_x64.exe`.
- **Aktualizacje zostają ARM64:** wersja ARM64 aktualizuje się tylko plikami ARM64, wersja x64 nigdy ich nie wybiera.
- **Tests:** +6 (`tests/test_worker_launch.py`, `tests/test_updater.py`), CI builds both programs on a real Windows ARM64 machine

## [1.1.7] – 2026-12-20

### Zmieniono – Każdy plik JSON jest czytelny i posortowany
- **Posortowane od A do Z i od 0 do nieskończoności:** każdy plik danych zapisywany przez program (ustawienia, listy ukończonych gier, sprawdzanie profilu Steam, pamięć podręczna sklepu, ceny …) wymienia teraz wpisy w kolejności czytania: nazwy alfabetycznie, AppID według wartości (9 przed 10 przed 100). Nowo sprawdzona gra trafia na swoje miejsce zamiast na koniec.
- **Czytelne wszędzie:** wszystkie pliki JSON używają teraz czytelnego układu z jednym wpisem w wierszu; żaden nie jest już jednym niekończącym się wierszem. Plik dziennika pozostaje bez zmian.
- **Kolejność, która coś znaczy, zostaje:** listy, w których kolejność ma znaczenie (reguły kolekcji, kolejność wyszukiwania, osie czasu), ją zachowują. Listy AppID (lista wykluczeń, dodatkowe AppID, wyjątki pauzy) są zapisywane posortowane.
- **Tak samo w obu aplikacjach:** Python i Flutter zapisują dokładnie ten sam plik. Istniejące pliki zostaną posortowane przy następnym zapisie.
- **Tests:** +6 (`tests/test_readable_json.py`), `tests/test_autostart.py` extended

## [1.1.6] – 2026-12-20

### Dodano – Każde wydanie ma pakiet
- **Pakiety dla każdego wydania:** workflow *Record a deployment* sprawdza teraz także, czy wersja ma swój pakiet na ghcr.io. Jeśli go brakuje, buduje go raz z tagu tej wersji i publikuje. Brakowało tylko pakietu 0.0.3; wszystkie inne wydania już go miały.
- **Wdrożenia dla każdego wydania:** wszystkie 111 wydań, od 0.0.3 do 1.1.4, jest teraz zapisanych jako wdrożenia na GitHubie z linkiem do strony wydania.
- **Tests:** +1 (`tests/test_release_workflow.py`)

## [1.1.5] – 2026-12-20

### Zmieniono – Pliki .exe dla Windows nie wyglądają już dla Microsoft Defender jak złośliwe oprogramowanie
- **Własny bootloader:** uczenie maszynowe Microsoft Defender uznało wersję Portable v1.1.4 za „trojana” – fałszywy alarm. Przyczyną jest gotowy bootloader PyInstaller (mały rozpakowywacz na początku pliku .exe), identyczny bajt w bajt w tysiącach szkodliwych programów. Każde wydanie kompiluje teraz własny bootloader ze źródeł, a kontrola zatrzymuje wydanie, jeśli wróci gotowy.
- **Szczegóły pliku:** każdy plik .exe dla Windows podaje teraz wydawcę (Rheinwolf), produkt, wersję i prawa autorskie (prawy przycisk → *Właściwości* → *Szczegóły*).
- **FAQ:** co zrobić, gdy Defender lub inny antywirus zgłasza program.
- **Tests:** +11 (`tests/test_defender_build.py`)

## [1.1.4] – 2026-12-20

### Dodano – Pełna mapa drogowa, każde wydanie staje się wdrożeniem
- **Mapa drogowa znowu kompletna:** mapa drogowa w README (angielski i wszystkie 16 tłumaczeń) znowu wymienia każde wydanie, od 0.0.2 do 1.1.4. Nowy test pilnuje, żeby żadna wersja nie wyszła bez swojego wiersza.
- **Wdrożenia:** każde ukończone wydanie jest teraz zapisywane jako wdrożenie GitHub (środowisko *release*) z linkiem do strony wydania – dopiero gdy wszystkie pliki są wysłane. Starsze wersje można dopisać nowym workflow *Record a deployment*.
- **Tests:** +6 (`tests/test_roadmap.py`, `tests/test_release_workflow.py`)

## [1.1.3] – 2026-12-20

### Dodano – Sprawdzanie profilu Steam: objaśnione w ustawieniach + od nowa
- **Ustawienia pokazują sprawdzanie:** pod *Jak profil Steam* wiersz na żywo podaje postęp (np. *sprawdzono 1514 z 2600 gier – trwa, najwyżej ok. 45 min*; po zakończeniu: ile się liczy, ile Steam pomija, ile nie ma strony w sklepie), wraz z prostym wyjaśnieniem, dlaczego liczba zaczyna się jako szacunek i z każdą grą staje się dokładna.
- **Sprawdź od nowa …** (najpierw pyta) całkowicie usuwa `profile_features_cache.json` razem z kopią zapasową i sprawdza wszystkie gry ponownie – gdy liczba wygląda dziwnie albo sprawdzanie przerwały błędy. Trwające sprawdzanie zatrzymuje się i nie może zapisać starego pliku z powrotem.
- **Naprawiono – za wysoka liczba profilu Steam:** skróty „ponad 100 osiągnięć” i „karty kolekcjonerskie Steam” oznaczały „liczy się do profilu” – błędnie dla starszych gier („18+”: 5000 osiągnięć, „Deuterium Wars”: karty, obie Steam pomija). Teraz czytana jest strona sklepu każdej gry; stare pamięci podręczne jednorazowo zapominają odpowiedzi „liczy się” i sprawdzają je ponownie.
- **Testy:** +8 (`tests/test_profile_features.py`)

## [1.1.2] – 2026-12-20

### Dodano – Działanie dalej przy zegarze + pamięć okna
- **Co robi X:** *Ustawienia → Dodatki → Przycisk X okna*: pytaj za każdym razem, działaj dalej przy zegarze lub zakończ. Pytanie ma *Zapamiętaj wybór*.
- **Ikona przy zegarze (obszar powiadomień):** lewy klik = mały przegląd w kolorach aplikacji (Czas gry, Osiągnięcia, Free Packages ze stanem, paskiem postępu, liczbami i pozostałym czasem), podwójny klik = otwórz okno, prawy klik = menu ze stanem, *Otwórz okno*, start/stop Czasu gry i Osiągnięć oraz *Zakończ*. Podpowiedź pokazuje skrót. Opcjonalnie przycisk Minimalizuj też chowa okno tam. Rozmawia bezpośrednio z Windows, bez dodatkowych pakietów.
- **Pamięć okna:** monitor, pozycja, rozmiar i zmaksymalizowanie/pełny ekran (**F11**) wracają przy następnym uruchomieniu. Jeśli monitora brak, okno otwiera się na monitorze głównym zamiast poza ekranem.
- **Autostart *zminimalizowany*** trafia przy zegar, gdy ikona jest używana.
- **Testy:** +19 (`tests/test_window_tray.py`)

## [1.1.1] – 2026-12-20

### Naprawiono – *Połącz Claude Desktop* z nowszymi wersjami Claude Desktop
- **Znów właściwy plik:** nowsze wersje Claude Desktop przeniosły swoje dane do `%LOCALAPPDATA%\Claude-Data\claude_<id>\`. Przycisk wciąż zapisywał w starym folderze, gdzie została tylko notatka o przeprowadzce, więc Claude nigdy nie widział programu. Teraz znajduje nowy folder (bezpośrednio lub przez notatkę) i zapisuje tam; po przeprowadzce stare foldery pozostają nietknięte.
- **„Połączono” mówi prawdę:** stary wpis w folderze, którego Claude już nie czyta, nie liczy się już jako połączenie.
- 🔒 Nadal tylko pliki o nazwie `claude_desktop_config.json`, w folderze `Claude` lub w folderze `claude_<id>` bezpośrednio w `Claude-Data`. Z notatki brana jest tylko nazwa folderu, nigdy ścieżka.
- **Testy:** +8 (`tests/test_mcp.py`).

## [1.1.0] – 2026-12-20

### Dodano – Asystenci AI (MCP)
- **Asystenci AI (MCP):** Program mówi **MCP** (Model Context Protocol) – otwartym standardem, który rozumieją Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio i wiele innych. Jeden interfejs dla każdej AI – żadna nie potrzebuje własnego.
- *Ustawienia → Asystenci AI (MCP) → Zezwól asystentom AI.* Kliknij **Połącz Claude Desktop** – albo **Inne aplikacje AI…**, wybierz aplikację i skopiuj pokazany tekst.
- **Zawsze (tylko odczyt):** stan wszystkich trzech trybów z pozostałym czasem · przeszukiwanie dużych list (tysiące gier) wg nazwy, stanu, postępu, godzin lub otwartych osiągnięć · statystyki listy · znalezienie gry wszędzie · dziennik (sekrety odfiltrowane) · zdarzenia (przebieg zakończony, cel osiągnięty, dodane pakiety) · ta instrukcja w 17 językach.
- **Tylko z *Zezwól na sterowanie*:** start/stop Czasu gry, Osiągnięć i Free Packages · ponowne wczytanie biblioteki · gry jednocześnie · start/stop jednej gry. Osiągnięcia wymagają dodatkowo twojego *tak* na czacie: AI musi najpierw zapytać.
- 🔒 Nasłuchuje **tylko na 127.0.0.1** – nic w twojej sieci ani w internecie go nie dosięgnie. Wymaga **własnego klucza** (nie kodu telefonu). 10 złych kluczy blokuje na minutę. *Nowy klucz* odcina aplikacje używające URL; połączone przez `--mcp` same odczytują klucz. Nigdy nie wydaje klucza Steam Web API, ciasteczek logowania, kodu telefonu ani jego sekretu. Linie dziennika są filtrowane.
- **Tests:** +34 (`tests/test_mcp.py`).

## [1.0.9] – 2026-12-20

### Dodano – Liczenie osiągnięć jak w profilu Steam
- **Dwa liczniki, każdy można włączyć lub wyłączyć:** *Cała biblioteka* sumuje każde osiągnięcie każdej posiadanej gry (jak dotąd). *Jak profil Steam* pomija gry, których strona w sklepie mówi „Steam is learning about this game” – Steam nie wlicza ich do liczby osiągnięć i ukończonych gier w profilu, dlatego profil pokazywał mniej. Oba przełączniki są w Ustawieniach obok *Naturalnego odblokowywania*; *Dlaczego dwie liczby?* wyjaśnia to szczegółowo.
- **Jak aplikacja to ustala:** ponad 100 osiągnięć lub karty kolekcjonerskie Steam liczą się zawsze; w przeciwnym razie strona sklepu jest czytana raz (jedna strona co 2 sekundy, żeby Steam nigdy nie blokował) i zapamiętywana w `profile_features_cache.json` (wspólnym dla obu programów).
- **Testy:** 9 nowych testów (`test_profile_features.py`), łącznie 579.

## [1.0.8] – 2026-12-20

### Dodano – Cel łączony: gry płatne według ceny, reszta według czasu gry
- **Nowy tryb celu *Łączony*:** gry z ceną działają do osiągnięcia celu ceny za godzinę (np. 0,00 €/h), a gry darmowe, darmowe licencje, aplikacje, narzędzia i gry bez ceny do stałego docelowego czasu gry – oba w jednym przebiegu.
- **Bezpieczny start:** dopóki ceny się wczytują, nic nie startuje; przy docelowym czasie 0 działają tylko gry z ceną.
- **Zmiana celu w trakcie przebiegu:** przełączanie między stałym czasem, bez końca, ceną za godzinę i trybem łączonym (lub zmiana godzin czy celu €/h) podczas działania Playtime najpierw prosi o potwierdzenie. Po „tak” kolejka jest budowana od nowa, a uruchomione gry, którym zmienia się pozostały czas, od razu startują ponownie z nowym czasem – przegrany już czas się liczy.
- **Testy:** 6 nowe testy (`test_price_target.py`, `test_live_retarget.py`), łącznie 570.

## [1.0.7] – 2026-12-20

### Dodano – Łączny pozostały czas dla wszystkich trzech trybów
- **Jeden czas zakończenia dla wszystkiego:** Nowy pasek *Łączny pozostały czas (wszystkie tryby)* u góry przeglądu mówi, ile potrwa, aż Free Packages odbierze wszystko, wszystkie osiągnięcia zostaną odblokowane, a każda gra osiągnie docelowe godziny. Tryby działają równolegle, więc to nie suma trzech ETA, lecz moment, w którym kończy najwolniejszy tryb – *wąskie gardło*, podane obok daty.
- **Celowo liczone równolegle:** odebrane gry przychodzą w zmierzonym tempie Free Packages, gra z osiągnięciami jest najpierw odblokowywana, a potem idlowana, Osiągnięcia i Czas gry zachowują własne limity i dzielą 32 miejsca Steama. Twój rytm dnia zamienia czas działania w prawdziwą datę. Gdy nic nie działa, pokazuje podgląd zaznaczonych kroków Free Packages. Najedź myszą, aby zobaczyć obliczenie krok po kroku.
- **Testy:** 13 nowych testów (`test_total_eta.py`, przypadki wspólne z programem Flutter), łącznie 564.

## [1.0.6] – 2026-12-20

### Zmieniono – strona Ustawień wykorzystuje szerokość dużych ekranów
- **Do trzech kolumn:** w szerokim oknie (od ok. 2100 px, np. ekran 32" na pełnym ekranie) karta Ustawienia pokazuje grupy w trzech kolumnach, od ok. 1300 px w dwóch, poniżej jak dotąd w jednej. Przypisanie grup do kolumn jest stałe, więc nic nie przeskakuje.
- **Wiersze się zawijają zamiast być ucinane:** rzędy przycisków i pól, które nie mieszczą się w węższej kolumnie, przechodzą do następnej linii, a długie podpowiedzi zawijają się do szerokości kolumny.
- **Testy:** 3 nowe testy (`test_settings_layout.py`), łącznie 551.

## [1.0.5] – 2026-12-19

### Naprawiono – „sesja wygasła”, choć byłeś zalogowany
- **Koniec z fałszywym „sesja wygasła”:** po około 30 pakietach w kilka minut Steam odsyłał kolejne na swoją stronę logowania, choć logowanie było w porządku (sprawdzenie za każdym razem mówiło *zalogowany*). Aplikacja uznawała to za wygasłą sesję, odnawiała ją raz za razem i w końcu prosiła o nowe ciasteczka. Teraz sprawdza logowanie: zalogowany, a mimo to odesłany na stronę logowania = limit aktywacji Steam, więc rusza zwykłe odliczanie, a sesja zostaje nietknięta.

### Zmieniono – Free Packages tylko dodaje pakiety
- **Koniec z automatycznym pipeline:** *Start* w Free Packages teraz tylko dodaje pakiety – z odczekaniem (cooldown) i, jeśli włączona, pętlą ciągłą, która po odczekaniu pobiera kolejne pakiety. Przełączniki *Odśwież bibliotekę*, *Odblokuj osiągnięcia* i *Nabijaj czas gry* zniknęły: Osiągnięcia i Czas gry uruchamiasz w ich własnych kartach, a Free Packages już ich nie przejmuje. Stare ustawienia wyłączają się automatycznie.
- **Testy:** 7 nowe testy (`test_login_redirect_limit.py`, `test_claim_only.py`), łącznie 548.

## [1.0.4] – 2026-12-19

### Naprawiono – Każde wydanie zawiera dokładnie swoją wersję
- **Wydanie buduje właściwy commit:** każdy krok budowania wydania pobiera teraz dokładnie commit, który je uruchomił. Wcześniej brał to, na co wskazywał `main` w chwili startu, więc pull request scalony w trakcie budowania mógł trafić pod poprzedni numer wersji albo wersja była pomijana (v1.0.0 nie dostała w ten sposób plików do pobrania).
- **Testy:** 3 nowe testy (`test_release_workflow.py`), łącznie 541.

## [1.0.3] – 2026-12-19

### Naprawiono – pakiety są dodawane w kolejności widocznej na liście
- **Najpierw to, co widać na górze:** przy *wyszukiwaniu w sklepie: najnowsze* i liście posortowanej według osiągnięć aplikacja brała najnowsze tytuły (często bez znanej liczby osiągnięć, czyli daleko w dole), a góra listy stała w miejscu. Teraz bierze pakiety dokładnie w kolejności listy: pierwszy tytuł jest sprawdzany, dodawany i znika z *Otwarte*, a następny przesuwa się w górę.
- **Testy:** 3 nowe testy (`test_claim_follows_view.py`), łącznie 538.

## [1.0.2] – 2026-12-19

### Naprawiono – Zapis odporny na awarie, oba programy jednocześnie
- **Koniec z utraconymi lub w połowie zapisanymi plikami:** każdy plik danych (ustawienia, ukończone gry, historia darmowych pakietów, pamięci podręczne, certyfikat pilota …) jest zapisywany do pliku tymczasowego o unikalnej nazwie, sprawdzany i dopiero wtedy podmieniany. Awaria, zanik prądu czy pełny dysk zachowują poprzednią wersję.
- **Automatyczna naprawa:** ostatnia dobra wersja zostaje jako `<plik>.bak`. Uszkodzony plik jest przy starcie z niej przywracany, uszkodzony zostaje jako `<plik>.corrupt`, a program o tym informuje.
- **Python i Flutter jednocześnie:** zapis obejmuje tylko zmienione ustawienia i zachowuje to, co w międzyczasie zmienił drugi program (to samo ustawienie: wygrywa późniejszy zapis); listy ukończonych gier są scalane.
- **Nieudany zapis jest pokazywany:** pełny dysk lub brak uprawnień do zapisu dają teraz jasny komunikat zamiast cichego błędu.
- **Więcej sekretów ukrytych w logu:** token i kod parowania pilota oraz klucz IsThereAnyDeal są również maskowane.
- **Wydanie tylko przy zielonych testach:** wydanie powstaje dopiero po zaliczeniu wszystkich testów Pythona i Fluttera.
- **Dokumentacja:** wstęp, baner i nagłówki README poprawione we wszystkich 17 językach; strona wiki *Dane i prywatność* wyjaśnia bezpieczny zapis.
- **Testy:** 35 nowych testów (bezpieczny zapis, zgodność ustawień z programem Flutter przez wspólne dane testowe, teksty interfejsu, AppId instalatorów), łącznie 535.

## [1.0.1] – 2026-12-19

### Zmieniono – Design Alpha: lista skopiowanych plików zamiast animacji
- **Setup Design Alpha – lista plików na żywo:** na stronie instalacji Setup Design Alpha pokazuje teraz każdy właśnie skopiowany plik na przewijającej się liście, z licznikiem (*skopiowano 123 pliki*). Krążąca kometa zniknęła. Zwykły Setup się nie zmienia.
- **Testy:** testy Setupu zaktualizowane, łącznie 500.

## [1.0.0] – 2026-12-19

### Naprawiono – Wczesny dostęp nie był rozpoznawany, błędny cooldown
- **Wczesny dostęp jest rozpoznawany:** 0.9.8 wciąż pisała „brak darmowego SubID” przy Idle Medieval Tavern. Powód: każda strona sklepu Steam zawiera regułę stylu wspominającą okno zakupu, nawet gdy strona żadnego nie ma, a sprawdzanie brało ją za okno zakupu. Teraz liczy się tylko prawdziwe okno zakupu, więc lista pokazuje *Wczesny dostęp bez opcji zakupu – nie jest już sprzedawany nowym graczom*. Gdy `/api/appdetails` nic nie wie o aplikacji (gry wycofane ze sklepu), czytana jest też sama strona sklepu zamiast „brak strony sklepu dla twojego konta”.
- **Zamknięte playtesty:** Gridiron, NightSpawn i podobne strony oferują tylko *Poproś o dostęp* – lista pokazuje teraz *zamknięty playtest – tylko przez „Poproś o dostęp” na stronie sklepu*.
- **O limicie decyduje Steam, nie nasz licznik:** własny licznik (ok. 30 na 90 minut) tylko szacuje limit Steam; ręczne dodawanie i druga aplikacja mogą go wyprzedzić (pokazywał 32/30, choć ręczne dodawanie wciąż działało). Gdy mówi „pełny”, następna paczka i tak jest próbowana: jeśli Steam ją przyjmie, od tej chwili decyduje Steam, aż sam zgłosi limit – dopiero wtedy zaczyna się cooldown.
- **Testy:** 8 nowych testów (`test_store_page_reason_real.py`), łącznie 500.

## [0.9.9] – 2026-12-19

### Zmieniono – Sprytniejszy Setup, opcjonalnie nowy wygląd
- **Uruchomiony program jest najpierw zamykany:** przed instalacją Setup Windows sprawdza, czy program działa z folderu instalacji, i pyta, czy go zamknąć. Najpierw zamyka go łagodnie (jak kliknięcie X, by idlowanie zatrzymało się czysto), a siłą, jeśli po 6 sekundach nadal działa. Kopie Portable w innych miejscach działają dalej.
- **Skrót na pulpicie przy aktualizacji:** aktualizacja pokazuje teraz pole *Zachowaj skrót na pulpicie*, zaznaczone, gdy skrót jest na pulpicie. Odznacz je, a skrót zostanie usunięty. Setup combo robi to samo dla obu programów.
- **Design Alpha:** dodatkowy Setup `…-Setup-Design-Alpha.exe` w nowym ciemnym wyglądzie (obraz tła, strona powitalna, płynne pojawianie się, animacja podczas instalacji). Instaluje dokładnie ten sam program.
- **Testy:** 5 nowych testów Setupu (`test_combo_installer.py`), łącznie 492; próbne uruchomienie na Windows sprawdza teraz też zamykanie i skrót.

## [0.9.8] – 2026-12-19

### Zmieniono – Jasny powód dla każdego tytułu bez darmowej licencji
- **Jasne powody zamiast „brak darmowego SubID”:** gdy strona sklepu nie oferuje niczego do dodania, lista mówi teraz dlaczego: *kosztuje (17,49€, -75%)* dla gier tylko przecenionych lub z darmowym weekendem, *Wczesny dostęp bez opcji zakupu – nie jest już sprzedawany nowym graczom*, *wycofany ze sprzedaży*, *jeszcze nie wydany (wkrótce)*, *free-to-play tylko przez klienta Steam* albo *brak opcji zakupu na stronie – usunięty lub niesprzedawany w twoim regionie*. Płatne tytuły trafiają do grupy *kosztuje* i są sprawdzane ponownie po tygodniu. Wcześniej pominięte wpisy zachowują stary tekst, dopóki nie użyjesz *Ponów pominięte*.
- **Testy:** 10 nowych testów (`test_no_free_sub_reason.py`), łącznie 487.

## [0.9.7] – 2026-12-19

### Naprawiono – Liczniki podczas wyszukiwania, okna na właściwym monitorze
- **Liczniki podczas wyszukiwania:** *Wczytane / Razem* pokazuje łączną liczbę ze Steam z *~*, dopóki nie wczytają się wszystkie strony (Steam ją tylko szacuje), a *otwarte* liczy tylko już wczytane tytuły – tę samą liczbę co karta *Otwarte*, np. *10 530 otwartych · ~13 104 jeszcze niewczytanych*. Wcześniej niewczytane tytuły liczyły się jako otwarte (23 634 zamiast 10 530). Wiersz postępu brzmi *Wczytane: 11 600 / ~24 704*.
- **Okna otwierają się na właściwym monitorze:** dodatkowe okna (okno Przeładuj, historia, porządkowanie licencji …) i komunikaty otwierają się na środku okna programu, na tym samym monitorze. Wcześniej Windows umieszczał je w lewym górnym rogu głównego monitora – gdy program działał na pełnym ekranie na drugim monitorze, wyglądało to jak awaria.
- **Testy:** 8 nowych testów (`test_dialog_place_and_counts.py`), łącznie 477.

## [0.9.6] – 2026-12-19

### Zmieniono – Ponów chronione osiągnięcia
- **Przycisk przeniesiony:** *Ponów chronione* nie stoi już między kartami Osiągnięć jak dodatkowa karta. Pojawia się tylko na karcie *Sprawdzone – chronione*, z odstępem i bez liczby: *🔁 Ponów ▾* otwiera menu z *Wszystkie chronione tytuły (n)*. Pojedynczy tytuł wraca do *Otwarte* przez prawy klik › *🔁 Ponów ten chroniony tytuł*.
- **Testy:** 4 nowe testy (`test_retry_protected_menu.py`), łącznie 469.

## [0.9.5] – 2026-12-19

### Zmieniono – Pamięć podręczna Free Packages jest czytelna
- **Czytelne pliki pamięci podręcznej:** `free_cache.json` (wyszukiwanie Free Packages) i `appdetails_cache.json` (ceny, gry podstawowe) są teraz zapisywane jako uporządkowana lista: z wcięciami, jeden wpis w wierszu, zamiast jednej niekończącej się linii. Można je otworzyć w dowolnym edytorze tekstu i przewijać w dół. Istniejące pliki stają się czytelne przy następnym zapisie (każde wyszukiwanie lub *🔄 Przeładuj*). Program odczytuje oba formaty.
- **Testy:** 3 nowe testy (`test_readable_json.py`), łącznie 465.

## [0.9.4] – 2026-12-19

### Dodano – Ponów chronione osiągnięcia, prawdziwe przeładowanie Free Packages, zaznaczenie
- **Ponów chronione:** karty Osiągnięć mają nowy przycisk *🔁 Ponów chronione (n)*, jak *Ponów pominięte* w Free Packages. Odsyła każdy tytuł z *Sprawdzone – chronione* z powrotem do *Otwarte*, a następny przebieg Osiągnięć sprawdza go ponownie z aktualną listą Steam. Osiągnięć, które Steam oznacza jako chronione (tylko serwer), nadal nie odblokuje żadne narzędzie – ponowienie pomaga, gdy gra została zaktualizowana lub wcześniej coś poszło nie tak.
- **🔄 Przeładuj naprawdę zaczyna od zera:** krótkie okno pyta, co usunąć: pamięć wyszukiwania (lista, suma, liczba osiągnięć), pamięć szczegółów aplikacji (ceny, gry podstawowe), automatycznie pominięte (płatne, brak gry podstawowej, brak darmowego pakietu …) i, jeśli chcesz, pominięte przez ciebie. Wybór jest zapamiętywany. Już dodane tytuły zawsze zostają. Liczniki zaczynają od 0 i rosną ponownie, gdy przeszukiwany jest cały Sklep. *⚡ Wczytaj WSZYSTKO* natomiast zachowuje wszystko i tylko kontynuuje tam, gdzie skończyło się ostatnie wyszukiwanie.
- **Zaznaczenie znika:** kliknięcie gdziekolwiek poza listą (nad nią, na przycisk, w inną listę) lub w puste miejsce listy usuwa teraz zaznaczony wiersz. Wybór pozycji z menu prawego przycisku go zachowuje.
- **Błędy aktualizacji znów widoczne:** jeśli pobieranie aktualizacji się nie powiedzie, okno pokazuje komunikat o błędzie zamiast cicho się zawiesić.
- **Testy:** 12 nowych testów (`test_retry_protected_reload.py`), łącznie 462.

## [0.9.3] – 2026-12-19

### Naprawiono – Free Packages: darmowe gry podstawowe, płatne gry, przycisk Ponów
- **Najpierw darmowa gra podstawowa:** gdy DLC wymaga gry podstawowej, która sama jest darmowa (free-to-play lub rozdawana za -100 %), program najpierw dodaje grę podstawową, a potem DLC, zamiast pomijać DLC na zawsze. Niektóre gry free-to-play (np. *Simutrans*) da się dodać tylko w kliencie Steam – wtedy DLC to pokazuje, a prawy klik › *Dodaj grę podstawową w Steam (klient)* otwiera okno instalacji Steam (wystarczy je zamknąć, gra zostaje w bibliotece).
- **Pominięte wracają same:** DLC czekające na grę podstawową wracają do *Otwartych*, gdy tylko masz grę podstawową.
- **Płatne gry nie są już próbowane:** wyszukiwanie „darmowe” w Steam pokazuje też gry w darmowy weekend lub wersji próbnej (np. *Battlefield 6* za 17,49 €). Teraz są pomijane jako *Kosztuje* zanim program w ogóle szuka licencji.
- **Naprawiony przycisk Ponów:** *Ponów pominięte ▾* otwiera menu: wszystkie pominięte pakiety (oprócz już posiadanych i pominiętych ręcznie) albo jeden rodzaj, każdy z liczbą. Wcześniej przywracał tylko „odrzucone”, więc wyglądało, że nic nie robi. „Kosztuje” jest sprawdzane ponownie po tygodniu.
- **Testy:** 13 nowych testów (`test_free_base_and_paid.py`).

## [0.9.2] – 2026-12-19

### Naprawiono – DLC i mody bez gry podstawowej
- **Gra podstawowa jest poprawnie rozpoznawana:** sprawdzane są teraz także mody społeczności (np. *Turok 2: Rok Match*) – dane sklepu Steam nie podają dla nich gry podstawowej, więc program odczytuje ją ze strony sklepu. Gdy usługa app-details Steam jest przeciążona (ok. 200 zapytań na 5 minut), pytana jest strona sklepu; DLC już się nie prześlizgnie.
- **Gołe HTTP 500 nie jest już „możliwym cooldownem”:** Steam odrzuca DLC bez gry podstawowej pustym HTTP 500. Program od razu sprawdza wtedy sklep; jeśli brakuje gry podstawowej, pakiet jest trwale pomijany (*needs the base game … – Steam refused the claim*) i nie liczy się do podejrzenia cooldownu. Jeśli Steam wyśle własne zdanie, jest ono pokazywane dosłownie.
- **Pominięte zostaje pominięte:** pakiety zapisane jako pominięte nie pojawiają się już na górze karty *Otwarte* ze starą etykietą *Błąd* po *Ponów wszystkie odrzucone*. Ręczne odebranie pojedynczego pakietu używa tych samych sprawdzeń.
- **Testy:** 13 nowych testów (`test_dlc_base_game.py`), łącznie 437.

## [0.9.1] – 2026-12-19

### Dodano – Start razem z komputerem i wznowienie po restarcie
- **Autostart:** *Ustawienia › Uruchamiaj z komputerem* dodaje wpis logowania dla tej edycji (rejestr Windows *Run*, folder autostartu w Linuksie, LaunchAgent w macOS; bez uprawnień administratora). Opcje: *potem kontynuuj idlowanie* (wł.) czeka, aż Steam działa, plus zapas czasu (60 s, regulowany) i wznawia Czas gry i/lub Osiągnięcia, jeśli działały przed restartem; *zminimalizowane* (wł.). Przycisk Stop usuwa notatkę (`resume.json`, wspólną dla obu edycji); zamknięcie okna nie, więc brak prądu lub restart przez Windows Update nie kończy już długiej sesji.
- **Testy:** 13 nowych testów (`test_autostart.py`), łącznie 424.

## [0.9.0] – 2026-12-19

### Dokumentacja – Pełna wiki
- **12 stron wiki w 17 językach:** instalacja, pierwsze kroki, czas gry, osiągnięcia, Free Packages, dodatkowe narzędzia, pilot w telefonie, opis ustawień (każde ustawienie z wartością domyślną), dane i prywatność, FAQ i rozwiązywanie problemów, przewodnik dla programistów.
- **Zawsze aktualna:** każda zmiana funkcji lub ustawienia aktualizuje wiki w tym samym pull requeście; nowy test (`tests/test_wiki.py`) sprawdza, czy każda strona istnieje we wszystkich językach i czy linki wiki działają.
- **W samym programie nic się nie zmienia.**

## [0.8.9] – 2026-12-19

### Naprawiono – Free Packages działa dalej po awarii internetu
- **Koniec fałszywych błędów:** gdy znika internet, pakiety nie są już oznaczane jako nieudane („store page network error”). Program wykrywa, że Steam jest nieosiągalny, pokazuje „📡 Brak internetu 0:12:34” i czeka.
- **Wznawia sam:** sprawdza co 10–60 sekund i kontynuuje ten sam pakiet, gdy tylko połączenie wróci; dziennik podaje, kiedy zniknęło i kiedy wróciło. Awaria nie liczy się już jako odmowa Steam, więc nie może udawać cooldownu ani pomijać dobrych pakietów.
- **Skan sklepu:** awaria nie zużywa już prób ponowienia skanu – skan się wstrzymuje i wznawia w tym samym miejscu.
- **Testy:** 10 nowych testów (`test_offline_resume.py`), łącznie 406.

## [0.8.8] – 2026-12-19

### Dokumentacja – Wiki na razie wycofane
- **Pojawiło się za wcześnie:** wiki z v0.8.7 zostało tymczasowo usunięte, aby najpierw mogła wyjść v0.8.9. Wraca w całości w v0.9.0.
- **W samym programie nic się nie zmienia.**

## [0.8.7] – 2026-12-19

### Dokumentacja – Pełna wiki
- **12 stron wiki w 17 językach:** instalacja, pierwsze kroki, czas gry, osiągnięcia, Free Packages, dodatkowe narzędzia, pilot w telefonie, opis ustawień (każde ustawienie z wartością domyślną), dane i prywatność, FAQ i rozwiązywanie problemów, przewodnik dla programistów.
- **Zawsze aktualna:** każda zmiana funkcji lub ustawienia aktualizuje wiki w tym samym pull requeście; nowy test (`tests/test_wiki.py`) sprawdza, czy każda strona istnieje we wszystkich językach i czy linki wiki działają.
- **W samym programie nic się nie zmienia.**

## [0.8.6] – 2026-12-19

### Dokumentacja – Standardy społeczności i wiki
- **Pliki społeczności:** nowy kodeks postępowania, przewodnik dla współtwórców, polityka bezpieczeństwa (jak prywatnie zgłosić podatność), deklaracja dostępności i strona pomocy – wszystko w 17 językach.
- **Szablony GitHub:** formularze zgłoszeń błędów i próśb o funkcje, link do prywatnych zgłoszeń bezpieczeństwa i lista kontrolna pull requestów.
- **Wiki:** strona główna, instalacja i FAQ w 17 językach; strony leżą w `docs/wiki/` i przy każdym pushu są automatycznie kopiowane do wiki GitHub.
- **W samym programie nic się nie zmienia.**

## [0.8.5] – 2026-12-19

### Dodano – Panel statystyk
- **Nowa strona Statystyki:** tytuły, grane vs. nigdy nieuruchomione, łączny czas gry, średnia i mediana na graną grę, wykres rozkładu czasu gry i najczęściej grane gry. Osiągnięcia: odblokowane z wszystkich, gry ukończone w 100%, rozpoczęte gry i średni postęp.
- **Wartość konta jak w SteamDB:** wartość biblioteki w cenie normalnej, aktualnej i najniższej w historii (klucz IsThereAnyDeal), wartość nigdy nieuruchomionych gier, łączna cena za godzinę, ile gier już zaokrągla się do 0,00 €/h oraz dwie listy: najdroższe godziny i gry prawie przy 0,00 €/h. *Wczytaj ceny* pobiera ceny ze sklepu bez klucza API; własne ceny zawsze wygrywają.
- **Testy:** 6 nowych testów (`test_stats_dashboard.py`), łącznie 396.

## [0.8.4] – 2026-12-19

### Bezpieczeństwo – Bezpieczniejsze aktualizacje i pilot w telefonie
- **Sprawdzane aktualizacje:** wbudowany aktualizator pobiera już tylko z GitHuba przez HTTPS, sprawdza sumę SHA-256 publikowaną przez GitHub dla każdego pliku i odrzuca plik, który się nie zgadza – zanim instalator uruchomi się z prawami administratora. Pobrane pliki trafiają do nowego, prywatnego folderu tymczasowego, a nazwa pliku nie może już wskazywać poza niego.
- **Pilot w telefonie:** odpowiedzi z błędem nie zawierają już wewnętrznego tekstu błędu (mógł zdradzać nazwy folderów na PC), a lista błędnych prób kodu jest ograniczona, by wiele zgadujących adresów nie zapełniło pamięci.
- **Skan kodu sprawdzony:** przejrzano wszystkie 118 alertów code scanningu GitHuba (CodeQL). To fałszywe alarmy: „niekontrolowane” ścieżki pochodzą z Twoich ustawień, zmiennych środowiskowych, testów i skryptów budowania, a programy są zawsze uruchamiane bez powłoki. Jedyny punkt wart wzmocnienia poprawiono: lokalizacja AppImage w Linuksie jest akceptowana tylko, gdy naprawdę wskazuje plik `.AppImage`.
- **Testy:** 6 nowych testów pobierania aktualizacji (zła suma kontrolna, obce serwery, przekierowania, niebezpieczne nazwy plików).

## [0.8.3] – 2026-12-19

### Dodano – Cel idlowania „cena za godzinę”
- **Nowy cel dla każdej gry:** zamiast jednego stałego celu czasu gry każda gra może działać, aż jej cena za godzinę osiągnie cel (Ustawienia › Cel). Domyślnie 0,00 €: gra działa, aż cena ÷ godziny zaokrągli się do 0,00 € (poniżej 0,005 €), np. 0,49 € → 98 h, 1,79 € → 358 h. Opcjonalny górny limit sprawia, że drogie gry nie potrzebują tysięcy godzin. Gry darmowe i bez ceny są pomijane.
- **Cztery źródła ceny:** normalna cena Steam (domyślnie), aktualna cena z promocją, najniższa cena Steam w historii (IsThereAnyDeal, wymaga własnego darmowego klucza; bez niego obowiązuje cena normalna) albo tylko własne ceny. Ceny ze sklepu nie wymagają klucza API i są zapamiętywane na dzień w `prices_cache.json`.
- **Własne ceny:** prawy klik na grze › *Wpisz moją cenę* lub import CSV (`AppID;cena` albo `nazwa;cena`). Własna cena zawsze wygrywa i jest zapisywana w `own_prices.json`, wspólnym dla obu aplikacji. Przegląd pokazuje cel każdej gry (np. 12,3 / 98).
- **Testy:** 8 nowych testów (`test_price_target.py`), łącznie 384.

## [0.8.2] – 2026-12-19

### Bezpieczeństwo – Certyfikaty ze sprawdzonych bibliotek
- **Koniec z własną kryptografią:** klucz i certyfikat pilota w telefonie tworzy teraz pakiet `cryptography` (OpenSSL) zamiast naszych własnych obliczeń na krzywej.
- **Dla Ciebie nic się nie zmienia:** te same pliki, sparowane telefony działają dalej, odcisk zmienia się tylko wtedy, gdy i tak przypada nowy certyfikat.
- **Uruchamianie ze źródeł:** `start.bat` / `start.sh` same instalują `cryptography`, jeśli go brakuje; bez niego pilot działa bez szyfrowania i zgłasza to w dzienniku.
- **Testy:** testy certyfikatów napisane od nowa (sprawdzone OpenSSL), łącznie 376.

## [0.8.1] – 2026-12-19

### Zmieniono – Mądrzejsze szacowanie czasu (ETA)
- **Free Packages etapami:** szacunek dzieli otwartą listę na spodziewane odebrania i szybkie pominięcia (wyuczone z twoich przebiegów) i startuje od prawdziwego limitu Steam, około 30 licencji na 90 minut (≈ 20 na godzinę), zamiast od ustawienia licznika aplikacji. Potem przejmuje twoje zmierzone tempo; ostatnie dni liczą się bardziej.
- **Rytm dnia:** program uczy się, w których godzinach naprawdę działa. Czas zakończenia to teraz prawdziwa data w kalendarzu zamiast „gdyby PC nigdy nie spał”.
- **Wyjaśnienie po najechaniu:** wskaż kafelek ETA, aby zobaczyć każdy etap: otwarte pakiety, spodziewane odebrania i pominięcia, zmierzone tempo, czysty czas pracy, twój rytm i realistyczny zakres.
- **Czas gry i osiągnięcia:** gdy działa Free Packages, kafelek pokazuje też czas z grami, które jeszcze dojdą. Osiągnięcia uczą się czasu startu i sekund na osiągnięcie (malutki model liniowy – jeden sztuczny neuron).
- **Wspólny plik nauki:** oba programy czytają i zapisują ten sam `eta_stats.json` (wersja 2) i zachowują dane drugiego.
- **Testy:** 5 nowych testów, łącznie 376.

## [0.8.0] – 2026-12-19

### Dodano – Opcjonalne porządkowanie biblioteki, sprytniejsze usuwanie darmowych licencji
- **Porządkowanie kolekcji (opcjonalne):** nowy przycisk w Ustawieniach tworzy dodatkowe kolekcje Steam według zaznaczonych reguł: główny gatunek ze sklepu, czas gry (nigdy / poniżej 1 h / 1–10 h / ponad 10 h), zainstalowane na tym PC, darmowe licencje / aplikacje i 100 % osiągnięć. Domyślnie nic się nie dzieje. Twoje własne kolekcje i sortowanie nigdy nie są ruszane: aplikacja zapisuje i usuwa tylko kolekcje, które sama utworzyła (oznaczone prefiksem). Steam musi być zamknięty, każdy zapis najpierw tworzy kopię, a *Przywróć kopię* ją przywraca.
- **Usuwanie darmowych licencji wie, co jest w pakiecie:** nowe kolumny *Rodzaj* (gra, demo, DLC, oprogramowanie, inne) i *Osiągnięcia*, odczytywane ze sklepu Steam i zapamiętywane na 30 dni, oraz filtr rodzaju, np. tylko *Demo*.
- **Gry z osiągnięciami są chronione:** *Chroń gry z osiągnięciami* jest domyślnie włączone. Takie licencje są wyszarzone, nie da się ich zaznaczyć i są pomijane przy usuwaniu: darmowe gry z osiągnięciami zostają, dema mogą zniknąć.
- **Testy:** 12 nowych testów (`test_collections_tidy.py, test_license_cleanup.py`), łącznie 371.

## [0.7.9] – 2026-12-19

### Naprawiono – Zbyt wysokie godziny uruchomionych gier
- **Godziny uruchomionych gier:** gdy gra była idlowana, przegląd dodawał cały czas działania do liczby ze Steam. Biblioteka jest jednak odświeżana co kilka minut, a liczba ze Steam zawiera już część sesji – była więc liczona podwójnie. Gra pokazywała np. 30,8 / 26 h, choć naprawdę miała 25,9 h, i wyglądało na to, że zatrzymanie przy celu nie działa. Samo zatrzymanie zawsze było poprawne (każda gra działa tylko do celu + 6 min). Teraz lista pokazuje *godziny przy starcie + czas działania* (liczba ze Steam wygrywa tylko, gdy jest wyższa).
- **Testy:** 3 nowe testy (`test_live_hours.py`), łącznie 348.

## [0.7.8] – 2026-12-19

### Dodano – Menedżer zapisów gier
- **Zapisy gier:** nowy przycisk w Ustawieniach pokazuje każdą grę z zapisami Steam Cloud na tym komputerze (pliki, rozmiar, ostatnia zmiana). Twórz kopie wybranych lub wszystkich gier jako pliki ZIP w dowolnym folderze, zachowuj N najnowszych na grę i przywracaj dowolną kopię. Aby przenieść zapisy na inny komputer, skopiuj folder, wybierz go tam i przywróć. Obie aplikacje używają tego samego formatu ZIP.
- **Bezpieczne przywracanie:** przed każdym przywróceniem najpierw zapisywany jest obecny stan (te kopie bezpieczeństwa nigdy nie są usuwane), pliki spoza kopii pozostają na miejscu, niebezpieczne ścieżki w ZIP są odrzucane, a aplikacja ostrzega, gdy Steam nadal działa.
- **Naprawiono:** przycisk *Otwórz* obok folderu danych pokazywał od v0.7.6 tekst przycisku miejsca na dysku.
- **Testy:** 12 nowych testów (`test_savegames.py`), łącznie 345.

## [0.7.7] – 2026-12-19

### Bezpieczeństwo – Szyfrowany pilot w telefonie
- **HTTPS z własnym certyfikatem PC:** pilot w telefonie działa teraz szyfrowanie (TLS). Program tworzy własny certyfikat przy pierwszym uruchomieniu; oba programy go współdzielą (`remote_tls_cert.pem` obok `config.json`).
- **Pinning:** kod QR zawiera odcisk certyfikatu. Aplikacja akceptuje tylko ten certyfikat, więc nikt w tej samej sieci Wi-Fi nie podsłucha ani nie podszyje się pod Twój PC. *Ustawienia → Pilot w telefonie* pokazuje odcisk.
- **Nowy certyfikat – Ty decydujesz:** *nigdy*, *przy każdym uruchomieniu* (domyślnie) lub *co X dni/tygodni*. Sparowane telefony same przejmują nowy, zabezpieczone sekretem z kodu QR – bez ponownego skanowania.
- **Przeglądarka:** pilot webowy ostrzega raz na certyfikat (samopodpisany); to normalne. Szyfrowanie można wyłączyć.
- **Testy:** 11 nowych testów, łącznie 344.

## [0.7.6] – 2026-12-19

### Dodano – Miejsce na dysku i instalacje
- **Miejsce i instalacje:** nowy przycisk w Ustawieniach otwiera okno z każdym folderem biblioteki Steam (wolne miejsce i pasek zapełnienia), każdą zainstalowaną grą według rozmiaru z datą ostatniej gry oraz przyciskami *Otwórz folder* i *Odinstaluj w Steam* (odinstalowuje Steam).
- **Pozostałości:** pamięć podręczna shaderów i pliki Warsztatu gier, które nie są już zainstalowane, a także porzucone pobrania i foldery tymczasowe, z rozmiarem. Zaznaczone pozostałości trafiają tylko do kosza (Windows, macOS, Linux) – nigdy nie są usuwane na stałe i nigdy nie jest to folder gry.
- **Testy:** 7 nowych testów (`test_storage.py`), łącznie 333.

## [0.7.5] – 2026-12-19

### Dodano – Lista życzeń i alarm promocji
- **Lista życzeń:** nowy przycisk *Lista życzeń …* na karcie Free Packages pokazuje twoją listę życzeń Steam z dzisiejszymi cenami, rabatami i końcem każdej promocji – największy rabat na górze. Dwuklik otwiera stronę sklepu.
- **Alarm promocji:** ustaw minimalny rabat (domyślnie 50 %) i/lub limit ceny oraz co ile sprawdzać (godziny, 0 = wyłączone). Nowe promocje trafiają do dziennika raz na cenę; gdy promocja się kończy, gra jest zapominana, więc następna zostanie znów zgłoszona (`wishlist_alerts.json`). Działa bez logowania Free Packages – lista musi być publiczna albo trzeba wpisać klucz Web API.
- **Testy:** 8 nowych testów (`test_wishlist.py`), łącznie 326.

## [0.7.4] – 2026-12-19

### Dodano – Aktywacja wielu kluczy Steam naraz
- **Aktywuj klucze:** nowy przycisk *Aktywuj klucze …* na karcie Free Packages otwiera okno. Wklej dowolny tekst (mail, strona bundla, lista) – aplikacja znajdzie w nim każdy klucz Steam i aktywuje je po kolei na twoim koncie, co kilka sekund, używając logowania Free Packages.
- Każdy klucz pokazuje wynik (aktywowany, już posiadany, nieprawidłowy, już użyty, brak gry podstawowej, blokada regionu …). Po osiągnięciu godzinnego limitu Steama aplikacja się zatrzymuje, a reszta pozostaje *oczekująca*. Plik historii `keys_redeemed.json` zapisuje klucze tylko skrócone (`ABCDE-*****-*****`).
- **Testy:** 8 nowych testów (`test_key_redeem.py`), łącznie 318.

## [0.7.3] – 2026-12-19

### Dodano – Własna steamclient64.dll Steama
- **Własna biblioteka Steama:** oprócz `steam_api64.dll` z gry aplikacja może teraz rozmawiać ze Steamem przez `steamclient64.dll` samego klienta Steam (jak Steam Achievement Manager). Zawsze pasuje do twojej wersji Steama i nie wymaga żadnej zainstalowanej gry.
- *Automatycznie* (domyślnie) dalej używa `steam_api64.dll` z gry i przełącza się na bibliotekę Steama tylko wtedy, gdy żadnej nie znajdzie. *Zawsze ta od Steama* (Ustawienia) używa jej za każdym razem.
- **Testy:** 8 nowych testów (`test_steamclient.py`), łącznie 310.

## [0.7.2] – 2026-12-19

### Dodano – Pauza, gdy grasz sam
- **Pauza, gdy grasz sam:** co 10 sekund aplikacja sprawdza, które aplikacje Steam działają (rejestr Windows, registry.vdf w Linuksie). Gdy działa gra, której aplikacja nie uruchomiła, Czas gry, Osiągnięcia i farmienie kart się wstrzymują – ich gry się zatrzymują, a przerwane wracają na początek kolejki z już naliczonym czasem.
- Około 20 sekund po zamknięciu twojej gry wszystko rusza samo. Narzędzia, które działają zawsze (Wallpaper Engine, SteamVR, pakiety redystrybucyjne, środowiska Linux), się nie liczą; dodaj kolejne AppID w polu *Nie liczy się jako granie*. Domyślnie włączone, można wyłączyć w ustawieniach.
- **Testy:** 8 nowych testów (`test_play_detect.py`), łącznie 302.

## [0.7.1] – 2026-12-19

### Dodano – Farmienie kart kolekcjonerskich
- **Farmienie kart kolekcjonerskich:** nowy przycisk *Karty kolekcjonerskie* w widoku Czas gry czyta twoją stronę odznak na steamcommunity.com (z logowaniem z zakładki Free Packages) i pokazuje każdą grę, która ma jeszcze karty do zdobycia – najpierw te z najmniejszą liczbą.
- *Rozpocznij farmienie* uruchamia do N takich gier naraz (domyślnie 4), co kilka minut ponownie czyta stronę odznak (domyślnie 20), zatrzymuje gry bez pozostałych kart i uruchamia kolejne, aż nic nie zostanie. Wykluczone gry są pomijane; farmienie dzieli limit 32 gier Steam z innymi trybami.
- **Testy:** 10 nowych testów (`test_card_farming.py`), łącznie 294.

## [0.7.0] – 2026-12-19

### Dodano – Porządkowanie darmowych licencji
- **Porządkuj darmowe licencje:** nowy przycisk *Porządkuj darmowe licencje …* w karcie Free Packages pokazuje darmowe licencje na twoim koncie Steam, które Steam pozwala usunąć – tę samą listę co Steam › Konto › Licencje – z wyszukiwaniem i filtrem *tylko odebrane przez tę aplikację*.
- Zaznacz wiersze, potwierdź, a zostaną usunięte po kolei z krótką przerwą. Nic nie jest usuwane samo. Usuniętych pakietów nie odbierze ponownie ani Free Packages, ani strażnik; odzyskać pakiet można tylko, dopóki jest darmowy.
- **Testy:** 6 nowych testów (`test_license_cleanup.py`), łącznie 289.

## [0.6.9] – 2026-12-19

### Dodano – Strażnik czasowych darmowych promocji
- **Strażnik:** nowy wiersz w karcie Free Packages co kilka godzin (sam wybierasz co ile, 0 = wyłączony) pyta Steam Store, które płatne gry mają teraz 100 % zniżki – za darmo na zawsze – i sam odbiera nowe, dopóki aplikacja jest otwarta. Gry free-to-play są pomijane.
- Przestrzega twojego limitu aktywacji, pomija to, co już masz, odebrałeś lub pominąłeś, i tylko zgłasza znaleziska, gdy automatyczne odbieranie jest wyłączone albo nie jesteś zalogowany. *Sprawdź teraz* uruchamia go od razu; wiersz pokazuje następne i ostatnie sprawdzenie. Domyślnie wyłączony; obie aplikacje współdzielą plik free_watch.json.
- **Testy:** 7 nowych testów (`test_free_watch.py`), łącznie 283.

## [0.6.8] – 2026-12-19

### Dodano – Naturalne odblokowywanie osiągnięć
- **Odblokowuj naturalnie:** nowy przełącznik w ustawieniach odblokowuje najpierw najczęstsze osiągnięcia – posortowane według tego, ilu graczy na świecie je ma – żeby profil zapełniał się jak u prawdziwego gracza, a nie w wewnętrznej kolejności gry.
- **Losowe przerwy:** obok *Opóźnienia* jest teraz pole *do*. Jeśli jest większe niż opóźnienie, każda przerwa między dwoma osiągnięciami ma losową długość pomiędzy nimi (np. 5–30 minut). Podgląd i potwierdzenie to pokazują. Obie opcje są domyślnie wyłączone; dotychczasowe działanie się nie zmienia.
- **Testy:** 4 nowych testów (`test_natural_unlock.py`), łącznie 276.

## [0.6.7] – 2026-12-19

### Dodano – Widok osiągnięć dla każdej gry (odblokowanie lub ponowne zablokowanie wybranych)
- **Prawy klik na grę → Pokaż osiągnięcia:** okno pokazuje wszystkie osiągnięcia tej gry ze stanem, opisem, datą odblokowania i odsetkiem graczy na świecie, którzy je mają. Z wyszukiwaniem i filtrem *Wszystkie / Odblokowane / Zablokowane*. Teksty są w języku twojego klienta Steam.
- **Odblokuj lub zablokuj ponownie dokładnie to, co zaznaczysz** – z potwierdzeniem, od razu zapisane w Steam. Ponowne zablokowanie (jak w Steam Achievement Manager) usuwa też datę odblokowania. Chronione 🔒 osiągnięcia (zmienić je może tylko serwer gry) są pomijane. Automatyczne przebiegi nadal nigdy same nie ruszają osiągnięć.
- **Jak to działa:** worker ma dwa nowe tryby, `--list-achievements` oraz `--unlock` / `--lock` z nazwami osiągnięć; podczas odczytu lub zapisu Steam przez kilka sekund pokazuje grę jako uruchomioną.
- **Testy:** 8 nowych testów (`test_achievement_view.py`), łącznie 272.

## [0.6.6] – 2026-12-19

### Dodano – Free Packages: tylko rozdawnictwa, dema naprawdę wyłączone
- **Tylko rozdawnictwa (−100 %):** nowy filtr pomija gry, które zawsze są darmowe (free to play), i zostawia tylko czasowe rozdawnictwa – te, które po aktywacji zostają twoje na zawsze. Aplikacja pyta Steam Store tuż przed aktywacją (odpowiedzi zapamiętywane na tydzień w `appdetails_cache.json`).
- **Dema naprawdę wyłączone:** przy wyłączonych *Demach* dema, które przemkną przez wyszukiwarkę Steam, są teraz rozpoznawane po danych ze sklepu i też pomijane. Oba filtry tylko ukrywają pakiety i niczego nie zapisują jako pominięte; wyłączenie przywraca wszystko.
- **Testy:** 5 nowych testów (`test_cost_filter.py`), łącznie 264.

## [0.6.4] – 2026-12-19

### Bezpieczeństwo – Ciasteczka logowania Steam w Menedżerze poświadczeń Windows
- **Koniec z ciasteczkami jawnym tekstem:** w Windows dwa ciasteczka Steam dla Free Packages (`sessionid`, `steamLoginSecure`) są teraz w Menedżerze poświadczeń Windows (*Panel sterowania › Menedżer poświadczeń › Poświadczenia systemu Windows*, wpis `SteamIdleAutomation/FreePackagesCookies`), zaszyfrowane twoim logowaniem do Windows. W `config.json` zostają tylko puste pola, więc skopiowany lub synchronizowany folder danych nie zabiera już twojego logowania do Steam.
- **Przenoszone automatycznie:** ciasteczka, które starsza wersja zostawiła w `config.json`, trafiają tam przy następnym uruchomieniu i znikają z pliku. Oba programy współdzielą wpis, wystarczy zalogować się raz. Wyłączenie *Zapisuj ciasteczka* usuwa go. macOS i Linux na razie działają po staremu.
- **Testy:** 7 nowych testów (`test_credstore.py`), łącznie 259.

## [0.6.3] – 2026-12-19

### Dodano – Chronione osiągnięcia i ochrona zwrotu
- **Chronione osiągnięcia są pomijane:** niektóre osiągnięcia może przyznać tylko serwer gry (Steam Achievement Manager nazywa je *chronionymi*). Aplikacja odczytuje je z lokalnej pamięci podręcznej Steam (`appcache/stats/UserGameStatsSchema_<AppID>.bin`), nie próbuje ich już odblokować i uznaje grę za ukończoną, gdy zostały tylko chronione. Lista pokazuje je jako `🔒 n`.
- **Ochrona zwrotu:** Steam zwraca pieniądze za grę do 14 dni od zakupu, jeśli grano w nią krócej niż 2 godziny. Gry, które aplikacja widzi po raz pierwszy, są teraz zostawiane w spokoju, aż minie 14 dni lub zostaną osiągnięte 2 godziny, więc idlowanie nigdy nie zabierze ci prawa do zwrotu. Aplikacja zapamiętuje, kiedy pierwszy raz zobaczyła każdą grę (`first_seen.json`, wspólny dla obu programów); przy pierwszym w ogóle uruchomieniu każda gra liczy się jako stara, więc nic nie jest wstrzymywane. Darmowe licencje się nie liczą, a ręczne uruchomienie gry nadal działa. Ustawienie: *Ochrona zwrotu* (wł.), dni i godziny do ustawienia.
- **Testy:** 8 nowych testów (`test_refund_protected.py`), łącznie 252.

## [0.6.2] – 2026-12-19

### Dodano – Free Packages: sprawdzanie przed aktywacją
- **Posiadane gry prosto z konta Steam:** jedno zapytanie do Steam (`/dynamicstore/userdata`) zwraca wszystkie posiadane aplikacje i pakiety, a także listę życzeń i listę ignorowanych. Tego, co już masz, aplikacja w ogóle nie próbuje. Ustawienie: *Posiadane z konta Steam* (wł.).
- **Wstępne sprawdzenie:** przed aktywacją aplikacja pyta Steam Store, czy pakiet to DLC lub ścieżka dźwiękowa, do której nie masz gry podstawowej, albo czy dla twojego konta nie ma strony sklepu (blokada regionalna, usunięty). Takie pakiety są od razu pomijane i zapisywane z powodem, więc nie zużywają żadnej z ~30 aktywacji na 90 minut. Odpowiedzi są pamiętane przez tydzień (`appdetails_cache.json`). Ustawienie: *Wstępne sprawdzenie* (wł.).
- **Nowe filtry:** *Pomijaj ignorowane gry* (wł.) i *Tylko lista życzeń* (wył.). Tylko ukrywają pakiety i niczego nie zapisują jako pominięte; wyłączenie przywraca wszystko.
- **Testy:** 9 nowych testów (`test_store_userdata.py`), łącznie 244.

## [0.6.1] – 2026-12-19

### Dodano – wersje przenośne dla Linuksa i macOS
- **AppImage dla Linuksa:** każde wydanie zawiera teraz `SteamIdleAutomation-v…-Python-Tkinter-linux-x86_64-Portable.AppImage` i `…-linux-arm64-Portable.AppImage` – jeden plik, `chmod +x`, dwuklik. Nic się nie instaluje; `.tar.gz` i `.deb` zostają bez zmian.
- **Przenośny ZIP dla macOS:** `…-Python-Tkinter-macos-arm64-Portable.zip` zawiera tę samą podpisaną ad hoc `SteamIdleAutomation.app` co `.dmg` oraz krótką notatkę *First Launch*. Rozpakuj, trzymaj gdzie chcesz, uruchom (za pierwszym razem: prawy klik → *Otwórz*).
- **Folder danych obok AppImage:** AppImage działa z tymczasowego folderu, który zmienia się przy każdym starcie. Program używa teraz jako własnego folderu tego, w którym leży plik `.AppImage`, więc *Folder danych → Obok programu* i położona obok `libsteam_api.so` działają.
- **Sprawdzane w każdym pull requeście:** nowy test buduje i sprawdza AppImage (x86_64 + ARM64) oraz ZIP dla macOS. 4 nowe testy (`test_portable_builds.py`).

## [0.6.0] – 2026-12-19

### Naprawiono – Free Packages: prawdziwy limit Steam i jasne komunikaty błędów
- **Koniec pętli ponownego logowania:** HTTP 403 ze Steam oznacza teraz *ten pakiet jest zablokowany dla twojego konta* (blokada regionalna lub wycofany), a nie *wylogowano*. Wcześniej jeden taki pakiet (np. SubID 105502) powodował tysiące odnowień logowania. Dodatkowo hamulec awaryjny zatrzymuje potok po 3 odnowieniach sesji w ciągu 10 minut.
- **Prawdziwy limit Steam:** około 30 darmowych licencji na 90 minut, a nie 50 na godzinę. Aplikacja sama liczy swoje aktywacje (wspólne dla obu programów) i robi przerwę, zanim Steam odmówi. Ustawienia: *Limit Steam: maks. aktywacji* i *na (min)*, 0 = wył., dowolnie ustawiane. Nowe instalacje zaczynają od 30 / 90; istniejące zachowują 50 / 60, dopóki tego nie zmienisz.
- **Wszystkie 84 kody wyników Steam:** każda odpowiedź jest najpierw klasyfikowana według numeru (posiadane, limit, brak gry podstawowej, niedostępne, chwilowe, konto), a kolumna Uwagi pokazuje komunikat Steam w języku aplikacji – słowo w słowo, gdy Steam wyśle stronę błędu. Pakiety wymagające gry podstawowej lub z blokadą regionalną są od razu pomijane zamiast ponawiane.
- **Mniejszy dziennik:** powyżej 10 MB plik dziennika zmienia nazwę na `.1` (zachowywane są najwyżej 3 stare pliki).
- **Limity dziennika do wyboru (karta Dziennik):** dzielenie dziennika przy dowolnym rozmiarze lub nigdy, dowolna liczba zachowanych starych części (0 = wszystkie, najstarsza znika pierwsza). Podpowiedź wyjaśnia, że bez dzielenia nic nie jest usuwane automatycznie, a miejsce zwalnia tylko „Wyczyść plik”. „Wyczyść plik” usuwa teraz także stare części; poziom dziennika przeniesiono z Ustawień do karty Dziennik.
- **Testy:** 21 nowych testów (`test_claim_limits.py`), łącznie 231.

## [0.5.9] – 2026-12-18

### Dodano – pole wyszukiwania w każdej kolumnie
- **Szukanie w kolumnie:** każda tabela ma teraz rząd pól wyszukiwania tuż przy nagłówkach – wpisz w *Nazwa*, *AppID*, *Czas gry*, *Status* … i zostają tylko pasujące wiersze. Kilka pól działa razem.
- **Mały język wyszukiwania:** zwykły tekst (wielkość liter i kolejność słów bez znaczenia), `!demo` ukrywa trafienia, `>20`, `<5`, `>=`, `<=`, `=` i `5..10` porównują pierwszą liczbę w komórce (godziny, %, osiągnięcia), `a | b` znajduje jedno z dwóch. *Esc* czyści pole; aktywne pola są wyróżnione.
- **Gdzie:** tabela biblioteki (⏱ Czas gry / 🏆 Osiągnięcia) i tabela 🎁 Free Packages. Uruchomione gry dalej się aktualizują przy aktywnym filtrze; kolumna *#* zachowuje pozycję na pełnej liście.
- **Testy:** 10 nowych testów (`test_column_filter.py`), łącznie 209.

## [0.5.8] – 2026-12-18

### Dodano – Setup łączony dla Windows
- **Jeden Setup dla obu programów:** nowy `SteamIdleAutomation-v…-Combo-Setup.exe` instaluje Python/Tkinter i Flutter/Dart za jednym razem. Każdy program zachowuje własną nazwę, folder, wpis w menu Start, deinstalator i sprawdzanie aktualizacji – Setup łączony tylko uruchamia po cichu dwa zwykłe Setupy jeden po drugim.
- **Również aktualizator:** uruchomiony ponownie aktualizuje już zainstalowane programy w ich obecnym folderze i dla tych samych użytkowników. Strona *Gotowe* pokazuje, co się stanie, np. *aktualizacja 0.5.7 → 0.5.8* lub *nowa instalacja*.
- **Wybór:** oba są zaznaczone; odznacz ten, którego nie chcesz. Ikony na pulpicie i *Uruchom po instalacji* są opcjonalne.
- **Każdy Setup jest też aktualizatorem:** Setupy Python/Tkinter i Flutter/Dart rozpoznają teraz istniejącą instalację i pytają tylko o to, co potrzebne – bez stron licencji, folderu, menu Start czy zadań. Zachowują folder, skróty i tryb instalacji, zamykają działający program i pokazują *Aktualizacja 0.5.7 → 0.5.8* przed aktualizacją na miejscu. Ustawienia i postęp zostają.
- **Sprawdzane w każdym pull requeście:** test na Windows buduje Setup łączony z zastępczymi Setupami, uruchamia go dwa razy (instalacja, aktualizacja) i sprawdza dwa osobne programy w dwóch folderach.

## [0.5.7] – 2026-12-18

### Dodano – Pilot w telefonie
- **Sterowanie z telefonu:** *Ustawienia → Pilot w telefonie*. Włącz, zeskanuj kod QR, a przeglądarka telefonu pokaże przegląd: postęp, pozostały czas, uruchomione gry i start/stop dla ⏱ Czasu gry, 🏆 Osiągnięć i 🎁 Free Packages.
- **Jak aplikacja na ekranie początkowym:** iPhone *Udostępnij → Do ekranu początkowego*, Android *Zainstaluj aplikację*. Ciemny wygląd Steam, angielski i niemiecki.
- **Listy i pojedyncze gry:** Czas gry, Osiągnięcia i Free Packages z wyszukiwaniem i filtrami; uruchom lub zatrzymaj grę jednym dotknięciem; zmień liczbę gier równolegle; czytaj dziennik.
- **Powiadomienia:** przebieg uruchomiony, zakończony lub zatrzymany, gra osiągnęła cel, dodano pakiety.
- **Bezpiecznie:** domyślnie wyłączony. Każde żądanie wymaga 8-znakowego kodu; 10 błędnych kodów blokuje adres na minutę; *Nowy kod* rozłącza wszystkie telefony. Osiągnięcia startują dopiero po potwierdzeniu na telefonie. Poza domem: Tailscale.
- **Jeden pilot dla obu programów:** Python/Tkinter i Flutter/Dart udostępniają tę samą stronę i to samo API.
- **Gotowe na natywną aplikację:** udokumentowane, wersjonowane API (`docs/REMOTE_API.md`) z listą możliwości, strumieniem zdarzeń do powiadomień push i formatem QR czytelnym dla aplikacji.
- **Testy:** 13 nowych testów (`test_remote_server.py`), łącznie 191.

## [0.5.6] – 2026-12-18

### Naprawiono – Jedna lista w kolejności startu i karty dla osiągnięć
- **Brak ukrytych gier przy starcie:** przy docelowym czasie gry o ukończeniu decydują tylko prawdziwe godziny Steam. Gry z `done.json` z wcześniejszego uruchomienia były pokazywane jako otwarte, ale przy starcie po cichu pomijane (np. 30 gier z 25,x z 26 h).
- **Jedna lista, od góry do dołu:** w ⏱ Czas gry uruchomione, oczekujące i otwarte gry dzielą jedną listę w wybranej kolejności. Uruchomiona gra nie skacze już do bloku na górze; stoi tam, gdzie stawiają ją jej godziny, i rośnie na żywo.
- **Karty osiągnięć:** *Wszystkie / Otwarte / Gotowe / Sprawdzone – chronione / Pominięte* nad tabelą, jak w Free Packages. Zastępują osobne okno *Pokaż listę*.
- **Free Packages:** link *Pominięte* otwiera kartę *Pominięte* zamiast osobnego okna; *Ponów odrzucone* jest obok kart.
- **Testy:** łącznie 178.

## [0.5.5] – 2026-12-18

### Dodano i naprawiono – Kolejność czasu gry i niezawodne zatrzymanie na celu
- **Kolejność dla ⏱ Czasu gry:** nowe pole *Kolejność* nad tabelą: *najmniej pozostałego czasu najpierw* (domyślnie – najpierw startują gry najbliżej celu), *najwięcej pozostałego czasu najpierw*, *nazwa A → Z / Z → A* i *losowo* (z *Przetasuj*). Sortuje tak samo tabelę i kolejkę startu i zapisuje się jako `playtime_order`.
- **Oczekujące gry w prawdziwej kolejności startu:** tabela pokazywała je według nazwy, więc kolejne gry wyglądały na losowe. Teraz następna gra do startu jest zawsze na górze.
- **Nowe gry zachowują kolejność:** gry znalezione przez automatyczne odświeżanie trafiają w wybraną kolejność zamiast na koniec.
- **Nigdy ponad cel:** oczekujące gry dostają aktualny czas gry przy każdym odświeżeniu, więc gra, która zyskała czas gdzie indziej, nie startuje już ze starym, zbyt długim pozostałym czasem. Gry, które już osiągnęły cel, są usuwane i nigdy nie startują.
- **Testy:** 12 nowych testów (`test_playtime_order.py`), łącznie 175.

## [0.5.4] – 2026-12-18

### Naprawiono – cała biblioteka znów jest wykrywana (ponad 1500 tytułów zamiast ~600)
- **Nowy format pamięci podręcznej Steam:** nowsze klienty Steam nie trzymają już lokalnej listy aplikacji w jednym pliku (`appcache/appinfo.vdf`), lecz w 256 małych plikach (`appcache/appinfo/appinfo_00.vdf` … `appinfo_ff.vdf`). Aplikacja nie znała tego formatu, nie znajdowała lokalnych tytułów i pokazywała tylko to, co zwraca Steam Web API (około 600 kupionych i uruchomionych gier). Darmowe licencje, nieuruchomione gry free-to-play, narzędzia i oprogramowanie z lokalnego klienta Steam znów są widoczne.
- Starsze klienty Steam z jednym plikiem nadal działają.
- **Testy:** 2 nowe testy, łącznie 163.

## [0.5.3] – 2026-12-18

### Dodano – osobny program z własną nazwą, dziennikiem zmian i sprawdzaniem aktualizacji
- **Jasna nazwa wszędzie:** tytuł okna, *Aplikacje i funkcje* w Windows, menu Start i skrót na pulpicie pokazują *Steam Idle Automation v0.5.3 (Python/Tkinter)*. Stare skróty „(Python)” są zastępowane podczas aktualizacji.
- **Własny dziennik zmian:** ten plik. Program Flutter/Dart ma własny (`CHANGELOG-Flutter.md`).
- **Sprawdzanie aktualizacji:** przy starcie aplikacja szuka nowszego wydania i pokazuje tylko zmiany tego programu. *Aktualizuj teraz* pobiera i uruchamia własny Setup; kopie przenośne otwierają stronę pobierania. Ustawienia: *Szukaj nowej wersji przy starcie* i *Szukaj aktualizacji teraz*.
- **Nowe nazwy plików:** `…-Python-Tkinter-Setup.exe`, `…-Python-Tkinter-Portable.exe`, `…-Python-Tkinter-macos-arm64.dmg`, `…-Python-Tkinter-linux-….tar.gz/.deb`.
- **Testy:** 7 nowych testów (`test_updater.py`), łącznie 161.

## [0.5.2] – 2026-12-16

### Naprawiono – czyste pakiety Windows, prawdziwe liczby osiągnięć i poprawny numer wersji
- **Python i Flutter już się nie nadpisują:** oba instalatory używały tego samego AppId, folderu i nazwy skrótu; instalacja jednego zastępowała drugi, a skrót mógł uruchomić złą aplikację. Edycja Python ma teraz własny AppId, folder i skrót *Steam Idle Automation (Python)*; edycja Flutter instaluje się jako *Steam Idle Automation (Flutter)* i usuwa pozostałości Pythona ze swojego folderu.
- **Jasne nazwy plików:** `…-Flutter-Setup.exe`, `…-Flutter-Portable.zip`, `…-Python-Setup.exe` i `…-Python-Portable.exe`.
- **Liczby osiągnięć ładują się dla całej biblioteki:** aplikacja Flutter pytała Steam o każdą grę osobno (ok. 1800 zapytań naraz); Steam ograniczał większość i te gry zostawały *otwarte (?)*. Teraz pyta o 100 gier na zapytanie jak aplikacja Python, ponawia ograniczone zapytania z przerwą i rozpoznaje gry bez osiągnięć (serwery dedykowane, narzędzia).
- **Poprawna wersja wszędzie:** tytuł okna i pasek boczny pokazywały na sztywno *v2.2* / *v2.3*; wersja pochodzi teraz z jednej stałej.
- **Testy:** 2 nowe testy Flutter (`ach_counts_test.dart`), łącznie 43.

## [0.5.0] – 2026-12-15

### Dodano – Aplikacja Python: kolejność listy, karty statusu i klikalne kafelki w Free Packages
- **Kolejność listy** z tymi samymi 8 opcjami co w aplikacji Flutter: osiągnięcia (najwięcej/najmniej najpierw), nazwa A–Z / Z–A, AppID (najnowsze/najstarsze najpierw), status i losowo. Sortuje tylko to, co już wczytano – bez nowego skanu sklepu.
- **Karty statusu** nad tabelą Free Packages: *Wszystkie*, *Otwarte*, *Dodane* i *Pominięte*, każda z liczbą.
- **Klikalne kafelki:** *Trafienia* pokazuje wszystko, *Dodane* przechodzi do dodanych, *Pozostały czas* do otwartych.
- **Osobna kolejność skanu sklepu** (trafność, najnowsze, najlepsze recenzje), zapisywana jako `free_store_sort_by`. Stare ustawienia przenoszą się automatycznie, więc obie aplikacje rozumieją `free_sort_by` tak samo (kolejność listy).
- **Zapis zachowuje ustawienia drugiej aplikacji:** aplikacja Python nie usuwa już przy zapisie `config.json` kluczy znanych tylko aplikacji Flutter.
- **Testy:** 8 nowych testów (`test_free_view.py`), łącznie 154 testy Python.

## [0.4.1] – 2026-12-14

### Poprawiono
- **Przebijanie kliknięcia przycisku zamknięcia (X) na zmaksymalizowane okno pod spodem w Windows 10/11 HiDPI i przy wielu monitorach (`src/steam_idle/app.py`):**
  - Włączono natywne **Per-Monitor V2 DPI Awareness** w Windows przed utworzeniem `tk.Tk()` oraz skalowanie geometrii okna i wysokości wierszy (`get_ui_scale()`), co usuwa błąd hit-testu w prawym górnym rogu (zamykanie zmaksymalizowanej przeglądarki pod spodem) i zapewnia ostry obraz na ekranach 4K.
  - Dodano blokadę ponownego wejścia (`_closing`) oraz opóźnienie `root.destroy()` o 50 ms w `on_close()`, aby Windows zdążył zakończyć cykl `WM_NCLBUTTONUP`.

## [0.4.0] – 2026-12-14

### Dodano i ulepszono
- **Przekazywanie w czasie rzeczywistym z Darmowych pakietów do Czasu gry i Osiągnięć (`src/steam_idle/app.py`, `src/steam_idle/i18n.py`):**
  - Każdy pakiet odebrany przez wątek **🎁 Free Packages** (ciągły pipeline, wczesna sonda cooldownu lub pojedyncze dodanie prawym przyciskiem myszy) trafia **natychmiast w czasie rzeczywistym (0 ms)** do list, liczników i ETA trybów **⏱ Playtime** oraz **🏆 Achievements** – nawet w stanie bezczynności, bez czekania na pamięć podręczną Steam Web API.
  - Aktywne harmonogramy dodają nową grę bezpośrednio do kolejki na żywo (z zachowaniem aktywnego sortowania Osiągnięć), a harmonogramy w trybie **⏸ Standby** budzą się automatycznie po krótkim 2,5-sekundowym opóźnieniu na synchronizację licencji w lokalnym kliencie Steam.
  - `_merge_live_library()` chroni świeżo dodane gry przed opóźnionymi odpowiedziami Steam Web API, a importy samych SubID automatycznie planują odświeżenie w tle.

## [0.3.9] – 2026-12-14

### Dodano i Ulepszono
- **Ciemny pasek tytułu Windows 10/11 nawet bez fokusu (`src/steam_idle/app.py`):** Natywne atrybuty DWM (`DWMWA_USE_IMMERSIVE_DARK_MODE`, `DWMWA_CAPTION_COLOR = #171a21`) dla okna głównego i wszystkich okien dialogowych.
- **Czyste listy rozwijane bez trwałego niebieskiego zaznaczenia (`src/steam_idle/app.py`):** Dopasowane kolory zaznaczenia `TCombobox` i automatyczne czyszczenie zaznaczenia po wyborze.
- **Pojedyncze uruchamianie / dodawanie prawym przyciskiem we wszystkich 3 trybach (`app.py`, `scheduler.py`):** **⏱ Czas gry**, **🏆 Osiągnięcia** i **🎁 Free Packages**.

## [0.3.8] – 2026-12-14

### Dodano – Pierwsze stabilne wydanie wieloplatformowe (Windows x64, macOS Apple Silicon ARM64, Linux x86_64 i ARM64)
- **Pełna obsługa macOS Apple Silicon (ARM64) oraz Linux (x86_64 + ARM64):**
  - **Wieloplatformowe wykrywanie Steamworks (`steamworks.py`):** automatycznie znajduje i weryfikuje `steam_api64.dll` (Windows PE64), `libsteam_api.dylib` (macOS Mach-O `arm64` / Universal2, w tym wewnątrz pakietów `.app`/`.bundle`) oraz `libsteam_api.so` (Linux ELF64 `x86_64` i `aarch64`).
  - **Foldery Steam, konfiguracja, czyszczenie i logowanie (`library.py`, `config.py`, `cleanup.py`, `steam_login.py`):** obsługa macOS (`~/Library/Application Support/Steam`) i Linuxa (natywny, Flatpak i Snap), restart Steam na macOS/Linux oraz czyszczenie POSIX mini-przeglądarki.
  - **Dopracowanie UI na macOS i Linuxie (`virtual_table.py`, `app.py`, `start.sh`):** prawy klik macOS (`<Button-2>` / `Ctrl+Klik`), płynne przewijanie trackpadem i X11, ikona PNG oraz skrypt `start.sh`.
- **Wieloplatformowe pakowanie i CI na 4 systemach:** generuje `.ico`/`.png`/`.icns` i automatycznie publikuje **8 plików**: Windows (`.exe` portable i instalator), macOS ARM64 (`.dmg`), Linux x86_64 i ARM64 (`.tar.gz` + `install.sh` i `.deb`), ZIP ze źródłami oraz pakiet GHCR.

## [0.3.7] – 2026-12-14

### Naprawiono
- **Tabela Osiągnięć i kolejka startowa są teraz zgodne 1:1 (brak przeskakiwania po uruchomieniu) (`src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Wcześniej gry zapisane w `achievements_done.json` z pozostałymi chronionymi/DLC osiągnięciami były pokazywane na górze jako **`○ otwarte`**, a po starcie pomijane, co powodowało nagłe przeskakiwanie listy.
  - Teraz mają własny status **`✔ sprawdzone (chronione)`** (`ROW_CHECKED`) poniżej naprawdę otwartych gier, dzięki czemu kolejność w tabeli i w kolejce jest identyczna.
- **Menu kontekstowe pod prawym przyciskiem w tabeli (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`):**
  - Prawy klik na sprawdzonej/ukończonej grze w **🏆 Osiągnięcia** pozwala wybrać **↻ Sprawdź ponownie osiągnięcia** (również na żywo w działającej kolejce), obok otwarcia strony Steam i skopiowania AppID.

## [0.3.6] – 2026-12-14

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

## [0.3.5] – 2026-12-14

### Naprawiono
- **Nieudane losowe testy i sondy cooldownu natychmiast wracają na swoje oryginalne miejsce (koniec z zablokowanymi zielonymi wierszami) (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Wcześniej losowe sondy w `run_deep_sanity_probe()` ustawiały status `CLAIM_CLAIMING` (przypięte na górze na zielono) i nie resetowały go po niepowodzeniu, przez co odrzucone pakiety gromadziły się na szczycie listy.
  - Teraz nieudane losowe sondy (`CLAIM_ERROR` / `CLAIM_RATE_LIMITED`) oraz sondy cooldownu w tle natychmiast emitują `waiting`, przywracając każdy pakiet dokładnie na jego pierwotną posortowaną pozycję (`○ Oczekuje`).
  - Wyeliminowano wyścig między wątkiem roboczym a interfejsem w `_upsert_free_row(..., update_state=False)` oraz dodano czyszczenie pozostałych stanów `CLAIM_CHECKING` / `CLAIM_CLAIMING` po wznowieniu z cooldownu lub zatrzymaniu.
- **Czytelniejsze kolory statusów w tabeli Free Packages (`src/steam_idle/app.py`):**
  - **Bursztynowy (`#f0b429`)** oznacza teraz aktywne żądania (`⏳ Sprawdzanie…` / `▶ Dodawanie…`), natomiast **Zielony (`#a4d007`)** jest zarezerwowany wyłącznie dla pakietów **faktycznie dodanych** (`✔ Dodano`).

## [0.3.4] – 2026-12-14

### Ulepszono
- **Losowy test w całym katalogu chroniący przed blokami 3+ zablokowanych pakietów (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Przed ogłoszeniem cooldownu po 3 kolejnych błędach `HTTP 500` sprawdza do **2 nowych losowych pakietów z całej listy** (sukces dowodzi braku cooldownu i automatycznie pomija cały zablokowany blok po 3×); sondy cooldownu również losują z całego katalogu.

## [0.3.3] – 2026-12-14

### Dodano
- **Menu kontekstowe pod prawym przyciskiem myszy do ręcznego pomijania pakietów (`src/steam_idle/app.py`, `src/steam_idle/virtual_table.py`):**
  - Prawy przycisk na dowolnym wierszu w **🎁 Free Packages** pozwala kliknąć **⏭ Pomiń pakiet** (lub cofnąć), otworzyć stronę Steam lub skopiować AppID/SubID; działa na żywo nawet podczas cooldownu i trafia do kategorii **👤 Pominięto ręcznie** w oknie **`X pominięto ↗`**.

## [0.3.2] – 2026-12-14

### Ulepszono
- **Zawsze widoczne, większe paski przewijania o wysokim kontraście (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`):**
  - Minimalna wysokość suwaka 10 % nawet przy 25 000–100 000+ wierszach, stała szerokość ~19 px w stalowoniebieskim stylu z liniami chwytu, brak ucinania po prawej oraz stały pasek także w zakładce **📜 Dziennik**.

## [0.3.1] – 2026-12-14

### Dodano
- **Automatyczne pomijanie problematycznych darmowych pakietów po 3 potwierdzonych odrzuceniach (`src/steam_idle/freepackages.py`):**
  - Gdy pojedynczy pakiet zostanie odrzucony 3× poza prawdziwym cooldownem (potwierdzone udanym dodaniem kolejnego pakietu, np. blokada regionalna `HTTP 500`, konfigurowalne w **Ustawienia → Free Packages**), jest automatycznie pomijany, a sondy cooldownu rotują dalej.
- **Klikalny link «X pominięto ↗» pod «Dodano» (`src/steam_idle/app.py`):**
  - Otwiera szczegółową listę pominiętych pakietów z powodem, kategorią, wyszukiwaniem, podwójnym kliknięciem do sklepu Steam oraz przyciskami **↻ Spróbuj ponownie**.

## [0.3.0] – 2026-12-14

### Dodano
- **Konfigurowalne ciągłe logowanie debugowe (`src/steam_idle/debug_log.py`):**
  - **Trzy poziomy logowania** w **Ustawienia → Dodatki** oraz bezpośrednio na pasku zakładki **📜 Dziennik** (`off` bez pliku, `important` domyślny dla ważnych zdarzeń i błędów, oraz `all` pełny ślad wszystkich podsystemów wraz z `worker --debug`, HTTP, CDP, pulą 32 slotów i wyjątkami).
  - **Jeden ciągły plik z pustymi liniami po każdym restarcie:** Wszystkie wpisy dopisują się ciągle do `steam_idle.log` (bez nadpisywania), dodając **3 puste linie** i nagłówek sesji przy każdym uruchomieniu.
  - **Automatyczne ukrywanie sekretów** (klucz API, `sessionid`, `steamLoginSecure`) oraz ulepszony pasek zakładki **📜 Dziennik** (otwieranie pliku/folderu, podgląd debug na żywo, rozmiar pliku i czyszczenie).

## [0.2.9] – 2026-12-14

### Naprawiono
- **Pobieranie ciasteczek z Mini-Przeglądarki w Microsoft Edge na Windows 11 (`src/steam_idle/steam_login.py`):**
  - Naprawia przedwczesne anulowanie przez mechanizm relaunch Edge (`--edge-skip-compat-layer-relaunch`), monitoruje stan okna przez CDP, zamyka czysto przez `Browser.close` (bez osieroconych procesów) i kieruje na stronę główną Steam zamiast `/account/licenses/`.

## [0.2.8] – 2026-12-14

### Dodano
- **Wbudowany mini-przeglądarkowy login Steam i automatyczne odnawianie sesji 24 h (`src/steam_idle/steam_login.py`):**
  - **Przycisk jednego kliknięcia `🌐 Steam Login`** w **🎁 Free Packages** i **Ustawieniach** – koniec z ręcznym kopiowaniem `sessionid` i `steamLoginSecure` przez F12!
  - Otwiera czyste okno mini-przeglądarki (Edge/Chrome/Brave) na `store.steampowered.com/login/` z odizolowanym profilem (`steam_login_profile`), automatycznie pobiera i weryfikuje oba ciasteczka oraz zamyka okno.
  - **Automatyczne nocne odnawianie 24 h:** Po zaznaczeniu „Zapamiętaj mnie” pipeline w tle (`--headless=new`) odnawia wygasłe tokeny bez przerywania pracy. Dodano przycisk usuwania profilu.

## [0.2.7] – 2026-12-14

### Dodano
- **Podświetlanie wiersza kliknięciem i dwuklik otwierający stronę Steam (`VirtualTable`):**
  - Kliknięcie wiersza w **🎁 Free Packages**, **⏱ Czas gry** lub **🏆 Osiągnięcia** podświetla cały wiersz (`#2e5c8a`) i utrzymuje zaznaczenie na wybranej grze podczas przewijania i sortowania.
  - Dwuklik (lub `Enter`) otwiera stronę gry/pakietu w sklepie Steam (`/app/<appid>/` lub `/sub/<subid>/`).

### Naprawiono
- **Awaria `UnicodeEncodeError: 'charmap'` w pliku `.exe` (`entry.py` i `worker.py`):** Wymuszono UTF-8 (`errors="replace"`) dla `stdout`/`stderr`, dzięki czemu osiągnięcia z Unicode/emoji nie wywołują już okna błędu PyInstaller.
- **Pełne 100 % pokrycia katalogu Free Packages:** Deterministyczne stronicowanie `Released_DESC` usuwa 15–35 % duplikatów z sortowania Trafność i automatycznie uzupełnia starsze niepełne pamięci podręczne.
- **Nieblokujące powiadomienie o wygasłej sesji w nocy i odświeżanie `sessionid`:** Ponowna weryfikacja `verify_session()` przed zatrzymaniem i ostrzeżenie w pasku bez blokowania okna.

## [0.2.6] – 2026-12-14

### Naprawiono
- **Skanowanie Free Packages nie zatrzymuje się już po kilku tysiącach pozycji (`src/steam_idle/freepackages.py`):**
  - **Automatyczne wznawianie po `HTTP 429` z odliczaniem na żywo:** Natychmiast zapisuje pamięć podręczną, adaptacyjnie zwalnia tempo (`0,4 s` bazowo), cierpliwie przeczekuje limit Steam (`15 s → 30 s → 60 s …`) z odliczaniem na żywo i skanuje do 100 %.
  - **Odzyskiwanie po `5xx`, `IncompleteRead` i pustych stronach:** Obsługuje `http.client.HTTPException`, automatycznie ponawia przejściowe błędy sieci/JSON oraz puste strony w środku katalogu bez cichego przerywania.

## [0.2.5] – 2026-12-14

### Dodano
- **Automatyczne odświeżanie (przy starcie i w trakcie) + Tryb czuwania / pauzy dla nowych gier:**
  - **Świeża biblioteka przy starcie:** Kliknięcie **▶ Start** w **⏱ Czas gry** lub **🏆 Osiągnięcia** zawsze najpierw odświeża bibliotekę Steam (wraz z postępem osiągnięć).
  - **Okresowe odświeżanie w tle (`auto_refresh_minutes`, domyślnie `3 min`, `0 = wył.`):** Podczas działania lub czuwania biblioteka odświeża się w tle i od razu dopisuje nowe gry do kolejki.
  - **Natychmiastowe wybudzanie z Free Packages:** Gdy **🎁 Free Packages** odbierze nowe gry, automatyczne odświeżenie od razu wybudza **🏆 Osiągnięcia** i **⏱ Czas gry**.
  - **Tryb czuwania / pauzy (`watch_for_new_games`, domyślnie włączony):** Po ukończeniu wszystkich otwartych gier tryb przechodzi w **⏸ Standby** (bursztynowa plakietka + odliczanie) i czeka na nowe gry aż do ręcznego **■ Stop**. **Odśwież** działa teraz także w trakcie pracy.

## [0.2.4] – 2026-12-14

### Dodano
- **Wirtualizowane pełne tabele (`src/steam_idle/virtual_table.py`) – WSZYSTKIE pakiety przewijane płynnie w 60 FPS:**
  - **🎁 Free Packages:** Całkowicie usunięto dawny limit 450 widocznych wierszy. Każdy wczytany i zaimportowany pakiet (10 000–66 000+ pozycji) znajduje się teraz na przewijanej liście – Aktywne → wszystkie Oczekujące → wszystkie Dodane/Pominięte → wszystkie Posiadane – z nową kolumną pozycji **`#`** oraz wskaźnikiem widocznego zakresu na żywo.
  - **⏱ Czas gry i 🏆 Osiągnięcia:** Główna tabela biblioteki również korzysta z `VirtualTable`, zachowując płynność przy ponad 10 000 tytułów.
  - **Pamięć podręczna posiadanych tytułów:** Odczyty `packageinfo.vdf` są buforowane przez 30 s, dzięki czemu strumieniowanie ponad 66 000 pakietów nie zacina interfejsu.

## [0.2.3] – 2026-12-14

### Dodano
- **Adaptacyjne ETA we wszystkich 3 trybach (`eta.py` + `eta_stats.json`):**
  - **⏱ Czas gry:** Pozostały czas i przewidywana godzina/data zakończenia przed startem i na żywo (z uwzględnieniem wspólnej puli 32 slotów lub `∞`).
  - **🏆 Osiągnięcia:** Wyliczane z liczby otwartych osiągnięć, opóźnienia i zmierzonego narzutu na grę (`wstępne` → `uczy się` → `dokładne`).
  - **🎁 Free Packages:** Dedykowana karta **ETA** ze wstępnym szacunkiem, ochroną przed skokiem w pierwszych 90 s i wielodniowym uczeniem rytmu zapisywanym w `eta_stats.json` + ETA skanowania na żywo.

## [0.2.2] – 2026-12-13

### Dodano
- **Wspólna pula 32 slotów (`SteamSlotPool`) i niezależny start/stop:** **⏱ Czas gry**, **🏆 Osiągnięcia** i **🎁 Free Packages** można teraz uruchamiać i zatrzymywać osobno, z ostrzeżeniem na żywo przy `32 / 32`, że kolejne prawdziwe gry nie będą zliczać czasu.
- **Maks. godzin na przebieg `0 = wył.` i tryb nieskończony (`∞`):** Przy `0` działa tylko docelowy czas gry; przy obu wartościach `0` gry działają bez końca do ręcznego zatrzymania (z ostrzeżeniem).
- **Strumieniowanie na żywo WSZYSTKICH Free Packages + pamięć podręczna (`free_cache.json`):** Koniec z limitem 250 i `x/50` – pobiera, sortuje na żywo i zapisuje wszystkie pakiety w Dokumentach.

### Zmieniono
- **Usunięto stare pole „Odblokuj osiągnięcia“ z Ustawienia → Dodatki.**

## [0.2.1] – 2026-12-13

### Dodano
- **Automatyczny test zakończenia cooldownu (`free_cooldown_probe_enabled`, domyślnie co 60 s):**
  - Okresowo sprawdza pierwszy odrzucony pakiet podczas ruchomego limitu 50/godz. Steam i wznawia od razu po zwolnieniu limitu zamiast czekać pełne 61 minut.
- **Bezstratny restart od początku listy po cooldownie:** Wszystkie gry odrzucone podczas cooldownu są zachowywane i ponawiane od samego początku listy malejąco według liczby osiągnięć.

### Zmieniono
- **🎁 Free Packages przeniesione do Przeglądu (`⏱` / `🏆` / `🎁`):** Bardziej zwarty przegląd i filtry wyszukiwania; sesja webowa oraz ustawienia potoku przeniesione do **Ustawień**.

## [0.2.0] – 2026-12-13

### Dodano
- **Szczegółowy podgląd na żywo w 🎁 Darmowe pakiety:** 6-kolumnowa kolorowa tabela z powodem/szczegółem, pasek postępu i baner cooldownu.
- **Sortowanie `🏆 Najwięcej osiągnięć najpierw`:** pobiera dokładną liczbę osiągnięć i sortuje malejąco.
- **Przycisk ✔ Testuj sesję:** weryfikuje `sessionid` i `steamLoginSecure` na `store.steampowered.com/account/licenses/`.

### Naprawiono
- **Prawdziwa obsługa `CookieJar`:** naprawiono pętlę przekierowań 302 blokującą odczyt `AddFreeLicense(subid)`.
- **Niezawodne wykrywanie cooldownu (50/godz.):** rozpoznaje HTTP 429, kody 53/84 oraz 3 kolejne odrzucenia bez trwałego zapisywania ich w `claimed_free.json`.

## [0.1.9] – 2026-12-13

### Dodano
- **Zakładka 🎁 Darmowe pakiety i auto-pipeline (działa w tle bez pauzowania jak karta przeglądarki):**
  - Szczegółowe wyszukiwanie w sklepie Steam z presetami (**WSZYSTKIE**, **Bez dem**, **Bez dem + osiągnięcia**, **Gry + osiągnięcia**), filtrami typów, słowem kluczowym i podglądem.
  - Import list/skryptów ze **SteamDB** (`steamdb.info/freepackages/`) z automatycznym pomijaniem posiadanych pakietów przez `packageinfo.vdf`.
  - Łączy **1. Dodawanie darmowych pakietów (limit 50/godz. + automatyczna przerwa) → 2. Odświeżenie biblioteki → 3. Osiągnięcia → 4. Czas gry** z opcjonalną pętlą ciągłą; ciasteczka domyślnie tylko w RAM.

## [0.1.8] – 2026-12-13

### Dodano
- **Automatyczne czyszczenie pozostałości Steam (`cleanup_steam_leftovers`, domyślnie włączone):** po zakończeniu niezainstalowanej gry usuwa pusty folder `steamapps/shadercache/<appid>` (0 plików) i osierocony klucz rejestru `HKCU\Software\Valve\Steam\Apps\<appid>`, nie ruszając zainstalowanych gier.
- **Przyciski konserwacji w Ustawieniach:** **🧹 Wyczyść pozostałości Steam teraz** oraz **🔄 Uruchom ponownie Steam** (bez wylogowywania, aby natychmiast zresetować tymczasowy status «zainstalowane»).
- Czytelna wskazówka na pulpicie, w ustawieniach i w dzienniku, że niezainstalowane gry zajmują 0 bajtów i po restarcie Steam wracają do «Zainstaluj».

### Zmieniono
- Procesy w tle nie ustawiają już `SteamOverlayGameId`, dzięki czemu nakładka Steam nie podłącza się niepotrzebnie.

## [0.1.7] – 2026-12-13

### Dodano
- **Opcjonalny klucz API i SteamID64 (działa od razu bez konfiguracji):**
  - Bez klucza Steam Web API aplikacja automatycznie wykrywa aktywne konto z `config/loginusers.vdf` (lub `userdata/`), wczytuje całą bibliotekę z lokalnego klienta Steam i odczytuje zapisane osiągnięcia z `appcache/stats/*.bin` w <1 s.
  - Z kluczem API pozostaje aktywny **tryb hybrydowy** (Web API + lokalna pamięć podręczna) zapewniający dokładne czasy z chmury i pełne liczby osiągnięć.
- Wskaźnik **aktywnego trybu**, okno **ℹ️ Zalety i wady** w Ustawieniach oraz tabela porównawcza w `README.md`.

### Zmieniono
- Pierwsze uruchomienie bez klucza API nie wymusza już otwarcia zakładki Ustawienia – lokalna biblioteka ładuje się od razu.

## [0.1.6] – 2026-12-13

### Dodano
- Oddzielne ustawienie **Gry jednocześnie (1–32)** dla trybu osiągnięć (`achievements_max_parallel`, domyślnie: **1**), całkowicie niezależne od limitu czasu gry.
- Podgląd na żywo, okno potwierdzenia i kafelek **Uruchomione** pokazują teraz dedykowany limit dla osiągnięć.

## [0.1.5] – 2026-12-13

### Naprawiono
- Kliknięcie **Start** w widoku **🏆 Osiągnięcia** uruchamia teraz bezpośrednio tryb osiągnięć (zamiast wracać do czasu gry), a etykieta przycisku dopasowuje się automatycznie.
- Dodano podgląd na żywo w **Ustawienia → Tempo osiągnięć**, aby od razu było jasne działanie `Maks. na grę (0 = wszystkie)` i `Odstęp (sek.)`.
- Zbieranie czasu z włączonymi osiągnięciami pomija teraz gry bez otwartych osiągnięć, a osiągnięcia chronione po stronie serwera nie blokują już trwale ukończenia.

## [0.1.4] – 2026-12-13

### Dodano
- Pełny **przegląd osiągnięć** obok przeglądu godzin gry z przełącznikiem bezpośrednio na karcie Przegląd (**⏱ Czas gry** | **🏆 Osiągnięcia**):
  - Pokazuje całą bibliotekę (uruchomione, z otwartymi osiągnięciami, ukończone w 100%, bez osiągnięć, wykluczone i odfiltrowane) wraz z `odblokowane / łącznie`, paskiem postępu i statusem.
  - Ogólny pasek postępu osiągnięć pobierany w tle przez zbiorcze API Steam (`GetTopAchievementsForGames`) z aktualizacją na żywo przy każdym odblokowaniu.
- **Pokaż listę** dostosowuje się teraz do aktywnego trybu widoku (kolejka godzin lub gry z otwartymi osiągnięciami).

### Zmieniono
- Tryb **🏆 Tylko osiągnięcia** automatycznie pomija gry ukończone już w 100% (oraz z 0 osiągnięć) bez zbędnego uruchamiania workerów i przełącza widok na **🏆 Osiągnięcia**.

## [0.1.3] – 2026-12-13

### Dodano
- Regulacja tempa odblokowywania osiągnięć (zarówno w trybie **Tylko osiągnięcia**, jak i podczas zbierania czasu):
  - **Maks. na grę** (`--achievements-max`, `0 = wszystkie`): ogranicza liczbę osiągnięć odblokowywanych na grę w jednym przebiegu; gry z pozostałymi osiągnięciami nie są oznaczane jako ukończone w `achievements_done.json`.
  - **Odstęp (sek.)** (`--achievements-delay`, `0 = natychmiast`): czeka określoną liczbę sekund między osiągnięciami i wywołuje `StoreStats()` po każdym z osobna, zapewniając osobne znaczniki czasu przy natychmiastowej reakcji na Stop.
- Wybierany wspólny **Folder danych** w Ustawieniach (domyślnie: `Documents\Steam Idle Automation` – wspólny dla Instalatora, Portable `.exe` i wersji ze źródeł): **Dokumenty (wspólny)**, **Obok programu (portable)**, **AppData** lub **Własny folder…** z przyciskami **Przeglądaj** i **Otwórz** oraz automatycznym importem istniejących plików.

### Zmieniono
- Zakładka Ustawienia jest teraz przewijana, dzięki czemu przyciski Zapisz i Resetuj są zawsze dostępne na mniejszych ekranach i przy wysokim skalowaniu DPI.

## [0.1.2] – 2026-12-13

### Naprawiono
- Osiągnięcia działają teraz również z kopiami `steam_api64.dll` z SDK 1.35–1.49, które nie eksportują `SteamAPI_SteamUserStats_v011` ani `SteamUserStats()`: wrapper pobiera teraz `ISteamUserStats` przez `SteamClient()` → `SteamAPI_ISteamClient_GetISteamUserStats` z dokładną wersją ABI wykrytą na podstawie eksportów DLL.
- `load_stats()` czeka teraz, aż faktyczny stan osiągnięć użytkownika zostanie odebrany ze Steam (a nie tylko ich liczba), w razie potrzeby ponawia `StoreStats()` raz po przetworzeniu callbacków i pomija bardzo stare DLL bez płaskiego API podczas automatycznego wyszukiwania.

## [0.1.1] – 2026-12-13

### Naprawiono
- Przepływ wydań Windows uruchamia teraz test weryfikacyjny plików `.exe` przez `python packaging/build.py --smoke-test` (`subprocess.run`) zamiast PowerShell, dzięki czemu wersja portable `.exe` i instalator `Setup.exe` są niezawodnie przesyłane do GitHub Releases.

## [0.1.0] – 2026-12-13

### Dodano
- Lokalny czytnik pamięci podręcznej klienta Steam (`appcache/appinfo.vdf`, `appcache/packageinfo.vdf` i `userdata/<id>/config/localconfig.vdf`): wykrywa darmowe licencje, gry nieuruchamiane lub z niewielkim czasem gry oraz posiadane aplikacje/narzędzia pomijane przez Steam Web API – wraz z rzeczywistym lokalnym czasem gry i danymi o osiągnięciach.
- Gotowe pliki wykonywalne dla Windows – bez konieczności instalowania Pythona:
  - **Portable** (`SteamIdleAutomation-v0.1.0-portable.exe`): pojedynczy samodzielny plik `.exe`, zapisujący ustawienia, postęp i dziennik obok siebie.
  - **Instalator** (`SteamIdleAutomation-v0.1.0-setup.exe`): instalator Inno Setup ze skrótem w menu Start, opcjonalnym skrótem na pulpicie, deinstalatorem i zapisem danych użytkownika w `%APPDATA%\Steam Idle Automation`.
- Automatyczne wyszukiwanie `steam_api64.dll` w zainstalowanych grach Steam (z preferencją dla nowoczesnej 64-bitowej biblioteki DLL z obsługą osiągnięć; ręcznie skopiowana DLL obok programu nadal ma pierwszeństwo).
- Ikona aplikacji (`assets/icon.ico`), lokalny skrypt budowania (`packaging/build.py`) oraz automatyczne kompilacje Windows w GitHub Actions.

### Zmieniono
- Spakowane pliki `.exe` uruchamiają procesy robocze w tle przez `--worker` zamiast `python -m steam_idle.worker`.
- Podsumowanie biblioteki w dzienniku zlicza teraz wszystkie lokalnie wykryte aplikacje i narzędzia, nie tylko zainstalowane.

## [0.0.9] – 2026-12-13

### Dodano
- Więcej źródeł: darmowe licencje (`include_free_sub`), tytuły jeszcze niesprawdzone przez Valve, wszystkie aplikacje/narzędzia/programy zainstalowane w dowolnym folderze biblioteki Steam oraz własne AppID.
- Filtry w przeglądzie: Gry, Darmowe, Aplikacje i narzędzia, Własne AppID oraz wyszukiwanie po nazwie. Uruchamiane są tylko tytuły, które przejdą filtry.
- Przycisk 🔄 Odśwież; biblioteka wczytuje się automatycznie po otwarciu okna.

### Zmieniono
- Przegląd zawsze pokazuje całą bibliotekę: typ, godziny (rozegrane / cel), postęp w procentach i status (działa, czeka, otwarte, ukończone, wykluczone, odfiltrowane) każdego tytułu. Uruchomione tytuły są na górze.
- Ogólny pasek postępu obejmuje teraz całą bibliotekę (wykluczone i odfiltrowane tytuły się nie liczą).

### Naprawiono
- Komunikat o błędzie przy wczytywaniu biblioteki mógł zamknąć okno zamiast się wyświetlić.

## [0.0.8] – 2026-12-13

### Dodano
- Przycisk „🏆 Tylko osiągnięcia”: odblokowuje wszystkie osiągnięcia każdej gry, która je ma, bez nabijania czasu gry. Każda gra jest otwarta tylko kilka sekund, maksymalnie tyle naraz, ile ustawiono. Lista wykluczeń nadal obowiązuje; gry bez osiągnięć są pomijane.
- Osobny plik postępu `achievements_done.json`; lista ukończonych pokazuje odblokowane osiągnięcia dla każdej gry, a dziennik sumę z rundy.
- Opcja workera `--achievements-only`.

## [0.0.7] – 2026-12-13

### Zmieniono
- „Pomijaj powyżej” to teraz **docelowy czas gry**: każda gra działa tylko do lekkiego przekroczenia celu (+6 minut zapasu), np. 12,5 h i cel 13 h → działa 0,6 h. „Godziny na grę” to teraz górny limit jednej rundy.
- Kolejka zaczyna od gier najbliższych celu. Lista pokazuje, jak długo będzie działać każda gra, a szacowany pozostały czas uwzględnia czas każdej gry.
- Gra przerwana przez limit nie jest oznaczana jako ukończona i jest kontynuowana w następnej rundzie.

## [0.0.6] – 2026-12-13

### Dodano
- Podgląd na żywo: tabela uruchomionych gier ze statusem, czasem działania, pozostałym czasem i paskiem postępu; kafelki: uruchomione, oczekujące, ukończone i łączny pozostały czas; ogólny pasek postępu; listy „Następne” i „Ukończone w tej rundzie”.
- Nowoczesny ciemny wygląd z kartami (Przegląd, Ustawienia, Dziennik).

### Zmieniono
- Ustawienia są pogrupowane i opisane; pole testowego AppID jest wyraźnie oznaczone jako tylko dla przycisku Test, a przegląd informuje, że Start automatycznie wczytuje całą bibliotekę.

## [0.0.5] – 2026-12-13

### Dodano
- Interfejs graficzny (`start.bat`): pola na klucz API (ukryty), SteamID64, godziny na grę, liczbę gier jednocześnie, limit godzin, listę wykluczeń, osiągnięcia i język; przyciski Test, Pokaż listę, Start, Stop i Wyczyść listę ukończonych; dziennik na żywo i pasek stanu.
- Wczytywanie biblioteki przez `IPlayerService/GetOwnedGames`, łącznie z uruchamianymi grami free-to-play, z jasnymi komunikatami przy błędnym kluczu lub prywatnym profilu.
- Kolejka do 32 gier jednocześnie, pomijająca gry ukończone, wykluczone i długo grane; postęp w `done.json`, ustawienia w `config.json`.
- Szacowany łączny czas w widoku listy.
- Poprawne zamykanie wszystkich gier po kliknięciu Stop i przy zamykaniu okna.
- Pliki dziennika `steam_idle.log` (interfejs) i `test_worker.log` (skrypt testowy).

## [0.0.4] – 2026-12-13

### Dodano
- Proces w tle `steam_idle.worker`: rejestruje się w Steam z AppID gry przez `steam_api64.dll` (ctypes), działa przez ustalony czas i poprawnie się zamyka.
- Obsługa różnych wersji SDK (`SteamAPI_InitFlat`, `SteamAPI_Init`, `SteamInternal_SteamAPI_Init`; ISteamUserStats v010–v013 i stary dostęp; opcjonalne `RequestCurrentStats`).
- Opcjonalne odblokowanie wszystkich osiągnięć (`--achievements`, domyślnie wyłączone).
- Zatrzymanie przez plik stopu, nadzór procesu nadrzędnego lub Ctrl+C.
- `test_worker.bat`: test podwójnym kliknięciem z AppID 480 (Spacewar) przez 2 minuty.
- Testy automatyczne z udawanymi bibliotekami Steam i proces testowy.

## [0.0.3] – 2026-12-13

### Naprawiono
- Proces wydań pobiera teraz kod zwykłym gitem, ponieważ `actions/checkout` nie obsługuje repozytoriów SHA-256.

## [0.0.2] – 2026-12-13

### Dodano
- Szkielet projektu: README, licencja MIT, `.gitignore`, dziennik zmian.
- Automatyczny proces wydań i pakietów (GitHub Actions).
- Instrukcja instalacji i plan rozwoju.
- Tłumaczenia README i dziennika zmian na 16 języków (`docs/i18n/`).

## [0.0.1] – 2026-12-13

### Dodano
- Pierwszy commit: repozytorium z plikiem README.
