# Dziennik zmian

> 🌍 [English](../../../CHANGELOG.md) · Polski

Wszystkie istotne zmiany w tym projekcie są dokumentowane w tym pliku. Format jest zgodny z [Keep a Changelog](https://keepachangelog.com/pl/1.1.0/), a projekt stosuje [wersjonowanie semantyczne](https://semver.org/lang/pl/).

## [0.7.0] – 2026-12-13

### Dodano
- Więcej źródeł: darmowe licencje (`include_free_sub`), tytuły jeszcze niesprawdzone przez Valve, wszystkie aplikacje/narzędzia/programy zainstalowane w dowolnym folderze biblioteki Steam oraz własne AppID.
- Filtry w przeglądzie: Gry, Darmowe, Aplikacje i narzędzia, Własne AppID oraz wyszukiwanie po nazwie. Uruchamiane są tylko tytuły, które przejdą filtry.
- Przycisk 🔄 Odśwież; biblioteka wczytuje się automatycznie po otwarciu okna.

### Zmieniono
- Przegląd zawsze pokazuje całą bibliotekę: typ, godziny (rozegrane / cel), postęp w procentach i status (działa, czeka, otwarte, ukończone, wykluczone, odfiltrowane) każdego tytułu. Uruchomione tytuły są na górze.
- Ogólny pasek postępu obejmuje teraz całą bibliotekę (wykluczone i odfiltrowane tytuły się nie liczą).

### Naprawiono
- Komunikat o błędzie przy wczytywaniu biblioteki mógł zamknąć okno zamiast się wyświetlić.

## [0.6.0] – 2026-12-13

### Dodano
- Przycisk „🏆 Tylko osiągnięcia”: odblokowuje wszystkie osiągnięcia każdej gry, która je ma, bez nabijania czasu gry. Każda gra jest otwarta tylko kilka sekund, maksymalnie tyle naraz, ile ustawiono. Lista wykluczeń nadal obowiązuje; gry bez osiągnięć są pomijane.
- Osobny plik postępu `achievements_done.json`; lista ukończonych pokazuje odblokowane osiągnięcia dla każdej gry, a dziennik sumę z rundy.
- Opcja workera `--achievements-only`.

## [0.5.0] – 2026-12-13

### Zmieniono
- „Pomijaj powyżej” to teraz **docelowy czas gry**: każda gra działa tylko do lekkiego przekroczenia celu (+6 minut zapasu), np. 12,5 h i cel 13 h → działa 0,6 h. „Godziny na grę” to teraz górny limit jednej rundy.
- Kolejka zaczyna od gier najbliższych celu. Lista pokazuje, jak długo będzie działać każda gra, a szacowany pozostały czas uwzględnia czas każdej gry.
- Gra przerwana przez limit nie jest oznaczana jako ukończona i jest kontynuowana w następnej rundzie.

## [0.4.0] – 2026-12-13

### Dodano
- Podgląd na żywo: tabela uruchomionych gier ze statusem, czasem działania, pozostałym czasem i paskiem postępu; kafelki: uruchomione, oczekujące, ukończone i łączny pozostały czas; ogólny pasek postępu; listy „Następne” i „Ukończone w tej rundzie”.
- Nowoczesny ciemny wygląd z kartami (Przegląd, Ustawienia, Dziennik).

### Zmieniono
- Ustawienia są pogrupowane i opisane; pole testowego AppID jest wyraźnie oznaczone jako tylko dla przycisku Test, a przegląd informuje, że Start automatycznie wczytuje całą bibliotekę.

## [0.3.0] – 2026-12-13

### Dodano
- Interfejs graficzny (`start.bat`): pola na klucz API (ukryty), SteamID64, godziny na grę, liczbę gier jednocześnie, limit godzin, listę wykluczeń, osiągnięcia i język; przyciski Test, Pokaż listę, Start, Stop i Wyczyść listę ukończonych; dziennik na żywo i pasek stanu.
- Wczytywanie biblioteki przez `IPlayerService/GetOwnedGames`, łącznie z uruchamianymi grami free-to-play, z jasnymi komunikatami przy błędnym kluczu lub prywatnym profilu.
- Kolejka do 32 gier jednocześnie, pomijająca gry ukończone, wykluczone i długo grane; postęp w `done.json`, ustawienia w `config.json`.
- Szacowany łączny czas w widoku listy.
- Poprawne zamykanie wszystkich gier po kliknięciu Stop i przy zamykaniu okna.
- Pliki dziennika `steam_idle.log` (interfejs) i `test_worker.log` (skrypt testowy).

## [0.2.0] – 2026-12-13

### Dodano
- Proces w tle `steam_idle.worker`: rejestruje się w Steam z AppID gry przez `steam_api64.dll` (ctypes), działa przez ustalony czas i poprawnie się zamyka.
- Obsługa różnych wersji SDK (`SteamAPI_InitFlat`, `SteamAPI_Init`, `SteamInternal_SteamAPI_Init`; ISteamUserStats v010–v013 i stary dostęp; opcjonalne `RequestCurrentStats`).
- Opcjonalne odblokowanie wszystkich osiągnięć (`--achievements`, domyślnie wyłączone).
- Zatrzymanie przez plik stopu, nadzór procesu nadrzędnego lub Ctrl+C.
- `test_worker.bat`: test podwójnym kliknięciem z AppID 480 (Spacewar) przez 2 minuty.
- Testy automatyczne z udawanymi bibliotekami Steam i proces testowy.

## [0.1.1] – 2026-12-13

### Naprawiono
- Proces wydań pobiera teraz kod zwykłym gitem, ponieważ `actions/checkout` nie obsługuje repozytoriów SHA-256.

## [0.1.0] – 2026-12-13

### Dodano
- Szkielet projektu: README, licencja MIT, `.gitignore`, dziennik zmian.
- Automatyczny proces wydań i pakietów (GitHub Actions).
- Instrukcja instalacji i plan rozwoju.
- Tłumaczenia README i dziennika zmian na 16 języków (`docs/i18n/`).
