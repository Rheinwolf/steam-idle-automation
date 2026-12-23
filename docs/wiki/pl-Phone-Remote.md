# Pilot w telefonie 📱

Steruj programem na komputerze z telefonu – bez chmury, bez konta. Telefon rozmawia bezpośrednio z twoim komputerem.

## Dwa sposoby

| | Strona w przeglądarce | Aplikacja |
|---|---|---|
| Instalacja | nic – otwórz stronę, *Dodaj do ekranu głównego* | `.apk` Android / `.ipa` iPhone z wydania |
| Kilka komputerów | nie | tak |
| Powiadomienia w tle | ograniczone | tak |

## Włączanie (komputer)

*Ustawienia → Pilot w telefonie → Włącz.* Pojawi się **kod QR**, **8-znakowy kod parowania** i adresy komputera. Za pierwszym razem w Windows: zezwól w pytaniu zapory.

## Parowanie (telefon)

- **Przeglądarka:** zeskanuj kod QR aparatem (ta sama sieć Wi-Fi).
- **Aplikacja:** *Dodaj komputer → Skanuj kod QR*.

## Instalacja aplikacji

- **Android:** pobierz `SteamIdleAutomation-vX.Y.Z-Android.apk`, otwórz, raz zezwól na *Instalowanie nieznanych aplikacji*. Aktualizacje instalują się na starą wersję.
- **iPhone:** pobierz `…-iOS-unsigned.ipa` i zainstaluj przez [Sideloadly](https://sideloadly.io/) z darmowym Apple ID. Apple pozwala takim aplikacjom działać 7 dni; Sideloadly odnawia je, dopóki działa na komputerze.

## Co możesz robić

Przegląd z postępem i pozostałym czasem; start/stop Czasu gry, Osiągnięć i Free Packages; listy z wyszukiwaniem; uruchamianie pojedynczych gier; zmiana liczby gier naraz; czytanie dziennika; powiadomienia (cel osiągnięty, pakiety dodane, przebieg zakończony). Osiągnięcia startują dopiero po potwierdzeniu w telefonie.

**Alarm offline:** jeśli komputer jest nieosiągalny przez 30 minut (15–240, ustawiane dla każdego PC), telefon powiadomi raz i ponownie, gdy wróci.

## Bezpieczeństwo

- **Domyślnie wyłączony.**
- Każde żądanie wymaga kodu parowania; 10 błędnych kodów blokuje adres na minutę. *Nowy kod* rozłącza wszystkie telefony.
- **Szyfrowanie (3.2.1):** HTTPS z certyfikatem, który komputer tworzy sam. Kod QR zawiera jego odcisk, więc aplikacja akceptuje tylko *twój* komputer (pinning) – nikt w tej samej sieci Wi-Fi nie podsłucha. Od 3.2.6 certyfikat jest tworzony sprawdzoną biblioteką `cryptography`/OpenSSL.
- **Nowy certyfikat:** nigdy / przy każdym starcie (domyślnie) / co X dni lub tygodni. Sparowane telefony przejmują go same.
- Przeglądarka ostrzega raz na certyfikat (własnoręcznie podpisany) – to normalne.

## Pozostaje sparowany (3.6.5)

- Kod parowania, hasło parowania, klucz API Steam, klucz IsThereAnyDeal i klucz AI są zapisane **zaszyfrowane** w `config.json` (DPAPI Windows – tylko Twoje konto Windows na tym PC może je otworzyć). Jawne wartości ze starszych wersji są szyfrowane przy pierwszym uruchomieniu. Po ponownym uruchomieniu aplikacji lub PC telefon po prostu łączy się ponownie.
- Aplikacja na telefon trzyma parowania w bezpiecznym magazynie telefonu (Keystore / Keychain).
- **Nowy adres IP?** Aplikacja pyta w sieci domowej o swój PC (po identyfikatorze utworzonym z hasła parowania) i sama przejmuje nowy adres. iPhone: aplikacje instalowane przez sideloading mogą nie móc wysłać tego wyszukiwania – wpisz nowy adres raz.

## Kody jednorazowe (3.6.5)

- Aplikacja nie wysyła już stałego kodu, tylko **8-cyfrowy kod jednorazowy** (TOTP, RFC 6238, HMAC-SHA256), który zmienia się co 30 sekund i powstaje z hasła parowania. Przechwycony kod po pół minucie jest bezwartościowy.
- Nowe parowanie dostaje losowe **hasło o długości 128 znaków**. *🔑 Hasło do kodów jednorazowych …* tworzy nowe lub przyjmuje Twoje (16–128 widocznych znaków). Zmiana rozłącza wszystkie telefony – zeskanuj kod QR ponownie.
- Zegary telefonu i PC mogą się nieco różnić; aplikacja sama to koryguje. Strona w przeglądarce nadal używa kodu parowania.

## Ustawienia aplikacji (3.6.5)

Ikona zębatki w aplikacji: **Ekran startowy** – automatycznie (od razu do PC, gdy wyświetlany jest tylko jeden), zawsze przegląd, ostatnio otwarty PC lub stały PC. **Wyświetlane PC** – ukryj PC, których nie używasz; pozostają sparowane.

## Aplikacja na iPhone'a z Liquid Glass (3.8.5)

- Od 3.8.5 aplikacja na iPhone'a jest natywna (SwiftUI). Na **iOS 26** wygląda jak *Liquid Glass* od Apple, na iOS 17–18 jak szkło matowe. Zainstaluj `…-iOS-unsigned.ipa` przez Sideloadly jak dotąd – sparowane komputery zostają.
- **Ustawienia → Wygląd** wybiera styl (automatycznie, Liquid Glass, szkło matowe, pełne karty), szkło przezroczyste lub zwykłe, kolor akcentu, tło (zorza, gradient, okładka gry, jednolite), ciemny/jasny i wibrację. **Zaawansowane** rozwija zaokrąglenie, odstęp, łączenie, pasek kart i stanu (iOS 26), okładki, pierścień lub pasek, odświeżanie, rozmiar dziennika i *pytaj przed zatrzymaniem*. Zalecane wartości są oznaczone.
- Ikona dopasowuje się do ekranu początkowego: jasna, ciemna, barwiona, a na iOS 26 przezroczyste lub barwione szkło. iPhone'y poniżej iOS 17 mogą używać klasycznej wersji Flutter (`…-iOS-Flutter-classic.ipa` w ZIP-ie All-Files).

## Push na telefon (4.3.1)

Dociera nawet wtedy, gdy aplikacja w telefonie jest zamknięta albo jesteś poza domem. Wiadomości pokazuje darmowa aplikacja ntfy. Przechodzą przez jej serwer, który może je czytać i widzi adres internetowy tego komputera.

1. Zainstaluj na telefonie darmową aplikację ntfy (App Store lub Google Play).
2. Dotknij + i wpisz poniższą nazwę kanału.
3. Wyślij test.

- **Jak to działa:** Apple nie pozwala na push w aplikacjach zainstalowanych przez Sideloadly, dlatego wiadomości odbiera darmowa aplikacja *ntfy* (iPhone i Android). Włącz, wpisz raz prywatny kanał w ntfy, wyślij test.
- **Alarm, gdy komputer zamilknie:** jeśli komputer się zawiesi albo straci prąd lub internet, telefon odezwie się po 30 minutach (można zmienić). Alarm czeka na serwerze, a komputer odsuwa go, dopóki działa.
- **Także z telefonu:** aplikacje mobilne mają nową sekcję, która włącza push, pokazuje i kopiuje kanał oraz wysyła test.
- **Ty decydujesz:** domyślnie wyłączone, bo wiadomości przechodzą przez serwer ntfy. Można ustawić między innymi, co ma być zgłaszane, ciche godziny, zbieranie, ważność, dzienny limit i własny serwer, także w trybie serwera bez okna.
- ntfy.sh ogranicza liczbę wiadomości na adres internetowy i dzień. Za VPN-em dzielisz ją z obcymi. Darmowe konto ntfy i jego token dają własny limit.

## Poranny raport (4.3.9)

Krótka wiadomość każdego ranka: ile godzin przybyło od ostatniego raportu, nowe darmowe gry, osiągnięcia i błędy. To, co idzie przez obcy serwer push, zawiera tylko liczby, chyba że zezwolisz tam na nazwy gier.

- **Co rano na telefonie:** ile godzin przybyło od ostatniego raportu i w których grach, nowe darmowe gry, osiągnięcia, błędy i to, co właśnie działa. Raport przychodzi do aplikacji na telefonie, a także przez ntfy, jeśli wiadomości push są włączone.
- **Nic nie liczy się podwójnie:** program zapamiętuje zdjęcie twojej biblioteki i porównuje je następnego ranka. Zatrzymania, pauzy i aktualizacje w międzyczasie niczego nie zmieniają.
- **Niewiele opuszcza twój dom:** to, co idzie przez serwer ntfy, zawiera tylko liczby. Nazwy gier trafiają tam tylko wtedy, gdy sam to włączysz.
- **Ty decydujesz:** godzina i dni, zawartość, liczba nazw, jak późno raport może jeszcze przyjść, gdy komputer był wyłączony, brak wiadomości, gdy nic się nie wydarzyło. Przycisk pokazuje raport w każdej chwili.

## W drodze

Zainstaluj [Tailscale](https://tailscale.com/) na komputerze i telefonie i użyj adresu oznaczonego *Tailscale* (100.x.x.x). Nie otwieraj portu w routerze.

**Proton VPN i podobne tu nie pomogą:** prowadzą telefon do internetu, a nie do Twoich urządzeń, a Android pozwala na jeden VPN naraz. Tailscale (darmowy do użytku prywatnego) łączy Twoje urządzenia bezpośrednio i szyfrowanie.

Programiści: API jest opisane w [`docs/REMOTE_API.md`](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/REMOTE_API.md).
