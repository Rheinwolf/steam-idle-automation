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
| `eta_stats.json` | czego nauczyło się szacowanie czasu |
| `first_seen.json` | kiedy gra pojawiła się pierwszy raz (ochrona zwrotu) |
| `own_prices.json` | twoje własne ceny (cel ceny za godzinę) |
| `free_watch.json`, `wishlist_alerts.json` | pamięć strażnika i alarmu promocji |
| `keys_redeemed.json` | aktywowane klucze, **zamaskowane** |
| `remote_tls_cert.pem`, `remote_tls_key.pem`, `remote_tls.json` | certyfikat pilota w telefonie |
| `steam_idle.log` (+ części) | plik dziennika |
| `savegames/`, `collections_backup/` | kopie zapasowe |
| `location.json` (na użytkownika) | który folder danych jest aktywny |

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
