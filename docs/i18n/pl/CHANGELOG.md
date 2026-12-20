# Dziennik zmian

> 🌍 [English](../../../CHANGELOG.md) · Polski

Zmiany dotyczące obu programów są tu podane **raz**, od najnowszych. Dwa dzienniki programów poniżej podają tylko to, co zmieniło się w danym programie.

Steam Idle Automation składa się z dwóch niezależnych programów, każdy z własnym dziennikiem zmian:

- 🐍 [Steam Idle Automation (Python/Tkinter)](CHANGELOG-Python.md)
- 🎯 [Steam Idle Automation (Flutter/Dart)](CHANGELOG-Flutter.md)

## [3.6.5] – 2026-12-20

### Bezpieczeństwo – Parowanie zapisane zaszyfrowane, kody jednorazowe, komputer zostaje odnaleziony
- **Zaszyfrowane sekrety (Windows):** klucz Steam Web API, kod i sekret parowania telefonu, klucz AI i klucz IsThereAnyDeal są zapisywane w `config.json` jako `dpapi1:…`, zaszyfrowane Twoim logowaniem do Windows (DPAPI, sejf, którego Edge i Chrome używają do haseł). Jawne wartości ze starszych wersji są szyfrowane przy pierwszym uruchomieniu. Kopii na innym komputerze lub koncie Windows nie da się otworzyć – tam trzeba sparować ponownie. Linux i macOS zostają przy jawnym tekście.
- **Kody jednorazowe:** aplikacja wysyła teraz kod zmieniający się co 30 sekund (TOTP wg RFC 6238, HMAC-SHA256, 8 cyfr) zamiast kodu parowania. Komputer przyjmuje bieżący kod ±30 sekund i podaje telefonowi swój czas, gdy zegary się różnią. Strona w przeglądarce i starsze wersje aplikacji nadal używają kodu parowania.
- **Własne hasło:** *Pilot → Hasło do kodów jednorazowych …* tworzy nowe hasło o długości 128 znaków lub przyjmuje Twoje (16 do 128 widocznych znaków). Sparowane telefony skanują potem kod QR ponownie. Nowe parowanie (*Nowy kod*) automatycznie dostaje takie 128-znakowe hasło.
- **Komputer zostaje odnaleziony:** gdy router da komputerowi nowy adres, aplikacja pyta sieć domową (rozgłoszenie UDP na porcie pilota). Komputer odpowiada tylko identyfikatorem wyliczonym z sekretu, a aplikacja sama zapamiętuje nowy adres.
- Parowanie przetrwało restarty już wcześniej (było w `config.json`); teraz jest zaszyfrowane i przetrwa też nowy adres IP.

## [3.6.4] – 2026-12-20

### Zmieniono – Jeden wspólny dziennik zmian
- Zmiany dotyczące obu programów są teraz zapisywane **raz** w `CHANGELOG.md` i na początku informacji o wydaniu (*Nowości w obu programach*). Dzienniki Pythona i Fluttera podają tylko własne zmiany, a poza tym *Brak własnych zmian*.

## [3.6.3] – 2026-12-20

### Dodano – Katalog indeksuje cały Steam, z oknem statystyk
- **Każda aplikacja, każdy rodzaj:** katalog Steam obejmuje teraz gry, dema, DLC, mody, oprogramowanie, ścieżki dźwiękowe, filmy i sprzęt i zapamiętuje dane sklepu każdej pozycji – rodzaj, darmowa czy nie, cenę, rabat, pakiet, grę podstawową, demo, osiągnięcia i karty kolekcjonerskie (`IStoreBrowseService/GetItems`, bez klucza, 200 aplikacji na zapytanie). Dane starsze niż jeden dzień są pobierane ponownie; dema znalezione na stronie gry trafiają do katalogu.
- **Osiągnięcia:** liczby osiągnięć i sprawdzanie profilu Steam dotyczą już tylko aplikacji, które naprawdę mają osiągnięcia, więc pełny przebieg jest dużo krótszy.
- **Free Packages** najpierw odczytuje z katalogu grę podstawową i test płatna/darmowa oraz dodaje do listy darmowych kandydatów z katalogu, których jeszcze nie masz (0 € z pakietem, free to play).
- **Statystyki katalogu …:** nowe okno pokazuje, ile aplikacji każdego rodzaju ma Steam, ile jest teraz darmowych, free to play, rozdawanych (100 % rabatu) lub przecenionych, ile ma osiągnięcia i karty, ile z nich masz i jak daleko jest sprawdzanie profilu.
- **Potencjał osiągnięć:** karta Osiągnięcia pokazuje też, ile osiągnięć miałbyś po aktywowaniu wszystkich free packages i odblokowaniu każdego osiągnięcia w nich (*Potencjał …*: twoje osiągnięcia, free packages, których jeszcze nie masz, ich osiągnięcia, suma, co zostało i free packages z największą liczbą osiągnięć). Aplikacje, które już masz, liczą się raz.
