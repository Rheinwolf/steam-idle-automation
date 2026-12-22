# Pierwsze kroki

## Pierwsze uruchomienie w 4 krokach

1. **Uruchom Steam** i zaloguj się.
2. **Uruchom Steam Idle Automation.** Twoje konto zostanie znalezione automatycznie (`loginusers.vdf`), a biblioteka wczyta się z lokalnej pamięci podręcznej Steam – bez klucza API.
3. **Test:** kliknij **Test (2 min)**. Na liście znajomych Steam powinno pojawić się „Gra w Spacewar” (AppID 480, darmowa gra testowa Valve). Jeśli tak, wszystko działa.
4. **Start:** wybierz ⏱ **Czas gry** lub 🏆 **Osiągnięcia** i kliknij **▶ Start**.

Możesz w każdej chwili zamknąć okno. Uruchomione gry zatrzymają się czysto, a następny start zacznie tam, gdzie skończyłeś.

> 👋 Przy pierwszym uruchomieniu otwiera się ekran powitalny: wybierz tam język, okno, wygląd i konto, obejrzyj krótkie wprowadzenie albo je pomiń. Znajdziesz go ponownie w *Ustawienia → Ekran powitalny*.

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
