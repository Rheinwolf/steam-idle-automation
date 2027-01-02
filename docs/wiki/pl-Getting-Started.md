# Pierwsze kroki

## Pierwsze uruchomienie w 4 krokach

1. **Uruchom Steam** i zaloguj się.
2. **Uruchom Steam Idle Automation.** Twoje konto zostanie znalezione automatycznie (`loginusers.vdf`), a biblioteka wczyta się z lokalnej pamięci podręcznej Steam – bez klucza API.
3. **Test:** kliknij **Test (2 min)**. Na liście znajomych Steam powinno pojawić się „Gra w Spacewar” (AppID 480, darmowa gra testowa Valve). Jeśli tak, wszystko działa.
4. **Start:** wybierz ⏱ **Czas gry** lub 🏆 **Osiągnięcia** i kliknij **▶ Start**.

Możesz w każdej chwili zamknąć okno. Uruchomione gry zatrzymają się czysto, a następny start zacznie tam, gdzie skończyłeś.

## Asystent konfiguracji: krok po kroku przez najważniejsze ustawienia (2.9.1)

- **Przy pierwszym uruchomieniu** zadaje po jednym pytaniu w dziewięciu krótkich krokach: język, konto Steam, czas gry, wygląd, telefon, AI, obrazy i co ma się stać po zamknięciu okna. Dobre propozycje są już wybrane lub oznaczone jako „zalecane”.
- **Nic nie jest obowiązkowe:** „Pomiń” zamyka go w każdej chwili, a wszystko można później zmienić w ustawieniach. Osobom, które już używają programu, nie przeszkadza. Znajdziesz go w każdej chwili w ustawieniach, w sekcji „Ogólne”.

## Zakładki

| Zakładka | Co tam jest |
|---|---|
| 📊 Przegląd | listy Czasu gry i Osiągnięć, postęp, pozostały czas, start/stop |
| 🎁 Free Packages | wyszukiwanie i odbieranie darmowych pakietów, lista życzeń, klucze |
| ⚙ Ustawienia | wszystko, co da się ustawić, plus narzędzia (zapisy gier, miejsce na dysku, kolekcje …) |
| 📜 Dziennik | co program robi teraz, plik dziennika, limity dziennika |

## Z kluczem API czy bez?

| | bez klucza (lokalnie) | z kluczem *(zalecane)* |
|---|---|---|
| Konfiguracja | żadna | darmowy klucz, 1 minuta |
| Prywatny profil | działa | *Szczegóły gier* muszą być publiczne |
| Czasy gry | zsynchronizowane na tym komputerze | dokładne czasy z chmury ze wszystkich komputerów |
| Liczba osiągnięć | tylko gry w pamięci Steam | każda gra, od razu |
| Idle / odblokowywanie | identyczne | identyczne |

**Jak zdobyć klucz:** otwórz <https://steamcommunity.com/dev/apikey>, zaloguj się, wpisz `localhost` jako domenę, zaznacz pole i kliknij **Zarejestruj**. Skopiuj 32-znakowy klucz do *Ustawienia → Klucz API* i kliknij **Zapisz**. Twój 17-cyfrowy SteamID64 uzupełni się sam.

> 🔐 Traktuj klucz jak hasło: nigdy nie wklejaj go do czatu ani na zrzut ekranu.

## Dobre pierwsze ustawienia

- **Docelowy czas gry:** ile godzin ma osiągnąć każda gra (np. 26). Gry powyżej są pomijane.
- **Jednocześnie:** do 30 (Steam pozwala na 32 na konto; program zostawia ci 2).
- **Lista wykluczeń:** zostaw na niej gry z anty-cheatem.

Szczegóły każdego pola: [Spis ustawień](pl-Settings-Reference).

## Żywy węzeł na przeglądzie (4.0.0)

- **Jedno spojrzenie mówi, co działa:** każda uruchomiona gra to punkt światła wędrujący po stalowych drutach, pomarańczowy dla godzin i niebieski dla osiągnięć. Zielony punkt jest w drodze, gdy dodawane są darmowe pakiety. Dopóki coś działa, sam węzeł kołysze się w przestrzeni; gdy nic nie działa, stoi nieruchomo jak zimna stal i nie zużywa mocy obliczeniowej.
- **Nowości jako światło:** każde nowe osiągnięcie wysyła przez cały węzeł niebieski pierścień światła, każdy nowy darmowy pakiet zielony.
- **Wybór należy do ciebie:** w ustawieniach w części „Motyw” węzeł może się poruszać, stać w miejscu albo być wyłączony. W małym oknie przenosi się na kafelek „Działa teraz”, więc lista nie traci żadnego wiersza.

## Nowe okno działa płynnie (2.0.7)

- **Motywy i strony:** nowy motyw nie zamraża już okna. To, co widzisz, zmienia się od razu, reszta podąża za tym. Strony i menu otwierają się bez wolnej animacji, a duże grupy ustawień budują się stopniowo.
- **Biegnące światło:** wolna kometa sunie teraz równomiernie, zamiast poruszać się skokami.
- **Listy:** wszystkie uruchomione gry są zielone. Kliknięcie w puste miejsce usuwa zaznaczenie, a zaznaczenie zostaje przy swojej grze, gdy lista się skraca lub wydłuża. Enter otwiera zaznaczoną grę, menu gry informuje o brakującej licencji, a skopiowanie AppID jest potwierdzane.
