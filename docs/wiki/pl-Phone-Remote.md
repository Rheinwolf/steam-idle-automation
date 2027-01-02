# Pilot w telefonie 📱

Steruj programem na komputerze z telefonu – bez chmury, bez konta. Telefon rozmawia bezpośrednio z twoim komputerem.

## Dwa sposoby

| | Strona w przeglądarce | Aplikacja |
|---|---|---|
| Instalacja | nic – otwórz stronę, *Dodaj do ekranu głównego* | `.apk` Android / `.ipa` iPhone z wydania |
| Kilka komputerów | nie | tak |
| Powiadomienia w tle | ograniczone | tak |

## Włączanie (komputer)

*Ustawienia → Pilot w telefonie* (2.8.9)

**1. Włącz**

Oglądaj ten program i steruj nim z telefonu. Trzy kroki i gotowe.

**2. Gdzie chcesz używać telefonu?**

- **Tylko w domu:** Telefon i komputer są w tej samej sieci Wi-Fi. Nic więcej nie trzeba konfigurować.
- **W domu i poza domem:** W domu wszystko nadal działa przez Twoje Wi-Fi. Poza domem dochodzi Twoja własna bezpłatna skrzynka Cloudflare. Telefon parujesz tylko raz, potem sam zmienia drogę.

## Parowanie (telefon)

### Tylko w domu

1. Telefon musi być w tej samej sieci Wi-Fi co ten komputer.  
2. Otwórz aplikację, dotknij „Dodaj komputer” i zeskanuj ten kod QR. Bez aplikacji: zeskanuj go aparatem i otwórz link w przeglądarce.  
3. Jeśli Windows zapyta o zaporę, kliknij „Zezwalaj na dostęp”.  
Robisz to tylko raz na każdy telefon.  

### W domu i poza domem

1. Otwórz aplikację w telefonie. Nieważne, gdzie jesteś, dane komórkowe i VPN nie przeszkadzają.  
2. Dotknij „Dodaj komputer” i zeskanuj ten kod QR.  
Wystarczy raz na każdy telefon. Potem sam zmienia drogę: w domu Twoje Wi-Fi, poza domem Twoja skrzynka.  
Nie pokazuj kodu nikomu innemu, bo wpuszcza telefon.  

## Instalacja aplikacji

- **Android:** pobierz `SteamIdleAutomation-vX.Y.Z-Android.apk`, otwórz, raz zezwól na *Instalowanie nieznanych aplikacji*. Aktualizacje instalują się na starą wersję.
- **iPhone:** pobierz `…-iOS-unsigned.ipa` i zainstaluj przez [Sideloadly](https://sideloadly.io/) z darmowym Apple ID. Apple pozwala takim aplikacjom działać 7 dni; Sideloadly odnawia je, dopóki działa na komputerze.

## Co możesz robić

Przegląd z postępem i pozostałym czasem; start/stop Czasu gry, Osiągnięć i Free Packages; listy z wyszukiwaniem; uruchamianie pojedynczych gier; zmiana liczby gier naraz; czytanie dziennika; powiadomienia (cel osiągnięty, pakiety dodane, przebieg zakończony). Osiągnięcia startują dopiero po potwierdzeniu w telefonie.

**Alarm offline:** jeśli komputer jest nieosiągalny przez 30 minut (15–240, ustawiane dla każdego PC), telefon powiadomi raz i ponownie, gdy wróci.

## Bezpieczeństwo

- **Domyślnie wyłączony.**
- Każde żądanie wymaga kodu parowania; 10 błędnych kodów blokuje adres na minutę. *Nowy kod* rozłącza wszystkie telefony.
- **Szyfrowanie (0.7.7):** HTTPS z certyfikatem, który komputer tworzy sam. Kod QR zawiera jego odcisk, więc aplikacja akceptuje tylko *twój* komputer (pinning) – nikt w tej samej sieci Wi-Fi nie podsłucha. Od 0.8.2 certyfikat jest tworzony sprawdzoną biblioteką `cryptography`/OpenSSL.
- **Nowy certyfikat:** nigdy / przy każdym starcie (domyślnie) / co X dni lub tygodni. Sparowane telefony przejmują go same.
- Przeglądarka ostrzega raz na certyfikat (własnoręcznie podpisany) – to normalne.

## Pozostaje sparowany (1.2.2)

- Kod parowania, hasło parowania, klucz API Steam, klucz IsThereAnyDeal i klucz AI są zapisane **zaszyfrowane** w `config.json` (DPAPI Windows – tylko Twoje konto Windows na tym PC może je otworzyć). Jawne wartości ze starszych wersji są szyfrowane przy pierwszym uruchomieniu. Po ponownym uruchomieniu aplikacji lub PC telefon po prostu łączy się ponownie.
- Aplikacja na telefon trzyma parowania w bezpiecznym magazynie telefonu (Keystore / Keychain).
- **Nowy adres IP?** Aplikacja pyta w sieci domowej o swój PC (po identyfikatorze utworzonym z hasła parowania) i sama przejmuje nowy adres. iPhone: aplikacje instalowane przez sideloading mogą nie móc wysłać tego wyszukiwania – wpisz nowy adres raz.

## Kody jednorazowe (1.2.2)

- Aplikacja nie wysyła już stałego kodu, tylko **8-cyfrowy kod jednorazowy** (TOTP, RFC 6238, HMAC-SHA256), który zmienia się co 30 sekund i powstaje z hasła parowania. Przechwycony kod po pół minucie jest bezwartościowy.
- Nowe parowanie dostaje losowe **hasło o długości 128 znaków**. *🔑 Hasło do kodów jednorazowych …* tworzy nowe lub przyjmuje Twoje (16–128 widocznych znaków). Zmiana rozłącza wszystkie telefony – zeskanuj kod QR ponownie.
- Zegary telefonu i PC mogą się nieco różnić; aplikacja sama to koryguje. Strona w przeglądarce nadal używa kodu parowania.

## Ustawienia aplikacji (1.2.2)

Ikona zębatki w aplikacji: **Ekran startowy** – automatycznie (od razu do PC, gdy wyświetlany jest tylko jeden), zawsze przegląd, ostatnio otwarty PC lub stały PC. **Wyświetlane PC** – ukryj PC, których nie używasz; pozostają sparowane.

## Aplikacja na telefon: od razu do głównego komputera (2.2.4)

- **Listę komputerów można wyłączyć:** Po wyłączeniu aplikacja zawsze otwiera się na głównym komputerze, a strzałka w lewym górnym rogu znika. Pozostałe komputery i dodawanie komputera są wtedy na karcie ustawień. Przełącznik jest na samej górze ustawień aplikacji, przy ekranie startowym; tam też wybiera się główny komputer.
- **Widać drogę połączenia:** Pod nazwą komputera widać teraz, jak połączony jest telefon: sieć domowa, Tailscale lub Cloudflare.

## Aplikacja na telefon: ping i lista zmian (2.2.6)

- **Przycisk Ping:** W przeglądzie, pod kartami. Naciśnij, poczekaj, a pojawią się milisekundy całej drogi z telefonu do komputera i z powrotem oraz użyta droga. Dotknięcie karty pokazuje ostatnie pomiary, co jest mierzone i opcje.
- **Lista zmian w aplikacji:** Dotknij wersji aplikacji w ustawieniach: wszystkie wersje, najnowsza na górze, w twoim języku, z wyszukiwaniem i oznaczeniem wersji na telefonie i na komputerze. Kopia zostaje na telefonie, więc można ją czytać także bez internetu.

## Aplikacja na telefon: historia pingów (2.3.3)

- **Każdy ping jest zapisywany:** Komputer zapisuje każdy pomiar w swojej bazie pamięci podręcznej, a telefon wczytuje stamtąd historię: z doby, tygodnia lub całą. Nowy telefon albo ponownie zainstalowana aplikacja od razu pokazuje stare pomiary. Na komputerze można to wyłączyć lub ustawić, jak długo pingi zostają.
- **Dwa kierunki:** Z telefonu do komputera mierzy telefon, z komputera do telefonu mierzy komputer. Oba to droga tam i z powrotem, bo pomiar w jedną stronę wymagałby dwóch zegarów zgodnych co do milisekundy.

## Aplikacja na telefon: dziennik jako mini terminal (2.4.8)

- **Wczytywanie jak w filmie o hakerach:** Otwórz *Dziennik*, a prawdziwy dziennik komputera przemknie wiersz po wierszu. Każdy wiersz stanu to pomiar: droga do komputera, szyfrowanie, czas odpowiedzi komputera oraz liczba wczytanych wierszy, także w procentach.
- **Zostaje na żywo:** Nowe wiersze same pojawiają się na dole. Przewiń w górę, aby spokojnie poczytać, a jedno dotknięcie wróci do najnowszego wiersza. Cały dziennik można skopiować. Po ponownym uruchomieniu programu komputer pokazuje też ostatnie wiersze sprzed niego.
- **Koniec z błędnym „pusty”:** Strona pisała „Dziennik jest pusty” także wtedy, gdy jeszcze wczytywała lub komputer nie odpowiadał. Teraz mówi, co się dzieje i dlaczego. Na iPhonie tło znów wypełnia całą szerokość.
- **Wszystko do ustawienia:** Prędkość (lub bez pokazu), raz na wizytę lub za każdym razem, zieleń, bursztyn, biel lub kolor aplikacji, liczba wierszy, rozmiar tekstu i zawijanie.

### Dziennik na telefonie działa na żywo i jest tak długi, jak chcesz (2.7.4)

- **W czasie rzeczywistym:** nowy wiersz pojawia się na telefonie w chwili, gdy komputer go zapisuje, także w drodze przez twoją skrzynkę Cloudflare. Dotąd co kilka sekund przychodziły całe paczki wierszy.
- **Tyle wierszy, ile chcesz:** wybierz 100, 200, 500, 1000, 2000, 5000 albo cały plik dziennika, u góry strony dziennika. Wszystko przelatuje przez ekran, a nawet ogromny plik pojawia się szybko.
- **Cały plik dziennika:** telefon pokazuje teraz to, co komputer zapisuje w pliku dziennika, a nie tylko wiersze z okna programu. Możesz wrócić do poprzedniego widoku i wybrać: na żywo, co 3, 5 lub 15 sekund albo tylko ręcznie.
- **Czego potrzeba:** programu na komputerze i aplikacji od tej wersji. Przy starszym programie strona szuka nowych wierszy co 3 sekundy.

### Dziennik nie urywa się już podczas wczytywania (2.8.3)

- **Naprawdę dociera wszystko:** przy „Wszystko” dziennik mógł stanąć po kilku tysiącach wierszy, bo jedna zgubiona odpowiedź kończyła całe wczytywanie. Przez internet mobilny, VPN lub twoją skrzynkę Cloudflare zdarza się to łatwo. Teraz aplikacja sama pyta ponownie i kontynuuje dokładnie od tego samego wiersza, bez luk i powtórzeń.
- **Dopasowuje się do łącza:** porcje rosną przy szybkim połączeniu i maleją przy słabym. Gdy połączenia nie ma dłużej, wszystko, co już wczytano, zostaje, a wczytywanie samo rusza dalej, gdy tylko wróci, albo po dotknięciu „Wczytuj dalej”. Nowa musi być tylko aplikacja na telefonie.

## Powiedz komputerowi, co ma robić: polecenia głosowe w aplikacji na telefon (3.1.1)

- **Powiedz albo wpisz:** przycisk mikrofonu w przeglądzie otwiera stronę. Działają „Uruchom Portal 2”, „Zatrzymaj wszystko” i „12 gier jednocześnie”, a komputer znajdzie grę nawet wtedy, gdy nazwa została zrozumiana tylko w połowie.
- **Najpierw pokazuje, potem wykonuje:** widzisz, co zostało usłyszane i co zrobiłby komputer, a wykona to dopiero twoje dotknięcie. Jeśli chcesz, polecenie rusza po 3 sekundach albo pyta tylko w razie wątpliwości. Odblokowanie osiągnięć zawsze wymaga osobnego dotknięcia.
- **Bez nowej usługi i bez kosztów:** słucha rozpoznawanie mowy w telefonie, a zdanie rozumie twój komputer, w 35 językach. Aplikacja na Androida nie ma dostępu do mikrofonu; iPhone pyta raz.
- **iPhone: także z Siri i Skrótami:** „Polecenie dla GAMING-PC” pyta o zdanie, powtarza, co zrozumiała aplikacja, i dopiero wtedy to wykonuje.

## Aplikacja na Androida: zbudowana od nowa w stylu Pixela (2.5.0)

- **Klocki samego Google:** Aplikacja na Androida korzysta teraz z najnowszego wyglądu Google, Material 3 Expressive: kolory z Twojej tapety, duże liczby, ruchome fale postępu i prawdziwe obrazki gier. Wygląda i porusza się jak aplikacje na Pixelu.
- **Wszystko jest z powrotem:** Przeszła każda strona, powiadomienie i ustawienie, a do tego łączne godziny na żywo z dwoma miejscami po przecinku i kafelek szybkich ustawień. Pobieranie maleje z 58 MB do poniżej 4 MB.
- **Sparuj jeszcze raz:** Zainstaluj ją na starej aplikacji i ponownie zeskanuj kod QR z komputera. Aplikacja o tym przypomni. Na komputerze nic się nie zmienia. Android 17 pyta też, czy aplikacja może rozmawiać z urządzeniami w sieci domowej.
- **Dwie prawdziwe aplikacje:** Obie aplikacje są teraz napisane w języku swojego telefonu, wspólny kod Flutter zniknął. Dodatkowy plik na iPhone'a z iOS starszym niż 17 kończy się więc na v2.4.9.

## Podsumowanie roku jest teraz także na telefonie (2.7.7)

- **Akta osobowe twojego komputera do przewijania palcem:** okładka, karta pracy, zmiany, zadania, pochwały i świadectwo pracy, z tymi samymi liczbami co w aplikacji na komputer. Pieczątka spada także tutaj i można ją poczuć.
- **Ze Steam Replay:** liczby ze Steam stoją obok liczb twojego komputera. Steam pyta komputer, więc twoje logowanie zostaje na komputerze.
- **Gdzie to znaleźć:** przez cały rok na stronie „Biblioteka”, a w okolicach Nowego Roku od razu na pierwszej stronie aplikacji na telefon. Możesz też obejrzeć wcześniejsze lata.
- **Ustawienia z komputera działają i tutaj:** ukryte nazwy, rzeczowe świadectwo i strona Steam Replay są przejmowane. Komputer i aplikacja na telefon potrzebują tej wersji lub nowszej.

## Tablica informacyjna po awarii internetu (2.5.1)

- **Tablica na telefonie:** Przy następnym otwarciu aplikacji na telefonie jeden raz pojawi się tablica: jak długo komputera nie było, co działało dalej i co dotarło. Wiadomość powie, kiedy komputer wrócił i jak skończyło się porównanie.

### Odhaczanie awarii internetu, ich historia i wszystkie adresy IP (2.8.5)

- **Odhaczone znaczy znika:** komunikat o awarii ma przycisk „Oznacz jako przeczytane”. Potem znika z przeglądu, na komputerze i na każdym telefonie. Wcześniej wisiał przez cały dzień.
- **Historia awarii:** komputer zapisuje, kiedy nie było internetu, jak długo i czy potem wszystko dotarło do Steam. Komputer i telefon pokazują to w „Internet i adresy IP”, z liczbą, łącznym czasem i najdłuższą awarią. Jak długo ją trzymać, czy liczyć krótkie awarie i czy w ogóle zapisywać, decydujesz ty (*Ustawienia → Pamięć podręczna*).
- **Które urządzenie ma jaki adres IP:** ta sama strona podaje adresy komputera i telefonów: sieć domowa, sieć komórkowa, VPN i adres widoczny w internecie wraz z krajem. Dotknięcie kopiuje. Adres w internecie podaje Cloudflare; można to wyłączyć.
- **Cloudflare pozostaje Cloudflare:** aplikacja na telefonie pokazywała czasem „sieć domowa”, choć była połączona przez Cloudflare. Brała „jeszcze nieznane” za „w domu”. Teraz pokazuje drogę, którą naprawdę przyszła ostatnia odpowiedź, a dopóki żadnej nie było, nie pokazuje nic.

### Czujka: ile brakuje, dlaczego i jak to naprawić (2.8.6)

- **Koniec z „coś się nie zgadza”:** czujka wymienia każdą dotkniętą grę, z godzinami w aplikacji, godzinami w Steam, różnicą między nimi i chwilą, od której Steam już nie liczy. Poniżej jest prawdopodobna przyczyna, na przykład przerwa w internecie z godzinami, na komputerze i na telefonie.
- **Naprawa jednym dotknięciem:** „Uruchom grę ponownie” zamyka grę, uruchamia ją ponownie i nadrabia brakujący czas. Z opcją „Naprawiaj automatycznie” aplikacja robi to sama, najwyżej dwa razy na grę; potem mówi, co jeszcze pomaga. Jedno i drugie można wyłączyć, a strona pokazuje, co naprawiono i czy Steam znów liczy.
- **Wcześniejszy alarm:** aktualizacja aplikacji nie rozpoczyna już czekania od nowa. Przy zakończonej grze wystarczy 30 brakujących minut zamiast trzech godzin. Obie granice są w ustawieniach.

## Aplikacja na Androida aktualizuje się sama (2.5.2)

- **Samodzielne aktualizacje (Android):** Aplikacja szuka nowej wersji na GitHubie, pobiera ją i instaluje. Zezwól jej raz na instalowanie aplikacji; od Androida 12 potem już nie pyta. Na starszych telefonach Android pyta za każdym razem. Przycisk, by zrobić to od razu, jest na samej górze listy zmian.
- **Tak, jak lubisz:** Instaluj samodzielnie, pobierz i zapytaj, tylko powiadom albo wyłączone. W „Zaawansowane”: jak często sprawdza, tylko przez Wi-Fi, kiedy może instalować, tylko podczas ładowania.
- **Sprawdzone przed instalacją:** Aplikacja porównuje sumę kontrolną pliku z sumą z GitHuba, a podpis ze swoim własnym. Niepasujący plik zostaje usunięty.
- **iPhone:** Apple nie pozwala, aby aplikacja zainstalowana z komputera sama się zastąpiła. Aplikacja informuje o nowej wersji i prowadzi do pliku.

## Aplikacja na Androida: powrót do starszej wersji i nowa nazwa (2.7.5)

- **Powrót do starszej wersji:** otwórz starszą wersję na liście zmian aplikacji na Androida i dotknij przycisku powrotu. Ostrzeżenie mówi, co może pójść źle i co stracisz. „Dalej” pozostaje zablokowane przez 10 sekund. Aplikacja sprawdza plik z GitHuba przed użyciem.
- **Od v2.7.5 wszystko zostaje:** te wersje zastępują się w obie strony, razem ze sparowanymi komputerami, ustawieniami i wiadomościami. Aplikacja najpierw zapisuje ustawienia, a po powrocie uzupełnia to, co stara wersja zgubiła.
- **Starsze niż v2.7.5:** Android pozwala na to dopiero po odinstalowaniu, a to usuwa sparowane komputery, ustawienia i wiadomości z telefonu. Aplikacja umieszcza sprawdzony plik w „Pobrane” i pokazuje trzy pozostałe kroki. Na komputerze nic się nie zmienia.
- **Automatyczne aktualizacje potem:** domyślnie aplikacja tylko powiadamia o nowych wersjach i nie wraca sama w górę. Wybierzesz to w zaawansowanych ustawieniach aktualizacji aplikacji.
- **Nowa nazwa:** aplikacja na telefon nazywa się teraz *SIA: Remote Control* na Androidzie i iPhonie, krótko *SIA Remote* pod ikoną. SIA to Steam Idle Automation. Sparowane komputery zostają. Na iPhonie nie ma powrotu, bo Apple na to nie pozwala.

## Android: widżet na ekran główny (3.1.0)

- **Twój komputer na ekranie głównym:** widżet pokazuje postęp, pozostały czas i uruchomione gry z okładkami, które wypełniają się kolorem w miarę zbliżania się do celu. Dopasowuje się do rozmiaru, od wąskiego paska po całą listę. Dotknięcie otwiera właściwą stronę lub grę, jeden przycisk pyta ponownie, drugi uruchamia lub zatrzymuje. Osiągnięcia widżet może tylko zatrzymać, bo aplikacja pyta przed ich odblokowaniem.
- **Każdy widżet ma własne ustawienia:** który komputer, czas gry, osiągnięcia, darmowe pakiety lub wszystko naraz, jasny lub ciemny, przezroczystość, rozmiar tekstu, liczba i kolejność gier i wiele więcej. Dodasz go w ustawieniach aplikacji albo przytrzymując wolne miejsce na ekranie głównym; od Androida 12 zmienisz go, przytrzymując widżet.
- **Oszczędza baterię, także poza domem:** pyta co 30 minut (można zmienić albo tylko po dotknięciu), robi przerwę przy słabej baterii i działa też przez twoją skrzynkę Cloudflare. Dopóki włączona jest aplikacja lub „Powiadamiaj od razu”, po prostu słucha. Gdy komputer jest nieosiągalny, zostają ostatnie liczby z godziną. W demo pokazuje tylko wymyślony komputer.
- **Android: „Pokazuj okładki gier” można wyłączyć:** wtedy ani aplikacja, ani widżet nie pobierają obrazów ze Steam. Polityka prywatności już obiecywała ten przełącznik, ale dotąd miała go tylko aplikacja na iPhone'a.

## iPhone: widżet dogania Androida (3.1.3)

- **Duża wersja, pozostały czas i przyciski:** widżet jest teraz także duży, a na iPadzie bardzo duży, z listą uruchomionych gier, których okładki wypełniają się kolorem. Pokazuje pozostały czas. Jeden przycisk pyta ponownie, drugi uruchamia lub zatrzymuje, bez otwierania aplikacji. Osiągnięcia można tam tylko zatrzymać, bo aplikacja pyta, zanim je odblokuje.
- **Każdy widżet ma własne ustawienia:** przytrzymaj go i wybierz „Edytuj widżet”. Który komputer, który obszar lub wszystko naraz, jasny lub ciemny, kolor, rozmiar tekstu, liczba i kolejność gier, jak często pyta i wiele więcej.
- **Sam pyta komputer:** co 30 minut lub jak wybierzesz, także przez twoją skrzynkę Cloudflare. W trybie niskiego zużycia energii robi przerwę. Gdy komputer jest nieosiągalny, zostają ostatnie liczby z godziną.
- **Pusty widżet mówi dlaczego:** dotknięcie prowadzi do nowej strony w aplikacji z powodem, instrukcją i podglądem. Plik dla iPhone'a podaje teraz schowek wspólny dla aplikacji i widżetów, aby AltStore i SideStore mogły go utworzyć. Z Sideloadly i darmowym Apple ID widżet prawdopodobnie nadal będzie pusty.

## Ustawienia telefonu w nowym układzie, od początku wszędzie takie same (3.1.5)

- **Wszystkie ustawienia komputera w jednym miejscu:** na samym dole strony komputera w aplikacji jest teraz pozycja „Wszystkie ustawienia komputera”. Jest tam też strona wyglądu komputera, a wiele przycisków działa również stamtąd, na przykład nowe sprawdzenie albo wiadomość testowa. To, co da się zrobić tylko na komputerze, jak wpisywanie kluczy, logowanie i usuwanie, jest tam wymienione z nazwy, zamiast po prostu brakować.
- **Wszędzie te same ustawienia, od początku włączone:** tuż nad tym wybierasz, czy i co jest wspólne. Komputer i jego telefony uzgadniają to teraz same. Telefon mówi o tym raz, a jedno dotknięcie to cofa i przywraca jego własne ustawienia. Kto wcześniej odmówił, ma spokój.
- **Nowy przełącznik na komputerze:** „Synchronizuj też telefony” w ustawieniach pilota, od początku włączony. Telefony, które nie mogą zmieniać ustawień, są pomijane.
- **Nadal nigdy wspólne:** wygląd, kolory i wszystko, co tajne. To, czym telefon mógłby odciąć sobie dostęp, nadal zmienia się tylko na komputerze.

## Aplikacje na Androida i iPhone'a na równym poziomie (3.1.4)

- **Android, bez otwierania aplikacji:** postęp na żywo można ograniczyć do czasu gry, osiągnięć lub darmowych pakietów, jednym przyciskiem zatrzymuje wszystko i pokazuje odliczanie do następnej ukończonej gry. Przytrzymanie ikony aplikacji daje stan, czas gry, darmowe pakiety i zatrzymanie.
- **Android, w aplikacji:** uruchamiaj i zatrzymuj grę prosto z listy, udostępniaj jej stronę w sklepie, filtruj osiągnięcia i sprawdzaj, kiedy je odblokowano. Nowe ustawienia: jak często odświeżają się liczby, pytanie przed zatrzymaniem, wibracje i ukryty podgląd na liście aplikacji (od Androida 13).
- **iPhone:** listy same wczytują się dalej po dojściu do końca. Jeśli iOS blokuje aparat lub powiadomienia, aplikacja teraz o tym mówi i prowadzi do właściwego ustawienia zamiast pokazywać czarny obraz albo nic.
- **Równym krokiem:** te ustawienia wędrują teraz między Androidem a iPhone'em, także to, które godziny liczą się w rankingu. Kolory i wygląd pozostają osobne na każdym urządzeniu. To, na co pozwala tylko jeden system, zostaje tam, na przykład samodzielna aktualizacja na Androidzie.

## Przycisk Zapisz zamiast natychmiastowych zmian (3.1.6)

- **Przycisk Zapisz:** ustawienia, które budują działającą listę od nowa (minuty na grę, cel, kolejność, wykluczenia i inne), czekają teraz, aż naciśniesz „Zapisz”. Zapisanie zatrzymuje wszystkie działające gry i zaczyna od nowa z nowymi ustawieniami. Czas, który już minął, się liczy.
- **Android i iPhone:** te same ustawienia mają tam ten sam przycisk. Kilka zmian trafia na komputer razem.

## Porównaj osiągnięcia (3.2.6)

- **Także na Androidzie i iPhonie:** „Porównaj osiągnięcia” na stronie statystyk aplikacji i na stronie każdej gry: ranking, jeden znajomy i każde osiągnięcie w grze z datą. Na PC decydujesz, które telefony mogą to widzieć (`remote_friend_achievements`): jak przy godzinach, wszystkie, te ze „Sterowaniem”, tylko telefony administratora albo żaden. Po drodze wszystko jest szyfrowane, a telefon niczego nie zapisuje.

## Cała aplikacja na telefon na żywo (3.7.1)

- **To, co dzieje się na PC, od razu widać na telefonie:** każda strona, która pokazuje coś z Twojego PC, sama nadąża, nawet raz na sekundę. Dotyczy to przeglądu, list, statystyk, pobierania i wszystkich pozostałych. Dotąd każda strona pytała od nowa co kilka sekund.
- **Podróżują tylko zmiany:** PC czeka, aż coś będzie inne, i wysyła wtedy tylko tę część. Dopóki nic się nie dzieje, prawie nic nie jest wysyłane.
- **W drodze też za darmo:** przez Twoją skrzynkę Cloudflare aplikacja trzyma teraz otwartą linię, dopóki na nią patrzysz. Cloudflare liczy na niej dwadzieścia wiadomości jako jedno żądanie. PC też liczy: po wielu godzinach jednego dnia wysyła rzadziej, co 5, a później co 30 sekund, żeby darmowy limit wystarczył.
- **Skonfiguruj skrzynkę jeszcze raz:** otwarta linia potrzebuje jej nowej wersji. PC da Ci znać, to kilka kliknięć, i żadnego telefonu nie trzeba parować od nowa. Do tego czasu w drodze aplikacja pyta co kilka sekund, jak dotąd.
- **Android i iPhone:** potrafią to obie aplikacje. W ustawieniach aplikacji „Aktualizacja na żywo” ma do wyboru „Zawsze”, „Tylko drogą bezpośrednią” i „Wyłączona”. Na prawdziwym iPhonie jeszcze tego nie wypróbowano.

## Wieczór gier ze znajomymi ze Steam (3.6.7)

- **Na Androidzie i iPhonie:** te same grupy, filtry i losowanie, także w wersji demo. Na PC decydujesz, które telefony mogą to widzieć (`remote_night`): jak przy godzinach, wszystkie, te ze „Sterowaniem”, tylko telefony administratora albo żaden. Imiona podróżują zaszyfrowane, a telefon nic z tego nie zapisuje.
- Imiona znajomych i ich gry trafiają wtedy z tego PC na telefon, zawsze szyfrowaną linią. Steam i tak pokazuje to każdemu, a telefon nic z tego nie zapisuje.

## Porównanie czasu gry ze znajomymi także na telefonie (3.2.1)

- **Android i iPhone:** porównanie ze znajomymi ze Steam otwierasz teraz na stronie statystyk w aplikacji: Twoje miejsce, kto jest tuż nad Tobą i tuż pod Tobą, wszyscy po kolei i każda gra obok znajomego, który grał w nią najdłużej. Wszystkie godziny albo ostatnie dwa tygodnie, z wyszukiwaniem.
- **Jeden znajomy:** dotknij nazwy, aby zobaczyć obok siebie każdą grę, którą macie oboje, wszystkie albo tylko te, w których ktoś z Was prowadzi. „Odczytaj ponownie” pyta Steam jeszcze raz, przez PC.
- **Nazwy zostają w Twoich rękach:** trafiają tylko na sparowane telefony i tylko szyfrowanym łączem, a telefon niczego z tego nie zapisuje. Na PC wybierasz, które telefony mogą je widzieć: wszystkie, te ze sterowaniem, tylko telefony administratora albo żaden (`remote_friends`).

## Oba czasy na telefonie: dla obecnych gier i ze wszystkimi darmowymi pakietami (3.7.2)

- **Półmetek, ale uczciwie:** dopóki działa Free Packages, strona czasu gry w telefonie pokazuje dwa czasy, każdy ze swoim procentem, tak samo na Androidzie i iPhonie: do ukończenia obecnych gier oraz do ukończenia także wszystkiego, co Free Packages jeszcze dołoży. Pod spodem widać, ile pakietów jeszcze przyjdzie i kiedy całość powinna być gotowa. Pokazuje to też strona w przeglądarce.
- **Jeden szacunek dla wszystkich:** aplikacja na komputerze, telefony i strona w przeglądarce liczą teraz z tych samych liczb. Dotąd telefony nie wiedziały, że Free Packages ciągle dokłada gry ani że osiągnięcia zabierają miejsca czasowi gry.

## Logowanie do Steam telefonem znów działa, z ostrzeżeniem przed wygaśnięciem (3.7.3)

- **Steam chce to zobaczyć na własne oczy:** aplikacja Steam nie przyjmuje już linku logowania otwartego przez inną aplikację, upiera się przy skanowaniu. Dlatego komputer pokazuje teraz duży kod QR na pierwszym planie, a aplikacja na telefonie prowadzi do skanera Steam, tak samo na Androidzie i iPhonie. Jeśli aplikacja Steam jest na drugim urządzeniu, telefon może sam pokazać kod.
- **Ostrzeżenie, zanim zgaśnie światło:** jeśli logowanie nie może się już samo odnowić, na przykład po nowym Windowsie, komputer i telefon mówią o tym, dopóki jeszcze działa, wraz z liczbą pozostałych godzin. Dotąd po prostu zatrzymywało się dzień później. Jedno i drugie można wyłączyć.

## Czas gry składa się z bloków, na własnej stronie (3.1.7)

- **Bloki zamiast długiej listy ustawień:** co działa, jak długo i w jakiej kolejności, ustawiasz teraz na samej stronie Czas gry. Plan składa się z bloków, które działają po kolei, na przykład: najpierw płatne gry do 36–384 godzin, potem wszystkie darmowe do 10 godzin. Możesz zachować kilka planów i przełączać się między nimi.
- **Android i iPhone:** te same bloki otwierasz na stronie Czas gry w aplikacji.

## Strażnik kart (3.3.1)

- **Także na Androidzie i iPhonie:** strona kart pokazuje, kiedy PC ostatnio sprawdzał, kiedy zrobi to znowu i na co czeka. Są tam też wszystkie ustawienia.

## Obserwuj i zabezpieczaj mody z Warsztatu (3.5.9)

- **Na Androidzie i iPhonie:** ta sama lista z wyszukiwaniem i filtrami, także w wersji demo. Możesz stamtąd uruchomić nowe sprawdzenie albo kopiowanie; pliki zawsze zostają na komputerze, a foldery nigdy nie są wysyłane.
- Telefony widzą mody ze stanem i rozmiarem, nigdy folderu tego komputera. Kopie zawsze trafiają na komputer. Ukryte gry pozostają ukryte.

## Programy, które startują i kończą się z grami (3.5.8)

- **Na Androidzie i iPhonie:** widzisz, które programy są otwarte i co ostatnio się stało, także w wersji demo, i możesz każdy włączyć lub wyłączyć. Telefon nie może dodać ani uruchomić programu i nigdy nie widzi pliku ani folderu.
- Telefon widzi nazwy programów, czy są otwarte i co się ostatnio działo, nigdy pliku ani folderu. Telefony z prawem sterowania mogą program włączyć lub wyłączyć, ale nie dodać ani uruchomić.

## Twoje gry z innych sklepów w porównaniu ze Steam (3.5.6)

- **Na Androidzie i iPhonie:** ta sama lista z wyszukiwaniem i filtrami, także w demo. Foldery nigdy nie są wysyłane, ukryte gry pozostają poza listą, a ty decydujesz, które telefony ją widzą.
- Telefon dostaje nazwy, sklepy, informację o instalacji, twoje godziny i zgodność ze Steam. Nigdy folderów. Ukryte gry pozostają poza listą.

## Własne notatki, oceny i stany dla każdej gry (3.5.5)

- **Na Androidzie i iPhonie:** czytanie, pisanie, ocenianie i przypinanie z kanapy, także w wersji demo. Jeśli notatkę zmieniono w międzyczasie na komputerze, nic nie zostanie nadpisane i dowiesz się o tym. Telefon nie zachowuje kopii, a ty decydujesz, które telefony widzą notatki.
- Telefon dostaje wszystko, co napisałeś, twoje oceny, stany i godziny, zawsze zaszyfrowane. Nic z tego nie zachowuje. Telefony, które mogą sterować, mogą też pisać. Ukryte gry pozostają poza listą.

## Zobacz zapisy gier w swoim Steam Cloud i skopiuj je na komputer (3.5.3)

- **Na Androidzie i iPhonie:** ta sama lista z wyszukiwaniem i filtrem, także w wersji demo, oraz przycisk, którym komputer kopiuje jedną grę lub wszystkie. Kopie zawsze trafiają na komputer, a telefon nie widzi nazw plików.
- Telefony widzą gry z liczbą i rozmiarem plików, nigdy nazw ani zawartości. Kopie trafiają zawsze na komputer. Ukryte gry są pomijane.

## Ile osób gra teraz w twoje gry (3.5.2)

- **Na Androidzie i iPhonie:** ta sama lista z wyszukiwaniem i filtrem, także w wersji demo. Ukryte gry są pominięte.
- Telefon dostaje nazwy twoich gier, liczbę grających i twoje godziny. Ukryte gry pozostają poza listą.

## Zobacz, zmieniaj i odzyskuj opcje uruchamiania wszystkich swoich gier (3.5.0)

- **Na Androidzie i iPhonie tylko do odczytu:** opcja uruchamiania może włączyć dowolny program, więc żaden telefon nie może jej zmienić. PC zaczernia hasła i klucze, zanim je wyśle.
- Tylko do odczytu: opcja uruchamiania może włączyć dowolny program, więc zmienia się je tylko na komputerze. Hasła i klucze są zamazane, ukryte gry pomijane.

## Zobacz, których DLC brakuje twoim grom i ile kosztują (3.4.9)

- **Także na Androidzie i iPhonie:** strona „DLC do twoich gier” w bibliotece pokazuje te same listy. Telefon nic z tego nie zapisuje.
- Telefon dostaje nazwy i ceny brakujących DLC oraz liczbę DLC, które masz w każdej grze. Ukryte gry są pomijane.

## Zobaczyć, których twoich gier nie można już kupić (3.4.7)

- **Także na Androidzie i iPhonie:** strona „Już nie do kupienia” w bibliotece pokazuje tę samą listę. Telefon niczego z tego nie zapisuje.
- Telefon dostaje nazwy tych gier, datę ich zniknięcia i twoje godziny, na życzenie także gry z listy życzeń. Ukryte gry są pomijane.

## Pobieranie w Steam na oku (3.4.6)

- **Także na Androidzie i iPhonie:** strona „Pobieranie w Steam” w bibliotece pokazuje to samo. Telefon z prawem sterowania może kazać idlingowi ustąpić miejsca albo ruszyć dalej. Telefon niczego z tego nie zapisuje.
- Telefon otrzymuje nazwy i rozmiary tego, co Steam pobiera i pobrał, prędkość oraz informację, czy idling ustępuje miejsca. Żadnych folderów. Telefon z prawem sterowania może kazać idlingowi ustąpić miejsca lub ruszyć dalej.

## Rozprawić się z kupką wstydu (3.4.4)

- **Także na Androidzie i iPhonie:** strona „Kupka wstydu” w bibliotece pokazuje te same listy. Telefon, który może sterować, może też ustawić stan gry. Telefon niczego z tego nie zapisuje.
- Telefon dostaje nazwy twoich gier z ich stanem, twoje własne godziny, czas przejścia i datę ostatniego prawdziwego grania. Może też ustawić stan gry.

## Gablota z najrzadszymi osiągnięciami (3.4.3)

- **Także na Androidzie i iPhonie:** strona „Gablota z trofeami” w bibliotece pokazuje te same listy i przełącznik. Telefon niczego z tego nie zapisuje.
- Telefon otrzymuje nazwy najrzadszych osiągnięć wraz z grą, punkty i sumy. Ukryte gry są pomijane.

## Dziennik tego, w co naprawdę grasz (3.4.1)

- **Także na Androidzie i iPhonie:** strona „Dziennik gry” w bibliotece pokazuje te same listy. Telefon niczego z tego nie przechowuje i niczego nie może usunąć.
- Telefon dostaje informację, kiedy i jak długo grasz w którą grę, oraz prawdziwe godziny biblioteki. Z telefonu nie można niczego zmienić ani usunąć.

## Które gry mogą zniknąć, gdy dysk jest pełny (3.4.0)

- **Także na Androidzie i iPhonie:** strona „Zwolnij miejsce” w bibliotece pokazuje każdy dysk i tę samą listę. Telefony, które mogą sterować PC, mogą chronić grę. Z telefonu niczego nie da się odinstalować.
- Telefon dostaje krótką nazwę każdego dysku, wolne miejsce oraz dla każdej gry nazwę, rozmiar, własne godziny, ostatnią grę i wiek kopii zapisów. Żadnych folderów. Z telefonu nie da się nic odinstalować.

## Zrzuty ekranu same trafiają do twojego folderu (3.3.8)

- **Także na Androidzie i iPhonie:** strona „Zrzuty ekranu” w bibliotece pokazuje, ile obrazów ma każda gra i ile z nich skopiowano. Telefony, które mogą sterować komputerem, mogą zlecić skopiowanie nowych. Miniatury na telefonie są wyłączone, dopóki nie zezwolisz na nie na komputerze, bo na zrzutach mogą być czaty lub imiona.
- Na te telefony trafiają tylko nazwy gier, liczby, daty i rozmiary. Telefon, który może sterować, może też zlecić skopiowanie nowych obrazów.
- Wyłączone, dopóki tego nie włączysz, bo na zrzutach mogą być czaty lub imiona. Wysyłana jest tylko mała miniatura Steam o szerokości ok. 200 pikseli, szyfrowanym połączeniem i dopiero gdy otworzysz grę w aplikacji. Telefon jej nie zapisuje.

## Kontrola Steam zauważa, gdy Steam coś zmieni (3.3.7)

- **Także na Androidzie i iPhonie:** strona „Kontrola Steam” w bibliotece pokazuje każdy wiersz, a na początku to, co wymaga uwagi. Telefony, które mogą sterować komputerem, mogą uruchomić sprawdzenie. Na komputerze wybierasz, które telefony to widzą.
- Strona pokazuje tylko, które odpowiedzi są zgodne z oczekiwaniami, nigdy ich treść.

## Twój poziom Steam i najtańsza droga w górę (3.3.5)

- **Także na Androidzie i iPhonie:** strona „Poziom Steam” w bibliotece pokazuje poziom, cel i listę. Telefony, które mogą sterować komputerem, mogą kazać mu ponownie zapytać Steam i poszukać tańszych zestawów. Na komputerze wybierasz, które telefony to widzą.
- Na te telefony trafiają twój poziom, XP i odznaki najtańszej drogi. Telefon, który może sterować, może też kazać komputerowi ponownie zapytać Steam.

## Zapisy gier kopiują się same (3.3.4)

- **Także na Androidzie i iPhonie:** strona „Zapisy gier” w bibliotece pokazuje, które gry mają kopie, z kiedy i jak duże. Telefony, które mogą sterować komputerem, mogą tam uruchomić kopię. Na telefon nigdy nie trafia żaden plik, a przywracanie działa tylko na komputerze.
- Na te telefony trafiają tylko nazwy gier oraz data i rozmiar kopii, nigdy plik. Telefon, który może sterować, może też uruchomić kopię.

## Ceny życzeń dla twojej listy życzeń (3.3.3)

- **Także na Androidzie i iPhonie:** strona „Lista życzeń i alarm promocji” w bibliotece pokazuje ceny, najniższe ceny i koniec ofert, z wyszukiwaniem i filtrami. Telefony, które mogą sterować PC, mogą tam ustawiać ceny życzeń. Na PC wybierasz, które telefony widzą listę, a telefon niczego nie zapisuje.
- Lista, ceny i twoje życzenia trafiają wtedy z tego PC na te telefony, tylko szyfrowanym łączem. Życzenie może zmienić tylko telefon, który może sterować.

## Kup brakujące karty (3.2.7)

- **Także na Androidzie i iPhonie:** „Kup brakujące karty” w statystykach i na stronie kart. Liczy komputer, a telefon otwiera stronę Steam w przeglądarce, w której trzeba być zalogowanym.
- W Steam sprawdź ceny i naciśnij tam przycisk. Steam składa zlecenia kupna i potrzebuje wystarczających środków w portfelu Steam. Kupionych kart nie można przez tydzień sprzedać ani wymienić. Otwarte zlecenia kupna nie są tu wliczone.
- **Wszystkich, nie tylko pierwszych dziesięciu:** komputer odczytuje teraz po kolei ceny wszystkich pasujących zestawów, niezależnie od tego, czy telefon jest otwarty. Pyta Steam wystarczająco wolno, więc długa lista trwa kilka godzin. Po ponownym uruchomieniu kontynuuje tam, gdzie przerwał. (3.9.8)
- **Stara cena pozostaje widoczna, z datą:** wcześniej znikała po sześciu godzinach i znów była „cena nieznana”. Koszyk nadal nigdy nie jest wypełniany według starych cen; komputer najpierw pyta Steam jeszcze raz. (3.9.8)
- **Widać, ile już zrobione:** komputer i telefon pokazują na przykład „120 z 507” i mówią, dlaczego jakiejś ceny jeszcze brakuje. (3.9.8)
- **Najpierw dokończyć to, co zaczęte:** lista pokazuje teraz tylko to, czego brakuje do następnej odznaki każdego zestawu, więc z 22 kart na zestaw robi się garść. Obliczenie do wybranego poziomu odznaki jest o jedno dotknięcie dalej. (4.0.1)
- **Sortowanie po twojemu:** najmniej brakujących kart, najtańsze, najczęściej grane albo według nazwy, teraz także w telefonie. (4.0.1)
- **Co to daje:** strona mówi, ilu odznak i mniej więcej ilu pieniędzy wymaga następny poziom Steam oraz ile XP dają razem wszystkie otwarte zestawy. Kompletne zestawy i karty, które mogą jeszcze wypaść za darmo, są liczone osobno. (4.0.1)

## Niewidoczny dla znajomych (3.2.9)

- **Także na Androidzie i iPhonie:** strony czasu gry i osiągnięć pokazują, czy jesteś ukryty, a „Pokaż mnie teraz” lub „Ukryj mnie znowu” zmienia to na czas tej sesji. Wszystkie ustawienia są też w telefonie.
- Gdy gry nabijają czas, Steam pokazuje cię znajomym jako offline. Potem wraca twój poprzedni status. Profil się nie zmienia: godziny i ostatnio uruchamiane gry są tam nadal widoczne, zgodnie z ustawieniami prywatności.

## Zapłacone ceny (3.3.0)

- **Także na Androidzie i iPhonie:** strona „Zapłacone ceny” w bibliotece pokazuje sumy, zakupy i terminy, z wyszukiwaniem i filtrami. Widzą ją tylko telefony administratora, dopóki nie wybierzesz inaczej na PC, a telefon niczego nie zapisuje.
- To, co kupiono i ile kosztowało, trafia wtedy z tego PC na te telefony, tylko szyfrowanym łączem. Dane płatnicze nie są czytane ani wysyłane.

## Sprzedaż całego ekwipunku we własnym tempie (3.2.5)

- **Android i iPhone:** gdy komputer sprzedaje, strona główna pokazuje to samo z pauzą, zatrzymaniem i tempem. Telefon nigdy nie zaczyna sprzedaży ani jej nie potwierdza.
- **Żeby Steam Guard nadążał:** w razie potrzeby dłuższa przerwa po określonej liczbie przedmiotów, czekanie, gdy zbyt wiele ofert jest niepotwierdzonych, i wybór kolejności (jak na liście, najdroższe lub najtańsze najpierw, gra po grze). Potwierdzasz nadal ty, w aplikacji Steam.

## Ukrywanie pojedynczych gier na wszystkich listach (3.2.2)

- **Android i iPhone:** dotknij gry, a potem „Ukryj grę”. Strona *Listy* pokazuje, ile jest ukrytych, i przywraca jedną lub wszystkie.
- **Działa dalej:** ukryta gra nadal nabija godziny i nadal liczy się w sumach. Tym różni się od listy wykluczeń, która zatrzymuje grę, ale wciąż ją pokazuje.

## Aplikacja na Androida: wypróbuj bez komputera (2.9.0)

- **Demo:** *Wypróbuj demo* na pustej stronie startowej (albo na samym dole ustawień aplikacji) otwiera zmyślony komputer ze zmyślonymi grami. Każdą stronę można otworzyć i obsługiwać, nic nie jest wysyłane. Aplikacja na iPhone'a ma to już od dawna.
- **Co robi aplikacja, w jednym miejscu:** Na samym dole ustawień aplikacji jest teraz informacja, do czego służy, co mówią o tym zasady Steam, polityka prywatności i kod źródłowy.
- **Gotowa na Google Play:** Każde wydanie zawiera teraz także plik dla sklepu (`Google-Play.aab`). Aplikacja w nim nie aktualizuje się sama, bo tam robi to Google Play. Aplikacja z GitHuba nadal aktualizuje się sama.
- **W demo widać tylko demo:** dopóki jest otwarte, powiadomienia, stały komunikat, kafelek i widżety dotyczą tylko wymyślonego komputera. Prawdziwy komputer działa dalej, ale telefon nic o nim nie mówi. Po wyjściu z demo wraca sam, a czas spędzony w demo nie liczy się jako awaria. Jeśli zostawisz demo otwarte i odłożysz telefon, twój komputer odezwie się znów po około godzinie. (2.9.9)
- **Android: „Postęp na żywo” wyłącza się od razu:** postęp na pasku stanu zostawał nawet cztery minuty po wyłączeniu, bo telefon czekał jeszcze na odpowiedź komputera. Teraz znika od razu i nie wraca, także po wyłączeniu i włączeniu powiadomień. Mały cichy komunikat należy do funkcji „Powiadamiaj od razu”; Android wymaga go, dopóki połączenie jest otwarte. (2.9.9)

## Zarządzanie telefonami: każdy z własnym kluczem i uprawnieniami (2.5.7)

- **Każdy telefon osobno:** *Ustawienia → Pilot w telefonie* pokazuje wszystkie sparowane telefony: nazwę, urządzenie, kiedy ostatnio je widziano i jaką drogą. Każdy można osobno nazwać i wylogować, pozostałe są nadal sparowane.
- **Uprawnienia:** Tylko podgląd, Sterowanie lub Admin dla każdego telefonu. Tylko telefon z prawami admina może zarządzać innymi. Komputer sprawdza uprawnienia przy każdym żądaniu; aplikacja jedynie ukrywa to, co niedozwolone.
- **Wylogowany znaczy na zewnątrz, także w drodze:** Każdy telefon ma teraz własny klucz do komputera i do skrzynki Cloudflare. Dotąd nowy kod nie zamykał skrzynki przed starymi telefonami. O ponowne ustawienie starszej skrzynki komputer poprosi raz; telefony tego nie zauważą.
- **Bez ponownego parowania:** Sparowane już telefony działają dalej i z nową aplikacją same pobierają swój klucz. Wylogowany telefon mówi o tym uprzejmie i proponuje ponowne sparowanie.
- **Także bez okna:** `steam-idle phones` robi to samo w wierszu poleceń, a telefon admina w aplikacji.

## Ustawienia programu na telefonie (2.9.8)

- **Prawie każdy przełącznik, liczba i wybór z programu na PC jest teraz na telefonie:** w *Ustawienia → Ustawienia programu*, z tymi samymi stronami co w oknie. Zmiana od razu działa na komputerze, w domu i poza nim.
- **Szukaj zamiast przewijać:** jedno wyszukiwanie obejmuje wszystkie strony. Każde ustawienie mówi, co robi i co jest zalecane, a jedno dotknięcie przywraca zalecenie.
- **Ty decydujesz, kto może:** telefony tylko do odczytu jedynie patrzą. *Telefony z rolą „Sterowanie” mogą zmieniać ustawienia programu* można wyłączyć. Strony o dostępie, logowaniu i innych usługach zawsze wymagają telefonu administratora.
- **Na razie tylko na PC:** tabele, logowanie, przyciski, wygląd i kilka rzeczy, którymi można odciąć sobie dostęp. Hasła i klucze nigdy nie podróżują, telefon widzi tylko, czy jakiś jest zapisany. Reszta będzie dochodzić stopniowo.

## Nazwa tego urządzenia (2.7.3)

- **Koniec z bezimiennym „iPhone”:** komputer sam pokazuje teraz dokładny model, na przykład „iPhone 17 Pro”. Już sparowane telefony zgłoszą go przy następnym kontakcie z komputerem, bez ponownego parowania.
- **Nazwa z ustawień iPhone’a:** Apple ukrywa ją przed aplikacjami. Aplikacja Skróty może ją odczytać i przekazać: *Ustawienia → Nazwa tego urządzenia* w aplikacji na telefon pokazuje cztery kroki. Z automatyzacją nazwa sama pozostaje aktualna.
- **Albo własna nazwa:** w tym samym miejscu możesz ją wpisać lub zawsze pokazywać model. Nazwa nadana na komputerze ma pierwszeństwo.

### Telefony z Androidem pokazują swój model (2.8.7)

- **„Galaxy S24 Ultra” zamiast „SM-S928B”:** na liście telefonów telefon z Androidem sam pojawia się teraz pod nazwą modelu, pod którą jest sprzedawany. Aplikacja zawiera w tym celu ponad 12 000 telefonów i tabletów z publicznej listy Google, niczego nie szuka w internecie.
- **Ty decydujesz:** *Ustawienia aplikacji → Nazwa tego urządzenia* oferują model (zalecane), nazwę z ustawień Androida albo własną. Nazwa nadana na komputerze ma pierwszeństwo.
- **Z producentem, jeśli chcesz:** nowy przełącznik zmienia „Pixel 8” w „Google Pixel 8”, a „iPhone 17 Pro” w „Apple iPhone 17 Pro”. Jest na Androidzie i na iPhonie, na początku wyłączony.
- **Bez ponownego parowania:** sparowane już telefony zgłoszą to, gdy następnym razem połączą się z komputerem. Od teraz zgłaszają też nową nazwę lub nową wersję Androida.
- **iPhone: przełącznik producenta na widoku:** „Pokazuj producenta przed modelem” jest teraz bezpośrednio w sekcji *Ustawienia aplikacji*, a nie tylko za „Nazwa tego urządzenia”. Jeśli telefon ma własną nazwę, przełącznik informuje, że teraz niczego nie zmienia. Android też to pokazuje. (2.9.3)

## Komunikator między komputerem a telefonami, szyfrowany end-to-end (2.5.8)

- **Piszcie do siebie:** Nowa strona *Komunikator* wysyła wiadomości z komputera na telefon i z powrotem. Przy kilku telefonach są czaty prywatne i grupy, także z telefonu na telefon. W domu przez Wi-Fi, poza domem przez własną skrzynkę Cloudflare.
- **Szyfrowany end-to-end:** Urządzenie nadawcy pieczętuje każdą wiadomość i otworzyć ją mogą tylko odbiorcy. Nie przeczyta jej ani Cloudflare, ani – między dwoma telefonami – komputer pośrodku. Stare klucze są regularnie wyrzucane, a wylogowany telefon nie dostaje nowych wiadomości.
- **Ściśle tajne:** Zakrywaj wiadomości, dopóki ktoś ich nie dotknie, pozwól im zniszczyć się po przeczytaniu, porównaj 60-cyfrowy numer bezpieczeństwa albo zniszcz wszystko jednym przyciskiem.
- **Ty decydujesz:** Co zdradza powiadomienie, czy inni widzą, że coś przeczytano, jak długo zostają wiadomości i jak często zmieniają się klucze. „Co jest chronione” mówi w aplikacji, co jest bezpieczne, a co nie.

**Co jest chronione**

- Każda wiadomość jest pieczętowana na urządzeniu nadawcy i otwiera się tylko u odbiorcy (HPKE z X25519 i AES-256, podpis Ed25519). Nie przeczyta jej ani Cloudflare, ani komputer pośredniczący między dwoma telefonami.
- Komputer widzi, kto do kogo pisze, kiedy i mniej więcej ile. Cloudflare widzi tylko, że coś przechodzi.
- Klucze do listów są regularnie wymieniane i wyrzucane. Tego, co ktoś dziś nagra, za kilka tygodni nie da się otworzyć nawet skradzionym urządzeniem.
- Niechronione: odblokowane lub zainfekowane urządzenie, zrzuty ekranu, ktoś patrzący przez ramię. Dopóki nie porównasz numeru bezpieczeństwa, pierwszy klucz przyjmowany jest na słowo. Przyszłe komputery kwantowe mogłyby otworzyć nagrane listy.
- Przy tych samych ustawieniach wszędzie urządzenia biorące udział przekazują sobie ustawienia, zapieczętowane jak każda wiadomość. Żadne nie dołącza bez zgody na nim samym. Kto bierze udział, może też zmienić ustawienia pozostałych, na przykład kiedy usuwane są stare wiadomości.
- Żaden zewnętrzny ekspert nie sprawdził tego komunikatora. Do prawdziwych kodów atomowych używaj nadal czerwonego telefonu.

**Komunikator: te same ustawienia na wszystkich urządzeniach (2.9.5)**

- **Jeden przełącznik i wszystkie urządzenia są zgodne:** włącz „Te same ustawienia na wszystkich urządzeniach” w ustawieniach komunikatora. Zmiana na jednym urządzeniu, na przykład jak długo zostają wiadomości, pojawia się też na komputerze i na każdym telefonie, który bierze udział, w czatach we dwoje i w grupach.
- **Jedno pytanie i nigdy więcej:** każde inne urządzenie pyta raz i nic się tam nie zmienia, dopóki nie powiesz „tak”. Potem wszystko działa samo, także poza domem. Urządzenie, które było wyłączone, nadrabia zmiany, gdy tylko znów jest w sieci.
- **Grupy też:** nazwę grupy i jej członków można zmienić z każdego urządzenia, które bierze udział, nie tylko z tego, które ją utworzyło.
- **Ty decydujesz, co jest wspólne:** w „Co to urządzenie dzieli z pozostałymi” każde urządzenie może zachować pojedyncze ustawienia dla siebie albo w każdej chwili zrezygnować. Ustawienia podróżują zapieczętowane jak każda wiadomość. Wszystkie urządzenia potrzebują tej wersji.

**Te same ustawienia na wszystkich urządzeniach, nie tylko w komunikatorze (2.9.7)**

- **Jedna zmiana i obowiązuje wszędzie:** „Te same ustawienia na wszystkich urządzeniach” ma teraz własną stronę w ustawieniach komputera i telefonów. Oprócz komunikatora obejmuje to, o czym dostajesz powiadomienia, dziennik, ping, historię zmian, aktualizacje, drogę do komputera i inne. Komputer bierze udział z ustawieniami, które ma wspólne z telefonami.
- **Co zostaje na każdym urządzeniu:** wygląd, kolory, rozmiar tekstu, logowania, klucze i foldery nigdy nie są udostępniane. W „Wspólne z pozostałych ustawień” każde urządzenie może też pominąć całe tematy.
- **Już włączone?** Wtedy każde urządzenie pyta jeszcze raz, czy pozostałe ustawienia też mogą brać udział. Dopóki nie powiesz „tak”, wspólny jest tylko komunikator. Wszystkie urządzenia potrzebują tej wersji.

## Aplikacja na iPhone'a z Liquid Glass (1.4.2)

- Od 1.4.2 aplikacja na iPhone'a jest natywna (SwiftUI). Na **iOS 26** wygląda jak *Liquid Glass* od Apple, na iOS 17–18 jak szkło matowe. Zainstaluj `…-iOS-unsigned.ipa` przez Sideloadly jak dotąd – sparowane komputery zostają.
- **Ustawienia → Wygląd** wybiera styl (automatycznie, Liquid Glass, szkło matowe, pełne karty), szkło przezroczyste lub zwykłe, kolor akcentu, tło (zorza, gradient, okładka gry, jednolite), ciemny/jasny i wibrację. **Zaawansowane** rozwija zaokrąglenie, odstęp, łączenie, pasek kart i stanu (iOS 26), okładki, pierścień lub pasek, odświeżanie, rozmiar dziennika i *pytaj przed zatrzymaniem*. Zalecane wartości są oznaczone.
- Ikona dopasowuje się do ekranu początkowego: jasna, ciemna, barwiona, a na iOS 26 przezroczyste lub barwione szkło. iPhone'y poniżej iOS 17 mogą używać klasycznej wersji Flutter (`…-iOS-Flutter-classic.ipa` w ZIP-ie All-Files wersji v2.4.9, ostatnia).

## Aplikacja na iPhone'a ze wszystkimi szczegółami i nowym wyglądem (2.0.5)

- **Każda karta się otwiera:** Czas gry, osiągnięcia, Free Packages, biblioteka, łączne godziny, czujka i wydarzenia Steam mają teraz własne strony. Każda gra też, z ceną, czasem przejścia, ProtonDB i osiągnięciami. Tajne pozostają zakryte, dopóki ich nie dotkniesz. Aplikacja na Androida ma te same strony.
- **Nowy wygląd dla iOS 27:** Okładki wypełniają się kolorem od dołu aż do celu, duże liczby od razu pokazują, co się dzieje, a karty i przyciski są z Liquid Glass. Starsze iPhone'y od iOS 17 dostają matowe szkło.
- **Także poza aplikacją:** Aktywność na żywo na ekranie blokady i w Dynamic Island, widżety, przełączniki w centrum sterowania, Siri i Skróty oraz wibracje. Wszystko można wyłączyć lub dostosować w ustawieniach.
- **Uczciwie mówiąc:** Po instalacji przez Sideloadly widżety prawdopodobnie pokażą tylko wskazówkę zamiast liczb, bo niepodpisanemu plikowi brakuje zgody Apple na wspólny folder. Dodatki działały dotąd tylko w symulatorze Apple, nie na prawdziwym iPhonie.

## Aplikacja na iPhone'a: nazwa, demo i AltStore (2.0.6)

- **Nowa nazwa na iPhonie:** aplikacja nazywa się teraz *Idle Remote*. Nie jest oficjalnym produktem Valve. Program na PC i aplikacja na Androida zachowują nazwy, a sparowane komputery zostają.
- **Wypróbuj bez komputera:** demo na ekranie startowym lub w informacjach o aplikacji otwiera wszystkie strony z wymyślonym komputerem i grami. Mówi o tym baner, nic nie trafia do Steam, a sekunda liczy się jak minuta.
- **TestFlight i AltStore PAL są przygotowane, ale jeszcze nie działają.** Potrzebne są płatne konto Apple i kontrola każdej wersji przez Apple. Do tego czasu instaluj przez Sideloadly jak dotąd. AltStore PAL działa tylko w UE, Japonii i Brazylii.

## Powiadomienia – prosto z aplikacji w telefonie (2.3.7)

- **Android: od razu i bez drugiej aplikacji:** Aplikacja w telefonie utrzymuje własną linię z komputerem, w domu bezpośrednio, a poza domem przez twoją własną skrzynkę. Android pokazuje przy tym małe ciche powiadomienie, które możesz ukryć. Sam wybierasz, co jest zgłaszane.
- **iPhone: przygotowany, jeszcze nie gotowy:** Prawdziwy push wymaga płatnego konta deweloperskiego Apple i klucza we własnej skrzynce Cloudflare. Do tego czasu to iOS decyduje, kiedy aplikacja może sprawdzić, więc wiadomość może się spóźnić.
- **Przycisk testu:** Na komputerze i w aplikacji w telefonie. Aplikacja ntfy zostaje jako inny sposób, ale nie jest już potrzebna.
- **Jeśli używasz skrzynki:** Skonfiguruj ją jeszcze raz na komputerze, a wiadomości będą docierać od razu także poza domem. Telefony pozostają sparowane.

**Aplikacja na telefon powiadamia o nowych wersjach (4.0.2)**

- **Telefon da znać, gdy pojawi się nowa wersja:** powiadomienie podaje numer wersji i mówi w jednym wierszu, co nowego, w języku aplikacji. Dotknięcie otwiera listę zmian.
- **Bez nowej powodzi:** o pierwszej wersji dowiesz się od razu, a wszystko, co pojawi się w ciągu kolejnych sześciu godzin, przyjdzie razem w jednym powiadomieniu. Może też przychodzić raz dziennie, osobno dla każdej wersji albo wcale.
- **Android i iPhone:** potrafią to obie aplikacje. Bez usługi push od Apple to iOS decyduje, kiedy iPhone może sprawdzić, więc powiadomienie może tam przyjść wiele godzin później. Aplikacja mówi o tym obok przełącznika.
- **Wersję znajduje twój komputer:** aplikacja na komputer przekazuje ją, gdy tylko pliki są gotowe, nawet jeśli właśnie sama się zaktualizowała. Wyszukiwanie aktualizacji musi być w niej włączone.

**Powiadomienia: jedna wiadomość zamiast 29 i uporządkowane ustawienia (2.9.6)**

- **Jedna wiadomość zamiast 29:** nowe darmowe pakiety i ukończone gry są zbierane i przychodzą razem, na przykład „29 nowych darmowych pakietów 💸”, a pod spodem pierwsze nazwy. Pakiety, które program sam dodaje zaraz po pojawieniu się, są teraz też liczone.
- **Najpierw co, potem kiedy:** strona powiadomień w aplikacji na telefonie pyta teraz po kolei, o czym chcesz wiedzieć i kiedy: gdy zrobi się spokojnie, w stałych odstępach, raz dziennie albo od razu. „Kiedy” dotyczy wszystkich telefonów tego komputera i można to zmienić na telefonie i na komputerze.
- **Dla miłośników spamu:** osobna wiadomość o każdym pakiecie nadal istnieje, jako „Od razu, każde osobno (dużo powiadomień)”. Po prostu nie jest już domyślna.
- **ntfy na dalszym planie:** dodatkowa aplikacja jest zwinięta i lepiej opisana. Na Androidzie nikt jej nie potrzebuje, aplikacja na telefonie powiadamia sama. Pomaga tylko na iPhonie, gdy wiadomości mają przychodzić od razu.

## Push na telefon (1.8.8)

Dociera nawet wtedy, gdy aplikacja w telefonie jest zamknięta albo jesteś poza domem. Wiadomości pokazuje darmowa aplikacja ntfy. Przechodzą przez jej serwer, który może je czytać i widzi adres internetowy tego komputera.

1. Zainstaluj na telefonie darmową aplikację ntfy (App Store lub Google Play).
2. Dotknij + i wpisz poniższą nazwę kanału.
3. Wyślij test.

- **Jak to działa:** Apple nie pozwala na push w aplikacjach zainstalowanych przez Sideloadly, dlatego wiadomości odbiera darmowa aplikacja *ntfy* (iPhone i Android). Włącz, wpisz raz prywatny kanał w ntfy, wyślij test.
- **Alarm, gdy komputer zamilknie:** jeśli komputer się zawiesi albo straci prąd lub internet, telefon odezwie się po 30 minutach (można zmienić). Alarm czeka na serwerze, a komputer odsuwa go, dopóki działa.
- **Także z telefonu:** aplikacje mobilne mają nową sekcję, która włącza push, pokazuje i kopiuje kanał oraz wysyła test.
- **Ty decydujesz:** domyślnie wyłączone, bo wiadomości przechodzą przez serwer ntfy. Można ustawić między innymi, co ma być zgłaszane, ciche godziny, zbieranie, ważność, dzienny limit i własny serwer, także w trybie serwera bez okna.
- ntfy.sh ogranicza liczbę wiadomości na adres internetowy i dzień. Za VPN-em dzielisz ją z obcymi. Darmowe konto ntfy i jego token dają własny limit.

## Poranny raport (1.9.6)

Krótka wiadomość każdego ranka: ile godzin przybyło od ostatniego raportu, nowe darmowe gry, osiągnięcia i błędy. To, co idzie przez obcy serwer push, zawiera tylko liczby, chyba że zezwolisz tam na nazwy gier.

- **Co rano na telefonie:** ile godzin przybyło od ostatniego raportu i w których grach, nowe darmowe gry, osiągnięcia, błędy i to, co właśnie działa. Raport przychodzi do aplikacji na telefonie, a także przez ntfy, jeśli wiadomości push są włączone.
- **Nic nie liczy się podwójnie:** program zapamiętuje zdjęcie twojej biblioteki i porównuje je następnego ranka. Zatrzymania, pauzy i aktualizacje w międzyczasie niczego nie zmieniają.
- **Niewiele opuszcza twój dom:** to, co idzie przez serwer ntfy, zawiera tylko liczby. Nazwy gier trafiają tam tylko wtedy, gdy sam to włączysz.
- **Ty decydujesz:** godzina i dni, zawartość, liczba nazw, jak późno raport może jeszcze przyjść, gdy komputer był wyłączony, brak wiadomości, gdy nic się nie wydarzyło. Przycisk pokazuje raport w każdej chwili.

## Logowanie do Steam przez telefon (2.0.3)

Gdy Free Packages potrzebuje nowego logowania, zaczyna je jedno dotknięcie w aplikacji na telefonie. Komputer pokazuje kod QR, skanujesz go oficjalną aplikacją Steam i tam potwierdzasz. Żadne hasło nie przechodzi przez ten program. Wymaga szyfrowanego pilota.

- **Start na telefonie, skan przy komputerze:** gdy logowanie do Steam wygasło, aplikacja na telefonie pokazuje, który komputer o nie prosi. Jedno dotknięcie i ten komputer pokazuje kod QR, skanujesz go i potwierdzasz w oficjalnej aplikacji Steam, a Free Packages rusza dalej tam, gdzie przerwał.
- **Hasło zostaje w Steam:** Nigdy nie przechodzi przez ten program. Link trafia na telefon tylko szyfrowanym połączeniem, nigdy przez ntfy ani do dziennika. Potwierdzaj tylko wtedy, gdy przed chwilą sam dotknąłeś przycisku.
- **Odnawia się samo:** Komputer przechowuje potwierdzone logowanie zaszyfrowane AES-256 i odnawia je bez przeglądarki. Można to wyłączyć. Da się też ustawić powiadomienie na telefon, czas oczekiwania i nazwę pokazywaną przez Steam.
- **Szczerze mówiąc:** Pobieranie linku ze Steam sprawdzono naprawdę. Wszystko po potwierdzeniu przetestowano dotąd tylko na symulowanym Steam.

## Steam Deck (1.9.2)

Wtyczka do [Decky Loader](https://decky.xyz/) pokazuje stan idle w trybie gry. Deck tylko patrzy i wydaje polecenia; idle nadal odbywa się na komputerze.

1. **Zdobądź Decky:** zainstaluj Decky Loader w trybie pulpitu, jeśli jeszcze go nie masz.
2. **Pobierz wtyczkę:** nadal w trybie pulpitu pobierz z wydania `SteamIdleAutomation-vX.Y.Z-Steam-Deck.zip`. Nie rozpakowuj.
3. **Zainstaluj:** wróć do trybu gry, przycisk **…** → Decky (ikona wtyczki) → koło zębate. Włącz tryb programisty w ustawieniach ogólnych, potem *Developer → Install Plugin from ZIP File → Browse*.
4. **Sparuj:** włącz na komputerze pilota w telefonie. We wtyczce wybierz *Szukaj w sieci domowej* albo wpisz adres, porównaj odcisk z tym na komputerze i wpisz 8-znakowy kod.

- **Pokazuje:** czas gry, osiągnięcia i darmowe pakiety z postępem i pozostałym czasem, działające gry oraz powód wstrzymania. Kropka na ikonie mówi wszystko od razu: zielona = działa, żółta = czeka, szara = wyłączone, czerwona = komputer nieosiągalny.
- **Powiadomienia:** cel osiągnięty, wszystko gotowe, dodane pakiety, zatrzymano; więcej w *Ustawieniach*, dalsze opcje w *Zaawansowane*.
- **Bezpieczeństwo:** to samo szyfrowanie, sprawdzanie certyfikatu i kody jednorazowe co w aplikacji na telefon. Parowanie jest zapisane na Decku w pliku, który może czytać tylko użytkownik Decka; sam plik nie jest zaszyfrowany. *Nowy kod* lub nowe hasło na komputerze odcina zgubionego Decka.
- **Aktualizacje:** Decky nie aktualizuje sam wtyczek z pliku ZIP. Zainstaluj nowy ZIP tak samo; parowanie zostaje.
- **Szczerze:** dotąd testowano bez prawdziwego Steam Decka. Obsługa kontrolerem, klawiatura ekranowa i uśpienie to miejsca, gdzie niespodzianka jest najbardziej prawdopodobna.

## W drodze

### Pilot w telefonie poza domem (bez VPN) (2.1.6)

Połącz się z tym komputerem z każdego miejsca. Telefon i komputer spotykają się przy skrzynce na Twoim własnym, bezpłatnym koncie Cloudflare. Cloudflare przenosi tylko zapieczętowane listy: są zaszyfrowane, a klucz mają tylko ten komputer i Twoje sparowane telefony.

1. Załóż bezpłatne konto w Cloudflare (lub użyj swojego).
2. Otwórz stronę tokenu. Wszystko jest już wypełnione: „Continue to summary”, potem „Create Token” i skopiuj go.
3. Wklej go tutaj i skonfiguruj. Program używa tokenu tylko raz i go nie zapisuje.
4. Potem sparuj telefon kodem QR. Wystarczy raz, na dom i poza domem.

- **Komputer dostępny z każdego miejsca:** telefon i komputer spotykają się przy małej skrzynce na twoim własnym darmowym koncie Cloudflare. Konfigurujesz ją raz kilkoma kliknięciami w ustawieniach, w grupie pilota w telefonie. Aplikacje same poznają drogę, gdy następnym razem otworzysz je w domu, bez nowego kodu QR. W domu nadal łączą się bezpośrednio z komputerem.
- **Nikt nie czyta:** każda wiadomość jest pieczętowana AES-256, zanim opuści komputer lub telefon. Cloudflare przenosi tylko zamknięte koperty. W routerze nie otwiera się żaden port, a ty decydujesz, czy poza domem telefon może sterować, logować się do Steam i widzieć dziennik, czy tylko patrzeć.
- **Sprawdzone na prawdziwym iPhonie:** droga przez Cloudflare działa w sieci komórkowej, nawet gdy komputer i telefon są każde w swoim VPN (Proton VPN). VPN może pozostać włączony na obu urządzeniach.
- **Jedna karta zamiast dwóch:** Wi-Fi w domu i Cloudflare poza domem są teraz razem, z prostszymi objaśnieniami. Gdy skrzynka jest skonfigurowana, kroki konfiguracji znikają.
- **Adres zostaje:** program pamięta adres w kodzie QR. Inny zaczyna działać dopiero po potwierdzeniu. Nie dotyczy to już sparowanych telefonów.
- **Którędy działa teraz?** Karta pokazuje, czy telefon jest połączony przez Wi-Fi, Tailscale czy Cloudflare, albo kiedy był ostatnio. We wszystkich trzech oknach na PC.
- Zwykle zostawiasz to bez zmian. Inny adres jest potrzebny tylko do Tailscale albo drugiej sieci, a program pyta przed zmianą. Cloudflare nie ma na liście, bo telefon sam znajduje tę drogę. (2.2.3)

### Sparuj telefon z dowolnego miejsca (2.7.2)

- **Bez sieci domowej:** *Ustawienia → Pilot w telefonie → W domu i poza domem* pokazuje kod QR. Zeskanuj go aplikacją, przez dane komórkowe, w innej sieci Wi-Fi lub z włączonym VPN. Dotąd telefon musiał raz być w tej samej sieci Wi-Fi.
- **Zaproszenie, nie klucz uniwersalny:** kod QR wpuszcza jeden telefon, przez 10 minut, i do niczego innego się nie nadaje. Obie liczby można ustawić. Wspólnego kodu parowania w nim nie ma. Telefon od razu dostaje własny klucz, więc możesz nadać mu uprawnienia i wylogować go jak każdy inny.
- **VPN nazwany po imieniu:** gdy komputer nie odpowiada, a VPN jest włączony, aplikacja mówi to teraz i wyjaśnia, co pomaga, zamiast samego „nieosiągalny”.
- **Czego potrzeba:** skrzynki na własnym koncie Cloudflare. Jeśli twoja jest za stara i trzeba ją skonfigurować ponownie, komputer to powie.

### Telefon może sparować kolejny telefon (2.8.8)

- **Nikt nie musi siedzieć przy PC:** telefon z prawami administratora pokazuje kod QR w *Zarządzaj telefonami → Sparuj kolejny telefon*. Drugi telefon go skanuje albo wysyłasz go jako link. Działa to z każdego miejsca, przez twoją własną skrzynkę Cloudflare.
- **Ty decydujesz, co wolno nowemu:** tylko podgląd czy sterowanie, jak długo kod QR jest ważny i ile telefonów wpuszcza. Nigdy nie robi z nikogo administratora; to zmienisz potem na liście. Gdy zapraszający telefon straci prawa administratora, jego kod QR od razu traci ważność.
- **Co jest potrzebne:** ta wersja na PC i na telefonie administratora oraz skrzynka. Nowy telefon potrzebuje wersji 2.7.2 lub nowszej.

### Lista telefonów: z kiedy jest aktualizacja zabezpieczeń Androida? (2.9.4)

- **Prawdziwy wiek telefonu z Androidem:** Pixel zawsze podaje tylko „Android 17”, nawet po dużych aktualizacjach. Lista sparowanych telefonów na komputerze pokazuje teraz także datę aktualizacji zabezpieczeń. Aplikacja na telefon wysyła ją tylko do Twojego komputera, i ponownie po każdej aktualizacji.
- **Spóźnialskich widać od razu:** jeśli aktualizacja ma ponad 90 dni, pojawia się ⚠. Liczbę dni można ustawić („Oznaczaj aktualizacje zabezpieczeń starsze niż tyle dni”), a datę wyłączyć („Pokazuj datę aktualizacji zabezpieczeń telefonów z Androidem”), w zaawansowanej części ustawień pilota. Aplikacja na telefonie też musi mieć tę wersję.

### Druga droga: Tailscale (VPN)

Zainstaluj [Tailscale](https://tailscale.com/) na komputerze i telefonie i użyj adresu oznaczonego *Tailscale* (100.x.x.x). Nie otwieraj portu w routerze.

**Proton VPN i podobne tu nie pomogą:** prowadzą telefon do internetu, a nie do Twoich urządzeń, a Android pozwala na jeden VPN naraz. Tailscale (darmowy do użytku prywatnego) łączy Twoje urządzenia bezpośrednio i szyfrowanie.

Programiści: API jest opisane w [`docs/REMOTE_API.md`](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/REMOTE_API.md).

## Małe świętowanie, gdy łączny czas gry osiągnie cel, na PC i na telefonie (3.0.7)

- **20 000 godzin zdarza się tylko raz:** gdy łączny czas gry osiągnie cel, PC i aplikacja na telefonie dają znać. Każdy cel jest świętowany dokładnie raz, także po ponownym uruchomieniu. Jeśli minął do 7 dni przed tą aktualizacją, świętowanie zostanie nadrobione.
- **Nie przeszkadza:** mała wiadomość z przyciskiem „Pokaż obraz”, nic więcej. Czeka, dopóki sam grasz, a w nocy do rana.
- **Obraz do udostępnienia:** twoje godziny, dni bez przerwy, data i liczba gier, szeroki, kwadratowy lub pionowy. Na PC go zapisujesz lub kopiujesz, na telefonie udostępniasz. Do tego czasu zostaje na twoim urządzeniu. Wszystkie osiągnięte cele są w *Osiągnięte cele*.
