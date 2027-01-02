# Spis ustawień

Wszystkie ustawienia są zapisane w `config.json` w folderze danych. Nazwa w `code` to klucz w pliku.

Na szerokim ekranie strona Ustawień pokazuje grupy w maksymalnie trzech kolumnach: Python od ok. 2100 px szerokości okna (dwie od 1300 px). Węższe okna zachowują jedną kolumnę.

## Ogólne
| Klucz | Domyślnie | Znaczenie |
|---|---|---|
| `api_key` | puste | klucz Steam Web API (opcjonalny, 32 znaki) |
| `steam_id` | auto | twój 17-cyfrowy SteamID64 |
| `language` | auto | język programu: puste = język systemu (inaczej angielski) lub jeden z `en` `de` `fr` `es` `it` `pt-BR` `nl` `pl` `ru` `uk` `tr` `ja` `zh-CN` `zh-TW` `ko` `ar` `hi` `id` `vi` `th` `bn` `ur` `es-419` `pt-PT` `ms` `cs` `hu` `ro` `sv` `el` `bg` `da` `fi` `nb` `hr` `sk` `lt` `sl` `lv` `et` `ga`; działa po ponownym uruchomieniu (1.4.0) |
| `language_autofetch` | wł. | Automatycznie pobieraj brakujące języki. Wybrany język, język nieaktualny po aktualizacji oraz język telefonu, który o niego prosi. Wyłączone: tylko gdy tak powiesz. (3.6.0) |
| `setup_show` | `first` | Pokazuj asystenta konfiguracji: `first` (Tylko za pierwszym razem), `always` (Przy każdym uruchomieniu), `never` (Nigdy). Przechodzi krok po kroku przez najważniejsze ustawienia. Nigdy nie otwiera się sam po starcie z komputerem ani po aktualizacji. (2.9.1) |
| `steam_path` | auto | folder Steam |
| `steam_library` | `steamclient` | `steamclient` = własna `steamclient64.dll` Steam (zalecane); `game` = debug: `steam_api64.dll` z gry, inaczej ta od Steam. Stare `auto` zmienia się na `steamclient` |
| `check_updates` | wł. | `update_mode` = `off`: Mimo to szukaj nowych wersji i tylko powiadamiaj |
| `update_mode` | `load` | Automatyczne aktualizacje: `off` = Wyłączone, `load` = Tylko pobieraj i powiadom, gdy aktualizacja będzie gotowa (zalecane), `auto` = Instaluj samodzielnie, uruchomione gry działają dalej (1.7.7) |
| `update_check_start` / `update_check_plan` | true / `every` | Szukaj aktualizacji przy starcie programu / Podczas działania szukaj aktualizacji: `every` = Co pewien czas (zalecane), `push` = Gdy tylko pojawi się wersja (push) (1.7.7, 1.8.5) |
| `update_check_every` / `update_check_unit` | 6 / `hours` | Szukaj co (1–999) / Jednostka: `minutes` = minuty, `hours` = godziny, `days` = dni, `weeks` = tygodnie, `months` = miesiące (30 dni) (1.7.7) |
| `update_push_rest_hours` / `update_push_spread_seconds` | 24 / 30 | Push: dla pewności i tak szukaj co (godziny) / Push: po wiadomości odczekaj losowo, najwyżej (sekundy) (1.8.5) |
| `update_install_when` / `update_quiet_minutes` | `unused` / 5 | Dobry moment: `unused` = Gdy przez chwilę nie używam tego programu (zalecane), `away` = Gdy nikogo nie ma przy komputerze (bez myszy i klawiatury), `no_games` = Gdy nie działa tu żadna gra, `start` = Tylko tuż po uruchomieniu programu, `now` = Od razu po pobraniu / Czekaj tyle bez używania (minuty) (1.7.7) |
| `update_hours_on` / `update_hours_from` / `update_hours_to` | false / 2 / 7 | Instaluj tylko o określonych godzinach / Od (godzina, 0–23) / Do (godzina, 0–23) (1.7.7) |
| `update_countdown_seconds` / `update_later_hours` / `update_tell_after` | 30 / 4 / true | Uprzedź tyle wcześniej (sekundy, 0 = wcale) / „Później” oznacza: ponownie po (godziny) / Powiadom potem, co zainstalowano (1.7.7) |
| `qt_update_note` | `system` | Pokazuj powiadomienia o aktualizacjach: `system` = Jako powiadomienie Windows, `window` = W oknie programu, `both` = Oba. Jeśli Windows zatrzyma powiadomienie (wyłączone, sesja skupienia), pojawi się ono w oknie. (2.3.5) |
| `qt_title_update` / `qt_title_log` | true / true | Przycisk aktualizacji na pasku tytułu / Przycisk listy zmian na pasku tytułu (2.3.5) |
| `qt_title_click` | `now` | Kliknięcie „Aktualizuj do v…”: `now` = Aktualizuje od razu, `window` = Najpierw pokazuje, co nowego (2.3.5) |
| `qt_update_card` | true | Mała karta, gdy okno znika na czas aktualizacji. Informuje, że trwa aktualizacja. Nie pojawia się, gdy okno było ukryte lub zminimalizowane. (2.3.5) |
| `update_min_age_hours` / `update_min_gap_hours` | 0 / 0 | Instaluj tylko wersje wydane co najmniej tyle temu (godziny) / Co najmniej tyle czasu między dwiema automatycznymi aktualizacjami (godziny) (1.7.7) |
| `update_unfinished` | `previous` | Gdy najnowsza wersja jest jeszcze budowana: `previous` = Weź najnowszą gotową wersję (zalecane), `wait` = Czekaj na najnowszą wersję, `early` = Weź, gdy tylko będzie plik dla tego komputera (1.7.1) |
| `update_pending_minutes` | 15 | Gdy wersja jest budowana, sprawdzaj co (minuty) (1.7.1) |
| `update_log_language` / `update_log_others` / `update_log_tests` | "" / false / false | Język listy zmian ("" = Jak program) / Lista zmian: pokazuj też aplikację na telefon / Lista zmian: pokazuj też wiersze o nowych testach (1.7.1) |
| `update_back_updates` | "stay" | Automatyczne aktualizacje po powrocie do starszej wersji: `stay` = Wyłączone, ale informuj o nowych wersjach / `quiet` = Wyłączone, bez szukania nowych wersji / `keep` = Zostaw bez zmian (może od razu wrócić do najnowszej) (2.2.0) |
| `update_back_backup` / `update_back_keep` | true / 5 | Kopiuj ustawienia i listy przed powrotem do starszej wersji / Ile tych kopii zachować, 1–50 (2.2.0) |
| `setup_live_update` / `setup_live_wait_minutes` | true / 10 | Setup uruchomiony samodzielnie może zaktualizować działający program: gry działają dalej, program sam uruchomi się ponownie. Wyłączone: Setup pyta i najpierw zamyka program, jak dotąd. Gry wtedy się zatrzymują. / Najdłuższe czekanie na Setup (minuty), 1–60 (1.7.3) |
| `autostart` | wył. | uruchamiaj z komputerem (jeden wpis logowania na wersję) |
| `autostart_resume` | wł. | po restarcie kontynuuj tryby, które działały |
| `autostart_minimized` | wł. | uruchamiaj zminimalizowany przy starcie z komputerem |
| `autostart_delay` | 60 | sekundy oczekiwania po zalogowaniu przed wznowieniem (0–900); czeka też na Steam |
| `start_order` | `staged` | `staged` = najpierw okno i przegląd, reszta po kolei, `together` = wszystko naraz (2.0.4) |
| `start_wait_seconds` | `3` | `staged`: sekundy czekania po wyświetleniu przeglądu (0–120) |
| `start_pause_seconds` | `2` | `staged`: sekundy między dwiema częściami (0–60) |
| `start_limit_seconds` | `90` | `staged`: po tylu sekundach kontynuuj bez przeglądu (10–600) |
| `start_pages` | `quiet` | Strony poza przeglądem: `quiet` = Buduj w spokojnej chwili po starcie (zalecane) · `needed` = Dopiero gdy je otworzę (oszczędza pamięć) · `together` = Wszystkie, zanim pojawi się okno (2.5.6) |
| `start_pages_seconds` | `1` | `quiet`: Spoczynek myszy przed następną stroną (sekundy) (0–30) (2.5.6) |
| `close_action` | pytaj | co robi X okna: `ask` (pytaj), `tray` (działaj dalej przy zegarze) lub `quit` (zakończ) |
| `minimize_to_tray` | wył. | przycisk Minimalizuj także chowa okno przy zegarze |
| `tray_always` | wł. | Zawsze pokazuj ikonę obok zegara, gdy program działa (1.8.7) |
| `tray_keep_shown` | wł. | Utrzymuj ikonę włączoną w ustawieniach paska zadań (2.7.0) |
| `remember_window` | wł. | otwieraj na tym samym monitorze, w tym samym miejscu i rozmiarze, zmaksymalizowane/pełny ekran jak ostatnio |
| `stop_all_buttons` | `both` | Przyciski w oknie (1.9.7): `both` = Oba (zalecane) / `stop` = Tylko „Zatrzymaj wszystko” / `quit` = Tylko „Zatrzymaj wszystko i zakończ” / `none` = Żadne (zostają w menu obok zegara) |
| `stop_all_hold` | `manual` | Automatyczne starty potem: `manual` = Wstrzymane, aż coś uruchomię (zalecane) / `minutes` = Wstrzymane na określony czas / `none` = Od razu dozwolone (harmonogram może znów ruszyć) |
| `stop_all_hold_minutes` | 60 | Minuty przerwy |
| `stop_all_parts` | `playtime, achievements, free, cards, tools, events, pictures, scans` | Co zatrzymuje „Zatrzymaj wszystko”: `playtime` = Czas gry / `achievements` = Osiągnięcia / `free` = Free Packages / `cards` = Karty kolekcjonerskie / `tools` = Rynek, klucze i porządkowanie licencji / `events` = Pomocnik wydarzeń / `pictures` = Wczytywanie obrazów sklepu / `scans` = Wyszukiwania (katalog, lista darmowych, ceny, lista życzeń) |
| `stop_all_ask` | `never` | Pytaj przed zatrzymaniem: `never` = Nigdy, wystarczy jedno kliknięcie (zalecane) / `running` = Tylko gdy coś działa / `always` = Zawsze |
| `stop_quit_ask` | `never` | Pytaj przed zatrzymaniem i zakończeniem: `never` = Nigdy, wystarczy jedno kliknięcie (zalecane) / `running` = Tylko gdy coś działa / `always` = Zawsze |
| `stop_quit_wait_seconds` | 15 | Sekundy na poprawne zamknięcie gier |
| `stop_quit_resume` | wł. | Następny autostart wznowi to, co działało |
| `stop_quit_server` | wł. | Zakończ też tryb serwera w tle |
| `ui_window` | `qt` | Python (1.5.8 do 2.2.7): które okno się otwierało. Bez znaczenia od 2.2.8, jest tylko okno Qt |
| `qt_design`, `qt_theme`, `qt_accent`, `qt_glow*` | `fluent`, `auto`, `#66c0f4`, `window` | Python (1.5.8): motyw, własne kolory i krążące światło (miejsce, styl, kolory, tempo, szerokość …) |
| `rgb_sync` (2.0.9) | wył. | Python: Synchronizuj podświetlenie komputera z aplikacją. Eksperymentalne: jeszcze nie testowano z prawdziwymi urządzeniami RGB. Niezależnie od tego, czy u ciebie działa, napisz nam o tym w zgłoszeniu na GitHubie. |
| `rgb_source` | `auto` | Połączenie: `auto` = Automatycznie: OpenRGB, w przeciwnym razie Windows, `openrgb` = Tylko OpenRGB, `windows` = Tylko dynamiczne oświetlenie Windows |
| `rgb_host` / `rgb_port` | `127.0.0.1` / 6742 | Adres serwera OpenRGB / Port serwera OpenRGB |
| `rgb_effect` | `app` | Efekt: `app` = Jak w oknie, `loop`, `comet`, `pulse`, `static` |
| `rgb_colors` | `app` | Kolory: `app` = Jak w oknie, `design`, `accent`, `rainbow` |
| `rgb_spread` | `device` | Jak rozkłada się światło: `device` = Każde urządzenie pokazuje całe okrążenie, `chain` = Jedno światło biegnie przez wszystkie urządzenia, `same` = Wszystkie diody w tym samym kolorze |
| `rgb_when` | `always` | Kiedy komputer świeci: `always` = Zawsze, `window` = Tylko gdy to okno jest na wierzchu, `games` = Tylko gdy działają gry |
| `rgb_brightness` | 100 | Jasność (procent), 5–100 |
| `rgb_seconds` / `rgb_fps` | 0 / 30 | Sekundy na okrążenie (0 = jak w oknie) / Obrazy na sekundę (zalecane 30) |
| `rgb_reverse` / `rgb_restore` | wył. / wł. | W przeciwnym kierunku / Potem przywróć poprzednie podświetlenie |
| `rgb_skip` | [] | Urządzenia, które biorą udział: ✗ |
| `qt_smooth_scroll`, `qt_scroll_*`, `qt_row_height`, `qt_font_scale` | true, `row`, 30, 100 | Python (1.5.8): płynne przewijanie, zatrzymanie na całych wierszach, wiersze na ząbek kółka, wysokość wiersza, rozmiar tekstu |
| `qt_font` | `""` | Czcionki – Czcionka tekstu (3.6.1) |
| `qt_font_title` | `""` | Czcionki – Czcionka nagłówków (3.6.1) |
| `qt_font_list` | `""` | Czcionki – Czcionka list (3.6.1) |
| `qt_font_mono` | `""` | Czcionki – Czcionka kodu i cyfr (3.6.1) |
| `font_folders` | `[]` | Czcionki – Własne foldery (3.6.1) |
| `font_web` | wł. | Czcionki – Pokaż wolne czcionki do wczytania (3.6.1) |
| `font_shuffle` | `false` | Czcionki – Zmieniaj czcionkę losowo (3.6.6) |
| `font_shuffle_every` | `1` | Czcionki – Zmiana co (3.6.6) |
| `font_shuffle_unit` | `"days"` | Czcionki – Jednostka (3.6.6) |
| `font_shuffle_from` | `"program"` | Czcionki – Spośród jakich czcionek (3.6.6) |
| `font_shuffle_parts` | `"one"` | Czcionki – Co się zmienia (3.6.6) |
| `font_shuffle_kinds` | `sans, serif, display, hand, mono, other` | Czcionki – Jakie rodzaje (3.6.6) |
| `font_shuffle_start` | `false` | Czcionki – Także przy każdym starcie programu (3.6.6) |
| `font_shuffle_fair` | `true` | Czcionki – Żadna drugi raz, zanim nie wystąpią wszystkie (3.6.6) |
| `font_shuffle_tell` | `true` | Czcionki – Krótko powiedz, jaka to teraz czcionka (3.6.6) |
| `font_favourites` | `[]` | Czcionki – Ulubione (3.6.6) |
| `font_sample` | `""` | Czcionki – Twój tekst próbny (3.6.6) |
| `font_sample_size` | `22` | Czcionki – Twój tekst próbny (px) (3.6.6) |
| `font_sample_list` | `false` | Czcionki – Także na liście (3.6.6) |
| `qt_list_zoom`, `qt_ui_zoom`, `qt_nav_open` | 115, 100, true | Python (1.7.9): powiększenie list i całego okna w procentach, menu z nazwami |
| `qt_zoom_snap` | `true` | Kroki powiększenia dopasowują się do całych wierszy (zalecane) (3.0.5) |
| `qt_zoom_rows` | `1` | Wierszy więcej lub mniej na krok powiększenia (1 zalecane), 1–5 (3.0.5) |
| `review_top` | 8 | Podsumowanie roku: Gry na liście zadań (3–12) (Python, 1.9.8) |
| `review_ach_runs` | wł. | Podsumowanie roku: Licz sesje, które tylko odblokowują osiągnięcia (Python, 1.9.8) |
| `review_names` | wł. | Podsumowanie roku: Pokazuj nazwy gier (także na zapisanych obrazach) (Python, 1.9.8) |
| `review_humor` | wł. | Podsumowanie roku: Świadectwo z przymrużeniem oka (Python, 1.9.8) |
| `review_animate` | wł. | Podsumowanie roku: Ruchome strony i pieczątka (Python, 1.9.8) |
| `review_remind` | wł. | Podsumowanie roku: Przypominaj w okolicach Nowego Roku (Python, 1.9.8) |
| `review_steam` | wł. | Podsumowanie roku: Strona z liczbami ze Steam Replay. Pyta Steam o twój Replay, gdy otwierasz podsumowanie roku. Nic z tego nie jest zapisywane. (2.6.8) |
| `review_steam_compare` | wł. | Podsumowanie roku: Pokaż obok liczby aplikacji (2.6.8) |
| `review_steam_months` | wł. | Podsumowanie roku: Godziny na miesiąc według Steam (2.6.8) |
| `review_steam_top` | 5 | Podsumowanie roku: Najczęściej grane według Steam (0–10) (2.6.8) |
| `review_steam_open` | `browser` | Podsumowanie roku: Otwieraj stronę Steam: `browser` = w przeglądarce, `steam` = w Steam (2.6.8) |
| `qt_scroll_style` / `qt_row_cache` | `direct` / wł. | Python: Odczucie płynięcia: `direct` = Rusza od razu, kończy łagodnie (zalecane), `soft` = Rusza i kończy łagodnie / Trzymaj narysowane wiersze w gotowości (płynniejsze przewijanie, zalecane) (1.7.2) |
| `row_numbers` | wł. | Python: Numeruj wiersze list gier (tylko orientacja przy przewijaniu, niczego nie sortuje) (1.7.6) |
| `test_appid` | 480 | gra dla przycisku testu |
| `account_confirm` / `account_show_login` / `account_allow_unsaved` | wł. / wył. / wył. | Pytaj przed przełączeniem / Pokazuj nazwy logowania / Zezwalaj też na konta bez zapamiętanego logowania (Steam zapyta o hasło) |
| `account_after` | `none` (`same`, `last`) | Konta Steam – Po przełączeniu: `none` = Niczego nie uruchamiaj, `same` = Kontynuuj to, co działało wcześniej, `last` = Uruchom to, co ostatnio działało na tym koncie |
| `account_parts` | `lists, free, targets, library` | Osobno dla każdego konta: `lists` = Ukończone gry, `free` = Historia Free Packages, `targets` = Ustawienia czasu gry i osiągnięć, `library` = Wykluczenia i filtry biblioteki |
| `account_start_steam` / `account_silent` / `account_go_online` | wł. / wł. / wł. | Potem ponownie uruchom Steam / Uruchamiaj Steam zminimalizowany / Wyłącz tryb offline Steam dla konta |
| `account_force_close` / `account_shutdown_seconds` / `account_login_seconds` / `account_backup_keep` | wył. / 60 / 120 / 10 | Wymuś zakończenie Steam, jeśli się nie zamknie (zapisy w chmurze mogą być niepełne) / Ile sekund czekać na zamknięcie Steam / Ile sekund czekać na zalogowanie / Ile kopii zachować (0 = wszystkie) |
| `shots_show` | `all` | Zrzuty ekranu: `all` = Wszystkie obrazy, `local` = Tylko niewysłane, `uploaded` = Tylko wysłane, `unlisted` = Tylko te, których brak na liście Steam |
| `shots_sort` | `newest` | Zrzuty ekranu – Kolejność: `newest` = Od najnowszych, `oldest` = Od najstarszych, `largest` = Od największych, `smallest` = Od najmniejszych |
| `shots_double` / `workshop_double` | `open` / `web` | Dwukrotne kliknięcie: `open` = Otwórz, `folder` = Otwórz folder, `steam` = Menedżer zrzutów Steam / `web` = Strona Warsztatu, `steam` = Otwórz w Steam, `folder` = Otwórz folder |
| `shots_thumb_size` / `shots_autoscan` / `shots_all_accounts` | `160` / wł. / wył. | Szerokość podglądu w pikselach / Wczytuj po otwarciu strony / Pokaż wszystkie konta Steam na tym komputerze |
| `shots_export_kind` / `shots_export_readable` / `shots_export_folders` | `zip` / wł. / wł. | Eksport: `zip` = Jeden plik ZIP, `folder` = Folder / Nazywaj pliki według gry i daty / Osobny folder dla każdej gry |
| `shots_add_date` / `shots_add_quality` / `shots_add_max_side` | `file` / `90` / `0` | Dodawanie obrazów: `file` = Użyj daty pliku, `now` = Użyj dzisiejszej daty / Jakość JPG w procentach / Dłuższy bok w pikselach (0 = tyle, ile pozwala Steam) |
| `shots_backup_dir` / `shots_backup_keep` | "" / `20` | Folder kopii zapasowych / Ile kopii zachować (0 = wszystkie) |
| `workshop_show` / `workshop_titles` | `all` / wł. | Warsztat: `all` = Wszystkie elementy, `outdated` = Tylko z oczekującą aktualizacją, `problems` = Tylko z problemem, `orphan` = Tylko niezainstalowane gry / Pytaj Steam o nazwy i najnowsze wersje |
| `event_mode` | `remind` (`off`, `auto`) | Wydarzenia Steam – Co aplikacja może robić: `off` = Nic, `remind` = Tylko przypominać (nic nie zmienia na Steam), `auto` = Sama przeglądać kolejkę i odbierać darmowe przedmioty |
| `event_queue_type` | `new` (`soon`, `releases`) | Wydarzenia Steam – Która kolejka: `new` = Nowości dla ciebie, `soon` = Wkrótce, `releases` = Wszystkie nowe wydania |
| `event_queue` / `event_queue_always` / `event_sticker` / `event_desktop` / `event_phone` | wł. / wył. / wł. / wł. / wł. | Wydarzenia Steam – Przeglądaj kolejkę odkryć, gdy wyprzedaż coś za to daje / Także bez wyprzedaży (nic nie daje) / Odbierz darmową naklejkę dnia, jeśli wyprzedaż ją ma / Wiadomość na tym komputerze / Wiadomość na telefonie |
| `event_check_hours` / `event_start_hour` / `event_queues_max` / `event_item_seconds` / `event_days_before` / `event_last_days` | 6 / 0 / 3 / 5 / 1 / 2 | Wydarzenia Steam – Godziny między sprawdzeniami [1–48] / Nie przed tą godziną (0–23) [0–23] / Najwyżej tyle kolejek dziennie [1–10] / Przerwa na grę w sekundach [1–60] / Zapowiadaj tyle dni wcześniej (0 = dopiero na początku) [0–14] / Ostrzegaj tyle dni przed końcem (0 = nigdy) [0–14] |
| `event_notify` | `sale, open, ending, awards, nextfest` | Wydarzenia Steam – Powiadamiaj o: `sale` = Początek dużej wyprzedaży, `open` = Przedmioty jeszcze do odebrania dziś, `ending` = Koniec wyprzedaży z brakującymi przedmiotami, `awards` = Steam Awards, `nextfest` = Next Fest z darmowymi demami, `fest` = Festiwale tematyczne |
| `gw_on` / `gw_on_time` / `gw_upcoming` / `gw_desktop` / `gw_phone` | wł. / wł. / wł. / wł. / wł. | Darmowe gry w innych sklepach – Szukaj darmowych gier w innych sklepach / Sprawdź ponownie tuż po starcie zapowiedzianej gry / Pokazuj też zapowiedziane gry / Wiadomość na tym komputerze / Wiadomość na telefonie |
| `gw_stores` | `epic, gog, prime` | Darmowe gry w innych sklepach – Sklepy: `epic` = Epic Games, `gog` = GOG, `prime` = Prime Gaming |
| `gw_tell` | `new` | Darmowe gry w innych sklepach – Powiadamiaj o: `new` = nowych darmowych grach, `ending` = ofertach, które wkrótce się kończą, `next` = zapowiedzianych grach |
| `gw_hours` / `gw_end_hours` | 6 / 6 | Darmowe gry w innych sklepach – Sprawdzaj co (godziny) [1–168] / "Wkrótce koniec" od (godzin przed końcem) [1–72] |
| `gw_prime_days` | 34 | Darmowe gry w innych sklepach – Trzymaj gry Prime na liście przez (dni) [7–120]. Amazon podaje tylko dzień rozpoczęcia, nigdy końca. Po tylu dniach gra znika z listy; być może nadal jest dostępna. |
| `gw_extras` / `gw_hide_done` | wył. / wył. | Darmowe gry w innych sklepach – Pokazuj też darmowe dodatki (DLC) / Ukryj gry, które już mam |
| `gw_country` | – | Darmowe gry w innych sklepach – Kraj sklepu. Dwie litery, decydują o walucie (DE = euro). |
| `cal_on` / `cal_on_time` / `cal_desktop` / `cal_phone` | wł. / wł. / wł. / wł. | Kalendarz premier – Śledź daty premier z listy życzeń / Sprawdź ponownie krótko po planowanej godzinie premiery / Wiadomość na tym komputerze / Wiadomość na telefonie |
| `cal_tell` | `soon, out, moved, dated` | Kalendarz premier – Powiadamiaj o: `soon` = Zbliża się premiera, `out` = Już wyszła, `moved` = Zmieniono datę, `dated` = Podano datę |
| `cal_days_before` / `cal_days_first` / `cal_from_hour` | 1 / 0 / 9 | Kalendarz premier – Przypomnij tyle dni wcześniej [1–60] / Dodatkowe przypomnienie, dni wcześniej (0 = brak) [0–180] / Przypomnienia nie wcześniej niż (godzina) [0–23] |
| `cal_extras` / `cal_early` / `cal_rough` / `cal_undated` | wł. / wł. / wł. / wł. | Kalendarz premier – Także DLC, ścieżki dźwiękowe i programy / Także premiery we wczesnym dostępie / Także gry, dla których znany jest tylko miesiąc, kwartał lub rok / Także gry bez żadnej daty |
| `cal_hours` / `cal_past_days` | 12 / 30 | Kalendarz premier – Sprawdzaj co (godziny) [1–168] / Pokazuj wydane gry jeszcze przez (dni) [0–365] |
| `cal_view` | `month` | Kalendarz premier – Kalendarz otwiera się jako: `month` = Miesiąc, `list` = Lista |
| `cal_week` | `auto` | Kalendarz premier – Tydzień zaczyna się w: `auto` = Jak w systemie, `monday` = Poniedziałek, `sunday` = Niedziela |
| `gn_on` | wł. | Nowości o twoich grach – Zbieraj nowości o moich grach (3.2.4) |
| `gn_games` | `all` | Nowości o twoich grach – Sprawdzaj: `all` = wszystkie gry z biblioteki / `played` = gry, w które grałem / `recent` = gry z ostatnich dwóch tygodni (3.2.4) |
| `gn_notify` | `star` | Nowości o twoich grach – Powiadamiaj o nowościach: `off` = żadnej gry / `star` = gier z gwiazdką / `recent` = gier z ostatnich dwóch tygodni i z gwiazdką / `played` = wszystkich gier, w które grałem / `all` = wszystkich gier (3.2.4) |
| `gn_tell` | `patch, news` | Nowości o twoich grach – Powiadamiaj o: `patch` = Opisy łatek / `news` = Nowości / `press` = Prasa (3.2.4) |
| `gn_hours_recent` | 6 | Nowości o twoich grach – Gry z gwiazdką i z ostatnich dwóch tygodni: co (godziny) [1–168] (3.2.4) |
| `gn_hours_played` | 24 | Nowości o twoich grach – Inne gry, w które grałem: co (godziny) [1–720] (3.2.4) |
| `gn_hours_rest` | 168 | Nowości o twoich grach – Cała reszta: co (godziny) [6–2160] (3.2.4) |
| `gn_most_hour` | 240 | Nowości o twoich grach – Najwyżej tyle pytań do Steam na godzinę [10–1200] (3.2.4) |
| `gn_pause` | 2 | Nowości o twoich grach – Przerwa między pytaniami (sekundy) [1–60] (3.2.4) |
| `gn_each` | 5 | Nowości o twoich grach – Najnowsze wpisy na grę [1–20] (3.2.4) |
| `gn_keep_days` | 90 | Nowości o twoich grach – Wpisy znikają z listy po (dniach) [7–730] (3.2.4) |
| `gn_bundle` | 60 | Nowości o twoich grach – Zbieraj nowości w jedno powiadomienie (minuty, 0 = od razu) [0–1440] (3.2.4) |
| `gn_press` | wył. | Nowości o twoich grach – Także artykuły prasowe (3.2.4) |
| `gn_guess` | wł. | Nowości o twoich grach – Tytuły takie jak „Update 1.2” liczą się jako opisy łatek, także bez oznaczenia Steam (3.2.4) |
| `gn_translate` | wł. | Nowości o twoich grach – Pokazuj przetłumaczony tekst, jeśli istnieje (3.2.4) |
| `gn_open_reads` | wł. | Nowości o twoich grach – Otwarcie wpisu oznacza go jako przeczytany (3.2.4) |
| `gn_unread` | wył. | Nowości o twoich grach – Zaczynaj od samych nieprzeczytanych (3.2.4) |
| `gn_view` | `all` | Nowości o twoich grach – Pokaż najpierw: `all` = Wszystko / `patch` = Opisy łatek / `news` = Nowości / `press` = Prasa (3.2.4) |
| `gn_desktop` | wł. | Nowości o twoich grach – Wiadomość na tym komputerze (3.2.4) |
| `gn_phone` | wł. | Nowości o twoich grach – Wiadomość na telefonie (3.2.4) |
| `tripwire` / `tripwire_stall` / `tripwire_diff` | wł. / wł. / wł. | Czujka – Pilnuj czasu gry (zalecane) / Powiadom, gdy Steam nie dolicza czasu gry / Powiadom, gdy aplikacja i Steam pokazują różne godziny |
| `tripwire_minutes` | 120 | Czujka – Minuty bez nowego czasu gry do alarmu (30–1440, zalecane 120) |
| `tripwire_diff_hours` | 3 | Czujka – Dozwolona różnica w godzinach (0,5–100, zalecane 3) |
| `tripwire_check_minutes` | 10 | Czujka – Pytaj Steam co … minut (5–120, zalecane 10) |
| `tripwire_confirm` | 3 | Czujka – Kontrole z rzędu do alarmu (1–20, zalecane 3) |
| `tripwire_repeat_hours` | 24 | Czujka – Przypomnij o tym samym problemie po … godzinach (0 = nigdy, zalecane 24) |
| `tripwire_learn` / `tripwire_recovered` / `tripwire_desktop` / `tripwire_phone` | wł. / wł. / wł. / wł. | Czujka – Ucz się, jak późno zwykle zgłasza Steam, i w razie potrzeby czekaj dłużej (zalecane) / Powiadom też, gdy znów jest dobrze / Wiadomość na tym komputerze / Wiadomość na telefonie |
| `tripwire_restart` | wł. | Czujka – Zamknij i uruchom ponownie grę, której Steam już nie liczy (2.8.6) |
| `tripwire_catch_up` | wł. | Czujka – Nadrabiaj czas, którego brakuje w Steam (2.8.6) |
| `tripwire_tries` | 2 | Czujka – Próby na grę, zanim aplikacja się podda (2.8.6) |
| `tripwire_done_minutes` | 30 | Czujka – Zakończone gry: dozwolona różnica w minutach (2.8.6) |
| `tripwire_ignore` | puste | Czujka – Nigdy nie sprawdzaj tych gier (AppID po przecinku) |
| `dice_state` | `any` | W co dziś zagram? – Które gry (2.8.0): `any` = wszystkie, `new` = nigdy naprawdę niegrane, `started` = zaczęte, `forgotten` = zapomniane |
| `dice_players` | `any` | W co dziś zagram? – Kto gra: `any` = obojętnie, `solo` = samemu, `coop` = razem (kooperacja), `couch` = na jednej kanapie, `multi` = wieloosobowe |
| `dice_installed` / `dice_genres` | `any` / `[]` | W co dziś zagram? – Zainstalowane: `any`, `yes`, `no` / Gatunek |
| `dice_time` / `dice_time_from` / `dice_reviews` | 0 / 0 / 0 | W co dziś zagram? – Ukończenie w najwyżej … godzin [0–500] / Ukończenie w co najmniej … godzin [0–500] / Co najmniej … % pozytywnych recenzji [0–100]; 0 = obojętnie |
| `dice_count` | 1 | W co dziś zagram? – Gry na rzut [1–6] |
| `dice_weight` | `equal` | W co dziś zagram? – Wypada częściej: `equal` = wszystkie równo, `new` = mało grane, `reviews` = dobrze oceniane, `short` = szybkie do ukończenia, `forgotten` = dawno niegrane |
| `dice_new_hours` / `dice_rest_days` / `dice_repeat` | 1 / 180 / 20 | W co dziś zagram? – „Nigdy naprawdę niegrane” do … godzin [0–100] / „Zapomniane” po … dniach bez grania [1–3650] / Nie powtarzaj ostatnich … propozycji [0–500] |
| `dice_real` / `dice_free` / `dice_family` | wł. / wł. / wł. | W co dziś zagram? – Licz tylko prawdziwe granie: odejmij czas nabity przez tę aplikację / Także darmowe gry / Także gry z rodziny Steam |
| `dice_apps` / `dice_tools` / `dice_demos` / `dice_other` / `dice_unknown` / `dice_animate` | wył. / wył. / wył. / wył. / wył. / wł. | W co dziś zagram? – Także programy / Także narzędzia / Także dema / Także ścieżki dźwiękowe i inne dodatki / Także gry bez pełnych danych / Animuj toczenie kostki |
| `chase_pace` / `chase_pace_hours` | `nonstop` / 12 | Kalkulator pościgu – Moje godziny dziennie (3.0.8): `nonstop` = całą dobę, `weeks` = jak w ostatnich dwóch tygodniach, `own` = własna liczba [1–24] |
| `chase_lead` | 1 | Kalkulator pościgu – Tyle godzin przewagi liczy się jako wyprzedzenie |
| `chase_still` / `chase_same` / `chase_nonstop` | wł. / wł. / wł. | Kalkulator pościgu – Pokaż te przypadki: Jeśli przestanie / Jeśli gra jak dotąd / Jeśli gra całą dobę |
| `chase_sort` | `hours` | Kalkulator pościgu – Kolejność: `hours` = najpierw najwięcej godzin, `soon` = najpierw najszybciej wyprzedzeni |
| `chase_refresh_hours` | 12 | Kalkulator pościgu – Czytaj publiczne profile ponownie po … godzinach (0 = tylko przyciskiem) |
| `chase_game` / `chase_rivals` | 0 / `{}` | Kalkulator pościgu – Szukaj gry (AppID) / Gracz |
| `dice_conds` / `dice_match` | `[]` / `all` | W co dziś zagram? – Własne warunki / Gra pasuje, jeśli spełnia: `all` = wszystkie warunki, `any` = co najmniej jeden warunek |
| `dice_never` / `dice_last` | `[]` / `[]` | W co dziś zagram? – Nigdy nie proponuj (AppIDs) / Nie powtarzaj ostatnich … propozycji (AppIDs) |
| `awake_on` | wł. | Uśpienie komputera – Nie usypiaj komputera, dopóki coś działa (2.7.9) |
| `awake_parts` | `playtime, achievements, free, cards` | Uśpienie komputera – Nie usypiaj dla: `playtime` = Czas gry, `achievements` = Osiągnięcia, `free` = Darmowe pakiety, `cards` = Farmienie kart |
| `awake_display` / `awake_paused` / `awake_standby` / `awake_battery` | wył. / wł. / wył. / wył. | Uśpienie komputera – Zostaw też włączony ekran / Także gdy coś tylko czeka (własna gra, harmonogram, internet, Steam) / Także gdy czeka już tylko na nowe gry / Także na baterii |
| `awake_battery_min` | 30 | Uśpienie komputera – Na baterii tylko do (procent) [5–100] |
| `inv_on` | wył. | Niewidoczny dla znajomych – Ukryj mnie przed znajomymi, gdy gry nabijają czas (3.2.9) |
| `inv_status` | `invisible` | Niewidoczny dla znajomych – Status w tym czasie: `invisible` = Niewidoczny, czat działa dalej (zalecane) / `offline` = Offline, bez czatu (3.2.9) |
| `inv_after` | `before` | Niewidoczny dla znajomych – Status potem: `before` = Jak wcześniej (zalecane) / `online` = Online / `away` = Zaraz wracam / `busy` = Zajęty / `nothing` = Pozostań ukryty (3.2.9) |
| `inv_parts` | `playtime, achievements, cards` | Niewidoczny dla znajomych – Ukrywaj mnie podczas: `playtime` = Czas gry / `achievements` = Osiągnięcia / `cards` = Farmienie kart (3.2.9) |
| `inv_paused` | wł. | Niewidoczny dla znajomych – Pozostań ukryty także podczas przerw (3.2.9) |
| `inv_own` | wył. | Niewidoczny dla znajomych – Pokazuj mnie, gdy sam gram (3.2.9) |
| `inv_delay` | 60 | Niewidoczny dla znajomych – Powrót po ostatniej grze (sekundy) [0–3600] (3.2.9) |
| `inv_respect` | wł. | Niewidoczny dla znajomych – Nie ruszaj mojego statusu, jeśli go w międzyczasie zmienię (3.2.9) |
| `inv_strict` | wył. | Niewidoczny dla znajomych – Uruchamiaj gry dopiero, gdy jestem ukryty (3.2.9) |
| `inv_window` | wył. | Niewidoczny dla znajomych – Tylko w określonych godzinach (3.2.9) |
| `inv_from` | 8 | Niewidoczny dla znajomych – Od (godzina) [0–23] (3.2.9) |
| `inv_to` | 18 | Niewidoczny dla znajomych – Do (godzina) [0–23] (3.2.9) |
| `inv_tell` | `trouble` | Niewidoczny dla znajomych – Powiadomienie na PC i telefonie: `trouble` = Tylko gdy coś się nie uda / `all` = Za każdym razem / `none` = Nigdy (3.2.9) |
| `after_action` | `none` | Uśpienie komputera – Gdy wszystko się skończy: `none` = Pozostać włączony, `sleep` = Uśpienie, `hibernate` = Hibernacja, `shutdown` = Wyłączenie |
| `after_parts` | `playtime, achievements, free, cards` | Uśpienie komputera – To musi być skończone |
| `after_idle_minutes` / `after_countdown` / `after_snooze` | 10 / 120 / 30 | Uśpienie komputera – Nikt przy myszy i klawiaturze od (minuty, 0 = pomiń) [0–240] / Odliczanie na anulowanie (sekundy) [30–3600] / „Później” czeka (minuty) [5–480] |
| `after_schedule` / `after_respect` / `after_repeat` | wył. / wł. / wył. | Uśpienie komputera – Koniec godzin harmonogramu liczy się jako skończone / Czekaj, gdy inny program nie pozwala zasnąć (film, pobieranie) / Za każdym razem (inaczej tylko raz, potem znów zostaje włączony) |
| `after_window` / `after_from` / `after_to` | wył. / 22 / 7 | Uśpienie komputera – Tylko w określonych godzinach / Od (godzina) / Do (godzina) |
| `after_desktop` / `after_phone` | wł. / wł. | Uśpienie komputera – Wiadomość na tym komputerze / Wiadomość na telefonie |
| `cost_on` | wł. | Koszty prądu – Pokazuj koszty prądu (3.0.9) |
| `cost_watts` | 60 | Koszty prądu – Pobór mocy PC podczas idlowania (waty) [1–3000] (3.0.9) |
| `cost_price` / `cost_currency` | 0.373 / `EUR` | Koszty prądu – Cena za kWh [0–10000] / Waluta (3.0.9) |
| `cost_anyway` | `never` | Koszty prądu – Czy PC i tak byłby włączony?: `never` = Nie, działa tylko dla idlowania, `hours` = Tak, w określonych godzinach, `always` = Tak, zawsze (3.0.9) |
| `cost_from` / `cost_to` | 8 / 23 | Koszty prądu – I tak włączony od (godzina) / I tak włączony do (godzina) (3.0.9) |
| `cost_days` | `0, 1, 2, 3, 4, 5, 6` | Koszty prądu – W te dni: `0` = Pn, `1` = Wt, `2` = Śr, `3` = Cz, `4` = Pt, `5` = So, `6` = Nd (3.0.9) |
| `cost_extra_watts` | 5 | Koszty prądu – Dodatkowy pobór przez idlowanie, gdy PC i tak działa (waty) [0–1000] (3.0.9) |
| `cost_parts` | `playtime, achievements` | Koszty prądu – Co się liczy: `playtime` = Czas gry, `achievements` = Osiągnięcia (3.0.9) |
| `cost_main` | `month` | Koszty prądu – Duża liczba: `today` = Dzisiaj, `week` = Ostatnie 7 dni, `month` = Ten miesiąc, `year` = Ten rok, `all` = Wszystko zapisane (3.0.9) |
| `cost_night` | wył. | Koszty prądu – Druga cena w określonych godzinach (taryfa nocna) (3.0.9) |
| `cost_night_price` / `cost_night_from` / `cost_night_to` | 0.3 / 22 / 6 | Koszty prądu – Druga cena za kWh [0–10000] / Druga cena od (godzina) / Druga cena do (godzina) (3.0.9) |
| `net_watch` | wł. | Awaria internetu – Wykrywaj brak internetu (zalecane) (2.5.1) |
| `net_check_minutes` | 1 | Awaria internetu – Sprawdzaj internet co … minut (1–60, zalecane 1) (2.5.1) |
| `net_compare` | wł. | Awaria internetu – Potem porównaj ze Steam (zalecane) (2.5.1) |
| `net_compare_minutes` | 120 | Awaria internetu – Tyle minut ma Steam na odpowiedź (30–720, zalecane 120) (2.5.1) |
| `net_catch_up` | wł. | Awaria internetu – Nadrabiaj brakujący czas gry i osiągnięcia (zalecane) (2.5.1) |
| `net_min_minutes` | 2 | Awaria internetu – Zgłaszaj awarie dopiero od tylu minut (0–120, zalecane 2) (2.5.1) |
| `net_note_back` | wł. | Awaria internetu – Powiadom, gdy internet wróci (zalecane) (2.5.1) |
| `net_note_result` | wł. | Awaria internetu – Powiadom o wyniku porównania (zalecane) (2.5.1) |
| `net_board` | wł. | Awaria internetu – Pokaż wynik raz na tablicy w aplikacji na telefonie (zalecane) (2.5.1) |
| `net_desktop` | wł. | Awaria internetu – Wiadomość na tym komputerze (2.5.1) |
| `net_phone` | wł. | Awaria internetu – Wiadomość na telefonie (2.5.1) |
| `net_keep` | wł. | Awaria internetu – Zapisuj historię awarii internetu. Każda awaria trafia do bazy pamięci podręcznej tego komputera z początkiem, końcem i czasem trwania oraz wynikiem porównania ze Steam. Komputer i telefon pokazują ją w „Internet i adresy IP”. (2.8.5) |
| `net_keep_days` | 365 | Awaria internetu – Przechowuj awarie (dni). 0 = na zawsze. Zostaje najwyżej 5000 najnowszych awarii. (2.8.5) |
| `net_keep_short` | wł. | Awaria internetu – Zapisuj też krótkie awarie bez powiadomienia (2.8.5) |
| `net_public_ip` | wł. | Awaria internetu – Sprawdzaj adres w internecie. Pyta Cloudflare, z jakiego adresu łączy się ten komputer, i tylko wtedy, gdy ktoś ogląda przegląd na komputerze lub telefonie. Nic więcej nie jest wysyłane. (2.8.5) |

## Biblioteka
| Klucz | Domyślnie | Znaczenie |
|---|---|---|
| `include_games` / `include_free` / `include_apps` / `include_tools` / `include_extra` | wł. | co liczy się do biblioteki |
| `include_demos` | wył. | Wersje demo. Wyłączone: żadne demo nie dostaje czasu gry, niezależnie od sposobu uruchomienia. To Steam mówi, co jest demem, a nie nazwa. (4.0.6) |
| `include_unclear` | wył. | Tytuły, których Steam nie określa. Steam nie mówi, czy to dema. Dopóki to jest wyłączone, nie dostają czasu gry. (4.0.6) |
| `extra_appids` | puste | ręcznie dodane AppID |
| `excluded` | gry z anty-cheatem | nigdy nie uruchamiane |
| `hidden_games` | `[]` | Ukryte gry (AppIDs) (3.2.2) |
| `hide_places` | `library, tools, files, phone` | Ukrywaj w: `library` = Czas gry i osiągnięcia, `tools` = Statystyki, raporty i narzędzia, `files` = Zapisy gier, zrzuty ekranu i Warsztat, `phone` = Aplikacje na telefon, głos i AI (3.2.2) |
| `hide_running` | off | Pokazuj ukrytą grę, dopóki jest uruchomiona (3.2.2) |
| `hide_alone` | off | Nie nabijaj godzin i nie odblokowuj osiągnięć w ukrytych grach (3.2.2) |
| `hide_sums` | on | Wliczaj ukryte gry do sum i postępu (3.2.2) |
| `hide_note` | on | Pokazuj pod listą, ile gier jest ukrytych (3.2.2) |
| `auto_refresh_minutes` | 3 | przeładowanie biblioteki w trakcie, 0 = wył. |
| `watch_for_new_games` | wł. | czuwanie zamiast kończenia |
| `pic_library` / `pic_steam_lookup` / `pic_sgdb` | wł. / wł. / wł. | Obrazki gier – Pokazuj obrazki na liście biblioteki / Wyszukuj w Steam obrazki nowszych gier / Uzupełniaj braki z SteamGridDB (1.6.8) |
| `sgdb_key` | puste | Klucz SteamGridDB. Za darmo: zaloguj się tam przez Steam i skopiuj klucz ze strony API. Jest zapisywany w postaci zaszyfrowanej. |
| `pic_sgdb_style` | `any` | Styl obrazków SteamGridDB: `any` = Najwyżej oceniane, dowolny styl, `alternate` = Inna grafika, `blurred` = Rozmyte tło, `white_logo` = Białe logo, `material` = Płaski i prosty, `no_logo` = Bez logo |
| `pic_sgdb_humor` / `pic_sgdb_nsfw` | wył. / wył. | Zezwalaj na żartobliwe obrazki / Zezwalaj na obrazki oznaczone jako dla dorosłych |
| `pic_retry_days` | 14 | Szukaj ponownie brakujących obrazków po (dniach), 1–365 |
| `qt_pic_preload` / `qt_pic_prefetch` / `qt_pic_memory_mb` | wł. / wł. / 256 | Python: Po uruchomieniu wczytaj wszystkie zapisane obrazki do pamięci (zalecane) / Pobieraj w tle ze Steam brakujące obrazki całej biblioteki (zalecane) / Pamięć na obrazki (MB, zalecane 256), 8–8192 (1.7.2, 1.7.4) |
| `pic_store_lists` | wł. | Pokazuj obrazki także w wyszukiwarce sklepu i w Free Packages (1.7.4) |
| `spic_on` / `spic_paused` | wył. / wył. | Obrazki z całego sklepu Steam / Wstrzymane przez ciebie (1.7.4) |
| `spic_scope` | `store` | Które obrazki: `store` = Cały sklep (najpierw biblioteka i lista życzeń), `library` = Tylko moja biblioteka, `wishlist` = Tylko moja lista życzeń (1.7.4) |
| `spic_size` | `normal` | Rozmiar obrazków: `small` = Mały, 231 x 87 (około 12 KB każdy), `normal` = Normalny, 460 x 215 (około 42 KB każdy, zalecane), `large` = Duży, 920 x 430 (około 95 KB każdy) (1.7.4) |
| `spic_games` / `spic_dlc` / `spic_demos` / `spic_software` / `spic_other` / `spic_soon` | wł. / wł. / wł. / wł. / wł. / wł. | Obrazki gier / Obrazki DLC / Obrazki wersji demo / Obrazki oprogramowania / Cała reszta (ścieżki dźwiękowe, wideo, mody, sprzęt) / Także to, co jeszcze się nie ukazało (1.7.4) |
| `spic_min_reviews` | 0 | Tylko gry z co najmniej tyloma recenzjami (0 = wszystkie) (1.7.4) |
| `spic_folder` | "" | Gdzie leżą te obrazki (1.7.4) |
| `spic_cap_gb` / `spic_min_free_gb` | 0 / 5 | Najwięcej miejsca na te obrazki (GB, 0 = bez limitu) / Zawsze zostaw wolne na dysku (GB) (1.7.4) |
| `spic_parallel` / `spic_per_second` / `spic_mbit` | 6 / 20 / 0 | Obrazki jednocześnie (zalecane 6) / Najwięcej obrazków na sekundę (zalecane 20, oszczędza serwery Steam) / Limit prędkości (Mbit/s, 0 = brak) (1.7.4) |
| `spic_when` | `always` | Kiedy pobierać: `always` = Zawsze, w tle (zalecane), `idle` = Tylko gdy aplikacja nic innego nie robi, `window` = Tylko w określonych godzinach (1.7.4) |
| `spic_from_hour` / `spic_to_hour` | 22 / 7 | Od (godzina, 0–23) / Do (godzina, 0–23) (1.7.4) |
| `spic_pause_playing` / `spic_refresh_days` | wł. / 90 | Wstrzymaj, gdy gram (zalecane) / Szukaj zmienionych obrazków po (dniach, 0 = nigdy) (1.7.4) |
| `family_enabled` / `include_family` / `family_show_all` / `family_owner_column` / `family_playtime` | wł. / wł. / wł. / wł. / wł. | Rodzina Steam (pożyczone gry) (1.6.9) – Odczytuj rodzinę Steam / Rodzina (pożyczone) / Pokaż też gry do pożyczenia, w które nigdy nie grałem / Pokaż kolumnę „Właściciel” w bibliotece / Odczytuj, kto w co i kiedy grał |
| `family_idle` / `family_achievements` | wył. / wył. | Uruchamiaj pożyczone gry (czas gry) / Odblokowuj osiągnięcia w pożyczonych grach |
| `family_quiet_days` | 14 | Zostaw grę w spokoju, jeśli inni grali w nią w ostatnich … dniach (0 = wył.) [0–365] |
| `family_min_copies` | 1 | Tylko gry, które rodzina posiada co najmniej … razy [1–6] |
| `family_max_parallel` | 0 | Pożyczone gry jednocześnie (0 = bez osobnego limitu) [0–32] |
| `family_guard_own_days` | 0 | Zostaw w spokoju także moje udostępnione gry, jeśli inni grali w nie w ostatnich … dniach (0 = wył.) [0–365] |
| `family_skip_members` | puste | Nigdy nie uruchamiaj gier tych osób (Nazwy lub SteamID64, oddzielone przecinkami) |
| `family_refresh_hours` | 24 | Pytaj Steam ponownie po … godzinach [1–720] |

## Czas gry
| Klucz | Domyślnie | Znaczenie |
|---|---|---|
| `skip_above_hours` | 100 | docelowy czas gry, 0 = brak celu |
| `hours_per_game` | 12 | limit na sesję, 0 = brak |
| `max_parallel` | 30 | jednocześnie (1–32) |
| `slot_share` | wył. | Wykorzystuj wolne miejsca osiągnięć na czas gry |
| `slot_share_total` | 32 | Miejsca dla obu trybów razem (1–32) |
| `slot_share_pick` | `most_left` | Która gra zwalnia miejsce: `most_left` = Najdalej od celu / `least_left` = Najbliżej celu / `newest` = Uruchomiona ostatnio / `longest_run` = Działa najdłużej |
| `slot_share_same_game` | wł. | Jeśli czekająca gra sama właśnie działa, używa własnego miejsca |
| `playlist_active` | `""` | Co działa (2.0.8): `""` = Cała biblioteka / `@paid` = Tylko płatne gry / `@free` = Tylko darmowe gry / `@free_first` = Najpierw darmowe, potem płatne gry / `@paid_first` = Najpierw płatne, potem darmowe gry / `@touch` = Każda gra przez kilka minut (3.0.3) / `id` = Playlisty |
| `playlists` | `[]` | Playlisty: `name`, `games` (≤ 32), `goal` = `endless` (aż zatrzymasz) / `total` (aż każda gra będzie mieć X h) / `each` (X h na grę, potem koniec) / `app` (cel z ustawień), `hours`, `parallel` (Gry jednocześnie (0 = automatycznie)), `order` = `list` (jak na tej liście) / `app` (jak wybrano nad biblioteką), `excluded` (Uruchamiaj też gry z listy wykluczeń) |
| `playlist_paid` | `goal: app` | Tylko płatne gry: `goal`, `hours`, `parallel`, `unsold` (Także gry, których Steam już nie sprzedaje (cena nieznana)) |
| `playlist_split` | `goal: app` | Najpierw darmowe, potem płatne gry / Najpierw płatne, potem darmowe gry / Tylko darmowe gry: `goal`, `hours`, `parallel`, `fill` (Dolna tabela może używać miejsc wolnych w górnej), `unknown` (Gry bez ceny), `family` (Gry pożyczone od rodziny) = `free` / `paid` / `skip` (3.0.3) |
| `touch_minutes` | `5` | Każda gra przez kilka minut: Minuty na grę, 1–600 (3.0.3) |
| `touch_games` | `all` | Które gry: `all` = Wszystkie gry razem / `free_first` / `paid_first` / `free` / `paid` (3.0.3) |
| `touch_extra_minutes` | `1` | Dodatkowe minuty, 0–30. Steam liczy pełne minuty i z lekkim opóźnieniem. Mały zapas daje pewność osiągnięcia celu. (3.0.3) |
| `touch_parallel` | `0` | Każda gra przez kilka minut: Gry jednocześnie (0 = automatycznie), 0–32 (3.0.3) |
| `run_save_restart` | `all` | Gdy zapisujesz, a gry działają: `all` = Zatrzymaj wszystkie gry i zacznij od nowa / `needed` = Uruchom ponownie tylko gry, których czas się zmienia. Dotyczy ustawień z przyciskiem Zapisz. Czas działania liczy się tak czy inaczej. (3.1.6) |
| `plan_active` | `""` | Który plan działa: `id` (3.1.7) |
| `plans` | `[]` | Plan składa się z bloków, które działają po kolei. Każdy blok mówi, które gry, jak długo i w jakiej kolejności. `name`, `blocks`: `games` = `all` / `paid` / `free` / `list:id`; `goal` = `hours` / `random` / `each` / `price` / `combo` / `beat` / `touch` / `list` / `endless`; `hours`, `cap`, `low`, `high`, `share`, `minutes`, `parallel`, `order`, `wait`, `remember` (3.1.7) |
| `list_start_tab` | `all` | Pierwsza lista widoku: `all` = Wszystkie / `open` = Otwarte / `done` = Gotowe / `skipped` = Pominięte (3.0.3) |
| `list_start_when` | `switch` | Kiedy ją wybrać: `switch` = Przy każdym przełączeniu widoku / `start` = Tylko przy starcie programu, potem każdy widok pamięta swoją listę (3.0.3) |
| `list_start_playtime` | `""` | Pierwsza lista widoku – Czas gry: `""` = Jak dla wszystkich widoków (3.0.3) |
| `list_start_achievements` | `""` | Pierwsza lista widoku – Osiągnięcia: `""` = Jak dla wszystkich widoków / `checked` = Sprawdzone (3.0.3) |
| `list_start_free` | `""` | Pierwsza lista widoku – Darmowe pakiety: `""` = Jak dla wszystkich widoków (3.0.3) |
| `slot_share_resume` | `first` | Wstrzymane gry są wznawiane: `first` = jako pierwsze, przed wszystkimi innymi / `queue` = w zwykłej kolejności |
| `slot_share_batch` | 1 | Zwolnij miejsce, gdy czeka tyle gier |
| `slot_share_wait_minutes` | 60 | … lub po tylu minutach czekania (0 = nigdy) |
| `slot_share_keep_minutes` | 5 | Nie wstrzymuj gier, które skończą się w ciągu (minut) |
| `slot_share_min_run_minutes` | 0 | Każda gra działa co najmniej (minut) |
| `slot_share_return_seconds` | 30 | Oddaj miejsce po (sekundach) |
| `slot_share_slow_minutes` | 30 | Odblokowywanie uznaje się za wolne od (minut na grę) |
| `slot_share_slow_max` | 0 | Wolne odblokowania naraz (0 = bez osobnego limitu) |
| `playtime_order` | `least_left` | kolejność |
| `target_mode` | `hours` | `hours`, `price`, `combo`, `beat` |
| `price_source` / `price_goal` / `price_max_hours` / `price_country` / `itad_key` | `regular` / 0,00 / 0 / `DE` / puste | cel ceny za godzinę |
| `paid_on` | wył. | Zapłacone ceny – Samodzielnie czytaj historię zakupów (3.3.0) |
| `paid_days` | 1 | Zapłacone ceny – Czytaj ponownie po dniach [1–30] (3.3.0) |
| `paid_else` | `regular` | Zapłacone ceny – Gry bez znanego zakupu: `regular` = Użyj zwykłej ceny Steam / `current` = Użyj dzisiejszej ceny Steam / `none` = Pomiń je (3.3.0) |
| `paid_split` | `price` | Zapłacone ceny – Kilka gier w jednym zakupie: `price` = Podziel według zwykłych cen / `even` = Podziel po równo (3.3.0) |
| `paid_dlc` | wył. | Zapłacone ceny – Doliczaj DLC i ścieżki dźwiękowe do ceny gry (3.3.0) |
| `paid_gifts` | wł. | Zapłacone ceny – Licz prezenty dla innych jako wydatek (3.3.0) |
| `paid_ingame` | wł. | Zapłacone ceny – Licz zakupy w grach jako wydatek (3.3.0) |
| `paid_guard` | wł. | Zapłacone ceny – Ochrona zwrotu liczy się od prawdziwego dnia zakupu (3.3.0) |
| `paid_tell` | `deadline, cheaper` | Zapłacone ceny – Powiadamiaj o: `deadline` = Termin zwrotu wkrótce mija / `cheaper` = Gra, którą mogę jeszcze zwrócić, staniała (3.3.0) |
| `paid_tell_days` | 2 | Zapłacone ceny – Powiadom dni przed terminem [1–13] (3.3.0) |
| `paid_cheaper` | 20 | Zapłacone ceny – Powiadom od tylu procent taniej [1–90] (3.3.0) |
| `paid_desktop` | wł. | Zapłacone ceny – Wiadomość na tym komputerze (3.3.0) |
| `paid_phone` | wł. | Zapłacone ceny – Wiadomość na telefonie (3.3.0) |
| `beat_kind` / `beat_next_best` / `beat_factor` / `beat_extra_hours` / `beat_min_hours` / `beat_max_hours` / `beat_min_reports` / `beat_missing` | `main` / `true` / 100 / 0 / 0 / 0 / 1 / `skip` | czas ukończenia jako cel (1.6.4) |
| `igdb_client_id` / `igdb_client_secret` / `beat_column` / `beat_cache_days` | – / – / `true` / 30 | dostęp do IGDB, kolumna w bibliotece, dni do ponownego zapytania IGDB (1.6.4) |
| `refund_guard` / `refund_guard_days` / `refund_guard_hours` | wł. / 14 / 2,0 | ochrona zwrotu |
| `licence_check` / `licence_retry_days` | wł. / 7 | Pomijaj gry bez licencji / Zapytaj Steam ponownie po (dniach) [1–365] (1.7.5) |
| `dlc_check` | wł. | Pomijaj osiągnięcia z DLC, których nie ma na koncie (2.4.5) |
| `dlc_archived` | wł. | Pomijaj też zarchiwizowane osiągnięcia (2.4.5) |
| `dlc_button` | wł. | Pokazuj „Brakujące DLC” nad listą (2.4.5) |
| `dlc_prices` | wł. | Sprawdzaj ceny brakujących DLC (2.4.5) |
| `dlc_retry_days` | 7 | Sprawdzaj takie gry ponownie po (dniach) (2.4.5) |
| `dlc_click_minutes` | 10 | Sprawdź ponownie po otwarciu DLC w Steam (minuty) (2.4.5) |
| `dlc_price_hours` | 24 | Przechowuj ceny brakujących DLC (godziny) (2.4.5) |
| `achs_on` | wł. | Strona „Zestawy” w oknie osiągnięć (2.5.9) |
| `achs_run` | wł. | Tryb automatyczny trzyma się celów (2.5.9) |
| `achs_goal` | 100 | Cel na zestaw (%) (2.5.9) |
| `achs_goal_dlc` | 100 | Cel na zestaw DLC (%) (2.5.9) |
| `achs_pick` | common | Które najpierw poniżej 100 %: `common` = Najpierw najczęstsze (zalecane), `rare` = Najpierw najrzadsze, `order` = W kolejności gry, `random` = Losowo (2.5.9) |
| `achs_sort` | steam | Kolejność zestawów: `steam` = Jak na Steamie, `name` = Według nazwy, `least` = Najpierw najmniejszy postęp, `most` = Najpierw największy postęp, `size` = Najpierw największy zestaw (2.5.9) |
| `achs_show` | all | Zestawy pokazywane na początku: `all` = Wszystkie zestawy, `open` = Do zrobienia, `done` = U celu, `closed` = Nieosiągalne (2.5.9) |
| `achs_single` | wł. | Także dla gier z jednym zestawem (2.5.9) |
| `achs_column` | wł. | Kolumna „Zestaw” na liście osiągnięć (2.5.9) |
| `achs_english` | wył. | Nazwy zestawów po angielsku (2.5.9) |
| `pause_when_playing` / `pause_ignore` | wł. / puste | pauza, gdy grasz |
| `limit_watch` | wł. | Powiadom, gdy sam uruchamiam grę, a wszystkie miejsca Steam są zajęte (1.9.9) |
| `limit_watch_action` | `room` | Co się wtedy dzieje: `tell` = Tylko powiadom / `room` = Powiadom, a gra w idle zwolni miejsce |
| `limit_watch_pick` | `most_left` | Która gra zwalnia miejsce: `most_left` = Najdalej od celu / `least_left` = Najbliżej celu / `newest` = Uruchomiona ostatnio / `longest_run` = Działa najdłużej |
| `limit_watch_total` | 32 | Pełne powyżej tylu gier (1–32) |
| `limit_watch_seconds` | 5 | Sprawdzaj co (sekundy) |
| `limit_watch_after_seconds` | 0 | Dopiero gdy moja gra działa tyle (sekundy) |
| `limit_watch_repeat_minutes` | 0 | Przypominaj co (minuty, 0 = raz na grę) |
| `limit_watch_desktop` | wł. | Powiadomienie na tym komputerze |
| `limit_watch_phone` | wł. | Komunikat w aplikacji na telefonie |
| `limit_watch_room_default` | wł. | Jednorazowe przejście na `room` (2.1.7) wykonane |
| `other_device_enabled` / `other_device_action` / `other_device_modes` | wł. / `pause` (`notify`) / `playtime, achievements, cards` | Granie na innym urządzeniu |
| `other_device_check_seconds` / `other_device_resume_minutes` / `other_device_error_minutes` | 60 / 2 / 15 | Sekundy między sprawdzeniami / Minuty oczekiwania po zakończeniu gry / Kontynuuj po tylu minutach bez odpowiedzi (0 = czekaj dalej) |
| `other_device_devices` / `other_device_profile` / `other_device_nonsteam` / `other_device_skip_devices` | wł. / wł. / wył. / puste | Pytaj moje zalogowane urządzenia Steam (logowanie do Steam) / Pytaj profil Steam (klucz Web API) / Licz też gry spoza Steam (tylko lista urządzeń) / Urządzenia, które się nie liczą |
| `rank_card` | wł. | Pokaż łowcę rankingów na stronie statystyk (1.9.5) |
| `rank_cards_first` | wł. | Pokazuj karty z liczbami nad łowcą rankingów (3.0.1) |
| `rank_view` | `all` | Odliczanie i cele dla: `all` = Wszystko / `paid` = Tylko płatne gry / `known` = Liczy się dla Steam (2.4.9) |
| `rank_table` | wł. | Pokaż tabelę „wszystko / tylko płatne gry” (2.4.9) |
| `rank_goal_mode` | `list` | Cele: `list` = z listy / `step` = co ileś godzin |
| `rank_goals` | `10000; 20000; 50000; 100000; 250000; 500000; 1000000` | Lista celów. Oddzielone średnikami, może być 50k. Z nazwą to rywal: Kolega = 40k. Rywale liczą się w obu trybach. |
| `rank_step_hours` | 2000 | Cel co … godzin |
| `rank_step_rows` | 5 | Ile z nich pokazać |
| `rank_far_goal` | 100000 | Drugi cel obok, w godzinach (0–100000000). Odległy cel z własnym odliczaniem, obok odliczania do następnego etapu. 0 go wyłącza; po osiągnięciu znika. |
| `rank_stripes` | `rows` | Cieniowanie listy miejsc i celów na przemian: `rows` = co drugi wiersz / `columns` = co druga kolumna / `both` = wiersze i kolumny / `off` = wcale (3.0.1) |
| `rank_clock` | `seconds` | Odliczanie: `seconds` = co do sekundy / `minutes` = co do minuty / `days` = w dniach |
| `rank_titles` | wł. | Pokaż mój tytuł |
| `rank_decimals` | 3 | Miejsca po przecinku łącznego czasu gry (0–20). Dla dużej liczby na stronie statystyk i w aplikacji na telefon; małe karty pozostają krótkie. Steam liczy tylko minuty, wszystko dokładniejsze program dolicza na żywo. Jego zegar kończy się na nanosekundach: ps, fs i as to czysty pokaz. |
| `rank_split` | wł. | Od 4 miejsc dzielić na godziny, minuty, sekundy, milisekundy itd. |
| `rank_live_rate` | 10 | Odświeżenia na sekundę po podziale (1–30) |
| `rank_days` | `total` | Przelicz poniżej łączny czas gry na dni: `total` = Dni z miejscem po przecinku (730,4 dni) / `split` = Dni, godziny, minuty i sekundy / `off` = Wyłączone |
| `rank_pace` | `auto` | Tempo: `auto` = automatycznie / `measured` = zmierzone przez aplikację / `two_weeks` = ostatnie dwa tygodnie według Steam / `plan` = najlepszy przypadek (wszystkie miejsca całą dobę) |
| `rank_window_days` | 7 | Mierz z ostatnich … dni |
| `rank_min_hours` | 12 | Ufaj pomiarowi po … godzinach |
| `rank_history_days` | 0 | Przechowuj zmierzoną historię przez … dni. 0 = na zawsze. Historia to jedna liczba na godzinę, później jedna na dzień. |
| `rank_count_free` | wł. | Licz darmowe gry |
| `rank_count_apps` | wł. | Licz programy |
| `rank_count_tools` | wł. | Licz narzędzia (4.0.6) |
| `rank_count_family` | wył. | Licz pożyczone gry rodzinne |
| `rank_paid_unsold` | wył. | Licz gry, których już się nie sprzedaje, jako płatne (2.4.9) |
| `rank_ladder` | wył. | Pytaj Steam Ladder o moje miejsce. Wysyła twój identyfikator Steam i klucz do steamladder.com, nic więcej. Wszystko powyżej działa też bez tego. (2.1.2) |
| `ladder_key` | `""` | Klucz Steam Ladder. Pochodzi z twojego konta na steamladder.com. Jest zapisywany w postaci zaszyfrowanej. |
| `rank_ladder_area` | `country` | Pokaż rywali: `country` = z mojego kraju / `region` = z mojego regionu (3.0.0) / `world` = z całego świata |
| `rank_ladder_minutes` | 10 | Wczytuj liczby ze Steam Ladder ponownie co … minut. 0 = tylko przyciskiem. (3.0.0) |
| `rank_ladder_rows` | 5 | Ilu rywali pokazać |
| `rank_ladder_patron` | wył. | Jestem patronem Steam Ladder. Steam Ladder sam aktualizuje wtedy twój profil co godzinę. Aplikacja już tego nie wywołuje, tylko wczytuje liczby. (4.0.7) |
| `rank_ladder_refresh` | wł. | Przed zapytaniem każ Steam Ladder ponownie odczytać mój profil. Bez tego twoje miejsce może opierać się na starych godzinach. Najwyżej co 4 godziny. (2.9.2) |
| `rank_ladder_refresh_hours` | 4 | Każ ponownie odczytać moje godziny co … godz. O stałych porach, liczonych od północy. 4 = o 0, 4, 8, 12, 16 i 20. Gdy Steam Ladder odmówi, aplikacja próbuje ponownie co minutę. (3.0.0) |
| `rank_places` | wł. | Pokazuj następne miejsca, także daleko poniżej pierwszej setki (2.9.2) |
| `rank_place_rows` | 5 | Ile następnych miejsc pokazywać (2.9.2) |
| `rank_place_step` | 0 | Odstęp między miejscami. 1 = każde miejsce. 0 = automatycznie: okrągłe liczby pasujące do twojego miejsca. (2.9.2) |
| `rank_place_since` | `day` | Porównuj moje miejsce z: `day` = poprzednim dniem, `week` = stanem sprzed tygodnia, `month` = stanem sprzed miesiąca, `start` = pierwszym odczytem (2.9.2) |
| `party_on` | wł. | Świętuj, gdy łączny czas gry osiągnie cel (3.0.7) |
| `party_goals` | `20000` | Cele do świętowania. Oddziel je znakiem ; i nadaj im nazwę, jeśli chcesz: 20k; Połowa = 50000 (3.0.7) |
| `party_source` | `own` | Świętuj: `own` = tylko te cele / `countdown` = cele odliczania / `both` = jedne i drugie (3.0.7) |
| `party_view` | `all` | Liczony czas łączny: `all` = Wszystko / `paid` = Tylko płatne gry / `known` = Liczy się dla Steam (3.0.7) |
| `party_late_days` | 7 | Nadrób świętowanie do … dni później. Dla celów osiągniętych, zanim aplikacja mogła je świętować. 0 = nigdy. (3.0.7) |
| `party_show` | `note` | Na komputerze: `note` = mały komunikat z przyciskiem / `open` = od razu obraz, jeśli okno jest na wierzchu / `off` = nic, tylko wiersz w statystykach (3.0.7) |
| `party_animate` | wł. | Rozsyp trochę konfetti (3.0.7) |
| `party_wait_play` | wł. | Czekaj, gdy sam gram (3.0.7) |
| `party_quiet` | wł. | Czekaj w czasie ciszy nocnej (3.0.7) |
| `party_quiet_from` | 22 | Cisza od (godzina) (3.0.7) |
| `party_quiet_to` | 8 | Cisza do (godzina) (3.0.7) |
| `party_phone` | wł. | Powiadom też aplikację na telefonie (3.0.7) |
| `party_humor` | wł. | Jedno zdanie z przekąsem pod liczbą (3.0.7) |
| `party_pic_form` | `wide` | Format: `wide` = szeroki (1920 × 1080) / `square` = kwadratowy (1080 × 1080) / `story` = pionowy (1080 × 1920) (3.0.7) |
| `party_pic_look` | `auto` | Kolory: `auto` = jak okno / `dark` = ciemne / `light` = jasne (3.0.7) |
| `party_pic_name` | – | Nazwa na obrazie. Zostaw puste, aby obraz był bez nazwy. (3.0.7) |
| `party_pic_date` | wł. | Data na obrazie (3.0.7) |
| `party_pic_days` | wł. | Dni bez przerwy na obrazie (3.0.7) |
| `party_pic_games` | wł. | Liczba gier na obrazie (3.0.7) |

## Osiągnięcia
| Klucz | Domyślnie | Znaczenie |
|---|---|---|
| `achievements_max_parallel` | 1 | jednocześnie |
| `achievements_max` | 0 | maksymalnie na grę, 0 = wszystkie |
| `achievements_delay_seconds` / `achievements_delay_max_seconds` | 0 / 0 | przerwa między osiągnięciami |
| `achievements_natural` | wył. | częste najpierw |
| `ach_pace_mode` | `manual` | Kolejność i przerwy: `manual` = Ręcznie (własna przerwa w sekundach) / `global` = Według światowych wskaźników odblokowania / `friend` = Jak w publicznym profilu znajomego |
| `ach_pace_basis` | `game` | Czas podawany jako `game` = godziny na grę / `achievement` = średnio minut na osiągnięcie |
| `ach_pace_hours` | 10 | Godziny na wszystkie osiągnięcia gry |
| `ach_pace_minutes` | 15 | Minuty na osiągnięcie (średnio) |
| `ach_pace_even_share` | 25 | Część czasu rozłożona równo (%) |
| `ach_pace_jitter` | 30 | Losowe odchylenie każdej przerwy (± %) |
| `ach_pace_min_gap_seconds` | 20 | Najkrótsza przerwa (sekundy) |
| `ach_pace_max_gap_minutes` | 180 | Najdłuższa przerwa (minuty, 0 = bez limitu) |
| `ach_pace_first_delay_minutes` | 5 | Czekanie przed pierwszym osiągnięciem (minuty) |
| `ach_pace_friend` | – | Znajomy (SteamID64, link do profilu lub własna nazwa) |
| `ach_pace_friend_speed` | 1 | Szybkość (2 = dwa razy szybciej niż znajomy) |
| `ach_pace_missing` | `global` | Osiągnięcia, których znajomy nie ma: `global` = odblokuj potem według wskaźnika światowego / `blend` = odblokuj pomiędzy, gdzie pasuje wskaźnik światowy / `skip` = zostaw zablokowane |
| `ach_pace_fallback` | `global` | Gdy profil nic nie pokazuje dla gry: `global` = użyj wskaźników światowych / `skip` = zostaw grę w spokoju |
| `ach_pace_more` | – | Więcej profili (oddzielone przecinkami) (2.5.4) |
| `ach_pace_pick` | `first` | Przy kilku profilach: `first` = weź pierwszy pasujący / `most` = weź ten z największą liczbą osiągnięć (2.5.4) |
| `ach_pace_take` | `both` | Przejmij z profilu: `both` = kolejność i przerwy / `order` = tylko kolejność (2.5.4) |
| `ach_pace_stretch` | `speed` | Długość gry: `speed` = jak w profilu, zmieniona przez tempo / `total` = rozciągnij lub skróć do czasu ustawionego niżej (2.5.4) |
| `ach_pace_min_cover` | 20 | Osiągnięcia z godziną, które profil musi mieć (%, 0 = dowolnie) (2.5.4) |
| `ach_pace_max_bulk` | 50 | Pomiń profil, jeśli więcej przyszło naraz (%, 100 = nigdy) (2.5.4) |
| `ach_pace_keep_days` | 30 | Przechowuj szablony (dni, 0 = za każdym razem pytaj Steam) (2.5.4) |
| `ach_pace_night` | wył. | W nocy nic nie odblokowuj (2.5.4) |
| `ach_pace_night_from` | 23 | Cisza od (godzina) (2.5.4) |
| `ach_pace_night_to` | 7 | Cisza do (godzina) (2.5.4) |
| `ach_pace_night_spread` | 45 | Po nocy wznów losowo do … minut później (2.5.4) |
| `ach_pace_games` | – | Własny profil dla tej gry (2.5.4) |
| `ach_fast_*` | `effort`, 0, 0, 0 … | Najszybsze 100 %: kolejność (`effort`, `rarest`, `open`, `progress`, `hours`), najwięcej brakujących osiągnięć, najniższy wskaźnik, najmniejszy postęp, pomijane gry, waga rzadkich |
| `ach_rates_days`, `ach_scan_parallel`, `ach_scan_delay_ms` | 30, 4, 200 | Jak długo światowe wskaźniki są aktualne, liczba gier czytanych naraz, przerwa między zapytaniami |
| `ach_guide_*` | `steam` | Szukanie poradników: strona (`steam`, `google`, `duckduckgo`, `bing`, `youtube`, `custom`), własny adres, dodatkowe słowa, dokładna fraza, kolejność na Steam |
| `ach_chart_*` | 90, `day`, `auto` | Wykres: okres w dniach (0 = wszystko), słupek na `day`/`week`/`month`/`year`, źródło, skala logarytmiczna, suma narastająca |
| `ach_count_library` | wł. | liczyć wszystkie osiągnięcia biblioteki |
| `ach_count_steam` | wł. | liczyć jak profil Steam (1.0.9) |
| `ach_table_on` | wł. | Pokaż tabelę „biblioteka, darmowe pakiety, cały Steam” na karcie Osiągnięcia (2.2.1) |
| `ach_table_games` | wł. | Kolumna z liczbą gier (2.2.1) |
| `ach_table_have` | wł. | Kolumna z tym, co już masz (2.2.1) |
| `ach_table_gone` | wył. | Licz także gry, których nie można już kupić (2.2.1) |
| `ach_table_only_games` | wył. | „Wszystkie gry na Steam”: tylko prawdziwe gry, bez dem i programów (2.2.1) |
| `perfect_on` | `true` | Pilnuj gier ukończonych w 100 % (3.2.0) |
| `perfect_hours` | `12` | Sprawdzaj co (godziny) (1–168) (3.2.0) |
| `perfect_tell` | `["new", "gone"]` | Powiadamiaj o: `new` Doszły nowe osiągnięcia / `gone` Osiągnięcia zostały zresetowane / `back` Gra ma znów 100 % (3.2.0) |
| `perfect_min` | `1` | Powiadamiaj od tylu nowych osiągnięć (1–100) (3.2.0) |
| `perfect_again` | `"run"` | Kiedy tryb osiągnięć odblokuje nowe: `run` Przy najbliższym uruchomieniu / `wait` Dopiero po kilku dniach / `hand` Tylko gdy o to poproszę (3.2.0) |
| `perfect_wait_days` | `7` | Czekaj tyle dni (1–90) (3.2.0) |
| `perfect_family` | `false` | Także gry pożyczone z rodziny Steam (3.2.0) |
| `perfect_keep_days` | `365` | Trzymaj na liście gry, które wróciły do 100 % (dni) (0–3650) (3.2.0) |
| `perfect_desktop` | `true` | Wiadomość na tym komputerze (3.2.0) |
| `perfect_phone` | `true` | Wiadomość na telefonie (3.2.0) |
| `catalog_cache` | wył. | zapisuje odpowiedzi dla każdej aplikacji na Steam, nie tylko z twojej biblioteki (1.1.9) |
| `cache_dir` | puste | własny folder na wszystkie cache; puste = `<folder danych>\cache` (1.1.9) |
| `log_dir` | puste | własny folder na dzienniki; puste = folder danych (1.8.3) |
| `move_compare` | `content` | jak porównywana jest przeniesiona kopia: `content` (zawartość) lub `size` (rozmiar) (1.8.3) |
| `move_originals` | `delete` | oryginały po przeniesieniu: `delete` (usuń) lub `keep` (zachowaj) (1.8.3) |
| `connect_settings` | `old` | czyje ustawienia liczą się przy podłączaniu starego folderu: `old` (z folderu) lub `new` (z tego komputera) (2.1.5) |
| `achievements_order` | `progress` | kolejność |

## Free Packages
| Klucz | Domyślnie | Znaczenie |
|---|---|---|
| `free_include_games` / `_demos` / `_dlc` / `_software` / `_soundtracks` / `_mods` | wł./wył./wł./wł./wył./wył. | rodzaje |
| `free_only_achievements` / `free_only_trading_cards` | wł. / wył. | cechy |
| `free_skip_owned` / `free_owned_from_steam` / `free_precheck` / `free_skip_ignored` | wł. | sprawdzenia przed odebraniem |
| `free_only_wishlist` / `free_only_promos` | wył. | zawężenie |
| `free_reload_search` / `free_reload_details` / `free_reload_auto_skips` / `free_reload_manual_skips` | wł. / wł. / wł. / wył. | Okno 🔄 Przeładuj: co zostaje usunięte (ostatni wybór jest zapamiętywany) |
| `free_window_limit` / `free_window_minutes` / `free_cooldown_minutes` | 30 / 90 / 91 | limit aktywacji Steam |
| `free_random_checks` | 2 | losowe pakiety, które decydują po odmowie, 0 = aż któryś przejdzie |
| `free_request_delay` | 1,5 | sekundy między żądaniami |
| `free_include_playtests` / `free_playtest_request` | wył. / wył. | playtesty jako rodzaj; prośba o dostęp do zamkniętych |
| `free_min_rating` / `free_min_reviews` / `free_keep_unrated` / `free_rating_from_base` | 0 / 0 / wył. / wł. | minimalna ocena w %, minimalna liczba recenzji, zachowaj tytuły bez recenzji, użyj oceny gry podstawowej |
| `free_tags_include` / `free_tags_exclude` / `free_tags_mode` | – / – / any | ID tagów Steam chcianych / niechcianych; `any` (jeden) lub `all` (wszystkie) |
| `free_languages` / `free_languages_mode` / `free_language_audio` / `free_keep_unknown` | – / any / wył. / wł. | numery języków Steam; `any` lub `all`, tylko z pełnym dubbingiem, zachowaj tytuły bez danych |
| `free_pause_when_playing` / `free_pause_resume_minutes` | wł. / 0 | pauza odbierania, gdy grasz; dodatkowe minuty po zamknięciu gry |
| `free_watch_hours` / `free_watch_claim` | 0 / wł. | strażnik |
| `free_live` / `free_live_minutes` | wł. / 5 | czytanie listy zmian Steam; minuty między odczytami (1–1440) |
| `free_live_first` / `free_live_tell` | all / all | co trafia na początek / o czym powiadamiać: `all`, `timed` (tylko z datą końca), `off` |
| `free_live_claim` | wył. | dodawanie znalezisk od razu, nawet gdy Free Packages nie działa |
| `free_live_unreleased` / `free_live_recheck_hours` / `free_live_keep_days` | wł. / 6 / 30 | zapamiętywanie pakietów przed premierą; ponowne sprawdzanie co … godzin; zapomnienie znaleziska po … dniach |
| `free_live_catalog` | wł. | zapisywanie zmienionych gier w katalogu Steam (wymaga `catalog_cache`) |
| `free_dlc` | wł. | Szukaj darmowych DLC do każdej gry (2.4.6) |
| `free_dlc_own` | wł. | Także gry, które już masz (2.4.6) |
| `free_dlc_first` | new | Na początku kolejki: `new` = DLC do właśnie dodanych gier, `all` = Wszystkie darmowe DLC, `off` = Żadne, zachowaj kolejność listy (2.4.6) |
| `free_dlc_claim` | new | Dodawaj bez „Start”: `new` = Zaraz po dodaniu ich gry, `all` = Wszystkie, `off` = Nigdy, tylko gdy działa Free Packages (2.4.6) |
| `free_dlc_always` | wł. | Nawet gdy DLC są wyżej wyłączone (2.4.6) |
| `free_dlc_steam` | wył. | Otwieraj w Steam DLC, które może dodać tylko sam Steam (2.4.6) |
| `free_dlc_tell` | wł. | Powiadom, gdy jakieś znajdzie (2.4.6) |
| `free_dlc_days` | 14 | Sprawdź grę ponownie po (dniach) (2.4.6) |
| `free_dlc_pause_ms` | 1000 | Przerwa między zapytaniami (ms) (2.4.6) |
| `pipeline_loop` | wł. | pętla ciągła: kolejne pakiety po odczekaniu (pozostałe kroki pipeline usunięto w 1.0.5) |

## Narzędzia
| Klucz | Domyślnie | Znaczenie |
|---|---|---|
| `cards_parallel` / `cards_check_minutes` | 4 / 20 | karty kolekcjonerskie |
| `cards_order` | fewest_drops | Kolejność: `fewest_drops` najpierw najmniej kart do zdobycia, `most_drops` najpierw najwięcej kart do zdobycia, `least_played` najpierw najkrócej grane, `most_played` najpierw najdłużej grane, `name` według nazwy, `appid` według AppID, `random` losowo (1.6.1) |
| `cards_warmup_hours` / `cards_warmup_parallel` | 0 / 20 | Rozgrzewka: najpierw uruchom razem gry poniżej tylu godzin (0 = wyłączone) / Gry jednocześnie podczas rozgrzewki (1.6.1) |
| `cards_mode` | `sweep` | Karty kolekcjonerskie – Sposób: `sweep` = Za jednym zamachem (zalecane) / `all` = Wszystkie naraz / `own` = Własne ustawienia (3.0.4) |
| `cards_sweep_hours` | 3.0 | Karty kolekcjonerskie – Godziny potrzebne przed kartami (3.0.4) |
| `cards_quick_minutes` | 5 | Karty kolekcjonerskie – Sprawdzaj nowe karty co (minuty) (3.0.4) |
| `cards_skip_hours` | 6.0 | Karty kolekcjonerskie – Godziny bez karty, po których inne mają pierwszeństwo (3.0.4) |
| `cards_hold_others` | wł. | Karty kolekcjonerskie – Wstrzymaj w tym czasie Czas gry i Osiągnięcia (3.0.4) |
| `cards_tell` | `card` | Karty kolekcjonerskie – Wiadomość na telefon: `card` = przy każdej karcie / `game` = przy każdej ukończonej grze / `end` = dopiero na koniec / `off` = nigdy (3.0.4) |
| `cw_on` | wył. | Strażnik kart – Samodzielnie szukaj kart do zdobycia (3.3.1) |
| `cw_hours` | 12 | Strażnik kart – Sprawdzaj co (godziny) [1–168] (3.3.1) |
| `cw_do` | `start` | Strażnik kart – Gdy są karty do zdobycia: `start` = Zbieraj / `tell` = Tylko powiadom (3.3.1) |
| `cw_which` | `all` | Strażnik kart – Które karty się liczą: `all` = Wszystkie pozostałe karty / `new` = Tylko te, które doszły od ostatniego sprawdzenia (3.3.1) |
| `cw_only` | wył. | Strażnik kart – Tylko gry z nowymi kartami (3.3.1) |
| `cw_min` | 1 | Strażnik kart – Zaczynaj dopiero od tylu kart [1–100] (3.3.1) |
| `cw_busy` | `now` | Strażnik kart – Gdy działa czas gry lub osiągnięcia: `now` = Mimo to zacznij karty / `wait` = Poczekaj, aż się skończą (3.3.1) |
| `cw_refund` | wł. | Strażnik kart – Nie ruszaj gier, które można jeszcze zwrócić (3.3.1) |
| `cw_desktop` | wł. | Strażnik kart – Wiadomość na tym komputerze (3.3.1) |
| `cw_phone` | wł. | Strażnik kart – Wiadomość na telefonie (3.3.1) |
| `market_sell_enabled` | off | Zezwól na sprzedaż (zawsze z podglądem i pytaniem) (1.6.1) |
| `market_strategy` | lowest | Reguła ceny: `lowest` jak najtańsza oferta, `undercut` tuż poniżej najtańszej oferty, `median` mediana ostatnich sprzedaży, `higher` wyższa z oferty i mediany (1.6.1) |
| `market_undercut` | 1 | Przebij w dół o (setne) (1.6.1) |
| `market_adjust_percent` | 0 | Podnieś lub obniż cenę (%) (1.6.1) |
| `market_min_price` | 0.05 | Najniższa cena, którą płaci kupujący (1.6.1) |
| `market_review_above` | 2 | Powyżej tej ceny tylko pojedynczo (0 = wyłączone) (1.6.1) |
| `market_keep_copies` | 1 | Egzemplarze każdego przedmiotu, które zostają (1.6.1) |
| `market_keep_foil` | on | Nigdy nie sprzedawaj kart foliowanych (1.6.1) |
| `market_kinds` | card | „Zaproponuj” wybiera: `card` Karta, `foil` Karta foliowana, `booster` Pakiet kart, `background` Tło, `emoticon` Emotikona, `gems` Klejnoty, `other` Inne (1.6.1) |
| `market_exclude` | "" | Nigdy nie sprzedawaj przedmiotów z tych gier (AppID) (1.6.1) |
| `market_daily_items` | 50 | Najwyżej sztuk dziennie (0 = bez limitu) (1.6.1) |
| `market_daily_value` | 0 | Najwyższa kwota dziennie (0 = bez limitu) (1.6.1) |
| `market_price_pause` | 4 | Przerwa między cenami (sekundy) (1.6.1) |
| `market_sell_pause` | 10 | Przerwa między sprzedażami (sekundy) (1.6.1) |
| `market_sell_block` | 0 | Dłuższa przerwa po tylu przedmiotach (0 = nigdy) (3.2.5) |
| `market_sell_rest` | 5 | Długość tej przerwy (minuty) (3.2.5) |
| `market_sell_waiting` | 0 | Czekaj, gdy tyle ofert jest niepotwierdzonych (0 = nie sprawdzaj) (3.2.5) |
| `market_sell_order` | `list` | Kolejność sprzedaży: `list` = jak na liście, `dear` = najpierw najdroższe, `cheap` = najpierw najtańsze, `game` = gra po grze (3.2.5) |
| `market_backoff_minutes` | 5 | Czekanie po „zbyt wiele zapytań” (minuty) (1.6.1) |
| `market_price_hours` | 12 | Używaj ceny przez (godziny) (1.6.1) |
| `market_currency` | 3 | Waluta, dopóki portfel jest nieznany (1.6.1) |
| `market_destroy_enabled` | off | Zezwól na klejnoty, odznaki i zestawy kart (nieodwracalne) (1.6.1) |
| `market_orders_with_prices` | off | „Pobierz ceny” pyta też o najwyższe zlecenie kupna (1.8.9) |
| `market_order_min_percent` | 70 | Sprzedawaj zleceniu kupna dopiero od tej części najtańszej oferty (%, 0 = zawsze) (1.8.9) |
| `market_order_levels` | 1 | Ile poziomów cen zleceń kupna wykorzystać (1.8.9) |
| `market_reprice_raise` | on | Nowe ceny mogą być też wyższe (1.8.9) |
| `market_reprice_max_drop` | 50 | Nigdy nie obniżaj ceny o więcej niż (%) (1.8.9) |
| `market_reprice_min_change` | 1 | Pomijaj mniejsze zmiany ceny (grosze) (1.8.9) |
| `market_reprice_min_days` | 0 | Tylko oferty mające co najmniej tyle dni (1.8.9) |
| `market_booster_keep` | 0 | Zestawy każdej gry, które zostają zamknięte (1.8.9) |
| `market_booster_gems_keep` | 0 | Klejnoty, które mają zostać (1.8.9) |
| `market_booster_untradable` | off | Używaj też klejnotów dających niewymienny zestaw (1.8.9) |
| `market_booster_max` | 10 | Najwięcej zestawów tworzonych naraz (0 = bez limitu) (1.8.9) |
| `market_trade_bot` | on | Pokazuj brakujące karty u bota wymiany (SteamCardExchange) (1.9.1) |
| `market_trade_filter` | all | Lista odznak pokazuje: `all` wszystkie odznaki, `some` tylko z kartami u bota, `complete` tylko gdy bot ma wszystkie brakujące karty (1.9.1) |
| `market_trade_max_missing` | 0 | Z tym filtrem: najwięcej brakujących kart (0 = dowolnie) (1.9.1) |
| `market_trade_max_credits` | 0 | Z tym filtrem: najwięcej kredytów za kartę (0 = dowolnie) (1.9.1) |
| `market_trade_auto` | off | Pytaj bota przy każdym wczytaniu odznak (1.9.1) |
| `market_trade_details` | on | „Brakujące karty” czyta też stronę gry u bota (1.9.1) |
| `market_trade_hours` | 6 | Używaj zapasu bota przez (godziny) (1.9.1) |
| `inventory_filter` | {} | Filtry (1.9.3) |
| `inventory_protect` | [] | Chroń / zdejmij ochronę (1.9.3) |
| `inventory_kinds` | card, foil, booster, background, emoticon, other | „Sprzedaj wszystko” obejmuje (1.9.3) |
| `inventory_keep_copies` | 0 | Egzemplarze każdego przedmiotu, które zostają (1.9.3) |
| `inventory_keep_foil` | off | Nigdy nie sprzedawaj kart foliowanych (1.9.3) |
| `inventory_min_price` | 0.03 | Najniższa cena, którą płaci kupujący (1.9.3) |
| `inventory_review_above` | 2.0 | Powyżej tej ceny tylko pojedynczo (0 = wyłączone) (1.9.3) |
| `inventory_daily_items` | 0 | Najwyżej sztuk dziennie (0 = bez limitu) (1.9.3) |
| `inventory_daily_value` | 0.0 | Najwyższa kwota dziennie (0 = bez limitu) (1.9.3) |
| `inventory_fresh_hours` | 6 | Przed sprzedażą pobierz ponownie ceny starsze niż (godziny) (1.9.3) |
| `inventory_autoload` | on | Wczytaj ekwipunek po otwarciu tej strony (1.9.3) |
| `inventory_autoprice` | off | Pobierz ceny zaraz po wczytaniu (1.9.3) |
| `inventory_skip_games` | "" | Nie wczytuj ekwipunków tych gier (AppID) (1.9.3) |
| `inventory_load_pause` | 3.0 | Przerwa między dwoma ekwipunkami (sekundy) (1.9.3) |
| `inventory_double` | market | Podwójne kliknięcie (1.9.3) |
| `inventory_columns` | name, game, kind, count, net, total, state | Kolumny (1.9.3) |
| `inventory_old_prices` | on | Pokazuj stare ceny (na szaro), dopóki nie ma nowych (2.3.8) |
| `inventory_worth` | on | Zapisuj raz dziennie, ile wart jest ekwipunek (2.3.8) |
| `inventory_history_auto` | off | Wczytuj historię razem z cenami (jedno pytanie więcej na przedmiot) (2.3.8) |
| `inventory_update_days` | 1 | Moje przedmioty (zawartość i ceny) (2.4.4) |
| `inventory_history_hours` | 168 | Pytaj ponownie o historię po (godzinach) (2.3.8) |
| `inventory_history_days` | 0 | Dni historii na przedmiot (0 = wszystko) (2.3.8) |
| `inventory_log_keep` | off | Jak długo przechowywać (2.4.0) |
| `inventory_log_own_days` | 60 | Własna liczba dni (starsze wpisy są usuwane) (2.4.0) |
| `inventory_log_counts` | on | Zapisuj, gdy zmieni się liczba sztuk (2.4.0) |
| `inventory_log_prices` | on | Zapisuj, gdy zmieni się cena (2.4.0) |
| `inventory_log_step` | change | Jak dokładnie śledzić ceny (2.4.0) |
| `inventory_log_auto_hours` | 24 | Czytaj ekwipunek samoczynnie co … godzin (0 = tylko po kliknięciu Wczytaj) (2.4.0) |
| `inventory_log_auto_prices` | off | Pytaj wtedy także o ceny (jedno pytanie na przedmiot) (2.4.0) |
| `inventory_log_items` | {} | Przechowuj ten przedmiot (2.4.0) |
| `wishlist_check_hours` / `wishlist_min_discount` / `wishlist_max_price` / `wishlist_country` | 0 / 50 / 0 / auto | alarm promocji |
| `wp_scope` | `all` | Lista życzeń i alarm promocji – Powiadamiaj o: `all` = wszystkich grach z listy / `own` = tylko grach z własną ceną życzenia (3.3.3) |
| `wp_low` | `off` | Lista życzeń i alarm promocji – Wszystkie gry: także przy najniższej cenie: `off` = nie / `match` = gdy zostanie osiągnięta / `new` = tylko gdy zostanie pobita (3.3.3) |
| `wp_ends` | 0 | Lista życzeń i alarm promocji – Przypomnij … godzin przed końcem oferty (0 = nie) [0–168] (3.3.3) |
| `wp_desktop` | wł. | Lista życzeń i alarm promocji – Wiadomość na tym komputerze (3.3.3) |
| `wp_phone` | wł. | Lista życzeń i alarm promocji – Wiadomość na telefonie (3.3.3) |
| `savegame_dir` / `savegame_keep` | folder danych / 10 | zapisy gier |
| `asv_on` | wył. | Automatyczne kopie zapisów gier – Kopia po zakończeniu gry (3.3.4) |
| `asv_keep` | 5 | Automatyczne kopie zapisów gier – Automatyczne kopie na grę (0 = wszystkie) [0–999] (3.3.4) |
| `asv_scope` | `all` | Automatyczne kopie zapisów gier – Które gry: `all` = Wszystkie, w które gram / `only` = Tylko te z listy / `except` = Wszystkie oprócz tych z listy (3.3.4) |
| `asv_games` | `[]` | Automatyczne kopie zapisów gier – Lista gier (AppID) (3.3.4) |
| `asv_wait` | 20 | Automatyczne kopie zapisów gier – Sekundy oczekiwania po zakończeniu gry [5–600] (3.3.4) |
| `asv_start` | wył. | Automatyczne kopie zapisów gier – Kopia także przy uruchomieniu gry (3.3.4) |
| `asv_every` | 0 | Automatyczne kopie zapisów gier – Także w trakcie gry, co … minut (0 = nie) [0–240] (3.3.4) |
| `asv_min` | 0 | Automatyczne kopie zapisów gier – Dopiero po co najmniej … minutach gry [0–120] (3.3.4) |
| `asv_days` | 0 | Automatyczne kopie zapisów gier – Usuwaj automatyczne kopie po … dniach (0 = nigdy) [0–3650] (3.3.4) |
| `asv_max_mb` | 500 | Automatyczne kopie zapisów gier – Pomijaj gry z zapisami powyżej … MB [1–100000] (3.3.4) |
| `asv_total_mb` | 0 | Automatyczne kopie zapisów gier – Miejsce na wszystkie automatyczne kopie w MB (0 = bez limitu) [0–10000000] (3.3.4) |
| `asv_tell` | `trouble` | Automatyczne kopie zapisów gier – Powiadomienia o automatycznych kopiach: `trouble` = Tylko gdy coś poszło nie tak / `all` = Po każdej kopii / `none` = Nigdy (3.3.4) |
| `asv_desktop` | wł. | Automatyczne kopie zapisów gier – Wiadomość na tym komputerze (3.3.4) |
| `asv_phone` | wł. | Automatyczne kopie zapisów gier – Wiadomość na telefonie (3.3.4) |
| `lv_on` | wył. | Poziom Steam – Regularnie sprawdzaj mój poziom (3.3.5) |
| `lv_hours` | 12 | Poziom Steam – Sprawdzaj co (godziny) [1–168] (3.3.5) |
| `lv_goal` | `next` | Poziom Steam – Cel: `next` = Następny poziom / `ten` = Następna pełna dziesiątka (nowa gablotka) / `own` = Własny poziom (3.3.5) |
| `lv_own` | 100 | Poziom Steam – Mój cel: poziom [1–5000] (3.3.5) |
| `lv_badge` | 5 | Poziom Steam – Twórz odznaki do tego poziomu [1–5] (3.3.5) |
| `lv_foil` | wył. | Poziom Steam – Także odznaki foliowane (drogie) (3.3.5) |
| `lv_skip_drops` | wł. | Poziom Steam – Pomijaj gry, z których wciąż wypadają darmowe karty (3.3.5) |
| `lv_step` | 0 | Poziom Steam – Najwięcej za jeden poziom odznaki (0 = bez limitu) [0–1000] (3.3.5) |
| `lv_budget` | 0 | Poziom Steam – Najwięcej łącznie (0 = bez limitu) [0–100000] (3.3.5) |
| `lv_sets` | 10 | Poziom Steam – Tyle zestawów obliczaj naraz [1–200] (3.3.5) |
| `lv_tell` | `up` | Poziom Steam – Powiadamiaj: `up` = Przy każdym nowym poziomie / `goal` = Tylko po osiągnięciu mojego celu / `none` = Nigdy (3.3.5) |
| `lv_desktop` | wł. | Poziom Steam – Wiadomość na tym komputerze (3.3.5) |
| `lv_phone` | wł. | Poziom Steam – Wiadomość na telefonie (3.3.5) |
| `sc_on` | wył. | Kontrola Steam – Regularnie sprawdzaj Steam (3.3.7) |
| `sc_tell` | `changed` | Kontrola Steam – Powiadamiaj o: `changed` = Tylko gdy Steam coś zmienił / `all` = Także przy wygasłym logowaniu, złym kluczu lub awarii / `none` = Nigdy (3.3.7) |
| `sc_hours` | 24 | Kontrola Steam – Sprawdzaj co (godziny) [1–336] (3.3.7) |
| `sc_sure` | 2 | Kontrola Steam – Zgłaszaj dopiero po tylu kontrolach z rzędu [1–5] (3.3.7) |
| `sc_well` | wł. | Kontrola Steam – Powiadom też, gdy znów działa (3.3.7) |
| `sc_pause` | 1 | Kontrola Steam – Przerwa między pytaniami (sekundy) [0.5–30] (3.3.7) |
| `sc_slow` | 10 | Kontrola Steam – Odpowiedź jest wolna od (sekundy, 0 = nigdy) [0–60] (3.3.7) |
| `sc_probes` | `all` | Kontrola Steam – O co pytać Steam: `price` = Ceny w sklepie / `dlcs` = DLC do gry (3.4.9) / `details` = Szczegóły gry / `page` = Strona gry w sklepie / `search` = Wyszukiwanie darmowych gier / `tags` = Nazwy znaczników / `rare` = Rzadkość osiągnięć / `sets` = Lista osiągnięć z zestawami / `news` = Aktualności gry / `players` = Ilu gra w grę (3.5.2) / `mods` = Wersje modów z Warsztatu (3.5.9) / `servers` = Lista serwerów Steam / `market` = Ceny na rynku / `library` = Twoje gry i godziny / `counts` = Twoje osiągnięcia w grach / `trophies` = Jak rzadkie są Twoje osiągnięcia (3.4.3) / `level` = Twój poziom i odznaki / `profile` = Twój profil / `wishes` = Twoja lista życzeń / `friends` = Twoja lista znajomych / `owned` = Co ma twoje konto / `licences` = Twoje licencje / `history` = Twoja historia zakupów / `cloud` = Pliki w Steam Cloud (3.5.3) / `badges` = Twoja strona odznak z kartami / `inventory` = Twój ekwipunek / `wallet` = Waluta i opłaty portfela / `listings` = Twoje oferty na rynku / `boosters` = Strona tworzenia pakietów / `family` = Twoja rodzina Steam / `devices` = Urządzenia zalogowane w Steam (3.3.7) |
| `sc_desktop` | wł. | Kontrola Steam – Wiadomość na tym komputerze (3.3.7) |
| `sc_phone` | wł. | Kontrola Steam – Wiadomość na telefonie (3.3.7) |
| `ssg_on` | wył. | Automatyczne kopiowanie zrzutów ekranu – Samo kopiuj nowe zrzuty ekranu (3.3.8) |
| `ssg_dir` | `""` | Automatyczne kopiowanie zrzutów ekranu – Folder na kopie. Puste = „Steam-Screenshots” w twoich obrazach. Jeśli wybierzesz folder synchronizowany z chmurą, na przykład Proton Drive lub OneDrive, obrazy same tam trafią. (3.3.8) |
| `ssg_layout` | `game` | Automatyczne kopiowanie zrzutów ekranu – Układ kopii: `game` = Jeden folder na grę / `game_year` = Gra, a w niej rok / `year_game` = Rok, a w nim gra / `month` = Jeden folder na miesiąc / `flat` = Wszystko w jednym folderze (3.3.8) |
| `ssg_scope` | `all` | Automatyczne kopiowanie zrzutów ekranu – Które gry: `all` = Wszystkie, w które gram / `only` = Tylko te z listy / `except` = Wszystkie oprócz tych z listy (3.3.8) |
| `ssg_games` | `[]` | Automatyczne kopiowanie zrzutów ekranu – Lista gier (AppID) (3.3.8) |
| `ssg_play` | wł. | Automatyczne kopiowanie zrzutów ekranu – Sprawdzaj, gdy skończę grę (3.3.8) |
| `ssg_wait` | 10 | Automatyczne kopiowanie zrzutów ekranu – Sekundy oczekiwania po zakończeniu gry [5–600] (3.3.8) |
| `ssg_every` | 60 | Automatyczne kopiowanie zrzutów ekranu – Sprawdzaj też co … minut (0 = nie) [0–1440] (3.3.8) |
| `ssg_start` | wł. | Automatyczne kopiowanie zrzutów ekranu – Sprawdzaj też po uruchomieniu programu (3.3.8) |
| `ssg_past` | wł. | Automatyczne kopiowanie zrzutów ekranu – Kopiuj też starsze obrazy (3.3.8) |
| `ssg_readable` | wł. | Automatyczne kopiowanie zrzutów ekranu – Nazywaj pliki według gry i daty (3.3.8) |
| `ssg_hidden` | wył. | Automatyczne kopiowanie zrzutów ekranu – Kopiuj też obrazy z ukrytych gier (3.3.8) |
| `ssg_accounts` | wył. | Automatyczne kopiowanie zrzutów ekranu – Obrazy wszystkich kont Steam na tym PC (3.3.8) |
| `ssg_free_mb` | 1000 | Automatyczne kopiowanie zrzutów ekranu – Zostaw co najmniej … MB wolnego na dysku (0 = nie sprawdzaj) [0–1000000] (3.3.8) |
| `ssg_tell` | `trouble` | Automatyczne kopiowanie zrzutów ekranu – Powiadomienia o skopiowanych zrzutach: `trouble` = Tylko gdy coś poszło nie tak / `all` = Zawsze, gdy coś skopiowano / `none` = Nigdy (3.3.8) |
| `ssg_desktop` | wł. | Automatyczne kopiowanie zrzutów ekranu – Wiadomość na tym komputerze (3.3.8) |
| `ssg_phone` | wł. | Automatyczne kopiowanie zrzutów ekranu – Wiadomość na telefonie (3.3.8) |
| `room_on` | wył. | Zwalnianie miejsca na pełnych dyskach – Obserwuj dyski i daj znać, gdy któryś jest prawie pełny (3.4.0) |
| `room_mode` | `gb` | Zwalnianie miejsca na pełnych dyskach – Dysk jest prawie pełny: `gb` = poniżej liczby GB / `percent` = poniżej części dysku (3.4.0) |
| `room_gb` | 50 | Zwalnianie miejsca na pełnych dyskach – Powiadom poniżej … GB wolnego [1–100000] (3.4.0) |
| `room_percent` | 10 | Zwalnianie miejsca na pełnych dyskach – Powiadom poniżej … procent wolnego [1–90] (3.4.0) |
| `room_goal` | 100 | Zwalnianie miejsca na pełnych dyskach – Tyle GB ma być na końcu wolne [1–100000]. Program zaznacza tylko tyle gier, ile do tego potrzeba. Na małych dyskach wymaga najwyżej 90 procent. (3.4.0) |
| `room_order` | `mix` | Zwalnianie miejsca na pełnych dyskach – Najpierw proponuj: `mix` = Duże i dawno niegrane / `old` = Najdawniej grane / `size` = Największe / `hours` = Te z najmniejszą liczbą własnych godzin (3.4.0) |
| `room_real` | wł. | Zwalnianie miejsca na pełnych dyskach – Najpierw odlicz mój idling. Odliczyć można tylko sesje zapisane przez ten program. Bez tej opcji gra z wczorajszego idlingu liczy się jako grana wczoraj. (3.4.0) |
| `room_rest` | 90 | Zwalnianie miejsca na pełnych dyskach – Zostają gry naprawdę grane w ostatnich … dniach (0 = bez znaczenia) [0–3650] (3.4.0) |
| `room_fresh` | 14 | Zwalnianie miejsca na pełnych dyskach – Nietknięte gry zostają … dni po instalacji lub aktualizacji [0–365] (3.4.0) |
| `room_hours` | 0 | Zwalnianie miejsca na pełnych dyskach – Zostają gry z co najmniej … własnymi godzinami (0 = bez znaczenia) [0–100000] (3.4.0) |
| `room_min_mb` | 1000 | Zwalnianie miejsca na pełnych dyskach – Nie proponuj gier poniżej … MB [0–1000000] (3.4.0) |
| `room_leftovers` | wł. | Zwalnianie miejsca na pełnych dyskach – Najpierw licz to, o czym Steam zapomniał. Pamięć shaderów, pliki Warsztatu i pobrania gier, które nie są już zainstalowane. W karcie z resztkami trafiają do kosza, więc mniej gier musi zniknąć. (3.4.0) |
| `room_never` | `[]` | Zwalnianie miejsca na pełnych dyskach – Nigdy nie proponuj tych gier. Numery AppID oddzielone przecinkami. Lista w oknie i aplikacja na telefon mają do tego przycisk. (3.4.0) |
| `room_skip` | `""` | Zwalnianie miejsca na pełnych dyskach – Zostaw te dyski w spokoju. Na przykład D: lub /media/games, kilka oddziel średnikami. (3.4.0) |
| `room_every` | 60 | Zwalnianie miejsca na pełnych dyskach – Sprawdzaj co … minut [5–1440] (3.4.0) |
| `room_again` | 7 | Zwalnianie miejsca na pełnych dyskach – Przypomnij ponownie po … dniach (0 = tylko raz) [0–365] (3.4.0) |
| `room_desktop` | wł. | Zwalnianie miejsca na pełnych dyskach – Wiadomość na tym komputerze (3.4.0) |
| `room_phone` | wł. | Zwalnianie miejsca na pełnych dyskach – Wiadomość na telefonie (3.4.0) |
| `diary_on` | wł. | Dziennik gry – Prowadź dziennik (3.4.1) |
| `diary_min` | 3 | Dziennik gry – Krótsze sesje się nie liczą (minuty) [0–120] (3.4.1) |
| `diary_gap` | 10 | Dziennik gry – Przerwa do … minut to nadal ta sama sesja [0–240]. Na wypadek restartu lub awarii. Sama przerwa nie jest liczona. (3.4.1) |
| `diary_break` | 0 | Dziennik gry – Przypomnij o przerwie po … minutach (0 = nigdy) [0–1440] (3.4.1) |
| `diary_limit` | 0 | Dziennik gry – Powiadom, gdy zagram … minut jednego dnia (0 = nigdy) [0–1440] (3.4.1) |
| `diary_report` | `none` | Dziennik gry – Wysyłaj podsumowanie: `none` = Nigdy / `week` = Co tydzień, w poniedziałek / `month` = Co miesiąc, pierwszego (3.4.1) |
| `diary_max` | 24 | Dziennik gry – Dłuższe sesje się nie liczą (godziny) [0–168]. Ktoś zapomniał zamknąć grę. 0 = liczy się każda sesja. (3.4.1) |
| `diary_day` | 0 | Dziennik gry – Dzień zaczyna się o godzinie … [0–12]. Przy 5 granie do czwartej w nocy należy do poprzedniego wieczoru. (3.4.1) |
| `diary_never` | `[]` | Dziennik gry – Nie w dzienniku. AppID oddzielone przecinkami: na przykład programy ze Steama działające cały dzień. (3.4.1) |
| `diary_keep` | 0 | Dziennik gry – Zapominaj sesje po … dniach [0–36500]. 0 = zachowaj na zawsze. Zapomnianych nie da się przywrócić. (3.4.1) |
| `diary_break_again` | 30 | Dziennik gry – … i znowu co … minut (0 = tylko raz) [0–1440] (3.4.1) |
| `diary_hour` | 9 | Dziennik gry – Podsumowanie nie przed godziną … [0–23] (3.4.1) |
| `diary_desktop` | wł. | Dziennik gry – Wiadomość na tym komputerze (3.4.1) |
| `diary_phone` | wł. | Dziennik gry – Wiadomość na telefonie (3.4.1) |
| `trophy_own` | wył. | Gablota z trofeami – Tylko gry bez pomocy tego programu. Pomija każdą grę, w której działał tryb osiągnięć lub którą ukończył, o ile program to pamięta. (3.4.3) |
| `trophy_on` | wył. | Gablota z trofeami – Samodzielnie szukaj nowych (3.4.3) |
| `trophy_hours` | 24 | Gablota z trofeami – Sprawdzaj co … godzin [1–336] (3.4.3) |
| `trophy_tell` | `none` | Gablota z trofeami – Powiadom, gdy dojdzie rzadkie: `none` = Nigdy / `own` = Tylko gry bez pomocy tego programu / `all` = Wszystkie gry (3.4.3) |
| `trophy_rare` | 5 | Gablota z trofeami – Rzadkie dla powiadomienia: do … % graczy [0.1–50] (3.4.3) |
| `trophy_secret` | wł. | Gablota z trofeami – Pokazuj tekst ukrytych osiągnięć (3.4.3) |
| `trophy_zero` | wł. | Gablota z trofeami – Licz osiągnięcia z 0,0 %. Steam podaje 0,0 % także wtedy, gdy osiągnięcie jest całkiem nowe lub jego liczby są błędne. (3.4.3) |
| `trophy_per_game` | 0 | Gablota z trofeami – Najwyżej … z każdej gry na liście [0–50]. 0 = 50 najrzadszych z każdej gry. Sumy zawsze liczą wszystkie. (3.4.3) |
| `trophy_most` | 0 | Gablota z trofeami – Pomijaj gry z ponad … osiągnięciami [0–10000]. 0 = bez limitu. Niektóre gry rozdają ich tysiące za nic. (3.4.3) |
| `trophy_skip` | `[]` | Gablota z trofeami – Pomijaj te gry. AppID oddzielone przecinkami. Nie liczą się ani na liście, ani w sumach. (3.4.3) |
| `trophy_days` | 30 | Gablota z trofeami – Odczytaj procenty ponownie po … dniach [1–365]. W międzyczasie pytania dotyczą tylko gier z nowymi osiągnięciami. Przy dużej bibliotece oszczędza to sporo czekania. (3.4.3) |
| `trophy_batch` | 50 | Gablota z trofeami – Gry na jedno zapytanie do Steam [5–100] (3.4.3) |
| `trophy_pause` | 1 | Gablota z trofeami – Przerwa między zapytaniami, sekundy [0.5–30] (3.4.3) |
| `trophy_desktop` | wł. | Gablota z trofeami – Wiadomość na tym komputerze (3.4.3) |
| `trophy_phone` | wł. | Gablota z trofeami – Wiadomość na telefonie (3.4.3) |
| `pile_on` | wł. | Kupka wstydu – Miej oko na kupkę. Zagląda kilka razy dziennie i raz dziennie zapisuje, jak wysoka jest kupka, na potrzeby wykresu i powiadomień. Steam nie jest o nic pytany. (3.4.4) |
| `pile_touch` | 15 | Kupka wstydu – Naprawdę zagrane mniej niż … minut = nieruszona [0–600] (3.4.4) |
| `pile_rest` | 60 | Kupka wstydu – Odłożona po … dniach bez grania [1–3650] (3.4.4) |
| `pile_time` | `main` | Kupka wstydu – Który czas przejścia się liczy: `main` = Fabuła (zalecane) / `extra` = Fabuła z dodatkami / `full` = Wszystko (100 %). Jeśli go brakuje, używany jest najbliższy inny. Twoje własne czasy zawsze wygrywają. (3.4.4) |
| `pile_done` | 100 | Kupka wstydu – Ukończona od … % czasu przejścia [10–500]. Steam nie mówi, czy widziałeś napisy końcowe, więc muszą wystarczyć godziny. Jeśli coś się nie zgadza, ustaw grę ręcznie na liście. (3.4.4) |
| `pile_full` | wł. | Kupka wstydu – Wszystkie osiągnięcia = opanowana. Tylko jeśli odblokowałeś je samodzielnie. Gry, w których osiągnięcia odblokował ten program, się nie liczą, tak samo jak te, w które nigdy nie grałeś. (3.4.4) |
| `pile_guess` | 0 | Kupka wstydu – Gry bez znanego czasu: przyjmij … godzin (0 = pozostaw otwarte) [0–1000]. Dotyczy pozostałego czasu i „ukończonej”. Takie czasy mają znak ~. (3.4.4) |
| `pile_igdb` | wł. | Kupka wstydu – Pytaj IGDB o brakujące czasy. Tylko z twoim własnym darmowym kluczem IGDB, tym samym co dla czasów przejścia w bibliotece. Bez niego liczą się tylko zapisane i własne czasy. (3.4.4) |
| `pile_going` | wł. | Kupka wstydu – Gry, w które właśnie gram, też są na kupce (3.4.4) |
| `pile_free` | wył. | Kupka wstydu – Licz darmowe gry (3.4.4) |
| `pile_family` | wył. | Kupka wstydu – Licz gry pożyczone z rodziny Steam (3.4.4) |
| `pile_never` | `[]` | Kupka wstydu – Nie na kupce. AppID oddzielone przecinkami: na przykład benchmarki i narzędzia. (3.4.4) |
| `pile_order` | `near` | Kupka wstydu – Co ukończyć w następnej kolejności: `near` = Najpierw najbardziej zaawansowana / `short` = Najpierw najszybsza do ukończenia / `old` = Najpierw najdłużej czekająca / `long` = Najpierw najdłuższa (3.4.4) |
| `pile_next_max` | 0 | Kupka wstydu – Proponuj tylko gry, do których końca zostało najwyżej … godzin (0 = wszystkie) [0–10000] (3.4.4) |
| `pile_pace` | 0 | Kupka wstydu – Gram … godzin tygodniowo (0 = oblicz) [0–168]. Obliczane z dziennika gry albo z ostatnich dwóch tygodni na Steamie, dopóki dziennik jest młody. Idling to nie granie. (3.4.4) |
| `pile_pace_days` | 30 | Kupka wstydu – Oblicz z ostatnich … dni [7–365] (3.4.4) |
| `pile_cheer` | wył. | Kupka wstydu – Powiadom, gdy ukończę grę (3.4.4) |
| `pile_report` | `none` | Kupka wstydu – Wysyłaj podsumowanie: `none` = Nigdy / `week` = Co tydzień, w poniedziałek / `month` = Co miesiąc, pierwszego (3.4.4) |
| `pile_hour` | 9 | Kupka wstydu – Podsumowanie nie przed godziną … [0–23] (3.4.4) |
| `pile_desktop` | wł. | Kupka wstydu – Wiadomość na tym komputerze (3.4.4) |
| `pile_phone` | wł. | Kupka wstydu – Wiadomość na telefonie (3.4.4) |
| `gone_on` | wł. | Już nie do kupienia – Samodzielnie obserwuj sklep. Tylko wtedy znany jest dzień zniknięcia gry. To jedno zapytanie do Steam na 200 gier, bez klucza i logowania. (3.4.7) |
| `gone_tell` | `none` | Już nie do kupienia – Wysyłaj powiadomienie: `none` = Nigdy / `gone` = Gdy gra znika / `both` = Gdy któraś znika lub wraca (3.4.7) |
| `gone_order` | `newest` | Już nie do kupienia – Kolejność listy: `newest` = Najpierw ostatnio zniknięte / `name` = Według nazwy / `hours` = Najpierw najczęściej grane (3.4.7) |
| `gone_wishes` | wył. | Już nie do kupienia – Obserwuj też moją listę życzeń. Tego, co stamtąd zniknie, nie kupisz już na Steam. Takie gry mają na liście serce. (3.4.7) |
| `gone_elsewhere` | wł. | Już nie do kupienia – Sprawdzaj, czy jest jeszcze sprzedawana w innym kraju. Pyta o brakujące gry sklep w USA (w USA brytyjski). To, co jest tam w sprzedaży, ma na liście opis "nie w twoim kraju". Twój kraj to ten ustawiony przy liście życzeń. (3.4.7) |
| `gone_apps` / `gone_tools` | wył. / wył. | Już nie do kupienia – Także programy / Także narzędzia (4.0.6) |
| `gone_demos` | wył. | Już nie do kupienia – Także dema i wersje testowe. Nigdy nie były sprzedawane osobno. Gdy strony już nie ma, tylko nazwa mówi, co to było, na przykład "Playtest" lub "Demo". (4.0.6) |
| `gone_family` | wył. | Już nie do kupienia – Licz gry pożyczone z rodziny Steam (3.4.7) |
| `gone_sure` | 12 | Już nie do kupienia – Licz dopiero, gdy po … godzinach nadal jej brak [0–72]. Sklep Steam miewa gorsze dni. 0 = liczy się pierwsze sprawdzenie. (3.4.7) |
| `gone_hours` | 24 | Już nie do kupienia – Sprawdzaj co … godzin [6–336] (3.4.7) |
| `gone_batch` | 200 | Już nie do kupienia – Gry na jedno zapytanie do Steam [20–200] (3.4.7) |
| `gone_pause` | 2 | Już nie do kupienia – Przerwa między zapytaniami, sekundy [0.5–30] (3.4.7) |
| `gone_skip` | `[]` | Już nie do kupienia – Pomijaj te gry. AppID oddzielone przecinkami. Nie liczą się ani na liście, ani w sumach. (3.4.7) |
| `gone_desktop` | wł. | Już nie do kupienia – Wiadomość na tym komputerze (3.4.7) |
| `gone_phone` | wł. | Już nie do kupienia – Wiadomość na telefonie (3.4.7) |
| `addon_on` | wł. | DLC do twoich gier – Sam aktualizuj ceny. Jedno zapytanie do Steam na każde 200 gier i każde 200 DLC, bez klucza i logowania. (3.4.9) |
| `addon_tell` | `none` | DLC do twoich gier – Wysyłaj powiadomienie: `none` = Nigdy / `sale` = Gdy brakujące DLC jest w promocji / `new` = Gdy pojawi się nowe DLC / `both` = Oba (3.4.9) |
| `addon_cut` | 50 | DLC do twoich gier – Od tej zniżki w % [1–100] (3.4.9) |
| `addon_max` | 0 | DLC do twoich gier – Tylko do tej ceny (0 = dowolna) [0–1000]. W walucie twojego sklepu. Dotyczy tylko powiadomień, lista zawsze pokazuje wszystko. (3.4.9) |
| `addon_order` | `cut` | DLC do twoich gier – Kolejność listy: `cut` = Największa zniżka najpierw / `price` = Najtańsze najpierw / `name` = Według nazwy / `game` = Według gry / `newest` = Najnowsze najpierw (3.4.9) |
| `addon_games_order` | `near` | DLC do twoich gier – Kolejność gier: `near` = Najpierw tam, gdzie brakuje najmniej / `cost` = Najpierw najtańsze do skompletowania / `name` = Według nazwy / `hours` = Najpierw najczęściej grane (3.4.9) |
| `addon_music` | wł. | DLC do twoich gier – Licz ścieżki dźwiękowe (3.4.9) |
| `addon_soon` | wył. | DLC do twoich gier – Pokazuj też zapowiedziane DLC (3.4.9) |
| `addon_off` | wył. | DLC do twoich gier – Pokazuj też DLC, których nie można kupić. Nigdy nie liczą się jako brakujące, bo wtedy nikt nie skompletowałby gry. (3.4.9) |
| `addon_family` | wył. | DLC do twoich gier – Licz gry pożyczone z rodziny Steam (3.4.9) |
| `addon_played` | 0 | DLC do twoich gier – Tylko gry z co najmniej … godzinami [0–10000] (3.4.9) |
| `addon_hours` | 24 | DLC do twoich gier – Sprawdzaj co … godzin [6–336] (3.4.9) |
| `addon_days` | 7 | DLC do twoich gier – Szukaj nowych DLC co … dni [1–90] (3.4.9) |
| `addon_batch` | 200 | DLC do twoich gier – Gry na jedno zapytanie do Steam [20–200] (3.4.9) |
| `addon_pause` | 2 | DLC do twoich gier – Przerwa między zapytaniami, sekundy [0.5–30] (3.4.9) |
| `addon_skip` | `[]` | DLC do twoich gier – Pomijaj te gry. AppID gier lub pojedynczych DLC, oddzielone przecinkami. Nie liczą się ani na liście, ani w sumach. (3.4.9) |
| `addon_desktop` | wł. | DLC do twoich gier – Wiadomość na tym komputerze (3.4.9) |
| `addon_phone` | wł. | DLC do twoich gier – Wiadomość na telefonie (3.4.9) |
| `lo_on` | wł. | Opcje uruchamiania – Sprawdzaj samodzielnie. Czyta ten jeden plik na tym komputerze. Steam nie jest o nic pytany. (3.5.0) |
| `lo_auto` | wł. | Opcje uruchamiania – Zapisuj zmiany, gdy tylko Steam zostanie zamknięty. Wył.: czekają, aż naciśniesz „Zapisz teraz”. Steam nigdy nie jest w tym celu zamykany. (3.5.0) |
| `lo_notice` | wł. | Opcje uruchamiania – Notuj, co zmieniono poza tym programem. Bez tego nie da się odzyskać niczego, o czym Steam zapomniał. (3.5.0) |
| `lo_order` | `name` | Opcje uruchamiania – Kolejność listy: `name` = Według nazwy / `hours` = Najpierw najczęściej grane / `changed` = Ostatnio zmienione najpierw (3.5.0) |
| `lo_minutes` | 60 | Opcje uruchamiania – Sprawdzaj co … minut [5–1440] (3.5.0) |
| `lo_wait` | 10 | Opcje uruchamiania – Odczekaj … sekund po zamknięciu Steam [0–120] (3.5.0) |
| `lo_hints` | wł. | Opcje uruchamiania – Pokaż, co wygląda na pomyłkę. Niezamknięty cudzysłów, podwójne słowo, brak %command%. To tylko wskazówki: co gra rozumie, wie tylko ona. (3.5.0) |
| `lo_tools` | wył. | Opcje uruchamiania – Także to, czego nie ma w bibliotece. Zwrócone gry i narzędzia często zostawiają swoje opcje. Steam podaje tu tylko ich numer. (3.5.0) |
| `lo_keep` | 365 | Opcje uruchamiania – Przechowuj zmiany … dni (0 = zawsze) [0–3650] (3.5.0) |
| `lo_backups` | 10 | Opcje uruchamiania – Kopie pliku Steam [1–50]. Powstaje przed każdym zapisem. Gdy jest ich więcej, znika najstarsza. (3.5.0) |
| `lo_desktop` | wł. | Opcje uruchamiania – Wiadomość na tym komputerze (3.5.0) |
| `lo_templates` | `["-novid -nojoy", "-windowed -noborder", "gamemoderun %command%"]` | Opcje uruchamiania – Zapisz jako szablon (3.5.0) |
| `players_on` | wł. | Liczba graczy – Sprawdzaj samodzielnie. Steam odpowiada na jedno pytanie o jedną grę. Duża biblioteka jest więc odpytywana małymi porcjami w ciągu dnia, bez klucza i logowania. (3.5.2) |
| `players_hours` | 24 | Liczba graczy – Sprawdzaj co … godzin [3–336] (3.5.2) |
| `players_tell` | `none` | Liczba graczy – Wysyłaj powiadomienie: `none` = Nigdy / `wake` = Gdy gra się budzi / `fall` = Gdy gra zasypia / `both` = Jedno i drugie (3.5.2) |
| `players_order` | `most` | Liczba graczy – Kolejność listy: `most` = Najpierw najwięcej graczy / `least` = Najpierw najmniej graczy / `change` = Najpierw największa różnica / `name` = Według nazwy / `hours` = Najpierw najczęściej grane (3.5.2) |
| `players_tiny` | 20 | Liczba graczy – Prawie nikt: mniej niż … graczy [2–1000] (3.5.2) |
| `players_big` | 10000 | Liczba graczy – Tłoczno: od … graczy [100–1000000] (3.5.2) |
| `players_rise` | 200 | Liczba graczy – Budzi się: co najmniej … % więcej niż zwykle [20–5000] (3.5.2) |
| `players_fall` | 70 | Liczba graczy – Zasypia: co najmniej … % mniej niż zwykle [20–95] (3.5.2) |
| `players_least` | 50 | Liczba graczy – … i o co najmniej tylu graczy [1–100000]. Inaczej wzrost z jednego gracza do czterech byłby szturmem o 300 %. (3.5.2) |
| `players_days` | 14 | Liczba graczy – Zwykle to mediana z ostatnich … dni [3–60]. Program potrzebuje trzech własnych dni, zanim powie, co jest zwykłe dla gry. (3.5.2) |
| `players_sure` | 3 | Liczba graczy – Liczy się dopiero, gdy po … godzinach nadal tak jest [0–72]. O czwartej nad ranem każda gra jest cicha. 0 = liczy się pierwsze spojrzenie. (3.5.2) |
| `players_played` | wył. | Liczba graczy – Tylko gry z moimi godzinami (3.5.2) |
| `players_apps` / `players_tools` / `players_demos` | wył. / wył. / wył. | Liczba graczy – Także programy / Także narzędzia / Także dema (4.0.6) |
| `players_family` | wł. | Liczba graczy – Licz gry pożyczone z rodziny Steam (3.5.2) |
| `players_skip` | `[]` | Liczba graczy – Pomijaj te gry. AppID oddzielone przecinkami. Nie liczą się ani na liście, ani w sumach. (3.5.2) |
| `players_batch` | 200 | Liczba graczy – Gier na jedno sprawdzenie [20–2000]. Automatyczne sprawdzenie pyta o tyle gier, następne idą 15 minut później. Przycisk pyta o wszystkie. (3.5.2) |
| `players_pause` | 1.5 | Liczba graczy – Przerwa między zapytaniami, sekundy [0.5–30] (3.5.2) |
| `players_keep` | 60 | Liczba graczy – Przechowuj liczby dzienne przez … dni [7–365] (3.5.2) |
| `players_desktop` | wł. | Liczba graczy – Wiadomość na tym komputerze (3.5.2) |
| `players_phone` | wł. | Liczba graczy – Wiadomość na telefonie (3.5.2) |
| `cl_on` | wł. | Zapisy gier w Steam Cloud – Aktualizuj listę. Wymaga logowania webowego z darmowych pakietów i za każdym razem jednego pytania do Steam. (3.5.3) |
| `cl_days` | 3 | Zapisy gier w Steam Cloud – Sprawdzaj co … dni [1–90] (3.5.3) |
| `cl_copy` | wył. | Zapisy gier w Steam Cloud – Samo kopiuj nowe i zmienione pliki. Za pierwszym razem może to potrwać: każda gra to jedno pytanie, każdy plik to jedno pobranie. (3.5.3) |
| `cl_dir` | `""` | Zapisy gier w Steam Cloud – Folder na kopie. Puste = „Steam-Cloud” w twoich dokumentach. Każda gra dostaje własny folder. (3.5.3) |
| `cl_scope` | `all` | Zapisy gier w Steam Cloud – Które gry: `all` = Wszystkie z plikami w chmurze / `only` = Tylko te z listy / `except` = Wszystkie oprócz tych z listy / `absent` = Tylko gry niezainstalowane na tym komputerze (3.5.3) |
| `cl_games` | `[]` | Zapisy gier w Steam Cloud – Lista gier (AppID). Liczby oddzielone przecinkami, na przykład 620, 440. AppID jest w adresie strony sklepu. (3.5.3) |
| `cl_hidden` | wył. | Zapisy gier w Steam Cloud – Kopiuj też pliki ukrytych gier. Ich nazwa byłaby wtedy widoczna dla wszystkich na folderze. (3.5.3) |
| `cl_keep` | 3 | Zapisy gier w Steam Cloud – Starsze wersje każdego pliku do zachowania [0–50]. Leżą w folderze „_old” danej gry. 0 = nowa wersja zastępuje starą. (3.5.3) |
| `cl_recheck` | 14 | Zapisy gier w Steam Cloud – Sprawdź każdą grę ponownie po … dniach [1–365]. Lista Steam pokazuje tylko liczbę i zaokrąglony rozmiar. Tak znajdzie się też plik, który zmienił się, ale nie urósł. (3.5.3) |
| `cl_file_mb` | 500 | Zapisy gier w Steam Cloud – Pomijaj pliki większe niż … MB [1–10000] (3.5.3) |
| `cl_free_mb` | 1000 | Zapisy gier w Steam Cloud – Zostaw co najmniej … MB wolnego na dysku (0 = nie sprawdzaj) [0–1000000] (3.5.3) |
| `cl_pause` | 1 | Zapisy gier w Steam Cloud – Przerwa między zapytaniami, sekundy [0.5–30] (3.5.3) |
| `cl_order` | `size` | Zapisy gier w Steam Cloud – Kolejność listy: `size` = Największe najpierw / `name` = Według nazwy / `files` = Najwięcej plików najpierw / `copied` = Ostatnio skopiowane najpierw (3.5.3) |
| `cl_tell` | `trouble` | Zapisy gier w Steam Cloud – Powiadomienia o skopiowanych plikach: `trouble` = Tylko gdy coś poszło nie tak / `all` = Zawsze, gdy coś skopiowano / `none` = Nigdy (3.5.3) |
| `cl_desktop` | wł. | Zapisy gier w Steam Cloud – Wiadomość na tym komputerze (3.5.3) |
| `cl_phone` | wł. | Zapisy gier w Steam Cloud – Wiadomość na telefonie (3.5.3) |
| `jot_tell` | `none` | Notatki o grach – Przypominaj: `none` = Nigdy / `start` = Gdy gra się zaczyna / `stop` = Gdy gra się kończy / `both` = Jedno i drugie. Na początku gry pojawia się jej notatka, na końcu padnie pytanie, gdzie skończyłeś. Gry utrzymywane przez ten program się nie liczą. (3.5.5) |
| `jot_scale` | `stars` | Notatki o grach – Oceny jako: `stars` = Pięć gwiazdek, także połówki / `ten` = 1 do 10 / `hundred` = 1 do 100 (3.5.5) |
| `jot_order` | `changed` | Notatki o grach – Kolejność listy: `changed` = Ostatnio zmienione najpierw / `name` = Według nazwy / `rating` = Najlepsza ocena najpierw / `hours` = Najpierw najczęściej grane (3.5.5) |
| `jot_pinned` | wył. | Notatki o grach – Przypominaj tylko o przypiętych grach (3.5.5) |
| `jot_known` | wył. | Notatki o grach – Na końcu pytaj tylko, gdy gra ma już notatkę (3.5.5) |
| `jot_after` | 10 | Notatki o grach – Pytaj dopiero po tylu minutach gry [0–600] (3.5.5) |
| `jot_again` | 60 | Notatki o grach – Tę samą notatkę pokaż ponownie najwcześniej po … minutach [0–1440] (3.5.5) |
| `jot_show` | 300 | Notatki o grach – Znaki notatki w komunikacie [20–1000] (3.5.5) |
| `jot_never` | `[]` | Notatki o grach – Nigdy nie przypominaj o tych grach (AppID oddzielone przecinkami) (3.5.5) |
| `jot_desktop` | wł. | Notatki o grach – Wiadomość na tym komputerze (3.5.5) |
| `jot_phone` | wył. | Notatki o grach – Wiadomość na telefonie. Komunikat podaje grę i informuje, że jest notatka. Tego, co napisałeś, w nim nie ma. (3.5.5) |
| `shops_on` | wył. | Gry z innych sklepów – Odczytuj listy automatycznie. Potrzebne tylko do powiadomień. Bez tego pliki są czytane po otwarciu strony. (3.5.6) |
| `shops_hours` | 24 | Gry z innych sklepów – Sprawdzaj co … godzin [1–336] (3.5.6) |
| `shops_tell` | `none` | Gry z innych sklepów – Wysyłaj powiadomienie: `none` = Nigdy / `double` = Gdy mam grę podwójnie / `wish` = Gdy mam już życzenie gdzie indziej / `both` = Jedno i drugie (3.5.6) |
| `shops_order` | `name` | Gry z innych sklepów – Kolejność listy: `name` = Według nazwy / `shop` = Według sklepu / `hours` = Najpierw najczęściej grane (3.5.6) |
| `shops_epic` | wł. | Gry z innych sklepów – Epic Games Launcher. Zna zainstalowane gry, a zwykle także resztę biblioteki Epic. (3.5.6) |
| `shops_galaxy` | wł. | Gry z innych sklepów – GOG Galaxy (3.5.6) |
| `shops_linked` | wł. | Gry z innych sklepów – Także to, co połączono z GOG Galaxy. Jeśli w Galaxy połączono Epic, Xbox, Ubisoft lub inne, ich gry też są na liście. Steam jest pomijany. (3.5.6) |
| `shops_heroic` | wł. | Gry z innych sklepów – Heroic Games Launcher. Zna Epic, GOG i Amazon, także na Linuksie i Macu. (3.5.6) |
| `shops_amazon` | wł. | Gry z innych sklepów – Amazon Games (3.5.6) |
| `shops_loose` | wł. | Gry z innych sklepów – Pomijaj edycję przy porównaniu. "Ultimate Edition" lub "GOTY" za nazwą się nie liczy. Takie trafienia mają dopisek "prawdopodobnie". Remastery pozostają osobnymi grami. (3.5.6) |
| `shops_family` | wył. | Gry z innych sklepów – Licz gry pożyczone z rodziny Steam (3.5.6) |
| `shops_wishes` | wł. | Gry z innych sklepów – Porównuj z moją listą życzeń Steam. Bierze listę życzeń w stanie z ostatniego odczytu. Steam nie jest o to pytany. (3.5.6) |
| `shops_apart` | `[]` | Gry z innych sklepów – Nigdy nie porównuj tych gier. Nazwy oddzielone przecinkami, dla gier, które przypadkiem nazywają się tak samo. Prawy przycisk na liście robi to samo. (3.5.6) |
| `shops_desktop` | wł. | Gry z innych sklepów – Wiadomość na tym komputerze (3.5.6) |
| `shops_phone` | wł. | Gry z innych sklepów – Wiadomość na telefonie (3.5.6) |
| `comp_on` | wł. | Programy do twoich gier – Uruchamiaj i zamykaj programy automatycznie. Wyłączone: nic się już nie uruchamia. To, co jest otwarte, zostanie jeszcze zamknięte po grze. (3.5.8) |
| `comp_linger` | 15 | Programy do twoich gier – Czekaj po grze (sekundy) [0–600]. Jeśli gra się zawiesi lub uruchomi ponownie w tym czasie, programy zostają otwarte. (3.5.8) |
| `comp_grace` | 10 | Programy do twoich gier – Czas na zamknięcie (sekundy) [1–120]. Potem uznaje się go za niezamknięty. Siłą tylko tam, gdzie to wybrano dla programu. (3.5.8) |
| `comp_keep` | 100 | Programy do twoich gier – Wpisy w historii (0 = brak) [0–1000] (3.5.8) |
| `comp_tell` | `trouble` | Programy do twoich gier – Wysyłaj powiadomienie: `none` = Nigdy / `trouble` = Tylko gdy coś się nie uda / `all` = Przy każdym starcie i zamknięciu (3.5.8) |
| `comp_never` | `[]` | Programy do twoich gier – Gry, które nigdy nie uruchamiają programu (AppID po przecinku) (3.5.8) |
| `comp_desktop` | wł. | Programy do twoich gier – Wiadomość na tym komputerze (3.5.8) |
| `comp_phone` | wył. | Programy do twoich gier – Wiadomość na telefonie (3.5.8) |
| `mods_on` | wł. | Mody z Warsztatu – Obserwuj moje mody. Jedno pytanie do Steam na 100 modów, bez klucza i bez logowania. (3.5.9) |
| `mods_hours` | 12 | Mody z Warsztatu – Sprawdzaj co … godz. [1–336] (3.5.9) |
| `mods_fresh` | 14 | Mody z Warsztatu – Uchodzi za niedawno zaktualizowany przez … dni [1–365] (3.5.9) |
| `mods_sure` | 6 | Mody z Warsztatu – Zgłoś zniknięcie moda dopiero po … godz. [0–72]. Do tego czasu drugie sprawdzenie musi powiedzieć to samo. Niektórzy autorzy ukrywają mod tylko na chwilę, gdy nad nim pracują. (3.5.9) |
| `mods_skip` | `[]` | Mody z Warsztatu – Pomiń mody tych gier. Liczby oddzielone przecinkami, na przykład 620, 440. AppID jest w adresie strony sklepu. (3.5.9) |
| `mods_copy` | wył. | Mody z Warsztatu – Samo kopiuj nowe i zmienione mody. Potrzeba jeszcze raz tyle miejsca, ile zajmują same mody. Lista pokazuje, ile to jest. (3.5.9) |
| `mods_dir` | `` | Mody z Warsztatu – Folder na kopie. Puste = „Steam-Workshop” w twoich dokumentach. W nim folder na każdą grę, a w nim na każdy mod. (3.5.9) |
| `mods_scope` | `all` | Mody z Warsztatu – Mody których gier kopiować: `all` = Wszystkie gry z modami / `only` = Tylko te z listy / `except` = Wszystkie oprócz tych z listy (3.5.9) |
| `mods_games` | `[]` | Mody z Warsztatu – Lista gier (AppID). Liczby oddzielone przecinkami, na przykład 620, 440. AppID jest w adresie strony sklepu. (3.5.9) |
| `mods_gone_only` | wył. | Mody z Warsztatu – Kopiuj tylko mody, które zniknęły. Oszczędza dużo miejsca, ale Steam może być szybszy i usunąć pliki, zanim program to zauważy. (3.5.9) |
| `mods_hidden` | wył. | Mody z Warsztatu – Kopiuj też mody ukrytych gier. Ich nazwa byłaby wtedy widoczna dla wszystkich na folderze. (3.5.9) |
| `mods_keep` | 1 | Mody z Warsztatu – Starsze wersje każdego moda do zachowania [0–20]. Leżą w folderze „_old” gry: droga powrotna, gdy aktualizacja zepsuje zapis. 0 = nowa wersja zastępuje starą. (3.5.9) |
| `mods_item_mb` | 5000 | Mody z Warsztatu – Pomiń mody większe niż … MB [1–200000] (3.5.9) |
| `mods_free_mb` | 5000 | Mody z Warsztatu – Zostaw co najmniej … MB wolnego na dysku (0 = nie sprawdzaj) [0–1000000] (3.5.9) |
| `mods_order` | `state` | Mody z Warsztatu – Kolejność listy: `state` = Najpierw to, co wymaga uwagi / `changed` = Ostatnio zmienione najpierw / `name` = Według nazwy / `game` = Według gry / `size` = Największe najpierw (3.5.9) |
| `mods_tell` | `none` | Mody z Warsztatu – Powiadomienia o modach: `none` = Nigdy / `gone` = Tylko gdy któryś zniknie / `update` = Tylko o aktualizacjach / `both` = O jednym i drugim (3.5.9) |
| `mods_desktop` | wł. | Mody z Warsztatu – Wiadomość na tym komputerze (3.5.9) |
| `mods_phone` | wł. | Mody z Warsztatu – Wiadomość na telefonie (3.5.9) |
| `dl_on` | wł. | Pobieranie w Steam – Miej oko na pobieranie w Steam. Czyta to, co Steam i tak zapisuje na tym PC, i prowadzi listę ukończonych pozycji. Steam nie jest o nic pytany przez internet. (3.4.6) |
| `dl_yield` | wył. | Pobieranie w Steam – Idling ustępuje miejsca pobieraniu. Tylko gdy Steam wstrzymuje pobieranie z powodu idlingu. Czas gry, osiągnięcia i karty wstrzymują się, aż wszystko się pobierze, a potem same ruszają dalej. Jeśli w Steam pozwolisz pobierać podczas gry, nie jest to potrzebne. (3.4.6) |
| `dl_power` | `wait` | Pobieranie w Steam – Pobieranie a uśpienie PC: `off` = Nie mają ze sobą nic wspólnego / `wait` = PC nie zasypia, aż wszystko się pobierze (zalecane) / `alone` = … a samo pobieranie też może go potem wyłączyć. Co stanie się na końcu, ustalasz w „Uśpienie komputera”; dopóki nic tam nie wybierzesz, PC tylko nie zasypia. Pobierania, które wstrzymałeś lub które Steam zaplanował na później, się nie liczą. (3.4.6) |
| `dl_tell` | `none` | Pobieranie w Steam – Powiadom, gdy coś się pobierze: `none` = Nigdy / `each` = Każda gra / `all` = Raz, gdy wszystko jest gotowe (3.4.6) |
| `dl_held` | wył. | Pobieranie w Steam – Powiadom, gdy Steam wstrzymuje pobieranie (3.4.6) |
| `dl_unit` | `bytes` | Pobieranie w Steam – Pokazuj prędkość w: `bytes` = MB/s / `bits` = Mbit/s (3.4.6) |
| `dl_held_after` | 10 | Pobieranie w Steam – Reaguj po … minutach wstrzymania [1–1440] (3.4.6) |
| `dl_yield_max` | 120 | Pobieranie w Steam – Ustępuj miejsca najwyżej … minut [5–1440]. Potem idling rusza dalej i ustąpi miejsca dopiero innemu pobieraniu. Jeśli mimo to nic się nie pobiera, rusza dalej po 15 minutach. (3.4.6) |
| `dl_yield_from` | 0 | Pobieranie w Steam – Ustępuj miejsca dopiero od godziny … [0–23] (3.4.6) |
| `dl_yield_to` | 0 | Pobieranie w Steam – … do godziny … [0–23]. Dwa razy ta sama godzina oznacza cały dzień. (3.4.6) |
| `dl_every` | 15 | Pobieranie w Steam – Gdy coś jest w toku: sprawdzaj co … sekund [5–600] (3.4.6) |
| `dl_calm` | 60 | Pobieranie w Steam – W innym razie: sprawdzaj co … sekund [10–3600] (3.4.6) |
| `dl_min_mb` | 0 | Pobieranie w Steam – Powiadamiaj dopiero od … MB [0–1000000] (3.4.6) |
| `dl_tools` | wył. | Pobieranie w Steam – Licz narzędzia Steam (Proton, pakiety redystrybucyjne) (3.4.6) |
| `dl_never` | `[]` | Pobieranie w Steam – Ignoruj te gry. AppID rozdzielone przecinkami. Nie są pokazywane ani zgłaszane, a idling nie ustępuje im miejsca. (3.4.6) |
| `dl_keep` | 365 | Pobieranie w Steam – Zachowaj listę przez … dni (0 = na zawsze) [0–3650] (3.4.6) |
| `dl_desktop` | wł. | Pobieranie w Steam – Wiadomość na tym komputerze (3.4.6) |
| `dl_phone` | wł. | Pobieranie w Steam – Wiadomość na telefonie (3.4.6) |
| `savegame_ludusavi`, `savegame_ludusavi_scope`, `_save` / `_config` / `_untagged` / `_other_os` / `_proton` / `_registry` / `_cloud`, `_max_files` / `_max_mb`, `_extra_roots`, `_url` | true, library, true/true/true/false/true/true/true, 20000/4096, [], "" | zapisy gier (Ludusavi, 1.3.9) |
| `savegame_nonsteam` | true | Szukaj też ich zapisów (zalecane) (2.5.5) |
| `savegame_nonsteam_shortcuts` | true | Gry dodane do Steam przez ciebie (2.5.5) |
| `savegame_nonsteam_hidden` | true | Także ukryte w Steam (2.5.5) |
| `savegame_nonsteam_unknown` | true | Pokazuj też, gdy miejsce zapisu jest nieznane (2.5.5) |
| `savegame_nonsteam_match` | folder | Znajdź w bazie (2.5.5) |
| `savegame_nonsteam_steam_places` | false | Sprawdzaj też miejsca tylko dla wersji Steam (2.5.5) |
| `savegame_nonsteam_folders` | [] | Foldery z innymi grami (rozdzielone ;) (2.5.5) |
| `savegame_own_games` | [] | Własne gry (2.5.5) |
| `savegame_registry_machine` | true | Także klucze dla wszystkich użytkowników (przywracanie wymaga uprawnień administratora) (2.5.5) |
| `savegame_registry_mode` | merge | Przy przywracaniu (2.5.5) |
| `savegame_registry_max_kb` | 10240 | Hamulec bezpieczeństwa – najwyżej KB na grę (2.5.5) |
| `save_editor_backup` / `_backup_keep` / `_full_backup`, `_confirm`, `_keep_types`, `_check_changed`, `_decompress`, `_hex_fallback`, `_max_mb`, `_sqlite_rows`, `_case` / `_regex` / `_keys` / `_values` / `_whole`, `_hex_width`, `_endian`, `_json_indent`, `_encoding`, `_registry`, `_list_all`, `_format_map` | true / 20 / false, true, true, true, true, true, 64, 5000, false/false/true/true/false, 16, little, auto, auto, true, false, "" | edytor zapisów (1.4.1) |
| `savetab_show`, `_autoscan`, `_extra`, `_backups`, `_sort`, `_double` | all, true, true, true, name, edit | 💾 Zapisy gier (1.4.7) |
| `cheats_prefer`, `_only_library`, `_confirm`, `_verify`, `_clamp`, `_check_running`, `_group_digits`, `_mod_updates`, `_own_file` | true, false, true, true, true, true, true, true, "" | Zapisy gry zwykłym językiem, menu kodów i mody (1.5.7) |
| `collections_rules` / `collections_prefix` | `tag`, `playtime` / `SIA · ` | porządkowanie kolekcji |
| `collections_auto_rules` | [] | własne reguły automatyczne dla kolekcji (1.5.3) |
| `collections_min_size` | 2 | najmniejsza kolekcja reguł wbudowanych (1.5.3) |
| `store_search_facts_limit` | 200 | gry sprawdzane jednym kliknięciem „Wczytaj czasy ukończenia i ProtonDB” w wyszukiwarce sklepu (1.9.0) |
| `proton_cache_days` | 30 | dni do ponownego zapytania ProtonDB o grę (1.9.0) |
| `proton_pause_ms` | 300 | przerwa między dwoma pytaniami do ProtonDB w milisekundach (1.9.0) |
| `bundles_auto` | wł. | Aktualizuj automatycznie, gdy lista jest za stara (2.1.1) |
| `bundles_cache_hours` | 24 | Za stara po (godzinach) (2.1.1) |
| `bundles_full_days` | 14 | Przejdź wszystkie numery od nowa po (dniach) (2.1.1) |
| `bundles_pause_ms` | 500 | Przerwa między pytaniami (ms) (2.1.1) |
| `bundles_limit` | 5000 | Maksymalnie wierszy (0 = wszystkie, zalecane 5000) (2.1.1) |
| `bundles_double` | store | Dwuklik (2.1.1) |
| `cart_max_items` | 50 | Najwięcej na jedno kliknięcie (2.1.1) |
| `cart_batch` | 10 | Wysyłane razem (2.1.1) |
| `cart_pause_ms` | 1000 | Przerwa między porcjami (ms) (2.1.1) |
| `cart_confirm` | wł. | Najpierw pokaż listę z dzisiejszymi cenami (2.1.1) |
| `cart_warn_total` | 50 | Zapytaj jeszcze raz powyżej (€, 0 = nigdy) (2.1.1) |
| `cart_unmark` | wł. | Potem usuń zaznaczenia (2.1.1) |
| `cart_open` | browser | Potem (2.1.1) |
| `pkgs_on` | off | Zapisuj cały katalog pakietów w pamięci podręcznej (2.1.9) |
| `pkgs_scope` | hidden | Zakres (2.1.9) |
| `pkgs_stream` | wł. | Odświeżaj zmienione pakiety z listy zmian Steam (2.1.9) |
| `pkgs_minutes` | 5 | Zaglądaj na listę zmian co (minut) (2.1.9) |
| `pkgs_full_days` | 30 | Przejdź wszystko od nowa po (dniach) (2.1.9) |
| `pkgs_recent` | 100000 | Najnowsze numery pakietów w krótkim przebiegu (2.1.9) |
| `pkgs_pause_ms` | 500 | Przerwa między pytaniami (ms) (2.1.9) |
| `pkgs_single` | off | Pokazuj w wyszukiwarce pakietów także pakiety z jedną grą (2.1.9) |
| `mkt_on` | off | Przechowuj cały rynek Steam w pamięci podręcznej (2.3.8) |
| `mkt_scope` | all | Co wczytać (2.3.8) |
| `mkt_auto` | on | Aktualizuj automatycznie (2.3.8) |
| `mkt_days` | 7 | Aktualizuj co (dni) (2.3.8) |
| `mkt_pause` | 5 | Przerwa między pytaniami (sekundy) (2.3.8) |
| `mkt_rest_minutes` | 5 | Przerwa po „zbyt wielu żądaniach” (minuty, za każdym razem podwójna) (2.3.8) |
| `mkt_only` | "" | Tylko te gry (AppID) (2.3.8) |
| `mkt_skip` | "" | Pomiń te gry (AppID) (2.3.8) |
| `mkt_points` | 60 | Wcześniejsze ceny na przedmiot (2.3.8) |
| `mkt_results` | 1000 | Najwięcej pokazywanych trafień (2.3.8) |
| `mkt_convert` | on | Przeliczaj ceny na moją walutę (2.3.8) |
| `mh_on` | off | Wczytuj historię cen wszystkich przedmiotów (2.4.4) |
| `mh_scope` | all | Co wczytać (2.4.4) |
| `mh_own_first` | on | Moje przedmioty przed całą resztą (2.4.4) |
| `mh_order` | offers | Co najpierw (2.4.4) |
| `mh_days` | 0 | Ponowne pytanie Steam o historię (2.4.4) |
| `mh_keep_days` | 0 | Ile historii zachować (2.4.4) |
| `mh_min_offers` | 0 | Tylko przedmioty z co najmniej tyloma ofertami (2.4.4) |
| `mh_min_price` | 0.0 | Tylko przedmioty od tej ceny (dolary USA) (2.4.4) |
| `mh_only` | "" | Tylko te gry (AppID) (2.4.4) |
| `mh_skip` | "" | Pomiń te gry (AppID) (2.4.4) |
| `mh_pause` | 8 | Przerwa między pytaniami (sekundy) (2.4.4) |
| `mh_adapt` | on | Samoczynnie zwalniaj po „zbyt wielu żądaniach” (2.4.4) |
| `mh_rest_minutes` | 5 | Przerwa po „zbyt wielu żądaniach” (minuty, za każdym razem podwójna) (2.4.4) |
| `mh_cap_gb` | 10 | Największy rozmiar tego pliku (GB) (2.4.4) |
| `mh_min_free_gb` | 5 | Zawsze zostaw wolne na dysku (GB) (2.4.4) |
| `swap_need` | missing | Wymiana kart – Dostajesz (2.6.5) |
| `swap_fair` | missing | Wymiana kart – Druga osoba dostaje (2.6.5) |
| `swap_keep` | 1 | Wymiana kart – Ile sztuk każdej karty zatrzymujesz (2.6.5) |
| `swap_max` | 20 | Wymiana kart – Najwyżej tyle wymian w ofercie (0 = wszystkie) (2.6.5) |
| `swap_foil` | on | Wymiana kart – Wymieniaj też karty foliowane (tylko foliowana za foliowaną) (2.6.5) |
| `swap_skip_full` | on | Wymiana kart – Pomijaj odznaki, które mają już najwyższy poziom (2.6.5) |
| `swap_keep_theirs` | 1 | Wymiana kart – Ile sztuk każdej karty zatrzymuje druga osoba (2.6.5) |
| `swap_max_loss` | 0.0 | Wymiana kart – Twoja karta może być warta najwyżej tyle więcej (0 = bez znaczenia) (2.6.5) |
| `swap_skip_games` | – | Wymiana kart – Pomijaj te gry (AppID) (2.6.5) |
| `swap_remember_days` | 3 | Wymiana kart – Rezerwuj karty z otwartej oferty na tyle dni (0 = nie) (2.6.5) |
| `swap_most` | 50 | Wymiana kart – Najwyżej tyle osób na wyszukiwanie (0 = wszystkie) (2.6.5) |
| `swap_pause` | 8 | Wymiana kart – Przerwa między pytaniami (sekundy) (2.6.5) |
| `swap_login` | off | Wymiana kart – Czytaj z własnym logowaniem (pokazuje też ekwipunki tylko dla znajomych) (2.6.5) |
| `swap_fill` | on | Wymiana kart – Podawaj karty w linku do strony wymiany (2.6.5) |
| `swap_only` | off | Wymiana kart – Pokazuj tylko osoby z pasującymi wymianami (2.6.5) |
| `swap_hours` | 12 | Wymiana kart – Karty znajomych są aktualne przez tyle godzin (2.6.5) |
| `swap_people` | [] | Wymiana kart – Dodaj osobę (2.6.5) |
| `swap_hidden` | [] | Wymiana kart – Nigdy nie pytaj tej osoby (2.6.5) |
| `buy_goal` | `set` | Kup brakujące karty – Cel: `set` = ukończ każdy zestaw raz / `level` = do wybranego poziomu odznaki (4.0.1) |
| `buy_level` | 5 | Kup brakujące karty – Zbieraj karty do tego poziomu odznaki [1–5] (3.2.7) |
| `buy_foil` | wył. | Kup brakujące karty – Także odznaki foliowane (drogie) (3.2.7) |
| `buy_min_have` | 1 | Kup brakujące karty – Tylko zestawy z co najmniej tyloma różnymi kartami (0 = także nigdy nierozpoczęte) [0–20] (3.2.7) |
| `buy_min_share` | 0 | Kup brakujące karty – Tylko zestawy kompletne co najmniej w tylu procentach [0–100] (3.2.7) |
| `buy_min_hours` | 0 | Kup brakujące karty – Tylko gry z co najmniej tyloma godzinami [0–100000] (3.2.7) |
| `buy_max_sets` | 10 | Kup brakujące karty – Tyle zestawów naraz (0 = wszystkie) [0–500] (3.2.7) |
| `buy_order` | `fewest` | Kup brakujące karty – Które zestawy najpierw: `fewest` = najmniej brakujących kart / `cheap` = najtańsze / `played` = najpierw najdłużej grane / `name` = według nazwy (3.2.7) |
| `buy_max_card` | 0 | Kup brakujące karty – Pomijaj zestawy z kartą droższą niż (0 = bez limitu) [0–1000] (3.2.7) |
| `buy_max_set` | 0 | Kup brakujące karty – Pomijaj zestawy kosztujące łącznie więcej niż (0 = bez limitu) [0–10000] (3.2.7) |
| `buy_budget` | 0 | Kup brakujące karty – Nie przekraczaj tej kwoty za jednym razem (0 = bez limitu) [0–100000] (3.2.7) |
| `buy_skip_drops` | wył. | Kup brakujące karty – Pomijaj gry, z których wciąż wypadają darmowe karty (3.2.7) |
| `buy_skip_games` | – | Kup brakujące karty – Pomijaj te gry (AppID) (3.2.7) |
| `buy_again_days` | 1 | Kup brakujące karty – Nie proponuj zestawu otwartego w Steam ponownie przez tyle dni [0–60] (3.2.7) |
| `buy_per_page` | 15 | Kup brakujące karty – Różne karty na jednej stronie Steam [1–100] (3.2.7) |
| `buy_open` | wł. | Kup brakujące karty – Przy otwarciu strony wczytuj to, co jest za stare (3.2.7) |
| `buy_pause` | 3 | Kup brakujące karty – Przerwa między pytaniami (sekundy) [1–60] (3.2.7) |
| `buy_hours` | 6 | Kup brakujące karty – Karty i ceny uchodzą za aktualne przez tyle godzin [1–720] (3.2.7) |
| `buy_all` | wł. | Kup brakujące karty – Stopniowo wczytuj w tle ceny wszystkich pasujących zestawów (3.9.8) |
| `buy_all_pause` | 8 | Kup brakujące karty – Przerwa między pytaniami w tle (sekundy) [3–120] (3.9.8) |
| `buy_all_days` | 7 | Kup brakujące karty – Wczytuj ceny w tle ponownie po tylu dniach [1–90] (3.9.8) |
| `fc_by` | `total` | Porównaj ze znajomymi – Miejsca liczą: `total` = wszystkie godziny / `recent` = ostatnie dwa tygodnie (3.1.2) |
| `fc_view` | `friends` | Porównaj ze znajomymi – Pokaż najpierw: `friends` = Znajomi / `together` = Jeden znajomy / `games` = Gra po grze (3.1.2) |
| `fc_open` | wł. | Porównaj ze znajomymi – Przy otwarciu strony wczytuj to, co jest za stare (3.1.2) |
| `fc_free` | wł. | Porównaj ze znajomymi – Licz darmowe gry, w które grano (3.1.2) |
| `fc_private` | wł. | Porównaj ze znajomymi – Pokazuj też znajomych bez widocznych godzin (3.1.2) |
| `fc_played` | wył. | Porównaj ze znajomymi – Tylko gry, w które grały obie osoby (3.1.2) |
| `fc_min_hours` | 0 | Porównaj ze znajomymi – Gry: dopiero od tylu godzin (0 = wszystkie) [0–10000] (3.1.2) |
| `fc_skip_games` | – | Porównaj ze znajomymi – Pomijaj te gry (AppID) (3.1.2) |
| `fc_most` | 0 | Porównaj ze znajomymi – Najwyżej tylu znajomych naraz (0 = wszyscy) [0–2000] (3.1.2) |
| `fc_pause` | 1 | Porównaj ze znajomymi – Przerwa między pytaniami (sekundy) [0–60] (3.1.2) |
| `fc_hours` | 24 | Porównaj ze znajomymi – Godziny znajomych są aktualne przez tyle godzin [1–720] (3.1.2) |
| `fc_hidden` | [] | Porównaj ze znajomymi – Nigdy nie pytaj tej osoby (3.1.2) |
| `ng_kind` | `any` | Wieczór gier – Co umożliwia: `any` = Wszystkie gry wieloosobowe / `online` = Online / `coop` = Razem (kooperacja) / `versus` = Przeciwko sobie / `couch` = Na jednej kanapie / `lan` = W sieci lokalnej (3.6.7) |
| `ng_show` | `any` | Wieczór gier – Kto ją ma: `any` = Wszystko, co się da / `all` = Mają wszyscy / `share` = Wystarczy jedna kopia / `buy` = Komuś brakuje (3.6.7) |
| `ng_sort` | `played` | Wieczór gier – Kolejność: `played` = Najwięcej wspólnych godzin / `fresh` = Najpierw prawie niegrane / `liked` = Najpierw najlepiej oceniane / `name` = Według nazwy / `price` = Najpierw najtańsze (3.6.7) |
| `ng_played` | `any` | Wieczór gier – Dotychczas grane: `any` = Nowe i znane / `new` = Nowa dla wszystkich / `known` = Znają ją wszyscy (3.6.7) |
| `ng_missing` | 1 | Wieczór gier – Proponuj zakup, gdy gry brakuje najwyżej tylu osobom (0 = nigdy) [0–10] (3.6.7) |
| `ng_price` | 0 | Wieczór gier – Proponuj zakup do tej ceny na osobę (0 = obojętnie) [0–500] (3.6.7) |
| `ng_reviews` | 0 | Wieczór gier – Recenzje: co najmniej tyle procent pozytywnych (0 = obojętnie) [0–100] (3.6.7) |
| `ng_share` | wł. | Wieczór gier – Licz gry z Remote Play Together, gdzie wystarczy jedna kopia (3.6.7) |
| `ng_free` | wł. | Wieczór gier – Pokazuj darmowe gry, które ktoś musi jeszcze dodać (3.6.7) |
| `ng_most` | 2000 | Wieczór gier – Pytaj sklep najwyżej o tyle gier [100–20000] (3.6.7) |
| `ng_open` | wł. | Wieczór gier – Czytaj brakujące dane, gdy tylko grupa się zmieni (3.6.7) |
| `ng_names` | wł. | Wieczór gier – Napisz w skopiowanym tekście, komu brakuje gry (3.6.7) |
| `ng_skip` | – | Wieczór gier – Pomijaj te gry (AppID) (3.6.7) |
| `ng_hours` | 24 | Wieczór gier – Dane ze sklepu są ważne przez tyle godzin [1–168] (3.6.7) |
| `fa_by` | `unlocked` | Porównaj osiągnięcia – Miejsca liczą: `unlocked` = odblokowane osiągnięcia / `perfect` = gry na 100 % / `average` = średni postęp (3.2.6) |
| `fa_view` | `friends` | Porównaj osiągnięcia – Pokaż najpierw: `friends` = Znajomi / `together` = Jeden znajomy / `games` = Gra po grze (3.2.6) |
| `fa_show` | `all` | Porównaj osiągnięcia – U jednego znajomego pokaż: `all` = wszystkie gry / `theirs` = znajomy ma więcej / `mine` = Ty masz więcej (3.2.6) |
| `fa_open` | wł. | Porównaj osiągnięcia – Przy otwarciu strony wczytuj to, co jest za stare (3.2.6) |
| `fa_secret` | wył. | Porównaj osiągnięcia – Pokazuj opis ukrytych osiągnięć (3.2.6) |
| `fa_started` | wył. | Porównaj osiągnięcia – Tylko gry rozpoczęte przez oboje (3.2.6) |
| `fa_min_total` | 0 | Porównaj osiągnięcia – Gry: dopiero od tylu osiągnięć (0 = wszystkie) [0–5000] (3.2.6) |
| `fa_unplayed` | wył. | Porównaj osiągnięcia – Pytaj też o gry bez czasu gry (więcej zapytań do Steam) (3.2.6) |
| `fa_most` | 0 | Porównaj osiągnięcia – Najwyżej tylu znajomych naraz (0 = wszyscy) [0–2000] (3.2.6) |
| `fa_pause` | 1 | Porównaj osiągnięcia – Przerwa między pytaniami (sekundy) [0–60] (3.2.6) |
| `fa_single` | 50 | Porównaj osiągnięcia – Jeśli Steam odpowiada tylko gra po grze: najwyżej tyle gier na znajomego (0 = wcale) [0–500] (3.2.6) |
| `fa_hours` | 72 | Porównaj osiągnięcia – Osiągnięcia znajomych są aktualne przez tyle godzin [1–720] (3.2.6) |
| `boom_timer_seconds` | 120 | Tryb samozniszczenia – Licznik bezpieczeństwa (sekundy, co najmniej 120) (2.6.6) |
| `boom_what` | `idle` | Tryb samozniszczenia – Rodzaj samozniszczenia. „Naprawdę” oznacza: Steam uruchamia grę, jakbyś kliknął Graj. Programy, narzędzia, gry wymagające aktualizacji i wszystko, co wykluczają zabezpieczenia, nie biorą udziału. Gry z innym launcherem być może trzeba zamknąć samemu. `idle` = Cała biblioteka w idle / `real` = Wszystkie zainstalowane gry, naprawdę / `both` = Oba: zainstalowane naprawdę, reszta w idle (3.0.2) |
| `boom_phone` | off | Tryb samozniszczenia – Telefony mogą uruchamiać ten tryb. Wyłączone (zalecane): żaden telefon go nie uruchomi, nawet telefon administratora. Zatrzymanie działa zawsze. Zmienisz to tylko tutaj, na komputerze. (3.0.2) |
| `boom_real_pause` | 5.0 | Tryb samozniszczenia – Prawdziwe gry: przerwa między dwiema (sekundy) (3.0.2) |
| `boom_real_max` | 0 | Tryb samozniszczenia – Prawdziwe gry: najwyżej (0 = wszystkie) (3.0.2) |
| `boom_real_grace` | 10 | Tryb samozniszczenia – Prawdziwe gry: czas na samodzielne zamknięcie (sekundy) (3.0.2) |
| `boom_kinds` | game, free, app, tool, extra, family | Tryb samozniszczenia – Co się uruchamia (2.6.6) |
| `boom_excluded` | off | Tryb samozniszczenia – Uruchamiaj też wykluczone gry (2.6.6) |
| `boom_wave` | 10 | Tryb samozniszczenia – Gier na falę (2.6.6) |
| `boom_wave_pause` | 1.0 | Tryb samozniszczenia – Przerwa między falami (sekundy) (2.6.6) |
| `boom_minutes` | 0 | Tryb samozniszczenia – Zakończ po (minuty, 0 = aż zatrzymam) (2.6.6) |
| `boom_min_free_mb` | 0 | Tryb samozniszczenia – Hamulec awaryjny: zakończ poniżej (MB wolnej pamięci, 0 = wył.) (2.6.6) |
| `boom_low_priority` | on | Tryb samozniszczenia – Procesor najpierw dla Windowsa i dziennika (2.6.6) |
| `boom_resume` | on | Tryb samozniszczenia – Potem kontynuuj to, co działało wcześniej (2.6.6) |
| `boom_backup` | on | Tryb samozniszczenia – Zabezpiecz ustawienia i bazy danych przed startem (2.6.6) |
| `boom_beat_seconds` | 1.0 | Tryb samozniszczenia – Dziennik: zapisuj stan co (sekundy) (2.6.6) |
| `boom_keep_logs` | 10 | Tryb samozniszczenia – Ile dzienników zachować (2.6.6) |
| `mw_on` | on | Alarm cenowy – Sprawdzaj ceny obserwowanych przedmiotów (zalecane) (2.6.1) |
| `mw_minutes` | 30 | Alarm cenowy – Sprawdzaj co … minut (2.6.1) |
| `mw_desktop` | on | Alarm cenowy – Wiadomość na tym komputerze (2.6.1) |
| `mw_phone` | on | Alarm cenowy – Wiadomość na telefonie (2.6.1) |
| `mw_quiet` | off | Alarm cenowy – Cisza: w tym czasie bez alarmów (2.6.1) |
| `mw_quiet_from` | 22 | Alarm cenowy – Cisza od (godzina) (2.6.1) |
| `mw_quiet_to` | 8 | Alarm cenowy – Cisza do (godzina) (2.6.1) |
| `mw_quiet_do` | later | Alarm cenowy – Alarmy z czasu ciszy (2.6.1) |
| `mw_new_drop` | 10 | Alarm cenowy – Informuj, gdy spadnie o … % (0 = nie) (2.6.1) |
| `mw_new_rise` | 0 | Alarm cenowy – Informuj, gdy wzrośnie o … % (0 = nie) (2.6.1) |
| `mw_new_days` | 7 | Alarm cenowy – Zmiana liczy się w ciągu (2.6.1) |
| `mw_new_once` | off | Alarm cenowy – Informuj tylko raz, potem wyłącz (2.6.1) |
| `mw_source` | lowest | Alarm cenowy – Która cena się liczy (2.6.1) |
| `mw_confirm` | 1 | Alarm cenowy – Informuj dopiero po tylu sprawdzeniach z rzędu (2.6.1) |
| `mw_rearm` | 3 | Alarm cenowy – Gotowy ponownie, gdy cena cofnie się o … % (2.6.1) |
| `mw_more` | 10 | Alarm cenowy – Informuj znowu, gdy cena zmieni się o kolejne … % (0 = nie) (2.6.1) |
| `mw_repeat_hours` | 0 | Alarm cenowy – Przypominaj co … godzin, dopóki to trwa (0 = nie) (2.6.1) |
| `mw_min_sold` | 0 | Alarm cenowy – Informuj tylko, gdy w 24 godziny sprzedano co najmniej tyle sztuk (2.6.1) |
| `mw_pause` | 8 | Alarm cenowy – Przerwa między pytaniami (sekundy) (2.6.1) |
| `mw_adapt` | on | Alarm cenowy – Samoczynnie zwalniaj po „zbyt wielu żądaniach” (2.6.1) |
| `mw_rest_minutes` | 5 | Alarm cenowy – Przerwa po „zbyt wielu żądaniach” (minuty, za każdym razem podwójna) (2.6.1) |
| `mw_log_most` | 200 | Alarm cenowy – Ile wcześniejszych alarmów zachować (2.6.1) |
| `cleanup_steam_leftovers` | wł. | resztki Steam |

## Pilot w telefonie
| Klucz | Domyślnie | Znaczenie |
|---|---|---|
| `remote_enabled` | wył. | wł./wył. |
| `remote_port` | 8765 | port |
| `remote_address` (2.2.3) | – | Adres w kodzie QR; puste = pierwszy (sieć domowa) |
| `remote_tls` | wł. | szyfrowanie |
| `remote_cert_renew` / `remote_cert_every` / `remote_cert_unit` | `start` / 30 / `days` | odnawianie certyfikatu |
| `remote_relay` (2.1.6) | off | W domu i poza domem |
| `remote_relay_url` | – | Adres skrzynki |
| `remote_relay_access` / `remote_relay_key` | – | Dwa klucze skrzynki, zapisane w postaci zaszyfrowanej |
| `remote_relay_actions` | on | Steruj także poza domem (wyłączone: tylko podgląd) |
| `remote_relay_login` | on | Logowanie do Steam także poza domem |
| `remote_relay_log` | on | Pokazuj dziennik także poza domem |
| `remote_phones` (2.5.7) | – | Sparowane telefony z kluczami i uprawnieniami, zapisane w postaci zaszyfrowanej |
| `remote_new_role` | `control` | Uprawnienia nowo sparowanych telefonów (`read`, `control`) |
| `remote_relay_admin` | wł. | Telefony admina mogą zarządzać telefonami także poza domem |
| `remote_control_login` | wł. | Telefony z rolą „Sterowanie” mogą też logować się do Steam |
| `remote_control_settings` (2.9.8) | wł. | Telefony z rolą „Sterowanie” mogą zmieniać ustawienia programu. Strony o dostępie, logowaniu i innych usługach zawsze wymagają telefonu administratora. |
| `remote_sync_phones` (3.1.5) | wł. | Sparowane telefony, które mogą zmieniać ustawienia, dzielą ustawienia tego komputera |
| `remote_friends` (3.2.1) | `all` | Telefony mogą widzieć porównanie ze znajomymi: `all` = Wszystkie sparowane telefony / `control` = Tylko telefony z rolą „Sterowanie” lub „Admin” / `admin` = Tylko telefony z rolą „Admin” / `off` = Żaden telefon, tylko ten PC. Nazwy i godziny znajomych trafiają wtedy z tego PC na telefon, zawsze szyfrowanym łączem. Telefon niczego z tego nie zapisuje. |
| `remote_friend_achievements` (3.2.6) | `same` | Telefony mogą widzieć porównanie osiągnięć: `same` = Tak jak przy godzinach / `all` = Wszystkie sparowane telefony / `control` = Tylko telefony z rolą „Sterowanie” lub „Admin” / `admin` = Tylko telefony z rolą „Admin” / `off` = Żaden telefon, tylko ten PC. Nazwy znajomych i ich osiągnięcia trafiają wtedy z tego PC na telefon, zawsze szyfrowanym łączem. Steam i tak pokazuje jedno i drugie wszystkim, a telefon niczego z tego nie zapisuje. |
| `remote_night` (3.6.7) | `same` | Telefony mogą widzieć wieczór gier: `same` = Tak jak przy godzinach / `all` = Wszystkie sparowane telefony / `control` = Tylko telefony z rolą „Sterowanie” lub „Admin” / `admin` = Tylko telefony z rolą „Admin” / `off` = Żaden telefon, tylko ten PC. Imiona znajomych i ich gry trafiają wtedy z tego PC na telefon, zawsze szyfrowaną linią. Steam i tak pokazuje to każdemu, a telefon nic z tego nie zapisuje. |
| `remote_paid` (3.3.0) | `admin` | Które telefony mogą widzieć zapłacone ceny: `all` = Wszystkie sparowane telefony / `control` = Tylko telefony z rolą „Sterowanie” lub „Admin” / `admin` = Tylko telefony z rolą „Admin” / `off` = Żaden telefon, tylko ten PC. To, co kupiono i ile kosztowało, trafia wtedy z tego PC na te telefony, tylko szyfrowanym łączem. Dane płatnicze nie są czytane ani wysyłane. |
| `remote_wishes` (3.3.3) | `all` | Które telefony mogą widzieć listę życzeń: `all` = Wszystkie sparowane telefony / `control` = Tylko telefony z rolą „Sterowanie” lub „Admin” / `admin` = Tylko telefony z rolą „Admin” / `off` = Żaden telefon, tylko ten PC. Lista, ceny i twoje życzenia trafiają wtedy z tego PC na te telefony, tylko szyfrowanym łączem. Życzenie może zmienić tylko telefon, który może sterować. |
| `remote_saves` (3.3.4) | `all` | Które telefony mogą widzieć kopie zapisów gier: `all` = Wszystkie sparowane telefony / `control` = Tylko telefony z rolą „Sterowanie” lub „Admin” / `admin` = Tylko telefony z rolą „Admin” / `off` = Żaden telefon, tylko ten PC. Na te telefony trafiają tylko nazwy gier oraz data i rozmiar kopii, nigdy plik. Telefon, który może sterować, może też uruchomić kopię. |
| `remote_level` (3.3.5) | `all` | Które telefony mogą widzieć poziom Steam: `all` = Wszystkie sparowane telefony / `control` = Tylko telefony z rolą „Sterowanie” lub „Admin” / `admin` = Tylko telefony z rolą „Admin” / `off` = Żaden telefon, tylko ten PC. Na te telefony trafiają twój poziom, XP i odznaki najtańszej drogi. Telefon, który może sterować, może też kazać komputerowi ponownie zapytać Steam. |
| `remote_steam_check` (3.3.7) | `all` | Telefony mogą widzieć kontrolę Steam: `all` = Wszystkie sparowane telefony / `control` = Tylko telefony z rolą „Sterowanie” lub „Admin” / `admin` = Tylko telefony z rolą „Admin” / `off` = Żaden telefon, tylko ten PC. Strona pokazuje tylko, które odpowiedzi są zgodne z oczekiwaniami, nigdy ich treść. |
| `remote_shots` (3.3.8) | `all` | Które telefony mogą widzieć liczbę zrzutów: `all` = Wszystkie sparowane telefony / `control` = Tylko telefony z rolą „Sterowanie” lub „Admin” / `admin` = Tylko telefony z rolą „Admin” / `off` = Żaden telefon, tylko ten PC. Na te telefony trafiają tylko nazwy gier, liczby, daty i rozmiary. Telefon, który może sterować, może też zlecić skopiowanie nowych obrazów. |
| `remote_shot_pics` (3.3.8) | `off` | Które telefony mogą widzieć miniatury zrzutów: `all` = Wszystkie sparowane telefony / `control` = Tylko telefony z rolą „Sterowanie” lub „Admin” / `admin` = Tylko telefony z rolą „Admin” / `off` = Żaden telefon, tylko ten PC. Wyłączone, dopóki tego nie włączysz, bo na zrzutach mogą być czaty lub imiona. Wysyłana jest tylko mała miniatura Steam o szerokości ok. 200 pikseli, szyfrowanym połączeniem i dopiero gdy otworzysz grę w aplikacji. Telefon jej nie zapisuje. |
| `remote_room` (3.4.0) | `all` | Kto widzi dyski i zainstalowane gry: `all` = Wszystkie sparowane telefony / `control` = Tylko telefony z rolą „Sterowanie” lub „Admin” / `admin` = Tylko telefony z rolą „Admin” / `off` = Żaden telefon, tylko ten PC. Telefon dostaje krótką nazwę każdego dysku, wolne miejsce oraz dla każdej gry nazwę, rozmiar, własne godziny, ostatnią grę i wiek kopii zapisów. Żadnych folderów. Z telefonu nie da się nic odinstalować. |
| `remote_diary` (3.4.1) | `all` | Kto widzi dziennik gry: `all` = Wszystkie sparowane telefony / `control` = Tylko telefony z rolą „Sterowanie” lub „Admin” / `admin` = Tylko telefony z rolą „Admin” / `off` = Żaden telefon, tylko ten PC. Telefon dostaje informację, kiedy i jak długo grasz w którą grę, oraz prawdziwe godziny biblioteki. Z telefonu nie można niczego zmienić ani usunąć. |
| `remote_trophies` (3.4.3) | `all` | Gablota z trofeami na telefonach: `all` = Wszystkie sparowane telefony / `control` = Tylko telefony z rolą „Sterowanie” lub „Admin” / `admin` = Tylko telefony z rolą „Admin” / `off` = Żaden telefon, tylko ten PC. Telefon otrzymuje nazwy najrzadszych osiągnięć wraz z grą, punkty i sumy. Ukryte gry są pomijane. |
| `remote_pile` (3.4.4) | `all` | Kto widzi kupkę wstydu: `all` = Wszystkie sparowane telefony / `control` = Tylko telefony z rolą „Sterowanie” lub „Admin” / `admin` = Tylko telefony z rolą „Admin” / `off` = Żaden telefon, tylko ten PC. Telefon dostaje nazwy twoich gier z ich stanem, twoje własne godziny, czas przejścia i datę ostatniego prawdziwego grania. Może też ustawić stan gry. |
| `remote_gone` (3.4.7) | `all` | Gry już nie do kupienia na telefonach: `all` = Wszystkie sparowane telefony / `control` = Tylko telefony z rolą „Sterowanie” lub „Admin” / `admin` = Tylko telefony z rolą „Admin” / `off` = Żaden telefon, tylko ten PC. Telefon dostaje nazwy tych gier, datę ich zniknięcia i twoje godziny, na życzenie także gry z listy życzeń. Ukryte gry są pomijane. |
| `remote_addons` (3.4.9) | `all` | DLC do twoich gier na telefonach: `all` = Wszystkie sparowane telefony / `control` = Tylko telefony z rolą „Sterowanie” lub „Admin” / `admin` = Tylko telefony z rolą „Admin” / `off` = Żaden telefon, tylko ten PC. Telefon dostaje nazwy i ceny brakujących DLC oraz liczbę DLC, które masz w każdej grze. Ukryte gry są pomijane. |
| `remote_launch` (3.5.0) | `control` | Opcje uruchamiania na telefonach: `all` = Wszystkie sparowane telefony / `control` = Tylko telefony z rolą „Sterowanie” lub „Admin” / `admin` = Tylko telefony z rolą „Admin” / `off` = Żaden telefon, tylko ten PC. Tylko do odczytu: opcja uruchamiania może włączyć dowolny program, więc zmienia się je tylko na komputerze. Hasła i klucze są zamazane, ukryte gry pomijane. |
| `remote_players` (3.5.2) | `all` | Liczba graczy na telefonach: `all` = Wszystkie sparowane telefony / `control` = Tylko telefony z rolą „Sterowanie” lub „Admin” / `admin` = Tylko telefony z rolą „Admin” / `off` = Żaden telefon, tylko ten PC. Telefon dostaje nazwy twoich gier, liczbę grających i twoje godziny. Ukryte gry pozostają poza listą. |
| `remote_cloud` (3.5.3) | `all` | Steam Cloud na telefonach: `all` = Wszystkie sparowane telefony / `control` = Tylko telefony z rolą „Sterowanie” lub „Admin” / `admin` = Tylko telefony z rolą „Admin” / `off` = Żaden telefon, tylko ten PC. Telefony widzą gry z liczbą i rozmiarem plików, nigdy nazw ani zawartości. Kopie trafiają zawsze na komputer. Ukryte gry są pomijane. |
| `remote_jotter` (3.5.5) | `control` | Notatki o grach na telefonach: `all` = Wszystkie sparowane telefony / `control` = Tylko telefony z rolą „Sterowanie” lub „Admin” / `admin` = Tylko telefony z rolą „Admin” / `off` = Żaden telefon, tylko ten PC. Telefon dostaje wszystko, co napisałeś, twoje oceny, stany i godziny, zawsze zaszyfrowane. Nic z tego nie zachowuje. Telefony, które mogą sterować, mogą też pisać. Ukryte gry pozostają poza listą. |
| `remote_shops` (3.5.6) | `all` | Gry z innych sklepów na telefonach: `all` = Wszystkie sparowane telefony / `control` = Tylko telefony z rolą „Sterowanie” lub „Admin” / `admin` = Tylko telefony z rolą „Admin” / `off` = Żaden telefon, tylko ten PC. Telefon dostaje nazwy, sklepy, informację o instalacji, twoje godziny i zgodność ze Steam. Nigdy folderów. Ukryte gry pozostają poza listą. |
| `remote_companions` (3.5.8) | `control` | Programy do gier na telefonach: `all` = Wszystkie sparowane telefony / `control` = Tylko telefony z rolą „Sterowanie” lub „Admin” / `admin` = Tylko telefony z rolą „Admin” / `off` = Żaden telefon, tylko ten PC. Telefon widzi nazwy programów, czy są otwarte i co się ostatnio działo, nigdy pliku ani folderu. Telefony z prawem sterowania mogą program włączyć lub wyłączyć, ale nie dodać ani uruchomić. |
| `remote_mods` (3.5.9) | `all` | Mody z Warsztatu na telefonach: `all` = Wszystkie sparowane telefony / `control` = Tylko telefony z rolą „Sterowanie” lub „Admin” / `admin` = Tylko telefony z rolą „Admin” / `off` = Żaden telefon, tylko ten PC. Telefony widzą mody ze stanem i rozmiarem, nigdy folderu tego komputera. Kopie zawsze trafiają na komputer. Ukryte gry pozostają ukryte. |
| `remote_downloads` (3.4.6) | `all` | Kto widzi pobieranie w Steam: `all` = Wszystkie sparowane telefony / `control` = Tylko telefony z rolą „Sterowanie” lub „Admin” / `admin` = Tylko telefony z rolą „Admin” / `off` = Żaden telefon, tylko ten PC. Telefon otrzymuje nazwy i rozmiary tego, co Steam pobiera i pobrał, prędkość oraz informację, czy idling ustępuje miejsca. Żadnych folderów. Telefon z prawem sterowania może kazać idlingowi ustąpić miejsca lub ruszyć dalej. |
| `remote_read_log` | wł. | Telefony z rolą „Tylko podgląd” widzą dziennik |
| `remote_phone_note` | wł. | Komunikat na tym komputerze po sparowaniu telefonu |
| `remote_away_days` | 0 | Wyloguj telefony niewidziane przez tyle dni (0 = nigdy) |
| `remote_patch_show` (2.9.4) | wł. | Pokazuj datę aktualizacji zabezpieczeń telefonów z Androidem |
| `remote_patch_days` | 90 | Oznaczaj aktualizacje zabezpieczeń starsze niż tyle dni (0 = nigdy) |
| `remote_relay_pair` (2.7.2) | wł. | Paruj nowe telefony przez skrzynkę |
| `remote_invite_minutes` | 10 | Parowanie z dowolnego miejsca: minuty do wygaśnięcia kodu QR |
| `remote_invite_phones` | 1 | Parowanie z dowolnego miejsca: ile telefonów wpuszcza jeden kod QR |
| `chat_on` (2.5.8) | wł. | Komunikator między tym komputerem a telefonami |
| `chat_between` | wł. | Telefony mogą pisać do siebie |
| `chat_read_only` | wł. | Telefony tylko do podglądu mogą pisać |
| `chat_road` | wł. | Także poza domem, przez Twoją skrzynkę Cloudflare |
| `chat_receipts` | wł. | Pokazuj innym, co przeczytano |
| `chat_sound` | wł. | Dźwięk przy nowych wiadomościach |
| `chat_secret` | wył. | Zakrywaj nowe wiadomości (ściśle tajne) |
| `chat_enter` | wł. | Enter wysyła, Shift + Enter daje nowy wiersz |
| `chat_note` | `name` | Powiadomienie o nowych wiadomościach (`off`, `some`, `name`, `full`) |
| `chat_burn` | 0 | Nowe wiadomości niszczą się po przeczytaniu (`0`, `10`, `60`, `3600`, `86400`) |
| `chat_keep_days` | 0 | Usuwaj wiadomości na tym urządzeniu po (`0`, `1`, `7`, `30`, `90`, `365`) |
| `chat_days` | 14 | Niedostarczone wiadomości czekają (`1`, `7`, `14`, `30`) |
| `chat_key_days` | 7 | Nowy klucz do listów po (`1`, `7`, `30`) |
| `chat_sync_what` (2.9.5) | `note, receipts, secret, burn, keep, keys, groups` | Te same ustawienia na wszystkich urządzeniach: Wspólne z komunikatora (`note` = Powiadomienie o nowych wiadomościach, `receipts` = Pokazuj innym, co przeczytano, `secret` = Zakrywaj nowe wiadomości (ściśle tajne), `burn` = Nowe wiadomości niszczą się po przeczytaniu, `keep` = Usuwaj wiadomości na tym urządzeniu po, `keys` = Nowy klucz do listów po, `groups` = Zmiana grup z każdego urządzenia) |
| `chat_sync_more` (2.9.7) | `news_others, news_tests, net_ask, update_told, update_back` | Te same ustawienia na wszystkich urządzeniach: Wspólne z pozostałych ustawień (`news_others` = `update_log_others`, `news_tests` = `update_log_tests`, `net_ask` = `net_public_ip`, `update_told` = `update_tell_after`, `update_back` = `update_back_updates`) |
| `ping_keep` (2.3.3) | on | Zapisuj historię pingów |
| `ping_keep_days` | 365 | Przechowuj pingi (dni). 0 = na zawsze. Przechowywanych jest najwyżej 4000 najnowszych pomiarów. |
| `nb_way` (2.9.6) | `calm` | Kiedy ma przyjść powiadomienie? `calm` = Zbiorczo, gdy nic nowego już nie dochodzi (zalecane), `every` = Zbiorczo, w stałych odstępach, `daily` = Zbiorczo, raz dziennie, `each` = Od razu, każde osobno (dużo powiadomień) |
| `nb_kinds` | `free, game` | Co jest łączone: `free` = Dodano nowe darmowe pakiety, `game` = Gra osiągnęła cel, `other` = Wszystko inne (wydarzenia Steam, ceny, awaria internetu…) |
| `nb_quiet_minutes` / `nb_max_minutes` | 5 / 60 | Nic nowego od (minut) / Ale czekaj najwyżej (minut) |
| `nb_every_minutes` / `nb_hour` | 60 / 18 | Odstęp (minuty) / O której godzinie (0–23) |
| `nb_names` | 5 | Ile pakietów lub gier wymienić z nazwy (0 = tylko liczba) |
| `nb_ver_way` (4.0.2) | `pace` | Nowe wersje tego programu: `pace` = Pierwsza od razu, następne razem (zalecane), `daily` = Zbiorczo, raz dziennie, `each` = Od razu, każde osobno (dużo powiadomień) |
| `nb_ver_hours` / `nb_ver_hour` | 6 / 18 | Następne powiadomienie najwcześniej po (godziny) / O której godzinie (0–23) |
| `push_enabled` (1.8.8) | wył. | Wysyłaj wiadomości na telefon |
| `push_tell` | `game, finished, stopped, standby, free, notice, offline` | Co zgłaszać: `game` = Gra osiągnęła cel, `finished` = Wszystko gotowe, `stopped` = Zatrzymano, choć coś zostało, `standby` = Czeka na nowe gry, `free` = Dodano nowe darmowe pakiety, `notice` = Wydarzenia Steam (wyprzedaże, naklejki, terminy), `offline` = Alarm: komputer jest nieosiągalny, `started` = Coś uruchomiono |
| `push_topic` | – | Prywatny kanał (trzymaj w tajemnicy jak hasło) |
| `push_server` / `push_token` | `https://ntfy.sh` / – | Serwer ntfy / Token dostępu (opcjonalnie) |
| `push_offline_minutes` / `push_offline_running` | 30 / wł. | Alarm offline po (minutach) / Alarm offline tylko, gdy coś działa |
| `push_names` / `push_pc_name` | wł. / wył. | Podawaj nazwy gier / Podawaj nazwę tego komputera |
| `push_collect_minutes` | 5 | Zbieraj ukończone gry przez (minuty, 0 = od razu) |
| `push_priority` | 3 | Ważność (1 = bez dźwięku, 5 = pilne) |
| `push_quiet` / `push_quiet_from` / `push_quiet_to` | wył. / 22 / 8 | Cisza nocna: przychodzą bez dźwięku / Cisza od (godzina) / Cisza do (godzina) |
| `push_alarm_loud` | wył. | Alarm offline może dzwonić także wtedy |
| `push_day_max` | 100 | Najwyżej tyle wiadomości dziennie |
| `push_click` | wł. | Dotknięcie wiadomości otwiera naszą aplikację |
| `out_discord_on` / `out_telegram_on` / `out_home_on` / `out_web_on` | wył. | Wiadomości na Discord, Telegram i inne – Wysyłaj wiadomości tutaj (2.6.0) |
| `out_discord_tell` / `out_telegram_tell` / `out_home_tell` / `out_web_tell` | `game, finished, stopped, standby, free, event, check, limit, net, morning, price, giveaway, release, news, power, paid, cards, wish, saves, level, steam, shots, room, diary, trophy, pile, download, gone, addon, players, cloud, mods, shops` | Co zgłaszać: `game` = Gra osiągnęła cel, `finished` = Wszystko gotowe, `stopped` = Zatrzymano, choć coś zostało, `standby` = Czeka na nowe gry, `free` = Dodano nowe darmowe pakiety, `event` = Wydarzenia Steam (wyprzedaże, naklejki, terminy), `check` = Czujka: pilnowanie czasu gry, `limit` = Wszystkie miejsca Steam są zajęte, `net` = Awaria internetu, `morning` = Poranny raport, `price` = Alarm cenowy, `giveaway` = Darmowe gry w innych sklepach, `release` = Kalendarz premier, `news` = Nowości o twoich grach, `power` = Uśpienie komputera, `started` = Coś uruchomiono, `paid` = Zapłacone ceny (3.3.0), `cards` = Strażnik kart (3.3.1), `wish` = Lista życzeń i alarm promocji (3.3.3), `saves` = Automatyczne kopie zapisów gier (3.3.4), `level` = Poziom Steam (3.3.5), `steam` = Kontrola Steam (3.3.7), `shots` = Automatyczne kopiowanie zrzutów ekranu (3.3.8), `room` = Zwalnianie miejsca na pełnych dyskach (3.4.0), `diary` = Dziennik gry (3.4.1), `trophy` = Gablota z trofeami (3.4.3), `pile` = Kupka wstydu (3.4.4), `download` = Pobieranie w Steam (3.4.6), `gone` = Już nie do kupienia (3.4.7), `addon` = DLC do twoich gier (3.4.9), `players` = Liczba graczy (3.5.2), `cloud` = Zapisy gier w Steam Cloud (3.5.3), `mods` = Mody z Warsztatu (3.5.9), `shops` = Gry z innych sklepów (3.5.6) |
| `out_discord_names` / `out_telegram_names` / `out_home_names` / `out_web_names` | wł. | Podawaj nazwy gier |
| `out_discord_silent` / `out_telegram_silent` / `out_home_silent` / `out_web_silent` | wył. | Zawsze przychodzą bez dźwięku |
| `out_discord_url` / `out_discord_card` | – / wł. | Discord: Adres URL webhooka (trzymaj w tajemnicy) / Jako kolorowa karta zamiast zwykłego tekstu |
| `out_telegram_token` / `out_telegram_chat` / `out_telegram_topic` | – / – / 0 | Telegram: Token twojego bota / Numer czatu lub @kanał / Temat grupy (numer, 0 = brak) |
| `out_home_way` | `panel` | Home Assistant: Przychodzi jako: `panel` = Powiadomienie w Home Assistant, `notify` = Wiadomość na urządzenie (notify), `event` = Zdarzenie dla automatyzacji, `webhook` = Webhook (bez tokenu) |
| `out_home_url` / `out_home_token` / `out_home_service` / `out_home_hook` | – | Adres Home Assistant / Długoterminowy token dostępu / Usługa, na przykład mobile_app_moj_telefon / ID webhooka (trzymaj w tajemnicy) |
| `out_web_url` / `out_web_token` | – | Własny adres (webhook): Adres (https://…) / Token dostępu (opcjonalny, wysyłany jako Bearer) |
| `out_web_form` | `json` | Format: `json` = JSON ze wszystkimi szczegółami, `slack` = Slack (także Mattermost, Rocket.Chat), `text` = Zwykły tekst |
| `out_home_alive` / `out_web_alive` | 0 | Znak życia co (minuty, 0 = brak) |
| `out_quiet` / `out_quiet_from` / `out_quiet_to` | wył. / 22 / 8 | Cisza nocna: przychodzą bez dźwięku / Cisza od (godzina) / Cisza do (godzina) |
| `out_collect_minutes` / `out_pc_name` / `out_day_max` | 5 / wył. / 200 | Zbieraj ukończone gry przez (minuty, 0 = od razu) / Podawaj nazwę tego komputera / Najwyżej tyle wiadomości dziennie |
| `phone_login` (2.0.3) | wł. | Logowanie do Steam przez telefon: Zezwalaj na logowanie przez telefon |
| `phone_login_keep` | wł. | Zapamiętaj to logowanie w postaci zaszyfrowanej i odnawiaj je samo |
| `phone_login_notify` | wł. | Powiadom telefon, gdy potrzebne jest logowanie |
| `phone_login_screen` | wł. | Pokazuj kod QR na ekranie komputera |
| `phone_login_warn` | wł. | Ostrzegaj wcześnie, gdy logowanie nie może się już samo odnowić |
| `phone_login_minutes` | 5 | Czekaj na potwierdzenie (minuty) (1–30) |
| `phone_login_name` | – | Nazwa tego komputera pokazywana przez Steam (puste = automatycznie) |
| `morning_enabled` (1.9.6) | wł. | Poranny raport: Wysyłaj raport |
| `morning_hour` / `morning_minute` | 8 / 0 | Godzina (0–23) / Minuta (0–59) |
| `morning_days` | [0,1,2,3,4,5,6] | W te dni |
| `morning_late_hours` | 6 | PC był wyłączony: wyślij jeszcze do tylu godzin później (0 = tylko punktualnie) |
| `morning_parts` | `hours, games, free, ach, errors, now, total, joke` | Co zawiera: `hours` = Rozegrane godziny, `games` = Gry z największą liczbą godzin, `free` = Nowe darmowe gry, `ach` = Nowe osiągnięcia, `errors` = Błędy, `now` = Co teraz działa, `total` = Łączny czas gry, `joke` = Puenta na koniec |
| `morning_top` | 3 | Najwięcej nazw w wierszu |
| `morning_skip_empty` | wył. | Nie wysyłaj nic, gdy nic się nie wydarzyło |
| `morning_phone` / `morning_desktop` | wł. / wył. | Wiadomość na telefon / Wiadomość na tym PC |
| `morning_push_names` | wył. | Wysyłaj także nazwy gier przez obcy serwer push (ntfy) |

## Asystenci AI (MCP)
| Klucz | Domyślnie | Znaczenie |
|---|---|---|
| `ai_enabled` | wył. | asystenci AI wł./wył. |
| `ai_control` | wył. | zezwól na sterowanie (wył. = tylko odczyt) |
| `ai_port` | 8766 | port (tylko 127.0.0.1) |
| `ai_key` | – | klucz interfejsu |
| `ai_blocked_tools` | `[]` | Czego może używać AI: Odznacz coś, a żadna aplikacja AI już tego nie zobaczy. Wszystko zaznaczone = zalecane. |
| `ai_max_page` | 200 | Najwięcej pozycji w odpowiedzi (10–1000) |
| `ai_lock_tries` | 10 | Błędne klucze do blokady (3–100) |
| `ai_lock_seconds` | 60 | Czas blokady w sekundach (10–3600) |
| `ai_plugin_link` | wył. | Rozszerzenie/wtyczka Claude samo znajduje adres i klucz (plik tylko dla twojego konta użytkownika) |

## Rozszerzenie przeglądarki (2.7.8)

Pokazuje na stronach Steam w przeglądarce, jak daleko jest tu gra: godziny, cel, osiągnięcia, działa czy nie. Jedno kliknięcie uruchamia ją lub zatrzymuje.

| Klucz | Domyślnie | Znaczenie |
|---|---|---|
| `browser_enabled` | wył. | Wpuszczaj rozszerzenie przeglądarki |
| `browser_control` | wł. | Rozszerzenie może uruchamiać i zatrzymywać gry. Wyłączone: tylko patrzy. Nigdy nie odblokuje osiągnięć, a wykluczone gry pozostają wykluczone. |
| `browser_port` | 8767 | port (tylko 127.0.0.1) |
| `browser_key` | – | klucz interfejsu |
| `browser_lock_tries` | 10 | Błędne klucze do blokady (3–100) |
| `browser_lock_seconds` | 60 | Czas blokady w sekundach (10–3600) |

## Wiersz poleceń i tryb serwera (1.5.5)
| Klucz | Domyślnie | Znaczenie |
|---|---|---|
| `cli_enabled` | wł. | To okno odpowiada na wiersz poleceń (zalecane) |
| `cli_achievements` | wł. | Polecenia mogą uruchamiać odblokowywanie osiągnięć (za każdym razem tylko z --yes) |
| `server_start` | `playtime` | Tryb serwera uruchamia `playtime` / `achievements` / `both` / `resume` / `none` |
| `server_wait_minutes` | 10 | Minuty czekania na Steam i logowanie przy starcie (0 = bez końca) |
| `server_check_seconds` | 60 | Sekundy między sprawdzeniami, czy Steam nadal działa (0 = nigdy) |
| `server_status_minutes` | 30 | Minuty między wierszami stanu w dzienniku (0 = nigdy) |
| `server_exit_when_done` | wył. | Zakończ tryb serwera, gdy nie ma już nic do zrobienia |
| `server_remote` | wł. | Tryb serwera obsługuje też pilota w telefonie (gdy jest włączony) |
| `server_ai` | wł. | Tryb serwera obsługuje też asystentów AI (gdy są włączeni) |

## Pamięci podręczne
**Wszystko w Ustawieniach → „Pamięć podręczna i katalog Steam”:** opcje ekwipunku, historii, cen rynkowych, pakietów gier, ProtonDB, czasu przejścia, odsetków osiągnięć, rodziny, rankingów, pingów i obrazów były rozrzucone po innych stronach i oknach. Teraz są tutaj, uporządkowane tematycznie; wszystkie twoje wartości pozostają bez zmian. (2.4.3)

| Klucz | Domyślnie | Znaczenie |
|---|---|---|
| `cache_storage` | `file` | `file` = `steam_cache.db`, `memory` = tylko RAM, odbudowywane po każdym starcie (1.3.1) |
| `catalog_memory` | `auto` | ile katalogu Steam leży w RAM: `full` = wszystko, `part` = tylko aktywna część, `auto` = zależnie od ilości RAM (2.0.2) |
| `catalog_memory_auto_gb` | `24` | `auto`: wszystko w RAM od tylu GB (2–1024) |
| `catalog_memory_entries` | `5000` | `part`: aplikacje, których pełne dane zostają w RAM (500–400000) |
| `cache_refresh` | `{}` | reguła odświeżania dla każdej pamięci: `auto`, `never` lub co N `minutes`/`hours`/`days` po skompletowaniu; dolna granica 60 min (katalog, sprawdzanie profilu, Free Packages) lub 15 min (1.3.1) |
| `catalog_prices` | `false` | zapisywanie aktualnej i historycznie najniższej ceny każdej płatnej aplikacji z katalogu, najwyżej raz dziennie (1.3.1) |
| `profile_scan_scope` | `catalog` | które gry obejmuje sprawdzanie profilu Steam: `library` = tylko twoja biblioteka, `catalog` = najpierw biblioteka, potem reszta katalogu Steam (zalecane); odpowiedzi są aktualne co najmniej 7 dni, niezależnie od `cache_refresh` (1.4.6) |
| `profile_page_delay` | `2.0` | sekundy między dwiema stronami sklepu przy sprawdzaniu profilu Steam, 1–60 (1.4.6) |

## Harmonogramy idlowania
| Klucz | Domyślnie | Znaczenie |
|---|---|---|
| `schedule_enabled` | `false` | harmonogramy wł./wył. (1.3.8) |
| `schedule_rules` | `[]` | do 50 reguł: `name`, `enabled`, `action` (`allow`/`block`), `days` (0 = poniedziałek), `start`/`end` (`HH:MM`, koniec przed początkiem = przez północ, równe = cały dzień), `modes` (`playtime`, `achievements`, `cards`, `free`), `date_from`/`date_until` (`RRRR-MM-DD[ HH:MM]`), `max_parallel` (0 = bez zmian) |
| `schedule_modes` | `{}` | na funkcję: `outside` (`pause`, `stop`, `ignore`) i `auto_start` |
| `schedule_log` | `true` | zapisuj każdą zmianę w dzienniku |
| `schedule_apply_parallel` | `true` | reguły mogą zmniejszyć liczbę gier naraz |

## Dziennik
| Klucz | Domyślnie | Znaczenie |
|---|---|---|
| `debug_log_level` | `important` | `off` / `important` / `all` |
| `log_rotate_mb` | 10 | dziel dziennik przy tym rozmiarze, 0 = nigdy |
| `log_keep_files` | 3 | zachowane stare części, 0 = wszystkie |

## Edytor statystyk i osiągnięć (1.3.7)
| Klucz | Domyślnie | Znaczenie |
|---|---|---|
| `stats_editor_enabled` | `true` | oferuj edytor statystyk (prawy klik → *Edytuj statystyki*) |
| `stats_confirm` | `always` | pytaj przed zapisem: `always` / `warnings` / `never` |
| `stats_respect_limits` | `true` | przestrzegaj min./maks. gry |
| `stats_respect_increment_only` | `true` | przestrzegaj „może tylko rosnąć” (`false` = tylko ostrzeż) |
| `stats_respect_max_change` | `true` | ostrzegaj przed skokami większymi, niż gra pozwala na zapis |
| `stats_edit_protected` | `false` | zmieniaj mimo to chronione statystyki |
| `stats_show_protected` / `stats_show_avgrate` | `true` / `true` | pokazuj chronione statystyki / średnie |
| `stats_warn_percent` / `stats_warn_absolute` | 1000 / 1000000 | ostrzegaj od zmiany o tyle procent / o tę wartość, 0 = nigdy |
| `stats_backup` / `stats_backup_keep` | `true` / 20 | kopia przed zapisem / kopie trzymane na grę, 0 = wszystkie |
| `stats_reset_enabled` / `stats_reset_achievements_too` | `false` / `false` | pokaż *Zresetuj wszystko* / resetuj też osiągnięcia |
| `stats_save_wait_seconds` | 5 | sekundy oczekiwania, aż Steam zapisze |
| `stats_float_decimals` | 2 | wyświetlane miejsca po przecinku |
| `achv_confirm` / `achv_fetch_percent` | `true` / `true` | pytaj przed odblokowaniem/zablokowaniem / wczytuj globalne procenty |
| `achv_default_filter` | `all` | filtr przy otwarciu: `all` / `unlocked` / `locked` / `reachable` / `closed` |
| `achv_allow_protected` | `false` | zmieniaj mimo to chronione osiągnięcia |
| `achv_allow_closed` | `false` | Próbuj też osiągnięć z brakujących DLC i zarchiwizowanych (2.5.9) |
