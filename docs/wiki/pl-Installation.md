# Instalacja

## 1. Wybierz właściwy plik

Otwórz [Releases](https://github.com/Rheinwolf/steam-idle-automation/releases) i pobierz plik dla swojego systemu (`X.Y.Z` to wersja):

| System | Plik | Co to jest |
|---|---|---|
| Windows – oba programy | `SteamIdleAutomation-vX.Y.Z-Windows-Setup.exe` | jeden animowany instalator dla obu programów i obu architektur (x64/ARM64), zaznacz, co chcesz |
| Linux – oba programy | `…-Linux-Setup.run` | jeden Setup dla obu programów: `sh <plik>`, wybierz Pythona, Fluttera lub oba; pokazuje nową instalację lub aktualizację; animowany, sam wybiera x86_64 lub ARM64 |
| macOS – oba programy | `…-macOS-Setup.dmg` | obie aplikacje w jednym obrazie dysku: przeciągnij wybraną(e) do *Aplikacji* |
| Windows – Flutter | `…-Flutter-Dart-Setup.exe` / `…-Flutter-Dart-Portable.exe` | instalator / jeden plik bez instalacji |
| Windows – Python | `…-Python-Tkinter-Setup.exe` / `…-Python-Tkinter-Portable.exe` | instalator / jeden plik bez instalacji |
| Windows ARM64 (np. Snapdragon) | `…-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe` | natywne okno ARM64; część Steam działa w emulacji x64 systemu Windows |
| macOS (Apple Silicon) | `…-Python-Tkinter-macos-arm64.dmg` / `…-macos-arm64-Portable.zip` | przeciągnij do *Aplikacji* / rozpakuj i uruchom |
| Linux x86_64 / Steam Deck | `…-linux-amd64.deb`, `…-linux-x86_64.tar.gz`, `…-linux-x86_64-Portable.AppImage` | pakiet / archiwum z `install.sh` / jeden plik |
| Linux arm64 | to samo z `arm64` | |
| Android | `…-Android.apk` | aplikacja na telefon, zobacz [Pilot w telefonie](pl-Phone-Remote) |
| iPhone | `…-iOS-unsigned.ipa` | instalacja przez Sideloadly |
| Kod źródłowy | `steam-idle-automation-….zip` | uruchom przez `start.bat` / `./start.sh` |
| Steam Deck | `…-Steam-Deck.zip` | wtyczka do Decky Loader, nie rozpakowywać, zobacz [Steam Deck](pl-Phone-Remote#steam-deck-435) |

**Setup czy Portable?** Setup = instaluje się jak każdy program, z wpisem w menu Start i deinstalatorem. Portable = jeden plik, który możesz położyć gdziekolwiek (także na pendrivie); usuwasz go i znika.

## 2. Instalacja

- **Setup Windows:** kliknij dwukrotnie, potwierdź pytanie Windows (UAC), klikaj *Dalej* aż do *Zakończ*. Nowszy Setup później po prostu aktualizuje program: pomija strony licencji i folderu i pokazuje tylko *Zachowaj skrót na pulpicie* (zaznaczone, gdy skrót jest teraz na pulpicie – odznacz, aby go usunąć). Jeśli program działa, Setup najpierw pyta i go zamyka (łagodnie, siłą po 6 sekundach).
- **Instalator Windows (animowany):** `…-Windows-Setup.exe` pokazuje dla każdego programu, czy zostanie zainstalowany od nowa, czy zaktualizowany, najpierw zamyka uruchomiony program i kopiuje z listą plików na żywo. Jeśli animacja nie może się uruchomić (lub z `/VERYSILENT`), działa klasyczny kreator. Wszystkie inne pliki z tabeli – osobne instalatory, Portable, macOS, Linux – są w `…-All-Files.zip` na stronie wydania.
- **Przejrzystsza strona wydania (3.9.4):** każda platforma ma jeden wiersz z polem Setup i polem Portable. Nowość: jeden plik `…-Portable.zip` na platformę z oboma programami. Pliki dla Maca i iPhone'a pojawiają się po wydaniu.
- **Setup Linux (.run):** `sh SteamIdleAutomation-vX.Y.Z-Linux-Setup.run`. Od 4.0.3 jeden plik dla x86_64 i ARM64 z tym samym animowanym oknem co w Windows. Bez pulpitu lub gdy okno nie może się otworzyć, pyta proste menu (`--classic` używa go zawsze). Pokazuje dla każdego programu nową instalację lub aktualizację, pyta, który chcesz (okno lub menu tekstowe), najpierw zamyka działający program i instaluje w katalogu domowym (bez `sudo`). Bez pytań: `--yes --all` (lub `--python` / `--flutter`).
- **Portable Windows:** kliknij dwukrotnie plik `.exe`. SmartScreen może ostrzec („nieznany wydawca”) – *Więcej informacji → Uruchom mimo to*.
- **macOS:** otwórz `.dmg`, przeciągnij aplikację do *Aplikacji*. Pierwsze uruchomienie: prawy klik → **Otwórz** (aplikacja nie jest podpisana przez Apple). Albo w Terminalu: `xattr -cr /Applications/SteamIdleAutomation.app`.
- **Linux .deb:** `sudo apt install ./SteamIdleAutomation-….deb`
- **Linux .tar.gz:** rozpakuj, potem `./install.sh` (bez `sudo`).
- **Linux AppImage:** nadaj prawa wykonania przez `chmod +x` (lub *Właściwości → Zezwól na uruchamianie*), potem kliknij dwukrotnie.

## 3. Czego jeszcze potrzebujesz

- **Klienta Steam**, uruchomionego i zalogowanego (do czasu gry i osiągnięć).
- Opcjonalnie: **klucza Steam Web API** dla dokładnych czasów z chmury – zobacz [Pierwsze kroki](pl-Getting-Started).
- Program **automatycznie** używa własnej biblioteki Steam `steamclient64.dll` (`steamclient.so` / `steamclient.dylib`) – nie trzeba instalować żadnej gry. `steam_api64.dll` z gry to już tylko opcja debugowania w ustawieniach.

## Aktualizacje

Każdy program przy starcie szuka nowszego wydania (można wyłączyć: `check_updates`). Najpierw pokazuje wspólne zmiany obu programów, potem własne, i pobiera tylko własne pliki.

**Od 3.6.8 – aktualizacja w kilka sekund, bez instalatora:** znaleziona aktualizacja jest pobierana w tle (`…-Update.zip`, ustawienie `update_mode`). Potem pojawia się **⟳ Update now**; jedno kliknięcie podmienia pliki programu i uruchamia aplikację ponownie w kilka sekund. Uruchomione gry Czasu gry i Osiągnięć działają dalej i są przejmowane przez nową wersję. Kopia przenośna przy pierwszej aktualizacji przenosi się do folderu `Steam Idle Automation (Python)` / `(Flutter)` obok.

**Od 3.9.3 – także przy instalacji dla wszystkich użytkowników (Program Files):** Windows pyta raz, czy program może wprowadzić zmiany; po *Tak* aktualizacja przebiega tak samo, bez Setup i z działającymi grami. Kopia z danymi tuż obok programu i kopia uruchamiana z kodu źródłowego nadal używają Setup lub strony pobierania.

**4.2.0 – Automatyczne aktualizacje, jak w telefonie:** **Trzy poziomy:** wyłączone, tylko pobieranie i powiadomienie (jak dotąd) albo samodzielna instalacja. Uruchomione gry działają dalej; okno znika na kilka sekund i wraca w to samo miejsce albo pozostaje ukryte, jeśli było ukryte. **Dobry moment:** samodzielna instalacja czeka, aż przez chwilę nie będziesz używać programu. Możesz też wybrać: nikogo przy komputerze, żadna gra nie działa, tylko zaraz po uruchomieniu albo od razu, a także tylko w określonych godzinach. Najpierw pojawia się komunikat z przyciskiem *Później*, a wersja, która się nie udała, nigdy nie jest sama próbowana ponownie. **Kiedy i jak często szuka:** od co minutę do co kilka miesięcy albo o stałej godzinie w stałym dniu. Przy krótkich odstępach odczytywany jest tylko numer najnowszej wersji, żeby nie osiągnąć limitu GitHuba. **Koniec z pytaniem Windows:** jeśli program jest zainstalowany dla wszystkich użytkowników, możesz raz zezwolić na aktualizacje w ustawieniach. Zadanie Harmonogramu zadań Windows robi wtedy tylko jedno: pobiera z GitHuba najnowszą gotową wersję tego programu, sprawdza ją i umieszcza na miejscu. Zezwolenie możesz cofnąć w każdej chwili, a sam program nadal działa bez uprawnień administratora. **Ostatnie kliknięcie:** krok do 4.2.0 jeszcze wymaga twojego udziału. Wszystkie opcje są w `config.json` (`update_mode`, `update_check_*`, `update_install_when` i inne).

**4.2.3 – Automatyczne aktualizacje i Free Packages:** **Free Packages nie wstrzymuje już aktualizacji:** działające Free Packages liczyło się jako zajęte nawet wtedy, gdy tylko czekało na koniec przerwy Steam, a to często trwa godzinami. Automatyczna aktualizacja nigdy więc nie dochodziła do głosu. Teraz instaluje się podczas tej przerwy; jeśli właśnie odbierane są pakiety, czeka najwyżej dziesięć minut. **Działa dalej od miejsca, w którym było:** po aktualizacji Free Packages samo pracuje dalej, z resztą przerwy i liczbą już odebranych pakietów.

**4.2.4 – Free Packages po aktualizacji:** **Działa dalej także bez zapisanego logowania:** jeśli zapamiętywanie logowania do Steam było wyłączone, Free Packages mogło po aktualizacji pozostać wyłączone, bo dwie części programu w tej samej chwili odczytywały logowanie z miniprzeglądarki i sobie przeszkadzały. Teraz jedna czeka na drugą. **Powolny start nie szkodzi:** aplikacja Flutter czeka na bibliotekę i logowanie, zamiast po cichu pomijać Free Packages.

**4.2.5 – Czas gry jest liczony tylko raz:** **Po aktualizacji:** gry działające podczas aktualizacji znów pokazują właściwe godziny. Wcześniej czas już rozegrany mógł być liczony podwójnie i gra pokazywała 29,5 godziny, choć miała dopiero 22. Gry zawsze kończyły się o właściwej porze, błędne było tylko wyświetlanie. W aplikacji Flutter dotyczyło to tylko gier uruchomionych przy 0 godzin. **Po zatrzymaniu lub pauzie:** sesja nie jest już dodawana do godzin, które Steam zdążył zaktualizować. Wcześniej takie gry uchodziły za ukończone i były pomijane przy następnym starcie, aż do ponownego uruchomienia programu.

**4.3.7 – Aplikacja pilnuje własnego czasu gry:** **Sama to zauważa:** co 10 minut aplikacja pyta Steam o jego własne godziny. Daje znać, gdy przez dwie godziny nic nie przybywa mimo działających gier, gdy pojedyncze gry nic nie dostają albo gdy różnica względem Steam przekracza 3 godziny. Wiadomość trafia do dziennika, na komputer i na telefon, a potem przychodzi odwołanie alarmu. **Prawie bez fałszywych alarmów:** Steam często podaje dane z opóźnieniem. Dlatego liczy się tylko prawdziwy czas działania, potrzeba kilku podejrzanych kontroli z rzędu, pauza, uśpiony komputer lub brak odpowiedzi Steam zaczynają czekanie od nowa, a aplikacja uczy się zwykłego opóźnienia Steam. **Twój wybór:** wszystkie limity są w ustawieniach pod „Czujka”. Na życzenie aplikacja raz uruchomi ponownie niemą grę. Potrzebny jest klucz Steam Web API; gier pożyczonych z rodziny nie da się sprawdzić.

**4.2.6 – Jedno miejsce dla wszystkich folderów:** **Każdy folder na swoim miejscu:** ustawienia i postęp, pamięci podręczne, obrazy sklepu, kopie zapisów gier, zrzuty ekranu i dzienniki są w jednym przeglądzie. Każda kategoria może mieć własne miejsce albo wszystko trafia do jednego folderu. *Domyślne* przywraca każdą z nich w dowolnej chwili. **Kopiuj, porównaj, dopiero potem usuń:** wybierz nowe miejsca i potwierdź. Program kopiuje każdy plik, porównuje kopię z oryginałem i dopiero potem usuwa oryginał. Jeśli coś pójdzie nie tak, wszystko zostaje na swoim miejscu. Dla ustawień i pamięci podręcznych program raz uruchamia się ponownie; działające gry działają dalej. **Gotowe na nową instalację:** jeśli w wybranym folderze są już ustawienia lub pamięci podręczne programu, pyta, czy ich użyć, czy odłożyć je na bok. Dzięki temu dane na innym dysku można nadal wykorzystać po ponownej instalacji Windows.

**4.1.6 – Setup aktualizuje, gdy gry są uruchomione:** **Gry działają dalej:** możesz uruchomić nowy Setup dla Windows lub Linuksa, gdy gry są włączone. Program przekazuje swoje gry i zamyka tylko okno, Setup wymienia pliki, a program sam wraca w nowej wersji i znów przejmuje gry. **Bezpieczny powrót:** jeśli program nie odpowiada lub otwarte są dwa okna, Setup pyta i najpierw zamyka program, jak dotąd. Jeśli Setup zostanie anulowany lub ulegnie awarii, program i tak wróci. **Od następnej aktualizacji:** działający program musi mieć wersję 4.1.6 lub nowszą. Przejście na 4.1.6 przez Setup zamknie go ostatni raz.

**4.1.4 – Okno aktualizacji z całą listą zmian:** Koniec z pustą aktualizacją: nowe wydanie jest na GitHubie 10 do 30 minut wcześniej niż jego pliki dla Windows. W tym czasie program mógł zaproponować tylko stronę pobierania. Teraz bierze najnowszą gotową wersję, informuje, że budowana jest jeszcze nowsza, i sam sprawdza ponownie. Duże okno ze wszystkimi wersjami: najpierw wszystkie wersje od twojej, niżej starsze, z wyszukiwaniem. Otwiera się też bez aktualizacji (Ustawienia, „Lista zmian”). W twoim języku: tekst pochodzi z przetłumaczonych list zmian na GitHubie, po angielsku tam, gdzie brakuje tłumaczenia. Zostaje w folderze pamięci podręcznej i można go czytać offline.

**4.2.8 – Aktualizacje same się zgłaszają (push):** **Powiadomienie zamiast pytania:** nowy wybór w *Ustawienia → Aktualizacje → W trakcie działania*: „Gdy tylko pojawi się wersja (push)”. Program utrzymuje otwarte połączenie z bezpłatną usługą ntfy.sh i dowiaduje się, gdy wersja jest gotowa. Nadal sam sprawdza, pobiera i weryfikuje wszystko na GitHubie, a raz dziennie zagląda tam na wypadek zgubionej wiadomości. Wyłączone, dopóki tego nie wybierzesz, bo ntfy.sh widzi twój adres IP. **Co 5 minut znaczy co 5 minut:** stała godzina z dniem, godziną i minutą zniknęła. Jeśli była wybrana, działa teraz odstęp ustawiony obok. **Tylko to, co ma znaczenie:** klasyczne okno ukrywa opcje aktualizacji, które przy twoim wyborze nic nie dają.

**4.2.9 – Okno wraca takie, jakie było:** **Po aktualizacji przy zminimalizowanym oknie:** jeśli okno było zminimalizowane podczas instalowania aktualizacji, wracało małe zamiast zmaksymalizowane. Program pamięta teraz, jak okno wyglądało przed zminimalizowaniem. **Przeniesione lub ukryte:** zmaksymalizowane okno przeniesione na inny monitor skrótem Win + Shift + strzałka następnym razem otworzy się tam, a okno ukryte obok zegara zachowuje ostatnie miejsce.

**4.3.1 – Powiadomienia push na telefon:** **Dociera także przy zamkniętej aplikacji:** gra osiągnęła cel, wszystko gotowe, coś się zatrzymało, dodano nowe darmowe pakiety. Wiadomość dociera teraz także poza domem, bez uruchomionej aplikacji w telefonie. **Jak to działa:** Apple nie pozwala na push w aplikacjach zainstalowanych przez Sideloadly, dlatego wiadomości odbiera darmowa aplikacja *ntfy* (iPhone i Android). Włącz, wpisz raz prywatny kanał w ntfy, wyślij test. **Alarm, gdy komputer zamilknie:** jeśli komputer się zawiesi albo straci prąd lub internet, telefon odezwie się po 30 minutach (można zmienić). Alarm czeka na serwerze, a komputer odsuwa go, dopóki działa. **Także z telefonu:** aplikacje mobilne mają nową sekcję, która włącza push, pokazuje i kopiuje kanał oraz wysyła test. **Ty decydujesz:** domyślnie wyłączone, bo wiadomości przechodzą przez serwer ntfy. Można ustawić między innymi, co ma być zgłaszane, ciche godziny, zbieranie, ważność, dzienny limit i własny serwer, także w trybie serwera bez okna.

**4.3.5 – Stan idle na Steam Decku:** **Prosto w trybie gry:** wtyczka do Decky Loader pokazuje w menu szybkiego dostępu (przycisk …), co robi komputer: czas gry, osiągnięcia, darmowe pakiety, pozostały czas i działające gry. Może je uruchamiać i zatrzymywać, i daje znać, gdy coś jest gotowe. **Szyfrowanie jak w aplikacji na telefon:** to samo sprawdzanie certyfikatu komputera i te same kody jednorazowe. Raz porównujesz odcisk i wpisujesz 8-znakowy kod. **Po swojemu:** co widać, jakie powiadomienia przychodzą, jak często sprawdzać i język można ustawić, z zalecanymi wartościami. **Jeszcze nie wypróbowano na prawdziwym Steam Decku:** testowano z prawdziwą częścią programu na komputer i naśladowanym ekranem Steam. Zgłoś, co na twoim Decku wygląda źle.

## Odinstalowanie

Windows: *Ustawienia → Aplikacje → Steam Idle Automation (…) → Odinstaluj*. Ustawienia i postęp w `Dokumenty/Steam Idle Automation` zostają; usuń ten folder ręcznie, jeśli chcesz usunąć wszystko.
