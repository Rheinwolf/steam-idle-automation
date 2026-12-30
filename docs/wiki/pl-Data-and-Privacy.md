# Dane i prywatność

## Gdzie są moje dane?

Domyślnie w **`Dokumenty/Steam Idle Automation`** – wspólnie dla wszystkich wersji. *Ustawienia → Folder danych* pozwala przełączyć na: obok programu (portable), systemowy folder danych aplikacji albo dowolny folder. Istniejące pliki są kopiowane, nic nie jest usuwane.

## Pliki

| Plik | Zawartość |
|---|---|
| `config.json` | wszystkie ustawienia |
| `done.json` / `achievements_done.json` | ukończone gry (aby zatrzymać i kontynuować) |
| `claimed_free.json` | odebrane i pominięte darmowe pakiety, licznik aktywacji |
| `free_cache.json`, `appdetails_cache.json`, `license_kinds_cache.json`, `store_tags_cache.json`, `prices_cache.json` | pamięć podręczna danych ze sklepu Steam; `free_cache.json` i `appdetails_cache.json` są zapisywane czytelnie, jeden wpis w wierszu (0.9.5) |
| `steam_catalog.json` (1.1.9) | wszystkie pamięci podręczne, we własnym folderze (domyślnie `<folder danych>\cache`, do zmiany w ustawieniach); nowość w 1.1.9: `steam_catalog.json` = każda aplikacja Steam z liczbą osiągnięć |
| `steam_cache.db` (1.3.1) | każda pamięć podręczna w jednym pliku SQLite w folderze cache (katalog, sprawdzanie profilu, wyszukiwanie Free Packages, szczegóły sklepu, ceny, tagi, rodzaje licencji); powyższe pliki JSON są przejmowane raz i potem usuwane. *Ustawienia → Zarządzanie cache*: odśwież, usuń, eksportuj do JSON, tylko RAM |
| `store_pictures.db` (2.1.4) | Obrazki gier (Steam, SteamGridDB) |
| `library_cache`, `family`, `wishlist_cache`, `inventory_cache`, `market_prices`, `trade_stock`, `mod_releases` / `steam_cache.db` (2.1.4) | Lista gier, Rodzina Steam, Lista życzeń, Ekwipunek, Ceny rynkowe, Zapas bota wymiany, Najnowsze wersje modów |
| `ping_history` / `steam_cache.db` (2.3.3) | Historia pingów. Ile czasu telefon i komputer potrzebowały, by sobie odpowiedzieć. Pokazuje to aplikacja na telefonie. Istnieje tylko tutaj: „Odśwież” nic nie zmienia, a usunięcie jest ostateczne. |
| `net_history` / `steam_cache.db` (2.8.5) | Awarie internetu: początek, koniec, czas trwania i wynik porównania ze Steam. Istnieją tylko tutaj, więc usunięcie jest ostateczne. |
| `store_pictures.db` (1.7.4) | Obrazki całego sklepu Steam, tylko jeśli je włączysz |
| `family.json` (1.6.9) | Rodzina Steam: członkowie, wspólne gry, ostatnio grane |
| `changelog_cache` / `steam_cache.db` (2.1.3) | Lista zmian, pobrane z GitHuba |
| `steam_packages` / `steam_cache.db` (2.1.9) | Katalog pakietów: każdy pakiet Steam: nazwa, cena, zawartość, także poza sklepem. Odświeżanie pyta o ceny i zmiany i niczego nie usuwa. |
| `price_history` / `steam_cache.db` (2.3.8) | Historie cen: ile kosztowały przedmioty i ile wart był twój ekwipunek. Odświeżenie oznacza je jako stare, przy następnym spojrzeniu Steam zostanie zapytany ponownie; nic nie ginie. |
| `inventory_log` / `steam_cache.db` (2.4.0) | Historia ekwipunku: Ile sztuk każdego przedmiotu było i kiedy, wraz z cenami. Istnieje tylko tutaj: „Odśwież” nic nie zmienia, a usunięcie jest ostateczne. |
| `market_catalog` / `steam_cache.db` (2.3.8) | Rynek Steam: każdy przedmiot z rynku Steam z ceną i ofertami. Odświeżenie przechodzi rynek od nowa i niczego nie usuwa. |
| `market_history.db` (2.4.4) | Historie cen rynku: Ile kosztował dawniej każdy przedmiot na rynku Steam, w osobnym pliku (market_history.db). Odświeżanie wczytuje dalej to, czego brakuje. |
| `card_swaps` / `steam_cache.db` (2.6.5) | Twoja lista znajomych i karty osób, z którymi porównano. |
| `friend_hours` / `steam_cache.db` (3.1.2) | Twoja lista znajomych i godziny znajomych w ich grach, tak jak Steam pokazuje je wszystkim. Nazwy i godziny znajomych trafiają wtedy z tego PC na telefon, zawsze szyfrowanym łączem. Telefon niczego z tego nie zapisuje. (3.2.1) |
| `friend_achievements` / `steam_cache.db` (3.2.6) | Ile osiągnięć mają znajomi w swoich grach, tak jak Steam pokazuje je wszystkim. Nazwy znajomych i ich osiągnięcia trafiają wtedy z tego PC na telefon, zawsze szyfrowanym łączem. Steam i tak pokazuje jedno i drugie wszystkim, a telefon niczego z tego nie zapisuje. |
| `ng_groups`, `ng_people` / `config.json` (3.6.7) | Twoje zapisane grupy na wieczór gier: nazwa i SteamID należących do niej znajomych oraz kto był zaznaczony ostatnio. To, co sklep mówi o grze, jest przechowywane przez kilka godzin. Wszystko zostaje na tym PC. Imiona znajomych i ich gry trafiają wtedy z tego PC na telefon, zawsze szyfrowaną linią. Steam i tak pokazuje to każdemu, a telefon nic z tego nie zapisuje. |
| `purchases.json` (3.3.0) | Twoje zakupy w Steam: dzień, nazwa, cena i numer transakcji oraz gra wybrana dla danej nazwy. Żadnych danych płatniczych. Zostaje na tym PC. |
| `card_watch.json` (3.3.1) | Dla każdego konta Steam: kiedy ostatnio sprawdzano karty, które gry jeszcze je miały i które zatrzymano ręcznie. Zostaje na tym PC. |
| `wish_prices.json` (3.3.3) | Dla każdego konta Steam: twoje ceny życzeń, najniższe ceny gier z listy życzeń i oferty, o których już powiadomiono. Zostaje na tym PC. |
| `steam_level.json` (3.3.5) | Dla każdego konta Steam: twój poziom, twoje XP dzień po dniu i liczba twoich odznak. Zostaje na tym komputerze. |
| `steam_check.json` (3.3.7) | Co stało się z każdym pytaniem do Steam, jak długo trwała odpowiedź, kiedy ostatnio była w porządku i dla którego konta Steam. Nigdy treść odpowiedzi. Zostaje na tym komputerze. |
| `shot_guard.json` (3.3.8) | Które zrzuty skopiowano, pod jakimi nazwami, oraz folder każdej gry. Żadnych obrazów. Zostaje na tym komputerze. |
| `room_guard.json` (3.4.0) | Które dyski zgłoszono jako prawie pełne i kiedy. Zostaje na tym PC. |
| `play_diary.json` (3.4.1) | W które gry grasz osobiście, od kiedy do kiedy. Zostaje na tym PC; sparowane telefony mogą to oglądać, chyba że to wyłączysz. |
| `trophies.json` (3.4.3) | Twoje odblokowane osiągnięcia z nazwą i rzadkością, jedna lista na konto Steam. Zostaje na tym PC; sparowane telefony mogą ją oglądać, dopóki tego nie wyłączysz. |
| `shame_pile.json` (3.4.4) | Stany ustawione ręcznie i wysokość kupki każdego dnia, osobno dla każdego konta Steam. Plik zostaje na tym PC; sparowane telefony mogą oglądać kupkę, chyba że to wyłączysz. |
| `gone_games.json` (3.4.7) | Co sklep Steam ostatnio powiedział o każdej z twoich gier, od kiedy gry nie ma i ostatnie zmiany, osobno dla każdego konta Steam. Plik zostaje na tym PC; sparowane telefony mogą oglądać listę, chyba że to wyłączysz. |
| `addons.json` (3.4.9) | DLC twoich gier, ich ostatnie znane ceny, które z nich masz i które są nowe, osobno dla każdego konta Steam. Zostaje na tym PC; sparowane telefony mogą oglądać listy, chyba że to wyłączysz. |
| `launch_options.json` (3.5.0) | Opcje uruchamiania Steama tak, jak program je ostatnio odczytał, to, co czeka na zapis, i zmiany z ostatniego roku, osobno dla każdego konta Steam. Folder `launch_backups` obok zawiera kopie pliku Steama sprzed każdego zapisu. Oba mogą zawierać hasła, jeśli wpisano je do opcji uruchamiania. Zostają na tym PC. |
| `players_now.json` (3.5.2) | Ile osób grało w każdą z twoich gier: ostatnia liczba, najlepsza z każdego dnia, najwyższa zauważona i powiadomienia o nich. Steam jest pytany tylko o numer gry, nigdy z twoim kontem. |
| `cloud_saves.json` (3.5.3) | Które z twoich gier mają pliki w Steam Cloud, ile ich jest i jak są duże oraz które z nich i kiedy skopiowano. Same kopie są w wybranym przez ciebie folderze. Program pyta stronę Steam przy użyciu twojego logowania webowego i nikt inny się o tym nie dowiaduje. |
| `jotter.json` (3.5.5) | Co napisano o każdej grze, ocena, czy gra jest przypięta i kiedy ostatnio ją zmieniono. Po usuniętych notatkach zostaje tylko godzina, żeby starsza kopia ich nie przywróciła. Nic z tego nie trafia do Steam ani nigdzie indziej. |
| `other_shops.json` (3.5.6) | Gry z innych sklepów według ostatniego odczytu: nazwa, sklep, czy jest zainstalowana, twoje godziny tam i zgodności, o których już powiadomiono. Bez folderów i danych logowania. Nic z tego nie trafia do Steam, do sklepów ani nigdzie indziej. |
| `companions.json` (3.5.8) | Dodane programy: nazwa, plik, opcje uruchamiania, folder, gry i to, co dzieje się na końcu, oraz historia uruchomień i zamknięć. Zostaje na tym komputerze; telefony dostają tylko nazwy i stany. |
| `mod_watch.json` (3.5.9) | Twoje mody z Warsztatu: numer, nazwa, gra, rozmiar, ostatnia zmiana, od kiedy któryś zniknął i które mają kopię. Zostaje na tym komputerze; Steam dostaje tylko numery modów. Kopie leżą w wybranym przez ciebie folderze. |
| `languages/` (3.6.0) | Języki pobrane później. Program wczytuje je z GitHuba. Możesz tam też włożyć własne pliki językowe, aktualizacje ich nie ruszają (3.6.5). |
| `downloads.json` (3.4.6) | Które gry pobrał Steam, z rozmiarem, czasem trwania i szybkością, przez rok, chyba że wybierzesz inaczej. Zostaje na tym komputerze; sparowane telefony mogą to oglądać, jeśli tego nie wyłączysz. |
| `friend_status.json` (3.2.9) | Twój status Steam sprzed sesji, osobno dla każdego konta Steam, aby wrócił nawet po awarii. Pozostaje na tym komputerze. |
| `card_buy` / `steam_cache.db` (3.2.7) | Twoje odznaki, karty w nich i ceny brakujących kart na rynku. |
| `game_news` / `steam_cache.db` (3.2.4) | tytuły i pierwsze słowa najnowszych wpisów o twoich grach. Po opróżnieniu wypełni się sama; oznaczenia przeczytania i gwiazdki zostają. |
| `market_watch.json` (2.6.1) | Obserwowane / Alarm cenowy |
| `own_games.json` (1.7.2) | twoje własne gry z ostatnich minut, aby następny program nie wziął ich za inne urządzenie |
| `eta_stats.json` | czego nauczyło się szacowanie czasu |
| `window_python.json` | gdzie okno było ostatnio (monitor, pozycja, rozmiar, zmaksymalizowane/pełny ekran) |
| `first_seen.json` | kiedy gra pojawiła się pierwszy raz (ochrona zwrotu) |
| `own_prices.json` | twoje własne ceny (cel ceny za godzinę) |
| `own_times.json` (1.6.4) | twoje własne czasy ukończenia |
| `rank_hunter.json` (1.9.5) | zmierzony łączny czas gry i ostatnia odpowiedź Steam Ladder; twoje miejsce przy każdym sprawdzeniu (2.9.2) |
| `free_watch.json`, `wishlist_alerts.json` | pamięć strażnika i alarmu promocji |
| `release_calendar.json` (2.8.1) | daty kalendarza premier, co już zgłoszono, wyciszone gry |
| `news_marks.json` (3.2.4) | Nowości o twoich grach: które wpisy zostały przeczytane, gry z gwiazdką i gry ukryte |
| `perfect_games.json` (3.2.0) | gry ze 100 % i liczbą osiągnięć oraz te, które je straciły |
| `free_live.json` (1.8.4) | znaleziska na żywo i darmowe pakiety przed premierą (lista zmian Steam) |
| `phone_push.json` (1.8.8) | oczekujące wiadomości push, dzisiejszy licznik i godzina alarmu offline |
| `morning_report.json` (1.9.6) | Zdjęcie twojej biblioteki do porannego raportu i ostatni raport |
| `messenger.json`, `messenger_post.json` (2.5.8) | Komunikator: klucze i czaty tego komputera, zaszyfrowane, oraz zapieczętowane listy czekające na odbiorcę |
| `rgb_restore.json` (2.0.9) | Poprzednie podświetlenie komputera, aby mogło wrócić; istnieje tylko, gdy program nim steruje |
| `steam_login_profile/phone_login.json` (2.0.3) | Logowanie do Steam przez telefon: Zapamiętaj to logowanie w postaci zaszyfrowanej i odnawiaj je samo |
| `keys_redeemed.json` | aktywowane klucze, **zamaskowane** |
| `remote_tls_cert.pem`, `remote_tls_key.pem`, `remote_tls.json` | certyfikat pilota w telefonie |
| `steam_idle.log` (+ części) | plik dziennika |
| `self_destruct_….log` (2.6.6) | Tryb samozniszczenia: dzienniki awarii, jeden na uruchomienie |
| `self_destruct_backup/` (2.6.6) | Tryb samozniszczenia: kopie ustawień, list i baz danych sprzed trzech ostatnich startów |
| `accounts/` (1.5.9) | listy i ustawienia kont, które nie są w użyciu, jeden folder na konto, sekrety zaszyfrowane; w `steam_backup/` są kopie ustawień Steam. Pakiet przeniesienia zawiera tylko dane logowania używanego konta |
| `version_backups/`, `version_back_*.json` (2.2.0) | Powrót do starszej wersji: Kopiuj ustawienia i listy przed powrotem do starszej wersji |
| `screenshots/` (1.6.3) | kopie usuniętych zrzutów (`shots_backup_dir` zmienia folder). O nazwy elementów Warsztatu program pyta Steam bez twojego konta i zapisuje je w pamięci podręcznej |
| `control_….json` (1.5.5) | jak wiersz poleceń znajduje działający program (port i jednorazowy klucz, czytelny tylko dla ciebie, usuwany przy zamknięciu) |
| `savegames/`, `collections_backup/` | kopie zapasowe, także automatyczne (3.3.4) |
| `location.json` (na użytkownika) | który folder danych jest aktywny |

## Czytelne, posortowane pliki (1.1.7)

Wszystkie pliki JSON są zapisywane czytelnie, jeden wpis w wierszu, posortowane od A do Z i od 0 do nieskończoności (AppID według wartości: 9, 10, 100). Nowy wpis, na przykład nowo sprawdzona gra, trafia na swoje miejsce zamiast na koniec. Listy, w których kolejność ma znaczenie (reguły kolekcji, wyniki wyszukiwania, osie czasu), zachowują swoją kolejność. Plik dziennika nie jest zmieniany.

## Bezpieczny zapis i odzyskiwanie (1.0.2)

- Każdy plik jest najpierw zapisywany do pliku tymczasowego o unikalnej nazwie, sprawdzany i dopiero wtedy podmieniany. Awaria, zanik prądu czy pełny dysk pozostawiają poprzednią wersję nietkniętą.
- Przed każdym zapisem ostatnia dobra wersja zostaje jako `<plik>.bak` (jedna kopia na plik). Jeśli przy starcie plik jest uszkodzony, program automatycznie przywraca go z `.bak`, zachowuje uszkodzony jako `<plik>.corrupt` i informuje o tym.
- Jeśli zapis się nie powiedzie (pełny dysk, brak uprawnień), pojawi się jasny komunikat – nigdy nie jest to pokazywane jako zapisane.

## Co trafia dokąd

- Program rozmawia **tylko** ze Steam (sklep, społeczność, Web API) oraz – jeśli z nich korzystasz – z IsThereAnyDeal/SteamGridDB/SteamCardExchange/IGDB/ProtonDB/Steam Ladder i GitHubem (sprawdzanie aktualizacji).
- Jeśli wybierzesz push dla aktualizacji (1.8.5), także z ntfy.sh: widzi twój adres IP i wersję programu. Niczego więcej od programu nie dostaje.
- Bez telemetrii, bez konta u nas, bez chmury.
- Pilot w telefonie: telefon ↔ komputer bezpośrednio, szyfrowane.
- Pilot poza domem (2.1.6, tylko jeśli go skonfigurujesz): zapieczętowane wiadomości idą przez twoje własne konto Cloudflare. Cloudflare widzi adresy internetowe, czas i rozmiar, ale nie treść.
- Internet i adresy IP (2.8.5): Pyta Cloudflare, z jakiego adresu łączy się ten komputer, i tylko wtedy, gdy ktoś ogląda przegląd na komputerze lub telefonie. Nic więcej nie jest wysyłane.
- Powiadomienia – prosto z aplikacji w telefonie (2.3.7): Powiadomienia są dobrowolne. Aplikacja sama pyta twój komputer o nowości. Tylko jeśli umieścisz klucz push od Apple we własnej skrzynce Cloudflare, skrzynka ta zapamiętuje adres push tego iPhone'a, a Apple dostarcza krótką ogólną wiadomość bez nazw gier. Osobna aplikacja ntfy to inny sposób, z jej zasadami.
- Komunikator (2.5.8): Każda wiadomość jest pieczętowana na urządzeniu nadawcy i otwiera się tylko u odbiorcy (HPKE z X25519 i AES-256, podpis Ed25519). Nie przeczyta jej ani Cloudflare, ani komputer pośredniczący między dwoma telefonami. Komputer widzi, kto do kogo pisze, kiedy i mniej więcej ile. Cloudflare widzi tylko, że coś przechodzi.
- Ustawienia programu na telefonie (2.9.8): **Na razie tylko na PC:** tabele, logowanie, przyciski, wygląd i kilka rzeczy, którymi można odciąć sobie dostęp. Hasła i klucze nigdy nie podróżują, telefon widzi tylko, czy jakiś jest zapisany. Reszta będzie dochodzić stopniowo.
- Komunikator (2.9.5): Przy tych samych ustawieniach wszędzie urządzenia biorące udział przekazują sobie ustawienia, zapieczętowane jak każda wiadomość. Żadne nie dołącza bez zgody na nim samym. Kto bierze udział, może też zmienić ustawienia pozostałych, na przykład kiedy usuwane są stare wiadomości.
- Wiadomości na Discord, Telegram, Home Assistant lub własny adres (2.6.0, tylko jeśli je skonfigurujesz): wiadomość idzie bezpośrednio z twojego komputera. Discord i Telegram mogą ją przeczytać i widzą twój adres IP. Nazwy gier można pominąć.
- Darmowe gry w Epic, GOG i Prime Gaming (2.6.4, można wyłączyć): aplikacja czyta publiczne strony Epic, GOG i Amazona, bez logowania i bez plików cookie. Sklepy widzą twój adres IP; Epic i GOG dostają też dwie litery twojego kraju.
- Steam Replay (2.6.8, można wyłączyć): po otwarciu podsumowania roku aplikacja pyta Steam o twój Replay, używając logowania do Steam lub klucza Web API. Zapytanie trafia tylko do Steam i nic z odpowiedzi nie jest zapisywane.
- Wczytanie czcionki (3.6.1): dopiero gdy klikniesz „Wczytaj”, program pobiera plik od Google (fonts.gstatic.com oraz fonts.google.com, jeśli plik się przeniósł). Google widzi wtedy twój adres IP i to, o którą czcionkę chodzi. Bez tego kliknięcia nikt nie jest pytany.

## Sekrety

- **Hasło do Steam:** nigdy niepotrzebne, nigdy niezapisywane.
- **Wszystkie inne sekrety** (klucz API, parowanie telefonu, klucz AI, klucz IsThereAnyDeal/SteamGridDB, zapamiętane logowanie do Steam): w `config.json`, zaszyfrowane AES-256-GCM (`sia1:…`). Klucz główny leży w sejfie systemu (Windows DPAPI, pęk kluczy macOS, Secret Service w Linuksie) albo, bez sejfu, w pliku klucza czytelnym tylko dla ciebie (`master_key.json`). Dziennik automatycznie ukrywa klucze, ciasteczka i kody.
- **Nowy PC lub konto (1.3.6):** *Ustawienia → Szyfrowanie i przeprowadzka → Utwórz paczkę przeprowadzki*, wybierz hasło, skopiuj folder danych i paczkę, a potem na nowym PC *Importuj paczkę przeprowadzki*.
- Nie udostępniaj `config.json` ani zrzutów ekranu ustawień.

## Usunięcie wszystkiego

Odinstaluj program, potem usuń `Dokumenty/Steam Idle Automation` i folder klucza głównego: Windows `%LOCALAPPDATA%\SteamIdleAutomation`, macOS `~/Library/Application Support/SteamIdleAutomation` (oraz wpis pęku kluczy `SteamIdleAutomation`), Linux `~/.config/SteamIdleAutomation`.

## Zaglądanie do steam_cache.db (1.3.1)

`steam_cache.db` to zwykły plik SQLite, który otworzy każda przeglądarka SQLite. Dobrze sprawdza się darmowy [DB Browser for SQLite](https://sqlitebrowser.org):

1. Zainstaluj DB Browser for SQLite i wybierz *Plik → Otwórz bazę danych tylko do odczytu…*, potem `steam_cache.db` w folderze cache (*Ustawienia → Folder cache → Otwórz*). Tryb tylko do odczytu jest bezpieczny także przy działającej aplikacji.
2. Karta *Przeglądaj dane*, tabela `docs`: `doc` to pamięć (np. `steam_catalog`), `key` to wpis (często AppID), `value` to wpis w JSON. Wpisz tekst w wierszu filtra nad kolumną, aby szukać, np. `steam_catalog` pod `doc` i `620` pod `key`.
3. Tabela `doc_info` pokazuje, kiedy każda pamięć zmieniła się ostatnio, tabela `meta` wersję formatu i czas ostatniego odświeżenia każdej pamięci.
4. Karta *Wykonaj SQL* odpowiada na pytania, np. `SELECT key, value FROM docs WHERE doc='prices_cache' LIMIT 50;`.
5. Wolisz zwykły plik? *Ustawienia → Zarządzanie cache → Eksportuj do JSON* zapisuje wybraną pamięć do `<folder cache>\export\<pamięć>.json`. Nie edytuj bazy, gdy aplikacja działa.
