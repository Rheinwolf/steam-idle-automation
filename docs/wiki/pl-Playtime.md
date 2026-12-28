# Czas gry ⏱

## Czas gry składa się z bloków, na własnej stronie (3.1.7)

Plan składa się z bloków, które działają po kolei. Każdy blok mówi, które gry, jak długo i w jakiej kolejności.

- **Które gry?** Wszystkie gry / Płatne gry / Darmowe gry
- **Jak długo?** Stałe: aż każda gra ma … godzin / Losowo: każda gra ma własne godziny od … do … / Każda gra … godzin, bez względu na stan / Aż cena za godzinę będzie dość niska / Cena za godzinę, stałe dla gier bez ceny / Tyle, ile trwa ukończenie gry / Tylko kilka minut, by żadna nie była „nigdy nieuruchomiona” / Aż zatrzymam
- **A potem?** Następny blok dopiero, gdy wszystkie skończą / Następny blok od razu zajmuje wolne miejsca

- **Bloki zamiast długiej listy ustawień:** co działa, jak długo i w jakiej kolejności, ustawiasz teraz na samej stronie Czas gry. Plan składa się z bloków, które działają po kolei, na przykład: najpierw płatne gry do 36–384 godzin, potem wszystkie darmowe do 10 godzin. Możesz zachować kilka planów i przełączać się między nimi.
- **Losowe godziny, które wyglądają prawdziwie:** każda gra dostaje własny cel między dwiema liczbami, które wybierasz, od 1 minuty do 1 miliona godzin. Losuje mała sieć neuronowa, która uczyła się na prawdziwych czasach gry: większość gier zostaje blisko dolnej granicy, a kilka staje się ulubionymi. Zna też zwykły czas gry 4623 gier. Wszystko jest w programie, o nic nie pyta w internecie.
- **Nowa kolejność:** najpierw największy postęp, liczony w procentach celu.
- **Twoje ustawienia przenoszą się same:** pierwsze uruchomienie zamienia je w plan, który robi to samo co dotąd. Stary plik zostaje obok jako `config.before-plans.json`. Każde konto Steam ma własne kości.
- **Android i iPhone:** te same bloki otwierasz na stronie Czas gry w aplikacji.

## Ukrywanie pojedynczych gier na wszystkich listach (3.2.2)

- **Z oczu:** kliknij grę prawym przyciskiem i wybierz „Ukryj grę”. Zniknie z list, a przez kilka sekund jedno kliknięcie ją przywróci. Wiersz pod listą mówi, ile gier jest ukrytych, i otwiera stronę, na której ukryjesz lub pokażesz wiele naraz.
- **Działa dalej:** ukryta gra nadal nabija godziny i nadal liczy się w sumach. Tym różni się od listy wykluczeń, która zatrzymuje grę, ale wciąż ją pokazuje.
- **Ty decydujesz:** ukrywaj tylko w niektórych miejscach (czas gry i osiągnięcia; statystyki, raporty i narzędzia; zapisy gier, zrzuty ekranu i Warsztat; telefon, głos i AI), pokazuj ukrytą grę, dopóki działa, zostaw ukryte gry całkiem w spokoju albo wyłącz je z sum. Każde konto Steam ma własne ukryte gry.
- **Android i iPhone:** dotknij gry, a potem „Ukryj grę”. Strona *Listy* pokazuje, ile jest ukrytych, i przywraca jedną lub wszystkie.

## Jak to działa

Dla każdej gry program uruchamia mały, niewidoczny proces pomocniczy. Mówi on Steam przez bibliotekę Steam „jestem grą 12345” – Steam pokazuje grę jako *uruchomioną* i liczy czas gry. Prawdziwa gra nigdy się nie uruchamia, nic się nie pobiera, gra nie musi być nawet zainstalowana.

Jak kurtka na krześle w kawiarni: miejsce liczy się jako zajęte, choć nikt nie je.

## Które gry są uruchamiane?

Kolejka zawiera całą bibliotekę – kupione gry, darmowe licencje, zainstalowane aplikacje/narzędzia i ręcznie dodane AppID – **oprócz**:

- gier, które osiągnęły już **docelowy czas gry**,
- gier z **listy wykluczeń** (domyślnie anty-cheat/multiplayer),
- gier, które wciąż można **zwrócić** (ochrona zwrotu, patrz niżej),
- gier pominiętych prawym kliknięciem.

- **Karty nad listą czasu gry:** *Wszystkie*, *Otwarte*, *Gotowe* i *Pominięte*, każda z liczbą gier, tak jak w Osiągnięciach i Free Packages.
- **Zawsze na żywo:** gra, która osiągnie cel, sama przechodzi z *Otwarte* do *Gotowe*. Wybrana kolejność zostaje, a czas gry i osiągnięcia pamiętają każde swoją kartę.

## Cel i limity

| Ustawienie | Znaczenie |
|---|---|
| Docelowy czas (`skip_above_hours`) | każda gra działa, aż ma tyle godzin (plus ~6 minut zapasu), potem się zatrzymuje. `0` = brak celu |
| Godzin na grę (`hours_per_game`) | górny limit jednej sesji, `0` = brak |
| Jednocześnie (`max_parallel`) | 1–32, domyślnie 30 |
| Kolejność (`playtime_order`) | najmniej pozostałych godzin najpierw (domyślnie), najwięcej, nazwa A–Z / Z–A, losowo |
| Tryb celu (`target_mode`) | `hours` = jeden stały cel, `price` = dla każdej gry, aż **cena za godzinę** osiągnie cel (od 0.8.3) |

**Cena za godzinę (0.8.3):** gra za 0,49 € działa, aż 0,49 € ÷ godziny zaokrągli się do 0,00 € → 98 h. Górny limit (`price_max_hours`) chroni przed tysiącami godzin dla drogich gier. Źródła cen: zwykła cena Steam, aktualna cena, najniższa cena w historii (IsThereAnyDeal, własny darmowy klucz) albo twoje własne ceny (prawy klik › *Ustaw moją cenę* lub import CSV).

**Łączony (1.0.8):** `target_mode` = `combo` uruchamia gry z ceną do celu ceny za godzinę, a wszystko bez ceny (gry darmowe, aplikacje, narzędzia) do stałego docelowego czasu gry. Przy docelowym czasie 0 działają tylko gry z ceną.

**Idle tak długo, jak trwa ukończenie gry (1.6.4, `target_mode` = `beat`):** Każda gra działa, aż osiągnie czas potrzebny do jej ukończenia: fabuła, fabuła z dodatkami albo 100 %. Można to dopasować procentem, dodatkowymi godzinami oraz dolną i górną granicą. Z IGDB, bazy gier Twitcha, z twoim własnym darmowym kluczem, albo od ciebie: prawy przycisk myszy na grze lub import CSV. Własne czasy zawsze wygrywają. HowLongToBeat nie pozwala programom odczytywać swoich czasów, dlatego menu prawego przycisku tylko otwiera jego wyszukiwarkę w przeglądarce.

**Zmiana na żywo (1.0.8):** wszystkie cztery rodzaje celu (stały czas, bez końca przy obu wartościach 0, cena za godzinę, łączony) można przełączać w trakcie Playtime; program najpierw pyta, a potem restartuje tylko uruchomione gry, którym zmienia się pozostały czas.

## Wspólne miejsca (czas gry + osiągnięcia) (1.6.6)

Czas gry zajmuje wszystkie miejsca. Gdy czekają gry z nowymi osiągnięciami, wstrzymywanych jest tyle gier, ile trzeba, osiągnięcia są odblokowywane, a miejsce wraca. Oba tryby muszą działać.

- **Domyślnie wyłączone, wszystko można ustawić:** liczba miejsc, która gra ustępuje (domyślnie najdalsza od celu), od ilu czekających gier, ochrona gier prawie ukończonych, po jakim czasie miejsce wraca oraz osobny limit dla powolnego odblokowywania. Kilka gier z osiągnięciami naraz pożycza tyle samo miejsc. Wstrzymane gry ruszają pierwsze (`slot_share*` w `config.json`).
- Jeśli czekająca gra sama właśnie działa, używa własnego miejsca.
- Wszystkie 32 miejsca są zajęte: gra, którą uruchomisz samodzielnie, nie naliczy czasu. Zmniejsz liczbę lub włącz wstrzymanie podczas własnej gry.

### Właściwa gra zwalnia miejsce dla osiągnięć (2.2.7)

- **Prawie ukończona gra już nie czeka:** dopóki czas gry użycza miejsc osiągnięciom, wstrzymywana jest teraz zawsze gra najbardziej oddalona od celu. Po ponownym uruchomieniu, na przykład z powodu aktualizacji, gra, której brakowało kilku minut, mogła czekać, a gra z wieloma godzinami do celu działała dalej. Teraz te dwie zamieniają się miejscami, a wstrzymana gra rusza jako pierwsza, gdy tylko zwolni się miejsce. Gry uruchomione ręcznie zachowują swoje miejsce.
- **Ustawienie domyślne dla wszystkich:** *Najdalej od celu* to domyślny wybór gry, która zwalnia miejsce, także w nowych instalacjach. Jeśli w ustawieniach wybrano inną grę lub inną kolejność, tak zostaje i nic nie jest zamieniane.

## Playlisty i tylko płatne gry (2.0.8)

Playlista mieści do 32 ulubionych gier. Jeden przycisk je uruchamia i działają, dopóki ich nie zatrzymasz. Steam nie liczy więcej niż 32 gier naraz.

- **Playlisty:** włóż do 32 ulubionych gier na listę z własną nazwą, naciśnij jeden przycisk, a będą działać, dopóki ich nie zatrzymasz. List może być dowolnie wiele; kliknięcie gry prawym przyciskiem dodaje ją do jednej z nich.
- **Tylko płatne gry:** czas gry obejmuje wtedy tylko gry, które mają cenę, na Steam lub wpisaną przez ciebie. Darmowe gry, tytuły bez ceny i gry pożyczone od rodziny zostają na zewnątrz.
- **Ty decydujesz:** zamiast działać do zatrzymania, lista może też dojść do określonej liczby godzin na grę. Kolejność, liczbę gier naraz i listę wykluczeń ustawiasz osobno dla każdej listy. Możesz przełączać także wtedy, gdy gry działają.
- **Co działa:** *Cała biblioteka* / *Tylko płatne gry* / *Playlisty* → *Edytuj playlisty …* → *Uruchom teraz*
- **Jak długo:**
  - aż zatrzymasz
  - aż każda gra będzie mieć X h
  - X h na grę, potem koniec
  - cel z ustawień
- **Uruchamiaj też gry z listy wykluczeń:** Uwaga: na tej liście są gry online z ochroną przed oszustwami, np. Counter-Strike 2. Pozostają wyłączone, chyba że zdecydujesz inaczej.

## Darmowe i płatne gry jedne po drugich, a pierwszą listę wybierasz sam (3.0.3)

- **Dwie tabele jedna nad drugą:** w „Co działa” są teraz „Najpierw darmowe, potem płatne gry” i „Najpierw płatne, potem darmowe gry”. Każdy rodzaj ma własną tabelę i nigdy się nie mieszają. Dolna rusza dopiero, gdy górna się skończy. Wybrana kolejność, na przykład najpierw najbliżej celu, obowiązuje w każdej tabeli.
- **Tylko jeden rodzaj:** „Tylko darmowe gry” to nowość, obok „Tylko płatne gry”.
- **Każda gra przez kilka minut:** żadna gra nie zostaje „nigdy nieuruchomiona”. Każda działa, aż będzie mieć 5 minut, potem rusza następna. Minuty ustawiasz sam (od 1 do 600) w Ustawienia → Czas gry; działa też tylko dla darmowych lub płatnych gier albo jeden rodzaj po drugim.
- **Od razu właściwa lista:** Ustawienia → Ogólne → „Pierwsza lista widoku” określa, która karta jest wybrana po przejściu do czasu gry, osiągnięć lub darmowych pakietów. Domyślnie „Wszystkie”, a z „Otwarte” nie trzeba już przełączać. Każdy widok może mieć własną, a aplikacja na telefon robi to samo.
- **Własne zasady:** wybierz, gdzie trafiają gry bez ceny i pożyczone od rodziny oraz czy dolna tabela może używać miejsc wolnych w górnej. Linię między tabelami można przesuwać.

## W co dziś zagram? (2.8.0)

Kostka wybiera coś z twojej biblioteki, żebyś dla odmiany zagrał, zamiast tylko nabijać godziny. Ty decydujesz, co może wypaść.

- **Decyduje kostka:** nowy przycisk na stronie Czas gry losuje od jednej do sześciu gier i pokazuje obraz, godziny, czas przejścia i recenzje. Stamtąd grasz lub instalujesz, otwierasz stronę sklepu, idlujesz albo dodajesz grę do playlisty. „Nigdy więcej” wyklucza grę na stałe.
- **Liczy się tylko prawdziwe granie:** czas nabity przez ten program jest odejmowany. Gra ze 100 godzinami idlowania, której nigdy nie widziano na oczy, nadal jest „nigdy naprawdę niegrana”.
- **Kostkę fałszujesz ty:** gry nowe, zaczęte lub zapomniane, samemu lub razem, gatunek, czas przejścia, recenzje, zainstalowane lub nie. W „Zaawansowane” jest to, co wypada częściej, jak długo propozycja nie wraca, i własne warunki jak w regułach kolekcji.
- **Warto wiedzieć:** czasy przejścia wymagają własnego darmowego klucza IGDB. Gry bez pełnych danych biorą udział tylko na życzenie. Odjąć można tylko sesje zapisane przez ten program, nie przez inne narzędzia.

## Tryb samozniszczenia (2.6.6)

- **Cała biblioteka za jednym razem, i to naprawdę:** *Czas gry → Co działa → Tryb samozniszczenia* albo czerwony przycisk na pierwszej stronie aplikacji na telefon. Ogniście czerwone ostrzeżenie pokazuje, ile to u ciebie gier, a „Start” jest zablokowany przez co najmniej 120 sekund, na komputerze i na telefonie. Czas mierzy sam komputer.
- **Dziennik, który przeżyje awarię:** każdy wiersz trafia od razu na dysk: każda uruchomiona gra, a co sekundę pamięć, procesor i uchwyty. Po awarii aplikacja pokazuje, jak długo wytrzymał komputer, ile gier działało i która była ostatnia.
- **Siatka bezpieczeństwa:** przed startem aplikacja kopiuje ustawienia, listy i bazy danych. „Zatrzymaj wszystko” działa zawsze, także z telefonu. Po awarii, restarcie lub aktualizacji tryb nigdy nie rusza ani nie wznawia się sam i nie odblokowuje osiągnięć.
- To nie jest symulacja. Czas gry być może zostanie zapisany, ale komputer może się zawiesić lub paść z niebieskim ekranem. Zapisz wszystko i zamknij inne programy, ZANIM zaczniesz. Wiadomo, że Steam liczy 32 gry naraz. Czy liczy więcej, nie jest dowiedzione. Gry wykluczone, pożyczone i takie, które można jeszcze zwrócić, nie biorą udziału.

### Tryb samozniszczenia: zainstalowane gry naprawdę, a żaden telefon go nie uruchomi (3.0.2)

- **Teraz także naprawdę:** w „Rodzaj samozniszczenia” wybierasz, co się uruchamia: „Cała biblioteka w idle” (jak dotąd), „Wszystkie zainstalowane gry, naprawdę” albo „Oba: zainstalowane naprawdę, reszta w idle”. Prawdziwe gry otwierają się z oknami, grafiką i dźwiękiem. Zatrzymanie je zamyka, w razie potrzeby siłą: niezapisany postęp przepada.
- **Żaden telefon nie może go uruchomić, nawet telefon administratora:** tak jest domyślnie. Zamiast czerwonego ostrzeżenia telefon pokazuje zieloną stronę: „Uff, masz szczęście! Nie możesz uruchomić tego trybu zdalnie. Twój komputer żyje dalej.” Zezwolić może tylko komputer, opcją „Telefony mogą uruchamiać ten tryb”. Zatrzymanie działa zawsze.
- **Jeśli zezwolisz, ostrzegają oba:** czerwone ostrzeżenie na telefonie zostaje bez zmian. Komputer też je pokazuje, z nazwą telefonu, licznikiem i przyciskiem „Rozbrój”.
- „Naprawdę” oznacza: Steam uruchamia grę, jakbyś kliknął Graj. Programy, narzędzia, gry wymagające aktualizacji i wszystko, co wykluczają zabezpieczenia, nie biorą udziału. Gry z innym launcherem być może trzeba zamknąć samemu.

## Sam uruchamiasz 33. grę (1.9.9)

- **Sam uruchamiasz 33. grę:** Steam liczy najwyżej 32 gry naraz. Gdy idle zajmuje wszystkie, a ty uruchomisz jeszcze jedną, informują cię o tym teraz powiadomienie Windows, aplikacja w telefonie i dziennik, bo twoja własna gra może nie dostać czasu gry.
- **Zwolnienie miejsca (opcjonalnie):** jeśli chcesz, miejsce zwalnia gra w idle najdalsza od swojego celu. Zachowuje godziny i działa dalej, gdy tylko zamkniesz swoją grę. Która gra ustępuje, od ilu gier, jak szybko i jak często dostajesz komunikat: wszystko można ustawić.
- Steam liczy najwyżej 32 gry naraz, więc twoja własna gra może nie dostać czasu gry. Przy grach pełnoekranowych Windows może wstrzymać komunikaty; znajdziesz je w centrum powiadomień.
- „Wstrzymaj, gdy sam gram” jest włączone: wtedy i tak zatrzymują się wszystkie gry w idle.

### Zostają 32 gry, gdy sam uruchomisz jedną (2.1.7)

- **Miejsce zwalnia się samo:** gdy uruchomisz grę, a wszystkie 32 miejsca są zajęte, gra w idle najdalsza od celu sama ustępuje miejsca, zwykle w kilka sekund. Twoja gra i gry w idle to razem znowu 32, a lista to pokazuje. Gdy zamkniesz swoją grę, gra w idle działa dalej ze swoimi godzinami. Jeśli „Wstrzymaj, gdy sam gram” jest włączone, jak dotąd zatrzymują się wszystkie gry w idle.
- **Twoje ustawienia też się zmienią:** dotąd program tylko powiadamiał, chyba że to zmieniono. Przy pierwszym uruchomieniu każda instalacja jednorazowo przechodzi na zwalnianie miejsca. Jeśli wolisz tylko komunikat, wybierz w ustawieniach *Tylko powiadom*; ten wybór już zostanie.
- **Bez 33 gier po aktualizacji:** po ponownym uruchomieniu z powodu aktualizacji czas gry oddawał innej grze miejsce wciąż działającej gry z osiągnięciami i przez chwilę działały 33. Gry, które działają dalej podczas aktualizacji, zachowują teraz swoje miejsca.

## Gry z rodziny Steam (1.6.9)

- **Widać, czyja jest gra:** gry pożyczone od rodziny Steam pojawiają się teraz w bibliotece razem z właścicielem. Tabela pokazuje, kto ile posiada, udostępnia i pożycza oraz w które twoje gry rodzina nie może grać i dlaczego.
- **Idle pożyczonych gier jest domyślnie wyłączony:** działająca pożyczona gra zajmuje egzemplarz rodziny. Po włączeniu program nie rusza gier, w które inni grali w ostatnich 14 dniach, chyba że jakiś egzemplarz jest wolny. Dni, egzemplarze, liczbę gier naraz i pomijanych członków można ustawić, a osiągnięcia mają własny przełącznik (`family_*` w `config.json`).
- **Zmienione działanie:** zainstalowane pożyczone gry działały dotąd niezauważenie. Teraz czekają na twoją zgodę. Pojedynczą grę zawsze można uruchomić ręcznie.
- **Tylko odczyt:** program nikogo nie zaprasza, nikogo nie usuwa i niczego nie zatwierdza. Potrzebuje logowania do Steam, a Steam nie podaje, kto właśnie gra. Na razie sprawdzone tylko z udawanymi odpowiedziami, nie z prawdziwą rodziną.
- Osiągnięcia i czas gry liczą się na twoje konto, nie właściciela. Omijaj gry wieloosobowe z systemem anti-cheat: blokada dotyka też właściciela.
- Liczą się egzemplarze: jeśli rodzina ma ich więcej, niż inni ostatnio używali, jeden jest wolny i gra może działać.

## W trakcie działania

- Lista pokazuje każdą grę z *godziny teraz / cel*, pozostałym czasem i stanem (działa, czeka, gotowe).
- **Automatyczne odświeżanie** (domyślnie co 3 minuty) przeładowuje bibliotekę – nowo odebrane gry dołączają same.
- **Czuwanie:** gdy wszystko jest gotowe, program czeka na nowe gry zamiast kończyć (`watch_for_new_games`).
- **Pauza, gdy grasz** (0.7.2): jeśli sam uruchomisz prawdziwą grę, idle się wstrzyma i potem wznowi.
- **Granie na innym urządzeniu** (1.5.2): Idle wstrzymuje się, gdy gra działa na Twoim Steam Decku, laptopie lub drugim komputerze, i rusza dalej dwie minuty po jej zamknięciu. Gry idlowane przez ten program nigdy się nie liczą, choć Steam też pokazuje je jako „w grze”.
- **Prawy klik** na grze: uruchom tylko tę, pomiń, otwórz stronę sklepu, skopiuj AppID, ustaw własną cenę.

## Czujka: pilnowanie czasu gry (1.9.4)

- **Sama to zauważa:** co 10 minut aplikacja pyta Steam o jego własne godziny. Daje znać, gdy przez dwie godziny nic nie przybywa mimo działających gier, gdy pojedyncze gry nic nie dostają albo gdy różnica względem Steam przekracza 3 godziny. Wiadomość trafia do dziennika, na komputer i na telefon, a potem przychodzi odwołanie alarmu.
- **Prawie bez fałszywych alarmów:** Steam często podaje dane z opóźnieniem. Dlatego liczy się tylko prawdziwy czas działania, potrzeba kilku podejrzanych kontroli z rzędu, pauza, uśpiony komputer lub brak odpowiedzi Steam zaczynają czekanie od nowa, a aplikacja uczy się zwykłego opóźnienia Steam.
- **Twój wybór:** wszystkie limity są w ustawieniach pod „Czujka”. Potrzebny jest klucz Steam Web API; gier pożyczonych z rodziny nie da się sprawdzić.

### Czujka: ile brakuje, dlaczego i jak to naprawić (2.8.6)

- **Koniec z „coś się nie zgadza”:** czujka wymienia każdą dotkniętą grę, z godzinami w aplikacji, godzinami w Steam, różnicą między nimi i chwilą, od której Steam już nie liczy. Poniżej jest prawdopodobna przyczyna, na przykład przerwa w internecie z godzinami, na komputerze i na telefonie.
- **Naprawa jednym dotknięciem:** „Uruchom grę ponownie” zamyka grę, uruchamia ją ponownie i nadrabia brakujący czas. Z opcją „Naprawiaj automatycznie” aplikacja robi to sama, najwyżej dwa razy na grę; potem mówi, co jeszcze pomaga. Jedno i drugie można wyłączyć, a strona pokazuje, co naprawiono i czy Steam znów liczy.
- **Wcześniejszy alarm:** aktualizacja aplikacji nie rozpoczyna już czekania od nowa. Przy zakończonej grze wystarczy 30 brakujących minut zamiast trzech godzin. Obie granice są w ustawieniach.

## Awaria internetu: działaj dalej, potem porównaj (2.5.1)

- **Zachowuje spokój:** Gdy internet zniknie, aplikacja to zauważa, zamiast narzekać. Gry i osiągnięcia działają dalej, czeka tylko Free Packages. Raz na minutę (do ustawienia, 1–60) sprawdza, czy internet wrócił.
- **Lista kontrolna potem:** Gdy komputer jest znów online, aplikacja porównuje ze Steam, czy dotarły czas gry i osiągnięcia, i nadrabia to, czego brakuje. Mierzy, zamiast obiecywać: Valve dokumentuje, że osiągnięcia są wysyłane później, ale o czasie gry nie mówi nic.
- **Tablica na telefonie:** Przy następnym otwarciu aplikacji na telefonie jeden raz pojawi się tablica: jak długo komputera nie było, co działało dalej i co dotarło. Wiadomość powie, kiedy komputer wrócił i jak skończyło się porównanie.
- **Koniec fałszywego alarmu:** Podczas awarii aplikacja brała własne połączenie testowe za grę uruchomioną przez ciebie („Spacewar”) i co minutę uruchamiała ponownie inną grę.

### Odhaczanie awarii internetu, ich historia i wszystkie adresy IP (2.8.5)

- **Odhaczone znaczy znika:** komunikat o awarii ma przycisk „Oznacz jako przeczytane”. Potem znika z przeglądu, na komputerze i na każdym telefonie. Wcześniej wisiał przez cały dzień.
- **Historia awarii:** komputer zapisuje, kiedy nie było internetu, jak długo i czy potem wszystko dotarło do Steam. Komputer i telefon pokazują to w „Internet i adresy IP”, z liczbą, łącznym czasem i najdłuższą awarią. Jak długo ją trzymać, czy liczyć krótkie awarie i czy w ogóle zapisywać, decydujesz ty (*Ustawienia → Pamięć podręczna*).
- **Które urządzenie ma jaki adres IP:** ta sama strona podaje adresy komputera i telefonów: sieć domowa, sieć komórkowa, VPN i adres widoczny w internecie wraz z krajem. Dotknięcie kopiuje. Adres w internecie podaje Cloudflare; można to wyłączyć.

## Ochrona

- **Ochrona zwrotu** (0.6.3): gry kupione mniej niż 14 dni temu **i** grane krócej niż 2 godziny pozostają nietknięte – idle nigdy nie odbierze ci prawa do zwrotu.
- **Lista wykluczeń:** gry z anty-cheatem nigdy nie są uruchamiane.
- Steam pozwala na 32 gry jednocześnie na konto; program nigdy tego nie przekracza.

## Uśpienie komputera (2.7.9)

Komputer nie zaśnie sam, dopóki coś działa. Gdy wszystko się skończy, może na życzenie pójść spać.

- **Koniec z przysypianiem:** dopóki działają czas gry, osiągnięcia, darmowe pakiety lub karty, komputer nie zaśnie sam. Ekran może zgasnąć, a gdy praca się skończy, komputer może spać jak zwykle. Na baterii to jest wyłączone.
- **Sprzedaż też się liczy (3.2.8):** dopóki twój ekwipunek jest wystawiany na rynku, komputer również nie zasypia ani się nie wyłącza.
- **A potem na życzenie gasimy światło:** gdy wszystko się skończy, komputer może się uśpić, zahibernować lub wyłączyć. Domyślnie wyłączone (*Ustawienia → Uśpienie komputera*); po jednym razie opcja sama się wyłącza, chyba że chcesz tego za każdym razem.
- **Nic nie przepada:** najpierw przez 10 minut nikt nie może dotykać myszy i klawiatury, potem okno przed wszystkim odlicza 2 minuty: anuluj, później lub teraz. Żaden program nie jest zamykany na siłę; przy niezapisanej pracy Windows pyta, a komputer zostaje włączony.
- **Z wyczuciem:** czeka, gdy grasz, gdy inny program nie pozwala zasnąć (film, pobieranie) i, jeśli chcesz, na określone godziny. To, co zatrzymasz samodzielnie, nie liczy się jako skończone. „Zatrzymaj wszystko” w telefonie też to anuluje.
- **Warto wiedzieć:** zamknięcie pokrywy lub ręczne uśpienie działa zawsze. W Linuksie wyłączanie działa tylko w GNOME i KDE, bo inne pulpity nie pytają najpierw otwartych programów; macOS nie ma hibernacji.

## Niewidoczny dla znajomych (3.2.9)

- Gdy gry nabijają czas, Steam pokazuje cię znajomym jako offline. Potem wraca twój poprzedni status. Profil się nie zmienia: godziny i ostatnio uruchamiane gry są tam nadal widoczne, zgodnie z ustawieniami prywatności.
- **Ukrycie jeszcze przed startem pierwszej gry:** najpierw zmienia się twój status, potem ruszają gry. Po ostatniej grze wraca poprzedni status, nawet jeśli program w międzyczasie się zawiesił lub został zamknięty.
- **Wyłączone, dopóki tego nie włączysz:** *Ustawienia → Niewidoczny dla znajomych*. Wybierasz niewidoczny lub offline, status po zakończeniu, dla których trybów i w jakich godzinach. Status zmieniony przez ciebie pozostaje.
- „Jak wcześniej” działa tylko, gdy Steam poda programowi twój status. Jeśli nie, nic nie zostanie ukryte, a dziennik o tym powie. Stały status działa zawsze.
- **Także na Androidzie i iPhonie:** strony czasu gry i osiągnięć pokazują, czy jesteś ukryty, a „Pokaż mnie teraz” lub „Ukryj mnie znowu” zmienia to na czas tej sesji. Wszystkie ustawienia są też w telefonie.
- W przeciwnym razie pierwsza gra czeka najwyżej 12 sekund i rusza nawet, gdy Steam nie współpracuje. (*Uruchamiaj gry dopiero, gdy jestem ukryty*)

## Zapłacone ceny (3.3.0)

- Czyta twoją historię zakupów w Steam, dzięki czemu cena za godzinę liczy się z tego, co naprawdę zapłacono. Potrzebne jest logowanie webowe (sessionid i steamLoginSecure). Program tylko czyta: niczego nie kupuje ani nie zwraca, a lista zostaje na tym PC.
- **Cena za godzinę liczy wreszcie twoje pieniądze:** wybierz „Co naprawdę zapłacono (historia zakupów)” jako źródło cen, a cel i statystyki użyją tego, co zapłaciłeś na wyprzedaży, zamiast pełnej ceny. Jeśli program nie rozpozna nazwy, raz mówisz mu, która to gra.
- Steam pokazuje tylko sumę koszyka. Program ją dzieli i oznacza takie ceny jako szacunek (≈).
- **Zwroty pod kontrolą:** Steam przyjmuje grę z powrotem w ciągu 14 dni i przy mniej niż 2 godzinach gry. Lista pokazuje ostatni dzień, a program daje znać, zanim minie albo gdy taka gra wyraźnie staniała. Decydujesz i klikasz w Steam samodzielnie.
- **Także na Androidzie i iPhonie:** strona „Zapłacone ceny” w bibliotece pokazuje sumy, zakupy i terminy, z wyszukiwaniem i filtrami. Widzą ją tylko telefony administratora, dopóki nie wybierzesz inaczej na PC, a telefon niczego nie zapisuje.

## Ile prądu kosztuje idlowanie (3.0.9)

- **Zwykła kwota zamiast przeczucia:** strona statystyk na PC i strona czasu gry na telefonie pokazują, ile idlowanie kosztuje dziś, w 7 dni, w tym miesiącu, w tym roku i łącznie. Liczą się też godziny już zapisane. Wiele gier naraz to nadal jeden PC, więc jego prąd liczony jest tylko raz.
- **Szacunek, i tak jest to opisane:** program nie może zmierzyć poboru mocy. Zaczyna od typowych wartości (60 W, 0,373 € za kWh) i mówi o tym, dopóki nie wpiszesz własnych. Po zmianie wartości przeszłość jest przeliczana.
- **Gdy PC i tak jest włączony:** wtedy liczy się tylko kilka dodatkowych watów idlowania, zawsze albo w wybranych godzinach i dniach. Można też podać drugą cenę dla taryfy nocnej, a walut jest 30.

## Jeden przycisk zatrzymuje wszystko (1.9.7)

- **Zatrzymaj wszystko:** jednym kliknięciem kończy całą trwającą pracę: gry, osiągnięcia, Free Packages, karty kolekcjonerskie, wyszukiwania i pobieranie. Program pozostaje otwarty, a automatyczne starty są wstrzymane, dopóki sam czegoś nie uruchomisz.
- **Zatrzymaj wszystko i zakończ:** kończy wszystko bezpiecznie, zapisuje, a potem naprawdę zamyka program razem ze wszystkim, co działa w tle. W przeciwieństwie do X nigdy nie chowa się tylko obok zegara.
- **Twój wybór:** co ma się zatrzymać, czy najpierw pytać, jak długo wstrzymane są automatyczne starty i ile czasu mają gry na zamknięcie. Oba przyciski są też w menu ikony obok zegara.

## 🏆 Łowca rankingów (1.9.5)

- **Łączny czas gry z odliczaniem na żywo:** strona statystyk sumuje offline godziny całej biblioteki i odlicza co do sekundy czas do następnego celu: 10 000, 20 000, 50 000 … albo co 2 000 godzin, jak wolisz. Odliczanie rusza się tylko wtedy, gdy działają gry.
- **Twoje prawdziwe tempo:** program mierzy, ile godzin dziennie naprawdę przybywa, zamiast zakładać 32 gry przez całą dobę. Jeśli twój cel czasu gry zostanie osiągnięty przed kolejnym etapem, mówi o tym. Do tego jest tytuł, od „Nowicjusz” do „Władca zegarów”.
- **Twoje miejsce w Steam Ladder (2.1.2):** z własnym kluczem Steam Ladder widzisz też swoje miejsce na świecie, w regionie i w kraju oraz kogo i kiedy wyprzedzisz jako następnego. Bez klucza cała reszta działa tak samo. Klucz pochodzi z twojego konta na steamladder.com, jest zapisywany w postaci zaszyfrowanej i nie trafia nigdzie indziej. Sam program pyta co 10 minut (można zmienić, 3.0.0), częściej tylko po naciśnięciu przycisku, a obok liczb jest link do steamladder.com.
- **Łowca rankingów: każde następne miejsce, także daleko poza pierwszą setką (2.9.2):** Postęp każdego dnia: aplikacja zapamiętuje twoje miejsce w Steam Ladder przy każdym sprawdzeniu. Obok kraju, regionu i świata widzisz, ile miejsc zyskano od poprzedniego dnia (albo od tygodnia, miesiąca, pierwszego sprawdzenia). Następne miejsca: tabela pokazuje miejsca tuż nad twoim, ile godzin kosztują i kiedy mniej więcej tam dotrzesz. Odstępy, liczbę wierszy i porównanie można ustawić, aż do każdego pojedynczego miejsca. Numery zamiast nazw: Steam Ladder podaje aplikacji nazwy tylko 100 najlepszych. Godziny dla niższych miejsc są najpierw szacowane, a po mniej więcej jednym dniu wynikają z twojego prawdziwego awansu. Aby miejsce naprawdę się zmieniało, aplikacja prosi Steam Ladder o ponowne wczytanie profilu przed sprawdzeniem, najwyżej co 4 godziny; można to wyłączyć.
- **Małe świętowanie, gdy łączny czas gry osiągnie cel, na PC i na telefonie (3.0.7):** 20 000 godzin zdarza się tylko raz: gdy łączny czas gry osiągnie cel, PC i aplikacja na telefonie dają znać. Każdy cel jest świętowany dokładnie raz, także po ponownym uruchomieniu. Jeśli minął do 7 dni przed tą aktualizacją, świętowanie zostanie nadrobione. Nie przeszkadza: mała wiadomość z przyciskiem „Pokaż obraz”, nic więcej. Czeka, dopóki sam grasz, a w nocy do rana. Obraz do udostępnienia: twoje godziny, dni bez przerwy, data i liczba gier, szeroki, kwadratowy lub pionowy. Na PC go zapisujesz lub kopiujesz, na telefonie udostępniasz. Do tego czasu zostaje na twoim urządzeniu. Wszystkie osiągnięte cele są w Osiągnięte cele. Twoje cele: 20 000 godzin to dopiero początek. W Ustawienia → Łowca rankingów → Świętowanie celu wpiszesz ich dowolnie wiele, także z nazwami, albo świętujesz etapy odliczania. Konfetti, ciszę nocną, kolory i zawartość obrazu też można ustawić.
- **Ponowne zapytanie Steam Ladder jednym dotknięciem, na telefonie i na PC (3.0.0):** Przycisk tuż przy liczbach: „Zapytaj Steam Ladder ponownie” jest na telefonie w Łączne godziny i w oknie na PC pod twoimi miejscami. Telefon przekazuje polecenie do PC, klucz zostaje tam. Kraj, region i świat naraz: co 10 minut PC wczytuje wszystkie trzy. Przy następnych miejscach przełączasz się między nimi bez nowego zapytania. Nowe godziny o stałych porach: o 0, 4, 8, 12, 16 i 20 aplikacja prosi Steam Ladder o ponowne odczytanie twojego profilu. Gdy odmówi, próbuje ponownie co minutę. Pierwszy raz czeka na najbliższą z tych pór. Oba odstępy można ustawić. Limit na oku: na dole widać, ile z 1000 zapytań na godzinę zużyła ta aplikacja i od kiedy Steam Ladder może odczytać nowe godziny. Aplikacja liczy własne zapytania, bo Steam Ladder tego nie podaje. Po „zbyt wielu zapytaniach” robi godzinę przerwy.
- **Kalkulator doganiania w rankingu czasu gry jednej gry (3.0.8):** Kiedy kogo wyprzedzisz: wpisz godziny innych graczy, także kilku naraz. Aplikacja pokazuje, jak długo to potrwa i którego dnia będziesz z przodu: jeśli ktoś przestanie, jeśli gra jak dotąd i jeśli gra całą dobę. Twoje własne godziny już tam są. Link zamiast pisania: wklej link do publicznego profilu Steam, a PC pobierze godziny i tempo z ostatnich dwóch tygodni prosto ze Steam. Przy wpisanych godzinach aplikacja obliczy tempo, gdy wpiszesz je ponownie dzień później. Powie też „nigdy”: gra liczy najwyżej 24 godziny na dobę, więc kogoś, kto gra bez przerwy, nie da się dogonić. Aplikacja ostrzega też, gdy twój docelowy czas gry zatrzymałby grę wcześniej. Gdzie to jest: kliknij grę prawym przyciskiem na liście czasu gry → „Dogoń w rankingu …” albo przycisk „Kalkulator pościgu” na stronie statystyk. Telefon pokazuje wynik na stronie gry. Aplikacja nie odczytuje rankingów poszczególnych gier na steamladder.com; otwiera je link.
- **Łowca rankingów: miejsca i godziny na jednej liście, karty z liczbami na górze (3.0.1):** Jedna lista zamiast dwóch: następne miejsca i cele w godzinach są na jednej liście, posortowanej według godzin. Każdy wiersz pokazuje miejsce i godziny obok siebie. Przy celu takim jak 20 000 h widać też, na które miejsce prowadzi (≈ = szacunek). Łatwiej czytać do końca: co drugi wiersz jest cieniowany, a wiersz pod myszą się wyróżnia. Ustawienia → Łowca rankingów → Cieniowanie listy miejsc i celów na przemian oferuje wiersze, kolumny, oba lub nic. Najpierw przegląd: karty z tytułami, łącznym czasem gry, wartością konta i osiągnięciami są teraz nad łowcą rankingów. Można to wyłączyć (Pokazuj karty z liczbami nad łowcą rankingów). Lepszy szacunek: szybki lub wolny awans nie zniekształca już miejsc tuż pod top 100, a każdy wiersz liczy z tempem podanym nad listą.

### Porównanie samych płatnych gier, godziny na żywo na iPhonie (2.4.9)

- **Dwie sumy jedna pod drugą:** Łowca rankingów pokazuje tabelę z całą biblioteką i z samymi płatnymi grami: godziny, gry, co teraz działa, tempo i następny cel. Obie rosną co sekundę.
- **Jeden przełącznik do wszystkiego:** Duża liczba, odliczanie i tabela celów przełączają się między *Wszystko* a *Tylko płatne gry*. Ty decydujesz, czy gry wycofane ze sprzedaży liczą się jako płatne.
- **(2.7.3) Nowy widok łącznego czasu gry: „Liczy się dla Steam”.** Pomija gry, które Steam dopiero poznaje, na komputerze i w aplikacjach na telefon, z własnym odliczaniem i celami. Na telefonie widok zmienia dotknięcie wiersza.
- **(2.7.6) Łączny czas gry z maksymalnie 20 miejscami po przecinku:** od czwartego jest dzielony na godziny, minuty, sekundy, milisekundy i tak dalej aż do attosekundy. Liczy na żywo, na komputerze i w aplikacjach na telefon.
- **Uczciwy żart:** Steam liczy tylko minuty, dalej liczy program. Jego zegar kończy się na nanosekundach. Trzy stopnie poniżej to czysty pokaz i ustawienie o tym mówi.
- **(2.8.4) Odliczanie bez kafelków:** czas do następnego etapu jest teraz zapisany tak jak łączny czas gry, w jednej prostej linii: 3 dni · 21 h · 47 min · 49 s. Cały obszar jest bardziej zwarty.
- **(2.8.4) Dwa cele naraz:** obok następnego etapu biegnie drugie odliczanie do odległego celu, 100 000 godzin, jeśli nie ustawisz inaczej (*Ustawienia → Łowca rankingów → Drugi cel obok, w godzinach*, 0 = wyłączone). W wąskim oknie stoją jedno pod drugim.
- **(2.8.4) Suma w dniach:** pod łącznym czasem gry widać „= łącznie 730,4 dni”. To ten sam czas po przeliczeniu, nic do dodania. Na życzenie jest podzielony na dni, godziny, minuty i sekundy albo wyłączony (*Przelicz poniżej łączny czas gry na dni*).
- **Aplikacja na iPhone'a:** Suma godzin ma dwa miejsca po przecinku i rośnie na żywo, z tym samym przełącznikiem dla płatnych gier.

## Szacowany czas (ETA)

Program uczy się, jak szybko naprawdę pracuje i kiedy twój komputer jest zwykle włączony. Czas zakończenia to prawdziwa data. Najedź na kafelek ETA, aby zobaczyć obliczenia.

**Łączny pozostały czas (wszystkie tryby)** (1.0.7): pasek u góry przeglądu łączy Free Packages, Osiągnięcia i Czas gry. Działają równolegle, więc łączny czas to moment, w którym kończy najwolniejszy tryb – *wąskie gardło* – a nie suma. Odebrane gry są najpierw odblokowywane, a potem idlowane; Osiągnięcia i Czas gry dzielą 32 miejsca Steama. Gdy nic nie działa, pokazuje podgląd zaznaczonych kroków Free Packages.
