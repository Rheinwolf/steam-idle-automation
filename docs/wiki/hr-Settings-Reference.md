# Pregled postavki

Sve postavke spremaju se u `config.json` u mapi s podacima. Naziv u `code` ključ je u datoteci.

Na širokom zaslonu stranica Postavke prikazuje svoje skupine u najviše tri stupca: Python od oko 2100 px širine prozora (dva od 1300 px). Uži prozori zadržavaju jedan stupac.

## Općenito
| Ključ | Zadano | Značenje |
|---|---|---|
| `api_key` | prazno | Steam Web API ključ (po želji, 32 znaka) |
| `steam_id` | automatski | tvoj SteamID64 od 17 znamenki |
| `language` | automatski | jezik programa: prazno = jezik sustava (inače engleski) ili jedno od `en` `de` `fr` `es` `it` `pt-BR` `nl` `pl` `ru` `uk` `tr` `ja` `zh-CN` `zh-TW` `ko` `ar` `hi` `id` `vi` `th` `bn` `ur` `es-419` `pt-PT` `ms` `cs` `hu` `ro` `sv` `el` `bg` `da` `fi` `nb` `hr` `sk` `lt` `sl` `lv` `et` `ga`; vrijedi nakon ponovnog pokretanja (1.4.0) |
| `language_autofetch` | uključeno | Automatski dohvaćaj jezike koji nedostaju. Odabrani jezik, jezik koji je nakon ažuriranja zastario i jezik telefona koji pita. Bez ovoga samo kad ti to kažeš. (3.6.0) |
| `setup_show` | `first` | Prikaži pomoćnika za postavljanje: `first` (Samo prvi put), `always` (Pri svakom pokretanju), `never` (Nikad). Prolazi kroz najvažnije postavke korak po korak. Nakon pokretanja s računalom ili ažuriranja nikad se ne otvara sam. (2.9.1) |
| `steam_path` | automatski | Mapa Steama |
| `steam_library` | `steamclient` | `steamclient` = Steamov vlastiti `steamclient64.dll` (preporučeno); `game` = traženje grešaka: `steam_api64.dll` neke igre, inače Steamov vlastiti. Staro `auto` postaje `steamclient` |
| `check_updates` | uključeno | `update_mode` = `off`: I dalje traži nove verzije i samo mi javi |
| `update_mode` | `load` | Automatska ažuriranja: `off` = Isključeno, `load` = Samo učitaj i javi mi kad je ažuriranje spremno (preporučeno), `auto` = Instaliraj automatski, igre u radu rade dalje (1.7.7) |
| `update_check_start` / `update_check_plan` | true / `every` | Traži ažuriranja kad se program pokrene / Dok radi, traži ažuriranja: `every` = Iznova nakon nekog vremena (preporučeno), `push` = Čim verzija izađe (push) (1.7.7, 1.8.5) |
| `update_check_every` / `update_check_unit` | 6 / `hours` | Gledaj svakih (1–999) / Jedinica: `minutes` = minuta, `hours` = sati, `days` = dana, `weeks` = tjedana, `months` = mjeseci (30 dana) (1.7.7) |
| `update_push_rest_hours` / `update_push_spread_seconds` | 24 / 30 | Push: za svaki slučaj ipak gledaj svakih (sati) / Push: nakon poruke čekaj nasumično do (sekundi) (1.8.5) |
| `update_install_when` / `update_quiet_minutes` | `unused` / 5 | Dobar trenutak: `unused` = Kad neko vrijeme ne koristim program (preporučeno), `away` = Kad nitko nije za računalom (bez miša, bez tipkovnice), `no_games` = Kad ovdje ne radi nijedna igra, `start` = Samo odmah nakon pokretanja programa, `now` = Odmah, čim je učitano / Čekaj toliko bez korištenja (minuta) (1.7.7) |
| `update_hours_on` / `update_hours_from` / `update_hours_to` | false / 2 / 7 | Instaliraj samo u određene sate dana / Od (sat, 0 do 23) / Do (sat, 0 do 23) (1.7.7) |
| `update_countdown_seconds` / `update_later_hours` / `update_tell_after` | 30 / 4 / true | Najavi toliko prije (sekundi, 0 = nikako) / „Kasnije” znači: pitaj ponovno nakon (sati) / Poslije mi javi što je instalirano (1.7.7) |
| `qt_update_note` | `system` | Prikazuj obavijesti o ažuriranju: `system` = Kao obavijest Windowsa, `window` = U prozoru programa, `both` = Oboje. Ako Windows zadrži obavijest za sebe (isključeno, sesija fokusa), pojavljuje se u prozoru. (2.3.5) |
| `qt_title_update` / `qt_title_log` | true / true | Gumb za ažuriranje u naslovnoj traci / Gumb popisa promjena u naslovnoj traci (2.3.5) |
| `qt_title_click` | `now` | Klik na „Ažuriraj na v…”: `now` = Ažurira odmah, `window` = Najprije pokazuje što je novo (2.3.5) |
| `qt_update_card` | true | Mala kartica dok prozora nema zbog ažuriranja. Kaže da je ažuriranje u tijeku. Ne prikazuje se ako je prozor bio skriven ili smanjen. (2.3.5) |
| `update_min_age_hours` / `update_min_gap_hours` | 0 / 0 | Instaliraj samo verzije koje su vani najmanje (sati) / Ostavi najmanje toliko vremena između dva automatska ažuriranja (sati) (1.7.7) |
| `update_unfinished` | `previous` | Kad se najnovija verzija još izrađuje: `previous` = Uzmi najnoviju gotovu verziju (preporučeno), `wait` = Čekaj najnoviju verziju, `early` = Uzmi je čim je datoteka za ovo računalo tu (1.7.1) |
| `update_pending_minutes` | 15 | Dok se verzija izrađuje, gledaj ponovno svakih (minuta) (1.7.1) |
| `update_log_language` / `update_log_others` / `update_log_tests` | "" / false / false | Jezik popisa promjena („” = Isti kao program) / Popis promjena: prikaži i aplikaciju za telefon / Popis promjena: prikaži i retke o novim testovima (1.7.1) |
| `update_back_updates` | „stay” | Automatska ažuriranja nakon vraćanja na stariju verziju: `stay` = Isključi, ali mi i dalje javljaj o novim verzijama / `quiet` = Isključi i ne traži nove verzije / `keep` = Ostavi kako jesu (može program odmah opet povući naviše) (2.2.0) |
| `update_back_backup` / `update_back_keep` | true / 5 | Kopiraj postavke i popise prije vraćanja na stariju verziju / Čuvaj toliko tih kopija, 1–50 (2.2.0) |
| `setup_live_update` / `setup_live_wait_minutes` | true / 10 | Ručno pokrenuti Setup smije ažurirati program dok radi: igre rade dalje, program se sam ponovno pokreće. Isključeno: Setup pita i najprije zatvara program, kao i prije. Igre se tada zaustavljaju. / Najviše ovoliko čekaj Setup (minuta), 1–60 (1.7.3) |
| `autostart` | isključeno | pokretanje s računalom (po jedan unos za prijavu za svaku verziju) |
| `autostart_resume` | uključeno | nakon ponovnog pokretanja nastavi načine koji su radili |
| `autostart_minimized` | uključeno | pokreni smanjeno kad se pokreće s računalom |
| `autostart_delay` | 60 | sekunde čekanja nakon prijave prije nastavka (0–900); čeka i Steam |
| `start_order` | `staged` | `staged` = najprije prozor i pregled, ostalo jedno po jedno, `together` = sve odjednom (2.0.4) |
| `start_wait_seconds` | `3` | `staged`: sekunde čekanja nakon što je pregled tu (0–120) |
| `start_pause_seconds` | `2` | `staged`: sekunde između dvaju dijelova (0–60) |
| `start_limit_seconds` | `90` | `staged`: nastavi bez pregleda nakon toliko sekundi (10–600) |
| `start_pages` | `quiet` | Stranice iza pregleda: `quiet` = Izradi ih u mirnom trenutku nakon pokretanja (preporučeno) · `needed` = Tek kad ih otvorim (štedi memoriju) · `together` = Sve prije nego što se prozor pojavi (2.5.6) |
| `start_pages_seconds` | `1` | `quiet`: Miš mora toliko mirovati prije sljedeće stranice (sekundi) (0–30) (2.5.6) |
| `close_action` | pitaj | što radi X prozora: `ask`, `tray` (radi dalje kraj sata) ili `quit` |
| `minimize_to_tray` | isključeno | i gumb za smanjivanje skriva prozor kraj sata |
| `tray_always` | uključeno | Uvijek prikazuj ikonu pokraj sata dok program radi (1.8.7) |
| `tray_keep_shown` | uključeno | Drži ikonu uključenom u postavkama programske trake (2.7.0) |
| `remember_window` | uključeno | ponovno otvori na istom monitoru, mjestu i u istoj veličini, maksimizirano/cijeli zaslon kao zadnji put |
| `stop_all_buttons` | `both` | Gumbi u prozoru (1.9.7): `both` = Oba (preporučeno) / `stop` = Samo „Zaustavi sve” / `quit` = Samo „Zaustavi sve i zatvori” / `none` = Nijedan (i dalje u izborniku pokraj sata) |
| `stop_all_hold` | `manual` | Automatska pokretanja nakon toga: `manual` = Miruj dok nešto ne pokrenem (preporučeno) / `minutes` = Miruj određeno vrijeme / `none` = Odmah dopušteno (raspored smije opet krenuti) |
| `stop_all_hold_minutes` | 60 | Minuta mirovanja |
| `stop_all_parts` | `playtime, achievements, free, cards, tools, events, pictures, scans` | Što zaustavlja „Zaustavi sve”: `playtime` = Vrijeme igranja / `achievements` = Postignuća / `free` = Besplatni paketi / `cards` = Kolekcionarske kartice / `tools` = Tržište, ključevi i čišćenje licencija / `events` = Pomoćnik za događanja / `pictures` = Učitavanje slika trgovine / `scans` = Pretrage (katalog, besplatne, cijene, popis želja) |
| `stop_all_ask` | `never` | Pitaj prije zaustavljanja: `never` = Nikad, dovoljan je jedan klik (preporučeno) / `running` = Samo dok nešto radi / `always` = Uvijek |
| `stop_quit_ask` | `never` | Pitaj prije zaustavljanja i zatvaranja: `never` = Nikad, dovoljan je jedan klik (preporučeno) / `running` = Samo dok nešto radi / `always` = Uvijek |
| `stop_quit_wait_seconds` | 15 | Sekundi koje igre dobivaju za uredan završetak pri zatvaranju |
| `stop_quit_resume` | uključeno | Sljedeće automatsko pokretanje nastavlja ono što je radilo |
| `stop_quit_server` | uključeno | Završi i način poslužitelja koji radi u pozadini |
| `ui_window` | `qt` | Python (1.5.8 do 2.2.7): koji se prozor otvarao. Bez učinka od 2.2.8, postoji samo Qt prozor |
| `qt_design`, `qt_theme`, `qt_accent`, `qt_glow*` | `fluent`, `auto`, `#66c0f4`, `window` | Python (1.5.8): dizajn, vlastite boje i svjetlo koje trči uokolo (mjesto, stil, boje, brzina, širina …) |
| `rgb_sync` (2.0.9) | isključeno | Python: Uskladi rasvjetu računala s aplikacijom. Eksperimentalno: još nije testirano s pravim RGB uređajima. Radi li ti ili ne, javi nam u GitHub prijavi. |
| `rgb_source` | `auto` | Veza: `auto` = Automatske: OpenRGB, inače Windows, `openrgb` = Samo OpenRGB, `windows` = Samo Windows Dynamic Lighting |
| `rgb_host` / `rgb_port` | `127.0.0.1` / 6742 | Adresa OpenRGB poslužitelja / Port OpenRGB poslužitelja |
| `rgb_effect` | `app` | Efekt: `app` = Kao u prozoru, `loop`, `comet`, `pulse`, `static` |
| `rgb_colors` | `app` | Boje: `app` = Kao u prozoru, `design`, `accent`, `rainbow` |
| `rgb_spread` | `device` | Kako se svjetlo raspoređuje: `device` = Svaki uređaj pokazuje cijeli krug, `chain` = Jedno svjetlo trči kroz sve uređaje, `same` = Sve lampice u istoj boji |
| `rgb_when` | `always` | Kada računalo svijetli: `always` = Uvijek, `window` = Samo dok je ovaj prozor naprijed, `games` = Samo dok igre rade |
| `rgb_brightness` | 100 | Svjetlina (posto), 5–100 |
| `rgb_seconds` / `rgb_fps` | 0 / 30 | Sekundi po krugu (0 = kao u prozoru) / Sličica u sekundi (30 preporučeno) |
| `rgb_reverse` / `rgb_restore` | isključeno / uključeno | Trči u drugom smjeru / Poslije vrati staru rasvjetu |
| `rgb_skip` | [] | Uređaji koji sudjeluju: ✗ |
| `qt_smooth_scroll`, `qt_scroll_*`, `qt_row_height`, `qt_font_scale` | true, `row`, 30, 100 | Python (1.5.8): glatko pomicanje, zaustavljanje na cijelim recima, redaka po koraku kotačića, visina retka, veličina teksta |
| `qt_font` | `""` | Fontovi – Font teksta (3.6.1) |
| `qt_font_title` | `""` | Fontovi – Font naslova (3.6.1) |
| `qt_font_list` | `""` | Fontovi – Font popisa (3.6.1) |
| `qt_font_mono` | `""` | Fontovi – Font koda i brojki koje teku (3.6.1) |
| `font_folders` | `[]` | Fontovi – Vlastite mape (3.6.1) |
| `font_web` | uključeno | Fontovi – Prikaži besplatne fontove koji se mogu preuzeti (3.6.1) |
| `font_shuffle` | `false` | Fontovi – Nasumično mijenjaj font (3.6.6) |
| `font_shuffle_every` | `1` | Fontovi – Mijenjaj svakih (3.6.6) |
| `font_shuffle_unit` | `"days"` | Fontovi – Jedinica (3.6.6) |
| `font_shuffle_from` | `"program"` | Fontovi – Iz kojih fontova (3.6.6) |
| `font_shuffle_parts` | `"one"` | Fontovi – Što se mijenja (3.6.6) |
| `font_shuffle_kinds` | `sans, serif, display, hand, mono, other` | Fontovi – Koje vrste (3.6.6) |
| `font_shuffle_start` | `false` | Fontovi – I pri svakom pokretanju programa (3.6.6) |
| `font_shuffle_fair` | `true` | Fontovi – Nijedan dvaput prije nego što svi dođu na red (3.6.6) |
| `font_shuffle_tell` | `true` | Fontovi – Kratko reci koji je font sada (3.6.6) |
| `font_favourites` | `[]` | Fontovi – Omiljeni (3.6.6) |
| `font_sample` | `""` | Fontovi – Tvoj probni tekst (3.6.6) |
| `font_sample_size` | `22` | Fontovi – Tvoj probni tekst (px) (3.6.6) |
| `font_sample_list` | `false` | Fontovi – I na popisu (3.6.6) |
| `qt_list_zoom`, `qt_ui_zoom`, `qt_nav_open` | 115, 100, true | Python (1.7.9): povećanje popisa i cijelog prozora u postocima, izbornik s nazivima |
| `qt_zoom_snap` | `true` | Koraci zuma staju na cijelim redcima (preporučeno) (3.0.5) |
| `qt_zoom_rows` | `1` | Redaka više ili manje po koraku zuma (1 preporučeno), 1–5 (3.0.5) |
| `review_top` | 8 | Godišnji pregled: Igre na rasporedu službe (3–12) (Python, 1.9.8) |
| `review_ach_runs` | uključeno | Godišnji pregled: Računaj prolaze koji samo otključavaju postignuća (Python, 1.9.8) |
| `review_names` | uključeno | Godišnji pregled: Prikaži nazive igara (i na spremljenim slikama) (Python, 1.9.8) |
| `review_humor` | uključeno | Godišnji pregled: Radna preporuka s namigom (Python, 1.9.8) |
| `review_animate` | uključeno | Godišnji pregled: Stranice i pečat se pomiču (Python, 1.9.8) |
| `review_remind` | uključeno | Godišnji pregled: Upozori na njega oko Nove godine (Python, 1.9.8) |
| `review_steam` | uključeno | Godišnji pregled: Stranica s brojevima iz Steam Replaya. Pita Steam za tvoj Replay kad otvoriš godišnji pregled. Ništa se od toga ne sprema. (2.6.8) |
| `review_steam_compare` | uključeno | Godišnji pregled: Uz njih prikaži vlastite brojeve aplikacije (2.6.8) |
| `review_steam_months` | uključeno | Godišnji pregled: Sati po mjesecu, prema Steamu (2.6.8) |
| `review_steam_top` | 5 | Godišnji pregled: Najigranije igre, prema Steamu (0–10) (2.6.8) |
| `review_steam_open` | `browser` | Godišnji pregled: Otvori Steamovu vlastitu stranicu: `browser` = u pregledniku, `steam` = u Steamu (2.6.8) |
| `qt_scroll_style` / `qt_row_cache` | `direct` / uključeno | Python: Osjećaj klizanja: `direct` = Kreće odmah, završava nježno (preporučeno), `soft` = Kreće i završava nježno / Drži nacrtane retke spremnima (glađe pomicanje, preporučeno) (1.7.2) |
| `row_numbers` | uključeno | Python: Numeriraj retke popisa igara (samo orijentir pri pomicanju, ništa ne sortira) (1.7.6) |
| `test_appid` | 480 | igra za gumb za test |
| `account_confirm` / `account_show_login` / `account_allow_unsaved` | uključeno / isključeno / isključeno | Pitaj prije promjene / Prikaži korisnička imena / Dopusti i račune bez zapamćene prijave (Steam tada traži lozinku) |
| `account_after` | `none` (`same`, `last`) | Steam računi – Nakon promjene: `none` = Ne pokreći ništa, `same` = Nastavi s onim što je radilo prije, `last` = Pokreni ono što je zadnje radilo na tom računu |
| `account_parts` | `lists, free, targets, library` | Zasebno za svaki račun: `lists` = Gotove igre, `free` = Povijest besplatnih paketa, `targets` = Postavke vremena igranja i postignuća, `library` = Izuzeci i filtri biblioteke |
| `account_start_steam` / `account_silent` / `account_go_online` | uključeno / uključeno / uključeno | Nakon toga ponovno pokreni Steam / Pokreni Steam minimiziran / Isključi izvanmrežni način Steama za taj račun |
| `account_force_close` / `account_shutdown_seconds` / `account_login_seconds` / `account_backup_keep` | isključeno / 60 / 120 / 10 | Prisilno završi Steam ako se ne zatvori (spremanja u oblaku mogu ostati nepotpuna) / Koliko sekundi čekati da se Steam zatvori / Koliko sekundi čekati na prijavu / Koliko sigurnosnih kopija zadržati (0 = sve) |
| `shots_show` | `all` | Snimke zaslona: `all` = Sve slike, `local` = Samo one koje nisu prenesene, `uploaded` = Samo prenesene, `unlisted` = Samo one kojih nema na Steamovu popisu |
| `shots_sort` | `newest` | Snimke zaslona – Redoslijed: `newest` = Najnovije prvo, `oldest` = Najstarije prvo, `largest` = Najveće prvo, `smallest` = Najmanje prvo |
| `shots_double` / `workshop_double` | `open` / `web` | Dvostruki klik: `open` = Otvoreno, `folder` = Otvori mapu, `steam` = Steamov upravitelj snimki zaslona / `web` = Stranica Radionice, `steam` = Otvori u Steamu, `folder` = Otvori mapu |
| `shots_thumb_size` / `shots_autoscan` / `shots_all_accounts` | `160` / uključeno / isključeno | Širina pretpregleda u pikselima / Čitaj kad se stranica otvori / Prikaži sve Steam račune na ovom računalu |
| `shots_export_kind` / `shots_export_readable` / `shots_export_folders` | `zip` / uključeno / uključeno | Izvezi: `zip` = Jedna ZIP datoteka, `folder` = Mapa / Imenuj datoteke po igri i datumu / Jedna mapa po igri |
| `shots_add_date` / `shots_add_quality` / `shots_add_max_side` | `file` / `90` / `0` | Dodavanje slika: `file` = Koristi datum datoteke, `now` = Koristi današnji datum / Kvaliteta JPG-a u postocima / Dulja stranica u pikselima (0 = koliko Steam dopušta) |
| `shots_backup_dir` / `shots_backup_keep` | "" / `20` | Mapa sigurnosnih kopija / Koliko sigurnosnih kopija zadržati (0 = sve) |
| `workshop_show` / `workshop_titles` | `all` / uključeno | Radionica: `all` = Svi predmeti, `outdated` = Samo ono što čeka ažuriranje, `problems` = Samo s problemom, `orphan` = Samo igre koje nisu instalirane / Pitaj Steam za nazive i najnovije verzije |
| `event_mode` | `remind` (`off`, `auto`) | Steam događanja – Što aplikacija smije: `off` = Ništa, `remind` = Samo me podsjeti (ništa ne mijenja na Steamu), `auto` = Samostalno prolazi red i uzima besplatne predmete |
| `event_queue_type` | `new` (`soon`, `releases`) | Steam događanja – Koji red: `new` = Novo za tebe, `soon` = Uskoro, `releases` = Sva nova izdanja |
| `event_queue` / `event_queue_always` / `event_sticker` / `event_desktop` / `event_phone` | uključeno / isključeno / uključeno / uključeno / uključeno | Steam događanja – Prođi red za otkrivanje kad rasprodaja nešto daje za to / I bez rasprodaje (ne donosi ništa) / Uzmi besplatnu naljepnicu dana ako je rasprodaja ima / Poruka na ovom računalu / Poruka na telefon |
| `event_check_hours` / `event_start_hour` / `event_queues_max` / `event_item_seconds` / `event_days_before` / `event_last_days` | 6 / 0 / 3 / 5 / 1 / 2 | Steam događanja – Sati između dviju provjera [1–48] / Ne prije ovog sata u danu (0–23) [0–23] / Najviše redova na dan [1–10] / Stanka po igri u sekundama [1–60] / Najavi ovoliko dana unaprijed (0 = tek na početku) [0–14] / Upozori ovoliko dana prije kraja (0 = nikad) [0–14] |
| `event_notify` | `sale, open, ending, awards, nextfest` | Steam događanja – Javi mi za: `sale` = Početak velike rasprodaje, `open` = Predmeti koji su danas još otvoreni, `ending` = Kraj rasprodaje s otvorenim predmetima, `awards` = Steam Awards, `nextfest` = Next Fest s besplatnim demoverzijama, `fest` = Tematski festivali |
| `gw_on` / `gw_on_time` / `gw_upcoming` / `gw_desktop` / `gw_phone` | uključeno / uključeno / uključeno / uključeno / uključeno | Besplatne igre u drugim trgovinama – Traži besplatne igre u drugim trgovinama / Pogledaj ponovno ubrzo nakon početka najavljene igre / Prikaži i najavljene igre / Poruka na ovom računalu / Poruka na telefon |
| `gw_stores` | `epic, gog, prime` | Besplatne igre u drugim trgovinama – Trgovine: `epic` = Epic Games, `gog` = GOG, `prime` = Prime Gaming |
| `gw_tell` | `new` | Besplatne igre u drugim trgovinama – Javi mi za: `new` = nove besplatne igre, `ending` = ponude koje uskoro završavaju, `next` = najavljene igre |
| `gw_hours` / `gw_end_hours` | 6 / 6 | Besplatne igre u drugim trgovinama – Provjeravaj svakih (sati) [1–168] / „Uskoro završava” od (sati prije kraja) [1–72] |
| `gw_prime_days` | 34 | Besplatne igre u drugim trgovinama – Drži Prime igre na popisu (dana) [7–120]. Amazon navodi samo dan početka, nikad kraj. Nakon toliko dana igra odlazi s popisa; možda je i dalje dostupna. |
| `gw_extras` / `gw_hide_done` | isključeno / isključeno | Besplatne igre u drugim trgovinama – Prikaži i besplatne dodatke (DLC) / Sakrij igre koje već imam |
| `gw_country` | – | Besplatne igre u drugim trgovinama – Zemlja trgovine. Dva slova, određuju valutu (DE = euro). |
| `cal_on` / `cal_on_time` / `cal_desktop` / `cal_phone` | uključeno / uključeno / uključeno / uključeno | Kalendar izlazaka – Prati datume izlaska s popisa želja / Pogledaj ponovno nedugo nakon planiranog sata izlaska / Poruka na ovom računalu / Poruka na telefon |
| `cal_tell` | `soon, out, moved, dated` | Kalendar izlazaka – Javi mi za: `soon` = Uskoro izlazi, `out` = Izašlo je, `moved` = Datum je pomaknut, `dated` = Datum je objavljen |
| `cal_days_before` / `cal_days_first` / `cal_from_hour` | 1 / 0 / 9 | Kalendar izlazaka – Podsjeti me toliko dana prije [1–60] / Dodatni podsjetnik, dana prije (0 = nijedan) [0–180] / Podsjetnici ne prije (sat) [0–23] |
| `cal_extras` / `cal_early` / `cal_rough` / `cal_undated` | uključeno / uključeno / uključeno / uključeno | Kalendar izlazaka – I DLC-ovi, glazba i softver / I izlasci u ranom pristupu / I igre samo s mjesecom, tromjesečjem ili godinom / I igre bez ikakva datuma |
| `cal_hours` / `cal_past_days` | 12 / 30 | Kalendar izlazaka – Provjeravaj svakih (sati) [1–168] / Zadrži izašle igre na popisu (dana) [0–365] |
| `cal_view` | `month` | Kalendar izlazaka – Kalendar se otvara kao: `month` = Mjesec, `list` = Popis |
| `cal_week` | `auto` | Kalendar izlazaka – Tjedan počinje: `auto` = Kao u sustavu, `monday` = Ponedjeljak, `sunday` = Nedjelja |
| `gn_on` | uključeno | Novosti o tvojim igrama – Skupljaj novosti o mojim igrama (3.2.4) |
| `gn_games` | `all` | Novosti o tvojim igrama – Gledaj: `all` = sve igre iz biblioteke / `played` = igre koje su se igrale / `recent` = igre iz zadnja dva tjedna (3.2.4) |
| `gn_notify` | `star` | Novosti o tvojim igrama – Javi mi novosti o: `off` = nijednoj igri / `star` = igrama sa zvjezdicom / `recent` = igrama iz zadnja dva tjedna i sa zvjezdicom / `played` = svim igrama koje su se igrale / `all` = sve igre (3.2.4) |
| `gn_tell` | `patch, news` | Novosti o tvojim igrama – Javi mi za: `patch` = Bilješke o ažuriranju / `news` = Novosti / `press` = Mediji (3.2.4) |
| `gn_hours_recent` | 6 | Novosti o tvojim igrama – Igre sa zvjezdicom i iz zadnja dva tjedna: svakih (sati) [1–168] (3.2.4) |
| `gn_hours_played` | 24 | Novosti o tvojim igrama – Ostale igre koje su se igrale: svakih (sati) [1–720] (3.2.4) |
| `gn_hours_rest` | 168 | Novosti o tvojim igrama – Sve ostalo: svakih (sati) [6–2160] (3.2.4) |
| `gn_most_hour` | 240 | Novosti o tvojim igrama – Najviše upita Steamu na sat [10–1200] (3.2.4) |
| `gn_pause` | 2 | Novosti o tvojim igrama – Stanka između dva pitanja (sekundi) [1–60] (3.2.4) |
| `gn_each` | 5 | Novosti o tvojim igrama – Najnovijih objava po igri [1–20] (3.2.4) |
| `gn_keep_days` | 90 | Novosti o tvojim igrama – Objave napuštaju popis nakon (dana) [7–730] (3.2.4) |
| `gn_bundle` | 60 | Novosti o tvojim igrama – Skupljaj novosti za jednu poruku (minuta, 0 = odmah) [0–1440] (3.2.4) |
| `gn_press` | isključeno | Novosti o tvojim igrama – I članci iz medija (3.2.4) |
| `gn_guess` | uključeno | Novosti o tvojim igrama – Naslovi poput „Update 1.2” broje se kao bilješke o ažuriranju, i bez Steamove oznake (3.2.4) |
| `gn_translate` | uključeno | Novosti o tvojim igrama – Prikaži prevedeni tekst gdje postoji (3.2.4) |
| `gn_open_reads` | uključeno | Novosti o tvojim igrama – Otvaranje objave označava je kao pročitanu (3.2.4) |
| `gn_unread` | isključeno | Novosti o tvojim igrama – Počni samo s nepročitanim objavama (3.2.4) |
| `gn_view` | `all` | Novosti o tvojim igrama – Prvo prikaži: `all` = Sve / `patch` = Bilješke o ažuriranju / `news` = Novosti / `press` = Mediji (3.2.4) |
| `gn_desktop` | uključeno | Novosti o tvojim igrama – Poruka na ovom računalu (3.2.4) |
| `gn_phone` | uključeno | Novosti o tvojim igrama – Poruka na telefon (3.2.4) |
| `tripwire` / `tripwire_stall` / `tripwire_diff` | uključeno / uključeno / uključeno | Spoticaljka – Nadziri vrijeme igranja (preporučeno) / Javi mi kad Steam ne dodaje vrijeme igranja / Javi mi kad aplikacija i Steam pokazuju različite sate |
| `tripwire_minutes` | 120 | Spoticaljka – Minuta bez novog vremena igranja prije alarma (30–1440, preporučeno 120) |
| `tripwire_diff_hours` | 3 | Spoticaljka – Dopuštena razlika u satima (0,5–100, preporučeno 3) |
| `tripwire_check_minutes` | 10 | Spoticaljka – Pitaj Steam svakih … minuta (5–120, preporučeno 10) |
| `tripwire_confirm` | 3 | Spoticaljka – Provjera zaredom prije alarma (1–20, preporučeno 3) |
| `tripwire_repeat_hours` | 24 | Spoticaljka – Podsjeti me na isti problem nakon … sati (0 = nikad, preporučeno 24) |
| `tripwire_learn` / `tripwire_recovered` / `tripwire_desktop` / `tripwire_phone` | uključeno / uključeno / uključeno / uključeno | Spoticaljka – Nauči koliko Steam obično kasni i po potrebi čekaj dulje (preporučeno) / Javi mi i kad je opet u redu / Poruka na ovom računalu / Poruka na telefon |
| `tripwire_restart` | uključeno | Spoticaljka – Završi i ponovno pokreni igru koju Steam više ne broji (2.8.6) |
| `tripwire_catch_up` | uključeno | Spoticaljka – Nadoknadi vrijeme koje nedostaje na Steamu (2.8.6) |
| `tripwire_tries` | 2 | Spoticaljka – Pokušaja po igri prije nego što aplikacija odustane (2.8.6) |
| `tripwire_done_minutes` | 30 | Spoticaljka – Gotove igre: dopušteno odstupanje u minutama (2.8.6) |
| `tripwire_ignore` | prazno | Spoticaljka – Nikad ne provjeravaj ove igre (AppID-ovi, odvojeni zarezima) |
| `dice_state` | `any` | Što danas igram? – Koje igre (2.8.0): `any` = sve, `new` = nikad zapravo igrane, `started` = pokrenut, `forgotten` = zaboravljene |
| `dice_players` | `any` | Što danas igram? – Tko igra: `any` = nije važno, `solo` = za jednog igrača, `coop` = zajedno (suradnja), `couch` = na istom kauču, `multi` = više igrača |
| `dice_installed` / `dice_genres` | `any` / `[]` | Što danas igram? – Instalirano: `any`, `yes`, `no` / Žanr |
| `dice_time` / `dice_time_from` / `dice_reviews` | 0 / 0 / 0 | Što danas igram? – Prijeđeno za najviše … sati [0–500] / Prijeđeno za barem … sati [0–500] / Barem … % pozitivnih recenzija [0–100]; 0 = nije važno |
| `dice_count` | 1 | Što danas igram? – Igara po bacanju [1–6] |
| `dice_weight` | `equal` | Što danas igram? – Češće pada: `equal` = sve jednako, `new` = jedva igrano, `reviews` = dobro ocijenjeno, `short` = brzo gotovo, `forgotten` = dugo nedirnuto |
| `dice_new_hours` / `dice_rest_days` / `dice_repeat` | 1 / 180 / 20 | Što danas igram? – „Nikad zapravo igrano” do … sati [0–100] / „Zaboravljeno” nakon … dana bez igranja [1–3650] / Ne ponavljaj zadnjih … prijedloga [0–500] |
| `dice_real` / `dice_free` / `dice_family` | uključeno / uključeno / uključeno | Što danas igram? – Broji samo stvarno igranje: oduzmi vrijeme koje je idlala ova aplikacija / I besplatne igre / I igre Steam obitelji |
| `dice_apps` / `dice_tools` / `dice_demos` / `dice_other` / `dice_unknown` / `dice_animate` | isključeno / isključeno / isključeno / isključeno / isključeno / uključeno | Što danas igram? – I programi / I alati / I demoverzije / I glazba iz igara i ostali dodaci / I igre čiji podaci nedostaju / Pusti kocku da se kotrlja |
| `chase_pace` / `chase_pace_hours` | `nonstop` / 12 | Kalkulator sustizanja – Moji sati na dan (3.0.8): `nonstop` = danonoćno, `weeks` = kao u zadnja dva tjedna, `own` = vlastiti broj [1–24] |
| `chase_lead` | 1 | Kalkulator sustizanja – Ovoliko sati prednosti broji se kao prestignuto |
| `chase_still` / `chase_same` / `chase_nonstop` | uključeno / uključeno / uključeno | Kalkulator sustizanja – Prikaži ove slučajeve: Ako prestane / Ako nastavi kao dosad / Ako radi neprekidno (24/7) |
| `chase_sort` | `hours` | Kalkulator sustizanja – Redoslijed: `hours` = najviše sati prvo, `soon` = najbrže prestignuti prvo |
| `chase_refresh_hours` | 12 | Kalkulator sustizanja – Ponovno učitaj javne profile nakon … sati (0 = samo gumbom) |
| `chase_game` / `chase_rivals` | 0 / `{}` | Kalkulator sustizanja – Pronađi igru (AppID) / Igrač |
| `dice_conds` / `dice_match` | `[]` / `all` | Što danas igram? – Vlastiti uvjeti / Igra odgovara ako ispunjava: `all` = sve uvjete, `any` = barem jedan uvjet |
| `dice_never` / `dice_last` | `[]` / `[]` | Što danas igram? – Nikad ne predlaži (AppID-ovi) / Ne ponavljaj zadnjih … prijedloga (AppID-ovi) |
| `awake_on` | uključeno | Spavanje računala – Drži računalo budnim dok nešto radi (2.7.9) |
| `awake_parts` | `playtime, achievements, free, cards` | Spavanje računala – Drži budnim za: `playtime` = Vrijeme igranja, `achievements` = Postignuća, `free` = Besplatni paketi, `cards` = Skupljanje kartica |
| `awake_display` / `awake_paused` / `awake_standby` / `awake_battery` | isključeno / uključeno / isključeno / isključeno | Spavanje računala – Drži uključenim i zaslon / I dok nešto samo čeka (vlastita igra, raspored, internet, Steam) / I dok samo čeka nove igre / I na bateriji |
| `awake_battery_min` | 30 | Spavanje računala – Na bateriji samo do (posto) [5–100] |
| `inv_on` | isključeno | Nevidljivo prijateljima – Sakrij me od prijatelja dok se igre idlaju (3.2.9) |
| `inv_status` | `invisible` | Nevidljivo prijateljima – Status tijekom idlanja: `invisible` = Nevidljivo, chat radi dalje (preporučeno) / `offline` = Offline, bez chata (3.2.9) |
| `inv_after` | `before` | Nevidljivo prijateljima – Status poslije: `before` = Kao prije (preporučeno) / `online` = Na internetu / `away` = Odsutan/na / `busy` = Zauzet/a / `nothing` = Ostani skriveno (3.2.9) |
| `inv_parts` | `playtime, achievements, cards` | Nevidljivo prijateljima – Sakrij me za vrijeme: `playtime` = Vrijeme igranja / `achievements` = Postignuća / `cards` = Skupljanje kartica (3.2.9) |
| `inv_paused` | uključeno | Nevidljivo prijateljima – Ostani skriveno dok su igre pauzirane (3.2.9) |
| `inv_own` | isključeno | Nevidljivo prijateljima – Pokaži me dok ja igram neku igru (3.2.9) |
| `inv_delay` | 60 | Nevidljivo prijateljima – Vrati se nakon zadnje igre (sekunde) [0–3600] (3.2.9) |
| `inv_respect` | uključeno | Nevidljivo prijateljima – Ne diraj moj status ako je u međuvremenu promijenjen (3.2.9) |
| `inv_strict` | isključeno | Nevidljivo prijateljima – Pokreni igre tek kad me skrije (3.2.9) |
| `inv_window` | isključeno | Nevidljivo prijateljima – Samo u određene sate (3.2.9) |
| `inv_from` | 8 | Nevidljivo prijateljima – Od (sat) [0–23] (3.2.9) |
| `inv_to` | 18 | Nevidljivo prijateljima – Do (sat) [0–23] (3.2.9) |
| `inv_tell` | `trouble` | Nevidljivo prijateljima – Poruka na računalu i telefonu: `trouble` = Samo ako nešto pođe po zlu / `all` = Svaki put / `none` = Nikad (3.2.9) |
| `after_action` | `none` | Spavanje računala – Kad je sve gotovo: `none` = Ostati uključeno, `sleep` = Mirovanje, `hibernate` = Hibernacija, `shutdown` = Isključiti se |
| `after_parts` | `playtime, achievements, free, cards` | Spavanje računala – Ovo mora biti gotovo |
| `after_idle_minutes` / `after_countdown` / `after_snooze` | 10 / 120 / 30 | Spavanje računala – Nitko za mišem i tipkovnicom (minuta, 0 = ne gledaj) [0–240] / Odbrojavanje za prekid (sekundi) [30–3600] / „Kasnije” čeka (minuta) [5–480] |
| `after_schedule` / `after_respect` / `after_repeat` | isključeno / uključeno / isključeno | Spavanje računala – Kraj sati iz rasporeda računa se kao gotovo / Čekaj dok drugi program drži računalo budnim (film, preuzimanje) / Svaki put (inače samo jednom, zatim opet ostaje uključeno) |
| `after_window` / `after_from` / `after_to` | isključeno / 22 / 7 | Spavanje računala – Samo u određene sate / Od (sat) / Do (sat) |
| `after_desktop` / `after_phone` | uključeno / uključeno | Spavanje računala – Poruka na ovom računalu / Poruka na telefon |
| `cost_on` | uključeno | Troškovi struje – Prikaži troškove struje (3.0.9) |
| `cost_watts` | 60 | Troškovi struje – Potrošnja računala pri idlanju (vata) [1–3000] (3.0.9) |
| `cost_price` / `cost_currency` | 0.373 / `EUR` | Troškovi struje – Cijena po kWh [0–10000] / Valuta (3.0.9) |
| `cost_anyway` | `never` | Troškovi struje – Bi li računalo ionako bilo uključeno?: `never` = Ne, radi samo zbog idlanja, `hours` = Da, u određene sate, `always` = Da, uvijek (3.0.9) |
| `cost_from` / `cost_to` | 8 / 23 | Troškovi struje – Ionako uključeno od (sat) / Ionako uključeno do (sat) (3.0.9) |
| `cost_days` | `0, 1, 2, 3, 4, 5, 6` | Troškovi struje – Ovim danima: `0` = Pon, `1` = Uto, `2` = Sri, `3` = Čet, `4` = Pet, `5` = Sub, `6` = Ned (3.0.9) |
| `cost_extra_watts` | 5 | Troškovi struje – Dodatna potrošnja idlanja dok je računalo ionako uključeno (vata) [0–1000] (3.0.9) |
| `cost_parts` | `playtime, achievements` | Troškovi struje – Što se računa: `playtime` = Vrijeme igranja, `achievements` = Postignuća (3.0.9) |
| `cost_main` | `month` | Troškovi struje – Veliki broj: `today` = Danas, `week` = Zadnjih 7 dana, `month` = Ovaj mjesec, `year` = Ova godina, `all` = Sve zabilježeno (3.0.9) |
| `cost_night` | isključeno | Troškovi struje – Druga cijena u određene sate (noćna tarifa) (3.0.9) |
| `cost_night_price` / `cost_night_from` / `cost_night_to` | 0.3 / 22 / 6 | Troškovi struje – Druga cijena po kWh [0–10000] / Druga cijena od (sat) / Druga cijena do (sat) (3.0.9) |
| `net_watch` | uključeno | Prekid interneta – Primijeti kad nestane internet (preporučeno) (2.5.1) |
| `net_check_minutes` | 1 | Prekid interneta – Provjeravaj svakih … minuta ima li interneta (1–60, preporučeno 1) (2.5.1) |
| `net_compare` | uključeno | Prekid interneta – Poslije usporedi sa Steamom (preporučeno) (2.5.1) |
| `net_compare_minutes` | 120 | Prekid interneta – Daj Steamu toliko minuta da javi (30–720, preporučeno 120) (2.5.1) |
| `net_catch_up` | uključeno | Prekid interneta – Nadoknadi vrijeme igranja i postignuća koja nedostaju (preporučeno) (2.5.1) |
| `net_min_minutes` | 2 | Prekid interneta – Javljaj samo prekide od toliko minuta (0–120, preporučeno 2) (2.5.1) |
| `net_note_back` | uključeno | Prekid interneta – Javi mi kad se internet vrati (preporučeno) (2.5.1) |
| `net_note_result` | uključeno | Prekid interneta – Javi mi što je usporedba našla (preporučeno) (2.5.1) |
| `net_board` | uključeno | Prekid interneta – Rezultat jednom prikaži kao ploču u aplikaciji na telefonu (preporučeno) (2.5.1) |
| `net_desktop` | uključeno | Prekid interneta – Poruka na ovom računalu (2.5.1) |
| `net_phone` | uključeno | Prekid interneta – Poruka na telefon (2.5.1) |
| `net_keep` | uključeno | Prekid interneta – Čuvaj povijest prekida interneta. Svaki se prekid zapisuje u bazu međuspremnika ovog računala s početkom, krajem i trajanjem te s onim što je usporedba sa Steamom našla. Računalo i telefon pokazuju ga pod „Internet i IP adrese”. (2.8.5) |
| `net_keep_days` | 365 | Prekid interneta – Čuvaj prekide (dana). 0 = zauvijek. Čuva se najviše 5000 najnovijih prekida. (2.8.5) |
| `net_keep_short` | uključeno | Prekid interneta – Zapiši i kratke prekide bez poruke (2.8.5) |
| `net_public_ip` | uključeno | Prekid interneta – Potraži adresu na internetu. Pita Cloudflare s koje adrese dolazi ovo računalo, i to samo dok netko gleda pregled na računalu ili telefonu. Ništa drugo se ne šalje. (2.8.5) |

## Biblioteka
| Ključ | Zadano | Značenje |
|---|---|---|
| `include_games` / `include_free` / `include_apps` / `include_tools` / `include_extra` | uključeno | što se računa kao biblioteka |
| `include_demos` | isključeno | Demoverzije. Isključeno: nijedna demoverzija ne dobiva vrijeme igranja, kako god se pokrenula. Što je demoverzija, kaže sam Steam, a ne naziv. (4.0.6) |
| `include_unclear` | isključeno | Naslovi koje Steam ne prepoznaje. Steam ne kaže jesu li ovo demoverzije. Dok je ovo isključeno, ne dobivaju vrijeme igranja. (4.0.6) |
| `extra_appids` | prazno | ručno dodani AppID-ovi |
| `excluded` | igre sa zaštitom od varanja | nikad se ne pokreću |
| `hidden_games` | `[]` | Skrivene igre (AppID-ovi) (3.2.2) |
| `hide_places` | `library, tools, files, phone` | Sakrij u: `library` = Vrijeme igranja i postignuća, `tools` = Statistika, izvještaji i alati, `files` = Spremljene igre, snimke zaslona i Radionica, `phone` = Aplikacije za telefon, glas i AI (3.2.2) |
| `hide_running` | isključeno | Prikaži skrivenu igru dok radi (3.2.2) |
| `hide_alone` | isključeno | Ne idlaj skrivene igre i ne otključavaj njihova postignuća (3.2.2) |
| `hide_sums` | uključeno | Računaj skrivene igre u zbrojeve i napredak (3.2.2) |
| `hide_note` | uključeno | Ispod popisa prikaži koliko je igara skriveno (3.2.2) |
| `auto_refresh_minutes` | 3 | ponovno učitavaj biblioteku tijekom rada, 0 = isključeno |
| `watch_for_new_games` | uključeno | pripravnost umjesto završetka |
| `pic_library` / `pic_steam_lookup` / `pic_sgdb` | uključeno / uključeno / uključeno | Slike igara – Prikaži slike na popisu biblioteke / Sliku novijih igara potraži na Steamu / Popuni praznine sa SteamGridDB-a (1.6.8) |
| `sgdb_key` | prazno | SteamGridDB ključ. Besplatno: ondje se prijavi Steamom i kopiraj ključ sa stranice API. Sprema se šifriran. |
| `pic_sgdb_style` | `any` | Stil slika sa SteamGridDB-a: `any` = Najbolje ocijenjeno, bilo koji stil, `alternate` = Druga grafika, `blurred` = Zamućena pozadina, `white_logo` = Bijeli logotip, `material` = Ravno i jednostavno, `no_logo` = Bez logotipa |
| `pic_sgdb_humor` / `pic_sgdb_nsfw` | isključeno / isključeno | Dopusti šaljive slike / Dopusti slike označene za odrasle |
| `pic_retry_days` | 14 | Ponovno traži slike koje nedostaju nakon (dana), 1–365 |
| `qt_pic_preload` / `qt_pic_prefetch` / `qt_pic_memory_mb` | uključeno / uključeno / 256 | Python: Učitaj sve spremljene slike u memoriju nakon pokretanja (preporučeno) / Tiho dohvati slike cijele biblioteke koje nedostaju sa Steama (preporučeno) / Memorija za slike (MB, 256 preporučeno), 8–8192 (1.7.2, 1.7.4) |
| `pic_store_lists` | uključeno | Prikaži slike i u pretraživanju trgovine i u Besplatnim paketima (1.7.4) |
| `spic_on` / `spic_paused` | isključeno / isključeno | Slike cijele Steam trgovine / Ručno pauzirano (1.7.4) |
| `spic_scope` | `store` | Koje slike: `store` = Cijela trgovina (najprije biblioteka i popis želja), `library` = Samo moja biblioteka, `wishlist` = Samo moj popis želja (1.7.4) |
| `spic_size` | `normal` | Veličina slike: `small` = Mala, 231 x 87 (oko 12 KB po slici), `normal` = Obična, 460 x 215 (oko 42 KB po slici, preporučeno), `large` = Velika, 920 x 430 (oko 95 KB po slici) (1.7.4) |
| `spic_games` / `spic_dlc` / `spic_demos` / `spic_software` / `spic_other` / `spic_soon` | uključeno / uključeno / uključeno / uključeno / uključeno / uključeno | Slike igara / Slike DLC-ova / Slike demoverzija / Slike softvera / Sve ostalo (glazba, videozapisi, modovi, hardver) / I ono što još nije izašlo (1.7.4) |
| `spic_min_reviews` | 0 | Samo igre s najmanje toliko recenzija (0 = sve) (1.7.4) |
| `spic_folder` | "" | Gdje se ove slike čuvaju (1.7.4) |
| `spic_cap_gb` / `spic_min_free_gb` | 0 / 5 | Najviše prostora za ove slike (GB, 0 = bez ograničenja) / Uvijek ostavi toliko slobodno na disku (GB) (1.7.4) |
| `spic_parallel` / `spic_per_second` / `spic_mbit` | 6 / 20 / 0 | Slika istodobno (6 preporučeno) / Najviše slika u sekundi (20 preporučeno, štedi Steamove poslužitelje) / Ograničenje brzine (Mbit/s, 0 = bez) (1.7.4) |
| `spic_when` | `always` | Kada učitavati: `always` = Uvijek, u pozadini (preporučeno), `idle` = Samo kad aplikacija ne radi ništa drugo, `window` = Samo u određene sate (1.7.4) |
| `spic_from_hour` / `spic_to_hour` | 22 / 7 | Od (sat, 0–23) / Do (sat, 0–23) (1.7.4) |
| `spic_pause_playing` / `spic_refresh_days` | uključeno / 90 | Pauziraj dok igram (preporučeno) / Traži promijenjene slike nakon (dana, 0 = nikad) (1.7.4) |
| `family_enabled` / `include_family` / `family_show_all` / `family_owner_column` / `family_playtime` | uključeno / uključeno / uključeno / uključeno / uključeno | Steam obitelj (posuđene igre) (1.6.9) – Učitaj Steam obitelj / Obitelj (posuđeno) / Navedi i posudive igre koje još nisu igrane / Prikaži stupac „Vlasnik” u biblioteci / Čitaj tko je kada igrao koju igru |
| `family_idle` / `family_achievements` | isključeno / isključeno | Idlaj posuđene igre (vrijeme igranja) / Otključavaj postignuća u posuđenim igrama |
| `family_quiet_days` | 14 | Ne diraj igru ako su je drugi igrali u zadnjih … dana (0 = isključeno) [0–365] |
| `family_min_copies` | 1 | Samo igre koje obitelj posjeduje barem … puta [1–6] |
| `family_max_parallel` | 0 | Posuđenih igara istodobno (0 = bez dodatnog ograničenja) [0–32] |
| `family_guard_own_days` | 0 | Ne diraj ni moje vlastite dijeljene igre ako su ih drugi igrali u zadnjih … dana (0 = isključeno) [0–365] |
| `family_skip_members` | prazno | Nikad ne idlaj igre ovih ljudi (Imena ili SteamID64, odvojeni zarezima) |
| `family_refresh_hours` | 24 | Ponovno pitaj Steam nakon … sati [1–720] |

## Vrijeme igranja
| Ključ | Zadano | Značenje |
|---|---|---|
| `skip_above_hours` | 100 | ciljno vrijeme igranja, 0 = bez cilja |
| `hours_per_game` | 12 | gornja granica po prolazu, 0 = bez nje |
| `max_parallel` | 30 | igre istodobno (1–32) |
| `slot_share` | isključeno | Koristi slobodna mjesta postignuća za vrijeme igranja |
| `slot_share_total` | 32 | Mjesta za oba načina zajedno (1–32) |
| `slot_share_pick` | `most_left` | Koja igra oslobađa mjesto: `most_left` = Najdalje od cilja / `least_left` = Najbliža cilju / `newest` = Zadnja pokrenuta / `longest_run` = Najdulje radi |
| `slot_share_same_game` | uključeno | Ako se igra koja čeka i sama idla, koristi vlastito mjesto |
| `playlist_active` | `""` | Što radi (2.0.8): `""` = Cijela biblioteka / `@paid` = Samo plaćene igre / `@free` = Samo besplatne igre / `@free_first` = Najprije besplatne, zatim plaćene igre / `@paid_first` = Najprije plaćene, zatim besplatne igre / `@touch` = Pokreni svaku igru na nekoliko minuta (3.0.3) / `id` = Popisi za idlanje |
| `playlists` | `[]` | Popisi za idlanje: `name`, `games` (≤ 32), `goal` = `endless` (dok je ne zaustaviš) / `total` (dok svaka igra nema X h) / `each` (X h po igri, zatim stop) / `app` (cilj iz postavki), `hours`, `parallel` (Igara istodobno (0 = automatski)), `order` = `list` (kao na ovom popisu) / `app` (kako je odabrano iznad biblioteke), `excluded` (Pokreći i igre s popisa izuzetaka) |
| `playlist_paid` | `goal: app` | Samo plaćene igre: `goal`, `hours`, `parallel`, `unsold` (I igre koje Steam više ne prodaje (cijena nepoznata)) |
| `playlist_split` | `goal: app` | Najprije besplatne, zatim plaćene igre / Najprije plaćene, zatim besplatne igre / Samo besplatne igre: `goal`, `hours`, `parallel`, `fill` (Neka donja tablica koristi mjesta koja gornja ostavi praznima), `unknown` (Igre bez cijene), `family` (Igre posuđene iz Steam obitelji) = `free` / `paid` / `skip` (3.0.3) |
| `touch_minutes` | `5` | Pokreni svaku igru na nekoliko minuta: Minuta po igri, 1–600 (3.0.3) |
| `touch_games` | `all` | Koje igre: `all` = Sve igre zajedno / `free_first` / `paid_first` / `free` / `paid` (3.0.3) |
| `touch_extra_minutes` | `1` | Dodatne minute, 0–30. Steam broji cijele minute i malo kasni. Uz malu rezervu cilj se sigurno dosegne. (3.0.3) |
| `touch_parallel` | `0` | Pokreni svaku igru na nekoliko minuta: Igara istodobno (0 = automatski), 0–32 (3.0.3) |
| `run_save_restart` | `all` | Kad spremaš dok igre rade: `all` = Zaustavi sve igre, zatim ih ponovno pokreni / `needed` = Ponovno pokreni samo igre čije se vrijeme mijenja. Za postavke s gumbom Spremi. Vrijeme koje su igre radile računa se u svakom slučaju. (3.1.6) |
| `plan_active` | `""` | Koji plan radi: `id` (3.1.7) |
| `plans` | `[]` | Plan se sastoji od blokova koji idu jedan za drugim. Svaki blok kaže koje igre, koliko dugo i kojim redoslijedom. `name`, `blocks`: `games` = `all` / `paid` / `free` / `list:id`; `goal` = `hours` / `random` / `each` / `price` / `combo` / `beat` / `touch` / `list` / `endless`; `hours`, `cap`, `low`, `high`, `share`, `minutes`, `parallel`, `order`, `wait`, `remember` (3.1.7) |
| `list_start_tab` | `all` | Prvi popis prikaza: `all` = Sve / `open` = Otvoreno / `done` = Gotovo / `skipped` = Preskočeno (3.0.3) |
| `list_start_when` | `switch` | Kada se odabire: `switch` = Svaki put kad prijeđeš na prikaz / `start` = Samo pri pokretanju programa, zatim svaki prikaz pamti svoj popis (3.0.3) |
| `list_start_playtime` | `""` | Prvi popis prikaza – Vrijeme igranja: `""` = Isto kao za sve prikaze (3.0.3) |
| `list_start_achievements` | `""` | Prvi popis prikaza – Postignuća: `""` = Isto kao za sve prikaze / `checked` = Provjereno (3.0.3) |
| `list_start_free` | `""` | Prvi popis prikaza – Besplatni paketi: `""` = Isto kao za sve prikaze (3.0.3) |
| `slot_share_resume` | `first` | Pauzirane igre nastavljaju: `first` = prve, prije svih ostalih / `queue` = uobičajenim redom |
| `slot_share_batch` | 1 | Oslobodi mjesto kad čeka toliko igara |
| `slot_share_wait_minutes` | 60 | … ili nakon toliko minuta čekanja (0 = nikad) |
| `slot_share_keep_minutes` | 5 | Ne pauziraj igre koje završavaju unutar (minuta) |
| `slot_share_min_run_minutes` | 0 | Neka svaka igra radi najmanje (minuta) |
| `slot_share_return_seconds` | 30 | Vrati mjesto nakon (sekundi) |
| `slot_share_slow_minutes` | 30 | Otključavanje se smatra sporim od (minuta po igri) |
| `slot_share_slow_max` | 0 | Sporih otključavanja istodobno (0 = bez dodatnog ograničenja) |
| `playtime_order` | `least_left` | redoslijed |
| `target_mode` | `hours` | `hours`, `price`, `combo`, `beat` |
| `price_source` / `price_goal` / `price_max_hours` / `price_country` / `itad_key` | `regular` / 0.00 / 0 / `DE` / prazno | ciljna cijena po satu |
| `paid_on` | isključeno | Plaćene cijene – Samo čitaj povijest kupnji (3.3.0) |
| `paid_days` | 1 | Plaćene cijene – Pročitaj ponovno nakon dana [1–30] (3.3.0) |
| `paid_else` | `regular` | Plaćene cijene – Igre bez poznate kupnje: `regular` = Koristi običnu cijenu na Steamu / `current` = Koristi današnju cijenu na Steamu / `none` = Izostavi ih (3.3.0) |
| `paid_split` | `price` | Plaćene cijene – Više igara u jednoj kupnji: `price` = Podijeli prema običnim cijenama / `even` = Podijeli ravnomjerno (3.3.0) |
| `paid_dlc` | isključeno | Plaćene cijene – Dodaj DLC-ove i glazbu cijeni njihove igre (3.3.0) |
| `paid_gifts` | uključeno | Plaćene cijene – Računaj darove drugima kao trošak (3.3.0) |
| `paid_ingame` | uključeno | Plaćene cijene – Računaj kupnje unutar igara kao trošak (3.3.0) |
| `paid_guard` | uključeno | Plaćene cijene – Zaštita povrata novca računa se od stvarnog dana kupnje (3.3.0) |
| `paid_tell` | `deadline, cheaper` | Plaćene cijene – Javi mi za: `deadline` = Rok za povrat uskoro istječe / `cheaper` = Pojeftinila je igra koju još mogu vratiti (3.3.0) |
| `paid_tell_days` | 2 | Plaćene cijene – Javi mi toliko dana prije roka [1–13] (3.3.0) |
| `paid_cheaper` | 20 | Plaćene cijene – Javi mi od toliko posto jeftinije [1–90] (3.3.0) |
| `paid_desktop` | uključeno | Plaćene cijene – Poruka na ovom računalu (3.3.0) |
| `paid_phone` | uključeno | Plaćene cijene – Poruka na telefon (3.3.0) |
| `beat_kind` / `beat_next_best` / `beat_factor` / `beat_extra_hours` / `beat_min_hours` / `beat_max_hours` / `beat_min_reports` / `beat_missing` | `main` / `true` / 100 / 0 / 0 / 0 / 1 / `skip` | vrijeme prelaska kao cilj (1.6.4) |
| `igdb_client_id` / `igdb_client_secret` / `beat_column` / `beat_cache_days` | – / – / `true` / 30 | pristup IGDB-u, stupac u biblioteci, dani do ponovnog pitanja IGDB-u (1.6.4) |
| `refund_guard` / `refund_guard_days` / `refund_guard_hours` | uključeno / 14 / 2.0 | zaštita povrata novca |
| `licence_check` / `licence_retry_days` | uključeno / 7 | Izostavi igre bez licence / Ponovno pitaj Steam nakon (dana) [1–365] (1.7.5) |
| `dlc_check` | uključeno | Izostavi postignuća iz DLC-ova koji nisu na računu (2.4.5) |
| `dlc_archived` | uključeno | Izostavi i arhivirana postignuća (2.4.5) |
| `dlc_button` | uključeno | Prikaži „DLC-ovi koji nedostaju” iznad popisa (2.4.5) |
| `dlc_prices` | uključeno | Potraži koliko stoje DLC-ovi koji nedostaju (2.4.5) |
| `dlc_retry_days` | 7 | Ponovno provjeri takve igre nakon (dana) (2.4.5) |
| `dlc_click_minutes` | 10 | Ponovno provjeri nakon što je DLC otvoren u Steamu (minuta) (2.4.5) |
| `dlc_price_hours` | 24 | Zadrži cijene DLC-ova koji nedostaju (sati) (2.4.5) |
| `achs_on` | uključeno | Stranica „Skupovi” u prozoru postignuća (2.5.9) |
| `achs_run` | uključeno | Automatski prolaz drži se ciljeva (2.5.9) |
| `achs_goal` | 100 | Cilj po skupu (%) (2.5.9) |
| `achs_goal_dlc` | 100 | Cilj po DLC skupu (%) (2.5.9) |
| `achs_pick` | common | Koja dolaze prva ispod 100 %: `common` = Najčešća prvo (preporučeno), `rare` = Najrjeđa prvo, `order` = Redoslijedom iz igre, `random` = Nasumično (2.5.9) |
| `achs_sort` | steam | Redoslijed skupova: `steam` = Kao na Steamu, `name` = Po nazivu, `least` = Najmanji napredak prvo, `most` = Najveći napredak prvo, `size` = Najveći skup prvo (2.5.9) |
| `achs_show` | sve | Skupovi koji se prvo prikazuju: `all` = Svi skupovi, `open` = Još za obaviti, `done` = Na svojem cilju, `closed` = Izvan dosega (2.5.9) |
| `achs_single` | uključeno | I za igre s jednim jedinim skupom (2.5.9) |
| `achs_column` | uključeno | Stupac „Skup” na popisu postignuća (2.5.9) |
| `achs_english` | isključeno | Nazivi skupova na engleskom (2.5.9) |
| `pause_when_playing` / `pause_ignore` | uključeno / prazno | pauza dok igraš |
| `limit_watch` | uključeno | Javi mi kad pokrenem igru, a sva su Steam mjesta zauzeta (1.9.9) |
| `limit_watch_action` | `room` | Što se tada događa: `tell` = Samo mi javi / `room` = Javi mi, a jedna idlana igra pravi mjesto |
| `limit_watch_pick` | `most_left` | Koja igra oslobađa mjesto: `most_left` = Najdalje od cilja / `least_left` = Najbliža cilju / `newest` = Zadnja pokrenuta / `longest_run` = Najdulje radi |
| `limit_watch_total` | 32 | Računa se kao puno iznad toliko igara (1–32) |
| `limit_watch_seconds` | 5 | Provjeravaj svakih (sekundi) |
| `limit_watch_after_seconds` | 0 | Tek kad moja igra radi već (sekundi) |
| `limit_watch_repeat_minutes` | 0 | Podsjeti me svakih (minuta, 0 = jednom po igri) |
| `limit_watch_desktop` | uključeno | Obavijest na ovom računalu |
| `limit_watch_phone` | uključeno | Poruka u aplikaciji na telefonu |
| `limit_watch_room_default` | uključeno | Jednokratno prebacivanje na `room` (2.1.7) obavljeno je |
| `other_device_enabled` / `other_device_action` / `other_device_modes` | uključeno / `pause` (`notify`) / `playtime, achievements, cards` | Igranje na drugom uređaju |
| `other_device_check_seconds` / `other_device_resume_minutes` / `other_device_error_minutes` | 60 / 2 / 15 | Sekundi između dviju provjera / Minuta čekanja nakon kraja igre / Nastavi nakon toliko minuta bez odgovora (0 = čekaj dalje) |
| `other_device_devices` / `other_device_profile` / `other_device_nonsteam` / `other_device_skip_devices` | uključeno / uključeno / isključeno / prazno | Pitaj moje prijavljene Steam uređaje (Steam prijava) / Pitaj Steam profil (Web API ključ) / Računaj i igre koje nisu sa Steama (samo popis uređaja) / Uređaji koji se ne broje |
| `rank_card` | uključeno | Prikaži Lovca na ljestvice na stranici statistike (1.9.5) |
| `rank_cards_first` | uključeno | Prikaži kartice s brojevima iznad Lovca na ljestvice (3.0.1) |
| `rank_view` | `all` | Odbrojavanje i etape za: `all` = Sve / `paid` = Samo plaćene igre / `known` = Steam broji (2.4.9) |
| `rank_table` | uključeno | Prikaži tablicu „sve / samo plaćene igre” (2.4.9) |
| `rank_goal_mode` | `list` | Etape: `list` = s popisa / `step` = svakih toliko sati |
| `rank_goals` | `10000; 20000; 50000; 100000; 250000; 500000; 1000000` | Popis etapa. Odvojeno točkom sa zarezom, 50k je u redu. Ime od toga čini suparnika: Prijatelj = 40k. Suparnici se računaju u oba načina. |
| `rank_step_hours` | 2000 | Etapa svakih … sati |
| `rank_step_rows` | 5 | Koliko ih prikazati |
| `rank_far_goal` | 100000 | Drugi cilj pokraj njega, u satima (0–100000000). Daleki cilj s vlastitim odbrojavanjem, pokraj onog za sljedeći korak. 0 ga isključuje; kad je dosegnut, nestaje. |
| `rank_stripes` | `rows` | Sjenčaj popis mjesta i etapa: `rows` = svaki drugi redak / `columns` = svaki drugi stupac / `both` = retke i stupce / `off` = nikako (3.0.1) |
| `rank_clock` | `seconds` | Odbrojavanje: `seconds` = u sekundu / `minutes` = u minutu / `days` = u danima |
| `rank_titles` | uključeno | Prikaži moju titulu |
| `rank_decimals` | 3 | Decimale ukupnog vremena igranja (0–20). Za veliki broj na stranici statistike i u aplikaciji za telefon; male kartice ostaju kratke. Sam Steam broji samo minute, sve finije program broji uživo. Njegov sat završava kod nanosekundi: ps, fs i as ispod toga čisti su šou. |
| `rank_split` | uključeno | Od 4 decimale podijeli na sate, minute, sekunde, milisekunde i tako dalje |
| `rank_live_rate` | 10 | Osvježavanja u sekundi dok je razdijeljeno (1–30) |
| `rank_days` | `total` | Ispod ukupnog vremena igranja preračunaj u dane: `total` = Dani s decimalom (730,4 dana) / `split` = Dani, sati, minute i sekunde / `off` = Isključeno |
| `rank_pace` | `auto` | Tempo: `auto` = automatski / `measured` = izmjerila aplikacija / `two_weeks` = zadnja dva tjedna na Steamu / `plan` = najbolji slučaj (sva mjesta danonoćno) |
| `rank_window_days` | 7 | Mjeri kroz zadnjih … dana |
| `rank_min_hours` | 12 | Vjeruj mjerenju nakon … sati |
| `rank_history_days` | 0 | Čuvaj izmjerenu povijest … dana. 0 = zauvijek. Povijest je jedan broj na sat, poslije jedan na dan. |
| `rank_count_free` | uključeno | Računaj besplatne igre |
| `rank_count_apps` | uključeno | Računaj programe |
| `rank_count_tools` | uključeno | Računaj alate (4.0.6) |
| `rank_count_family` | isključeno | Računaj posuđene obiteljske igre |
| `rank_paid_unsold` | isključeno | Računaj igre koje se više ne prodaju kao plaćene (2.4.9) |
| `rank_ladder` | isključeno | Pitaj Steam Ladder za moje mjesto. Šalje tvoj Steam ID i tvoj ključ na steamladder.com, ništa drugo. Sve iznad radi i bez toga. (2.1.2) |
| `ladder_key` | `""` | Steam Ladder ključ. Dolazi s tvojeg računa na steamladder.com. Sprema se šifriran. |
| `rank_ladder_area` | `country` | Prikaži suparnike iz: `country` = moje zemlje / `region` = moje regije (3.0.0) / `world` = cijelog svijeta |
| `rank_ladder_minutes` | 10 | Ponovno učitaj brojeve sa Steam Laddera svakih … minuta. 0 = samo gumbom. (3.0.0) |
| `rank_ladder_rows` | 5 | Koliko suparnika prikazati |
| `rank_ladder_patron` | isključeno | Podupirem Steam Ladder na Patreonu. Steam Ladder tada sam ažurira tvoj profil svakog sata. Aplikacija to više ne pokreće, samo učitava brojeve. (4.0.7) |
| `rank_ladder_refresh` | uključeno | Neka Steam Ladder ponovno pročita moj profil prije pitanja. Bez toga se tvoje mjesto može temeljiti na starim satima. Najviše svaka 4 sata. (2.9.2) |
| `rank_ladder_refresh_hours` | 4 | Neka se moji sati ponovno čitaju svakih … sati. U stalno vrijeme, brojeno od ponoći. 4 = u 0, 4, 8, 12, 16 i 20 sati. Ako Steam Ladder odbije, aplikacija pokušava svake minute. (3.0.0) |
| `rank_places` | uključeno | Prikaži sljedeća mjesta, i daleko ispod prvih 100 (2.9.2) |
| `rank_place_rows` | 5 | Koliko sljedećih mjesta prikazati (2.9.2) |
| `rank_place_step` | 0 | Koraci između mjesta. 1 = svako pojedino mjesto. 0 = automatski: okrugli brojevi koji odgovaraju tvojem mjestu. (2.9.2) |
| `rank_place_since` | `day` | Usporedi moje mjesto s: `day` = prethodnim danom, `week` = prije tjedan dana, `month` = prije mjesec dana, `start` = prvim pogledom (2.9.2) |
| `party_on` | uključeno | Slavi kad ukupno vrijeme igranja dosegne cilj (3.0.7) |
| `party_goals` | `20000` | Ciljevi za slavlje. Odvoji ih s ; i po želji im daj naziv: 20k; Na pola puta = 50000 (3.0.7) |
| `party_source` | `own` | Slavi: `own` = samo ove ciljeve / `countdown` = ciljeve odbrojavanja / `both` = oboje (3.0.7) |
| `party_view` | `all` | Ukupno vrijeme koje se broji: `all` = Sve / `paid` = Samo plaćene igre / `known` = Steam broji (3.0.7) |
| `party_late_days` | 7 | Nadoknadi slavlje najviše … dana kasnije. Za ciljeve koji su prošli prije nego što ih je aplikacija mogla proslaviti. 0 = nikad. (3.0.7) |
| `party_show` | `note` | Na računalu: `note` = mala poruka s gumbom / `open` = odmah slika, ako je prozor u prvom planu / `off` = ništa, samo redak u statistici (3.0.7) |
| `party_animate` | uključeno | Neka padne malo konfeta (3.0.7) |
| `party_wait_play` | uključeno | Čekaj dok ja igram (3.0.7) |
| `party_quiet` | uključeno | Čekaj tijekom tihih sati (3.0.7) |
| `party_quiet_from` | 22 | Tiho od (sat) (3.0.7) |
| `party_quiet_to` | 8 | Tiho do (sat) (3.0.7) |
| `party_phone` | uključeno | Javi i aplikaciji na telefonu (3.0.7) |
| `party_humor` | uključeno | Jedna suha rečenica ispod broja (3.0.7) |
| `party_pic_form` | `wide` | Oblik: `wide` = široko (1920 × 1080) / `square` = kvadratno (1080 × 1080) / `story` = uspravno (1080 × 1920) (3.0.7) |
| `party_pic_look` | `auto` | Boje: `auto` = kao prozor / `dark` = tamno / `light` = svijetlo (3.0.7) |
| `party_pic_name` | – | Ime na slici. Ostavi prazno za sliku bez imena. (3.0.7) |
| `party_pic_date` | uključeno | Datum na slici (3.0.7) |
| `party_pic_days` | uključeno | Dani bez prestanka na slici (3.0.7) |
| `party_pic_games` | uključeno | Broj igara na slici (3.0.7) |

## Postignuća
| Ključ | Zadano | Značenje |
|---|---|---|
| `achievements_max_parallel` | 1 | igara odjednom |
| `achievements_max` | 0 | najviše po igri, 0 = sve |
| `achievements_delay_seconds` / `achievements_delay_max_seconds` | 0 / 0 | stanka između postignuća |
| `achievements_natural` | isključeno | česta prva |
| `ach_pace_mode` | `manual` | Redoslijed i stanke: `manual` = Ručno (vlastita stanka u sekundama) / `global` = Iz svjetskih postotaka otključavanja / `friend` = Kao na javnom profilu prijatelja |
| `ach_pace_basis` | `game` | Vrijeme se zadaje kao `game` = sati po igri / `achievement` = prosjek minuta po postignuću |
| `ach_pace_hours` | 10 | Sati za sva postignuća jedne igre |
| `ach_pace_minutes` | 15 | Minuta po postignuću (prosjek) |
| `ach_pace_even_share` | 25 | Udio vremena raspoređen ravnomjerno (%) |
| `ach_pace_jitter` | 30 | Nasumično odstupanje svake stanke (± %) |
| `ach_pace_min_gap_seconds` | 20 | Najkraća stanka (sekundi) |
| `ach_pace_max_gap_minutes` | 180 | Najdulja stanka (minuta, 0 = bez ograničenja) |
| `ach_pace_first_delay_minutes` | 5 | Čekaj prije prvog postignuća (minuta) |
| `ach_pace_friend` | – | Prijatelj (SteamID64, poveznica na profil ili prilagođeno ime) |
| `ach_pace_friend_speed` | 1 | Brzina (2 = dvostruko brže od prijatelja) |
| `ach_pace_missing` | `global` | Postignuća koja prijatelj nema: `global` = otključaj poslije prema svjetskom postotku / `blend` = otključaj između, gdje svjetski postotak odgovara / `skip` = ostavi zaključana |
| `ach_pace_fallback` | `global` | Kad profil za neku igru ništa ne pokazuje: `global` = koristi svjetske postotke otključavanja / `skip` = ostavi igru na miru |
| `ach_pace_more` | – | Dodatni profili (odvojeni zarezima) (2.5.4) |
| `ach_pace_pick` | `first` | Kod više profila: `first` = uzmi prvi koji odgovara / `most` = uzmi onaj s najviše postignuća (2.5.4) |
| `ach_pace_take` | `both` | Uzmi iz profila: `both` = redoslijed i stanke / `order` = samo redoslijed (2.5.4) |
| `ach_pace_stretch` | `speed` | Trajanje igre: `speed` = kao u profilu, promijenjeno brzinom / `total` = rastegni ili skrati na vrijeme postavljeno ispod (2.5.4) |
| `ach_pace_min_cover` | 20 | Postignuća s vremenom otključavanja koja profil mora imati (%, 0 = bilo koliko) (2.5.4) |
| `ach_pace_max_bulk` | 50 | Preskoči profil ako je više stiglo u jednom trenutku (%, 100 = nikad) (2.5.4) |
| `ach_pace_keep_days` | 30 | Čuvaj predloške (dana, 0 = svaki put pitaj Steam) (2.5.4) |
| `ach_pace_night` | isključeno | Noću ne otključavaj ništa (2.5.4) |
| `ach_pace_night_from` | 23 | Tiho od (sat) (2.5.4) |
| `ach_pace_night_to` | 7 | Tiho do (sat) (2.5.4) |
| `ach_pace_night_spread` | 45 | Nastavi nasumično do … minuta nakon noći (2.5.4) |
| `ach_pace_games` | – | Vlastiti profil za ovu igru (2.5.4) |
| `ach_fast_*` | `effort`, 0, 0, 0 … | Najbrže do 100 %: redoslijed (`effort`, `rarest`, `open`, `progress`, `hours`), najviše otvorenih postignuća, najniži postotak, najmanji napredak, koje se igre izostavljaju, težina rijetkih |
| `ach_rates_days`, `ach_scan_parallel`, `ach_scan_delay_ms` | 30, 4, 200 | Koliko dugo svjetski postoci ostaju svježi, igre koje se čitaju istodobno, stanka između dvaju upita |
| `ach_guide_*` | `steam` | Pretraga vodiča: stranica (`steam`, `google`, `duckduckgo`, `bing`, `youtube`, `custom`), vlastita adresa, dodatne riječi, točan izraz, redoslijed na Steamu |
| `ach_chart_*` | 90, `day`, `auto` | Grafikon: razdoblje u danima (0 = sve), stupac po `day`/`week`/`month`/`year`, izvor, logaritamska skala, tekući zbroj |
| `ach_count_library` | uključeno | broji svako postignuće biblioteke |
| `ach_count_steam` | uključeno | broji kao Steam profil (1.0.9) |
| `ach_table_on` | uključeno | Prikaži tablicu „biblioteka, besplatni paketi, cijeli Steam” na kartici Postignuća (2.2.1) |
| `ach_table_games` | uključeno | Stupac s brojem igara (2.2.1) |
| `ach_table_have` | uključeno | Stupac s onim što već imaš (2.2.1) |
| `ach_table_gone` | isključeno | Broji i igre koje se više ne prodaju (2.2.1) |
| `ach_table_only_games` | isključeno | „Sve igre na Steamu”: samo prave igre, bez demoverzija i softvera (2.2.1) |
| `perfect_on` | `true` | Prati igre koje su na 100 % (3.2.0) |
| `perfect_hours` | `12` | Gledaj svakih (sati) (1–168) (3.2.0) |
| `perfect_tell` | `["new", "gone"]` | Javi mi za: `new` Dodana su nova postignuća / `gone` Postignuća su vraćena na nulu / `back` Igra je opet na 100 % (3.2.0) |
| `perfect_min` | `1` | Javi od toliko novih postignuća nadalje (1–100) (3.2.0) |
| `perfect_again` | `"run"` | Kada način Postignuća otključava nova: `run` Sljedeći put kad radi / `wait` Tek nakon nekoliko dana / `hand` Samo kad ja to kažem (3.2.0) |
| `perfect_wait_days` | `7` | Čekaj toliko dana (1–90) (3.2.0) |
| `perfect_family` | `false` | I igre posuđene iz Steam obitelji (3.2.0) |
| `perfect_keep_days` | `365` | Zadrži na popisu igre koje su opet na 100 % (dana) (0–3650) (3.2.0) |
| `perfect_desktop` | `true` | Poruka na ovom računalu (3.2.0) |
| `perfect_phone` | `true` | Poruka na telefon (3.2.0) |
| `catalog_cache` | isključeno | spremi odgovore za svaku aplikaciju na Steamu, ne samo za tvoju biblioteku (1.1.9) |
| `cache_dir` | prazno | vlastita mapa za sve međuspremnike; prazno = `<data folder>\cache` (1.1.9) |
| `log_dir` | prazno | vlastita mapa za datoteke zapisnika; prazno = mapa s podacima (1.8.3) |
| `move_compare` | `content` | kako se uspoređuje premještena kopija: `content` ili `size` (1.8.3) |
| `move_originals` | `delete` | izvornici nakon premještanja: `delete` ili `keep` (1.8.3) |
| `connect_settings` | `old` | čije postavke vrijede kad se poveže stara mapa: `old` (iz mape) ili `new` (s ovog računala) (2.1.5) |
| `achievements_order` | `progress` | redoslijed |

## Besplatni paketi
| Ključ | Zadano | Značenje |
|---|---|---|
| `free_include_games` / `_demos` / `_dlc` / `_software` / `_soundtracks` / `_mods` | uključeno/isključeno/uključeno/uključeno/isključeno/isključeno | vrste |
| `free_only_achievements` / `free_only_trading_cards` | uključeno / isključeno | svojstva |
| `free_skip_owned` / `free_owned_from_steam` / `free_precheck` / `free_skip_ignored` | uključeno | provjere prije preuzimanja |
| `free_only_wishlist` / `free_only_promos` | isključeno | suženje izbora |
| `free_reload_search` / `free_reload_details` / `free_reload_auto_skips` / `free_reload_manual_skips` | uključeno / uključeno / uključeno / isključeno | Dijalog 🔄 za ponovno učitavanje: što se briše (zadnji se izbor pamti) |
| `free_window_limit` / `free_window_minutes` / `free_cooldown_minutes` | 30 / 90 / 91 | Steamovo ograničenje aktivacija |
| `free_random_checks` | 2 | nasumični paketi koji odlučuju nakon odbijanja, 0 = dok jedan ne prođe |
| `free_request_delay` | 1.5 | sekunde između upita |
| `free_include_playtests` / `free_playtest_request` | isključeno / isključeno | testiranja (playtest) kao vrsta; zatraži pristup zatvorenima |
| `free_min_rating` / `free_min_reviews` / `free_keep_unrated` / `free_rating_from_base` | 0 / 0 / isključeno / uključeno | najmanja ocjena u %, najmanji broj recenzija, zadrži naslove bez recenzija, koristi ocjenu osnovne igre |
| `free_tags_include` / `free_tags_exclude` / `free_tags_mode` | – / – / bilo koji | željeni ID-ovi Steam oznaka / neželjeno; `any` ili `all` |
| `free_languages` / `free_languages_mode` / `free_language_audio` / `free_keep_unknown` | – / bilo koji / isključeno / uključeno | Steamovi brojevi jezika; `any` ili `all`, samo s punim zvukom, zadrži naslove bez pojedinosti |
| `free_pause_when_playing` / `free_pause_resume_minutes` | uključeno / 0 | pauziraj preuzimanje dok igraš; dodatne minute nakon zatvaranja igre |
| `free_watch_hours` / `free_watch_claim` | 0 / uključeno | čuvar |
| `free_live` / `free_live_minutes` | uključeno / 5 | čitaj Steamov popis promjena; minute između dvaju pogleda (1–1440) |
| `free_live_first` / `free_live_tell` | sve / sve | što ide naprijed / što se javlja: `all`, `timed` (samo s datumom završetka), `off` |
| `free_live_claim` | isključeno | dodaj pronađeno odmah, čak i dok Besplatni paketi ne rade |
| `free_live_unreleased` / `free_live_recheck_hours` / `free_live_keep_days` | uključeno / 6 / 30 | pamti pakete koji još nisu izašli; ponovno ih pogledaj svakih … sati; zaboravi nalaz nakon … dana |
| `free_live_catalog` | uključeno | upisuj promijenjene igre u katalog Steama (treba `catalog_cache`) |
| `free_dlc` | uključeno | Traži besplatne DLC-ove za svaku igru (2.4.6) |
| `free_dlc_own` | uključeno | I igre koje već imaš (2.4.6) |
| `free_dlc_first` | novo | Na početak reda: `new` = DLC-ovi upravo dodanih igara, `all` = Svi besplatni DLC-ovi, `off` = Ništa, zadrži redoslijed popisa (2.4.6) |
| `free_dlc_claim` | novo | Dodaj bez „Pokreni”: `new` = Odmah nakon što je dodana njihova igra, `all` = Svi, `off` = Nikad, samo dok Besplatni paketi rade (2.4.6) |
| `free_dlc_always` | uključeno | Čak i kad su DLC-ovi gore isključeni (2.4.6) |
| `free_dlc_steam` | isključeno | Otvori u Steamu DLC-ove koje može dodati samo Steam sam (2.4.6) |
| `free_dlc_tell` | uključeno | Javi mi kad se neki pronađu (2.4.6) |
| `free_dlc_days` | 14 | Ponovno pogledaj igru nakon (dana) (2.4.6) |
| `free_dlc_pause_ms` | 1000 | Stanka između dvaju upita (ms) (2.4.6) |
| `pipeline_loop` | uključeno | beskonačna petlja: sljedeći paketi nakon čekanja (ostali koraci lanca uklonjeni su u 1.0.5) |

## Alati
| Ključ | Zadano | Značenje |
|---|---|---|
| `cards_parallel` / `cards_check_minutes` | 4 / 20 | kolekcionarske kartice |
| `cards_order` | fewest_drops | Redoslijed: `fewest_drops` najmanje kartica prvo, `most_drops` najviše kartica prvo, `least_played` najmanje igrano prvo, `most_played` najviše igrano prvo, `name` po nazivu, `appid` po AppID-u, `random` nasumično (1.6.1) |
| `cards_warmup_hours` / `cards_warmup_parallel` | 0 / 20 | Zagrijavanje: najprije zajedno pokreni igre ispod ovoliko sati (0 = isključeno) / Igara istodobno tijekom zagrijavanja (1.6.1) |
| `cards_mode` | `sweep` | Kolekcionarske kartice – Kako: `sweep` = U jednom obilasku (preporučeno) / `all` = Sve istodobno / `own` = Moji vlastiti brojevi (3.0.4) |
| `cards_sweep_hours` | 3.0 | Kolekcionarske kartice – Sati koje igra treba prije toga (3.0.4) |
| `cards_quick_minutes` | 5 | Kolekcionarske kartice – Traži nove kartice svakih (minuta) (3.0.4) |
| `cards_skip_hours` | 6.0 | Kolekcionarske kartice – Sati bez kartice dok druge ne dođu na red (3.0.4) |
| `cards_hold_others` | uključeno | Kolekcionarske kartice – U međuvremenu pauziraj Vrijeme igranja i Postignuća (3.0.4) |
| `cards_tell` | `card` | Kolekcionarske kartice – Poruka na telefon: `card` = za svaku karticu / `game` = za svaku gotovu igru / `end` = samo kad je sve gotovo / `off` = nikad (3.0.4) |
| `cw_on` | isključeno | Čuvar kartica – Samostalno traži otvorene kolekcionarske kartice (3.3.1) |
| `cw_hours` | 12 | Čuvar kartica – Provjeravaj svakih (sati) [1–168] (3.3.1) |
| `cw_do` | `start` | Čuvar kartica – Kad ima otvorenih kartica: `start` = Skupi ih / `tell` = Samo mi javi (3.3.1) |
| `cw_which` | `all` | Čuvar kartica – Koje se kartice broje: `all` = Sve otvorene kartice / `new` = Samo kartice pridošle od zadnje provjere (3.3.1) |
| `cw_only` | isključeno | Čuvar kartica – Skupljaj samo iz igara s novim karticama (3.3.1) |
| `cw_min` | 1 | Čuvar kartica – Pokreni tek od ovoliko otvorenih kartica [1–100] (3.3.1) |
| `cw_busy` | `now` | Čuvar kartica – Ako radi vrijeme igranja ili postignuća: `now` = Svejedno pokreni kartice / `wait` = Čekaj dok ne završe (3.3.1) |
| `cw_refund` | uključeno | Čuvar kartica – Ne diraj igre koje se još mogu vratiti za povrat novca (3.3.1) |
| `cw_desktop` | uključeno | Čuvar kartica – Poruka na ovom računalu (3.3.1) |
| `cw_phone` | uključeno | Čuvar kartica – Poruka na telefon (3.3.1) |
| `market_sell_enabled` | isključeno | Dopusti prodaju (uvijek s pretpregledom i pitanjem) (1.6.1) |
| `market_strategy` | najniža | Pravilo cijene: `lowest` isto kao najjeftinija ponuda, `undercut` malo ispod najjeftinije ponude, `median` medijan zadnjih prodaja, `higher` veće od ponude i medijana (1.6.1) |
| `market_undercut` | 1 | Jeftinije za (centi) (1.6.1) |
| `market_adjust_percent` | 0 | Povisi ili snizi cijenu (%) (1.6.1) |
| `market_min_price` | 0.05 | Najniža cijena koju plaća kupac (1.6.1) |
| `market_review_above` | 2 | Iznad ove cijene samo jedno po jedno (0 = isključeno) (1.6.1) |
| `market_keep_copies` | 1 | Primjeraka svakog predmeta koji ostaju (1.6.1) |
| `market_keep_foil` | uključeno | Nikad ne prodaj sjajne kartice (1.6.1) |
| `market_kinds` | kartica | „Predloži” odabire: `card` Kartica, `foil` Sjajna kartica, `booster` Paket kartica, `background` Pozadina, `emoticon` Emotikon, `gems` Dragulji, `other` Ostalo (1.6.1) |
| `market_exclude` | "" | Nikad ne prodaj predmete ovih igara (AppID-ovi) (1.6.1) |
| `market_daily_items` | 50 | Komada dnevno najviše (0 = bez ograničenja) (1.6.1) |
| `market_daily_value` | 0 | Iznos dnevno najviše (0 = bez ograničenja) (1.6.1) |
| `market_price_pause` | 4 | Stanka između cijena (sekunde) (1.6.1) |
| `market_sell_pause` | 10 | Stanka između prodaja (sekunde) (1.6.1) |
| `market_sell_block` | 0 | Dulja stanka nakon toliko predmeta (0 = nikad) (3.2.5) |
| `market_sell_rest` | 5 | Duljina te stanke (minuta) (3.2.5) |
| `market_sell_waiting` | 0 | Čekaj dok je toliko ponuda nepotvrđeno (0 = ne provjeravaj) (3.2.5) |
| `market_sell_order` | `list` | Redoslijed prodaje: `list` = kao na popisu, `dear` = najskuplje prvo, `cheap` = najjeftinije prvo, `game` = igra po igra (3.2.5) |
| `market_backoff_minutes` | 5 | Čekaj nakon „previše zahtjeva” (minute) (1.6.1) |
| `market_price_hours` | 12 | Koristi cijenu (sati) (1.6.1) |
| `market_currency` | 3 | Valuta dok je novčanik nepoznat (1.6.1) |
| `market_destroy_enabled` | isključeno | Dopusti dragulje, značke i pakete kartica (ne može se poništiti) (1.6.1) |
| `market_orders_with_prices` | isključeno | „Dohvati cijene” pita i za najviši nalog za kupnju (1.8.9) |
| `market_order_min_percent` | 70 | Prodaj nalogu za kupnju tek od ovog udjela najjeftinije ponude (%, 0 = uvijek) (1.8.9) |
| `market_order_levels` | 1 | Koliko se razina cijena naloga za kupnju koristi (1.8.9) |
| `market_reprice_raise` | uključeno | Nove cijene smiju biti i više (1.8.9) |
| `market_reprice_max_drop` | 50 | Nikad ne snizi cijenu za više od (%) (1.8.9) |
| `market_reprice_min_change` | 1 | Ne diraj manje promjene cijene (centi) (1.8.9) |
| `market_reprice_min_days` | 0 | Samo ponude stare barem toliko dana (1.8.9) |
| `market_booster_keep` | 0 | Paketa kartica po igri koji ostaju zatvoreni (1.8.9) |
| `market_booster_gems_keep` | 0 | Dragulji koji se čuvaju (1.8.9) |
| `market_booster_untradable` | isključeno | Koristi i dragulje od kojih nastaje paket koji se ne može razmijeniti (1.8.9) |
| `market_booster_max` | 10 | Paketa kartica napravljenih odjednom najviše (0 = bez ograničenja) (1.8.9) |
| `market_trade_bot` | uključeno | Prikaži kartice koje nedostaju kod bota za razmjenu (SteamCardExchange) (1.9.1) |
| `market_trade_filter` | sve | Popis znački pokazuje: `all` sve značke, `some` samo s karticama kod bota za razmjenu, `complete` samo ako bot za razmjenu ima sve kartice koje nedostaju (1.9.1) |
| `market_trade_max_missing` | 0 | S ovim filtrom: najviše kartica koje nedostaju (0 = bilo koliko) (1.9.1) |
| `market_trade_max_credits` | 0 | S ovim filtrom: najviše bodova po kartici (0 = bilo koliko) (1.9.1) |
| `market_trade_auto` | isključeno | Pitaj bota za razmjenu kad god se učitaju značke (1.9.1) |
| `market_trade_details` | uključeno | „Kartice koje nedostaju” čita i stranicu te igre kod bota za razmjenu (1.9.1) |
| `market_trade_hours` | 6 | Koristi zalihu bota za razmjenu (sati) (1.9.1) |
| `inventory_filter` | {} | Filtar (1.9.3) |
| `inventory_protect` | [] | Zaštiti / makni zaštitu (1.9.3) |
| `inventory_kinds` | card, foil, booster, background, emoticon, other | „Prodaj sve” uključuje (1.9.3) |
| `inventory_keep_copies` | 0 | Primjeraka svakog predmeta koji ostaju (1.9.3) |
| `inventory_keep_foil` | isključeno | Nikad ne prodaj sjajne kartice (1.9.3) |
| `inventory_min_price` | 0.03 | Najniža cijena koju plaća kupac (1.9.3) |
| `inventory_review_above` | 2.0 | Iznad ove cijene samo jedno po jedno (0 = isključeno) (1.9.3) |
| `inventory_daily_items` | 0 | Komada dnevno najviše (0 = bez ograničenja) (1.9.3) |
| `inventory_daily_value` | 0.0 | Iznos dnevno najviše (0 = bez ograničenja) (1.9.3) |
| `inventory_fresh_hours` | 6 | Prije prodaje ponovno pitaj za cijene starije od (sati) (1.9.3) |
| `inventory_autoload` | uključeno | Učitaj inventar kad se otvori ova stranica (1.9.3) |
| `inventory_autoprice` | isključeno | Dohvati cijene odmah nakon učitavanja (1.9.3) |
| `inventory_skip_games` | "" | Ne učitavaj inventare ovih igara (AppID-ovi) (1.9.3) |
| `inventory_load_pause` | 3.0 | Stanka između dvaju inventara (sekunde) (1.9.3) |
| `inventory_double` | market | Dvostruki klik (1.9.3) |
| `inventory_columns` | name, game, kind, count, net, total, state | Stupci (1.9.3) |
| `inventory_old_prices` | uključeno | Nastavi prikazivati stare cijene (sivo) dok ne stignu nove (2.3.8) |
| `inventory_worth` | uključeno | Jednom dnevno zapiši koliko vrijedi inventar (2.3.8) |
| `inventory_history_auto` | isključeno | Učitaj povijest cijena zajedno s cijenama (jedno pitanje više po predmetu) (2.3.8) |
| `inventory_update_days` | 1 | Moji predmeti (sadržaj i cijene) (2.4.4) |
| `inventory_history_hours` | 168 | Ponovno pitaj za povijest cijena nakon (sati) (2.3.8) |
| `inventory_history_days` | 0 | Koliko dana povijesti čuvati po predmetu (0 = sve) (2.3.8) |
| `inventory_log_keep` | isključeno | Koliko dugo čuvati (2.4.0) |
| `inventory_log_own_days` | 60 | Vlastiti broj dana (stariji zapisi se brišu) (2.4.0) |
| `inventory_log_counts` | uključeno | Zapiši kad se promijeni broj komada (2.4.0) |
| `inventory_log_prices` | uključeno | Zapiši kad se promijeni cijena (2.4.0) |
| `inventory_log_step` | promjena | Koliko pomno pratiti cijene (2.4.0) |
| `inventory_log_auto_hours` | 24 | Samo čitaj inventar svakih … sati (0 = samo kad pritisneš Učitaj) (2.4.0) |
| `inventory_log_auto_prices` | isključeno | Tada pitaj i za cijene (jedno pitanje po predmetu) (2.4.0) |
| `inventory_log_items` | {} | Zadrži ovaj predmet (2.4.0) |
| `wishlist_check_hours` / `wishlist_min_discount` / `wishlist_max_price` / `wishlist_country` | 0 / 50 / 0 / auto | alarm za ponude |
| `wp_scope` | `all` | Popis želja i alarm za ponude – Javi mi za: `all` = svim igrama s popisa želja / `own` = samo igrama s vlastitom željenom cijenom (3.3.3) |
| `wp_low` | `off` | Popis želja i alarm za ponude – Sve igre: i po najnižoj cijeni: `off` = ne / `match` = kad je dosegnuta / `new` = samo kad je nadmašena (3.3.3) |
| `wp_ends` | 0 | Popis želja i alarm za ponude – Podsjeti me … sati prije kraja ponude (0 = ne) [0–168] (3.3.3) |
| `wp_desktop` | uključeno | Popis želja i alarm za ponude – Poruka na ovom računalu (3.3.3) |
| `wp_phone` | uključeno | Popis želja i alarm za ponude – Poruka na telefon (3.3.3) |
| `savegame_dir` / `savegame_keep` | mapa s podacima / 10 | spremljene igre |
| `asv_on` | isključeno | Automatski kopiraj spremljene igre – Napravi kopiju nakon igranja (3.3.4) |
| `asv_keep` | 5 | Automatski kopiraj spremljene igre – Automatskih kopija po igri (0 = sve) [0–999] (3.3.4) |
| `asv_scope` | `all` | Automatski kopiraj spremljene igre – Koje igre: `all` = Sve koje igram / `only` = Samo one na popisu / `except` = Sve osim onih na popisu (3.3.4) |
| `asv_games` | `[]` | Automatski kopiraj spremljene igre – Popis igara (AppID-ovi) (3.3.4) |
| `asv_wait` | 20 | Automatski kopiraj spremljene igre – Sekundi čekanja nakon završetka igre [5–600] (3.3.4) |
| `asv_start` | isključeno | Automatski kopiraj spremljene igre – Napravi kopiju i pri pokretanju igre (3.3.4) |
| `asv_every` | 0 | Automatski kopiraj spremljene igre – I tijekom igranja, svakih … minuta (0 = ne) [0–240] (3.3.4) |
| `asv_min` | 0 | Automatski kopiraj spremljene igre – Tek nakon najmanje … minuta igranja [0–120] (3.3.4) |
| `asv_days` | 0 | Automatski kopiraj spremljene igre – Izbriši automatske kopije nakon … dana (0 = nikad) [0–3650] (3.3.4) |
| `asv_max_mb` | 500 | Automatski kopiraj spremljene igre – Izostavi igre sa spremljenim igrama većim od … MB [1–100000] (3.3.4) |
| `asv_total_mb` | 0 | Automatski kopiraj spremljene igre – Prostor za sve automatske kopije zajedno u MB (0 = bez ograničenja) [0–10000000] (3.3.4) |
| `asv_tell` | `trouble` | Automatski kopiraj spremljene igre – Poruke o automatskim kopijama: `trouble` = Samo kad nešto pođe po zlu / `all` = Nakon svake kopije / `none` = Nikad (3.3.4) |
| `asv_desktop` | uključeno | Automatski kopiraj spremljene igre – Poruka na ovom računalu (3.3.4) |
| `asv_phone` | uključeno | Automatski kopiraj spremljene igre – Poruka na telefon (3.3.4) |
| `lv_on` | isključeno | Steam razina – Redovito gledaj moju razinu (3.3.5) |
| `lv_hours` | 12 | Steam razina – Provjeravaj svakih (sati) [1–168] (3.3.5) |
| `lv_goal` | `next` | Steam razina – Cilj: `next` = Sljedeća razina / `ten` = Sljedeća puna desetica (novi izlog) / `own` = Vlastita razina (3.3.5) |
| `lv_own` | 100 | Steam razina – Moj cilj: razina [1–5000] (3.3.5) |
| `lv_badge` | 5 | Steam razina – Izrađuj značke do ove razine [1–5] (3.3.5) |
| `lv_foil` | isključeno | Steam razina – I sjajne značke (skupo) (3.3.5) |
| `lv_skip_drops` | uključeno | Steam razina – Izostavi igre koje još besplatno daju kartice (3.3.5) |
| `lv_step` | 0 | Steam razina – Najviše za jednu razinu značke (0 = bez ograničenja) [0–1000] (3.3.5) |
| `lv_budget` | 0 | Steam razina – Najviše ukupno (0 = bez ograničenja) [0–100000] (3.3.5) |
| `lv_sets` | 10 | Steam razina – Izračunaj toliko skupova odjednom [1–200] (3.3.5) |
| `lv_tell` | `up` | Steam razina – Javi mi: `up` = Pri svakoj novoj razini / `goal` = Samo kad je dosegnut moj vlastiti cilj / `none` = Nikad (3.3.5) |
| `lv_desktop` | uključeno | Steam razina – Poruka na ovom računalu (3.3.5) |
| `lv_phone` | uključeno | Steam razina – Poruka na telefon (3.3.5) |
| `sc_on` | isključeno | Steam provjera – Redovito provjeravaj Steam (3.3.7) |
| `sc_tell` | `changed` | Steam provjera – Javi mi za: `changed` = Samo kad je Steam nešto promijenio / `all` = I za isteklu prijavu, pogrešan ključ ili kvar / `none` = Nikad (3.3.7) |
| `sc_hours` | 24 | Steam provjera – Provjeravaj svakih (sati) [1–336] (3.3.7) |
| `sc_sure` | 2 | Steam provjera – Javi tek nakon toliko pogleda zaredom [1–5] (3.3.7) |
| `sc_well` | uključeno | Steam provjera – Javi i kad opet radi (3.3.7) |
| `sc_pause` | 1 | Steam provjera – Stanka između dva pitanja (sekundi) [0.5–30] (3.3.7) |
| `sc_slow` | 10 | Steam provjera – Odgovor se smatra sporim od (sekundi, 0 = nikad) [0–60] (3.3.7) |
| `sc_probes` | `all` | Steam provjera – Što pitati Steam: `price` = Cijene u trgovini / `dlcs` = DLC-ovi jedne igre (3.4.9) / `details` = Pojedinosti jedne igre / `page` = Stranica igre u trgovini / `search` = Traženje besplatnih igara / `tags` = Nazivi oznaka / `rare` = Koliko su postignuća rijetka / `sets` = Popis postignuća sa skupovima / `news` = Novosti jedne igre / `players` = Koliko ljudi igra neku igru (3.5.2) / `mods` = Verzije modova iz Radionice (3.5.9) / `servers` = Popis Steamovih poslužitelja / `market` = Cijene na tržištu / `library` = Tvoje igre i njihovi sati / `counts` = Tvoja postignuća po igri / `trophies` = Koliko su tvoja postignuća rijetka (3.4.3) / `level` = Tvoja razina i značke / `profile` = Tvoj profil / `wishes` = Tvoj popis želja / `friends` = Tvoj popis prijatelja / `owned` = Što tvoj račun posjeduje / `licences` = Tvoje licencije / `history` = Tvoja povijest kupnji / `cloud` = Datoteke u Steam Cloudu (3.5.3) / `badges` = Tvoja stranica znački s karticama / `inventory` = Tvoj inventar / `wallet` = Valuta i naknade tvojeg novčanika / `listings` = Tvoje ponude na tržištu / `boosters` = Stranica za izradu paketa kartica / `family` = Tvoja Steam obitelj / `devices` = Uređaji prijavljeni na Steam (3.3.7) |
| `sc_desktop` | uključeno | Steam provjera – Poruka na ovom računalu (3.3.7) |
| `sc_phone` | uključeno | Steam provjera – Poruka na telefon (3.3.7) |
| `ssg_on` | isključeno | Automatski kopiraj snimke zaslona – Automatski kopiraj nove snimke zaslona (3.3.8) |
| `ssg_dir` | `""` | Automatski kopiraj snimke zaslona – Mapa za kopije. Prazno = „Steam-Screenshots” u tvojim slikama. Ako odabereš mapu koju tvoj oblak sinkronizira, na primjer Proton Drive ili OneDrive, slike ondje stižu same. (3.3.8) |
| `ssg_layout` | `game` | Automatski kopiraj snimke zaslona – Kako se kopije razvrstavaju: `game` = Jedna mapa po igri / `game_year` = Igra, zatim godina / `year_game` = Godina, zatim igra / `month` = Jedna mapa po mjesecu / `flat` = Sve u jednoj mapi (3.3.8) |
| `ssg_scope` | `all` | Automatski kopiraj snimke zaslona – Koje igre: `all` = Sve koje igram / `only` = Samo one na popisu / `except` = Sve osim onih na popisu (3.3.8) |
| `ssg_games` | `[]` | Automatski kopiraj snimke zaslona – Popis igara (AppID-ovi) (3.3.8) |
| `ssg_play` | uključeno | Automatski kopiraj snimke zaslona – Pogledaj kad prestanem igrati igru (3.3.8) |
| `ssg_wait` | 10 | Automatski kopiraj snimke zaslona – Sekundi čekanja nakon završetka igre [5–600] (3.3.8) |
| `ssg_every` | 60 | Automatski kopiraj snimke zaslona – Gledaj i svakih … minuta (0 = ne) [0–1440] (3.3.8) |
| `ssg_start` | uključeno | Automatski kopiraj snimke zaslona – Pogledaj i nakon pokretanja programa (3.3.8) |
| `ssg_past` | uključeno | Automatski kopiraj snimke zaslona – Kopiraj i starije slike (3.3.8) |
| `ssg_readable` | uključeno | Automatski kopiraj snimke zaslona – Imenuj datoteke po igri i datumu (3.3.8) |
| `ssg_hidden` | isključeno | Automatski kopiraj snimke zaslona – Kopiraj i slike skrivenih igara (3.3.8) |
| `ssg_accounts` | isključeno | Automatski kopiraj snimke zaslona – Slike svih Steam računa na ovom računalu (3.3.8) |
| `ssg_free_mb` | 1000 | Automatski kopiraj snimke zaslona – Ostavi na disku slobodno najmanje … MB (0 = ne provjeravaj) [0–1000000] (3.3.8) |
| `ssg_tell` | `trouble` | Automatski kopiraj snimke zaslona – Poruke o kopiranim snimkama zaslona: `trouble` = Samo kad nešto pođe po zlu / `all` = Svaki put kad je nešto kopirano / `none` = Nikad (3.3.8) |
| `ssg_desktop` | uključeno | Automatski kopiraj snimke zaslona – Poruka na ovom računalu (3.3.8) |
| `ssg_phone` | uključeno | Automatski kopiraj snimke zaslona – Poruka na telefon (3.3.8) |
| `room_on` | isključeno | Oslobodi prostor na punim diskovima – Prati diskove i javi mi kad je koji gotovo pun (3.4.0) |
| `room_mode` | `gb` | Oslobodi prostor na punim diskovima – Disk se smatra gotovo punim: `gb` = ispod određenog broja GB / `percent` = ispod određenog udjela diska (3.4.0) |
| `room_gb` | 50 | Oslobodi prostor na punim diskovima – Javi mi ispod … GB slobodnog [1–100000] (3.4.0) |
| `room_percent` | 10 | Oslobodi prostor na punim diskovima – Javi mi ispod … posto slobodnog [1–90] (3.4.0) |
| `room_goal` | 100 | Oslobodi prostor na punim diskovima – Toliko GB na kraju treba biti slobodno [1–100000]. Program označava samo onoliko igara koliko je za to potrebno. Na malim diskovima traži najviše 90 posto. (3.4.0) |
| `room_order` | `mix` | Oslobodi prostor na punim diskovima – Najprije predlaži: `mix` = Velike i dugo neigrane / `old` = Najdulje neigrane / `size` = Najveće / `hours` = One s najmanje vlastitih sati (3.4.0) |
| `room_real` | uključeno | Oslobodi prostor na punim diskovima – Najprije oduzmi moje idlanje. Mogu se oduzeti samo prolazi koje je zabilježio ovaj program. Bez toga se igra idlana jučer računa kao igrana jučer. (3.4.0) |
| `room_rest` | 90 | Oslobodi prostor na punim diskovima – Igre stvarno igrane u zadnjih … dana ostaju (0 = nije važno) [0–3650] (3.4.0) |
| `room_fresh` | 14 | Oslobodi prostor na punim diskovima – Neisprobane igre ostaju … dana nakon instalacije ili ažuriranja [0–365] (3.4.0) |
| `room_hours` | 0 | Oslobodi prostor na punim diskovima – Igre s … vlastitih sati ili više ostaju (0 = nije važno) [0–100000] (3.4.0) |
| `room_min_mb` | 1000 | Oslobodi prostor na punim diskovima – Ne predlaži igre ispod … MB [0–1000000] (3.4.0) |
| `room_leftovers` | uključeno | Oslobodi prostor na punim diskovima – Najprije broji ono što je Steam zaboravio. Međuspremnik shadera, datoteke iz Radionice i preuzimanja igara koje više nisu instalirane. Pod „Ostaci” idu u koš za smeće, pa treba otići manje igara. (3.4.0) |
| `room_never` | `[]` | Oslobodi prostor na punim diskovima – Nikad ne predlaži ove igre. AppID-ovi, odvojeni zarezima. Popis u prozoru i aplikacija za telefon imaju za to gumb. (3.4.0) |
| `room_skip` | `""` | Oslobodi prostor na punim diskovima – Ostavi ove diskove na miru. Na primjer D: ili /media/games, više njih odvojeno točkom sa zarezom. (3.4.0) |
| `room_every` | 60 | Oslobodi prostor na punim diskovima – Pogledaj svakih … minuta [5–1440] (3.4.0) |
| `room_again` | 7 | Oslobodi prostor na punim diskovima – Podsjeti me ponovno nakon … dana (0 = samo jednom) [0–365] (3.4.0) |
| `room_desktop` | uključeno | Oslobodi prostor na punim diskovima – Poruka na ovom računalu (3.4.0) |
| `room_phone` | uključeno | Oslobodi prostor na punim diskovima – Poruka na telefon (3.4.0) |
| `diary_on` | uključeno | Dnevnik igranja – Vodi dnevnik (3.4.1) |
| `diary_min` | 3 | Dnevnik igranja – Kraće sesije ne broje se (minuta) [0–120] (3.4.1) |
| `diary_gap` | 10 | Dnevnik igranja – Stanka do … minuta još je ista sesija [0–240]. Za ponovno pokretanje ili rušenje. Sama stanka ne broji se kao igranje. (3.4.1) |
| `diary_break` | 0 | Dnevnik igranja – Podsjeti me na odmor nakon … minuta (0 = nikad) [0–1440] (3.4.1) |
| `diary_limit` | 0 | Dnevnik igranja – Javi mi kad u jednom danu odigram … minuta (0 = nikad) [0–1440] (3.4.1) |
| `diary_report` | `none` | Dnevnik igranja – Pošalji sažetak: `none` = Nikad / `week` = Svaki tjedan, ponedjeljkom / `month` = Svaki mjesec, prvog u mjesecu (3.4.1) |
| `diary_max` | 24 | Dnevnik igranja – Duže sesije ne broje se (sati) [0–168]. Netko je zaboravio zatvoriti igru. 0 = broji se svaka sesija. (3.4.1) |
| `diary_day` | 0 | Dnevnik igranja – Dan počinje u … sati [0–12]. S 5 noć igranja do četiri pripada prethodnoj večeri. (3.4.1) |
| `diary_never` | `[]` | Dnevnik igranja – Ne ide u dnevnik. AppID-ovi odvojeni zarezima: na primjer programi sa Steama koji rade cijeli dan. (3.4.1) |
| `diary_keep` | 0 | Dnevnik igranja – Zaboravi sesije nakon … dana [0–36500]. 0 = zadrži ih zauvijek. Ono što je zaboravljeno ne može se vratiti. (3.4.1) |
| `diary_break_again` | 30 | Dnevnik igranja – … i ponovno svakih … minuta (0 = samo jednom) [0–1440] (3.4.1) |
| `diary_hour` | 9 | Dnevnik igranja – Sažetak ne prije … sati [0–23] (3.4.1) |
| `diary_desktop` | uključeno | Dnevnik igranja – Poruka na ovom računalu (3.4.1) |
| `diary_phone` | uključeno | Dnevnik igranja – Poruka na telefon (3.4.1) |
| `trophy_own` | isključeno | Ormar s trofejima – Samo igre bez pomoći ovog programa. Izostavlja svaku igru u kojoj je način Postignuća ikad radio ili koju je dovršio, koliko ovaj program pamti. (3.4.3) |
| `trophy_on` | isključeno | Ormar s trofejima – Traži nova automatski (3.4.3) |
| `trophy_hours` | 24 | Ormar s trofejima – Pogledaj svakih … sati [1–336] (3.4.3) |
| `trophy_tell` | `none` | Ormar s trofejima – Javi kad stigne neko rijetko: `none` = Nikad / `own` = Samo igre bez pomoći ovog programa / `all` = Sve igre (3.4.3) |
| `trophy_rare` | 5 | Ormar s trofejima – Rijetko za poruku: do … % igrača [0.1–50] (3.4.3) |
| `trophy_secret` | uključeno | Ormar s trofejima – Prikaži tekst skrivenih postignuća (3.4.3) |
| `trophy_zero` | uključeno | Ormar s trofejima – Računaj postignuća na 0,0 %. Steam piše 0,0 % i kad je postignuće potpuno novo ili su njegovi brojevi pokvareni. (3.4.3) |
| `trophy_per_game` | 0 | Ormar s trofejima – Najviše … iz svake igre na popisu [0–50]. 0 = 50 najrjeđih iz svake igre. Zbrojevi uvijek računaju sva. (3.4.3) |
| `trophy_most` | 0 | Ormar s trofejima – Izostavi igre s više od … postignuća [0–10000]. 0 = bez ograničenja. Neke igre dijele tisuće njih ni za što. (3.4.3) |
| `trophy_skip` | `[]` | Ormar s trofejima – Izostavi ove igre. AppID-ovi odvojeni zarezima. Ne računaju se ni na popisu ni u zbrojevima. (3.4.3) |
| `trophy_days` | 30 | Ormar s trofejima – Ponovno pročitaj postotke nakon … dana [1–365]. U međuvremenu se pita samo za igre s novim postignućima. To u velikoj biblioteci štedi mnogo čekanja i Steamu i tebi. (3.4.3) |
| `trophy_batch` | 50 | Ormar s trofejima – Igara po pitanju Steamu [5–100] (3.4.3) |
| `trophy_pause` | 1 | Ormar s trofejima – Stanka između dva pitanja, sekundi [0.5–30] (3.4.3) |
| `trophy_desktop` | uključeno | Ormar s trofejima – Poruka na ovom računalu (3.4.3) |
| `trophy_phone` | uključeno | Ormar s trofejima – Poruka na telefon (3.4.3) |
| `pile_on` | uključeno | Gomila srama – Drži gomilu na oku. Gleda nekoliko puta dnevno i jednom dnevno bilježi koliko je gomila visoka, za grafikon i poruke. Steam se za to ništa ne pita. (3.4.4) |
| `pile_touch` | 15 | Gomila srama – Stvarno igrano manje od … minuta = nikad dotaknuto [0–600] (3.4.4) |
| `pile_rest` | 60 | Gomila srama – Ostalo ležati nakon … dana bez igranja [1–3650] (3.4.4) |
| `pile_time` | `main` | Gomila srama – Koje se vrijeme prelaska broji: `main` = Priča (preporučeno) / `extra` = Priča s dodacima / `full` = Sve (100 %). Ako nedostaje, koristi se najbliže drugo. Tvoja vlastita vremena uvijek imaju prednost. (3.4.4) |
| `pile_done` | 100 | Gomila srama – Prijeđeno od … % vremena prelaska [10–500]. Steam ne kaže jesu li završni naslovi viđeni, pa se računa po satima. Ako kod neke igre nije točno, postavi je ručno na popisu. (3.4.4) |
| `pile_full` | uključeno | Gomila srama – Sva postignuća = savladano. Samo ako su otključana vlastitim igranjem. Igre u kojima je postignuća otključao ovaj program se ne broje, kao ni igre koje se nikad nisu igrale. (3.4.4) |
| `pile_guess` | 0 | Gomila srama – Igre bez poznatog vremena: pretpostavi … sati (0 = ostavi otvoreno) [0–1000]. Koristi se za preostalo vrijeme i za „prijeđeno”. Takva su vremena označena s ~. (3.4.4) |
| `pile_igdb` | uključeno | Gomila srama – Pitaj IGDB za vremena koja nedostaju. Samo s tvojim vlastitim besplatnim IGDB ključem, istim kao za vremena prelaska u biblioteci. Bez njega se broje samo spremljena i vlastita vremena. (3.4.4) |
| `pile_going` | uključeno | Gomila srama – I igre koje upravo igram su na gomili (3.4.4) |
| `pile_free` | isključeno | Gomila srama – Računaj besplatne igre (3.4.4) |
| `pile_family` | isključeno | Gomila srama – Računaj igre posuđene iz Steam obitelji (3.4.4) |
| `pile_never` | `[]` | Gomila srama – Nije na gomili. AppID-ovi, odvojeni zarezima: npr. testovi brzine i alati. (3.4.4) |
| `pile_order` | `near` | Gomila srama – Što prijeći sljedeće: `near` = Najdalje odmaklo prvo / `short` = Najmanje preostalog vremena prvo / `old` = Najdulje čeka prvo / `long` = Najviše preostalog vremena prvo (3.4.4) |
| `pile_next_max` | 0 | Gomila srama – Predlaži samo igre s najviše … preostalih sati (0 = bilo koliko) [0–10000] (3.4.4) |
| `pile_pace` | 0 | Gomila srama – Igram … sati tjedno (0 = izračunaj) [0–168]. Izračunato iz tvojeg dnevnika igranja ili iz zadnja dva tjedna na Steamu dok je dnevnik mlad. Idlanje nije igranje. (3.4.4) |
| `pile_pace_days` | 30 | Gomila srama – Izračunaj iz zadnjih … dana [7–365] (3.4.4) |
| `pile_cheer` | isključeno | Gomila srama – Javi mi kad je igra prijeđena (3.4.4) |
| `pile_report` | `none` | Gomila srama – Pošalji sažetak: `none` = Nikad / `week` = Svaki tjedan, ponedjeljkom / `month` = Svaki mjesec, prvog u mjesecu (3.4.4) |
| `pile_hour` | 9 | Gomila srama – Sažetak ne prije … sati [0–23] (3.4.4) |
| `pile_desktop` | uključeno | Gomila srama – Poruka na ovom računalu (3.4.4) |
| `pile_phone` | uključeno | Gomila srama – Poruka na telefon (3.4.4) |
| `gone_on` | uključeno | Više se ne prodaje – Samo prati trgovinu. Samo se tada zna dan kad igra nestane. Za svakih 200 igara treba jedno pitanje Steamu, bez ključa i bez prijave. (3.4.7) |
| `gone_tell` | `none` | Više se ne prodaje – Pošalji poruku: `none` = Nikad / `gone` = Kad igra nestane / `both` = Kad neka nestane ili se vrati (3.4.7) |
| `gone_order` | `newest` | Više se ne prodaje – Redoslijed popisa: `newest` = Zadnje nestalo dolazi prvo / `name` = Po nazivu / `hours` = Najviše igrano prvo (3.4.7) |
| `gone_wishes` | isključeno | Više se ne prodaje – Prati i moj popis želja. Što ondje nestane, više uopće ne možeš kupiti od Steama. Takve su igre na popisu označene srcem. (3.4.7) |
| `gone_elsewhere` | uključeno | Više se ne prodaje – Provjeri prodaje li se još u drugoj zemlji. Pita trgovinu SAD-a za igre koje nedostaju (u SAD-u britansku). Što se ondje prodaje, navodi se kao „nije u tvojoj zemlji”. Tvoja je zemlja ona postavljena za popis želja. (3.4.7) |
| `gone_apps` / `gone_tools` | isključeno / isključeno | Više se ne prodaje – I programi / I alati (4.0.6) |
| `gone_demos` | isključeno | Više se ne prodaje – I demoverzije i probne verzije. Same se nikad nisu prodavale. Kad stranica u trgovini nestane, samo naziv otkriva što je to bilo, na primjer „Playtest” ili „Demo”. (4.0.6) |
| `gone_family` | isključeno | Više se ne prodaje – Računaj igre posuđene iz Steam obitelji (3.4.7) |
| `gone_sure` | 12 | Više se ne prodaje – Pogledaj drugi put nakon … sati prije nego što se broji [0–72]. Steam trgovina tu i tamo ima loš dan. 0 = vrijedi prvi pogled. (3.4.7) |
| `gone_hours` | 24 | Više se ne prodaje – Pogledaj svakih … sati [6–336] (3.4.7) |
| `gone_batch` | 200 | Više se ne prodaje – Igara po pitanju Steamu [20–200] (3.4.7) |
| `gone_pause` | 2 | Više se ne prodaje – Stanka između dva pitanja, sekundi [0.5–30] (3.4.7) |
| `gone_skip` | `[]` | Više se ne prodaje – Izostavi ove igre. AppID-ovi odvojeni zarezima. Ne računaju se ni na popisu ni u zbrojevima. (3.4.7) |
| `gone_desktop` | uključeno | Više se ne prodaje – Poruka na ovom računalu (3.4.7) |
| `gone_phone` | uključeno | Više se ne prodaje – Poruka na telefon (3.4.7) |
| `addon_on` | uključeno | DLC-ovi tvojih igara – Samostalno održavaj cijene ažurnima. Jedan upit Steamu na svakih 200 igara i svakih 200 DLC-ova, bez ključa i bez prijave. (3.4.9) |
| `addon_tell` | `none` | DLC-ovi tvojih igara – Pošalji poruku: `none` = Nikad / `sale` = Kad je DLC koji nedostaje na popustu / `new` = Kad se pojavi novi DLC / `both` = Oboje (3.4.9) |
| `addon_cut` | 50 | DLC-ovi tvojih igara – Od ovog popusta u % [1–100] (3.4.9) |
| `addon_max` | 0 | DLC-ovi tvojih igara – Samo do ove cijene (0 = bilo koja) [0–1000]. U valuti tvoje trgovine. Vrijedi samo za poruke, popis uvijek prikazuje sve. (3.4.9) |
| `addon_order` | `cut` | DLC-ovi tvojih igara – Redoslijed popisa: `cut` = Najveći popust prvo / `price` = Najjeftinije prvo / `name` = Po nazivu / `game` = Po igri / `newest` = Najnovije izdanje prvo (3.4.9) |
| `addon_games_order` | `near` | DLC-ovi tvojih igara – Redoslijed igara: `near` = Gdje najmanje nedostaje prvo / `cost` = Najjeftinije za upotpuniti prvo / `name` = Po nazivu / `hours` = Najviše igrano prvo (3.4.9) |
| `addon_music` | uključeno | DLC-ovi tvojih igara – Broji i glazbu iz igara (3.4.9) |
| `addon_soon` | isključeno | DLC-ovi tvojih igara – Prikaži i najavljene DLC-ove (3.4.9) |
| `addon_off` | isključeno | DLC-ovi tvojih igara – Prikaži DLC-ove koji se ne mogu kupiti. Nikad se ne broje kao nedostajući jer nitko tako ne može upotpuniti igru. (3.4.9) |
| `addon_family` | isključeno | DLC-ovi tvojih igara – Računaj igre posuđene iz Steam obitelji (3.4.9) |
| `addon_played` | 0 | DLC-ovi tvojih igara – Samo igre s barem … sati [0–10000] (3.4.9) |
| `addon_hours` | 24 | DLC-ovi tvojih igara – Pogledaj svakih … sati [6–336] (3.4.9) |
| `addon_days` | 7 | DLC-ovi tvojih igara – Traži nove DLC-ove svakih … dana [1–90] (3.4.9) |
| `addon_batch` | 200 | DLC-ovi tvojih igara – Igara po pitanju Steamu [20–200] (3.4.9) |
| `addon_pause` | 2 | DLC-ovi tvojih igara – Stanka između dva pitanja, sekundi [0.5–30] (3.4.9) |
| `addon_skip` | `[]` | DLC-ovi tvojih igara – Izostavi ove igre. AppID-ovi igara ili pojedinih DLC-ova, odvojeni zarezima. Ne broje se ni na popisu ni u zbrojevima. (3.4.9) |
| `addon_desktop` | uključeno | DLC-ovi tvojih igara – Poruka na ovom računalu (3.4.9) |
| `addon_phone` | uključeno | DLC-ovi tvojih igara – Poruka na telefon (3.4.9) |
| `lo_on` | uključeno | Opcije pokretanja – Gledaj samo. Čita jednu datoteku na ovom računalu. Steam se ništa ne pita. (3.5.0) |
| `lo_auto` | uključeno | Opcije pokretanja – Zapiši promjene čim se Steam zatvori. Isključeno: čekaju dok ne pritisneš „Zapiši sada”. Steam se zbog ovoga nikad ne zatvara. (3.5.0) |
| `lo_notice` | uključeno | Opcije pokretanja – Zabilježi što je promijenjeno izvan ovog programa. Bez ovoga se ne može vratiti ništa što je Steam zaboravio. (3.5.0) |
| `lo_order` | `name` | Opcije pokretanja – Redoslijed popisa: `name` = Po nazivu / `hours` = Najviše igrano prvo / `changed` = Zadnje promijenjeno dolazi prvo (3.5.0) |
| `lo_minutes` | 60 | Opcije pokretanja – Pogledaj svakih … minuta [5–1440] (3.5.0) |
| `lo_wait` | 10 | Opcije pokretanja – Čekaj … sekundi nakon zatvaranja Steama [0–120] (3.5.0) |
| `lo_hints` | uključeno | Opcije pokretanja – Reci što izgleda kao omaška. Otvoren navodnik, riječ dvaput, nedostaje %command%. Samo savjeti: što igra razumije, zna samo ona. (3.5.0) |
| `lo_tools` | isključeno | Opcije pokretanja – I ono što nije u tvojoj biblioteci. Igre s povratom novca i alati često ostave svoje opcije pokretanja. Steam ovdje navodi samo njihov broj. (3.5.0) |
| `lo_keep` | 365 | Opcije pokretanja – Čuvaj promjene … dana (0 = zauvijek) [0–3650] (3.5.0) |
| `lo_backups` | 10 | Opcije pokretanja – Kopije Steamove datoteke [1–50]. Jedna se radi prije svakog zapisivanja. Kad ih je više, najstarija odlazi. (3.5.0) |
| `lo_desktop` | uključeno | Opcije pokretanja – Poruka na ovom računalu (3.5.0) |
| `lo_templates` | `["-novid -nojoy", "-windowed -noborder", "gamemoderun %command%"]` | Opcije pokretanja – Spremi kao predložak (3.5.0) |
| `players_on` | uključeno | Brojevi igrača – Gledaj samo. Steam po pitanju odgovara za jednu igru. Velika biblioteka zato se pita u malim obrocima kroz cijeli dan, bez ključa i prijave. (3.5.2) |
| `players_hours` | 24 | Brojevi igrača – Pogledaj svakih … sati [3–336] (3.5.2) |
| `players_tell` | `none` | Brojevi igrača – Pošalji poruku: `none` = Nikad / `wake` = Kad se igra budi / `fall` = Kad igra tone u san / `both` = Oboje (3.5.2) |
| `players_order` | `most` | Brojevi igrača – Redoslijed popisa: `most` = Najviše igrača prvo / `least` = Najmanje igrača prvo / `change` = Najveća razlika prvo / `name` = Po nazivu / `hours` = Najviše igrano prvo (3.5.2) |
| `players_tiny` | 20 | Brojevi igrača – Jedva itko: manje od … igrača [2–1000] (3.5.2) |
| `players_big` | 10000 | Brojevi igrača – Gužva: od … igrača [100–1000000] (3.5.2) |
| `players_rise` | 200 | Brojevi igrača – Probudi se: najmanje … % više od uobičajenog [20–5000] (3.5.2) |
| `players_fall` | 70 | Brojevi igrača – Zaspi: najmanje … % manje od uobičajenog [20–95] (3.5.2) |
| `players_least` | 50 | Brojevi igrača – … i barem za toliko igrača [1–100000]. S jednog igrača na četiri inače bi bila navala od 300 %. (3.5.2) |
| `players_days` | 14 | Brojevi igrača – Uobičajeno je sredina zadnjih … dana [3–60]. Program treba tri vlastita dana prije nego što može reći što je za neku igru uobičajeno. (3.5.2) |
| `players_sure` | 3 | Brojevi igrača – Broji se samo ako je i nakon … sati još tako [0–72]. U četiri ujutro svaka je igra tiha. 0 = broji se već prvi pogled. (3.5.2) |
| `players_played` | isključeno | Brojevi igrača – Samo već igrane igre (3.5.2) |
| `players_apps` / `players_tools` / `players_demos` | isključeno / isključeno / isključeno | Brojevi igrača – I programi / I alati / I demoverzije (4.0.6) |
| `players_family` | uključeno | Brojevi igrača – Računaj igre posuđene iz Steam obitelji (3.5.2) |
| `players_skip` | `[]` | Brojevi igrača – Izostavi ove igre. AppID-ovi odvojeni zarezima. Ne računaju se ni na popisu ni u zbrojevima. (3.5.2) |
| `players_batch` | 200 | Brojevi igrača – Igara po provjeri [20–2000]. Automatska provjera pita za toliko igara, sljedeće dolaze 15 minuta poslije. Gumb pita za sve. (3.5.2) |
| `players_pause` | 1.5 | Brojevi igrača – Stanka između dva pitanja, sekundi [0.5–30] (3.5.2) |
| `players_keep` | 60 | Brojevi igrača – Čuvaj brojeve svakog dana … dana [7–365] (3.5.2) |
| `players_desktop` | uključeno | Brojevi igrača – Poruka na ovom računalu (3.5.2) |
| `players_phone` | uključeno | Brojevi igrača – Poruka na telefon (3.5.2) |
| `cl_on` | uključeno | Spremljene igre u Steam Cloudu – Održavaj popis ažurnim. Treba web-prijavu za besplatne pakete i svaki put jedan upit Steamu. (3.5.3) |
| `cl_days` | 3 | Spremljene igre u Steam Cloudu – Provjeravaj svakih … dana [1–90] (3.5.3) |
| `cl_copy` | isključeno | Spremljene igre u Steam Cloudu – Samostalno kopiraj nove i promijenjene datoteke. Prvi put to može potrajati: svaka igra stoji jedan upit, svaka datoteka jedno preuzimanje. (3.5.3) |
| `cl_dir` | `""` | Spremljene igre u Steam Cloudu – Mapa za kopije. Prazno = „Steam-Cloud” u tvojim dokumentima. Svaka igra dobiva vlastitu mapu. (3.5.3) |
| `cl_scope` | `all` | Spremljene igre u Steam Cloudu – Koje igre: `all` = Sve s datotekama u oblaku / `only` = Samo one na popisu / `except` = Sve osim onih na popisu / `absent` = Samo igre koje nisu instalirane na ovom računalu (3.5.3) |
| `cl_games` | `[]` | Spremljene igre u Steam Cloudu – Popis igara (AppID-ovi). Brojevi odvojeni zarezima, na primjer 620, 440. AppID je u adresi stranice trgovine. (3.5.3) |
| `cl_hidden` | isključeno | Spremljene igre u Steam Cloudu – Kopiraj i datoteke skrivenih igara. Njihov bi naziv tada stajao na mapi koju svatko može vidjeti. (3.5.3) |
| `cl_keep` | 3 | Spremljene igre u Steam Cloudu – Koliko starijih verzija svake datoteke zadržati [0–50]. Nalaze se u mapi „_old” te igre. 0 = nova verzija zamjenjuje staru. (3.5.3) |
| `cl_recheck` | 14 | Spremljene igre u Steam Cloudu – Ponovno pogledaj u svaku igru nakon … dana [1–365]. Steamov popis pokazuje samo broj i zaokruženu veličinu. Tako se nalazi datoteka koja se promijenila, a nije narasla. (3.5.3) |
| `cl_file_mb` | 500 | Spremljene igre u Steam Cloudu – Izostavi datoteke veće od … MB [1–10000] (3.5.3) |
| `cl_free_mb` | 1000 | Spremljene igre u Steam Cloudu – Ostavi na disku slobodno najmanje … MB (0 = ne provjeravaj) [0–1000000] (3.5.3) |
| `cl_pause` | 1 | Spremljene igre u Steam Cloudu – Stanka između dva pitanja, sekundi [0.5–30] (3.5.3) |
| `cl_order` | `size` | Spremljene igre u Steam Cloudu – Redoslijed popisa: `size` = Najveće prvo / `name` = Po nazivu / `files` = Najviše datoteka prvo / `copied` = Zadnje kopirane prvo (3.5.3) |
| `cl_tell` | `trouble` | Spremljene igre u Steam Cloudu – Poruke o kopiranim datotekama: `trouble` = Samo kad nešto pođe po zlu / `all` = Svaki put kad je nešto kopirano / `none` = Nikad (3.5.3) |
| `cl_desktop` | uključeno | Spremljene igre u Steam Cloudu – Poruka na ovom računalu (3.5.3) |
| `cl_phone` | uključeno | Spremljene igre u Steam Cloudu – Poruka na telefon (3.5.3) |
| `jot_tell` | `none` | Bilješke o igrama – Podsjeti me: `none` = Nikad / `start` = Kad se igra pokrene / `stop` = Kad se igra završi / `both` = Oboje. Na početku igre pojavljuje se njezina bilješka, a na kraju pitanje gdje je stalo. Igre koje ovaj program idla se ne broje. (3.5.5) |
| `jot_scale` | `stars` | Bilješke o igrama – Ocjene kao: `stars` = Pet zvjezdica, s polovicama / `ten` = 1 do 10 / `hundred` = 1 do 100 (3.5.5) |
| `jot_order` | `changed` | Bilješke o igrama – Redoslijed popisa: `changed` = Zadnje promijenjeno prvo / `name` = Po nazivu / `rating` = Najbolja ocjena prvo / `hours` = Najviše igrano prvo (3.5.5) |
| `jot_pinned` | isključeno | Bilješke o igrama – Podsjećaj samo na prikvačene igre (3.5.5) |
| `jot_known` | isključeno | Bilješke o igrama – Na kraju pitaj samo kad igra već ima bilješku (3.5.5) |
| `jot_after` | 10 | Bilješke o igrama – Pitaj tek nakon toliko minuta igranja [0–600] (3.5.5) |
| `jot_again` | 60 | Bilješke o igrama – Istu bilješku ponovno pokaži najranije nakon … minuta [0–1440] (3.5.5) |
| `jot_show` | 300 | Bilješke o igrama – Znakova bilješke u poruci [20–1000] (3.5.5) |
| `jot_never` | `[]` | Bilješke o igrama – Nikad ne podsjećaj na ove igre (AppID-ovi odvojeni zarezima) (3.5.5) |
| `jot_desktop` | uključeno | Bilješke o igrama – Poruka na ovom računalu (3.5.5) |
| `jot_phone` | isključeno | Bilješke o igrama – Poruka na telefon. Poruka navodi igru i kaže da postoji bilješka. Što u njoj piše, ne navodi se. (3.5.5) |
| `shops_on` | isključeno | Igre iz drugih trgovina – Čitaj popise automatski. Potrebno samo za poruke. Bez toga se datoteke čitaju kad otvoriš stranicu. (3.5.6) |
| `shops_hours` | 24 | Igre iz drugih trgovina – Pogledaj svakih … sati [1–336] (3.5.6) |
| `shops_tell` | `none` | Igre iz drugih trgovina – Pošalji poruku: `none` = Nikad / `double` = Kad neku igru imam dvaput / `wish` = Kad željenu igru već imam drugdje / `both` = Oboje (3.5.6) |
| `shops_order` | `name` | Igre iz drugih trgovina – Redoslijed popisa: `name` = Po nazivu / `shop` = Po trgovini / `hours` = Najviše igrano prvo (3.5.6) |
| `shops_epic` | uključeno | Igre iz drugih trgovina – Epic Games Launcher. Poznaje tvoje instalirane igre, a obično i ostatak tvoje Epic biblioteke. (3.5.6) |
| `shops_galaxy` | uključeno | Igre iz drugih trgovina – GOG Galaxy (3.5.6) |
| `shops_linked` | uključeno | Igre iz drugih trgovina – I ono što je povezano s GOG Galaxyjem. Ako su u Galaxyju povezani Epic, Xbox, Ubisoft ili drugi, navode se i njihove igre. Steam se izostavlja. (3.5.6) |
| `shops_heroic` | uključeno | Igre iz drugih trgovina – Heroic Games Launcher. Poznaje Epic, GOG i Amazon, i na Linuxu i Macu. (3.5.6) |
| `shops_amazon` | uključeno | Igre iz drugih trgovina – Amazon Games (3.5.6) |
| `shops_loose` | uključeno | Igre iz drugih trgovina – Pri usporedbi zanemari izdanje. „Ultimate Edition” ili „GOTY” iza naziva se ne računa. Takva su podudaranja označena s „vjerojatno”. Remasteri ostaju zasebne igre. (3.5.6) |
| `shops_family` | isključeno | Igre iz drugih trgovina – Računaj igre posuđene iz Steam obitelji (3.5.6) |
| `shops_wishes` | uključeno | Igre iz drugih trgovina – Usporedi s mojim Steam popisom želja. Koristi popis želja kako ga je ovaj program zadnji put pročitao, pa se Steam za to ne pita. (3.5.6) |
| `shops_apart` | `[]` | Igre iz drugih trgovina – Nikad ne uspoređuj ove igre. Nazivi odvojeni zarezima, za igre koje se samo slučajno isto zovu. Desni klik na popisu čini isto. (3.5.6) |
| `shops_desktop` | uključeno | Igre iz drugih trgovina – Poruka na ovom računalu (3.5.6) |
| `shops_phone` | uključeno | Igre iz drugih trgovina – Poruka na telefon (3.5.6) |
| `comp_on` | uključeno | Programi za tvoje igre – Samostalno pokreći i zatvaraj programe. Isključeno: ništa se više ne pokreće. Ono što je trenutačno otvoreno ipak se zatvara nakon igre. (3.5.8) |
| `comp_linger` | 15 | Programi za tvoje igre – Čekaj nakon igre (sekundi) [0–600]. Igra koja se sruši ili ponovno pokrene unutar tog vremena ne zatvara programe. (3.5.8) |
| `comp_grace` | 10 | Programi za tvoje igre – Vrijeme za zatvaranje (sekundi) [1–120]. Nakon toga broji se kao nezatvoreno. Prisilno samo ondje gdje je to za program odabrano. (3.5.8) |
| `comp_keep` | 100 | Programi za tvoje igre – Zapisa u povijesti (0 = nijedan) [0–1000] (3.5.8) |
| `comp_tell` | `trouble` | Programi za tvoje igre – Pošalji poruku: `none` = Nikad / `trouble` = Samo kad nešto pođe po zlu / `all` = Svako pokretanje i svaki kraj (3.5.8) |
| `comp_never` | `[]` | Programi za tvoje igre – Igre koje nikad ne pokreću program (AppID-ovi odvojeni zarezima) (3.5.8) |
| `comp_desktop` | uključeno | Programi za tvoje igre – Poruka na ovom računalu (3.5.8) |
| `comp_phone` | isključeno | Programi za tvoje igre – Poruka na telefon (3.5.8) |
| `mods_on` | uključeno | Modovi iz Radionice – Prati moje modove. Jedno pitanje Steamu na 100 modova, bez ključa i bez prijave. (3.5.9) |
| `mods_hours` | 12 | Modovi iz Radionice – Pogledaj svakih … sati [1–336] (3.5.9) |
| `mods_fresh` | 14 | Modovi iz Radionice – Računa se kao nedavno ažurirano … dana [1–365] (3.5.9) |
| `mods_sure` | 6 | Modovi iz Radionice – Nestali mod javi tek nakon … sati [0–72]. Dotad drugi pogled mora reći isto. Neki autori mod samo nakratko sakriju dok rade na njemu. (3.5.9) |
| `mods_skip` | `[]` | Modovi iz Radionice – Izostavi modove ovih igara. Brojevi odvojeni zarezima, na primjer 620, 440. AppID je u adresi stranice trgovine. (3.5.9) |
| `mods_copy` | isključeno | Modovi iz Radionice – Samo kopiraj nove i promijenjene modove. Treba još jednom onoliko mjesta koliko i sami modovi. Popis pokazuje koliko je to. (3.5.9) |
| `mods_dir` | `` | Modovi iz Radionice – Mapa za kopije. Prazno = „Steam-Workshop” u tvojim dokumentima. U njoj mapa za svaku igru, a u toj za svaki mod. (3.5.9) |
| `mods_scope` | `all` | Modovi iz Radionice – Kopiraj modove kojih igara: `all` = Sve igre s modovima / `only` = Samo one na popisu / `except` = Sve osim onih na popisu (3.5.9) |
| `mods_games` | `[]` | Modovi iz Radionice – Popis igara (AppID-ovi). Brojevi odvojeni zarezima, na primjer 620, 440. AppID je u adresi stranice trgovine. (3.5.9) |
| `mods_gone_only` | isključeno | Modovi iz Radionice – Kopiraj samo modove koji su nestali. Štedi mnogo mjesta, ali Steam može biti brži i izbrisati datoteke prije nego što program primijeti. (3.5.9) |
| `mods_hidden` | isključeno | Modovi iz Radionice – Kopiraj i modove skrivenih igara. Njihov bi naziv tada stajao na mapi koju svatko može vidjeti. (3.5.9) |
| `mods_keep` | 1 | Modovi iz Radionice – Starijih verzija svakog moda za čuvanje [0–20]. Leže u mapi „_old” igre: put natrag kad ažuriranje pokvari tvoju spremljenu igru. 0 = nova verzija zamjenjuje staru. (3.5.9) |
| `mods_item_mb` | 5000 | Modovi iz Radionice – Izostavi modove veće od … MB [1–200000] (3.5.9) |
| `mods_free_mb` | 5000 | Modovi iz Radionice – Ostavi na disku slobodno najmanje … MB (0 = ne provjeravaj) [0–1000000] (3.5.9) |
| `mods_order` | `state` | Modovi iz Radionice – Redoslijed popisa: `state` = Prvo ono što treba pažnju / `changed` = Zadnje promijenjeno prvo / `name` = Po nazivu / `game` = Po igri / `size` = Najveće prvo (3.5.9) |
| `mods_tell` | `none` | Modovi iz Radionice – Poruke o modovima: `none` = Nikad / `gone` = Samo kad neki nestane / `update` = Samo o ažuriranjima / `both` = O oboje (3.5.9) |
| `mods_desktop` | uključeno | Modovi iz Radionice – Poruka na ovom računalu (3.5.9) |
| `mods_phone` | uključeno | Modovi iz Radionice – Poruka na telefon (3.5.9) |
| `dl_on` | uključeno | Steamova preuzimanja – Pazi na Steamova preuzimanja. Čita ono što Steam ionako zapisuje na ovom računalu i vodi popis gotovih. Za to se Steam na internetu ništa ne pita. (3.4.6) |
| `dl_yield` | isključeno | Steamova preuzimanja – Idlanje pravi mjesta za preuzimanja. Samo kad Steam zadržava preuzimanje jer se nešto idla. Vrijeme igranja, postignuća i kolekcionarske kartice pauziraju dok se sve ne preuzme, zatim sami nastavljaju. Ako u Steamu dopustiš preuzimanja tijekom igranja, ovo nije potrebno. (3.4.6) |
| `dl_power` | `wait` | Steamova preuzimanja – Preuzimanja i spavanje računala: `off` = Nemaju veze jedno s drugim / `wait` = Računalo ostaje budno dok se sve ne preuzme (preporučeno) / `alone` = … a sama preuzimanja mogu ga nakon toga i isključiti. Što se događa na kraju, biraš pod „Spavanje računala”; dok tamo ništa nije odabrano, računalo samo ostaje budno. Preuzimanja koja su pauzirana ili koja Steam planira za kasnije ne broje se. (3.4.6) |
| `dl_tell` | `none` | Steamova preuzimanja – Javi mi kad je nešto gotovo: `none` = Nikad / `each` = Svaka igra / `all` = Jednom, kad je sve tu (3.4.6) |
| `dl_held` | isključeno | Steamova preuzimanja – Javi mi kad Steam zadržava preuzimanje (3.4.6) |
| `dl_unit` | `bytes` | Steamova preuzimanja – Prikaži brzinu u: `bytes` = MB/s / `bits` = Mbit/s (3.4.6) |
| `dl_held_after` | 10 | Steamova preuzimanja – Djeluj kad je zadržano … minuta [1–1440] (3.4.6) |
| `dl_yield_max` | 120 | Steamova preuzimanja – Pravi mjesta najviše … minuta [5–1440]. Nakon toga idlanje se nastavlja i opet pravi mjesta tek za drugo preuzimanje. Ako se ništa ne preuzima iako je napravljeno mjesta, nastavlja se nakon 15 minuta. (3.4.6) |
| `dl_yield_from` | 0 | Steamova preuzimanja – Pravi mjesta tek od … sati [0–23] (3.4.6) |
| `dl_yield_to` | 0 | Steamova preuzimanja – … do … sati [0–23]. Dvaput isti sat znači cijeli dan. (3.4.6) |
| `dl_every` | 15 | Steamova preuzimanja – Dok je nešto otvoreno: provjeravaj svakih … sekundi [5–600] (3.4.6) |
| `dl_calm` | 60 | Steamova preuzimanja – Inače: provjeravaj svakih … sekundi [10–3600] (3.4.6) |
| `dl_min_mb` | 0 | Steamova preuzimanja – Javljaj mi tek od … MB [0–1000000] (3.4.6) |
| `dl_tools` | isključeno | Steamova preuzimanja – Broji i Steamove vlastite alate (Proton, redistributables) (3.4.6) |
| `dl_never` | `[]` | Steamova preuzimanja – Zanemari ove igre. AppID-ovi odvojeni zarezima. Ne prikazuju se, ne javljaju se i idlanje im ne pravi mjesta. (3.4.6) |
| `dl_keep` | 365 | Steamova preuzimanja – Čuvaj popis … dana (0 = zauvijek) [0–3650] (3.4.6) |
| `dl_desktop` | uključeno | Steamova preuzimanja – Poruka na ovom računalu (3.4.6) |
| `dl_phone` | uključeno | Steamova preuzimanja – Poruka na telefon (3.4.6) |
| `savegame_ludusavi`, `savegame_ludusavi_scope`, `_save` / `_config` / `_untagged` / `_other_os` / `_proton` / `_registry` / `_cloud`, `_max_files` / `_max_mb`, `_extra_roots`, `_url` | true, library, true/true/true/false/true/true/true, 20000/4096, [], "" | spremljene igre (Ludusavi, 1.3.9) |
| `savegame_nonsteam` | true | Traži i njihove spremljene igre (preporučeno) (2.5.5) |
| `savegame_nonsteam_shortcuts` | true | Igre koje su ručno dodane na Steam (2.5.5) |
| `savegame_nonsteam_hidden` | true | I one skrivene na Steamu (2.5.5) |
| `savegame_nonsteam_unknown` | true | Navedi ih i kad mjesto spremanja nije poznato (2.5.5) |
| `savegame_nonsteam_match` | mapa | Nađi u bazi podataka (2.5.5) |
| `savegame_nonsteam_steam_places` | false | Provjeri i mjesta predviđena samo za Steam verziju (2.5.5) |
| `savegame_nonsteam_folders` | [] | Mape s drugim igrama (odvojene s ;) (2.5.5) |
| `savegame_own_games` | [] | Vlastite igre (2.5.5) |
| `savegame_registry_machine` | true | I ključevi za sve korisnike računala (njihovo vraćanje traži administratorska prava) (2.5.5) |
| `savegame_registry_mode` | merge | Pri vraćanju (2.5.5) |
| `savegame_registry_max_kb` | 10240 | Sigurnosna kočnica – najviše KB po igri (2.5.5) |
| `save_editor_backup` / `_backup_keep` / `_full_backup`, `_confirm`, `_keep_types`, `_check_changed`, `_decompress`, `_hex_fallback`, `_max_mb`, `_sqlite_rows`, `_case` / `_regex` / `_keys` / `_values` / `_whole`, `_hex_width`, `_endian`, `_json_indent`, `_encoding`, `_registry`, `_list_all`, `_format_map` | true / 20 / false, true, true, true, true, true, 64, 5000, false/false/true/true/false, 16, little, auto, auto, true, false, "" | uređivač spremljenih igara (1.4.1) |
| `savetab_show`, `_autoscan`, `_extra`, `_backups`, `_sort`, `_double` | all, true, true, true, name, edit | 💾 Spremljene igre (1.4.7) |
| `cheats_prefer`, `_only_library`, `_confirm`, `_verify`, `_clamp`, `_check_running`, `_group_digits`, `_mod_updates`, `_own_file` | true, false, true, true, true, true, true, true, "" | Spremljene igre običnim riječima, izbornik varanja i modovi (1.5.7) |
| `collections_rules` / `collections_prefix` | `tag`, `playtime` / `SIA · ` | uredne zbirke |
| `collections_auto_rules` | [] | vlastita automatska pravila za zbirke (1.5.3) |
| `collections_min_size` | 2 | najmanja zbirka ugrađenih pravila (1.5.3) |
| `store_search_facts_limit` | 200 | igara po kliku na „Učitaj vremena prelaska i ProtonDB” u pretraživanju trgovine (1.9.0) |
| `proton_cache_days` | 30 | dani do ponovnog pitanja ProtonDB-u za igru (1.9.0) |
| `proton_pause_ms` | 300 | stanka između dvaju pitanja ProtonDB-u u milisekundama (1.9.0) |
| `bundles_auto` | uključeno | Automatski ažuriraj kad je popis prestar (2.1.1) |
| `bundles_cache_hours` | 24 | Prestar nakon (sati) (2.1.1) |
| `bundles_full_days` | 14 | Ponovno pregledaj sve brojeve nakon (dana) (2.1.1) |
| `bundles_pause_ms` | 500 | Stanka između upita (ms) (2.1.1) |
| `bundles_limit` | 5000 | Najviše prikazanih redaka (0 = svi, preporučeno 5000) (2.1.1) |
| `bundles_double` | trgovina | Dvostruki klik (2.1.1) |
| `cart_max_items` | 50 | Najviše po kliku (2.1.1) |
| `cart_batch` | 10 | Šalje se zajedno (2.1.1) |
| `cart_pause_ms` | 1000 | Stanka između dviju pošiljki (ms) (2.1.1) |
| `cart_confirm` | uključeno | Najprije prikaži popis s današnjim cijenama (2.1.1) |
| `cart_warn_total` | 50 | Pitaj još jednom iznad (€, 0 = nikad) (2.1.1) |
| `cart_unmark` | uključeno | Nakon toga ukloni oznake (2.1.1) |
| `cart_open` | browser | Nakon toga (2.1.1) |
| `pkgs_on` | isključeno | Spremi cijeli katalog paketa u međuspremnik (2.1.9) |
| `pkgs_scope` | skriveno | Koliko (2.1.9) |
| `pkgs_stream` | uključeno | Osvježi promijenjene pakete sa Steamova popisa promjena (2.1.9) |
| `pkgs_minutes` | 5 | Gledaj popis promjena svakih (minuta) (2.1.9) |
| `pkgs_full_days` | 30 | Prođi sve ponovno nakon (dana) (2.1.9) |
| `pkgs_recent` | 100000 | Najnoviji brojevi paketa u kratkom prolazu (2.1.9) |
| `pkgs_pause_ms` | 500 | Stanka između upita (ms) (2.1.9) |
| `pkgs_single` | isključeno | U pretrazi paketa prikaži i pakete sa samo jednom igrom (2.1.9) |
| `mkt_on` | isključeno | Drži cijelo Steam tržište u međuspremniku (2.3.8) |
| `mkt_scope` | sve | Što učitati (2.3.8) |
| `mkt_auto` | uključeno | Ažuriraj automatski (2.3.8) |
| `mkt_days` | 7 | Ažuriraj svakih (dana) (2.3.8) |
| `mkt_pause` | 5 | Stanka između dva pitanja (sekundi) (2.3.8) |
| `mkt_rest_minutes` | 5 | Stanka nakon „previše zahtjeva” (minuta, svaki put dvostruko) (2.3.8) |
| `mkt_only` | "" | Samo ove igre (AppID-ovi) (2.3.8) |
| `mkt_skip` | "" | Izostavi ove igre (AppID-ovi) (2.3.8) |
| `mkt_points` | 60 | Koliko ranijih cijena čuvati po predmetu (2.3.8) |
| `mkt_results` | 1000 | Najviše pogodaka koje pretraga prikazuje (2.3.8) |
| `mkt_convert` | uključeno | Preračunaj cijene u moju valutu (2.3.8) |
| `mh_on` | isključeno | Učitaj povijest cijena svakog predmeta (2.4.4) |
| `mh_scope` | sve | Što učitati (2.4.4) |
| `mh_own_first` | uključeno | Moji vlastiti predmeti prije svega ostalog (2.4.4) |
| `mh_order` | ponude | Što dolazi prvo (2.4.4) |
| `mh_days` | 0 | Ponovno pitaj Steam za povijest (2.4.4) |
| `mh_keep_days` | 0 | Koliko povijesti čuvati (2.4.4) |
| `mh_min_offers` | 0 | Samo predmeti s barem toliko ponuda (2.4.4) |
| `mh_min_price` | 0.0 | Samo predmeti od ove cijene (američki dolari) (2.4.4) |
| `mh_only` | "" | Samo ove igre (AppID-ovi) (2.4.4) |
| `mh_skip` | "" | Izostavi ove igre (AppID-ovi) (2.4.4) |
| `mh_pause` | 8 | Stanka između dva pitanja (sekundi) (2.4.4) |
| `mh_adapt` | uključeno | Samo uspori nakon „too many requests” (2.4.4) |
| `mh_rest_minutes` | 5 | Stanka nakon „previše zahtjeva” (minuta, svaki put dvostruko) (2.4.4) |
| `mh_cap_gb` | 10 | Ova datoteka smije narasti najviše na (GB) (2.4.4) |
| `mh_min_free_gb` | 5 | Uvijek ostavi toliko slobodno na disku (GB) (2.4.4) |
| `swap_need` | nedostaje | Razmijeni kartice – Dobivaš (2.6.5) |
| `swap_fair` | nedostaje | Razmijeni kartice – Druga osoba dobiva (2.6.5) |
| `swap_keep` | 1 | Razmijeni kartice – Koliko komada svake kartice zadržavaš (2.6.5) |
| `swap_max` | 20 | Razmijeni kartice – Najviše toliko razmjena po ponudi (0 = sve) (2.6.5) |
| `swap_foil` | uključeno | Razmijeni kartice – Razmjenjuj i sjajne kartice (sjajne samo za sjajne) (2.6.5) |
| `swap_skip_full` | uključeno | Razmijeni kartice – Izostavi značke koje su već na najvišoj razini (2.6.5) |
| `swap_keep_theirs` | 1 | Razmijeni kartice – Koliko komada svake kartice zadržava druga osoba (2.6.5) |
| `swap_max_loss` | 0.0 | Razmijeni kartice – Tvoja kartica smije vrijediti najviše toliko više (0 = bilo koliko) (2.6.5) |
| `swap_skip_games` | – | Razmijeni kartice – Preskoči ove igre (AppID-ovi) (2.6.5) |
| `swap_remember_days` | 3 | Razmijeni kartice – Kartice iz otvorene ponude ostavi sa strane toliko dana (0 = ne) (2.6.5) |
| `swap_most` | 50 | Razmijeni kartice – Najviše toliko ljudi po traženju (0 = svi) (2.6.5) |
| `swap_pause` | 8 | Razmijeni kartice – Stanka između dva pitanja (sekundi) (2.6.5) |
| `swap_login` | isključeno | Razmijeni kartice – Čitaj s tvojom vlastitom prijavom (pokazuje i inventare otvorene samo prijateljima) (2.6.5) |
| `swap_fill` | uključeno | Razmijeni kartice – Navedi kartice u poveznici na stranicu za razmjenu (2.6.5) |
| `swap_only` | isključeno | Razmijeni kartice – Navedi samo ljude s odgovarajućim razmjenama (2.6.5) |
| `swap_hours` | 12 | Razmijeni kartice – Kartice prijatelja smatraju se aktualnima toliko sati (2.6.5) |
| `swap_people` | [] | Razmijeni kartice – Dodaj osobu (2.6.5) |
| `swap_hidden` | [] | Razmijeni kartice – Nikad ne pitaj ovu osobu (2.6.5) |
| `buy_goal` | `set` | Kupi kartice koje nedostaju – Cilj: `set` = svaki skup dovrši jednom / `level` = do odabrane razine značke (4.0.1) |
| `buy_level` | 5 | Kupi kartice koje nedostaju – Skupljaj kartice do ove razine značke [1–5] (3.2.7) |
| `buy_foil` | isključeno | Kupi kartice koje nedostaju – I sjajne značke (skupo) (3.2.7) |
| `buy_min_have` | 1 | Kupi kartice koje nedostaju – Samo skupovi s barem ovoliko različitih kartica (0 = i nikad započeti skupovi) [0–20] (3.2.7) |
| `buy_min_share` | 0 | Kupi kartice koje nedostaju – Samo skupovi koji su potpuni barem do ovog postotka [0–100] (3.2.7) |
| `buy_min_hours` | 0 | Kupi kartice koje nedostaju – Samo igre s barem ovoliko sati [0–100000] (3.2.7) |
| `buy_max_sets` | 10 | Kupi kartice koje nedostaju – Ovoliko skupova odjednom (0 = sve) [0–500] (3.2.7) |
| `buy_order` | `fewest` | Kupi kartice koje nedostaju – Koji skupovi dolaze prvi: `fewest` = najmanje kartica nedostaje / `cheap` = najjeftiniji / `played` = najviše igrano prvo / `name` = po nazivu (3.2.7) |
| `buy_max_card` | 0 | Kupi kartice koje nedostaju – Izostavi skupove s karticom skupljom od ovoga (0 = bez ograničenja) [0–1000] (3.2.7) |
| `buy_max_set` | 0 | Kupi kartice koje nedostaju – Izostavi skupove koji ukupno stoje više od ovoga (0 = bez ograničenja) [0–10000] (3.2.7) |
| `buy_budget` | 0 | Kupi kartice koje nedostaju – Ne prelazi ovaj iznos odjednom (0 = bez ograničenja) [0–100000] (3.2.7) |
| `buy_skip_drops` | isključeno | Kupi kartice koje nedostaju – Izostavi igre koje još besplatno daju kartice (3.2.7) |
| `buy_skip_games` | – | Kupi kartice koje nedostaju – Preskoči ove igre (AppID-ovi) (3.2.7) |
| `buy_again_days` | 1 | Kupi kartice koje nedostaju – Ne predlaži skup ponovno ovoliko dana nakon otvaranja na Steamu [0–60] (3.2.7) |
| `buy_per_page` | 15 | Kupi kartice koje nedostaju – Različitih kartica na jednoj Steam stranici [1–100] (3.2.7) |
| `buy_open` | uključeno | Kupi kartice koje nedostaju – Učitaj ono što je prestaro kad se stranica otvori (3.2.7) |
| `buy_pause` | 3 | Kupi kartice koje nedostaju – Stanka između dva pitanja (sekundi) [1–60] (3.2.7) |
| `buy_hours` | 6 | Kupi kartice koje nedostaju – Kartice i cijene smatraju se ažurnima ovoliko sati [1–720] (3.2.7) |
| `buy_all` | uključeno | Kupi kartice koje nedostaju – Cijene svih odgovarajućih skupova učitavaj malo-pomalo u pozadini (3.9.8) |
| `buy_all_pause` | 8 | Kupi kartice koje nedostaju – Stanka između dvaju upita u pozadini (sekunde) [3–120] (3.9.8) |
| `buy_all_days` | 7 | Kupi kartice koje nedostaju – Cijene u pozadini ponovno učitaj nakon ovoliko dana [1–90] (3.9.8) |
| `fc_by` | `total` | Usporedi s prijateljima – Za mjesta se broji: `total` = svi sati / `recent` = zadnja dva tjedna (3.1.2) |
| `fc_view` | `friends` | Usporedi s prijateljima – Prvo prikaži: `friends` = Prijatelji / `together` = Jedan prijatelj / `games` = Igra po igra (3.1.2) |
| `fc_open` | uključeno | Usporedi s prijateljima – Učitaj ono što je prestaro kad se stranica otvori (3.1.2) |
| `fc_free` | uključeno | Usporedi s prijateljima – Broji besplatne igre koje su se igrale (3.1.2) |
| `fc_private` | uključeno | Usporedi s prijateljima – Navedi i prijatelje bez vidljivih sati (3.1.2) |
| `fc_played` | isključeno | Usporedi s prijateljima – Samo igre koje ste oboje igrali (3.1.2) |
| `fc_min_hours` | 0 | Usporedi s prijateljima – Igre: samo od ovoliko sati (0 = sve) [0–10000] (3.1.2) |
| `fc_skip_games` | – | Usporedi s prijateljima – Preskoči ove igre (AppID-ovi) (3.1.2) |
| `fc_most` | 0 | Usporedi s prijateljima – Najviše ovoliko prijatelja odjednom (0 = svi) [0–2000] (3.1.2) |
| `fc_pause` | 1 | Usporedi s prijateljima – Stanka između dva pitanja (sekundi) [0–60] (3.1.2) |
| `fc_hours` | 24 | Usporedi s prijateljima – Sati prijatelja smatraju se ažurnima ovoliko sati [1–720] (3.1.2) |
| `fc_hidden` | [] | Usporedi s prijateljima – Nikad ne pitaj ovu osobu (3.1.2) |
| `ng_kind` | `any` | Večer igranja – Što može: `any` = Sve igre za više igrača / `online` = Na internetu / `coop` = Zajedno (suradnja) / `versus` = Jedni protiv drugih / `couch` = Na istom kauču / `lan` = U lokalnoj mreži (3.6.7) |
| `ng_show` | `any` | Večer igranja – Tko je ima: `any` = Sve što može / `all` = Svi je imaju / `share` = Dovoljan je jedan primjerak / `buy` = Nekome nedostaje (3.6.7) |
| `ng_sort` | `played` | Večer igranja – Redoslijed: `played` = Najviše sati zajedno / `fresh` = Jedva igrano prvo / `liked` = Najbolje recenzije prvo / `name` = Po nazivu / `price` = Najjeftinije prvo (3.6.7) |
| `ng_played` | `any` | Večer igranja – Dosad igrano: `any` = Novo i poznato / `new` = Nova za sve / `known` = Svi je poznaju (3.6.7) |
| `ng_missing` | 1 | Večer igranja – Predloži kupnju kad igra nedostaje najviše ovolikom broju ljudi (0 = nikad) [0–10] (3.6.7) |
| `ng_price` | 0 | Večer igranja – Predloži kupnju do ove cijene po osobi (0 = bilo koja cijena) [0–500] (3.6.7) |
| `ng_reviews` | 0 | Večer igranja – Recenzije: pozitivnih barem ovoliko posto (0 = bilo koliko) [0–100] (3.6.7) |
| `ng_share` | uključeno | Večer igranja – Broji igre s Remote Play Togetherom, za koje je dovoljan jedan primjerak (3.6.7) |
| `ng_free` | uključeno | Večer igranja – Prikaži besplatne igre koje netko još mora dodati (3.6.7) |
| `ng_most` | 2000 | Večer igranja – Pitaj trgovinu za najviše ovoliko igara [100–20000] (3.6.7) |
| `ng_open` | uključeno | Večer igranja – Učitaj ono što nedostaje čim se grupa promijeni (3.6.7) |
| `ng_names` | uključeno | Večer igranja – U kopiranom tekstu navedi kome igra nedostaje (3.6.7) |
| `ng_skip` | – | Večer igranja – Preskoči ove igre (AppID-ovi) (3.6.7) |
| `ng_hours` | 24 | Večer igranja – Ono što je trgovina rekla vrijedi ovoliko sati [1–168] (3.6.7) |
| `fa_by` | `unlocked` | Usporedi postignuća – Za mjesta se broji: `unlocked` = otključana postignuća / `perfect` = igre na 100 % / `average` = prosječni napredak (3.2.6) |
| `fa_view` | `friends` | Usporedi postignuća – Prvo prikaži: `friends` = Prijatelji / `together` = Jedan prijatelj / `games` = Igra po igra (3.2.6) |
| `fa_show` | `all` | Usporedi postignuća – Prikaži od jednog prijatelja: `all` = sve igre / `theirs` = prijatelj ima više / `mine` = ti imaš više (3.2.6) |
| `fa_open` | uključeno | Usporedi postignuća – Učitaj ono što je prestaro kad se stranica otvori (3.2.6) |
| `fa_secret` | isključeno | Usporedi postignuća – Prikaži tekst skrivenih postignuća (3.2.6) |
| `fa_started` | isključeno | Usporedi postignuća – Samo igre koje ste oboje započeli (3.2.6) |
| `fa_min_total` | 0 | Usporedi postignuća – Igre: samo od ovoliko postignuća (0 = sve) [0–5000] (3.2.6) |
| `fa_unplayed` | isključeno | Usporedi postignuća – Pitaj i za igre bez vremena igranja (više upita Steamu) (3.2.6) |
| `fa_most` | 0 | Usporedi postignuća – Najviše ovoliko prijatelja odjednom (0 = svi) [0–2000] (3.2.6) |
| `fa_pause` | 1 | Usporedi postignuća – Stanka između dva pitanja (sekundi) [0–60] (3.2.6) |
| `fa_single` | 50 | Usporedi postignuća – Ako Steam odgovara samo igru po igru: pitaj za najviše ovoliko igara po prijatelju (0 = nijednu) [0–500] (3.2.6) |
| `fa_hours` | 72 | Usporedi postignuća – Postignuća prijatelja smatraju se ažurnima ovoliko sati [1–720] (3.2.6) |
| `boom_timer_seconds` | 120 | Način samouništenja – Sigurnosno odbrojavanje (sekundi, barem 120) (2.6.6) |
| `boom_what` | `idle` | Način samouništenja – Vrsta samouništenja. „Zaista” znači: Steam pokreće igru kao da je kliknuto na Igraj. Programi, alati i igre kojima još treba ažuriranje ostaju izvan toga, kao i sve što zaštite ne puštaju. Igre koje rade preko drugog pokretača možda ćeš morati zatvoriti ručno. `idle` = Cijela biblioteka idla / `real` = Sve instalirane igre zaista / `both` = Oboje: instalirane zaista, ostale idlaju (3.0.2) |
| `boom_phone` | isključeno | Način samouništenja – Telefoni smiju pokrenuti ovaj način. Isključeno (preporučeno): nijedan telefon ne može ga pokrenuti, čak ni administratorski. Zaustavljanje uvijek radi. Ovaj prekidač može se promijeniti samo ovdje na računalu. (3.0.2) |
| `boom_real_pause` | 5.0 | Način samouništenja – Prave igre: stanka između dviju (sekundi) (3.0.2) |
| `boom_real_max` | 0 | Način samouništenja – Prave igre: najviše (0 = sve) (3.0.2) |
| `boom_real_grace` | 10 | Način samouništenja – Prave igre: vrijeme da se same zatvore (sekundi) (3.0.2) |
| `boom_kinds` | game, free, app, tool, extra, family | Način samouništenja – Što se pokreće (2.6.6) |
| `boom_excluded` | isključeno | Način samouništenja – Pokreni i izuzete igre (2.6.6) |
| `boom_wave` | 10 | Način samouništenja – Igara po valu (2.6.6) |
| `boom_wave_pause` | 1.0 | Način samouništenja – Stanka između dvaju valova (sekundi) (2.6.6) |
| `boom_minutes` | 0 | Način samouništenja – Završi nakon (minuta, 0 = dok ga ne zaustavim) (2.6.6) |
| `boom_min_free_mb` | 0 | Način samouništenja – Kočnica u nuždi: završi ispod (MB slobodne memorije, 0 = isključeno) (2.6.6) |
| `boom_low_priority` | uključeno | Način samouništenja – Prepusti procesor najprije Windowsu i zapisniku (2.6.6) |
| `boom_resume` | uključeno | Način samouništenja – Nakon toga nastavi s onim što je radilo prije (2.6.6) |
| `boom_backup` | uključeno | Način samouništenja – Napravi sigurnosnu kopiju postavki i baza podataka prije početka (2.6.6) |
| `boom_beat_seconds` | 1.0 | Način samouništenja – Zapisnik rušenja: bilježi stanje svakih (sekundi) (2.6.6) |
| `boom_keep_logs` | 10 | Način samouništenja – Koliko zapisnika rušenja zadržati (2.6.6) |
| `mw_on` | uključeno | Alarm za cijene – Provjeravaj cijene s popisa praćenja (preporučeno) (2.6.1) |
| `mw_minutes` | 30 | Alarm za cijene – Provjeravaj svakih … minuta (2.6.1) |
| `mw_desktop` | uključeno | Alarm za cijene – Poruka na ovom računalu (2.6.1) |
| `mw_phone` | uključeno | Alarm za cijene – Poruka na telefon (2.6.1) |
| `mw_quiet` | isključeno | Alarm za cijene – Tihi sati: bez alarma u to vrijeme (2.6.1) |
| `mw_quiet_from` | 22 | Alarm za cijene – Tiho od (sat) (2.6.1) |
| `mw_quiet_to` | 8 | Alarm za cijene – Tiho do (sat) (2.6.1) |
| `mw_quiet_do` | kasnije | Alarm za cijene – Alarmi iz tihih sati (2.6.1) |
| `mw_new_drop` | 10 | Alarm za cijene – Javi mi kad padne za … % (0 = ne) (2.6.1) |
| `mw_new_rise` | 0 | Alarm za cijene – Javi mi kad poraste za … % (0 = ne) (2.6.1) |
| `mw_new_days` | 7 | Alarm za cijene – Promjena se računa unutar (2.6.1) |
| `mw_new_once` | isključeno | Alarm za cijene – Javi samo jednom, zatim isključi (2.6.1) |
| `mw_source` | najniža | Alarm za cijene – Koja se cijena broji (2.6.1) |
| `mw_confirm` | 1 | Alarm za cijene – Javi tek nakon toliko provjera zaredom (2.6.1) |
| `mw_rearm` | 3 | Alarm za cijene – Spremno za novi alarm kad se cijena vrati za … % (2.6.1) |
| `mw_more` | 10 | Alarm za cijene – Javi opet ako se cijena pomakne za još … % (0 = ne) (2.6.1) |
| `mw_repeat_hours` | 0 | Alarm za cijene – Podsjeti me svakih … sati dok traje (0 = ne) (2.6.1) |
| `mw_min_sold` | 0 | Alarm za cijene – Javi samo ako ih je u 24 sata prodano barem (2.6.1) |
| `mw_pause` | 8 | Alarm za cijene – Stanka između dva pitanja (sekundi) (2.6.1) |
| `mw_adapt` | uključeno | Alarm za cijene – Samo uspori nakon „too many requests” (2.6.1) |
| `mw_rest_minutes` | 5 | Alarm za cijene – Stanka nakon „previše zahtjeva” (minuta, svaki put dvostruko) (2.6.1) |
| `mw_log_most` | 200 | Alarm za cijene – Koliko prošlih alarma čuvati (2.6.1) |
| `cleanup_steam_leftovers` | uključeno | Steamovi ostaci |

## Telefonski daljinski upravljač
| Ključ | Zadano | Značenje |
|---|---|---|
| `remote_enabled` | isključeno | uklj./isklj |
| `remote_port` | 8765 | port |
| `remote_address` (2.2.3) | – | Adresa u QR kodu; prazno = prva (kućna mreža) |
| `remote_tls` | uključeno | šifriranje |
| `remote_cert_renew` / `remote_cert_every` / `remote_cert_unit` | `start` / 30 / `days` | obnova certifikata |
| `remote_relay` (2.1.6) | isključeno | Kod kuće i u pokretu |
| `remote_relay_url` | – | Adresa sandučića |
| `remote_relay_access` / `remote_relay_key` | – | Dva ključa sandučića, spremljena šifrirano |
| `remote_relay_actions` | uključeno | Upravljanje i u pokretu (isključeno: samo gledanje) |
| `remote_relay_login` | uključeno | Steam prijava i u pokretu |
| `remote_relay_log` | uključeno | Prikaži zapisnik i u pokretu |
| `remote_phones` (2.5.7) | – | Upareni telefoni s ključevima i pravima, spremljeni šifrirano |
| `remote_new_role` | `control` | Prava novouparenih telefona (`read`, `control`) |
| `remote_relay_admin` | uključeno | Administratorski telefoni smiju upravljati telefonima i u pokretu |
| `remote_control_login` | uključeno | I telefoni s pravom „Upravljanje” smiju se prijaviti na Steam |
| `remote_control_settings` (2.9.8) | uključeno | Telefoni s pravom „Upravljanje” smiju mijenjati postavke programa. Stranice o pristupu, prijavama i drugim uslugama uvijek trebaju administratorski telefon. |
| `remote_sync_phones` (3.1.5) | uključeno | Upareni telefoni koji smiju mijenjati postavke dijele postavke ovog računala |
| `remote_friends` (3.2.1) | `all` | Telefoni smiju vidjeti usporedbu s prijateljima: `all` = Svi upareni telefoni / `control` = Samo telefoni s pravom „Upravljanje” ili „Administrator” / `admin` = Samo administratorski telefoni / `off` = Nijedan telefon, samo ovo računalo. Imena i sati tvojih prijatelja tada idu s ovog računala na telefon, uvijek šifriranom vezom. Telefon ništa od toga ne sprema. |
| `remote_friend_achievements` (3.2.6) | `same` | Telefoni smiju vidjeti usporedbu postignuća: `same` = Isto kao za sate / `all` = Svi upareni telefoni / `control` = Samo telefoni s pravom „Upravljanje” ili „Administrator” / `admin` = Samo administratorski telefoni / `off` = Nijedan telefon, samo ovo računalo. Imena tvojih prijatelja i njihova postignuća tada idu s ovog računala na telefon, uvijek šifriranom vezom. Steam oboje ionako pokazuje svima, a telefon ništa od toga ne sprema. |
| `remote_night` (3.6.7) | `same` | Telefoni smiju vidjeti večer igranja: `same` = Isto kao za sate / `all` = Svi upareni telefoni / `control` = Samo telefoni s pravom „Upravljanje” ili „Administrator” / `admin` = Samo administratorski telefoni / `off` = Nijedan telefon, samo ovo računalo. Imena tvojih prijatelja i koje igre imaju tada idu s ovog računala na telefon, uvijek šifriranom vezom. Steam oboje ionako pokazuje svima, a telefon ništa od toga ne sprema. |
| `remote_paid` (3.3.0) | `admin` | Koji telefoni smiju vidjeti plaćene cijene: `all` = Svi upareni telefoni / `control` = Samo telefoni s pravom „Upravljanje” ili „Administrator” / `admin` = Samo administratorski telefoni / `off` = Nijedan telefon, samo ovo računalo. Što je kupljeno i koliko je tada stajalo ide s ovog računala na te telefone, samo šifriranom vezom. Podaci o plaćanju se ne čitaju i ne šalju. |
| `remote_wishes` (3.3.3) | `all` | Koji telefoni smiju vidjeti popis želja: `all` = Svi upareni telefoni / `control` = Samo telefoni s pravom „Upravljanje” ili „Administrator” / `admin` = Samo administratorski telefoni / `off` = Nijedan telefon, samo ovo računalo. Popis, njegove cijene i tvoje želje tada idu s ovog računala na te telefone, samo šifriranom vezom. Za promjenu želje treba telefon koji smije upravljati. |
| `remote_saves` (3.3.4) | `all` | Koji telefoni smiju vidjeti kopije spremljenih igara: `all` = Svi upareni telefoni / `control` = Samo telefoni s pravom „Upravljanje” ili „Administrator” / `admin` = Samo administratorski telefoni / `off` = Nijedan telefon, samo ovo računalo. Na te telefone idu samo nazivi igara te datum i veličina kopija, nikad datoteka. Telefon koji smije upravljati može i pokrenuti izradu kopije. |
| `remote_level` (3.3.5) | `all` | Koji telefoni smiju vidjeti Steam razinu: `all` = Svi upareni telefoni / `control` = Samo telefoni s pravom „Upravljanje” ili „Administrator” / `admin` = Samo administratorski telefoni / `off` = Nijedan telefon, samo ovo računalo. Na te telefone idu tvoja razina, tvoj XP i značke najjeftinijeg puta. Telefon koji smije upravljati može i zatražiti da računalo ponovno pita Steam. |
| `remote_steam_check` (3.3.7) | `all` | Telefoni smiju vidjeti Steam provjeru: `all` = Svi upareni telefoni / `control` = Samo telefoni s pravom „Upravljanje” ili „Administrator” / `admin` = Samo administratorski telefoni / `off` = Nijedan telefon, samo ovo računalo. Stranica samo pokazuje koji su odgovori očekivani, nikad što u njima piše. |
| `remote_shots` (3.3.8) | `all` | Koji telefoni smiju vidjeti koliko ima snimki zaslona: `all` = Svi upareni telefoni / `control` = Samo telefoni s pravom „Upravljanje” ili „Administrator” / `admin` = Samo administratorski telefoni / `off` = Nijedan telefon, samo ovo računalo. Na te telefone idu samo nazivi igara, brojevi, datumi i veličine. Telefon koji smije upravljati može i pokrenuti kopiranje novih slika. |
| `remote_shot_pics` (3.3.8) | `off` | Koji telefoni smiju vidjeti male slike snimki zaslona: `all` = Svi upareni telefoni / `control` = Samo telefoni s pravom „Upravljanje” ili „Administrator” / `admin` = Samo administratorski telefoni / `off` = Nijedan telefon, samo ovo računalo. Isključeno dok to ne uključiš, jer snimke zaslona mogu pokazivati razgovore ili imena. Šalje se samo Steamov mali pretpregled, širok oko 200 piksela, šifriranom vezom i samo kad u aplikaciji otvoriš igru. Telefon ga ne sprema. |
| `remote_room` (3.4.0) | `all` | Tko vidi diskove i instalirane igre: `all` = Svi upareni telefoni / `control` = Samo telefoni s pravom „Upravljanje” ili „Administrator” / `admin` = Samo administratorski telefoni / `off` = Nijedan telefon, samo ovo računalo. Telefon dobiva kratki naziv svakog diska, njegov slobodan prostor te za svaku igru naziv, veličinu, vlastite sate, zadnje igranje i starost sigurnosne kopije spremljenih igara. Bez mapa. S telefona se ništa ne može deinstalirati. |
| `remote_diary` (3.4.1) | `all` | Tko vidi dnevnik igranja: `all` = Svi upareni telefoni / `control` = Samo telefoni s pravom „Upravljanje” ili „Administrator” / `admin` = Samo administratorski telefoni / `off` = Nijedan telefon, samo ovo računalo. Telefon dobiva podatke o tome kada se koja igra igrala i koliko dugo te stvarne sate tvoje biblioteke. S telefona se ništa ne može promijeniti ni izbrisati. |
| `remote_trophies` (3.4.3) | `all` | Ormar s trofejima na telefonima: `all` = Svi upareni telefoni / `control` = Samo telefoni s pravom „Upravljanje” ili „Administrator” / `admin` = Samo administratorski telefoni / `off` = Nijedan telefon, samo ovo računalo. Telefon dobiva nazive tvojih najrjeđih postignuća s njihovim igrama, bodove i zbrojeve. Skrivene igre ostaju vani. |
| `remote_pile` (3.4.4) | `all` | Tko vidi gomilu srama: `all` = Svi upareni telefoni / `control` = Samo telefoni s pravom „Upravljanje” ili „Administrator” / `admin` = Samo administratorski telefoni / `off` = Nijedan telefon, samo ovo računalo. Telefon dobiva nazive tvojih igara s njihovim stanjem, tvoje vlastite sate, vrijeme prelaska i kada se zadnji put stvarno igralo. Može i postaviti stanje igre. |
| `remote_gone` (3.4.7) | `all` | Igre koje se više ne prodaju na telefonima: `all` = Svi upareni telefoni / `control` = Samo telefoni s pravom „Upravljanje” ili „Administrator” / `admin` = Samo administratorski telefoni / `off` = Nijedan telefon, samo ovo računalo. Telefon dobiva nazive tih igara, otkad ih nema i tvoje sate u njima, na želju i one s popisa želja. Skrivene igre ostaju vani. |
| `remote_addons` (3.4.9) | `all` | DLC-ovi tvojih igara na telefonima: `all` = Svi upareni telefoni / `control` = Samo telefoni s pravom „Upravljanje” ili „Administrator” / `admin` = Samo administratorski telefoni / `off` = Nijedan telefon, samo ovo računalo. Telefon dobiva nazive i cijene DLC-ova koji nedostaju te koliko DLC-ova imaš za svaku igru. Skrivene igre ostaju izvan toga. |
| `remote_launch` (3.5.0) | `control` | Opcije pokretanja na telefonima: `all` = Svi upareni telefoni / `control` = Samo telefoni s pravom „Upravljanje” ili „Administrator” / `admin` = Samo administratorski telefoni / `off` = Nijedan telefon, samo ovo računalo. Samo za čitanje: opcije pokretanja mogu pokrenuti bilo koji program, zato se mijenjaju samo na računalu. Lozinke i ključevi u njima su zacrnjeni, skrivene igre ostaju vani. |
| `remote_players` (3.5.2) | `all` | Brojevi igrača na telefonima: `all` = Svi upareni telefoni / `control` = Samo telefoni s pravom „Upravljanje” ili „Administrator” / `admin` = Samo administratorski telefoni / `off` = Nijedan telefon, samo ovo računalo. Telefon dobiva nazive tvojih igara, koliko ih ljudi igra i tvoje vlastite sate. Skrivene igre ostaju vani. |
| `remote_cloud` (3.5.3) | `all` | Steam Cloud na telefonima: `all` = Svi upareni telefoni / `control` = Samo telefoni s pravom „Upravljanje” ili „Administrator” / `admin` = Samo administratorski telefoni / `off` = Nijedan telefon, samo ovo računalo. Telefoni vide igre s brojem i veličinom njihovih datoteka, nikad nazive datoteka ni sadržaj. Kopije uvijek idu na računalo. Skrivene igre ostaju izvan toga. |
| `remote_jotter` (3.5.5) | `control` | Bilješke o igrama na telefonima: `all` = Svi upareni telefoni / `control` = Samo telefoni s pravom „Upravljanje” ili „Administrator” / `admin` = Samo administratorski telefoni / `off` = Nijedan telefon, samo ovo računalo. Telefon dobiva sve što pišeš, tvoje ocjene, stanja i sate, uvijek šifrirano. Ništa od toga ne zadržava. Telefoni koji smiju upravljati mogu i pisati. Skrivene igre ostaju vani. |
| `remote_shops` (3.5.6) | `all` | Igre iz drugih trgovina na telefonima: `all` = Svi upareni telefoni / `control` = Samo telefoni s pravom „Upravljanje” ili „Administrator” / `admin` = Samo administratorski telefoni / `off` = Nijedan telefon, samo ovo računalo. Telefon dobiva nazive, trgovine, je li igra instalirana, tvoje sate i podudaranje sa Steamom. Mapu nikad ne dobiva. Skrivene igre ostaju vani. |
| `remote_companions` (3.5.8) | `control` | Programi za igre na telefonima: `all` = Svi upareni telefoni / `control` = Samo telefoni s pravom „Upravljanje” ili „Administrator” / `admin` = Samo administratorski telefoni / `off` = Nijedan telefon, samo ovo računalo. Telefon vidi nazive programa, jesu li otvoreni i što se zadnje dogodilo, nikad datoteku ni mapu. Telefoni koji smiju upravljati mogu program uključiti ili isključiti. Ne mogu ga ni dodati ni pokrenuti. |
| `remote_mods` (3.5.9) | `all` | Modovi iz Radionice na telefonima: `all` = Svi upareni telefoni / `control` = Samo telefoni s pravom „Upravljanje” ili „Administrator” / `admin` = Samo administratorski telefoni / `off` = Nijedan telefon, samo ovo računalo. Telefoni vide modove s njihovim stanjem i veličinom, nikad mapu ovog računala. Kopije uvijek završavaju na računalu. Skrivene igre ostaju skrivene. |
| `remote_downloads` (3.4.6) | `all` | Tko vidi Steamova preuzimanja: `all` = Svi upareni telefoni / `control` = Samo telefoni s pravom „Upravljanje” ili „Administrator” / `admin` = Samo administratorski telefoni / `off` = Nijedan telefon, samo ovo računalo. Telefon dobiva nazive i veličine onoga što Steam preuzima i što je preuzeo, brzinu i podatak pravi li idlanje mjesta. Bez mapa. Telefon koji smije upravljati može pustiti idlanje da napravi mjesta ili da se nastavi. |
| `remote_read_log` | uključeno | Telefoni s pravom „Samo gledanje” smiju vidjeti zapisnik |
| `remote_phone_note` | uključeno | Poruka na ovom računalu kad se upari telefon |
| `remote_away_days` | 0 | Odjavi telefone koji nisu viđeni toliko dana (0 = nikad) |
| `remote_patch_show` (2.9.4) | uključeno | Prikaži datum sigurnosnog ažuriranja za Android telefone |
| `remote_patch_days` | 90 | Označi sigurnosna ažuriranja starija od toliko dana (0 = nikad) |
| `remote_relay_pair` (2.7.2) | uključeno | Uparuj nove telefone preko sandučića |
| `remote_invite_minutes` | 10 | Uparivanje s bilo kojeg mjesta: minuta do isteka QR koda |
| `remote_invite_phones` | 1 | Uparivanje s bilo kojeg mjesta: koliko telefona pušta jedan QR kod |
| `chat_on` (2.5.8) | uključeno | Messenger između ovog računala i telefona |
| `chat_between` | uključeno | Telefoni smiju pisati jedni drugima |
| `chat_read_only` | uključeno | Telefoni koji smiju samo gledati smiju pisati |
| `chat_road` | uključeno | I na putu, preko tvojeg Cloudflare sandučića |
| `chat_receipts` | uključeno | Javi drugima što je pročitano |
| `chat_sound` | uključeno | Zvuk za nove poruke |
| `chat_secret` | isključeno | Prekrij nove poruke (strogo povjerljivo) |
| `chat_enter` | uključeno | Enter šalje, Shift + Enter započinje novi redak |
| `chat_note` | `name` | Obavijest o novim porukama (`off`, `some`, `name`, `full`) |
| `chat_burn` | 0 | Nove poruke same se uništavaju nakon čitanja (`0`, `10`, `60`, `3600`, `86400`) |
| `chat_keep_days` | 0 | Izbriši poruke na ovom uređaju nakon (`0`, `1`, `7`, `30`, `90`, `365`) |
| `chat_days` | 14 | Neisporučene poruke čekaju (`1`, `7`, `14`, `30`) |
| `chat_key_days` | 7 | Novi ključ pisama nakon (`1`, `7`, `30`) |
| `chat_sync_what` (2.9.5) | `note, receipts, secret, burn, keep, keys, groups` | Iste postavke na svim uređajima: Dijeli se iz Messengera (`note` = Obavijest o novim porukama, `receipts` = Javi drugima što je pročitano, `secret` = Prekrij nove poruke (strogo povjerljivo), `burn` = Nove poruke same se uništavaju nakon čitanja, `keep` = Izbriši poruke na ovom uređaju nakon, `keys` = Novi ključ pisama nakon, `groups` = Mijenjaj grupe sa svakog uređaja) |
| `chat_sync_more` (2.9.7) | `news_others, news_tests, net_ask, update_told, update_back` | Iste postavke na svim uređajima: Dijeli se iz ostalih postavki (`news_others` = `update_log_others`, `news_tests` = `update_log_tests`, `net_ask` = `net_public_ip`, `update_told` = `update_tell_after`, `update_back` = `update_back_updates`) |
| `ping_keep` (2.3.3) | uključeno | Čuvaj povijest pingova |
| `ping_keep_days` | 365 | Čuvaj pingove (dana). 0 = zauvijek. Čuva se najviše 4000 najnovijih mjerenja. |
| `nb_way` (2.9.6) | `calm` | Kada treba doći poruka? `calm` = Spojeno, čim više ne stiže ništa novo (preporučeno), `every` = Spojeno, u stalnom razmaku, `daily` = Spojeno, jednom dnevno, `each` = Odmah, svaka pojedinačno (mnogo poruka) |
| `nb_kinds` | `free, game` | Što se spaja: `free` = Dodani novi besplatni paketi, `game` = Igra je dosegnula cilj, `other` = Sve ostalo (Steam događanja, cijene, prekid interneta …) |
| `nb_quiet_minutes` / `nb_max_minutes` | 5 / 60 | Ništa novo već (minuta) / Ali ne čekaj dulje od (minuta) |
| `nb_every_minutes` / `nb_hour` | 60 / 18 | Razmak (minute) / U ovaj sat (0–23) |
| `nb_names` | 5 | Navedi toliko paketa ili igara (0 = samo broj) |
| `nb_ver_way` (4.0.2) | `pace` | Nove verzije ovog programa: `pace` = Prva odmah, sljedeće zajedno (preporučeno), `daily` = Spojeno, jednom dnevno, `each` = Odmah, svaka pojedinačno (mnogo poruka) |
| `nb_ver_hours` / `nb_ver_hour` | 6 / 18 | Sljedeća poruka najranije nakon (sati) / U ovaj sat (0–23) |
| `push_enabled` (1.8.8) | isključeno | Šalji poruke na telefon |
| `push_tell` | `game, finished, stopped, standby, free, notice, offline` | Što javljati: `game` = Igra je dosegnula cilj, `finished` = Sve gotovo, `stopped` = Zaustavljeno, a još ima posla, `standby` = Čeka nove igre, `free` = Dodani novi besplatni paketi, `notice` = Steam događanja (rasprodaje, naljepnice, termini), `offline` = Alarm: računalo više nije dostupno, `started` = Nešto je pokrenuto |
| `push_topic` | – | Privatni kanal (drži ga u tajnosti kao lozinku) |
| `push_server` / `push_token` | `https://ntfy.sh` / – | ntfy poslužitelj / Pristupni token (po želji) |
| `push_offline_minutes` / `push_offline_running` | 30 / uključeno | Alarm za prekid veze nakon (minuta) / Alarm za prekid veze samo dok nešto radi |
| `push_names` / `push_pc_name` | uključeno / isključeno | Spominji nazive igara / Spominji naziv ovog računala |
| `push_collect_minutes` | 5 | Skupljaj gotove igre (minuta, 0 = javi odmah) |
| `push_priority` | 3 | Važnost (1 = bez zvuka, 5 = hitno) |
| `push_quiet` / `push_quiet_from` / `push_quiet_to` | isključeno / 22 / 8 | Tihi sati: stiže bez zvuka / Tiho od (sat) / Tiho do (sat) |
| `push_alarm_loud` | isključeno | Alarm za prekid veze smije zvoniti i tada |
| `push_day_max` | 100 | Najviše poruka dnevno |
| `push_click` | uključeno | Dodir na poruku otvara našu aplikaciju za telefon |
| `out_discord_on` / `out_telegram_on` / `out_home_on` / `out_web_on` | isključeno | Novosti na Discord, Telegram i drugdje – Šalji novosti ovamo (2.6.0) |
| `out_discord_tell` / `out_telegram_tell` / `out_home_tell` / `out_web_tell` | `game, finished, stopped, standby, free, event, check, limit, net, morning, price, giveaway, release, news, power, paid, cards, wish, saves, level, steam, shots, room, diary, trophy, pile, download, gone, addon, players, cloud, mods, shops` | Što javljati: `game` = Igra je dosegnula cilj, `finished` = Sve gotovo, `stopped` = Zaustavljeno, a još ima posla, `standby` = Čeka nove igre, `free` = Dodani novi besplatni paketi, `event` = Steam događanja (rasprodaje, naljepnice, termini), `check` = Spoticaljka: prati vrijeme igranja, `limit` = Sva su Steam mjesta zauzeta, `net` = Prekid interneta, `morning` = Jutarnji izvještaj, `price` = Alarm za cijene, `giveaway` = Besplatne igre u drugim trgovinama, `release` = Kalendar izlazaka, `news` = Novosti o tvojim igrama, `power` = Spavanje računala, `started` = Nešto je pokrenuto, `paid` = Plaćene cijene (3.3.0), `cards` = Čuvar kartica (3.3.1), `wish` = Popis želja i alarm za ponude (3.3.3), `saves` = Automatski kopiraj spremljene igre (3.3.4), `level` = Steam razina (3.3.5), `steam` = Steam provjera (3.3.7), `shots` = Automatski kopiraj snimke zaslona (3.3.8), `room` = Oslobodi prostor na punim diskovima (3.4.0), `diary` = Dnevnik igranja (3.4.1), `trophy` = Ormar s trofejima (3.4.3), `pile` = Gomila srama (3.4.4), `download` = Steamova preuzimanja (3.4.6), `gone` = Više se ne prodaje (3.4.7), `addon` = DLC-ovi tvojih igara (3.4.9), `players` = Brojevi igrača (3.5.2), `cloud` = Spremljene igre u Steam Cloudu (3.5.3), `mods` = Modovi iz Radionice (3.5.9), `shops` = Igre iz drugih trgovina (3.5.6) |
| `out_discord_names` / `out_telegram_names` / `out_home_names` / `out_web_names` | uključeno | Spominji nazive igara |
| `out_discord_silent` / `out_telegram_silent` / `out_home_silent` / `out_web_silent` | isključeno | Uvijek stiže bez zvuka |
| `out_discord_url` / `out_discord_card` | – / uključeno | Discord: URL webhooka (drži ga u tajnosti) / Kao obojena kartica umjesto običnog teksta |
| `out_telegram_token` / `out_telegram_chat` / `out_telegram_topic` | – / – / 0 | Telegram: Token tvojeg bota / Broj chata ili @kanal / Tema grupe (broj, 0 = nijedna) |
| `out_home_way` | `panel` | Home Assistant: Stiže kao: `panel` = Bilješka u Home Assistantu, `notify` = Poruka uređaju (notify), `event` = Događaj za automatizacije, `webhook` = Webhook (bez tokena) |
| `out_home_url` / `out_home_token` / `out_home_service` / `out_home_hook` | – | Adresa Home Assistanta / Dugotrajni pristupni token / Usluga, npr. mobile_app_my_phone / ID webhooka (drži ga u tajnosti) |
| `out_web_url` / `out_web_token` | – | Tvoja vlastita adresa (webhook): Adresa (https://…) / Pristupni token (po želji, šalje se kao Bearer) |
| `out_web_form` | `json` | Oblik: `json` = JSON sa svim pojedinostima, `slack` = Slack (i Mattermost, Rocket.Chat), `text` = Obični tekst |
| `out_home_alive` / `out_web_alive` | 0 | Znak života svakih (minuta, 0 = nikad) |
| `out_quiet` / `out_quiet_from` / `out_quiet_to` | isključeno / 22 / 8 | Tihi sati: stiže bez zvuka / Tiho od (sat) / Tiho do (sat) |
| `out_collect_minutes` / `out_pc_name` / `out_day_max` | 5 / isključeno / 200 | Skupljaj gotove igre (minuta, 0 = javi odmah) / Spominji naziv ovog računala / Najviše poruka dnevno |
| `phone_login` (2.0.3) | uključeno | Steam prijava telefonom: Dopusti prijavu telefonom |
| `phone_login_keep` | uključeno | Čuvaj ovu prijavu šifriranu i sama je obnavljaj |
| `phone_login_notify` | uključeno | Javi telefonu kad treba prijava |
| `phone_login_screen` | uključeno | Prikaži QR kod na zaslonu računala |
| `phone_login_warn` | uključeno | Upozori na vrijeme kad se prijava više ne može sama obnoviti |
| `phone_login_minutes` | 5 | Čekaj odobrenje (minuta) (1–30) |
| `phone_login_name` | – | Naziv koji Steam pokazuje za ovo računalo (prazno = automatski) |
| `morning_enabled` (1.9.6) | uključeno | Jutarnji izvještaj: Pošalji izvještaj |
| `morning_hour` / `morning_minute` | 8 / 0 | Sat (0–23) / Minuta (0–59) |
| `morning_days` | [0,1,2,3,4,5,6] | Ovim danima |
| `morning_late_hours` | 6 | Računalo je bilo ugašeno: svejedno pošalji najviše toliko sati kasnije (0 = samo na vrijeme) |
| `morning_parts` | `hours, games, free, ach, errors, now, total, joke` | Što je unutra: `hours` = Odigrano (h), `games` = Igre s najviše sati, `free` = Nove besplatne igre, `ach` = Nova postignuća, `errors` = Greške, `now` = Što trenutačno radi, `total` = Ukupno vrijeme igranja, `joke` = Završna opaska |
| `morning_top` | 3 | Naziva po retku najviše |
| `morning_skip_empty` | isključeno | Ne šalji ništa kad se ništa nije dogodilo |
| `morning_phone` / `morning_desktop` | uključeno / isključeno | Poruka na telefon / Poruka na ovom računalu |
| `morning_push_names` | isključeno | Šalji i nazive igara preko tuđeg push poslužitelja (ntfy) |

## AI pomoćnici (MCP)
| Ključ | Zadano | Značenje |
|---|---|---|
| `ai_enabled` | isključeno | AI pomoćnici uključeni/isključeni |
| `ai_control` | isključeno | dopusti upravljanje (isključeno = samo čitanje) |
| `ai_port` | 8766 | port (samo 127.0.0.1) |
| `ai_key` | – | ključ krajnje točke |
| `ai_blocked_tools` | `[]` | Što AI smije koristiti: Makni kvačicu s nečega i nijedna AI aplikacija to više ne vidi. Sve označeno = preporučeno. |
| `ai_max_page` | 200 | Najviše stavki po odgovoru (10–1000) |
| `ai_lock_tries` | 10 | Pogrešnih ključeva do zaključavanja (3–100) |
| `ai_lock_seconds` | 60 | Vrijeme zaključavanja u sekundama (10–3600) |
| `ai_plugin_link` | isključeno | Neka proširenje/dodatak za Claude samo pronađe adresu i ključ (datoteka samo za tvoj korisnički račun) |

## Proširenje preglednika (2.7.8)

Na Steamovim stranicama u pregledniku pokazuje dokle je igra ovdje stigla: sati, cilj, postignuća, radi li ili ne. Jedan klik je pokreće ili zaustavlja.

| Ključ | Zadano | Značenje |
|---|---|---|
| `browser_enabled` | isključeno | Pusti proširenje preglednika unutra |
| `browser_control` | uključeno | Proširenje smije pokretati i zaustavljati igre. Isključeno: samo gleda. Postignuća ne može nikad otključati, a izostavljene igre ostaju izostavljene. |
| `browser_port` | 8767 | port (samo 127.0.0.1) |
| `browser_key` | – | ključ krajnje točke |
| `browser_lock_tries` | 10 | Pogrešnih ključeva do zaključavanja (3–100) |
| `browser_lock_seconds` | 60 | Vrijeme zaključavanja u sekundama (10–3600) |

## Naredbeni redak i način poslužitelja (1.5.5)
| Ključ | Zadano | Značenje |
|---|---|---|
| `cli_enabled` | uključeno | Ovaj prozor odgovara naredbenom retku (preporučeno) |
| `cli_achievements` | uključeno | Naredbe smiju pokrenuti otključavanje postignuća (svaki put samo s --yes) |
| `server_start` | `playtime` | Način poslužitelja pokreće `playtime` / `achievements` / `both` / `resume` / `none` |
| `server_wait_minutes` | 10 | Minuta čekanja na Steam i njegovu prijavu pri pokretanju (0 = zauvijek) |
| `server_check_seconds` | 60 | Sekundi između dva pogleda je li Steam još tu (0 = nikad) |
| `server_status_minutes` | 30 | Minuta između dva retka stanja u zapisniku (0 = nikad) |
| `server_exit_when_done` | isključeno | Završi način poslužitelja kad nema više posla |
| `server_remote` | uključeno | Način poslužitelja služi i telefonskom daljinskom upravljaču (kad je uključen) |
| `server_ai` | uključeno | Način poslužitelja služi i AI pomoćnicima (kad su uključeni) |

## Međuspremnici
**Sve pod Postavke → „Međuspremnik i katalog Steama”:** opcije za inventar, povijest, tržišne cijene, pakete igara, ProtonDB, vrijeme prelaska, udjele postignuća, obitelj, ljestvice, pingove i slike bile su razasute po drugim stranicama i prozorima. Preselile su se ovamo, poredane po temi; sve tvoje vrijednosti ostaju kakve su bile. (2.4.3)

| Ključ | Zadano | Značenje |
|---|---|---|
| `cache_storage` | `file` | `file` = `steam_cache.db`, `memory` = samo memorija, nakon svakog pokretanja gradi se iznova (1.3.1) |
| `catalog_memory` | `auto` | koliko kataloga Steama leži u RAM-u: `full` = sve, `part` = samo aktivni dio, `auto` = ovisi o ugrađenom RAM-u (2.0.2) |
| `catalog_memory_auto_gb` | `24` | `auto`: sve u RAM-u od ovoliko GB nadalje (2–1024) |
| `catalog_memory_entries` | `5000` | `part`: aplikacije čiji puni podaci ostaju u RAM-u (500–400000) |
| `cache_refresh` | `{}` | pravilo osvježavanja po međuspremniku: `auto`, `never` ili svakih N `minutes`/`hours`/`days` kad je potpun; donja granica 60 min (katalog, provjera profila, Besplatni paketi) ili 15 min (1.3.1) |
| `catalog_prices` | `false` | čuvaj trenutačnu i dosad najnižu cijenu svake plaćene aplikacije u katalogu, najviše jednom dnevno (1.3.1) |
| `profile_scan_scope` | `catalog` | koje igre obuhvaća provjera Steam profila: `library` = samo tvoja biblioteka, `catalog` = tvoja biblioteka, zatim ostatak kataloga Steama (preporučeno); odgovori ostaju svježi najmanje 7 dana bez obzira na `cache_refresh` (1.4.6) |
| `profile_page_delay` | `2.0` | sekunde između dviju stranica trgovine pri provjeri Steam profila, 1–60 (1.4.6) |

## Rasporedi idlanja
| Ključ | Zadano | Značenje |
|---|---|---|
| `schedule_enabled` | `false` | rasporedi uključeni/isključeni (1.3.8) |
| `schedule_rules` | `[]` | do 50 pravila: `name`, `enabled`, `action` (`allow`/`block`), `days` (0 = ponedjeljak), `start`/`end` (`HH:MM`, kraj prije početka = preko ponoći, jednako = cijeli dan), `modes` (`playtime`, `achievements`, `cards`, `free`), `date_from`/`date_until` (`YYYY-MM-DD[ HH:MM]`), `max_parallel` (0 = nepromijenjeno) |
| `schedule_modes` | `{}` | po funkciji: `outside` (`pause`, `stop`, `ignore`) i `auto_start` |
| `schedule_log` | `true` | svako prebacivanje upiši u zapisnik |
| `schedule_apply_parallel` | `true` | pravila smiju smanjiti broj igara istodobno |

## Zapisnik
| Ključ | Zadano | Značenje |
|---|---|---|
| `debug_log_level` | `important` | `off` / `important` / `all` |
| `log_rotate_mb` | 10 | dijeli zapisnik pri ovoj veličini, 0 = nikad |
| `log_keep_files` | 3 | koliko se starih dijelova čuva, 0 = sve |

## Uređivač statistika i postignuća (1.3.7)
| Ključ | Zadano | Značenje |
|---|---|---|
| `stats_editor_enabled` | `true` | ponudi uređivač statistika (desni klik na igru) |
| `stats_confirm` | `always` | pitaj prije spremanja: `always` / `warnings` / `never` |
| `stats_respect_limits` | `true` | poštuj najmanju i najveću vrijednost igre |
| `stats_respect_increment_only` | `true` | poštuj „smije samo rasti” (`false` = samo upozori) |
| `stats_respect_max_change` | `true` | upozori na skokove veće nego što igra dopušta po spremanju |
| `stats_edit_protected` | `false` | svejedno mijenjaj zaštićene statistike |
| `stats_show_protected` / `stats_show_avgrate` | `true` / `true` | prikaži zaštićene statistike / prosječne vrijednosti |
| `stats_warn_percent` / `stats_warn_absolute` | 1000 / 1000000 | upozori od promjene za ovoliko posto / ovaj iznos, 0 = nikad |
| `stats_backup` / `stats_backup_keep` | `true` / 20 | sigurnosna kopija prije spremanja / kopija po igri, 0 = sve |
| `stats_reset_enabled` / `stats_reset_achievements_too` | `false` / `false` | prikaži potpuno vraćanje na početak / vrati na početak i postignuća |
| `stats_save_wait_seconds` | 5 | sekunde čekanja dok Steam ne spremi |
| `stats_float_decimals` | 2 | broj prikazanih decimala |
| `achv_confirm` / `achv_fetch_percent` | `true` / `true` | pitaj prije otključavanja/zaključavanja / učitaj svjetske postotke |
| `achv_default_filter` | `all` | filtar pri otvaranju: `all` / `unlocked` / `locked` / `reachable` / `closed` |
| `achv_allow_protected` | `false` | svejedno mijenjaj zaštićena postignuća |
| `achv_allow_closed` | `false` | Pokušaj i s postignućima iz DLC-ova koji nedostaju i s arhiviranima (2.5.9) |
