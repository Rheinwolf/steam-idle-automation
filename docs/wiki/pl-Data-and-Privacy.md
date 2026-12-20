# Dane i prywatność

## Gdzie są moje dane?

Domyślnie w **`Dokumenty/Steam Idle Automation`** – wspólnie dla obu programów i wszystkich wersji. *Ustawienia → Folder danych* pozwala przełączyć na: obok programu (portable), systemowy folder danych aplikacji albo dowolny folder. Istniejące pliki są kopiowane, nic nie jest usuwane.

## Pliki

| Plik | Zawartość |
|---|---|
| `config.json` | wszystkie ustawienia |
| `done.json` / `achievements_done.json` | ukończone gry (aby zatrzymać i kontynuować) |
| `claimed_free.json` | odebrane i pominięte darmowe pakiety, licznik aktywacji |
| `free_cache.json`, `appdetails_cache.json`, `license_kinds_cache.json`, `store_tags_cache.json`, `prices_cache.json` | pamięć podręczna danych ze sklepu Steam; `free_cache.json` i `appdetails_cache.json` są zapisywane czytelnie, jeden wpis w wierszu (3.3.8) |
| `steam_catalog.json` (3.6.2) | wszystkie pamięci podręczne, we własnym folderze (domyślnie `<folder danych>\cache`, do zmiany w ustawieniach); nowość w 3.6.2: `steam_catalog.json` = każda aplikacja Steam z liczbą osiągnięć |
| `eta_stats.json` | czego nauczyło się szacowanie czasu |
| `window_python.json`, `window_flutter.json` | gdzie okno było ostatnio (monitor, pozycja, rozmiar, zmaksymalizowane/pełny ekran) |
| `first_seen.json` | kiedy gra pojawiła się pierwszy raz (ochrona zwrotu) |
| `own_prices.json` | twoje własne ceny (cel ceny za godzinę) |
| `free_watch.json`, `wishlist_alerts.json` | pamięć strażnika i alarmu promocji |
| `keys_redeemed.json` | aktywowane klucze, **zamaskowane** |
| `remote_tls_cert.pem`, `remote_tls_key.pem`, `remote_tls.json` | certyfikat pilota w telefonie |
| `steam_idle.log` (+ części) | plik dziennika |
| `savegames/`, `collections_backup/` | kopie zapasowe |
| `location.json` (na użytkownika) | który folder danych jest aktywny |

## Czytelne, posortowane pliki (3.6.0)

Wszystkie pliki JSON są zapisywane czytelnie, jeden wpis w wierszu, posortowane od A do Z i od 0 do nieskończoności (AppID według wartości: 9, 10, 100). Nowy wpis, na przykład nowo sprawdzona gra, trafia na swoje miejsce zamiast na koniec. Listy, w których kolejność ma znaczenie (reguły kolekcji, wyniki wyszukiwania, osie czasu), zachowują swoją kolejność. Plik dziennika nie jest zmieniany.

## Bezpieczny zapis i odzyskiwanie (3.4.5)

- Każdy plik jest najpierw zapisywany do pliku tymczasowego o unikalnej nazwie, sprawdzany i dopiero wtedy podmieniany. Awaria, zanik prądu czy pełny dysk pozostawiają poprzednią wersję nietkniętą.
- Przed każdym zapisem ostatnia dobra wersja zostaje jako `<plik>.bak` (jedna kopia na plik). Jeśli przy starcie plik jest uszkodzony, program automatycznie przywraca go z `.bak`, zachowuje uszkodzony jako `<plik>.corrupt` i informuje o tym.
- Oba programy mogą działać jednocześnie: zapis obejmuje tylko ustawienia, które naprawdę zmieniłeś, a zmiany drugiego programu zostają zachowane (przy tym samym ustawieniu wygrywa późniejszy zapis). Listy ukończonych gier są scalane, nic nie ginie.
- Jeśli zapis się nie powiedzie (pełny dysk, brak uprawnień), pojawi się jasny komunikat – nigdy nie jest to pokazywane jako zapisane.

## Co trafia dokąd

- Program rozmawia **tylko** ze Steam (sklep, społeczność, Web API) oraz – jeśli z nich korzystasz – z IsThereAnyDeal i GitHubem (sprawdzanie aktualizacji).
- Bez telemetrii, bez konta u nas, bez chmury.
- Pilot w telefonie: telefon ↔ komputer bezpośrednio, szyfrowane.

## Sekrety

- **Hasło Steam:** nigdy niepotrzebne, nigdy niezapisywane.
- **Ciasteczka sklepu:** w Windows w Menedżerze poświadczeń; gdzie indziej w `config.json` tylko przy włączonym *Zapamiętaj mnie*.
- **Klucz API:** w `config.json`. Dziennik automatycznie ukrywa klucze, ciasteczka i kody.
- Nie udostępniaj `config.json` ani zrzutów ekranu ustawień.

## Usunięcie wszystkiego

Odinstaluj program, potem usuń `Dokumenty/Steam Idle Automation`. W Windows usuń wpis `SteamIdleAutomation/FreePackagesCookies` z Menedżera poświadczeń.
