# Dodatkowe narzędzia

Poza idlowaniem program ma małą skrzynkę narzędzi, głównie w **⚙ Ustawieniach** lub w zakładce **🎁 Free Packages**.

## 🃏 Karty kolekcjonerskie (0.7.1)
Idluje gry, z których wciąż wypadają karty, i co 20 minut sprawdza stronę odznak (`cards_check_minutes`). Domyślnie 4 gry naraz (`cards_parallel`). Wymaga logowania Free Packages.

1.6.1: **Zdobywanie kart w twojej kolejności:** siedem kolejności (najmniej kart do zdobycia, najmniej grane, losowo …) i opcjonalna rozgrzewka, w której najpierw wiele gier działa obok siebie, aż ich karty mogą wypaść.

### Wszystkie pozostałe karty za jednym zamachem, z powiadomieniem o każdej nowej (3.0.4)

- **Jedna po drugiej:** przycisk „Karty kolekcjonerskie” obok listy czasu gry przechodzi przez wszystkie gry, które mają jeszcze karty. Gry poniżej 3 godzin najpierw rozgrzewają się razem, potem każda działa sama aż do ostatniej karty, zostaje zamknięta i rusza następna. Przy kilku grach naraz Steam prawie nie daje kart.
- **Widzisz, kiedy karta dotarła:** każda gra pokazuje, ilu kart brakuje i kiedy mniej więcej przyjdzie następna. Lista zapamiętuje, co dotarło, z nazwą i godziną, a telefon dostaje powiadomienie: przy każdej karcie, przy każdej ukończonej grze, tylko na końcu albo nigdy. Aplikacja w telefonie ma na to stronę, która też uruchamia i zatrzymuje.
- **Czas gry i osiągnięcia w tym czasie czekają**, a potem same ruszają dalej, więc nie zbierają wtedy godzin. Jeśli tego nie chcesz, wyłącz „Wstrzymaj w tym czasie Czas gry i Osiągnięcia”; karty przychodzą wtedy wolniej.
- **Twoje własne liczby zostają:** jeśli liczba gier lub rozgrzewka były już zmienione, wybrane jest „Własne ustawienia”. Wszyscy inni dostają „Za jednym zamachem (zalecane)” zamiast czterech gier naraz.

### Strażnik kart (3.3.1)

- Nowa gra często ma karty kolekcjonerskie i nikt ich nie zbiera, dopóki ktoś nie naciśnie startu. Strażnik co kilka godzin czyta twoją stronę odznak i sam zaczyna zbierać. Potrzebne jest logowanie webowe (sessionid i steamLoginSecure). Po ręcznym zatrzymaniu te gry mają spokój, aż przybędzie kart.
- **Wyłączony, dopóki go nie chcesz:** wybierasz, jak często sprawdza, czy zbiera, czy tylko powiadamia, czy liczą się wszystkie karty, czy tylko nowe, ile musi ich być i czy trwające nabijanie czasu ma pierwszeństwo.
- Karty często wymagają ponad dwóch godzin gry, a to kończy prawo do zwrotu. Przy włączonej ochronie zwrotów strażnik czeka; ręczny start zawsze bierze wszystkie gry.
- **Także na Androidzie i iPhonie:** strona kart pokazuje, kiedy PC ostatnio sprawdzał, kiedy zrobi to znowu i na co czeka. Są tam też wszystkie ustawienia.

## 🛒 Ekwipunek i rynek (1.6.1)
- **Ekwipunek i rynek** (obok kart kolekcjonerskich): wszystkie twoje przedmioty Steam z najtańszą ofertą, kwotą po opłatach Steam, wartością w klejnotach i podpowiedzią, czy bardziej opłaca się sprzedaż, czy klejnoty. Przy odznakach widać, których kart brakuje i ile kosztują. Twoje oferty są porównywane z najtańszą.
- **Brakujące karty u bota wymiany:** lista odznak pokazuje, które brakujące karty ma na stanie bot SteamCardExchange. Po otwarciu zestawu przy każdej brakującej karcie widać stan i cenę w kredytach. To tylko podgląd z odnośnikiem, program nigdy nie wysyła oferty wymiany. jedno zapytanie obejmuje wszystkie gry i jest ważne 6 godzin. Wykonuje się tylko na twoje życzenie, bez logowania i bez danych konta. Filtr, limity i automatyczne sprawdzanie można ustawić (`market_trade_*`). (1.9.1)
- **Sprzedaż tylko po twoim „tak”:** jest wyłączona, dopóki na nią nie pozwolisz. Potem widzisz dokładną listę z cenami i ją potwierdzasz, a Steam pyta jeszcze raz we własnej aplikacji na telefon. Zostaje jeden egzemplarz każdego przedmiotu i wszystkie karty foliowane, drogie przedmioty są wystawiane tylko pojedynczo, jest dzienny limit, a sprzedaż bez odpowiedzi nigdy nie jest powtarzana.
- **Do ustawienia:** reguła ceny, najniższa cena, przerwy, limity i więcej (`market_*`, `cards_order`, `cards_warmup_*` w `config.json`). Sprawdzone na przykładowych danych, jeszcze nie przy prawdziwej sprzedaży na Steam.

### Więcej dla kart i rynku (1.8.9)
- **Najwyższe zlecenie kupna:** ekwipunek pokazuje, ile ktoś zapłaciłby za przedmiot od razu. *Sprzedaj zleceniom kupna* sprzedaje natychmiast po tej cenie, ale tylko od ustawionej przez ciebie części najtańszej oferty (domyślnie 70 %).
- **Nowe ceny twoich ofert:** program wylicza nowe ceny według twojej reguły i pokazuje starą i nową obok siebie. Zmienia się tylko to, co potwierdzisz. Ustawiasz, o ile cena może spaść oraz od jakiego wieku i jakiej różnicy jest zmieniana.
- **Zestawy kart:** nowa karta pokazuje, dla których gier możesz tworzyć zestawy, ile klejnotów kosztują i czy to się opłaca. Tworzysz i otwierasz je od razu tam, po podglądzie i twoim „tak”. Ponieważ żadnej z tych czynności nie da się cofnąć, są wyłączone, dopóki na nie nie pozwolisz.
- **Sprawdzone tylko na przykładowych danych:** niczego z tego nie wypróbowano jeszcze na prawdziwym koncie Steam. Zacznij od taniego przedmiotu.
- **„Nie zalogowano”, choć jesteś zalogowany:** Steam wydaje osobne logowanie dla stron społeczności. Program pobiera je teraz sam przez swoje okno logowania; wcześniej wysyłał logowanie sklepu, które Steam tam odrzuca. Zdobywanie kart i liczenie przedmiotów z wyprzedaży w pomocniku wydarzeń miały tę samą przyczynę. Jeśli program nie ma jeszcze zapisanego okna logowania, zaloguj się jeszcze raz.

### Ekwipunek ma własną stronę (1.9.3)
- **Wszystko na jednej liście:** nowa strona *Ekwipunek* w głównym oknie pokazuje razem wszystkie twoje ekwipunki Steam: karty, tła, emotikony, pakiety kart i przedmioty z gier. Z wartością po opłatach Steam, jako lista albo zsumowane według gier, z filtrami gry, rodzaju, stanu i ceny.
- **Wyprzedaj wszystko:** *Sprzedaj wszystko, co widać* wystawia to, co zostawi filtr. Najpierw widzisz każdy przedmiot, liczbę sztuk i kwotę po opłatach; bez twojej zgody nic się nie sprzeda. Zależnie od konta Steam chce potem potwierdzenia każdej oferty w aplikacji na telefon. Program o tym mówi, ale nie może zrobić tego za ciebie.
- **Ulubione zostają:** *Chroń / zdejmij ochronę* chroni przedmiot przed sprzedażą, zamianą w klejnoty i otwarciem. *Nigdy nie sprzedawaj przedmiotów z tej gry* pomija całą grę. Rzeczy droższe niż ustawiony przez ciebie próg (domyślnie 2) są wystawiane tylko pojedynczo.
- **Własne zasady:** najniższą cenę, liczbę zostawianych sztuk, rodzaje, limity dzienne, przerwy, kolumny i podwójne kliknięcie ustawiasz wprost na stronie. Okno rynku zachowuje własne, ostrożniejsze zasady. Listę można zapisać jako plik CSV.
- **Sprawdzone tylko na przykładowych danych:** niczego z tego nie wypróbowano jeszcze na prawdziwym koncie Steam. Zacznij od taniego przedmiotu.

### Historia cen całego rynku (2.4.4)
- **„Historia cen całego rynku” (domyślnie wyłączone):** wczytuje, ile kosztował każdy z około 460 000 przedmiotów, odkąd istnieje: najpierw twoje, powoli i bez twojego logowania. Trwa to mniej więcej sześć do siedmiu tygodni działania i zajmuje około pół gigabajta; program oblicza jedno i drugie przed startem. Idzie dalej po każdym ponownym uruchomieniu, można to wstrzymać i czeka, gdy wczytuje się ekwipunek albo lista rynku. Zakres, kolejność, okres, tempo i rozmiar da się ustawić.
- **„Jak często aktualizować”:** twoje przedmioty (codziennie) i cały rynek (co 7 dni, wcześniej 30) mają teraz osobne odstępy, od codziennie do raz w roku albo tylko ręcznie. Zanim cały rynek będzie wczytywany codziennie, program ostrzega liczbami: około 14 GB pobierania miesięcznie.
- **Wczytane raz, uzupełniane za darmo:** potem każda aktualizacja listy rynku dopisuje nową cenę. Widok rynku ma kolumnę 30 dni, a wykres otwiera się bez ponownego pytania Steam.

### Wymiana zdublowanych kart ze znajomymi (2.6.5)
- **„Wymiana kart” w ekwipunku:** program porównuje twoje zdublowane karty z publicznymi ekwipunkami znajomych i pokazuje wymiany jeden za jeden, zawsze ta sama gra i ten sam rodzaj. Inne osoby dodasz ich linkiem wymiany.
- **Tylko patrzy:** program nigdy nie wysyła, nie przyjmuje ani nie potwierdza oferty. Pokazuje dokładną listę i otwiera stronę wymiany Steam w przeglądarce; ofertę składasz, wysyłasz i potwierdzasz samodzielnie. Wiadomość na czat jest gotowa do skopiowania.
- **„Wymiana kart” w ustawieniach:** co każdy może dostać, ile sztuk zostaje, karty foliowane, ukończone odznaki, limit ceny, pomijane gry i przerwa między ekwipunkami. W wąskim oknie ekwipunek pokazuje teraz listę zamiast uciętych kart.

### Lista obserwowanych z alarmem cenowym dla rynku Steam (2.6.1)
- **„Obserwowane” w ekwipunku:** dodawaj przedmioty prawym przyciskiem, z ekwipunku lub całego rynku, albo linkiem strony rynku. Dla każdego wybierasz najniższą i najwyższą wymarzoną cenę, zmianę w procentach, okres i własny odstęp.
- **Tylko informuje:** alarm nigdy niczego nie kupuje ani nie sprzedaje i pyta Steam bez twojego logowania. Odzywa się raz, jest gotowy ponownie, gdy cena się cofnie, i trafia na PC oraz telefon. W czasie ciszy czeka na jej koniec.
- **„Alarm cenowy” w ustawieniach:** jak często sprawdza, która cena się liczy, ile sprawdzeń z rzędu potrzeba, przypomnienia, cisza i przerwa między pytaniami. Gdy dla Steam to za dużo, sam zwalnia.

### Ekwipunek pamięta wszystko (2.3.8)
- **Zawartość i ceny zostają:** strona Ekwipunek otwiera się od razu z ostatnim znanym stanem, także bez internetu i bez logowania. Stare ceny szarzeją, zamiast znikać. Nic nie jest sprzedawane według starej ceny; najpierw program pyta Steam ponownie.
- **„Historia cen”:** kliknięcie prawym przyciskiem na przedmiot pokazuje wykres z liczbą sprzedanych sztuk; jest też kolumna z trendem 30 dni i eksport do CSV. „Wartość w czasie” pokazuje, ile twój ekwipunek był wart dzień po dniu.
- **„Cały rynek” (domyślnie wyłączone):** zapisuje około 460 000 przedmiotów z ceną i ofertami w pamięci podręcznej i pozwala je przeszukiwać. Pyta powoli i bez twojego logowania, pamięta miejsce i można to wstrzymać. Wszystkie limity da się ustawić.

### Dziennik ekwipunku (2.4.0)
- **Każdy przedmiot ma historię (domyślnie wyłączona):** po włączeniu każde wczytanie ekwipunku zapisuje z datą i godziną, co jest nowe, co zniknęło, czego jest więcej lub mniej oraz co podrożało lub staniało. Jeśli Steam nie wyda ekwipunku jakiejś gry, nie liczy się on jako zniknięty. Wcześniejszego czasu nie da się odtworzyć.
- **„Historia”:** nowy widok pokazuje wszystkie zmiany; „Co było danego dnia” pokazuje, co było dowolnego dnia i ile było wtedy warte. Kliknięcie przedmiotu prawym przyciskiem i „Liczba i cena w czasie” pokazuje wykres, listę i eksport do CSV.
- **Sam wybierasz, jak długo:** 3, 7, 14 lub 30 dni, 3 lub 6 miesięcy, 1 rok, wszystko albo własna liczba dni; dla wszystkich przedmiotów albo dla jednego. Przy krótszym czasie program pyta, zanim usunie starsze wpisy. Ekwipunek może być czytany samoczynnie co 24 godziny, żeby nie brakowało żadnego dnia.
- **Wykresy** cen i wartości mają teraz także 3, 7 i 14 dni oraz 6 miesięcy.

### Sprzedaż całego ekwipunku we własnym tempie (3.2.5)

- **Ty ustalasz tempo:** przed sprzedażą podgląd pyta, jak często wystawiać przedmiot: co 5, 10, 15, 30 lub 60 sekund albo dowolną liczbę od 2 sekund do 1 godziny (domyślnie 10). Od razu widać, ile to potrwa i kiedy się skończy.
- **Żeby Steam Guard nadążał:** w razie potrzeby dłuższa przerwa po określonej liczbie przedmiotów, czekanie, gdy zbyt wiele ofert jest niepotwierdzonych, i wybór kolejności (jak na liście, najdroższe lub najtańsze najpierw, gra po grze). Potwierdzasz nadal ty, w aplikacji Steam.
- **Pauza w każdej chwili:** pasek pokazuje, co już wystawiono, kiedy pójdzie następny przedmiot i ile to jeszcze potrwa. W trakcie możesz wstrzymać, wznowić, zatrzymać lub zmienić tempo. To, co już wystawiono, pozostaje wystawione.
- **Android i iPhone:** gdy komputer sprzedaje, strona główna pokazuje to samo z pauzą, zatrzymaniem i tempem. Telefon nigdy nie zaczyna sprzedaży ani jej nie potwierdza.

## 🧩 Kup brakujące karty (3.2.7)
Oblicza, ilu sztuk każdej karty brakuje ci do wybranego poziomu odznaki, i otwiera stronę Steam z właściwymi liczbami. Przycisk na niej naciskasz samodzielnie; program nigdy niczego nie kupuje.

- **Właściwa liczba każdej karty:** odznaka 5. poziomu wymaga pięciu sztuk każdej karty. Mając 5 z 10 kart, potrzebujesz po pięć brakujących i po cztery z tych, które już masz. Duplikaty i poziomy, które odznaka już ma, są odejmowane.
- **Jeden zestaw albo wiele naraz:** wybierz zestawy ręcznie lub skorzystaj z propozycji, na przykład tylko zestawy zaczęte, tylko gry od określonej liczby godzin, tylko tyle zestawów albo tylko do ustalonego budżetu. Zestawy z jedną bardzo drogą kartą można pominąć.
- W Steam sprawdź ceny i naciśnij tam przycisk. Steam składa zlecenia kupna i potrzebuje wystarczających środków w portfelu Steam. Kupionych kart nie można przez tydzień sprzedać ani wymienić. Otwarte zlecenia kupna nie są tu wliczone.
- **Gdzie to jest:** przycisk „Kup brakujące karty” w ekwipunku, wśród darmowych narzędzi i w oknie *Ekwipunek, odznaki i rynek*. „Do koszyka w Steam” otwiera wypełnioną stronę Steam; jeśli wszystko nie mieści się na jednej, strony otwierają się po kolei.
- **Także na Androidzie i iPhonie:** „Kup brakujące karty” w statystykach i na stronie kart. Liczy komputer, a telefon otwiera stronę Steam w przeglądarce, w której trzeba być zalogowanym.
- **Wszystkich, nie tylko pierwszych dziesięciu:** komputer odczytuje teraz po kolei ceny wszystkich pasujących zestawów, niezależnie od tego, czy telefon jest otwarty. Pyta Steam wystarczająco wolno, więc długa lista trwa kilka godzin. Po ponownym uruchomieniu kontynuuje tam, gdzie przerwał. (3.9.8)
- **Stara cena pozostaje widoczna, z datą:** wcześniej znikała po sześciu godzinach i znów była „cena nieznana”. Koszyk nadal nigdy nie jest wypełniany według starych cen; komputer najpierw pyta Steam jeszcze raz. (3.9.8)
- **Widać, ile już zrobione:** komputer i telefon pokazują na przykład „120 z 507” i mówią, dlaczego jakiejś ceny jeszcze brakuje. (3.9.8)
- **Najpierw dokończyć to, co zaczęte:** lista pokazuje teraz tylko to, czego brakuje do następnej odznaki każdego zestawu, więc z 22 kart na zestaw robi się garść. Obliczenie do wybranego poziomu odznaki jest o jedno dotknięcie dalej. (4.0.1)
- **Sortowanie po twojemu:** najmniej brakujących kart, najtańsze, najczęściej grane albo według nazwy, teraz także w telefonie. (4.0.1)
- **Co to daje:** strona mówi, ilu odznak i mniej więcej ilu pieniędzy wymaga następny poziom Steam oraz ile XP dają razem wszystkie otwarte zestawy. Kompletne zestawy i karty, które mogą jeszcze wypaść za darmo, są liczone osobno. (4.0.1)

## 🏅 Twój poziom Steam i najtańsza droga w górę (3.3.5)

- **Gdzie jesteś:** okno „Poziom Steam” w karcie Free Packages pokazuje twój poziom, twoje XP i ile jeszcze brakuje. Mówi też, skąd pochodzą twoje XP i co daje wyższy poziom: więcej miejsca na liście znajomych, nową gablotkę co dziesięć poziomów i częstsze pakiety kart.
- **Najtańsza droga w górę:** wybierz następny poziom, następną pełną dziesiątkę albo własny poziom. Program wybiera odznaki, których brakujące karty kosztują najmniej, zaczyna od tych, które zrobisz za darmo z posiadanych kart, i podlicza cenę.
- **Twoje zasady:** limit ceny za jeden poziom odznaki i drugi za wszystko razem, do jakiego poziomu może dojść odznaka, z kartami foliowanymi albo bez. Gry, z których należą ci się jeszcze karty, są pomijane, chyba że chcesz je uwzględnić.
- **Nic nie kupuje się samo:** otwiera się strona Steam z brakującymi kartami, a przycisk naciskasz tam ty. Przed następnym zakupem ten zestaw jest czytany na nowo, żeby nic nie zostało kupione dwa razy.
- **Także na Androidzie i iPhonie:** strona „Poziom Steam” w bibliotece pokazuje poziom, cel i listę. Telefony, które mogą sterować komputerem, mogą kazać mu ponownie zapytać Steam i poszukać tańszych zestawów. Na komputerze wybierasz, które telefony to widzą.
- Potrzebny jest twój klucz Steam Web API i publiczny profil, a do drogi przez karty także logowanie na stronie Steam. Jeśli chcesz, program sprawdza regularnie i zgłasza każdy nowy poziom; domyślnie jest to wyłączone.
- **Koniec z pustą listą bez słowa (3.7.5):** jeśli na drodze do następnego poziomu nic nie ma, aplikacja na komputer i aplikacja na telefon mówią teraz dlaczego i co pomaga, na przykład dlatego, że twoje odznaki są ukończone albo gry wciąż dają darmowe karty. Jeśli Steam znów przebuduje stronę, też to powiedzą.

## 🩺 Kontrola Steam zauważa, gdy Steam coś zmieni (3.3.7)

- **Co robi:** Steam czasem przebudowuje swoje strony bez słowa i wtedy jakaś lista w tym programie zostaje pusta. Okno „Kontrola Steam” w karcie Free Packages zadaje Steam 26 pytań, które program zadaje też na co dzień, i przy każdym pokazuje, czy odpowiedź jest taka jak zwykle i co jej potrzebuje.
- **Mówi, w czym naprawdę leży problem:** czy Steam coś zmienił, wygasło twoje logowanie, klucz Web API nie jest przyjmowany, profil jest prywatny, czy Steam ma chwilową awarię? Każdy wiersz ma wyjaśnienie prostymi słowami i radę, co możesz zrobić.
- **Raport do skopiowania:** jeden przycisk kopiuje wynik jako tekst, żeby naprawa zaczęła się od razu we właściwym miejscu. Nie ma w nim klucza, nazwy konta ani niczego z twoich odpowiedzi.
- **Na życzenie samo:** program sprawdza regularnie i zgłasza, gdy Steam odpowiada inaczej, i jeszcze raz, gdy znów działa. Odzywa się dopiero, gdy drugie sprawdzenie znajdzie to samo; krótka czkawka przechodzi po cichu. Domyślnie jest to wyłączone.
- **Także na Androidzie i iPhonie:** strona „Kontrola Steam” w bibliotece pokazuje każdy wiersz, a na początku to, co wymaga uwagi. Telefony, które mogą sterować komputerem, mogą uruchomić sprawdzenie. Na komputerze wybierasz, które telefony to widzą.
- Tylko czyta: nic nie jest kupowane, sprzedawane ani zmieniane. Pytania, które wymagają klucza albo logowania, są pomijane, gdy ich brak, i każde można odznaczyć.

## 💖 Lista życzeń i alarm promocji (0.7.5)
*Lista życzeń …* w zakładce Free Packages: twoja lista z dzisiejszymi cenami, rabatami i końcem promocji. **Alarm promocji** sprawdza co N godzin (`wishlist_check_hours`) i zapisuje wiersz w dzienniku, gdy gra osiągnie twój minimalny rabat (`wishlist_min_discount`, domyślnie 50 %) lub limit ceny (`wishlist_max_price`). Każda cena jest zgłaszana raz.

### Ceny życzeń dla twojej listy życzeń (3.3.3)

- **Powiedz, ile może kosztować:** każda gra z listy życzeń może mieć własną cenę, minimalną zniżkę albo „tylko w najniższej cenie”. Gdy warunek jest spełniony, dowiadujesz się o tym. Pozostałe gry podlegają ogólnym regułom, a pojedyncze gry można wyciszyć.
- **Czy to naprawdę tanio?** Lista pokazuje najniższą cenę obok dzisiejszej. Z własnym darmowym kluczem IsThereAnyDeal jest to najniższa cena, jaka kiedykolwiek była na Steam; bez niego program korzysta z cen, które sam widział.
- **Raz i na czas:** wiadomość na PC, na telefonie i, jeśli chcesz, na Discordzie i podobnych, każda oferta tylko raz. Na życzenie przychodzi też przypomnienie kilka godzin przed końcem oferty. Dotąd była tylko linia w dzienniku. Program nigdy niczego nie kupuje.
- **Także na Androidzie i iPhonie:** strona „Lista życzeń i alarm promocji” w bibliotece pokazuje ceny, najniższe ceny i koniec ofert, z wyszukiwaniem i filtrami. Telefony, które mogą sterować PC, mogą tam ustawiać ceny życzeń. Na PC wybierasz, które telefony widzą listę, a telefon niczego nie zapisuje.

## 📅 Kalendarz premier (2.8.1)
Pokazuje, kiedy wychodzą gry z twojej listy życzeń Steam, i uprzedza cię o tym. Dla niektórych gier Steam podaje dokładny dzień, dla innych tylko miesiąc, kwartał lub rok; te stoją pod miesiącem, bo kalendarz nigdy nie wymyśla dnia. Logowanie nie jest potrzebne, ale lista musi być publiczna albo trzeba podać klucz Web API.

- **Lista życzeń jako kalendarz:** *Darmowe pakiety → Kalendarz premier* pokazuje każdą grę z obrazkiem w dniu premiery, miesiąc po miesiącu albo jako listę z odliczaniem. Jedno kliknięcie otwiera stronę sklepu.
- **Powiadamia na czas:** dostajesz wiadomość dzień wcześniej, po premierze gry, po ogłoszeniu daty i po jej przesunięciu. Na komputerze, w telefonie i, jeśli chcesz, na Discordzie i podobnych. Pojedyncze gry można wyciszyć.
- **Nigdy nie wymyśla dnia:** jeśli Steam podaje tylko miesiąc, kwartał lub rok, gra stoi pod miesiącem, a nie pod zmyśloną datą.
- **Na wynos:** wszystkie dokładne terminy można zapisać jako plik kalendarza dla Google Kalendarza, Outlooka lub telefonu. Logowanie nie jest potrzebne, ale lista musi być publiczna albo trzeba podać klucz Web API.

## 📰 Nowości o twoich grach (3.2.4)
Opisy łatek i nowości od twórców twoich gier, tak jak publikuje je Steam. Nie trzeba logowania ani klucza. Steam jest pytany gra po grze: często o to, w co grasz, rzadko o resztę.

- **Jedna lista dla wszystkich gier:** przycisk „Nowości o twoich grach” na stronie *Statystyki* pokazuje opisy łatek i ogłoszenia gier, które masz, od najnowszych. Tylko opisy łatek, tylko nieprzeczytane, tylko gry z gwiazdką albo z wyszukiwaniem. Tekst czytasz od razu w aplikacji, w swoim języku, jeśli twórcy go przetłumaczyli. Kliknięcie prawym przyciskiem na działającą grę otwiera jej własne nowości.
- **Daje znać, jeśli chcesz:** daj ulubionym grom gwiazdkę, a dostaniesz wiadomość, gdy pojawi się coś nowego: na PC, na telefonie i, jeśli chcesz, na Discordzie i podobnych. Kilka wpisów trafia do jednej wiadomości.
- **Oszczędnie dla Steam:** bez logowania i bez klucza. Aplikacja pyta o grę po grze, najwyżej 240 razy na godzinę: często o to, w co grasz, rzadko o resztę. Przy dużej bibliotece mija dzień lub dwa, zanim każda gra będzie sprawdzona raz. Można ustawić, jak często i o które gry.
- **Android i iPhone:** ta sama lista otwiera się na stronie *Biblioteka* w aplikacji, a każda strona gry prowadzi do jej własnych nowości. Co przeczytasz na jednym urządzeniu, jest przeczytane na wszystkich.

## 🔑 Aktywacja kluczy (0.7.4)
Wklej wiele kluczy Steam naraz; program aktywuje je po kolei, z poszanowaniem limitu Steam. Lista wyników (`keys_redeemed.json`) przechowuje klucze tylko **zamaskowane**.

## 💾 Zapisy gier (0.7.8)
Pokazuje każdą grę z zapisami Steam Cloud na tym komputerze. Zrób kopię wybranych lub wszystkich gier jako ZIP, trzymaj N najnowszych na grę (`savegame_keep`), przywróć dowolną kopię. Przed każdym przywróceniem bieżące pliki są najpierw kopiowane. Na inny komputer: skopiuj folder kopii, wybierz go tam i przywróć.

**Zapisy poza Steam Cloud (1.3.9):** z bazą Ludusavi (otwarty manifest, pobierany na żądanie, w pamięci podręcznej, aktualizowany co tydzień przez ETag) okno znajduje też zapisy w AppData, Dokumentach, folderze gry i rejestrze. Każde miejsce zapisywane jest przenośnie (`<winAppData>/…`). Opcje: gry, miejsca, inne systemy, Proton, rejestr, hamulce bezpieczeństwa – widok podstawowy plus „Zaawansowane”. Licencja: Ludusavi Manifest MIT, dane PCGamingWiki CC BY-NC-SA 3.0.

**Edytor zapisów (1.4.1):** *✏ Edytuj zapis…* otwiera pliki zapisów wybranej gry i zmienia pojedyncze wartości: JSON, INI/CFG, XML, plist, SQLite, PlayerPrefs Unity w rejestrze i zapisy gzip/zlib w ich formacie, resztę jako hex (szukanie liczb i tekstu, zmiana bajtów). Zapisywane są tylko zmienione wartości, reszta zostaje bajt w bajt. Przed każdym zapisem plik jest kopiowany do `savegames/editor/<AppID>/` (*Cofnij* go przywraca); jeśli gra w międzyczasie zmieniła plik, nic nie jest zapisywane. Najpierw zamknij grę. 22 opcje (`save_editor_*`).

**Nowa karta główna *💾 Zapisy gier* (1.4.7):** każda gra z biblioteki na jednej liście, obok zapisy znalezione na tym PC (foldery Steam Cloud i lokalizacje Ludusavi): źródło, pliki, rozmiar, ostatnia zmiana i dotychczasowe kopie. Szukaj po nazwie lub AppID, pokazuj wszystkie gry, tylko z zapisami albo tylko bez, i sortuj po nazwie, ostatniej zmianie, rozmiarze lub AppID – niezależnie od tego, co jest idlowane. *✏ Edytuj zapis…*, *💾 Zrób kopię teraz*, *📂 Otwórz folder* i *Pokaż lokalizacje* działają na wybranej grze; *📄 Otwórz dowolny plik…* otwiera zapis, którego wyszukiwanie nie znalazło. Wcześniej edytor był cztery kliknięcia w głąb: *Ustawienia → Dodatki → Zapisy gier*. *✏ Edytuj zapis…* od razu otwiera edytor tej gry, *🗂 Zapisy gier …* otwiera okno kopii z już zaznaczoną grą. szukaj automatycznie po otwarciu karty, pokazuj też zapisy gier spoza biblioteki, pokazuj kopie i co robi podwójne kliknięcie (edycja, lokalizacje, folder, kopia). Zapisywane w `config.json` (`savetab_*`).

**Zapisy gry zwykłym językiem, menu kodów i mody (1.5.7):**
- **Pieniądze zamiast krzaczków:** pieniądze, doświadczenie, ciastka czy orby są zwykłymi wartościami z szybkimi przyciskami (+1 000 000, ×10, Maks.) i gotowymi kodami, np. „napraw wszystko” albo „wszystkie umiejętności”. Pierwsze gry: Euro Truck Simulator 2, American Truck Simulator, Cookie Clicker, Geometry Dash, Buckshot Roulette, Farming Simulator 17.
- **🎮 Kody i czytelne zapisy:** ten nowy przycisk na karcie zapisów pokazuje też kody, polecenia konsoli i opcje uruchamiania samych gier (GTA IV, Skyrim, Fallout 4, Half-Life 2 …, razem 20 gier) i wstawia ukończony zapis (Tomb Raider 2013, Just Cause 2).
- **Mody z ich własnego repozytorium GitHub:** instalowane, aktualizowane i usuwane jednym kliknięciem, jako pierwszy Buckshot Mod Menu. Instalator rusza tylko wtedy, gdy jego suma kontrolna zgadza się z podaną przez GitHub.
- **Tylko offline:** gry sieciowe i gry z anti-cheatem pozostają zablokowane. Każdy zapis jest kopiowany przed zmianą i ponownie czytany po niej. Wartości z gier o ciężarówkach sprawdzono na prawdziwych zapisach, ale jeszcze nie w uruchomionej grze. Opcje: `cheats_*` w `config.json`, także własne opisy gier.

**Zapisy gier spoza Steam, bezpieczniejszy rejestr (2.5.5):**
- **Gry spoza Steam:** Karta zapisów znajduje teraz także zapisy gier, które dodano do Steam ręcznie, oraz gier w podanych folderach. Szuka ich w bazie Ludusavi (około 2700 gier, których nie ma na Steam, oraz te, które istnieją też gdzie indziej).
- **Własne gry:** Dla wszystkiego, czego nie zna żadna lista, wpisz nazwę i wskaż foldery lub pliki. Tworzenie kopii i przywracanie działa jak w każdej innej grze. Całe dyski i foldery takie jak Dokumenty są odrzucane.
- **Bezpieczne przywracanie rejestru:** Przed przywróceniem powstaje teraz także kopia obecnych kluczy rejestru, a pytanie wymienia te klucze. Zapisywane są tylko klucze, które baza przypisuje tej grze; cała reszta kopii jest pomijana. Jeśli część kopii jest uszkodzona, nic nie zostanie zmienione.
- **Koniec z uciętymi wartościami:** Gry na silniku Unity zapisują niektóre liczby w nietypowej postaci, którą kopie dotąd ucinały w połowie. Teraz zostają zachowane bajt po bajcie. Nowe opcje: także klucze dla wszystkich użytkowników, zachowanie nowszych wartości lub dokładne przywrócenie, limit rozmiaru. Zapisy w rejestrze gier działających przez Proton w Linuksie nie są jeszcze obsługiwane.

### Zapisy gier kopiują się same (3.3.4)

- **Grasz, kończysz, zapisane:** gdy kończysz grę, program kopiuje jej zapisy. Najpierw porównuje je z ostatnią kopią, więc nic nie jest kopiowane dwa razy, jeśli nic się nie zmieniło.
- **Sam po sobie sprząta:** zostaje pięć automatycznych kopii na grę albo tyle, ile chcesz. Możesz też ustawić maksymalny wiek i limit miejsca. Najnowsza zostaje zawsze, a kopii zrobionych ręcznie to nigdy nie usuwa.
- **Twoje zasady:** wszystkie gry, tylko niektóre albo wszystkie oprócz niektórych. Jeśli chcesz, kopia powstaje też przy uruchomieniu gry lub co kilka minut podczas grania. Przycisk „Skopiuj to, co się zmieniło” robi to od razu dla wszystkich gier. Powiadomienie przychodzi tylko, gdy coś poszło nie tak, po każdej kopii albo nigdy.
- **Także na Androidzie i iPhonie:** strona „Zapisy gier” w bibliotece pokazuje, które gry mają kopie, z kiedy i jak duże. Telefony, które mogą sterować komputerem, mogą tam uruchomić kopię. Na telefon nigdy nie trafia żaden plik, a przywracanie działa tylko na komputerze.
- Działa, gdy program jest uruchomiony, dla gier włączanych przez Steam. Na Macu Steam nie mówi, która gra działa, więc tam jest tylko przycisk. Domyślnie wyłączone; włączysz to w ustawieniach.

## 💽 Miejsce na dysku i instalacje (0.7.6)
Każdy folder biblioteki Steam z wolnym miejscem, każda zainstalowana gra wg rozmiaru i ostatniej gry, *Otwórz folder*, *Odinstaluj w Steam*. **Resztki** (pamięć shaderów, pliki warsztatu, porzucone pobrania nieobecnych gier) trafiają wyłącznie do **kosza** – nigdy nie są usuwane na stałe, nigdy folder gry.

### Które gry mogą zniknąć, gdy dysk jest pełny (3.4.0)

- **Nabijanie to nie granie:** Steam wpisuje „ostatnio grane: dzisiaj” przy każdej grze, która była nabijana. Program najpierw odejmuje własne nabijanie i widzisz, czego naprawdę nie ruszasz od lat.
- **Tylko tyle, ile trzeba:** mówisz, ile GB ma być wolne. Program zaznacza akurat tyle gier, ile wystarczy, najpierw duże i dawno niegrane, a wcześniej liczy to, co Steam zapomniał usunąć.
- **Odinstalowuje Steam:** ty wybierasz, Steam pyta jeszcze raz przy każdej grze. Lista pokazuje, które gry mają kopię zapisów, a jeden przycisk najpierw robi brakujące. Do nabijania gra nie musi być zainstalowana.
- **Twoje zasady:** ostrzeżenie poniżej liczby GB lub części dysku; najpierw największe, najdawniej grane albo najmniej grane; gry niedawne, nowe i dużo grane zostają; pojedyncze gry i dyski można wykluczyć na stałe.
- **Także na Androidzie i iPhonie:** strona „Zwolnij miejsce” w bibliotece pokazuje każdy dysk i tę samą listę. Telefony, które mogą sterować PC, mogą chronić grę. Z telefonu niczego nie da się odinstalować.
- Lista jest w oknie „Instalacja i miejsce na dysku” na karcie „Zwolnij miejsce”. Wiadomość o prawie pełnym dysku jest wyłączona, dopóki nie włączysz jej w ustawieniach pod „Zwalnianie miejsca na pełnych dyskach”. Odjąć można tylko nabijanie zapisane przez ten program.

## 🗂 Porządkowanie kolekcji (0.8.0, opcjonalne)
Tworzy dodatkowe kolekcje Steam według zaznaczonych reguł: gatunek, grupy czasu gry, zainstalowane, darmowe licencje, 100 % osiągnięć. **Domyślnie nic się nie dzieje.** Twoje kolekcje nigdy nie są ruszane – program zapisuje tylko kolekcje z własnym prefiksem (`SIA · `). Steam musi być zamknięty; najpierw powstaje kopia, *Przywróć kopię* cofa zmiany.

### Kolekcje, które same się wypełniają według reguł (1.5.3)
- **„Wszystkie dema”, „wszystkie ze 100 % osiągnięć”, „wszystko z oceną od 90 %”:** w *🏷 Uporządkuj kolekcje* każda reguła utrzymuje jedną kolekcję Steam – albo po jednej na gatunek, główny tag, ocenę, rodzaj, rok wydania lub twórcę.
- **Szablony i edytor reguł:** 16 gotowych reguł w *Z szablonu* albo własne z 28 warunków (rodzaj, gatunek, tagi, ocena, osiągnięcia, czas gry, cena, Steam Deck, własne kolekcje …), łączonych przez „wszystkie” lub „co najmniej jeden”. Najmniejszy rozmiar, „tylko 20 najlepszych” i wyjątki są w *Zaawansowane*; liczba pasujących gier widoczna jest na żywo.
- **Nic bez podglądu i kopii zapasowej:** podgląd wymienia każdą grę, która dochodzi (＋) lub odpada (−), zapisywane są tylko zmienione kolekcje, a kopia jest najpierw porównywana z oryginałem. Dopóki brakuje danych ze sklepu, zapis jest zablokowany. Twoje własne kolekcje nigdy nie są ruszane.
- **W regułach kolekcji (1.9.0):** czas ukończenia, rozegrana jego część, dni od ostatniej gry i ProtonDB to nowe warunki, więc „zweryfikowane na Steam Decku i poniżej 10 godzin” to jedna reguła. Nowe szablony to między innymi *Opanowane* (100 % osiągnięć i więcej godzin, niż trwa ukończenie) oraz *Porzucone* (zaczęte, nieukończone i nieruszane od miesięcy). ProtonDB jest pytane o jedną grę naraz i tylko o gry spełniające wszystkie pozostałe warunki. Odpowiedzi są zapisywane. Dopóki brakuje oceny, zapis kolekcji jest zablokowany, żeby żadna gra nie wypadła przez pomyłkę. Czasy ukończenia pochodzą z IGDB z twoim własnym darmowym kluczem albo z czasów wpisanych ręcznie.

## 🧹 Resztki Steam
Usuwa puste foldery `shadercache` i osierocone klucze rejestru odinstalowanych gier (domyślnie włączone, `cleanup_steam_leftovers`). Przyciski *Wyczyść resztki Steam* i *Uruchom ponownie Steam*.

## 👥 Konta Steam (1.5.9)
- **Jedno kliknięcie zamiast logowania:** *Ustawienia → Konta Steam* pokazuje konta, które Steam na tym komputerze już pamięta. Program zatrzymuje to, co działa, zamyka Steam, ustawia drugie konto i uruchamia Steam ponownie. Hasła nigdy nie są odczytywane, wymagane ani zapisywane.
- **Każde konto zachowuje swoje dane:** ukończone gry, historia Free Packages, ustawienia czasu gry i osiągnięć, wykluczenia, klucz Web API i logowanie do sklepu należą do jednego konta i wracają razem z nim. Ty wybierasz, co ma być osobno. Gdy jeden program zmieni konto, drugi podąży za nim.
- **Nic nie ginie:** oba ustawienia Steam są zapisywane w kopii przed każdą zmianą i przywracane w razie błędu, zmiana przerwana awarią zostanie dokończona przy następnym uruchomieniu, a potem program sprawdza, kto naprawdę jest zalogowany.
- **Po zmianie** domyślnie nic się nie uruchamia; na życzenie to, co działało wcześniej, albo to, co ostatnio działało na tym koncie. W *Zaawansowane*: czasy oczekiwania, liczba kopii, tryb offline, uruchamianie Steam zminimalizowanego, nazwy logowania (`account_*` w `config.json`).
- Dodawanie konta: w Steam wybierz „Zmień konto” (nie „Wyloguj”), zaloguj się raz i zaznacz „Zapamiętaj mnie”.

## 🎪 Wydarzenia Steam (1.6.2)
- **Co trwa i co zostało:** *Ustawienia → Wydarzenia Steam* pokazuje bieżącą wyprzedaż Steam, ile jej darmowych przedmiotów już masz, co zrobiono dzisiaj oraz terminy kolejnych wyprzedaży, festiwali i Next Fest.
- **Najpierw tylko przypomnienie:** domyślnie program tylko daje znać, na tym komputerze i na telefonie, a każda wiadomość przychodzi raz. Jeśli pozwolisz, codziennie przegląda twoją kolejkę odkryć, ale tylko dopóki wyprzedaż coś za to daje i z przerwą po każdej grze. Zabiera też darmową naklejkę dnia, jeśli jest.
- **Nigdy pieniądze, punkty ani głosy:** nic nie jest kupowane, żadne punkty nie są wydawane, a twój głos w Steam Awards pozostaje twój. Gry z kolejki liczą się potem jako obejrzane. Jeśli Steam coś zmieni, program to powie i przestanie, zamiast zgadywać.
- **Wiele opcji** w *Zaawansowane*: która kolejka, ile dziennie, przerwa, godzina, jakie wiadomości, ile dni wcześniej (`event_*` w `config.json`). Oba programy dzielą postęp, nic nie dzieje się dwa razy. Sprawdzono na symulowanym Steamie; kroki wymagające logowania nie działały jeszcze na prawdziwym koncie.
- Telefon potrzebuje aplikacji 1.6.2 i pokazuje wiadomość w języku programu na PC. Pomocnik działa w oknach obu programów, nie w trybie serwera.

## 📸 Zrzuty ekranu i pliki Warsztatu w jednym oknie (1.6.3)
- **Wszystkie zrzuty na tym komputerze:** ułożone według gier, z podglądem, wyszukiwaniem, filtrami i rozmiarem. Nazwy gier pochodzą z twojego komputera, więc działa to też offline.
- **Usuwanie z zabezpieczeniem:** Steam musi być zamknięty, program najpierw pyta, a każdy obraz trafia do kopii ZIP. Jedno kliknięcie przywraca wszystko, razem z wpisem na liście Steam.
- **Eksport i dodawanie:** zapisz obrazy jako ZIP lub folder z czytelnymi nazwami albo dodaj własne obrazy PNG i JPG do listy zrzutów Steam. Program niczego nie wysyła ani nie publikuje, robisz to sam w Steam.
- **Warsztat:** każdy pobrany element z nazwą, rozmiarem i stanem: aktualny, czeka nowsza wersja, brakuje, usunięty z Warsztatu. Resztki po grach, które nie są już zainstalowane, po pytaniu trafiają do kosza.
- **Opcje:** `shots_*` i `workshop_*` w `config.json`. Na razie sprawdzone tylko na zmyślonych folderach Steam, nie na prawdziwym.

### Zrzuty ekranu same trafiają do twojego folderu (3.3.8)

- **Naciśnij F12, graj dalej, znajdź później:** Steam chowa zrzuty ekranu w folderach, których nazwy to same numery. Gdy kończysz grę, program umieszcza kopię każdego nowego zrzutu w twoim folderze, z czytelną nazwą, np. „Half-Life 2 2026-12-28 21-04-10.jpg”, i osobnym folderem na każdą grę.
- **Przy okazji kopia w chmurze:** wybierz folder synchronizowany przez Proton Drive, OneDrive lub inną usługę, a obrazy trafią także tam. Sam program niczego nie wysyła.
- **Oryginały pozostają bez zmian:** folder Steam jest tylko odczytywany, a w twoim folderze nic nigdy nie jest usuwane ani zastępowane. Obraz, który już tam jest, nie zostanie skopiowany drugi raz, a kopia, którą wyrzucisz, nie wróci.
- **Twoje zasady:** wszystkie gry, tylko niektóre albo wszystkie poza niektórymi; podział według gry, roku lub miesiąca; także obrazy, które już masz, albo tylko nowe. Program zostawia wolne miejsce na dysku, domyślnie 1000 MB, i odzywa się tylko wtedy, gdy coś pójdzie nie tak.
- **Także na Androidzie i iPhonie:** strona „Zrzuty ekranu” w bibliotece pokazuje, ile obrazów ma każda gra i ile z nich skopiowano. Telefony, które mogą sterować komputerem, mogą zlecić skopiowanie nowych. Miniatury na telefonie są wyłączone, dopóki nie zezwolisz na nie na komputerze, bo na zrzutach mogą być czaty lub imiona.
- Działa, gdy program jest uruchomiony, i jest wyłączone, dopóki tego nie włączysz: w ustawieniach w sekcji „Automatyczne kopiowanie zrzutów ekranu” albo w oknie „Zrzuty i Warsztat”. Obrazy ukrytych gier są pomijane, chyba że je chcesz.

## 🖼️ Obrazki całego sklepu Steam z wyprzedzeniem (1.7.4)
- **Cały sklep na twoim dysku:** opcja w ustawieniach wczytuje obrazki wszystkich stron sklepu Steam do jednego pliku. Wyszukiwarka sklepu i Free Packages pokazują je wtedy od razu, także bez internetu. Domyślnie wyłączone.
- **Znasz rozmiar przed startem:** program wczytuje kilka prawdziwych obrazków i mówi, ile miejsca i czasu potrzebuje reszta. Zmierzone w grudniu 2026 dla całego sklepu: około 12 GB w normalnym rozmiarze, 3 GB w małym, 25 GB w dużym, kilka godzin w tle.
- **Ty wybierasz:** cały sklep, tylko twoja biblioteka albo tylko lista życzeń; gry, DLC, dema i więcej; rozmiar obrazków, folder, limit w GB, prędkość i godziny (`spic_*`). Gdy sam grasz, robi przerwę.
- **Zatrzymaj i kontynuuj:** wstrzymaj w każdej chwili, po ponownym uruchomieniu wczytywanie rusza tam, gdzie się skończyło. Oba programy dzielą plik i nigdy nie wczytują tego samego obrazka dwa razy. Przed usunięciem zawsze jest pytanie.
- **Więcej pamięci na obrazki:** 256 MB zamiast 64, do 8 GB (`qt_pic_memory_mb`).

## 🗃️ Podsumowanie roku (1.9.8)
- **Akta osobowe Twojego komputera:** przycisk *Podsumowanie roku* na stronie statystyk otwiera teczkę z pięcioma kartami: Karta pracy, Zmiany, Zadania, Pochwały, Opinia. Każdą kartę można zapisać jako obrazek.
- **Tylko to, co potwierdzone:** liczy zapisane sesje i czasy odblokowania ze Steam, niczego nie szacuje i podaje, od którego dnia są dane. Przy pierwszym uruchomieniu odczytuje starsze sesje z własnego dziennika programu. Przy kilku kontach Steam pomija to, bo dziennik nie mówi, czyja była sesja.
- **Oba programy notują:** która gra kiedy działała i kiedy odebrano darmowy pakiet, zostaje teraz na stałe w jednym małym pliku na rok w folderze danych (`play_history_2026.json`). Pozostaje na Twoim komputerze.
- **Sześć opcji:** na przykład liczba gier na liście, ukrywanie nazw gier albo rzeczowe zdania zamiast przymrużenia oka.

**Steam Replay (2.6.8)**

- **Szósta strona, „Steam Replay”:** podsumowanie roku pokazuje teraz także to, co policzył sam Steam: godziny, gry, osiągnięcia, dni z rzędu, godziny na miesiąc i najczęściej grane gry, obok zapisów aplikacji.
- **Nic nie jest szacowane:** Steam liczy od 1 stycznia do 14 grudnia na wszystkich twoich urządzeniach, aplikacja tylko to, co uruchomiła na tym komputerze. Strona o tym mówi. Jeśli Steam nie poda liczb, zobaczysz dlaczego, a przycisk otworzy Replay na stronie Steam.
- **Uczciwa uwaga:** odczyt sprawdzono na prawdziwych publicznych Replay. Prywatny Replay wymaga logowania do Steam lub klucza Web API; to sprawdzono dotąd tylko na symulowanym Steam.

## 🏆 Gablota z najrzadszymi osiągnięciami (3.4.3)

- **Najrzadsze na początku:** Steam pokazuje rzadkość osiągnięcia tylko osobno dla każdej gry. „Gablota z trofeami” zbiera odblokowane osiągnięcia z całej biblioteki w jedną listę, z odsetkiem graczy, którzy mają każde z nich.
- **Punkty:** im rzadsze, tym więcej: 1 punkt za to, co mają wszyscy, 100 punktów przy 1 %, 1000 punktów przy 0,1 % i mniej. Widać też, ile masz ich do 1 %, 5 %, 10 %, 25 % i 100 %.
- **Trzy listy:** osiągnięcia, gry z punktami i najrzadszym osiągnięciem oraz ostatnio dodane. Można je przeszukiwać i zapisać jako tabelę CSV.
- **Bez pomocy tego programu, jeśli chcesz:** przełącznik „Tylko gry bez pomocy tego programu” pomija każdą grę, w której działał tryb osiągnięć. To, co zostaje, naprawdę zdobywasz samodzielnie.
- **Powiadomienie o rzadkim osiągnięciu, jeśli chcesz:** wybierasz, od ilu procent i czy dla wszystkich gier, czy tylko tych bez pomocy. Jest wyłączone, dopóki go nie włączysz.
- **Także na Androidzie i iPhonie:** strona „Gablota z trofeami” w bibliotece pokazuje te same listy i przełącznik. Telefon niczego z tego nie zapisuje.
- Otwierasz ją przyciskiem „Gablota z trofeami” na stronie „Statystyki”. Potrzebuje klucza Web API, a „szczegóły gier” muszą być publiczne na Steam. Duża biblioteka jest odpytywana po kawałku, z przerwami, a później tylko gry z nowymi osiągnięciami. Można pominąć pojedyncze gry i te z tysiącami osiągnięć.

## 📚 Rozprawić się z kupką wstydu (3.4.4)

- **Co jeszcze czeka:** „Kupka wstydu” dzieli całą bibliotekę na te grupy: Nieruszona, Gram teraz, Odłożona, Ukończona, Opanowana, Porzucona, Bez końca.
- **Liczy się tylko to, w co naprawdę grano:** idling jest odejmowany, a osiągnięcia odblokowane przez ten program się nie liczą. Gra ze 100 %, w którą nikt nigdy nie grał, zostaje na kupce.
- **Co ukończyć teraz:** gry w wybranej kolejności, każda z pozostałym czasem. Widać też, ile godzin zajmie cała kupka i kiedy zniknie w twoim tempie.
- **Twoje słowo się liczy:** stan i czas przejścia gry można ustawić ręcznie, pominąć pojedyncze gry i zapisać listy jako tabelę CSV.
- **Powiadomienia tylko na życzenie:** po ukończeniu gry oraz raz w tygodniu lub miesiącu o stanie kupki. Oba są wyłączone, dopóki ich nie włączysz.
- **Także na Androidzie i iPhonie:** strona „Kupka wstydu” w bibliotece pokazuje te same listy. Telefon, który może sterować, może też ustawić stan gry. Telefon niczego z tego nie zapisuje.
- Otwiera się przyciskiem „Kupka wstydu” na stronie „Statystyki”. Steam nie jest o nic pytany. Czasy przejścia pochodzą z IGDB z twoim własnym darmowym kluczem albo od ciebie; bez nich też widać, czego nigdy nie ruszono.

## 📥 Pobieranie w Steam na oku (3.4.6)

- **Co się pobiera, co czeka i dlaczego:** „Pobieranie w Steam” pokazuje każdą nieaktualną grę z postępem, szybkością i pozostałym czasem oraz prowadzi listę tego, co zostało ukończone.
- **Idling nie blokuje już aktualizacji:** jeśli nie zezwolisz na to w Steam, nie pobiera on, gdy działa gra, a dla Steam idlowana gra działa. Z „Idling ustępuje miejsca pobieraniu” czas gry, osiągnięcia i karty wstrzymują się, aż wszystko się pobierze, i potem same ruszają dalej. Jest to wyłączone, dopóki tego nie włączysz; przycisk „Ustąp miejsca teraz” robi to jeden raz.
- **Komputer nie zasypia w tym czasie:** nie uśnie, zanim Steam skończy. O tym, co potem, decydujesz w „Uśpienie komputera”; jeśli chcesz, samo pobieranie też może go wyłączyć.
- **Powiadomienia tylko, jeśli chcesz:** przy każdej ukończonej grze albo raz, gdy wszystko już jest, oraz gdy Steam wstrzymuje pobieranie.
- **Także na Androidzie i iPhonie:** strona „Pobieranie w Steam” w bibliotece pokazuje to samo. Telefon z prawem sterowania może kazać idlingowi ustąpić miejsca albo ruszyć dalej. Telefon niczego z tego nie zapisuje.
- Otworzysz to przyciskiem „Pobieranie w Steam” na stronie „Statystyki”. Pliki Steam są tylko czytane, jego ustawienia nigdy nie są zmieniane i o nic nie pyta się Steam przez internet. To, jak dokładnie nadąża, zależy od tego, jak często Steam zapisuje te pliki.

## 🪦 Zobaczyć, których twoich gier nie można już kupić (3.4.7)

- **Co zniknęło ze sklepu:** „Już nie do kupienia” pokazuje gry z twojej biblioteki, których Steam już nie sprzedaje, w trzech grupach: Wycofana ze sprzedaży, Strona zniknęła, Nie w twoim kraju. Zostają twoje i nadal można w nie grać.
- **Od kiedy:** Steam nie mówi, kiedy gra zniknęła. Dlatego program sam zagląda raz dziennie i zapisuje dzień. Przy wszystkim, czego brakowało już przed pierwszym sprawdzeniem, lista podaje „przed” tym dniem.
- **Bez fałszywego alarmu:** gra liczy się dopiero, gdy 12 godzin później przy drugim sprawdzeniu nadal jej brakuje. Jeśli sklep twierdzi, że nagle zniknęła większość twoich gier, nic nie jest zapisywane.
- **Powiadomienia tylko na życzenie:** gdy gra znika, albo także gdy któraś wraca. Można też obserwować listę życzeń, bo tego, co z niej zniknie, nie da się już kupić na Steamie. Jedno i drugie jest wyłączone, dopóki tego nie włączysz.
- **Także na Androidzie i iPhonie:** strona „Już nie do kupienia” w bibliotece pokazuje tę samą listę. Telefon niczego z tego nie zapisuje.
- Otwiera się przyciskiem „Już nie do kupienia” na stronie „Statystyki”. Kosztuje to jedno pytanie do Steama na 200 gier, bez klucza i bez logowania. Dema, wersje testowe i narzędzia są pomijane, chyba że chcesz je widzieć. Listę można zapisać jako tabelę CSV.

## 🧩 Zobacz, których DLC brakuje twoim grom i ile kosztują (3.4.9)

- **Czego brakuje:** „DLC do twoich gier” pokazuje DLC twoich gier, których nie ma na koncie, z dzisiejszą ceną, zniżką i dniem końca promocji. Możesz przełączać się między: Wszystkie brakujące, W promocji, Darmowe, Nowe, Gry.
- **Jak kompletna jest każda gra:** przy grach widać, ile ich DLC masz i ile razem kosztują brakujące, dziś i bez zniżek.
- **Bez zgadywania:** to, co masz, jest na liście licencji Steam na tym PC. Jeśli jej brakuje, strona o tym mówi, zamiast uznawać wszystko za brakujące.
- **Powiadomienia tylko, jeśli chcesz:** gdy do jednej z twoich gier wyjdzie nowe DLC albo któreś jest w promocji, od wybranej zniżki i do wybranej ceny. Każda oferta jest zgłaszana raz. Wyłączone, dopóki tego nie włączysz.
- **Także na Androidzie i iPhonie:** strona „DLC do twoich gier” w bibliotece pokazuje te same listy. Telefon nic z tego nie zapisuje.
- Otwierasz to przyciskiem „DLC do twoich gier” na stronie „Statystyki”. Potrzeba jednego zapytania do Steam na każde 200 gier i każde 200 DLC, bez klucza i bez logowania. Program nigdy niczego nie kupuje: podwójne kliknięcie tylko otwiera stronę sklepu. Listy można zapisać jako tabelę CSV.

## 🚀 Zobacz, zmieniaj i odzyskuj opcje uruchamiania wszystkich swoich gier (3.5.0)

- **Wszystko na jednej liście:** Steam chowa opcje uruchamiania takie jak `-novid` we właściwościach każdej gry z osobna. „Opcje uruchamiania” pokazuje je dla całej biblioteki, z wyszukiwaniem i jako tabelę CSV.
- **Zmiany tylko przy zamkniętym Steamie:** Steam sam zapisuje swój plik przy zamykaniu i cofnąłby każdą zmianę. Dlatego zmiana czeka i jest zapisywana, gdy tylko Steam jest zamknięty. Program nigdy nie zamyka w tym celu Steama, a przed zapisem robi kopię pliku.
- **Nic już nie ginie:** opcji uruchamiania nie ma w Steam Cloud. Jeśli znikną z tego PC, na przykład po ponownej instalacji Steama, „Odzyskaj utracone” przywraca je. Program zapisuje każdą zmianę z dniem.
- **Wiele gier naraz:** zaznacz kilka gier, aby coś dodać, coś usunąć lub użyć własnego szablonu. To, co wygląda na pomyłkę, jest oznaczane: otwarty cudzysłów, powtórzone słowo, brakujące `%command%`.
- **Na Androidzie i iPhonie tylko do odczytu:** opcja uruchamiania może włączyć dowolny program, więc żaden telefon nie może jej zmienić. PC zaczernia hasła i klucze, zanim je wyśle.
- Otwierasz ją przyciskiem „Opcje uruchamiania” na stronie „Statystyki”. Steam o nic nie jest pytany, wszystko dzieje się w jednym pliku na tym PC.

## 👥 Ile osób gra teraz w twoje gry (3.5.2)

- **Rzut oka do każdego lobby:** „Liczba graczy” pokazuje dla całej biblioteki, ile osób ma w tej chwili uruchomioną każdą grę, z wyszukiwaniem, filtrem i jako tabela CSV.
- **Od tłumów po pustkę:** każda gra mówi, jak bardzo żyje. Gry bez żywej duszy są oznaczone, podobnie jak te, w których twój komputer jest całą społecznością. Jeśli Steam nie liczy gry, jest to napisane zamiast zera.
- **Co jest zwykłe:** Steam podaje tylko bieżącą liczbę. Dlatego program notuje najlepszy wynik każdego dnia i po trzech dniach pokazuje, czy gra więcej, czy mniej osób niż zwykle, a także najwyższą liczbę, jaką widział.
- **Gdy gra się budzi lub zasypia:** jeśli chcesz, dostaniesz powiadomienie na komputerze, telefonie lub na Discordzie. Liczy się dopiero wtedy, gdy drugie sprawdzenie kilka godzin później mówi to samo, bo o czwartej rano każda gra jest cicha. Domyślnie wyłączone.
- **Na Androidzie i iPhonie:** ta sama lista z wyszukiwaniem i filtrem, także w wersji demo. Ukryte gry są pominięte.
- Otwierasz ją przyciskiem „Liczba graczy” na stronie „Statystyki”. Nie potrzeba klucza ani logowania. Steam odpowiada na jedno pytanie o jedną grę, więc duża biblioteka jest odpytywana małymi porcjami w ciągu dnia; jak często i jak szybko, decydujesz ty.

## ☁️ Zobacz zapisy gier w swoim Steam Cloud i skopiuj je na komputer (3.5.3)

- **Rzut oka w chmurę:** „Zapisy gier w Steam Cloud” pokazuje, dla których gier Steam przechowuje twoje pliki, ile ich jest i jak są duże, także dla gier niezainstalowanych. Z wyszukiwaniem, filtrem i jako tabela CSV, a dla każdej gry z listą jej plików.
- **Kopie w domu:** jeden przycisk umieszcza kopie w folderze na twoim komputerze, każdą grę w jej własnym. Potem pobierane są tylko pliki nowe i zmienione. Jeśli chcesz, program robi to sam; domyślnie jest to wyłączone.
- **Starsze wersje zostają:** gdy zapis się zmienia, poprzednie kopie są zachowywane, domyślnie trzy na plik. To, co znika z chmury, zostaje na twoim komputerze.
- **Tylko odczyt:** w chmurze nic nie jest zmieniane, usuwane ani wysyłane. Jeśli dysk zapełni się za bardzo, kopiowanie w porę się zatrzyma i da ci znać.
- **Na Androidzie i iPhonie:** ta sama lista z wyszukiwaniem i filtrem, także w wersji demo, oraz przycisk, którym komputer kopiuje jedną grę lub wszystkie. Kopie zawsze trafiają na komputer, a telefon nie widzi nazw plików.
- Otwierasz ją przyciskiem „Zapisy gier w Steam Cloud” na stronie „Statystyki”. Używane jest logowanie webowe, które masz już ustawione dla darmowych pakietów. Sprawdzenie kosztuje jedno pytanie do Steam, kopiowanie jeszcze jedno na każdą grę, w której jest coś nowego.

## 📌 Własne notatki, oceny i stany dla każdej gry (3.5.5)

- **Na czym to ja skończyłem?** „Notatki o grach” przechowuje notatkę do każdej gry: gdzie przerwano, co dalej i których drzwi nigdy więcej nie otwierać. Z wyszukiwaniem w nazwach i tekstach, filtrami, przypiętymi grami na górze i jako tabela CSV.
- **Twoja ocena, twój werdykt:** pięć gwiazdek z połówkami, od 1 do 10 albo od 1 do 100; skalę można zmienić w każdej chwili i nic nie przepada. W tym samym miejscu zaznaczasz, czy gra jest ukończona, wstrzymana czy porzucona, a „Kupka wstydu” wie o tym od razu. Lista pokazuje gry ukończone, ale nigdy nieocenione.
- **Przypomnienie we właściwej chwili:** jeśli chcesz, notatka pojawia się przy starcie gry, a na końcu program pyta, gdzie przerwano. Gry idlowane się nie liczą. Domyślnie wyłączone.
- **Prywatnie:** notatki zostają w folderze programu. Steam nigdy ich nie widzi, nie trafiają do dziennika, a powiadomienia na telefonie mówią tylko, że notatka istnieje, a nie co zawiera.
- **Na Androidzie i iPhonie:** czytanie, pisanie, ocenianie i przypinanie z kanapy, także w wersji demo. Jeśli notatkę zmieniono w międzyczasie na komputerze, nic nie zostanie nadpisane i dowiesz się o tym. Telefon nie zachowuje kopii, a ty decydujesz, które telefony widzą notatki.
- Otwierasz je przyciskiem „Notatki o grach” na stronie „Statystyki” albo pozycją „Notatka i ocena” w menu gry. Do przypomnień trzeba wiedzieć, która gra działa; tam, gdzie Steam tego nie podaje, notatki i tak działają.

## 🛍️ Twoje gry z innych sklepów w porównaniu ze Steam (3.5.6)

- **Co mam i gdzie?** „Gry z innych sklepów” pokazuje, co masz w Epic, GOG i Amazon, na podstawie Epic Games Launcher, GOG Galaxy, Heroic i Amazon Games. Jeśli w GOG Galaxy połączono konta Xbox, Ubisoft lub inne, ich gry też tam są. Z wyszukiwaniem, filtrami, twoimi godzinami i jako tabela CSV.
- **Bez kupowania dwa razy:** lista zaznacza, co masz także na Steam i co jest na twojej liście życzeń Steam, choć masz to już gdzie indziej.
- **Uczciwie z nazwami:** porównywane są nazwy. Jeśli różni się tylko wydanie, np. „Ultimate Edition”, jest dopisek „prawdopodobnie”, a remastery pozostają osobnymi grami. Jeśli dwie gry tylko przypadkiem nazywają się tak samo, kliknięcie prawym przyciskiem kończy porównywanie.
- **Powiadomienie, jeśli chcesz:** gdy masz grę podwójnie albo gdy życzenie masz już gdzie indziej. Domyślnie wyłączone.
- **Na Androidzie i iPhonie:** ta sama lista z wyszukiwaniem i filtrami, także w demo. Foldery nigdy nie są wysyłane, ukryte gry pozostają poza listą, a ty decydujesz, które telefony ją widzą.
- Otwierasz ją przyciskiem „Gry z innych sklepów” na stronie „Statystyki”. Czytane są tylko pliki, które launchery trzymają na tym komputerze: bez logowania, bez internetu i bez zmieniania czegokolwiek. Launcher, którego nie zainstalowano, jest po prostu pomijany.

## 🤝 Programy, które startują i kończą się z grami (3.5.8)

- **Twoi pomocnicy idą z tobą:** OBS, Discord, menedżer modów albo własny skrypt uruchamiają się same, gdy zaczynasz grać, i zamykają, gdy skończysz. Po grze następuje krótka przerwa, żeby awaria nie zamknęła wszystkiego.
- **Osobny plan dla każdego programu:** dla wszystkich gier, wszystkich oprócz kilku albo tylko wybranych; razem z grą lub po niej (dobre na kopię zapasową); z opóźnieniem, opcjami uruchamiania, własnym folderem i zminimalizowany (Windows).
- **Zamyka grzecznie:** zostawić otwarty, poprosić o zamknięcie albo w razie potrzeby wymusić. Program, który działał już wcześniej, nigdy nie jest zamykany.
- **Liczy się tylko prawdziwe granie:** gry, które są tylko idlowane, niczego nie uruchamiają.
- **Na Androidzie i iPhonie:** widzisz, które programy są otwarte i co ostatnio się stało, także w wersji demo, i możesz każdy włączyć lub wyłączyć. Telefon nie może dodać ani uruchomić programu i nigdy nie widzi pliku ani folderu.
- Otwierasz przyciskiem „Programy do twoich gier” na stronie „Statystyki”; „Uruchamiaj z tą grą” w menu gry szybko przypisuje program. Program, który żąda uprawnień administratora, nie jest uruchamiany; informuje o tym historia.

## 🧩 Obserwuj i zabezpieczaj mody z Warsztatu (3.5.9)

- **Zobacz, co dzieje się z modami:** „Mody z Warsztatu” pokazuje każdy mod z Warsztatu Steam na tym komputerze: który ma aktualizację, który zmienił się od ostatniej gry i który zniknął z Warsztatu. Z wyszukiwaniem, filtrami, rozmiarem i jako tabela CSV.
- **Zachowaj to, co by przepadło:** gdy autor usunie mod, Steam prędzej czy później usunie go też z twojego komputera. Na życzenie program najpierw skopiuje mody do wybranego folderu: wszystkie, tylko z wybranych gier albo tylko te, które właśnie zniknęły.
- **Droga powrotna po złej aktualizacji:** zachowaj do 20 starszych wersji każdego moda, na dzień, w którym aktualizacja zepsuje twój zapis gry.
- **Bez fałszywego alarmu:** zniknięcie moda jest zgłaszane dopiero po drugim sprawdzeniu, a gdy Steam twierdzi, że kilka modów, czyli wszystkie, które masz, zniknęło naraz, program w to nie wierzy. Powiadomienia o zniknięciach i aktualizacjach są wyłączone, dopóki ich nie włączysz.
- **Na Androidzie i iPhonie:** ta sama lista z wyszukiwaniem i filtrami, także w wersji demo. Możesz stamtąd uruchomić nowe sprawdzenie albo kopiowanie; pliki zawsze zostają na komputerze, a foldery nigdy nie są wysyłane.
- Otwierasz przyciskiem „Mody z Warsztatu” na stronie „Statystyki”. Nie potrzeba klucza ani logowania. Program kopiuje tylko to, co Steam już pobrał, i niczego nie zmienia w folderach Steam.

## 📔 Dziennik tego, w co naprawdę grasz (3.4.1)

- **Bez idlingu:** Steam sumuje granie i idling, więc jego godziny niewiele tu mówią. Dziennik zapisuje każdą grę, która działa, choć nie uruchomił jej ten program, wraz z początkiem i końcem.
- **Twoje prawdziwe godziny od pierwszego dnia:** lista „Prawdziwe godziny biblioteki” odejmuje od godzin Steama idling, o którym program wie, dla każdej gry i dla całej biblioteki.
- **Cztery listy i wykres:** gry, dni, sesje i prawdziwe godziny, z dziś, 7 dni, 30 dni, roku lub całości, obok takiego samego okresu wcześniej. Można je przeszukiwać i zapisać jako tabelę CSV.
- **Twoje zasady:** nie liczą się sesje zbyt krótkie ani tak długie, że pewnie zapomniano zamknąć grę; krótkie przerwy należą do sesji; noc grania może należeć do poprzedniego wieczoru; wybrane gry zostają poza dziennikiem. Sesje można usuwać, a stare mogą same znikać.
- **Wiadomości, jeśli chcesz:** przypomnienie o przerwie, znak, gdy dzienny limit zostanie osiągnięty, i podsumowanie co tydzień lub co miesiąc. Są wyłączone, dopóki ich nie włączysz.
- **Także na Androidzie i iPhonie:** strona „Dziennik gry” w bibliotece pokazuje te same listy. Telefon niczego z tego nie przechowuje i niczego nie może usunąć.
- Otwierasz go przyciskiem „Dziennik gry” na stronie „Statystyki”; opcje są w ustawieniach pod „Dziennik gry”. Sesje są zapisywane w Windowsie i Linuksie, dopóki program działa. Na Macu Steam nie mówi, która gra działa, więc tam są tylko prawdziwe godziny. Idling sprzed zapisków programu nie jest znany i liczy się jako granie.

## 👥 Porównaj ze znajomymi (3.1.2)
Twój czas gry obok czasu znajomych ze Steam: wszystkie godziny, ostatnie dwa tygodnie i każda wspólna gra. Aplikacja widzi tylko to, co Steam pokazuje wszystkim; zamknięte profile są oznaczone jako prywatne. To, co odczyta, zostaje na tym PC.

- **Trzy widoki:** „Znajomi” układa wszystkich według godzin, z twoim miejscem oraz osobami tuż przed tobą i za tobą. „Jeden znajomy” zestawia cię z jedną osobą, gra po grze. „Gra po grze” pokazuje twoje miejsce wśród wszystkich znajomych, którzy mają tę samą grę.
- **Ta sama reguła dla wszystkich:** twoje godziny są pobierane tak samo jak godziny znajomych, więc nikt nie ma forów. Dopóki gry działają, twoje godziny na liście rosną.
- **Gdzie to znaleźć:** przycisk „Porównaj ze znajomymi” na stronie *Statystyki*. Aplikacja pyta o znajomych po kolei, najwyżej raz dziennie, chyba że chcesz wcześniej. Pojedyncze osoby i gry można pominąć.

## 🏅 Porównaj osiągnięcia (3.2.6)
Twoje osiągnięcia obok osiągnięć znajomych ze Steam: wszystkie razem, znajomy po znajomym i gra po grze, aż do pojedynczego osiągnięcia. Aplikacja widzi tylko to, co Steam pokazuje wszystkim. To, co odczyta, zostaje na tym PC; poza nim mogą to pokazać tylko Twoje sparowane telefony.

- **Trzy widoki:** „Znajomi” porządkuje wszystkich według odblokowanych osiągnięć, gier na 100 % albo średniego postępu. „Jeden znajomy” stawia Cię obok jednej osoby, gra po grze, i może pokazać tylko gry, w których ktoś z Was ma więcej. „Gra po grze” pokazuje Twoje miejsce w każdej grze i kto ma najwięcej.
- **Aż do pojedynczego osiągnięcia:** kliknij grę dwukrotnie, aby zobaczyć każde osiągnięcie, co trzeba zrobić, jak rzadkie jest na świecie i od kiedy je macie. Najpierw widać to, co ma tylko znajomy. Opisy ukrytych osiągnięć pozostają ukryte, dopóki nie zechcesz ich zobaczyć.
- **Oszczędnie dla Steam:** jedno zapytanie obejmuje do 100 gier, a później pytania dotyczą tylko gier z nowym czasem gry, najwyżej co trzy dni, chyba że chcesz wcześniej. Przerwę, liczbę znajomych i wiek danych można ustawić.
- **Gdzie to jest:** przycisk „Porównaj osiągnięcia” na stronie *Statystyki*. Znajomi i gry pominięte w porównaniu godzin są pominięci także tutaj.
- **Także na Androidzie i iPhonie:** „Porównaj osiągnięcia” na stronie statystyk aplikacji i na stronie każdej gry: ranking, jeden znajomy i każde osiągnięcie w grze z datą. Na PC decydujesz, które telefony mogą to widzieć (`remote_friend_achievements`): jak przy godzinach, wszystkie, te ze „Sterowaniem”, tylko telefony administratora albo żaden. Po drodze wszystko jest szyfrowane, a telefon niczego nie zapisuje.

## 🎲 Wieczór gier ze znajomymi ze Steam (3.6.7)

- **W co możemy dziś zagrać wszyscy?** Zaznacz, kto gra, a „Wieczór gier” pokaże gry wieloosobowe całej grupy: kto je ma, ile macie razem godzin, recenzje i cenę. Zapisz grupę, a następnym razem wystarczy jedno kliknięcie.
- **Nie tylko to, co mają wszyscy:** przy Remote Play Together wystarczy jedna kopia dla wszystkich. Na liście są też gry darmowe i takie, których brakuje tylko jednej osobie, z imieniem i ceną. Program nigdy niczego nie kupuje.
- **Na miarę waszego wieczoru:** online, w kooperacji, przeciwko sobie, na jednej kanapie lub w sieci lokalnej; nowe dla wszystkich lub znane wszystkim; według godzin, recenzji, nazwy lub ceny. Jeśli nadal nie ma zgody, decyduje losowanie, a lista trafia jako tekst na wasz czat.
- **Bez zgadywania:** kto ukrywa swoje gry na Steam, jest wymieniony, ale nie liczony. Sklep jest pytany o gry, nigdy o osoby. Steam nie mówi, ile osób zmieści się w grze, więc zajrzyj na stronę sklepu, zanim wszyscy ją zainstalują.
- **Na Androidzie i iPhonie:** te same grupy, filtry i losowanie, także w wersji demo. Na PC decydujesz, które telefony mogą to widzieć (`remote_night`): jak przy godzinach, wszystkie, te ze „Sterowaniem”, tylko telefony administratora albo żaden. Imiona podróżują zaszyfrowane, a telefon nic z tego nie zapisuje.
- Otwierasz go przyciskiem „Wieczór gier” na stronie „Statystyki”. Korzysta z twojego darmowego klucza Steam Web API. Osoby i gry pominięte w porównaniu ze znajomymi są pomijane także tutaj.

## 🔎 Wyszukiwarka sklepu (1.4.9)
Osobna główna karta po **📊 Statystyki**: przeszukuje offline cały zapisany w pamięci podręcznej katalog Steam (~200 000 aplikacji). Filtry: typ, cena, rabat, osiągnięcia, recenzje, data wydania, platformy, Steam Deck, tagi, kategorie, deweloper i wydawca – albo wiersz wyszukiwania, np. `trofea>=5000 cena<=2`. **Ukryj gry z biblioteki** jest domyślnie włączone. Szablony: *5000+ osiągnięć*, *najtańsze gry do licznika gier* (prawdziwe płatne gry, bez free-to-play, posortowane po cenie), *dobrze oceniane i tanie* i inne; można zapisać własne. Kolumny, sortowanie i limit w *Opcjach wyświetlania*; eksport do CSV. Za pierwszym razem katalog jednorazowo pobiera dodatkowe pola (około 25 minut w tle).

**W wyszukiwarce sklepu (1.9.0):** dwie nowe kolumny, czas ukończenia i *ProtonDB* (jak dobrze gra działa pod Linuksem i na Steam Decku). Obie można sortować, filtrować w formularzu i wpisywać w wierszu wyszukiwania, na przykład `deck:verified beat<=10` albo `proton:gold`. Przycisk *Wczytaj czasy ukończenia i ProtonDB* pyta o gry z bieżącego wyszukiwania.

- **Pakiety obok Gry w wyszukiwarce sklepu:** każdy zestaw i pakiet na Steam (około 49 500) z liczbą gier, tym, ile z nich jest dla ciebie nowych, i ceną za nową grę. Do tego gotowe wyszukiwania, np. *Najtaniej za grę* albo *Wszystko do 1 €*, filtry i sortowanie. Pierwsze wczytanie trwa około dziesięciu minut, potem lista jest od razu. (2.1.1)
- **Zaznaczanie i zbieranie:** zaznacz gry i pakiety na obu listach, na przykład wszystkie po 49 centów, a *Włóż do koszyka* włoży je razem do twojego koszyka Steam. Wcześniej widzisz listę z dzisiejszymi cenami. To, co już masz, co leży w koszyku albo jest w zaznaczonym pakiecie, zostaje pominięte.
- **Program nigdy nie płaci:** tylko napełnia koszyk. Zakup kończysz samodzielnie na stronie Steam.
- **Uczciwa uwaga:** wczytywanie pakietów i cen sprawdzono na prawdziwym Steam. Napełnianie koszyka zalogowanego konta sprawdzono dotąd tylko na symulowanym Steam.

- **Katalog pakietów:** w opcjach pamięci podręcznej pod katalogiem Steam jest nowy blok. *Zapisuj cały katalog pakietów w pamięci podręcznej* pyta Steam o każdy istniejący numer pakietu i zapisuje odpowiedzi w `steam_cache.db`: nazwę, cenę, zawartość i zniżkę wszystkiego, co jest w sklepie, oraz to, co Steam ujawnia o pakietach spoza sklepu. O wielu z nich Steam mówi tylko, że istnieją. (2.1.9)
- **W twoim tempie:** uruchamiasz go, wstrzymujesz i odświeżasz osobno od całej reszty. Pierwsze przejście trwa około pięciu do sześciu godzin; po przerwie lub ponownym uruchomieniu idzie dalej od tego samego miejsca. Jest wyłączony, dopóki go nie włączysz, i sam wybierasz, ile ma wczytać.
- **Sam pozostaje aktualny:** pakiety wymienione na liście zmian Steam są sprawdzane ponownie w ciągu kilku minut. Do tego dochodzą krótkie przejścia według reguły w tabeli pamięci podręcznych i pełne co 30 dni. Odświeżanie nigdy niczego nie usuwa.
- **Wyszukiwarka pakietów w zestawie:** dopóki katalog jest włączony, wyszukiwarka pakietów korzysta z jego listy i nie wczytuje własnej.

## 🔎 Szukanie w każdej kolumnie (0.5.9)
Każda tabela ma pole wyszukiwania w każdej kolumnie: tekst, `!słowo` (bez), `>20`, `<5`, `5..10`, `a | b` (lub).

## Wiadomości na Discord, Telegram i inne (2.6.0)

Wszystko jest wyłączone, dopóki tego nie włączysz, i używasz własnych dostępów; pośrodku nie ma żadnej wspólnej usługi. Discord i Telegram mogą czytać to, co tam trafia. Adresy i tokeny są zapisywane w postaci zaszyfrowanej i nigdy nie pojawiają się w dzienniku.

- **Cztery nowe miejsca na wiadomości:** Discord, Telegram, Home Assistant i dowolny własny webhook (n8n, Node-RED, Slack …). Trafiają tam ukończone gry, zatrzymania, darmowe pakiety, wydarzenia Steam, awarie internetu i raport poranny, także bez telefonu.
- **Każdy używa własnych dostępów:** pośrodku nie ma żadnej wspólnej usługi, a wszystko jest wyłączone, dopóki tego nie włączysz. Adresy i tokeny są zapisywane w postaci zaszyfrowanej i zamazywane w dzienniku.
- **Każde miejsce ma swoje zasady:** które wiadomości, z nazwami gier czy bez, po cichu czy nie. Cisza nocna, zbieranie i limit dzienny obowiązują wszędzie. Home Assistant i własny adres mogą też dostawać regularny znak życia.
- **Najpierw test, potem zaufanie:** każde miejsce ma przycisk testu i jasno mówi, co jest nie tak. Czat Telegrama znajdziesz jednym przyciskiem. Gdy jedna usługa się zawiesi, inne i gry działają dalej.

### Discord

1. W Discordzie: kliknij kanał prawym przyciskiem → Edytuj kanał → Integracje → Webhooki → Nowy webhook.
2. Skopiuj adres URL webhooka i wklej go powyżej.
3. Wyślij test, a potem włącz.

### Telegram

1. W Telegramie napisz /newbot do @BotFather, wybierz nazwę i wklej token powyżej.
2. Otwórz nowego bota, dotknij Start i napisz do niego cokolwiek.
3. Naciśnij „Znajdź mój czat”, wyślij test, a potem włącz.

### Home Assistant

1. W Home Assistant otwórz swój profil → Bezpieczeństwo → utwórz długoterminowy token dostępu i wklej go powyżej. Droga „webhook” nie wymaga tokenu, tylko ID wyzwalacza webhook.
2. Wyślij test, a potem włącz.
Jako zdarzenie (steam_idle_message) lub webhook twoje automatyzacje mogą reagować na kind, title i text.

### Własny adres (webhook)

Dla wszystkiego innego, co przyjmuje webhook, na przykład n8n, Node-RED, Slack, Mattermost lub własny skrypt. Poza siecią domową adres musi zaczynać się od https.

## 🌐 Rozszerzenie przeglądarki pokazuje na stronach Steam, jak daleko jest tu gra (2.7.8)

- **Ramka na stronie gry:** w sklepie, w społeczności i przy kartach widzisz godziny, cel, osiągnięcia i to, czy gra działa. Jedno kliknięcie uruchamia ją lub zatrzymuje. Jeśli jest na Twojej darmowej liście, ramka też to mówi.
- **Małe znaczniki na obrazkach:** w wyszukiwarce, na listach i na stronie głównej każda gra z Twojej biblioteki ma swoje godziny. ▶ = działa, ✓ = cel osiągnięty.
- **Cena i najniższa cena (3.2.3):** na stronie sklepu gry, której jeszcze nie masz, ramka pokazuje dzisiejszą cenę, najniższą cenę w historii z datą i różnicę między nimi. Przy najniższej cenie robi się zielona. Potrzebny jest do tego twój własny darmowy klucz IsThereAnyDeal w ustawieniach cen programu.
- **Bez klucza:** ramka pokazuje najniższą cenę, jaką widział sam program, i od kiedy ją śledzi. Nie twierdzi, że to najniższa w historii.
- **Do ustawienia:** wyłącz to w programie lub w rozszerzeniu, pokazuj też przy własnych grach i wybierz, jak blisko najniższej ceny ramka ma być zielona.
- **Ile są warte przedmioty (3.6.4):** w wyszukiwarce rynku i w twoim ekwipunku mała etykieta na każdym przedmiocie pokazuje, ile dostaniesz za niego po opłatach i ile sztuk masz. Wartości pochodzą z tego, co program już wie, więc pełna strona nie kosztuje Steam ani jednego zapytania. „≈” oznacza przybliżoną wartość z listy całego rynku.
- **Przedmiot, którego strona jest otwarta:** cena, kwota po opłatach, ile sztuk masz, zmiana w ciągu 30 dni i roku, zakres z ostatniego roku i sprzedaż z ostatnich 24 godzin.
- **Twój ekwipunek:** strona ekwipunku pokazuje, ile masz przedmiotów i ile przyniosą po opłatach.
- **Odznaki:** na stronie odznaki jedno kliknięcie pobiera koszt brakujących kart do następnego i do najwyższego poziomu. Kolejny przycisk otwiera stronę zakupu Steam z tymi kartami.
- **Tylko podgląd:** rozszerzenie nigdy niczego nie kupuje, nie sprzedaje ani nie potwierdza, robisz to samodzielnie na Steam. Każdą część można wyłączyć, a ty wybierasz, jaką kwotę pokazują etykiety i od jakiej kwoty się pojawiają.
- **Ikona w przeglądarce:** pokazuje, ile gier działa. Po kliknięciu widzisz je, zatrzymujesz pojedyncze oraz uruchamiasz lub zatrzymujesz czas gry.
- **Jak ją zdobyć:** Ustawienia → Rozszerzenie przeglądarki → „Skonfiguruj rozszerzenie” pokazuje trzy kroki. Działa w Chrome, Edge, Brave, Opera, Vivaldi i Firefox. Nie ma jej jeszcze w sklepach przeglądarek, więc wczytujesz ją z folderu; po aktualizacji programu odnawia się sama. Firefox zapomina ją po zamknięciu.
- **Prywatność:** rozmawia tylko z programem na tym samym komputerze, własnym kluczem. Nie widzi haseł ani logowania do Steam i nie może odblokować osiągnięć. Jeśli chcesz, może tylko patrzeć.

## 🔤 Czcionka do wyboru: 60 w zestawie, ponad 1800 kolejnych na kliknięcie (3.6.1)

- **Każda część ma swoją czcionkę:** w „Wygląd” → „Czcionki” wybierasz, czym pisany jest tekst, nagłówki, listy i kod. Okno zmienia się od razu, a jedno kliknięcie przywraca zwykłą czcionkę.
- **Lista, która udźwignie tysiące:** każda nazwa jest napisana własną czcionką, nawet przed wczytaniem. Szukaj, filtruj według rodzaju, pochodzenia i pisma i wypróbuj własne zdanie w dowolnym rozmiarze.
- **Wczytuj tylko to, co ci się podoba:** 60 rodzin jest w zestawie. Ponad 1800 wolnych z Google Fonts wczytasz pojedynczo przyciskiem „Wczytaj”, zawsze sprawdzone i z licencją.
- **Własna kolekcja:** przez „Własne foldery” wskazujesz programowi swoje foldery z czcionkami. Są tylko odczytywane, nic się w nich nie zmienia ani nie kopiuje.
- **Żadnych pustych kwadracików:** czego czcionka nie umie napisać, na przykład po arabsku, w hindi czy po japońsku, pisze inna, odpowiednia. Dla 19 pism dołączone są małe czcionki Noto, gdyby twój system ich nie miał.

## 🎲 Kostka czcionek: inna czcionka co kilka minut, godzin, dni, tygodni lub miesięcy (3.6.6)

- **Niespodzianka według planu:** z opcją „Zmieniaj czcionkę losowo” w „Czcionki” okno losuje nową czcionkę co 20 minut, co 3 dni albo raz w miesiącu, jak wolisz. Fabrycznie jest to wyłączone.
- **Twoje zasady:** wybierasz, które czcionki biorą udział (dołączone, ulubione, te na tym komputerze albo wszystkie), jakie rodzaje i czy zmienia się wszystko, tylko nagłówki, czy każda część osobno. Żadna nie wraca, zanim nie wystąpią wszystkie.
- **Zawsze jest droga powrotna:** „Przywróć moją czcionkę” w powiadomieniu, w menu zasobnika albo Ctrl+Shift+F od razu przywraca twoją czcionkę. Te przyciski są zawsze pisane zwykłą czcionką, nawet gdy kostka wylosuje hieroglify.
- **Nie przeszkadza:** biorą udział tylko czcionki, które potrafią zapisać twój język, nic nie jest pobierane z internetu, a zmiana czeka, gdy piszesz, przewijasz lub odpowiadasz na pytanie. Idlowanie niczego nie zauważa.
- **Sprawdzaj czcionki na własnym tekście:** w „Czcionki” twój tekst próbny może być w każdym wierszu listy („Także na liście”), a do tego są gotowe próbki liter i znaków podobnych, jak 0 i O. Najlepsze dostają gwiazdkę.
- **Osobne strony:** ustawienia kończą się teraz stroną „Czcionki”, a pod nią „Języki”. Języki pobierasz i usuwasz od razu tam, bez dodatkowego okna, a dialekty dostaną własną listę.
