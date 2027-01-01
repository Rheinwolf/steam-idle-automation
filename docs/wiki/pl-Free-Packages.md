# Free Packages 🎁

Steam regularnie rozdaje gry, DLC i narzędzia za darmo („darmowe licencje”). Program je znajduje i dodaje do twojego konta – jak kolekcjoner, który chodzi po sklepie i zbiera każdą darmową próbkę.

## Logowanie

Odbieranie wymaga logowania do sklepu Steam (ciasteczka `sessionid` + `steamLoginSecure`).

1. Zakładka 🎁 → **🌐 Logowanie Steam**. Otworzy się małe okno przeglądarki (Edge/Chrome/Brave).
2. Zaloguj się normalnie (ze Steam Guard). Okno zamknie się samo.
3. Pliki cookie są zapisywane w `config.json`, zaszyfrowane AES-256-GCM w każdym systemie (od 1.3.6; wcześniej Windows trzymał je w Menedżerze poświadczeń), nigdy jawnym tekstem. *Zapamiętaj mnie* odnawia je co 24 godziny w tle.
4. **Od 1.2.7** logowanie przetrwa też aktualizacje i ponowne uruchomienia: gdy program startuje bez ciasteczek, odczytuje je w tle z mini-przeglądarki (która trzyma własne logowanie Steam). Zamknięcie okna liczy się jako *anulowanie*.
5. **Odnawiane na czas:** do trzech godzin przed wygaśnięciem logowania do Steam program pobiera w tle nowe, bez przerywania Free Packages. W tym celu zaznacz raz *Zapamiętaj mnie* przy logowaniu. Małe okno przeglądarki jest teraz poprawnie zamykane, więc logowanie naprawdę zostaje zachowane. **Czeka tylko Free Packages:** jeśli mimo to musisz zalogować się ponownie, czas gry i osiągnięcia działają dalej. Po zalogowaniu Free Packages kontynuuje od tego samego pakietu. Żaden komunikat nie zatrzymuje już całego programu. (2.0.0)

## Wyszukiwanie i filtry

- Rodzaje: gry, dema (domyślnie wyłączone), DLC, oprogramowanie, ścieżki dźwiękowe, mody.
- Tylko z osiągnięciami (włączone), tylko z kartami, fraza wyszukiwania.
- **Tylko rozdawnictwa** (`free_only_promos`): tylko czasowe oferty -100 %, bez free-to-play.
- **Tylko lista życzeń**, pomijaj ignorowane, pomijaj posiadane.
- Wklej listę SubID z **SteamDB**.

### Filtr dokładny dla Free Packages (1.5.1)

- **Filtrowanie według ocen, tagów i języka:** Free Packages można zawęzić według minimalnej oceny (udział pozytywnych recenzji, minimalna liczba recenzji), tagów chcianych i niechcianych oraz języków, w razie potrzeby tylko z pełnym dubbingiem. W DLC i demach bez własnych recenzji liczy się ocena gry podstawowej. Nic nie przepada: poluzuj filtr, a tytuły wrócą od razu.
- **Playtesty są osobnym rodzajem:** domyślnie wyłączonym. Do otwartych playtestów program dołącza od razu, o dostęp do zamkniętych prosi tylko za twoją zgodą. Nie wliczają się do limitu aktywacji Steam.
- **Odbieranie pauzuje, gdy grasz:** gdy działa gra, której program nie uruchomił, odbieranie czeka i rusza dalej po jej zamknięciu, w razie potrzeby dopiero po kilku dodatkowych minutach. Domyślnie włączone.
- **Po aktualizacji:** katalog jednorazowo pyta Steam o języki wszystkich tytułów (około 25 minut w tle). Wszystkie opcje są w `config.json` (`free_*`).

### Nowe darmowe pakiety na żywo ze Steam (1.8.4)

- **Minuty zamiast następnego wyszukiwania:** Steam prowadzi publiczną listę wszystkiego, co zmienia się w sklepie. Program czyta ją teraz co pięć minut, a nowy darmowy pakiet trafia na początek kolejki w Free Packages, przed tysiące już czekających. Dotąd pojawiał się dopiero po ponownym przeszukaniu całej listy.
- **Bez logowania:** lista jest czytana anonimowo, bez Twojego konta, nazwy i hasła. Tylko odbieranie wymaga logowania do Steam, tak jak dotąd.
- **Darmowe, ale jeszcze przed premierą:** takie pakiety są zapamiętywane i dodawane, gdy tylko się ukażą. To, co wydarzyło się przy zamkniętym programie, jest nadrabiane przy następnym uruchomieniu.
- **Katalog Steam też pozostaje świeży:** ta sama lista wymienia każdą grę, DLC i demo, które właśnie się zmieniły. Gdy katalog Steam jest włączony, program sprawdza je w sklepie i zapisuje odpowiedzi prosto do pamięci podręcznej: cenę, zniżkę, datę premiery, recenzje, nowe tytuły. Zwykła aktualizacja katalogu działa dalej dla tego, czego lista Steam już nie obejmuje.
- **Ty decydujesz:** dziewięć opcji w nowym polu *Na żywo ze Steam* w Free Packages: jak często, co trafia na początek, o czym powiadamiać, czy odbierać znaleziska od razu, nawet gdy Free Packages nie działa (domyślnie wyłączone), i jak długo wszystko pamiętać.

### Każda gra przynosi swoje darmowe DLC (2.4.6)

- **Najpierw gra, zaraz za nią DLC:** przy każdej dodanej grze program pyta Steam, które z jej DLC są darmowe, i ustawia je jako następne. Gra podstawowa już wtedy jest, więc „wymaga gry podstawowej” im się nie zdarza.
- **Gry, które już masz:** są przeglądane w tle i ponownie po 14 dniach. Znaleziska są na liście z liczbą osiągnięć. To, co kosztuje, odpada.
- **Darmowe, ale tylko przez Steam:** niektóre darmowe DLC nie mają pakietu w sieci i może je dodać tylko sam Steam. Zostają wśród pominiętych, prawy przycisk otwiera je w Steam, a na życzenie program robi to sam.
- **Ty decydujesz:** dziewięć opcji w nowym polu *Darmowe DLC do twoich gier*: które gry, co idzie na początek, co dodawać bez startu, powiadomienia i jak często sprawdzać ponownie.

### „19 jeszcze niewczytanych”, choć wszystko już było (2.4.7)

- **Poprawne liczenie:** Pakiety ze strumienia na żywo i darmowe DLC były na liście, ale nie w liczbie *wczytanych*. Strona domagała się więc pakietów, których żadne kliknięcie nie mogło wczytać. Teraz liczy się wszystko, co jest na liście, a czegoś brakuje tylko wtedy, gdy wyszukiwanie naprawdę się nie skończyło.
- ***Wczytaj WSZYSTKO* odpowiada:** Podczas dodawania pakietów lub czekania na Steam kliknięcie nie pokazywało niczego. Teraz krótki komunikat podaje wynik.

### Okno stało w miejscu, choć pracowało tylko tło (2.5.3)

- **Free Packages:** Strona wciąż od nowa czytała długą listę pakietów Steam w samym oknie. Teraz dzieje się to w tle i tylko wtedy, gdy Steam zmienił listę.
- **Ekwipunek i statystyki:** Ceny po opłatach są liczone raz na cenę zamiast raz na wiersz. Statystyki są liczone obok okna.
- **Żadna gra nie ginie przy aktualizacji:** Jeśli Windows lub program czyszczący opróżnił folder tymczasowy, pojedynczych gier nie dało się przekazać nowej wersji. Teraz folder jest po prostu tworzony ponownie.
- **Dziennik wskazuje winnego:** Jeśli okno nie odpowiada dłużej niż 1,5 sekundy, dziennik zapisuje też, która inna część programu była zajęta.

## Sprawdzenia przed odebraniem (0.6.2)

Program pyta Steam, co już posiadasz, co jest na liście życzeń i ignorowanych, i pomija pakiety, które Steam i tak by odrzucił (DLC bez gry podstawowej, brak strony w sklepie). Oszczędza czas i aktywacje.

**DLC, ścieżki dźwiękowe i mody (0.9.2):** gra podstawowa pochodzi z danych sklepu Steam lub, dla modów społeczności, ze strony sklepu. Steam odrzuca taki pakiet bez gry podstawowej pustym HTTP 500; program sprawdza wtedy sklep, trwale pomija pakiet (*needs the base game …*) i nie traktuje tego jako oznaki cooldownu.

**Z katalogu** (1.2.0): przy włączonym *Zapisuj w cache cały katalog Steam* gra podstawowa i test płatna/darmowa pochodzą najpierw z katalogu, a darmowe aplikacje z katalogu, których jeszcze nie masz (0 € z pakietem, free to play), trafiają na listę.

**Free Packages: darmowe gry podstawowe, płatne gry, przycisk Ponów (0.9.3):**

- **Najpierw darmowa gra podstawowa:** gdy DLC wymaga gry podstawowej, która sama jest darmowa (free-to-play lub rozdawana za -100 %), program najpierw dodaje grę podstawową, a potem DLC, zamiast pomijać DLC na zawsze. Niektóre gry free-to-play (np. *Simutrans*) da się dodać tylko w kliencie Steam – wtedy DLC to pokazuje, a prawy klik › *Dodaj grę podstawową w Steam (klient)* otwiera okno instalacji Steam (wystarczy je zamknąć, gra zostaje w bibliotece).
- **Pominięte wracają same:** DLC czekające na grę podstawową wracają do *Otwartych*, gdy tylko masz grę podstawową.
- **Płatne gry nie są już próbowane:** wyszukiwanie „darmowe” w Steam pokazuje też gry w darmowy weekend lub wersji próbnej (np. *Battlefield 6* za 17,49 €). Teraz są pomijane jako *Kosztuje* zanim program w ogóle szuka licencji.
- **Naprawiony przycisk Ponów:** *Ponów pominięte ▾* otwiera menu: wszystkie pominięte pakiety (oprócz już posiadanych i pominiętych ręcznie) albo jeden rodzaj, każdy z liczbą. Wcześniej przywracał tylko „odrzucone”, więc wyglądało, że nic nie robi. „Kosztuje” jest sprawdzane ponownie po tygodniu.

**Ponów chronione osiągnięcia, prawdziwe przeładowanie Free Packages, zaznaczenie (0.9.4):**

- **🔄 Przeładuj naprawdę zaczyna od zera:** krótkie okno pyta, co usunąć: pamięć wyszukiwania (lista, suma, liczba osiągnięć), pamięć szczegółów aplikacji (ceny, gry podstawowe), automatycznie pominięte (płatne, brak gry podstawowej, brak darmowego pakietu …) i, jeśli chcesz, pominięte przez ciebie. Wybór jest zapamiętywany. Już dodane tytuły zawsze zostają. Liczniki zaczynają od 0 i rosną ponownie, gdy przeszukiwany jest cały Sklep. *⚡ Wczytaj WSZYSTKO* natomiast zachowuje wszystko i tylko kontynuuje tam, gdzie skończyło się ostatnie wyszukiwanie.
- **Zaznaczenie znika:** kliknięcie gdziekolwiek poza listą (nad nią, na przycisk, w inną listę) lub w puste miejsce listy usuwa teraz zaznaczony wiersz. Wybór pozycji z menu prawego przycisku go zachowuje.

**Liczniki podczas wyszukiwania, okna na właściwym monitorze (0.9.7):**

- **Liczniki podczas wyszukiwania:** *Wczytane / Razem* pokazuje łączną liczbę ze Steam z *~*, dopóki nie wczytają się wszystkie strony (Steam ją tylko szacuje), a *otwarte* liczy tylko już wczytane tytuły – tę samą liczbę co karta *Otwarte*, np. *10 530 otwartych · ~13 104 jeszcze niewczytanych*. Wcześniej niewczytane tytuły liczyły się jako otwarte (23 634 zamiast 10 530). Wiersz postępu brzmi *Wczytane: 11 600 / ~24 704*.
- **Okna otwierają się na właściwym monitorze:** dodatkowe okna (okno Przeładuj, historia, porządkowanie licencji …) i komunikaty otwierają się na środku okna programu, na tym samym monitorze. Wcześniej Windows umieszczał je w lewym górnym rogu głównego monitora – gdy program działał na pełnym ekranie na drugim monitorze, wyglądało to jak awaria.

**Jasny powód zamiast „brak darmowego SubID” (0.9.8):**

- **Jasne powody zamiast „brak darmowego SubID”:** gdy strona sklepu nie oferuje niczego do dodania, lista mówi teraz dlaczego: *kosztuje (17,49€, -75%)* dla gier tylko przecenionych lub z darmowym weekendem, *Wczesny dostęp bez opcji zakupu – nie jest już sprzedawany nowym graczom*, *wycofany ze sprzedaży*, *jeszcze nie wydany (wkrótce)*, *free-to-play tylko przez klienta Steam* albo *brak opcji zakupu na stronie – usunięty lub niesprzedawany w twoim regionie*. Płatne tytuły trafiają do grupy *kosztuje* i są sprawdzane ponownie po tygodniu.
- Wcześniej pominięte wpisy zachowują stary tekst, dopóki nie użyjesz *Ponów pominięte*.

**Wczesny dostęp, zamknięte playtesty, o limicie decyduje Steam (1.0.0):**

- **Wczesny dostęp jest rozpoznawany:** 0.9.8 wciąż pisała „brak darmowego SubID” przy Idle Medieval Tavern. Powód: każda strona sklepu Steam zawiera regułę stylu wspominającą okno zakupu, nawet gdy strona żadnego nie ma, a sprawdzanie brało ją za okno zakupu. Teraz liczy się tylko prawdziwe okno zakupu, więc lista pokazuje *Wczesny dostęp bez opcji zakupu – nie jest już sprzedawany nowym graczom*. Gdy `/api/appdetails` nic nie wie o aplikacji (gry wycofane ze sklepu), czytana jest też sama strona sklepu zamiast „brak strony sklepu dla twojego konta”.
- **Zamknięte playtesty:** Gridiron, NightSpawn i podobne strony oferują tylko *Poproś o dostęp* – lista pokazuje teraz *zamknięty playtest – tylko przez „Poproś o dostęp” na stronie sklepu*.
- **O limicie decyduje Steam, nie nasz licznik:** własny licznik (ok. 30 na 90 minut) tylko szacuje limit Steam; ręczne dodawanie i druga aplikacja mogą go wyprzedzić (pokazywał 32/30, choć ręczne dodawanie wciąż działało). Gdy mówi „pełny”, następna paczka i tak jest próbowana: jeśli Steam ją przyjmie, od tej chwili decyduje Steam, aż sam zgłosi limit – dopiero wtedy zaczyna się cooldown.

**Kolejność dodawania = kolejność listy (1.0.3):**

- **Najpierw to, co widać na górze:** przy *wyszukiwaniu w sklepie: najnowsze* i liście posortowanej według osiągnięć aplikacja brała najnowsze tytuły (często bez znanej liczby osiągnięć, czyli daleko w dole), a góra listy stała w miejscu. Teraz bierze pakiety dokładnie w kolejności listy: pierwszy tytuł jest sprawdzany, dodawany i znika z *Otwarte*, a następny przesuwa się w górę.

**Strona logowania mimo logowania = limit aktywacji (1.0.5):**

- **Koniec z fałszywym „sesja wygasła”:** po około 30 pakietach w kilka minut Steam odsyłał kolejne na swoją stronę logowania, choć logowanie było w porządku (sprawdzenie za każdym razem mówiło *zalogowany*). Aplikacja uznawała to za wygasłą sesję, odnawiała ją raz za razem i w końcu prosiła o nowe ciasteczka. Teraz sprawdza logowanie: zalogowany, a mimo to odesłany na stronę logowania = limit aktywacji Steam, więc rusza zwykłe odliczanie, a sesja zostaje nietknięta.

## Limit Steam

Steam pozwala na około **30 aktywacji na 90 minut** (okno przesuwne). Program sam je liczy (`free_window_limit` / `free_window_minutes`, do ustawienia) i czeka w przerwie (domyślnie 91 minut), zamiast zasypywać Steam.

## Wyjaśnione błędy

Każda odpowiedź Steam (wszystkie 84 kody wyniku zakupu) jest pokazana prostymi słowami, w grupach (limit, już posiadane, blokada regionalna, …). **HTTP 403 przy ważnym logowaniu** = pakiet zablokowany, zostaje pominięty. Gdy pakiet zostanie odrzucony, decydują losowe inne (`free_random_checks`, domyślnie 2): jeśli jeden przejdzie, odrzucony jest pomijany, a jeśli nie, program robi przerwę. Prawy klik › *Pomiń* / *Spróbuj ponownie* ręcznie.

**Brak internetu (0.8.9):** jeśli Steam jest całkowicie nieosiągalny, nie liczy się to jako odmowa. Program pokazuje *Brak internetu*, czeka na powrót połączenia i ponawia ten sam pakiet. Awaria nigdy więc nie wywołuje przerwy ani automatycznego pominięcia.

## Tylko dodawanie pakietów (od 1.0.5)

*Start* tylko dodaje pakiety. Przy włączonej pętli ciągłej (`pipeline_loop`) kolejne pakiety są pobierane automatycznie po odczekaniu. Osiągnięcia i Czas gry uruchamiasz osobno w ich własnych kartach; dawny automatyczny łańcuch (odświeżenie biblioteki → osiągnięcia → czas gry) usunięto w 1.0.5.

## Strażnik (0.6.9)

Co N godzin sprawdza nowe rozdawnictwa (`free_watch_hours`, 0 = wył.) i je odbiera (albo tylko zgłasza).

## Porządkowanie darmowych licencji (0.7.0)

Pokazuje darmowe licencje konta z rodzajem (gra, demo, DLC, oprogramowanie) i osiągnięciami. Usuń, czego nie chcesz (np. wszystkie dema). **Gry z osiągnięciami są domyślnie chronione.**

**Dlaczego Free Packages nagle pokazywało ~29 000 pozycji zamiast ~24 700?** Do 1.4.4 pełny katalog Steam dodawał około 4600 zapowiedzianych, ale niewydanych (*Wkrótce*) gier, które Steam nazywa darmowymi. Dem nie było. Od 1.4.5 zostają w pamięci podręcznej i pojawiają się dopiero po wydaniu.

## Darmowe gry w innych sklepach (2.6.4)

Sprawdza, co rozdają Epic, GOG i Prime Gaming, i daje ci znać. Nie trzeba logować się w tych sklepach i nic nie jest odbierane za ciebie: przycisk otwiera stronę sklepu, reszta należy do ciebie. Prime wymaga płatnego członkostwa Amazon Prime, a Amazon nie podaje daty końca.

- **Jedna lista dla trzech sklepów:** *Darmowe pakiety → Epic, GOG, Prime* pokazuje, co teraz rozdają Epic, GOG i Prime Gaming, do kiedy, i co zapowiedziano. Jedno kliknięcie otwiera stronę sklepu.
- **Daje znać na czas:** nowe darmowe gry są zgłaszane na komputerze, na telefonie, a jeśli chcesz, także na Discordzie i podobnych. W „Zaawansowane” można dodać przypomnienie przed końcem i zapowiedziane gry. To, co odhaczysz, nie wróci w żadnej wiadomości.
- **Bez logowania i bez odbierania:** aplikacja czyta tylko publiczne strony. Grę odbierasz samodzielnie; to kumpel, który krzyczy „darmowa pizza!”, ale nie przyniesie jej do domu.
- **Uczciwie o Prime:** Amazon podaje tylko dzień rozpoczęcia, nigdy końca, dlatego na liście widnieje „koniec nie podany”. Gry Prime wymagają płatnego członkostwa Amazon Prime.
