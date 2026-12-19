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

## W drodze

Zainstaluj [Tailscale](https://tailscale.com/) na komputerze i telefonie i użyj adresu oznaczonego *Tailscale* (100.x.x.x). Nie otwieraj portu w routerze.

Programiści: API jest opisane w [`docs/REMOTE_API.md`](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/REMOTE_API.md).
