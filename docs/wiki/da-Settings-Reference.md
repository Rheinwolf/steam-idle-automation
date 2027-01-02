# Indstillingsoversigt

Alle indstillinger gemmes i `config.json` i datamappen. Navnet i `code` er nøglen i filen.

På en bred skærm viser siden Indstillinger sine grupper i op til tre kolonner: Python fra cirka 2100 px vinduesbredde (to fra 1300 px). Smallere vinduer beholder én kolonne.

## Generelt
| Nøgle | Standard | Betydning |
|---|---|---|
| `api_key` | tom | Steam Web API-nøgle (valgfri, 32 tegn) |
| `steam_id` | auto | dit 17-cifrede SteamID64 |
| `language` | auto | programmets sprog: tom = systemets sprog (ellers engelsk), eller et af `en` `de` `fr` `es` `it` `pt-BR` `nl` `pl` `ru` `uk` `tr` `ja` `zh-CN` `zh-TW` `ko` `ar` `hi` `id` `vi` `th` `bn` `ur` `es-419` `pt-PT` `ms` `cs` `hu` `ro` `sv` `el` `bg` `da` `fi` `nb` `hr` `sk` `lt` `sl` `lv` `et` `ga`; gælder efter en genstart (1.4.0) |
| `language_autofetch` | til | Hent manglende sprog automatisk. Det valgte sprog, et, der er forældet efter en opdatering, og sproget på en telefon, der spørger. Uden dette kun, når du siger det. (3.6.0) |
| `setup_show` | `first` | Vis opsætningsassistenten: `first` (Kun første gang), `always` (Ved hver start), `never` (Aldrig). Den gennemgår de vigtigste indstillinger trin for trin. Efter en start sammen med computeren eller en opdatering åbner den aldrig af sig selv. (2.9.1) |
| `steam_path` | auto | Steam-mappe |
| `steam_library` | `steamclient` | `steamclient` = Steams egen `steamclient64.dll` (anbefales); `game` = fejlsøgning: et spils `steam_api64.dll`, ellers Steams egen. Det gamle `auto` bliver til `steamclient` |
| `check_updates` | til | `update_mode` = `off`: Kig stadig efter nye versioner, og giv mig kun besked |
| `update_mode` | `load` | Automatiske opdateringer: `off` = Fra, `load` = Indlæs kun, og giv mig besked, når opdateringen er klar (anbefales), `auto` = Installer af sig selv, kørende spil fortsætter (1.7.7) |
| `update_check_start` / `update_check_plan` | true / `every` | Kig efter opdateringer, når programmet starter / Kig efter opdateringer, mens det kører: `every` = Igen og igen efter et stykke tid (anbefales), `push` = Så snart en version udkommer (push) (1.7.7, 1.8.5) |
| `update_check_every` / `update_check_unit` | 6 / `hours` | Kig hver (1–999) / Enhed: `minutes` = minutter, `hours` = timer, `days` = dage, `weeks` = uger, `months` = måneder (30 dage) (1.7.7) |
| `update_push_rest_hours` / `update_push_spread_seconds` | 24 / 30 | Push: kig for en sikkerheds skyld stadig hver (timer) / Push: vent efter beskeden en tilfældig tid på op til (sekunder) (1.8.5) |
| `update_install_when` / `update_quiet_minutes` | `unused` / 5 | Godt tidspunkt: `unused` = Når jeg ikke har brugt dette program et stykke tid (anbefales), `away` = Når ingen er ved pc'en (ingen mus, intet tastatur), `no_games` = Når intet spil kører her, `start` = Kun lige efter at programmet er startet, `now` = Straks, når den er indlæst / Vent så længe uden brug (minutter) (1.7.7) |
| `update_hours_on` / `update_hours_from` / `update_hours_to` | false / 2 / 7 | Installer kun på bestemte timer af døgnet / Fra (time, 0 til 23) / Til (time, 0 til 23) (1.7.7) |
| `update_countdown_seconds` / `update_later_hours` / `update_tell_after` | 30 / 4 / true | Giv besked så længe før (sekunder, 0 = slet ikke) / »Senere« betyder: spørg igen efter (timer) / Fortæl mig bagefter, hvad der blev installeret (1.7.7) |
| `qt_update_note` | `system` | Vis besked om opdateringer: `system` = Som en Windows-notifikation, `window` = I programvinduet, `both` = Begge. Hvis Windows holder notifikationen for sig selv (slået fra, fokussession), vises den i vinduet. (2.3.5) |
| `qt_title_update` / `qt_title_log` | true / true | Opdateringsknap i titellinjen / Ændringslog-knap i titellinjen (2.3.5) |
| `qt_title_click` | `now` | Et klik på »Opdater til v…«: `now` = Opdaterer med det samme, `window` = Viser først, hvad der er nyt (2.3.5) |
| `qt_update_card` | true | Lille kort, mens vinduet er væk på grund af en opdatering. Siger, at en opdatering er i gang. Vises ikke, hvis vinduet var skjult eller minimeret. (2.3.5) |
| `update_min_age_hours` / `update_min_gap_hours` | 0 / 0 | Installer kun versioner, der har været ude i mindst (timer) / Lad der gå mindst så lang tid mellem to automatiske opdateringer (timer) (1.7.7) |
| `update_unfinished` | `previous` | Når den nyeste version stadig bygges: `previous` = Tag den nyeste færdige version (anbefales), `wait` = Vent på den nyeste version, `early` = Tag den, så snart filen til denne pc er der (1.7.1) |
| `update_pending_minutes` | 15 | Mens en version bygges, kig igen hvert (minutter) (1.7.1) |
| `update_log_language` / `update_log_others` / `update_log_tests` | "" / false / false | Ændringsloggens sprog ("" = Samme som programmet) / Ændringslog: vis også telefonappen / Ændringslog: vis også linjerne om nye tests (1.7.1) |
| `update_back_updates` | "stay" | Automatiske opdateringer efter en nedgradering: `stay` = Fra, men giv mig stadig besked om nye versioner / `quiet` = Fra, og kig ikke efter nye versioner / `keep` = Lad dem være, som de er (kan trække programmet op igen med det samme) (2.2.0) |
| `update_back_backup` / `update_back_keep` | true / 5 | Kopiér indstillinger og lister før en nedgradering / Behold så mange af disse kopier, 1–50 (2.2.0) |
| `setup_live_update` / `setup_live_wait_minutes` | true / 10 | Et installationsprogram, du selv starter, må opdatere programmet, mens det kører: Spil fortsætter, programmet genstarter af sig selv. Fra: Installationsprogrammet spørger og lukker først programmet, som hidtil. Så stopper spillene. / Vent højst så længe på installationsprogrammet (minutter), 1–60 (1.7.3) |
| `autostart` | fra | start med pc'en (én post ved login pr. udgave) |
| `autostart_resume` | til | fortsæt efter en genstart de tilstande, der kørte |
| `autostart_minimized` | til | start minimeret, når den starter med pc'en |
| `autostart_delay` | 60 | sekunder at vente efter login, før der fortsættes (0–900); venter også på Steam |
| `start_order` | `staged` | `staged` = vindue og oversigt først, resten én ad gangen, `together` = alt på én gang (2.0.4) |
| `start_wait_seconds` | `3` | `staged`: sekunder at vente, efter oversigten er der (0–120) |
| `start_pause_seconds` | `2` | `staged`: sekunder mellem to dele (0–60) |
| `start_limit_seconds` | `90` | `staged`: fortsæt uden oversigten efter så mange sekunder (10–600) |
| `start_pages` | `quiet` | Sider bag oversigten: `quiet` = Byg dem i et roligt øjeblik efter starten (anbefales) · `needed` = Først når jeg åbner dem (sparer hukommelse) · `together` = Dem alle, før vinduet vises (2.5.6) |
| `start_pages_seconds` | `1` | `quiet`: Så længe skal musen hvile før næste side (sekunder) (0–30) (2.5.6) |
| `close_action` | spørg | hvad vinduets X gør: `ask`, `tray` (kør videre ved siden af uret) eller `quit` |
| `minimize_to_tray` | fra | minimeringsknappen skjuler også vinduet ved siden af uret |
| `tray_always` | til | Vis altid ikonet ved siden af uret, mens programmet kører (1.8.7) |
| `tray_keep_shown` | til | Hold ikonet slået til i indstillingerne for proceslinjen (2.7.0) |
| `remember_window` | til | genåbn på samme skærm, sted og størrelse, maksimeret/fuld skærm som sidst |
| `stop_all_buttons` | `both` | Knapper i vinduet (1.9.7): `both` = Begge (anbefales) / `stop` = Kun »Stop alt« / `quit` = Kun »Stop alt og afslut« / `none` = Ingen (stadig i menuen ved siden af uret) |
| `stop_all_hold` | `manual` | Automatiske starter bagefter: `manual` = Hvil, til jeg starter noget (anbefales) / `minutes` = Hvil i en fast tid / `none` = Tilladt med det samme (en tidsplan kan starte igen) |
| `stop_all_hold_minutes` | 60 | Minutters hvile |
| `stop_all_parts` | `playtime, achievements, free, cards, tools, events, pictures, scans` | Hvad »Stop alt« stopper: `playtime` = Spilletid / `achievements` = Præstationer / `free` = Gratispakker / `cards` = Byttekort / `tools` = Marked, nøgler og oprydning i licenser / `events` = Hjælper til begivenheder / `pictures` = Indlæsning af butiksbilleder / `scans` = Søgninger (katalog, gratisliste, priser, ønskeliste) |
| `stop_all_ask` | `never` | Spørg, før der stoppes: `never` = Aldrig, ét klik er nok (anbefales) / `running` = Kun mens noget kører / `always` = Altid |
| `stop_quit_ask` | `never` | Spørg, før der stoppes og afsluttes: `never` = Aldrig, ét klik er nok (anbefales) / `running` = Kun mens noget kører / `always` = Altid |
| `stop_quit_wait_seconds` | 15 | Sekunder, spil får til at slutte pænt ved afslutning |
| `stop_quit_resume` | til | Den næste automatiske start fortsætter det, der kørte |
| `stop_quit_server` | til | Afslut også en servertilstand, der kører i baggrunden |
| `ui_window` | `qt` | Python (1.5.8 til 2.2.7): hvilket vindue der åbnede. Uden virkning siden 2.2.8, der er kun Qt-vinduet |
| `qt_design`, `qt_theme`, `qt_accent`, `qt_glow*` | `fluent`, `auto`, `#66c0f4`, `window` | Python (1.5.8): design, egne farver og det rundtløbende lys (sted, stil, farver, hastighed, bredde …) |
| `rgb_sync` (2.0.9) | fra | Python: Synkroniser pc'ens belysning med appen. Eksperimentelt: endnu ikke testet med rigtige RGB-enheder. Uanset om det virker for dig eller ej, så fortæl os det i et GitHub-issue. |
| `rgb_source` | `auto` | Forbindelse: `auto` = Automatisk: OpenRGB, ellers Windows, `openrgb` = Kun OpenRGB, `windows` = Kun Windows Dynamisk belysning |
| `rgb_host` / `rgb_port` | `127.0.0.1` / 6742 | OpenRGB-serverens adresse / OpenRGB-serverens port |
| `rgb_effect` | `app` | Effekt: `app` = Som i vinduet, `loop`, `comet`, `pulse`, `static` |
| `rgb_colors` | `app` | Farver: `app` = Som i vinduet, `design`, `accent`, `rainbow` |
| `rgb_spread` | `device` | Hvordan lyset fordeles: `device` = Hver enhed viser en hel omgang, `chain` = Ét lys løber gennem alle enheder, `same` = Alle lamper i samme farve |
| `rgb_when` | `always` | Hvornår pc'en lyser: `always` = Altid, `window` = Kun mens dette vindue er forrest, `games` = Kun mens spil kører |
| `rgb_brightness` | 100 | Lysstyrke (procent), 5–100 |
| `rgb_seconds` / `rgb_fps` | 0 / 30 | Sekunder pr. omgang (0 = som i vinduet) / Billeder pr. sekund (30 anbefales) |
| `rgb_reverse` / `rgb_restore` | fra / til | Løb den anden vej rundt / Sæt den gamle belysning tilbage bagefter |
| `rgb_skip` | [] | Enheder, der er med: ✗ |
| `qt_smooth_scroll`, `qt_scroll_*`, `qt_row_height`, `qt_font_scale` | true, `row`, 30, 100 | Python (1.5.8): jævn rulning, stop på hele rækker, rækker pr. hak på musehjulet, rækkehøjde, tekststørrelse |
| `qt_font` | `""` | Skrifttyper – Skrifttype til tekst (3.6.1) |
| `qt_font_title` | `""` | Skrifttyper – Skrifttype til overskrifter (3.6.1) |
| `qt_font_list` | `""` | Skrifttyper – Skrifttype til lister (3.6.1) |
| `qt_font_mono` | `""` | Skrifttyper – Skrifttype til kode og løbende cifre (3.6.1) |
| `font_folders` | `[]` | Skrifttyper – Egne mapper (3.6.1) |
| `font_web` | til | Skrifttyper – Vis gratis skrifttyper, der kan hentes (3.6.1) |
| `font_shuffle` | `false` | Skrifttyper – Skift skrifttype tilfældigt (3.6.6) |
| `font_shuffle_every` | `1` | Skrifttyper – Skift hver (3.6.6) |
| `font_shuffle_unit` | `"days"` | Skrifttyper – Enhed (3.6.6) |
| `font_shuffle_from` | `"program"` | Skrifttyper – Fra hvilke skrifttyper (3.6.6) |
| `font_shuffle_parts` | `"one"` | Skrifttyper – Hvad der skifter (3.6.6) |
| `font_shuffle_kinds` | `sans, serif, display, hand, mono, other` | Skrifttyper – Hvilke typer (3.6.6) |
| `font_shuffle_start` | `false` | Skrifttyper – Også ved hver start af programmet (3.6.6) |
| `font_shuffle_fair` | `true` | Skrifttyper – Ingen to gange, før alle har været i brug (3.6.6) |
| `font_shuffle_tell` | `true` | Skrifttyper – Sig kort, hvilken skrifttype det er nu (3.6.6) |
| `font_favourites` | `[]` | Skrifttyper – Favoritter (3.6.6) |
| `font_sample` | `""` | Skrifttyper – Din prøvetekst (3.6.6) |
| `font_sample_size` | `22` | Skrifttyper – Din testtekst (px) (3.6.6) |
| `font_sample_list` | `false` | Skrifttyper – Også på listen (3.6.6) |
| `qt_list_zoom`, `qt_ui_zoom`, `qt_nav_open` | 115, 100, true | Python (1.7.9): zoom af listerne og af hele vinduet i procent, menu med navne |
| `qt_zoom_snap` | `true` | Zoomtrin retter ind efter hele rækker (anbefales) (3.0.5) |
| `qt_zoom_rows` | `1` | Rækker mere eller mindre pr. zoomtrin (1 anbefales), 1–5 (3.0.5) |
| `review_top` | 8 | Årets tilbageblik: Spil på vagtlisten (3–12) (Python, 1.9.8) |
| `review_ach_runs` | til | Årets tilbageblik: Medregn kørsler, der kun låser præstationer op (Python, 1.9.8) |
| `review_names` | til | Årets tilbageblik: Vis spillenes navne (også i gemte billeder) (Python, 1.9.8) |
| `review_humor` | til | Årets tilbageblik: Udtalelse med et glimt i øjet (Python, 1.9.8) |
| `review_animate` | til | Årets tilbageblik: Sider og stempel bevæger sig (Python, 1.9.8) |
| `review_remind` | til | Årets tilbageblik: Gør opmærksom på det omkring nytår (Python, 1.9.8) |
| `review_steam` | til | Årets tilbageblik: Side med tallene fra Steam Replay. Spørger Steam om dit Replay, når du åbner årets tilbageblik. Intet af det gemmes. (2.6.8) |
| `review_steam_compare` | til | Årets tilbageblik: Vis appens egne tal ved siden af (2.6.8) |
| `review_steam_months` | til | Årets tilbageblik: Timer pr. måned, talt af Steam (2.6.8) |
| `review_steam_top` | 5 | Årets tilbageblik: Mest spillede spil, talt af Steam (0–10) (2.6.8) |
| `review_steam_open` | `browser` | Årets tilbageblik: Åbn Steams egen side: `browser` = i browseren, `steam` = i Steam (2.6.8) |
| `qt_scroll_style` / `qt_row_cache` | `direct` / til | Python: Fornemmelsen ved glidet: `direct` = Starter med det samme, slutter blødt (anbefales), `soft` = Starter og slutter blødt / Hold tegnede rækker klar (blødere rulning, anbefales) (1.7.2) |
| `row_numbers` | til | Python: Nummerér rækkerne i spillisterne (kun en hjælp under rulning, sorterer intet) (1.7.6) |
| `test_appid` | 480 | spil til testknappen |
| `account_confirm` / `account_show_login` / `account_allow_unsaved` | til / fra / fra | Spørg før skift / Vis loginnavne / Tillad også konti uden husket login (Steam spørger så om adgangskoden) |
| `account_after` | `none` (`same`, `last`) | Steam-konti – Efter skiftet: `none` = Start ingenting, `same` = Fortsæt med det, der kørte før, `last` = Start det, der sidst kørte på den konto |
| `account_parts` | `lists, free, targets, library` | Separat for hver konto: `lists` = Færdige spil, `free` = Historik for gratispakker, `targets` = Indstillinger for spilletid og præstationer, `library` = Udelukkelser og biblioteksfiltre |
| `account_start_steam` / `account_silent` / `account_go_online` | til / til / til | Start Steam igen bagefter / Start Steam minimeret / Slå Steams offlinetilstand fra for kontoen |
| `account_force_close` / `account_shutdown_seconds` / `account_login_seconds` / `account_backup_keep` | fra / 60 / 120 / 10 | Tving Steam til at afslutte, hvis det ikke lukker (gemte data i skyen kan blive ufuldstændige) / Sekunder at vente, til Steam er lukket / Sekunder at vente på login / Sikkerhedskopier, der beholdes (0 = alle) |
| `shots_show` | `all` | Skærmbilleder: `all` = Alle billeder, `local` = Kun dem, der ikke er uploadet, `uploaded` = Kun uploadede, `unlisted` = Kun dem, der mangler på Steams liste |
| `shots_sort` | `newest` | Skærmbilleder – Rækkefølge: `newest` = Nyeste først, `oldest` = Ældste først, `largest` = Største først, `smallest` = Mindste først |
| `shots_double` / `workshop_double` | `open` / `web` | Dobbeltklik: `open` = Åbne, `folder` = Åbn mappe, `steam` = Steams skærmbilledhåndtering / `web` = Workshop-side, `steam` = Åbn i Steam, `folder` = Åbn mappe |
| `shots_thumb_size` / `shots_autoscan` / `shots_all_accounts` | `160` / til / fra | Forhåndsvisningens bredde i pixels / Læs, når siden åbnes / Vis alle Steam-konti på denne pc |
| `shots_export_kind` / `shots_export_readable` / `shots_export_folders` | `zip` / til / til | Eksportér: `zip` = Én ZIP-fil, `folder` = En mappe / Navngiv filer efter spil og dato / Én mappe pr. spil |
| `shots_add_date` / `shots_add_quality` / `shots_add_max_side` | `file` / `90` / `0` | Tilføjelse af billeder: `file` = Brug filens dato, `now` = Brug dags dato / JPG-kvalitet i procent / Længste side i pixels (0 = så stor, som Steam tillader) |
| `shots_backup_dir` / `shots_backup_keep` | "" / `20` | Mappe til sikkerhedskopier / Sikkerhedskopier, der beholdes (0 = alle) |
| `workshop_show` / `workshop_titles` | `all` / til | Workshop: `all` = Alle elementer, `outdated` = Kun med en ventende opdatering, `problems` = Kun med et problem, `orphan` = Kun spil, der ikke er installeret / Spørg Steam om navne og nyeste versioner |
| `event_mode` | `remind` (`off`, `auto`) | Steam-begivenheder – Hvad appen må gøre: `off` = Ingenting, `remind` = Mind mig kun om det (ændrer intet på Steam), `auto` = Gennemgå selv køen og tag gratis genstande |
| `event_queue_type` | `new` (`soon`, `releases`) | Steam-begivenheder – Hvilken kø: `new` = Nyt til dig, `soon` = Kommer snart, `releases` = Alle nye udgivelser |
| `event_queue` / `event_queue_always` / `event_sticker` / `event_desktop` / `event_phone` | til / fra / til / til / til | Steam-begivenheder – Gennemgå opdagelseskøen, når udsalget giver noget for det / Også uden et udsalg (giver ingenting) / Tag dagens gratis klistermærke, hvis udsalget har et / Besked på denne pc / Besked på telefonen |
| `event_check_hours` / `event_start_hour` / `event_queues_max` / `event_item_seconds` / `event_days_before` / `event_last_days` | 6 / 0 / 3 / 5 / 1 / 2 | Steam-begivenheder – Timer mellem to tjek [1–48] / Ikke før denne time på dagen (0–23) [0–23] / Højst så mange køer pr. dag [1–10] / Pause pr. spil i sekunder [1–60] / Meld så mange dage i forvejen (0 = kun ved starten) [0–14] / Advar så mange dage før slutningen (0 = aldrig) [0–14] |
| `event_notify` | `sale, open, ending, awards, nextfest` | Steam-begivenheder – Giv besked om: `sale` = Starten på et stort udsalg, `open` = Genstande, der stadig er åbne i dag, `ending` = Slutningen på et udsalg med åbne genstande, `awards` = Steam Awards, `nextfest` = Next Fest med gratis demoer, `fest` = Temafestivaler |
| `gw_on` / `gw_on_time` / `gw_upcoming` / `gw_desktop` / `gw_phone` | til / til / til / til / til | Gratis spil i andre butikker – Kig efter gratis spil i andre butikker / Kig igen, kort efter at et annonceret spil begynder / Vis også annoncerede spil / Besked på denne pc / Besked på telefonen |
| `gw_stores` | `epic, gog, prime` | Gratis spil i andre butikker – Butikker: `epic` = Epic Games, `gog` = GOG, `prime` = Prime Gaming |
| `gw_tell` | `new` | Gratis spil i andre butikker – Giv besked om: `new` = nye gratis spil, `ending` = tilbud, der snart slutter, `next` = annoncerede spil |
| `gw_hours` / `gw_end_hours` | 6 / 6 | Gratis spil i andre butikker – Kig hver (timer) [1–168] / »Slutter snart« fra (timer før slutningen) [1–72] |
| `gw_prime_days` | 34 | Gratis spil i andre butikker – Behold Prime-spil på listen i (dage) [7–120]. Amazon oplyser kun den dag, et spil begynder, aldrig slutningen. Efter så mange dage forlader spillet listen; det kan stadig være tilgængeligt. |
| `gw_extras` / `gw_hide_done` | fra / fra | Gratis spil i andre butikker – Vis også gratis tilføjelser (DLC) / Skjul spil, jeg allerede har |
| `gw_country` | – | Gratis spil i andre butikker – Butiksland. To bogstaver, bestemmer valutaen (DE = euro). |
| `cal_on` / `cal_on_time` / `cal_desktop` / `cal_phone` | til / til / til / til | Udgivelseskalender – Hold øje med ønskelistens udgivelsesdatoer / Kig igen kort efter en udgivelses planlagte time / Besked på denne pc / Besked på telefonen |
| `cal_tell` | `soon, out, moved, dated` | Udgivelseskalender – Giv besked om: `soon` = Udkommer snart, `out` = Er udkommet nu, `moved` = Dato blev flyttet, `dated` = Dato blev annonceret |
| `cal_days_before` / `cal_days_first` / `cal_from_hour` | 1 / 0 / 9 | Udgivelseskalender – Mind mig om det så mange dage før [1–60] / Ekstra påmindelse, dage før (0 = ingen) [0–180] / Påmindelser ikke før (time) [0–23] |
| `cal_extras` / `cal_early` / `cal_rough` / `cal_undated` | til / til / til / til | Udgivelseskalender – Også DLC'er, soundtracks og software / Også udgivelser i Early Access / Også spil med kun måned, kvartal eller år / Også spil helt uden dato |
| `cal_hours` / `cal_past_days` | 12 / 30 | Udgivelseskalender – Kig hver (timer) [1–168] / Behold udkomne spil på listen i (dage) [0–365] |
| `cal_view` | `month` | Udgivelseskalender – Kalenderen åbner som: `month` = Måned, `list` = Liste |
| `cal_week` | `auto` | Udgivelseskalender – Ugen begynder: `auto` = Som i dit system, `monday` = Mandag, `sunday` = Søndag |
| `gn_on` | til | Nyheder om dine spil – Saml nyhederne om mine spil (3.2.4) |
| `gn_games` | `all` | Nyheder om dine spil – Kig på: `all` = alle spil i biblioteket / `played` = spil, jeg har spillet / `recent` = spil fra de seneste to uger (3.2.4) |
| `gn_notify` | `star` | Nyheder om dine spil – Giv besked om nyheder fra: `off` = intet spil / `star` = spil med en stjerne / `recent` = spil fra de seneste to uger og med en stjerne / `played` = alle spil, jeg har spillet / `all` = alle spil (3.2.4) |
| `gn_tell` | `patch, news` | Nyheder om dine spil – Giv besked om: `patch` = Patchnoter / `news` = Nyheder / `press` = Presse (3.2.4) |
| `gn_hours_recent` | 6 | Nyheder om dine spil – Spil med en stjerne og fra de seneste to uger: hver (timer) [1–168] (3.2.4) |
| `gn_hours_played` | 24 | Nyheder om dine spil – Andre spil, jeg har spillet: hver (timer) [1–720] (3.2.4) |
| `gn_hours_rest` | 168 | Nyheder om dine spil – Alt det øvrige: hver (timer) [6–2160] (3.2.4) |
| `gn_most_hour` | 240 | Nyheder om dine spil – Højst så mange forespørgsler til Steam pr. time [10–1200] (3.2.4) |
| `gn_pause` | 2 | Nyheder om dine spil – Pause mellem to spørgsmål (sekunder) [1–60] (3.2.4) |
| `gn_each` | 5 | Nyheder om dine spil – Nyeste indlæg pr. spil [1–20] (3.2.4) |
| `gn_keep_days` | 90 | Nyheder om dine spil – Indlæg forlader listen efter (dage) [7–730] (3.2.4) |
| `gn_bundle` | 60 | Nyheder om dine spil – Saml nyheder til én besked (minutter, 0 = med det samme) [0–1440] (3.2.4) |
| `gn_press` | fra | Nyheder om dine spil – Også artikler fra pressen (3.2.4) |
| `gn_guess` | til | Nyheder om dine spil – Titler som »Update 1.2« tæller som patchnoter, også uden Steams mærke (3.2.4) |
| `gn_translate` | til | Nyheder om dine spil – Vis den oversatte tekst, hvor der er en (3.2.4) |
| `gn_open_reads` | til | Nyheder om dine spil – Når et indlæg åbnes, markeres det som læst (3.2.4) |
| `gn_unread` | fra | Nyheder om dine spil – Begynd kun med ulæste indlæg (3.2.4) |
| `gn_view` | `all` | Nyheder om dine spil – Vis først: `all` = Alt / `patch` = Patchnoter / `news` = Nyheder / `press` = Presse (3.2.4) |
| `gn_desktop` | til | Nyheder om dine spil – Besked på denne pc (3.2.4) |
| `gn_phone` | til | Nyheder om dine spil – Besked på telefonen (3.2.4) |
| `tripwire` / `tripwire_stall` / `tripwire_diff` | til / til / til | Snubletråd – Hold øje med spilletiden (anbefales) / Giv mig besked, når Steam ikke lægger spilletid til / Giv mig besked, når appen og Steam viser forskellige timer |
| `tripwire_minutes` | 120 | Snubletråd – Minutter uden ny spilletid før en alarm (30–1440, anbefalet 120) |
| `tripwire_diff_hours` | 3 | Snubletråd – Tilladt forskel i timer (0,5–100, anbefalet 3) |
| `tripwire_check_minutes` | 10 | Snubletråd – Spørg Steam hvert … minut (5–120, anbefalet 10) |
| `tripwire_confirm` | 3 | Snubletråd – Tjek i træk før en alarm (1–20, anbefalet 3) |
| `tripwire_repeat_hours` | 24 | Snubletråd – Mind mig om det samme problem efter … timer (0 = aldrig, anbefalet 24) |
| `tripwire_learn` / `tripwire_recovered` / `tripwire_desktop` / `tripwire_phone` | til / til / til / til | Snubletråd – Lær, hvor sent Steam plejer at melde, og vent længere, hvis det er nødvendigt (anbefales) / Giv mig også besked, når det er i orden igen / Besked på denne pc / Besked på telefonen |
| `tripwire_restart` | til | Snubletråd – Afslut og genstart et spil, Steam ikke længere tæller (2.8.6) |
| `tripwire_catch_up` | til | Snubletråd – Indhent den tid, der mangler hos Steam (2.8.6) |
| `tripwire_tries` | 2 | Snubletråd – Forsøg pr. spil, før appen giver op (2.8.6) |
| `tripwire_done_minutes` | 30 | Snubletråd – Færdige spil: tilladt afvigelse i minutter (2.8.6) |
| `tripwire_ignore` | tom | Snubletråd – Tjek aldrig disse spil (AppID'er, adskilt med komma) |
| `dice_state` | `any` | Hvad skal jeg spille i dag? – Hvilke spil (2.8.0): `any` = alle, `new` = aldrig rigtig spillet, `started` = startet, `forgotten` = glemte |
| `dice_players` | `any` | Hvad skal jeg spille i dag? – Hvem der spiller: `any` = ligegyldigt, `solo` = alene, `coop` = sammen (co-op), `couch` = på én sofa, `multi` = multiplayer |
| `dice_installed` / `dice_genres` | `any` / `[]` | Hvad skal jeg spille i dag? – Installeret: `any`, `yes`, `no` / Genre |
| `dice_time` / `dice_time_from` / `dice_reviews` | 0 / 0 / 0 | Hvad skal jeg spille i dag? – Gennemført på højst … timer [0–500] / Gennemført på mindst … timer [0–500] / Mindst … % positive anmeldelser [0–100]; 0 = lige meget |
| `dice_count` | 1 | Hvad skal jeg spille i dag? – Spil pr. kast [1–6] |
| `dice_weight` | `equal` | Hvad skal jeg spille i dag? – Kommer oftere op: `equal` = alle ens, `new` = næsten ikke spillet, `reviews` = godt anmeldt, `short` = hurtigt gennemført, `forgotten` = længe urørt |
| `dice_new_hours` / `dice_rest_days` / `dice_repeat` | 1 / 180 / 20 | Hvad skal jeg spille i dag? – »Aldrig rigtig spillet« op til … timer [0–100] / »Glemt« efter … dage uden spil [1–3650] / Gentag ikke de seneste … forslag [0–500] |
| `dice_real` / `dice_free` / `dice_family` | til / til / til | Hvad skal jeg spille i dag? – Tæl kun rigtigt spil: træk den tid fra, denne app har idlet / Også gratis spil / Også spil fra Steam-familien |
| `dice_apps` / `dice_tools` / `dice_demos` / `dice_other` / `dice_unknown` / `dice_animate` | fra / fra / fra / fra / fra / til | Hvad skal jeg spille i dag? – Også programmer / Også værktøjer / Også demoer / Også soundtracks og andet ekstra / Også spil, hvis detaljer mangler / Lad terningen trille |
| `chase_pace` / `chase_pace_hours` | `nonstop` / 12 | Indhentningsberegner – Mine timer pr. dag (3.0.8): `nonstop` = døgnet rundt, `weeks` = som de seneste to uger, `own` = eget tal [1–24] |
| `chase_lead` | 1 | Indhentningsberegner – Så mange timers forspring tæller som overhalet |
| `chase_still` / `chase_same` / `chase_nonstop` | til / til / til | Indhentningsberegner – Vis disse tilfælde: Hvis de stopper / Hvis de fortsætter som før / Hvis de lader det køre døgnet rundt |
| `chase_sort` | `hours` | Indhentningsberegner – Rækkefølge: `hours` = flest timer først, `soon` = hurtigst overhalet først |
| `chase_refresh_hours` | 12 | Indhentningsberegner – Læs offentlige profiler igen efter … timer (0 = kun med knappen) |
| `chase_game` / `chase_rivals` | 0 / `{}` | Indhentningsberegner – Find et spil (AppID) / Spiller |
| `dice_conds` / `dice_match` | `[]` / `all` | Hvad skal jeg spille i dag? – Egne betingelser / Et spil passer, hvis det opfylder: `all` = alle betingelser, `any` = mindst én betingelse |
| `dice_never` / `dice_last` | `[]` / `[]` | Hvad skal jeg spille i dag? – Foreslås aldrig (AppID'er) / Gentag ikke de seneste … forslag (AppID'er) |
| `awake_on` | til | Pc'ens slumre – Hold pc'en vågen, mens noget kører (2.7.9) |
| `awake_parts` | `playtime, achievements, free, cards` | Pc'ens slumre – Hold vågen for: `playtime` = Spilletid, `achievements` = Præstationer, `free` = Gratispakker, `cards` = Kortfarming |
| `awake_display` / `awake_paused` / `awake_standby` / `awake_battery` | fra / til / fra / fra | Pc'ens slumre – Hold også skærmen tændt / Også mens noget kun venter (eget spil, tidsplan, internet, Steam) / Også mens der kun ventes på nye spil / Også på batteri |
| `awake_battery_min` | 30 | Pc'ens slumre – På batteri kun ned til (procent) [5–100] |
| `inv_on` | fra | Usynlig for venner – Skjul mig for venner, mens spil idler (3.2.9) |
| `inv_status` | `invisible` | Usynlig for venner – Status under idling: `invisible` = Usynlig, chatten virker stadig (anbefales) / `offline` = Offline, uden chat (3.2.9) |
| `inv_after` | `before` | Usynlig for venner – Status bagefter: `before` = Som før (anbefales) / `online` = Online / `away` = Ikke til stede / `busy` = Optaget / `nothing` = Forbliv skjult (3.2.9) |
| `inv_parts` | `playtime, achievements, cards` | Usynlig for venner – Skjul mig under: `playtime` = Spilletid / `achievements` = Præstationer / `cards` = Kortfarming (3.2.9) |
| `inv_paused` | til | Usynlig for venner – Forbliv skjult, mens spillene er på pause (3.2.9) |
| `inv_own` | fra | Usynlig for venner – Vis mig, mens jeg selv spiller (3.2.9) |
| `inv_delay` | 60 | Usynlig for venner – Kom tilbage efter det sidste spil (sekunder) [0–3600] (3.2.9) |
| `inv_respect` | til | Usynlig for venner – Lad min status være, hvis jeg har ændret den i mellemtiden (3.2.9) |
| `inv_strict` | fra | Usynlig for venner – Start først spil, når jeg er skjult (3.2.9) |
| `inv_window` | fra | Usynlig for venner – Kun på bestemte tidspunkter (3.2.9) |
| `inv_from` | 8 | Usynlig for venner – Fra (time) [0–23] (3.2.9) |
| `inv_to` | 18 | Usynlig for venner – Til (time) [0–23] (3.2.9) |
| `inv_tell` | `trouble` | Usynlig for venner – Besked på pc og telefon: `trouble` = Kun hvis noget går galt / `all` = Hver gang / `none` = Aldrig (3.2.9) |
| `after_action` | `none` | Pc'ens slumre – Når alt er færdigt: `none` = Forblive tændt, `sleep` = Gå i slumre, `hibernate` = Gå i dvale, `shutdown` = Lukke ned |
| `after_parts` | `playtime, achievements, free, cards` | Pc'ens slumre – Disse skal være færdige |
| `after_idle_minutes` / `after_countdown` / `after_snooze` | 10 / 120 / 30 | Pc'ens slumre – Ingen ved mus og tastatur i (minutter, 0 = kig ikke efter) [0–240] / Nedtælling til at annullere (sekunder) [30–3600] / »Senere« venter (minutter) [5–480] |
| `after_schedule` / `after_respect` / `after_repeat` | fra / til / fra | Pc'ens slumre – Slutningen på en tidsplans timer tæller som færdig / Vent, mens et andet program holder pc'en vågen (film, download) / Hver gang (ellers kun én gang, derefter forbliver den tændt igen) |
| `after_window` / `after_from` / `after_to` | fra / 22 / 7 | Pc'ens slumre – Kun på bestemte tidspunkter / Fra (time) / Til (time) |
| `after_desktop` / `after_phone` | til / til | Pc'ens slumre – Besked på denne pc / Besked på telefonen |
| `cost_on` | til | Strømudgifter – Vis strømudgifterne (3.0.9) |
| `cost_watts` | 60 | Strømudgifter – Pc'ens strømforbrug under idling (watt) [1–3000] (3.0.9) |
| `cost_price` / `cost_currency` | 0.373 / `EUR` | Strømudgifter – Pris pr. kWh [0–10000] / Valuta (3.0.9) |
| `cost_anyway` | `never` | Strømudgifter – Ville pc'en være tændt alligevel?: `never` = Nej, den kører kun for at idle, `hours` = Ja, på bestemte tidspunkter, `always` = Ja, altid (3.0.9) |
| `cost_from` / `cost_to` | 8 / 23 | Strømudgifter – Tændt alligevel fra (time) / Tændt alligevel til (time) (3.0.9) |
| `cost_days` | `0, 1, 2, 3, 4, 5, 6` | Strømudgifter – På disse dage: `0` = Man, `1` = Tir, `2` = Ons, `3` = Tor, `4` = Fre, `5` = Lør, `6` = Søn (3.0.9) |
| `cost_extra_watts` | 5 | Strømudgifter – Ekstra forbrug ved idling, mens pc'en er tændt alligevel (watt) [0–1000] (3.0.9) |
| `cost_parts` | `playtime, achievements` | Strømudgifter – Hvad der tæller: `playtime` = Spilletid, `achievements` = Præstationer (3.0.9) |
| `cost_main` | `month` | Strømudgifter – Stort tal: `today` = I dag, `week` = Seneste 7 dage, `month` = Denne måned, `year` = Dette år, `all` = Alt registreret (3.0.9) |
| `cost_night` | fra | Strømudgifter – Anden pris på bestemte tidspunkter (natpris) (3.0.9) |
| `cost_night_price` / `cost_night_from` / `cost_night_to` | 0.3 / 22 / 6 | Strømudgifter – Anden pris pr. kWh [0–10000] / Anden pris fra (time) / Anden pris til (time) (3.0.9) |
| `net_watch` | til | Internetafbrydelse – Opdag, når internettet er væk (anbefales) (2.5.1) |
| `net_check_minutes` | 1 | Internetafbrydelse – Tjek hvert … minut, om internettet er der (1–60, anbefalet 1) (2.5.1) |
| `net_compare` | til | Internetafbrydelse – Sammenlign med Steam bagefter (anbefales) (2.5.1) |
| `net_compare_minutes` | 120 | Internetafbrydelse – Giv Steam så mange minutter til at melde (30–720, anbefalet 120) (2.5.1) |
| `net_catch_up` | til | Internetafbrydelse – Indhent manglende spilletid og præstationer (anbefales) (2.5.1) |
| `net_min_minutes` | 2 | Internetafbrydelse – Meld kun afbrydelser fra så mange minutter (0–120, anbefalet 2) (2.5.1) |
| `net_note_back` | til | Internetafbrydelse – Fortæl mig, når internettet er tilbage (anbefales) (2.5.1) |
| `net_note_result` | til | Internetafbrydelse – Fortæl mig, hvad sammenligningen viste (anbefales) (2.5.1) |
| `net_board` | til | Internetafbrydelse – Vis resultatet én gang som en tavle i telefonappen (anbefales) (2.5.1) |
| `net_desktop` | til | Internetafbrydelse – Besked på denne pc (2.5.1) |
| `net_phone` | til | Internetafbrydelse – Besked på telefonen (2.5.1) |
| `net_keep` | til | Internetafbrydelse – Gem en historik over internetafbrydelser. Hver afbrydelse skrives i denne pc's cachedatabase med start, slutning og varighed og med det, sammenligningen med Steam viste. Pc og telefon viser det under »Internet og IP-adresser«. (2.8.5) |
| `net_keep_days` | 365 | Internetafbrydelse – Gem afbrydelser i (dage). 0 = for altid. Højst de nyeste 5.000 afbrydelser gemmes. (2.8.5) |
| `net_keep_short` | til | Internetafbrydelse – Notér også korte afbrydelser uden besked (2.8.5) |
| `net_public_ip` | til | Internetafbrydelse – Slå adressen på internettet op. Spørger Cloudflare, hvilken adresse denne pc kommer fra, og kun mens nogen ser på oversigten på pc'en eller telefonen. Intet andet sendes. (2.8.5) |

## Bibliotek
| Nøgle | Standard | Betydning |
|---|---|---|
| `include_games` / `include_free` / `include_apps` / `include_tools` / `include_extra` | til | hvad der regnes som bibliotek |
| `include_demos` | fra | Demoer. Fra: Ingen demo får spilletid, uanset hvordan den ville blive startet. Det er Steam selv, der siger, hvad der er en demo, ikke navnet. (4.0.6) |
| `include_unclear` | fra | Titler, Steam ikke placerer. Steam siger ikke, om det er demoer. Så længe dette er slået fra, får de ingen spilletid. (4.0.6) |
| `extra_appids` | tom | AppID'er tilføjet i hånden |
| `excluded` | spil med anti-cheat | aldrig startet |
| `hidden_games` | `[]` | Skjulte spil (AppID'er) (3.2.2) |
| `hide_places` | `library, tools, files, phone` | Skjul i: `library` = Spilletid og præstationer, `tools` = Statistik, rapporter og værktøjer, `files` = Gemte spil, skærmbilleder og Workshop, `phone` = Telefonapps, stemme og AI (3.2.2) |
| `hide_running` | fra | Vis et skjult spil, mens det kører (3.2.2) |
| `hide_alone` | fra | Idle ikke skjulte spil, og lås ikke deres præstationer op (3.2.2) |
| `hide_sums` | til | Medregn skjulte spil i totaler og fremskridt (3.2.2) |
| `hide_note` | til | Vis under listen, hvor mange spil der er skjult (3.2.2) |
| `auto_refresh_minutes` | 3 | genindlæs biblioteket under kørslen, 0 = fra |
| `watch_for_new_games` | til | standby i stedet for at slutte |
| `pic_library` / `pic_steam_lookup` / `pic_sgdb` | til / til / til | Spilbilleder – Vis billeder i bibliotekslisten / Slå billedet til nyere spil op hos Steam / Udfyld hullerne fra SteamGridDB (1.6.8) |
| `sgdb_key` | tom | SteamGridDB-nøgle. Gratis: Log på dér med Steam, og kopiér nøglen fra API-siden. Den gemmes krypteret. |
| `pic_sgdb_style` | `any` | Stil for SteamGridDB-billeder: `any` = Bedst bedømte, enhver stil, `alternate` = Anden grafik, `blurred` = Sløret baggrund, `white_logo` = Hvidt logo, `material` = Fladt og enkelt, `no_logo` = Uden logo |
| `pic_sgdb_humor` / `pic_sgdb_nsfw` | fra / fra | Tillad sjove billeder / Tillad billeder mærket som for voksne |
| `pic_retry_days` | 14 | Søg igen efter manglende billeder efter (dage), 1–365 |
| `qt_pic_preload` / `qt_pic_prefetch` / `qt_pic_memory_mb` | til / til / 256 | Python: Læs alle gemte billeder ind i hukommelsen efter starten (anbefales) / Hent stille og roligt manglende billeder til hele biblioteket fra Steam (anbefales) / Hukommelse til billeder (MB, 256 anbefales), 8–8192 (1.7.2, 1.7.4) |
| `pic_store_lists` | til | Vis også billeder i Butikssøgning og Gratispakker (1.7.4) |
| `spic_on` / `spic_paused` | fra / fra | Billeder fra hele Steam-butikken / Sat på pause af dig (1.7.4) |
| `spic_scope` | `store` | Hvilke billeder: `store` = Hele butikken (bibliotek og ønskeliste først), `library` = Kun mit bibliotek, `wishlist` = Kun min ønskeliste (1.7.4) |
| `spic_size` | `normal` | Billedstørrelse: `small` = Lille, 231 x 87 (cirka 12 KB hver), `normal` = Normal, 460 x 215 (cirka 42 KB hver, anbefales), `large` = Stor, 920 x 430 (cirka 95 KB hver) (1.7.4) |
| `spic_games` / `spic_dlc` / `spic_demos` / `spic_software` / `spic_other` / `spic_soon` | til / til / til / til / til / til | Billeder af spil / Billeder af DLC / Billeder af demoer / Billeder af software / Alt andet (soundtracks, videoer, mods, hardware) / Også det, der ikke er udkommet endnu (1.7.4) |
| `spic_min_reviews` | 0 | Kun spil med mindst så mange anmeldelser (0 = alle) (1.7.4) |
| `spic_folder` | "" | Hvor disse billeder gemmes (1.7.4) |
| `spic_cap_gb` / `spic_min_free_gb` | 0 / 5 | Højst plads til disse billeder (GB, 0 = ingen grænse) / Lad altid så meget være ledigt på drevet (GB) (1.7.4) |
| `spic_parallel` / `spic_per_second` / `spic_mbit` | 6 / 20 / 0 | Billeder på samme tid (6 anbefales) / Billeder pr. sekund, højst (20 anbefales, skåner Steams servere) / Hastighedsgrænse (Mbit/s, 0 = ingen) (1.7.4) |
| `spic_when` | `always` | Hvornår der indlæses: `always` = Altid, i baggrunden (anbefales), `idle` = Kun når appen ikke laver andet, `window` = Kun på bestemte tidspunkter (1.7.4) |
| `spic_from_hour` / `spic_to_hour` | 22 / 7 | Fra (time, 0–23) / Til (time, 0–23) (1.7.4) |
| `spic_pause_playing` / `spic_refresh_days` | til / 90 | Hold pause, mens jeg spiller (anbefales) / Led efter ændrede billeder efter (dage, 0 = aldrig) (1.7.4) |
| `family_enabled` / `include_family` / `family_show_all` / `family_owner_column` / `family_playtime` | til / til / til / til / til | Steam-familie (lånte spil) (1.6.9) – Læs Steam-familien / Familie (lånt) / Vis også spil, der kan lånes, og som jeg aldrig har spillet / Vis kolonnen »Ejer« i biblioteket / Læs, hvem der spillede hvilket spil og hvornår |
| `family_idle` / `family_achievements` | fra / fra | Idle lånte spil (spilletid) / Lås præstationer op i lånte spil |
| `family_quiet_days` | 14 | Lad et spil være i fred, hvis andre har spillet det de seneste … dage (0 = fra) [0–365] |
| `family_min_copies` | 1 | Kun spil, som familien ejer mindst … gange [1–6] |
| `family_max_parallel` | 0 | Lånte spil på samme tid (0 = ingen ekstra grænse) [0–32] |
| `family_guard_own_days` | 0 | Lad også mine egne delte spil være i fred, hvis andre har spillet dem de seneste … dage (0 = fra) [0–365] |
| `family_skip_members` | tom | Idle aldrig spil fra disse personer (Navne eller SteamID64, adskilt med kommaer) |
| `family_refresh_hours` | 24 | Spørg Steam igen efter … timer [1–720] |

## Spilletid
| Nøgle | Standard | Betydning |
|---|---|---|
| `skip_above_hours` | 100 | målspilletid, 0 = intet mål |
| `hours_per_game` | 12 | øvre grænse pr. kørsel, 0 = ingen |
| `max_parallel` | 30 | spil på én gang (1–32) |
| `slot_share` | fra | Brug ledige præstationspladser til spilletid |
| `slot_share_total` | 32 | Pladser til begge tilstande tilsammen (1–32) |
| `slot_share_pick` | `most_left` | Hvilket spil gør plads: `most_left` = Længst fra sit mål / `least_left` = Nærmest sit mål / `newest` = Startet sidst / `longest_run` = Har kørt længst |
| `slot_share_same_game` | til | Hvis det ventende spil selv idler, bruger det sin egen plads |
| `playlist_active` | `""` | Hvad der kører (2.0.8): `""` = Hele biblioteket / `@paid` = Kun betalte spil / `@free` = Kun gratis spil / `@free_first` = Gratis spil først, derefter betalte spil / `@paid_first` = Betalte spil først, derefter gratis spil / `@touch` = Spil hvert spil i et par minutter (3.0.3) / `id` = Spillelister |
| `playlists` | `[]` | Spillelister: `name`, `games` (≤ 32), `goal` = `endless` (til du stopper det) / `total` (til hvert spil har X t) / `each` (X t pr. spil, og så stop) / `app` (mål fra indstillingerne), `hours`, `parallel` (Spil på samme tid (0 = automatisk)), `order` = `list` (som på denne liste) / `app` (som valgt over biblioteket), `excluded` (Kør også spil fra udelukkelseslisten) |
| `playlist_paid` | `goal: app` | Kun betalte spil: `goal`, `hours`, `parallel`, `unsold` (Også spil, Steam ikke længere sælger (pris ukendt)) |
| `playlist_split` | `goal: app` | Gratis spil først, derefter betalte spil / Betalte spil først, derefter gratis spil / Kun gratis spil: `goal`, `hours`, `parallel`, `fill` (Lad den nederste tabel bruge pladser, som den øverste lader stå tomme), `unknown` (Spil uden en pris), `family` (Spil lånt fra familien) = `free` / `paid` / `skip` (3.0.3) |
| `touch_minutes` | `5` | Spil hvert spil i et par minutter: Minutter pr. spil, 1–600 (3.0.3) |
| `touch_games` | `all` | Hvilke spil: `all` = Alle spil sammen / `free_first` / `paid_first` / `free` / `paid` (3.0.3) |
| `touch_extra_minutes` | `1` | Ekstra minutter, 0–30. Steam tæller hele minutter og lidt forsinket. Med en lille reserve nås målet med sikkerhed. (3.0.3) |
| `touch_parallel` | `0` | Spil hvert spil i et par minutter: Spil på samme tid (0 = automatisk), 0–32 (3.0.3) |
| `run_save_restart` | `all` | Når du gemmer, mens spil kører: `all` = Stop alle spil, og start så igen / `needed` = Genstart kun spil, hvis tid ændres. For indstillingerne med en Gem-knap. Den tid, spillene kørte, tæller uanset hvad. (3.1.6) |
| `plan_active` | `""` | Hvilken plan der kører: `id` (3.1.7) |
| `plans` | `[]` | En plan består af blokke, der kører efter hinanden. Hver blok siger hvilke spil, hvor længe og i hvilken rækkefølge. `name`, `blocks`: `games` = `all` / `paid` / `free` / `list:id`; `goal` = `hours` / `random` / `each` / `price` / `combo` / `beat` / `touch` / `list` / `endless`; `hours`, `cap`, `low`, `high`, `share`, `minutes`, `parallel`, `order`, `wait`, `remember` (3.1.7) |
| `list_start_tab` | `all` | Første liste i en visning: `all` = Alle / `open` = Åbne / `done` = Færdige / `skipped` = Sprunget over (3.0.3) |
| `list_start_when` | `switch` | Hvornår den vælges: `switch` = Hver gang du skifter til en visning / `start` = Kun ved programstart, derefter husker hver visning sin liste (3.0.3) |
| `list_start_playtime` | `""` | Første liste i en visning – Spilletid: `""` = Samme som for alle visninger (3.0.3) |
| `list_start_achievements` | `""` | Første liste i en visning – Præstationer: `""` = Samme som for alle visninger / `checked` = Tjekket (3.0.3) |
| `list_start_free` | `""` | Første liste i en visning – Gratispakker: `""` = Samme som for alle visninger (3.0.3) |
| `slot_share_resume` | `first` | Spil på pause fortsætter: `first` = først, før alle andre / `queue` = i den normale rækkefølge |
| `slot_share_batch` | 1 | Gør plads, når så mange spil venter |
| `slot_share_wait_minutes` | 60 | … eller efter så mange minutters ventetid (0 = aldrig) |
| `slot_share_keep_minutes` | 5 | Sæt ikke spil på pause, der bliver færdige inden for (minutter) |
| `slot_share_min_run_minutes` | 0 | Lad hvert spil køre mindst (minutter) |
| `slot_share_return_seconds` | 30 | Giv pladsen tilbage efter (sekunder) |
| `slot_share_slow_minutes` | 30 | Oplåsning tæller som langsom fra (minutter pr. spil) |
| `slot_share_slow_max` | 0 | Langsomme oplåsninger på samme tid (0 = ingen ekstra grænse) |
| `playtime_order` | `least_left` | rækkefølge |
| `target_mode` | `hours` | `hours`, `price`, `combo`, `beat` |
| `price_source` / `price_goal` / `price_max_hours` / `price_country` / `itad_key` | `regular` / 0.00 / 0 / `DE` / tom | mål for pris pr. time |
| `paid_on` | fra | Betalte priser – Læs selv købshistorikken (3.3.0) |
| `paid_days` | 1 | Betalte priser – Læs igen efter dage [1–30] (3.3.0) |
| `paid_else` | `regular` | Betalte priser – Spil uden et kendt køb: `regular` = Brug den normale Steam-pris / `current` = Brug dagens Steam-pris / `none` = Udelad dem (3.3.0) |
| `paid_split` | `price` | Betalte priser – Flere spil i ét køb: `price` = Del efter normale priser / `even` = Del ligeligt (3.3.0) |
| `paid_dlc` | fra | Betalte priser – Læg DLC'er og soundtracks til prisen på deres spil (3.3.0) |
| `paid_gifts` | til | Betalte priser – Medregn gaver til andre som brugt (3.3.0) |
| `paid_ingame` | til | Betalte priser – Medregn køb inde i spil som brugt (3.3.0) |
| `paid_guard` | til | Betalte priser – Refunderingsbeskyttelsen tæller fra den rigtige købsdag (3.3.0) |
| `paid_tell` | `deadline, cheaper` | Betalte priser – Giv besked om: `deadline` = Refunderingsfristen slutter snart / `cheaper` = Et spil, jeg stadig kan returnere, er blevet billigere (3.3.0) |
| `paid_tell_days` | 2 | Betalte priser – Fortæl mig det dage før fristen [1–13] (3.3.0) |
| `paid_cheaper` | 20 | Betalte priser – Fortæl mig det fra så mange procent billigere [1–90] (3.3.0) |
| `paid_desktop` | til | Betalte priser – Besked på denne pc (3.3.0) |
| `paid_phone` | til | Betalte priser – Besked på telefonen (3.3.0) |
| `beat_kind` / `beat_next_best` / `beat_factor` / `beat_extra_hours` / `beat_min_hours` / `beat_max_hours` / `beat_min_reports` / `beat_missing` | `main` / `true` / 100 / 0 / 0 / 0 / 1 / `skip` | gennemspilningstid som mål (1.6.4) |
| `igdb_client_id` / `igdb_client_secret` / `beat_column` / `beat_cache_days` | – / – / `true` / 30 | IGDB-adgang, kolonne i biblioteket, dage, før IGDB spørges igen (1.6.4) |
| `refund_guard` / `refund_guard_days` / `refund_guard_hours` | til / 14 / 2.0 | refunderingsbeskyttelse |
| `licence_check` / `licence_retry_days` | til / 7 | Udelad spil uden licens / Spørg Steam igen efter (dage) [1–365] (1.7.5) |
| `dlc_check` | til | Udelad præstationer fra DLC'er, der ikke er på kontoen (2.4.5) |
| `dlc_archived` | til | Udelad også arkiverede præstationer (2.4.5) |
| `dlc_button` | til | Vis »Manglende DLC'er« over listen (2.4.5) |
| `dlc_prices` | til | Slå op, hvad de manglende DLC'er koster (2.4.5) |
| `dlc_retry_days` | 7 | Tjek sådanne spil igen efter (dage) (2.4.5) |
| `dlc_click_minutes` | 10 | Tjek igen, efter at et DLC er åbnet i Steam (minutter) (2.4.5) |
| `dlc_price_hours` | 24 | Behold priser på manglende DLC'er i (timer) (2.4.5) |
| `achs_on` | til | Siden »Sæt« i præstationsvinduet (2.5.9) |
| `achs_run` | til | Den automatiske kørsel holder sig til målene (2.5.9) |
| `achs_goal` | 100 | Mål pr. sæt (%) (2.5.9) |
| `achs_goal_dlc` | 100 | Mål pr. DLC-sæt (%) (2.5.9) |
| `achs_pick` | almindelig | Hvilke der kommer først under 100 %: `common` = Mest almindelige først (anbefales), `rare` = Sjældneste først, `order` = I spillets rækkefølge, `random` = Tilfældigt (2.5.9) |
| `achs_sort` | steam | Rækkefølge af sættene: `steam` = Som på Steam, `name` = Efter navn, `least` = Mindst fremskridt først, `most` = Mest fremskridt først, `size` = Største sæt først (2.5.9) |
| `achs_show` | alle | Sæt, der vises først: `all` = Alle sæt, `open` = Mangler stadig, `done` = Har nået målet, `closed` = Uden for rækkevidde (2.5.9) |
| `achs_single` | til | Også for spil med et enkelt sæt (2.5.9) |
| `achs_column` | til | Kolonnen »Sæt« på listen over præstationer (2.5.9) |
| `achs_english` | fra | Navne på sættene på engelsk (2.5.9) |
| `pause_when_playing` / `pause_ignore` | til / tom | hold pause, mens du spiller |
| `limit_watch` | til | Fortæl mig det, når jeg selv starter et spil, og alle Steam-pladser er optaget (1.9.9) |
| `limit_watch_action` | `room` | Hvad der så sker: `tell` = Giv mig kun besked / `room` = Fortæl mig det, og et idle-spil gør plads |
| `limit_watch_pick` | `most_left` | Hvilket spil gør plads: `most_left` = Længst fra sit mål / `least_left` = Nærmest sit mål / `newest` = Startet sidst / `longest_run` = Har kørt længst |
| `limit_watch_total` | 32 | Tæller som fuldt over så mange spil (1–32) |
| `limit_watch_seconds` | 5 | Tjek hver (sekunder) |
| `limit_watch_after_seconds` | 0 | Først når mit spil har kørt i (sekunder) |
| `limit_watch_repeat_minutes` | 0 | Mind mig hver (minutter, 0 = én gang pr. spil) |
| `limit_watch_desktop` | til | Notifikation på denne pc |
| `limit_watch_phone` | til | Besked i telefonappen |
| `limit_watch_room_default` | til | Det engangsskift til `room` (2.1.7) er gjort |
| `other_device_enabled` / `other_device_action` / `other_device_modes` | til / `pause` (`notify`) / `playtime, achievements, cards` | Spil på en anden enhed |
| `other_device_check_seconds` / `other_device_resume_minutes` / `other_device_error_minutes` | 60 / 2 / 15 | Sekunder mellem to tjek / Minutter at vente, efter spillet er slut / Fortsæt efter så mange minutter uden svar (0 = bliv ved med at vente) |
| `other_device_devices` / `other_device_profile` / `other_device_nonsteam` / `other_device_skip_devices` | til / til / fra / tom | Spørg mine Steam-enheder, der er logget på (Steam-login) / Spørg Steam-profilen (Web API-nøgle) / Medregn også spil uden for Steam (kun enhedsliste) / Enheder, der ikke tæller |
| `rank_card` | til | Vis placeringsjægeren på statistiksiden (1.9.5) |
| `rank_cards_first` | til | Vis talkortene over placeringsjægeren (3.0.1) |
| `rank_view` | `all` | Nedtælling og mål for: `all` = Alt / `paid` = Kun betalte spil / `known` = Tæller for Steam (2.4.9) |
| `rank_table` | til | Vis tabellen »alt / kun betalte spil« (2.4.9) |
| `rank_goal_mode` | `list` | Mål: `list` = fra en liste / `step` = hver gang der er gået så mange timer |
| `rank_goals` | `10000; 20000; 50000; 100000; 250000; 500000; 1000000` | Liste over mål. Adskilt med semikolon, 50k er i orden. Et navn gør det til en rival: Ven = 40k. Rivaler tæller i begge tilstande. |
| `rank_step_hours` | 2000 | Et mål for hver … timer |
| `rank_step_rows` | 5 | Hvor mange af dem der vises |
| `rank_far_goal` | 100000 | Andet mål ved siden af, i timer (0–100000000). Et fjernt mål med sin egen nedtælling ved siden af den for næste trin. 0 slår det fra; når det er nået, forsvinder det. |
| `rank_stripes` | `rows` | Farv listen over placeringer og mål: `rows` = hver anden række / `columns` = hver anden kolonne / `both` = rækker og kolonner / `off` = slet ikke (3.0.1) |
| `rank_clock` | `seconds` | Nedtælling: `seconds` = på sekundet / `minutes` = på minuttet / `days` = i dage |
| `rank_titles` | til | Vis min rangtitel |
| `rank_decimals` | 3 | Decimaler i den samlede spilletid (0–20). For det store tal på statistiksiden og i telefonappen; små kort forbliver korte. Steam selv tæller kun minutter, programmet tæller alt finere live. Dets ur slutter ved nanosekunder: ps, fs og derunder er ren pynt. |
| `rank_split` | til | Fra 4 decimaler opdelt i timer, minutter, sekunder, millisekunder og så videre |
| `rank_live_rate` | 10 | Opdateringer pr. sekund, når den er delt op (1–30) |
| `rank_days` | `total` | Omregn den samlede spilletid til dage nedenunder: `total` = Dage med en decimal (730,4 dage) / `split` = Dage, timer, minutter og sekunder / `off` = Fra |
| `rank_pace` | `auto` | Tempo: `auto` = automatisk / `measured` = målt af appen / `two_weeks` = Steams seneste to uger / `plan` = bedste tilfælde (alle pladser døgnet rundt) |
| `rank_window_days` | 7 | Mål over de seneste … dage |
| `rank_min_hours` | 12 | Stol på målingen efter … timer |
| `rank_history_days` | 0 | Gem den målte historik i … dage. 0 = for altid. Historikken er ét tal i timen, senere ét om dagen. |
| `rank_count_free` | til | Medregn gratis spil |
| `rank_count_apps` | til | Medregn programmer |
| `rank_count_tools` | til | Medregn værktøjer (4.0.6) |
| `rank_count_family` | fra | Medregn lånte familiespil |
| `rank_paid_unsold` | fra | Medregn spil, der ikke længere sælges, som betalte (2.4.9) |
| `rank_ladder` | fra | Spørg Steam Ladder om min placering. Sender dit Steam-ID og din nøgle til steamladder.com, intet andet. Alt ovenfor virker uden. (2.1.2) |
| `ladder_key` | `""` | Steam Ladder-nøgle. Kommer fra din konto på steamladder.com. Den gemmes krypteret. |
| `rank_ladder_area` | `country` | Vis rivaler fra: `country` = mit land / `region` = min region (3.0.0) / `world` = hele verden |
| `rank_ladder_minutes` | 10 | Indlæs tallene fra Steam Ladder igen hvert … minut. 0 = kun med knappen. (3.0.0) |
| `rank_ladder_rows` | 5 | Hvor mange rivaler der vises |
| `rank_ladder_patron` | fra | Jeg støtter Steam Ladder på Patreon. Steam Ladder opdaterer så selv din profil hver time. Appen sætter det ikke længere i gang, den indlæser kun tallene. (4.0.7) |
| `rank_ladder_refresh` | til | Lad Steam Ladder læse min profil igen, før der spørges. Uden dette kan din placering bygge på gamle timer. Højst hver 4. time. (2.9.2) |
| `rank_ladder_refresh_hours` | 4 | Lad mine timer blive læst igen hver … time. På faste tidspunkter, talt fra midnat. 4 = kl. 0, 4, 8, 12, 16 og 20. Hvis Steam Ladder afviser, prøver appen igen hvert minut. (3.0.0) |
| `rank_places` | til | Vis de næste placeringer, også langt under top 100 (2.9.2) |
| `rank_place_rows` | 5 | Hvor mange næste placeringer der vises (2.9.2) |
| `rank_place_step` | 0 | Trin mellem placeringerne. 1 = hver eneste placering. 0 = automatisk: runde tal, der passer til din placering. (2.9.2) |
| `rank_place_since` | `day` | Sammenlign min placering med: `day` = dagen før, `week` = for en uge siden, `month` = for en måned siden, `start` = det allerførste kig (2.9.2) |
| `party_on` | til | Fejr det, når den samlede spilletid når et mål (3.0.7) |
| `party_goals` | `20000` | Mål at fejre. Adskil dem med ; og giv dem et navn, hvis du vil: 20k; Halvvejs = 50000 (3.0.7) |
| `party_source` | `own` | Fejr: `own` = kun disse mål / `countdown` = nedtællingens mål / `both` = begge (3.0.7) |
| `party_view` | `all` | Den samlede tid, der tæller: `all` = Alt / `paid` = Kun betalte spil / `known` = Tæller for Steam (3.0.7) |
| `party_late_days` | 7 | Hold en glemt fest op til … dage senere. Til mål, der blev passeret, før appen kunne fejre dem. 0 = aldrig. (3.0.7) |
| `party_show` | `note` | På pc'en: `note` = en lille bemærkning med en knap / `open` = billedet med det samme, hvis vinduet er forrest / `off` = intet, kun en linje i statistikken (3.0.7) |
| `party_animate` | til | Lad lidt konfetti falde (3.0.7) |
| `party_wait_play` | til | Vent, mens jeg spiller (3.0.7) |
| `party_quiet` | til | Vent under stilletiden (3.0.7) |
| `party_quiet_from` | 22 | Stille fra (time) (3.0.7) |
| `party_quiet_to` | 8 | Stille til (time) (3.0.7) |
| `party_phone` | til | Fortæl det også til telefonappen (3.0.7) |
| `party_humor` | til | Én tør bemærkning under tallet (3.0.7) |
| `party_pic_form` | `wide` | Format: `wide` = bredt (1920 × 1080) / `square` = kvadratisk (1080 × 1080) / `story` = stående (1080 × 1920) (3.0.7) |
| `party_pic_look` | `auto` | Farver: `auto` = som vinduet / `dark` = mørkt / `light` = lyst (3.0.7) |
| `party_pic_name` | – | Navn på billedet. Lad feltet stå tomt for et billede uden navn. (3.0.7) |
| `party_pic_date` | til | Dato på billedet (3.0.7) |
| `party_pic_days` | til | Dage uden pause på billedet (3.0.7) |
| `party_pic_games` | til | Antal spil på billedet (3.0.7) |

## Præstationer
| Nøgle | Standard | Betydning |
|---|---|---|
| `achievements_max_parallel` | 1 | spil på én gang |
| `achievements_max` | 0 | maks. pr. spil, 0 = alle |
| `achievements_delay_seconds` / `achievements_delay_max_seconds` | 0 / 0 | pause mellem præstationer |
| `achievements_natural` | fra | de almindelige først |
| `ach_pace_mode` | `manual` | Rækkefølge og pauser: `manual` = Manuelt (egen pause i sekunder) / `global` = Fra oplåsningsraterne på verdensplan / `friend` = Som en vens offentlige profil |
| `ach_pace_basis` | `game` | Tiden angives som `game` = timer pr. spil / `achievement` = gennemsnitlige minutter pr. præstation |
| `ach_pace_hours` | 10 | Timer til alle præstationer i et spil |
| `ach_pace_minutes` | 15 | Minutter pr. præstation (gennemsnit) |
| `ach_pace_even_share` | 25 | Andel af tiden, der fordeles jævnt (%) |
| `ach_pace_jitter` | 30 | Tilfældig variation af hver pause (± %) |
| `ach_pace_min_gap_seconds` | 20 | Korteste pause (sekunder) |
| `ach_pace_max_gap_minutes` | 180 | Længste pause (minutter, 0 = ingen grænse) |
| `ach_pace_first_delay_minutes` | 5 | Vent før den første præstation (minutter) |
| `ach_pace_friend` | – | Ven (SteamID64, profillink eller selvvalgt navn) |
| `ach_pace_friend_speed` | 1 | Hastighed (2 = dobbelt så hurtigt som vennen) |
| `ach_pace_missing` | `global` | Præstationer, vennen ikke har: `global` = lås op bagefter efter raten på verdensplan / `blend` = lås op ind imellem, hvor andelen på verdensplan passer / `skip` = lad dem være låst |
| `ach_pace_fallback` | `global` | Når profilen intet viser for et spil: `global` = brug oplåsningsraterne på verdensplan / `skip` = lad spillet være i fred |
| `ach_pace_more` | – | Flere profiler (adskilt med komma) (2.5.4) |
| `ach_pace_pick` | `first` | Ved flere profiler: `first` = tag den første, der passer / `most` = tag den med flest præstationer (2.5.4) |
| `ach_pace_take` | `both` | Tag fra profilen: `both` = rækkefølge og pauser / `order` = kun rækkefølgen (2.5.4) |
| `ach_pace_stretch` | `speed` | Et spils varighed: `speed` = som i profilen, ændret med hastigheden / `total` = stræk eller pres sammen til tiden nedenfor (2.5.4) |
| `ach_pace_min_cover` | 20 | Præstationer med oplåsningstidspunkt, profilen skal have (%, 0 = vilkårligt) (2.5.4) |
| `ach_pace_max_bulk` | 50 | Spring en profil over, hvis flere end så mange kom i ét øjeblik (%, 100 = aldrig) (2.5.4) |
| `ach_pace_keep_days` | 30 | Gem skabeloner (dage, 0 = spørg Steam hver gang) (2.5.4) |
| `ach_pace_night` | fra | Lås intet op om natten (2.5.4) |
| `ach_pace_night_from` | 23 | Stille fra (time) (2.5.4) |
| `ach_pace_night_to` | 7 | Stille til (time) (2.5.4) |
| `ach_pace_night_spread` | 45 | Fortsæt tilfældigt op til … minutter efter natten (2.5.4) |
| `ach_pace_games` | – | Egen profil for dette spil (2.5.4) |
| `ach_fast_*` | `effort`, 0, 0, 0 … | Hurtigste 100 %: rækkefølge (`effort`, `rarest`, `open`, `progress`, `hours`), flest åbne præstationer, laveste procent, mindste fremskridt, hvilke spil der udelades, sjældnes vægt |
| `ach_rates_days`, `ach_scan_parallel`, `ach_scan_delay_ms` | 30, 4, 200 | Hvor længe verdensplansprocenter er friske, spil læst på samme tid, pause mellem to forespørgsler |
| `ach_guide_*` | `steam` | Søgning efter vejledninger: sted (`steam`, `google`, `duckduckgo`, `bing`, `youtube`, `custom`), egen adresse, ekstra ord, præcis sætning, rækkefølge på Steam |
| `ach_chart_*` | 90, `day`, `auto` | Diagram: periode i dage (0 = alt), søjle pr. `day`/`week`/`month`/`year`, kilde, logaritmisk skala, løbende sum |
| `ach_count_library` | til | tæl hver præstation i biblioteket |
| `ach_count_steam` | til | tæl som Steam-profilen (1.0.9) |
| `ach_table_on` | til | Vis tabellen »bibliotek, gratispakker, hele Steam« på fanen Præstationer (2.2.1) |
| `ach_table_games` | til | Kolonne med antallet af spil (2.2.1) |
| `ach_table_have` | til | Kolonne med det, du allerede har (2.2.1) |
| `ach_table_gone` | fra | Tæl også spil med, der ikke længere sælges (2.2.1) |
| `ach_table_only_games` | fra | »Alle spil på Steam«: kun rigtige spil, ingen demoer eller software (2.2.1) |
| `perfect_on` | `true` | Hold øje med de spil, der er på 100 % (3.2.0) |
| `perfect_hours` | `12` | Kig hver (timer) (1–168) (3.2.0) |
| `perfect_tell` | `["new", "gone"]` | Giv besked om: `new` Nye præstationer kom til / `gone` Præstationer blev nulstillet / `back` Et spil er på 100 % igen (3.2.0) |
| `perfect_min` | `1` | Meld fra så mange nye præstationer (1–100) (3.2.0) |
| `perfect_again` | `"run"` | Hvornår præstationstilstanden låser de nye op: `run` Næste gang den kører / `wait` Først efter nogle dage / `hand` Kun når jeg siger til (3.2.0) |
| `perfect_wait_days` | `7` | Vent så mange dage (1–90) (3.2.0) |
| `perfect_family` | `false` | Også spil lånt fra Steam-familien (3.2.0) |
| `perfect_keep_days` | `365` | Behold spil, der er på 100 % igen, på listen (dage) (0–3650) (3.2.0) |
| `perfect_desktop` | `true` | Besked på denne pc (3.2.0) |
| `perfect_phone` | `true` | Besked på telefonen (3.2.0) |
| `catalog_cache` | fra | gem svar for hver app på Steam i cachen, ikke kun for dit bibliotek (1.1.9) |
| `cache_dir` | tom | egen mappe til alle cacher; tom = `<data folder>\cache` (1.1.9) |
| `log_dir` | tom | egen mappe til logfilerne; tom = datamappen (1.8.3) |
| `move_compare` | `content` | hvordan en flyttet kopi sammenlignes: `content` eller `size` (1.8.3) |
| `move_originals` | `delete` | originaler efter en flytning: `delete` eller `keep` (1.8.3) |
| `connect_settings` | `old` | hvis indstillinger der gælder, når en gammel mappe forbindes: `old` (mappens) eller `new` (denne pc's) (2.1.5) |
| `achievements_order` | `progress` | rækkefølge |

## Gratispakker
| Nøgle | Standard | Betydning |
|---|---|---|
| `free_include_games` / `_demos` / `_dlc` / `_software` / `_soundtracks` / `_mods` | til/fra/til/til/fra/fra | typer |
| `free_only_achievements` / `free_only_trading_cards` | til / fra | funktioner |
| `free_skip_owned` / `free_owned_from_steam` / `free_precheck` / `free_skip_ignored` | til | kontrol før hentning |
| `free_only_wishlist` / `free_only_promos` | fra | afgræns |
| `free_reload_search` / `free_reload_details` / `free_reload_auto_skips` / `free_reload_manual_skips` | til / til / til / fra | 🔄 Genindlæs-dialogen: hvad der ryddes (det seneste valg huskes) |
| `free_window_limit` / `free_window_minutes` / `free_cooldown_minutes` | 30 / 90 / 91 | Steams aktiveringsgrænse |
| `free_random_checks` | 2 | tilfældige pakker, der afgør sagen efter et afslag, 0 = indtil en virker |
| `free_request_delay` | 1.5 | sekunder mellem forespørgsler |
| `free_include_playtests` / `free_playtest_request` | fra / fra | playtests som type; anmod om adgang til lukkede |
| `free_min_rating` / `free_min_reviews` / `free_keep_unrated` / `free_rating_from_base` | 0 / 0 / fra / til | mindste bedømmelse i %, mindste antal anmeldelser, behold titler uden anmeldelser, brug basisspillets bedømmelse |
| `free_tags_include` / `free_tags_exclude` / `free_tags_mode` | – / – / vilkårlig | ønskede Steam-tag-id'er / uønsket; `any` (et af dem) eller `all` (alle) |
| `free_languages` / `free_languages_mode` / `free_language_audio` / `free_keep_unknown` | – / vilkårlig / fra / til | Steams sprognumre; `any` eller `all`, kun med fuld lyd, behold titler uden oplysninger |
| `free_pause_when_playing` / `free_pause_resume_minutes` | til / 0 | sæt hentning på pause, mens du spiller; ekstra minutter, efter at spillet blev lukket |
| `free_watch_hours` / `free_watch_claim` | 0 / til | vagt |
| `free_live` / `free_live_minutes` | til / 5 | læs Steams liste over ændringer; minutter mellem to kig (1–1440) |
| `free_live_first` / `free_live_tell` | alle / alle | hvad der kommer forrest / hvad der meldes: `all`, `timed` (kun med en slutdato), `off` |
| `free_live_claim` | fra | tilføj fund med det samme, også mens Gratispakker ikke kører |
| `free_live_unreleased` / `free_live_recheck_hours` / `free_live_keep_days` | til / 6 / 30 | husk pakker, der ikke er ude endnu; kig på dem igen hver … time; glem et fund efter … dage |
| `free_live_catalog` | til | skriv ændrede spil ind i Steam-kataloget (kræver `catalog_cache`) |
| `free_dlc` | til | Se efter gratis DLC'er til alle spil (2.4.6) |
| `free_dlc_own` | til | Også spil, du allerede har (2.4.6) |
| `free_dlc_first` | ny | Forrest i køen: `new` = DLC'er til netop tilføjede spil, `all` = Alle gratis DLC'er, `off` = Ingen, behold listens rækkefølge (2.4.6) |
| `free_dlc_claim` | ny | Tilføj uden »Start«: `new` = Lige efter at deres spil blev tilføjet, `all` = Alle, `off` = Aldrig, kun mens Gratispakker kører (2.4.6) |
| `free_dlc_always` | til | Også når DLC'er er slået fra ovenfor (2.4.6) |
| `free_dlc_steam` | fra | Åbn DLC'er i Steam, som kun Steam selv kan tilføje (2.4.6) |
| `free_dlc_tell` | til | Sig til, når der er fundet nogen (2.4.6) |
| `free_dlc_days` | 14 | Kig på et spil igen efter (dage) (2.4.6) |
| `free_dlc_pause_ms` | 1000 | Pause mellem to forespørgsler (ms) (2.4.6) |
| `pipeline_loop` | til | endeløs løkke: næste pakker efter ventetiden (de andre trin i forløbet blev fjernet i 1.0.5) |

## Værktøjer
| Nøgle | Standard | Betydning |
|---|---|---|
| `cards_parallel` / `cards_check_minutes` | 4 / 20 | byttekort |
| `cards_order` | fewest_drops | Rækkefølge: `fewest_drops` færrest drops først, `most_drops` flest drops først, `least_played` mindst spillet først, `most_played` mest spillet først, `name` efter navn, `appid` efter AppID, `random` tilfældigt (1.6.1) |
| `cards_warmup_hours` / `cards_warmup_parallel` | 0 / 20 | Opvarmning: kør først spil under så mange timer sammen (0 = fra) / Spil på samme tid under opvarmningen (1.6.1) |
| `cards_mode` | `sweep` | Byttekort – Hvordan: `sweep` = I ét hug (anbefales) / `all` = Alle på samme tid / `own` = Mine egne tal (3.0.4) |
| `cards_sweep_hours` | 3.0 | Byttekort – Timer, et spil først har brug for (3.0.4) |
| `cards_quick_minutes` | 5 | Byttekort – Kig efter nye kort hver (minutter) (3.0.4) |
| `cards_skip_hours` | 6.0 | Byttekort – Timer uden et kort, før de andre kommer først (3.0.4) |
| `cards_hold_others` | til | Byttekort – Sæt Spilletid og Præstationer på pause imens (3.0.4) |
| `cards_tell` | `card` | Byttekort – Besked til telefonen: `card` = for hvert kort / `game` = for hvert færdigt spil / `end` = kun når alt er færdigt / `off` = aldrig (3.0.4) |
| `cw_on` | fra | Kortvagt – Kig selv efter åbne byttekort (3.3.1) |
| `cw_hours` | 12 | Kortvagt – Kig hver (timer) [1–168] (3.3.1) |
| `cw_do` | `start` | Kortvagt – Når der er åbne kort: `start` = Hent dem / `tell` = Giv mig kun besked (3.3.1) |
| `cw_which` | `all` | Kortvagt – Hvilke kort tæller: `all` = Alle åbne kort / `new` = Kun kort tilføjet siden sidste kig (3.3.1) |
| `cw_only` | fra | Kortvagt – Hent kun fra spillene med nye kort (3.3.1) |
| `cw_min` | 1 | Kortvagt – Start først fra så mange åbne kort [1–100] (3.3.1) |
| `cw_busy` | `now` | Kortvagt – Hvis spilletid eller præstationer kører: `now` = Start kortene alligevel / `wait` = Vent, til de er færdige (3.3.1) |
| `cw_refund` | til | Kortvagt – Lad spil, der stadig kan refunderes, være i fred (3.3.1) |
| `cw_desktop` | til | Kortvagt – Besked på denne pc (3.3.1) |
| `cw_phone` | til | Kortvagt – Besked på telefonen (3.3.1) |
| `market_sell_enabled` | fra | Tillad salg (altid med forhåndsvisning og et spørgsmål) (1.6.1) |
| `market_strategy` | laveste | Prisregel: `lowest` samme som det billigste tilbud, `undercut` lige under det billigste tilbud, `median` medianen af de seneste salg, `higher` den højeste af tilbud og median (1.6.1) |
| `market_undercut` | 1 | Underbyd med (cent) (1.6.1) |
| `market_adjust_percent` | 0 | Hæv eller sænk prisen (%) (1.6.1) |
| `market_min_price` | 0.05 | Laveste pris, køberen betaler (1.6.1) |
| `market_review_above` | 2 | Over denne pris kun én ad gangen (0 = fra) (1.6.1) |
| `market_keep_copies` | 1 | Eksemplarer af hver genstand, der bliver (1.6.1) |
| `market_keep_foil` | til | Sælg aldrig foliekort (1.6.1) |
| `market_kinds` | kort | »Foreslå« vælger: `card` Kort, `foil` Foliekort, `booster` Boosterpakke, `background` Baggrund, `emoticon` Humørikon, `gems` Ædelsten, `other` Andet (1.6.1) |
| `market_exclude` | "" | Sælg aldrig genstande fra disse spil (AppID'er) (1.6.1) |
| `market_daily_items` | 50 | Stk. pr. dag, højst (0 = ingen grænse) (1.6.1) |
| `market_daily_value` | 0 | Beløb pr. dag, højst (0 = ingen grænse) (1.6.1) |
| `market_price_pause` | 4 | Pause mellem priser (sekunder) (1.6.1) |
| `market_sell_pause` | 10 | Pause mellem salg (sekunder) (1.6.1) |
| `market_sell_block` | 0 | Længere pause efter så mange genstande (0 = aldrig) (3.2.5) |
| `market_sell_rest` | 5 | Den pauses længde (minutter) (3.2.5) |
| `market_sell_waiting` | 0 | Vent, mens så mange annoncer er ubekræftede (0 = tjek ikke) (3.2.5) |
| `market_sell_order` | `list` | Salgets rækkefølge: `list` = som på listen, `dear` = dyreste først, `cheap` = billigste først, `game` = spil for spil (3.2.5) |
| `market_backoff_minutes` | 5 | Vent efter »for mange forespørgsler« (minutter) (1.6.1) |
| `market_price_hours` | 12 | Brug en pris i (timer) (1.6.1) |
| `market_currency` | 3 | Valuta, så længe tegnebogen er ukendt (1.6.1) |
| `market_destroy_enabled` | fra | Tillad ædelsten, emblemer og boosterpakker (kan ikke fortrydes) (1.6.1) |
| `market_orders_with_prices` | fra | »Hent priser« spørger også om den højeste købsordre (1.8.9) |
| `market_order_min_percent` | 70 | Sælg kun til en købsordre fra denne andel af det billigste tilbud (%, 0 = altid) (1.8.9) |
| `market_order_levels` | 1 | Hvor mange pristrin af købsordrer der bruges (1.8.9) |
| `market_reprice_raise` | til | Nye priser må også være højere (1.8.9) |
| `market_reprice_max_drop` | 50 | Sænk aldrig en pris med mere end (%) (1.8.9) |
| `market_reprice_min_change` | 1 | Lad mindre prisændringer være (cent) (1.8.9) |
| `market_reprice_min_days` | 0 | Kun annoncer, der er mindst så mange dage gamle (1.8.9) |
| `market_booster_keep` | 0 | Boosterpakker pr. spil, der forbliver lukkede (1.8.9) |
| `market_booster_gems_keep` | 0 | Ædelsten, der beholdes (1.8.9) |
| `market_booster_untradable` | fra | Brug også ædelsten, der giver en pakke, som ikke kan byttes (1.8.9) |
| `market_booster_max` | 10 | Boosterpakker lavet på én gang, højst (0 = ingen grænse) (1.8.9) |
| `market_trade_bot` | til | Vis manglende kort hos byttebotten (SteamCardExchange) (1.9.1) |
| `market_trade_filter` | alle | Emblemlisten viser: `all` alle emblemer, `some` kun med kort hos byttebotten, `complete` kun hvis byttebotten har alle manglende kort (1.9.1) |
| `market_trade_max_missing` | 0 | Med dette filter: højst manglende kort (0 = uanset) (1.9.1) |
| `market_trade_max_credits` | 0 | Med dette filter: højst kreditter pr. kort (0 = uanset) (1.9.1) |
| `market_trade_auto` | fra | Spørg byttebotten, hver gang emblemerne indlæses (1.9.1) |
| `market_trade_details` | til | »Manglende kort« læser også byttebottens side for det spil (1.9.1) |
| `market_trade_hours` | 6 | Brug byttebottens lager i (timer) (1.9.1) |
| `inventory_filter` | {} | Filter (1.9.3) |
| `inventory_protect` | [] | Beskyt / ophæv beskyttelse (1.9.3) |
| `inventory_kinds` | card, foil, booster, background, emoticon, other | »Sælg alt« omfatter (1.9.3) |
| `inventory_keep_copies` | 0 | Eksemplarer af hver genstand, der bliver (1.9.3) |
| `inventory_keep_foil` | fra | Sælg aldrig foliekort (1.9.3) |
| `inventory_min_price` | 0.03 | Laveste pris, køberen betaler (1.9.3) |
| `inventory_review_above` | 2.0 | Over denne pris kun én ad gangen (0 = fra) (1.9.3) |
| `inventory_daily_items` | 0 | Stk. pr. dag, højst (0 = ingen grænse) (1.9.3) |
| `inventory_daily_value` | 0.0 | Beløb pr. dag, højst (0 = ingen grænse) (1.9.3) |
| `inventory_fresh_hours` | 6 | Spørg igen før et salg, hvis priserne er ældre end (timer) (1.9.3) |
| `inventory_autoload` | til | Indlæs lageret, når denne side åbnes (1.9.3) |
| `inventory_autoprice` | fra | Hent priserne lige efter indlæsningen (1.9.3) |
| `inventory_skip_games` | "" | Indlæs ikke lagrene for disse spil (AppID'er) (1.9.3) |
| `inventory_load_pause` | 3.0 | Pause mellem to lagre (sekunder) (1.9.3) |
| `inventory_double` | marked | Dobbeltklik (1.9.3) |
| `inventory_columns` | name, game, kind, count, net, total, state | Kolonner (1.9.3) |
| `inventory_old_prices` | til | Bliv ved med at vise gamle priser (grå), til der er nye (2.3.8) |
| `inventory_worth` | til | Notér én gang om dagen, hvad lageret er værd (2.3.8) |
| `inventory_history_auto` | fra | Indlæs prishistorikken sammen med priserne (ét spørgsmål mere pr. genstand) (2.3.8) |
| `inventory_update_days` | 1 | Mine genstande (indhold og priser) (2.4.4) |
| `inventory_history_hours` | 168 | Spørg om en prishistorik igen efter (timer) (2.3.8) |
| `inventory_history_days` | 0 | Dages historik at gemme pr. genstand (0 = alt) (2.3.8) |
| `inventory_log_keep` | fra | Hvor længe den gemmes (2.4.0) |
| `inventory_log_own_days` | 60 | Eget antal dage (ældre poster slettes) (2.4.0) |
| `inventory_log_counts` | til | Notér, når antallet ændres (2.4.0) |
| `inventory_log_prices` | til | Notér, når prisen ændres (2.4.0) |
| `inventory_log_step` | ændring | Hvor tæt priser følges (2.4.0) |
| `inventory_log_auto_hours` | 24 | Aflæs selv lageret hver … time (0 = kun når du trykker på Indlæs) (2.4.0) |
| `inventory_log_auto_prices` | fra | Spørg da også om priserne (ét spørgsmål pr. genstand) (2.4.0) |
| `inventory_log_items` | {} | Gem historikken for denne genstand (2.4.0) |
| `wishlist_check_hours` / `wishlist_min_discount` / `wishlist_max_price` / `wishlist_country` | 0 / 50 / 0 / auto | tilbudsalarm |
| `wp_scope` | `all` | Ønskeliste og tilbudsalarm – Giv besked om: `all` = alle spil på ønskelisten / `own` = kun spil med deres egen ønskepris (3.3.3) |
| `wp_low` | `off` | Ønskeliste og tilbudsalarm – Alle spil: også ved den laveste pris: `off` = nej / `match` = når den er nået / `new` = kun når den bliver underbudt (3.3.3) |
| `wp_ends` | 0 | Ønskeliste og tilbudsalarm – Mind mig om det … timer, før et tilbud slutter (0 = nej) [0–168] (3.3.3) |
| `wp_desktop` | til | Ønskeliste og tilbudsalarm – Besked på denne pc (3.3.3) |
| `wp_phone` | til | Ønskeliste og tilbudsalarm – Besked på telefonen (3.3.3) |
| `savegame_dir` / `savegame_keep` | datamappe / 10 | gemte spil |
| `asv_on` | fra | Sikkerhedskopiér gemte spil automatisk – Sikkerhedskopiér efter spil (3.3.4) |
| `asv_keep` | 5 | Sikkerhedskopiér gemte spil automatisk – Automatiske sikkerhedskopier pr. spil (0 = alle) [0–999] (3.3.4) |
| `asv_scope` | `all` | Sikkerhedskopiér gemte spil automatisk – Hvilke spil: `all` = Alle, jeg spiller / `only` = Kun dem på listen / `except` = Alle undtagen dem på listen (3.3.4) |
| `asv_games` | `[]` | Sikkerhedskopiér gemte spil automatisk – Liste over spil (AppID'er) (3.3.4) |
| `asv_wait` | 20 | Sikkerhedskopiér gemte spil automatisk – Sekunder at vente, efter at spillet er slut [5–600] (3.3.4) |
| `asv_start` | fra | Sikkerhedskopiér gemte spil automatisk – Sikkerhedskopiér også, når et spil starter (3.3.4) |
| `asv_every` | 0 | Sikkerhedskopiér gemte spil automatisk – Også under spillet, hvert … minut (0 = nej) [0–240] (3.3.4) |
| `asv_min` | 0 | Sikkerhedskopiér gemte spil automatisk – Kun efter mindst … minutters spil [0–120] (3.3.4) |
| `asv_days` | 0 | Sikkerhedskopiér gemte spil automatisk – Slet automatiske sikkerhedskopier efter … dage (0 = aldrig) [0–3650] (3.3.4) |
| `asv_max_mb` | 500 | Sikkerhedskopiér gemte spil automatisk – Udelad spil med gemte spil over … MB [1–100000] (3.3.4) |
| `asv_total_mb` | 0 | Sikkerhedskopiér gemte spil automatisk – Plads til alle automatiske sikkerhedskopier tilsammen i MB (0 = ingen grænse) [0–10000000] (3.3.4) |
| `asv_tell` | `trouble` | Sikkerhedskopiér gemte spil automatisk – Beskeder om automatiske sikkerhedskopier: `trouble` = Kun når noget gik galt / `all` = Efter hver sikkerhedskopi / `none` = Aldrig (3.3.4) |
| `asv_desktop` | til | Sikkerhedskopiér gemte spil automatisk – Besked på denne pc (3.3.4) |
| `asv_phone` | til | Sikkerhedskopiér gemte spil automatisk – Besked på telefonen (3.3.4) |
| `lv_on` | fra | Steam-niveau – Kig regelmæssigt på mit niveau (3.3.5) |
| `lv_hours` | 12 | Steam-niveau – Kig hver (timer) [1–168] (3.3.5) |
| `lv_goal` | `next` | Steam-niveau – Mål: `next` = Næste niveau / `ten` = Næste hele tier (nyt udstillingsvindue) / `own` = Mit eget niveau (3.3.5) |
| `lv_own` | 100 | Steam-niveau – Mit mål: level [1–5000] (3.3.5) |
| `lv_badge` | 5 | Steam-niveau – Fremstil emblemer op til dette niveau [1–5] (3.3.5) |
| `lv_foil` | fra | Steam-niveau – Også folieemblemer (dyrt) (3.3.5) |
| `lv_skip_drops` | til | Steam-niveau – Udelad spil, der stadig giver kort gratis (3.3.5) |
| `lv_step` | 0 | Steam-niveau – Højst for ét emblemniveau (0 = ingen grænse) [0–1000] (3.3.5) |
| `lv_budget` | 0 | Steam-niveau – Højst i alt (0 = ingen grænse) [0–100000] (3.3.5) |
| `lv_sets` | 10 | Steam-niveau – Beregn så mange sæt ad gangen [1–200] (3.3.5) |
| `lv_tell` | `up` | Steam-niveau – Giv mig besked: `up` = Ved hvert nyt niveau / `goal` = Kun når mit eget mål er nået / `none` = Aldrig (3.3.5) |
| `lv_desktop` | til | Steam-niveau – Besked på denne pc (3.3.5) |
| `lv_phone` | til | Steam-niveau – Besked på telefonen (3.3.5) |
| `sc_on` | fra | Steam-tjek – Tjek Steam regelmæssigt (3.3.7) |
| `sc_tell` | `changed` | Steam-tjek – Giv besked om: `changed` = Kun når Steam har ændret noget / `all` = Også ved et udløbet login, en forkert nøgle eller en fejl / `none` = Aldrig (3.3.7) |
| `sc_hours` | 24 | Steam-tjek – Kig hver (timer) [1–336] (3.3.7) |
| `sc_sure` | 2 | Steam-tjek – Meld først efter så mange kig i træk [1–5] (3.3.7) |
| `sc_well` | til | Steam-tjek – Sig det også, når det virker igen (3.3.7) |
| `sc_pause` | 1 | Steam-tjek – Pause mellem to spørgsmål (sekunder) [0.5–30] (3.3.7) |
| `sc_slow` | 10 | Steam-tjek – Et svar tæller som langsomt fra (sekunder, 0 = aldrig) [0–60] (3.3.7) |
| `sc_probes` | `all` | Steam-tjek – Hvad Steam skal spørges om: `price` = Priser i butikken / `dlcs` = Et spils DLC'er (3.4.9) / `details` = Detaljer om ét spil / `page` = Et spils butiksside / `search` = Søgning efter gratis spil / `tags` = Tagsenes navne / `rare` = Hvor sjældne præstationer er / `sets` = Præstationsliste med dens sæt / `news` = Nyt om et spil / `players` = Hvor mange der spiller et spil (3.5.2) / `mods` = Versioner af Workshop-mods (3.5.9) / `servers` = Liste over Steams servere / `market` = Priser på markedet / `library` = Dine spil og deres timer / `counts` = Dine præstationer pr. spil / `trophies` = Hvor sjældne dine præstationer er (3.4.3) / `level` = Dit niveau og dine emblemer / `profile` = Din profil / `wishes` = Din ønskeliste / `friends` = Din venneliste / `owned` = Hvad din konto ejer / `licences` = Dine licenser / `history` = Din købshistorik / `cloud` = Filer i Steam Cloud (3.5.3) / `badges` = Din emblemside med kort-drops / `inventory` = Dit lager / `wallet` = Din tegnebogs valuta og gebyrer / `listings` = Dine annoncer på markedet / `boosters` = Siden til fremstilling af boosterpakker / `family` = Din Steam-familie / `devices` = Enheder, der er logget på Steam (3.3.7) |
| `sc_desktop` | til | Steam-tjek – Besked på denne pc (3.3.7) |
| `sc_phone` | til | Steam-tjek – Besked på telefonen (3.3.7) |
| `ssg_on` | fra | Kopiér skærmbilleder automatisk – Kopiér nye skærmbilleder af sig selv (3.3.8) |
| `ssg_dir` | `""` | Kopiér skærmbilleder automatisk – Mappe til kopierne. Tom = »Steam-Screenshots« i dine billeder. Hvis du vælger en mappe, som din sky holder synkroniseret, for eksempel Proton Drive eller OneDrive, havner billederne dér af sig selv. (3.3.8) |
| `ssg_layout` | `game` | Kopiér skærmbilleder automatisk – Sådan sorteres kopierne: `game` = Én mappe pr. spil / `game_year` = Spil, derefter år / `year_game` = År, derefter spil / `month` = Én mappe pr. måned / `flat` = Alt i én mappe (3.3.8) |
| `ssg_scope` | `all` | Kopiér skærmbilleder automatisk – Hvilke spil: `all` = Alle, jeg spiller / `only` = Kun dem på listen / `except` = Alle undtagen dem på listen (3.3.8) |
| `ssg_games` | `[]` | Kopiér skærmbilleder automatisk – Liste over spil (AppID'er) (3.3.8) |
| `ssg_play` | til | Kopiér skærmbilleder automatisk – Kig, når jeg holder op med at spille et spil (3.3.8) |
| `ssg_wait` | 10 | Kopiér skærmbilleder automatisk – Sekunder at vente, efter at spillet er slut [5–600] (3.3.8) |
| `ssg_every` | 60 | Kopiér skærmbilleder automatisk – Kig også hvert … minut (0 = nej) [0–1440] (3.3.8) |
| `ssg_start` | til | Kopiér skærmbilleder automatisk – Kig også, efter at programmet er startet (3.3.8) |
| `ssg_past` | til | Kopiér skærmbilleder automatisk – Kopiér også de ældre billeder (3.3.8) |
| `ssg_readable` | til | Kopiér skærmbilleder automatisk – Navngiv filer efter spil og dato (3.3.8) |
| `ssg_hidden` | fra | Kopiér skærmbilleder automatisk – Kopiér også billederne fra skjulte spil (3.3.8) |
| `ssg_accounts` | fra | Kopiér skærmbilleder automatisk – Billederne fra alle Steam-konti på denne pc (3.3.8) |
| `ssg_free_mb` | 1000 | Kopiér skærmbilleder automatisk – Lad mindst … MB være ledige på drevet (0 = tjek ikke) [0–1000000] (3.3.8) |
| `ssg_tell` | `trouble` | Kopiér skærmbilleder automatisk – Beskeder om kopierede skærmbilleder: `trouble` = Kun når noget gik galt / `all` = Når noget blev kopieret / `none` = Aldrig (3.3.8) |
| `ssg_desktop` | til | Kopiér skærmbilleder automatisk – Besked på denne pc (3.3.8) |
| `ssg_phone` | til | Kopiér skærmbilleder automatisk – Besked på telefonen (3.3.8) |
| `room_on` | fra | Skaf plads på fulde drev – Hold øje med drevene, og sig til, når et er næsten fuldt (3.4.0) |
| `room_mode` | `gb` | Skaf plads på fulde drev – Et drev tæller som næsten fuldt: `gb` = under et antal GB / `percent` = under en andel af drevet (3.4.0) |
| `room_gb` | 50 | Skaf plads på fulde drev – Sig til under … GB ledig [1–100000] (3.4.0) |
| `room_percent` | 10 | Skaf plads på fulde drev – Sig til under … procent ledig [1–90] (3.4.0) |
| `room_goal` | 100 | Skaf plads på fulde drev – Så mange GB bør være ledige til sidst [1–100000]. Programmet markerer kun så mange spil, som der er brug for. På små drev beder det højst om 90 procent. (3.4.0) |
| `room_order` | `mix` | Skaf plads på fulde drev – Foreslå først: `mix` = Store og ikke spillet længe / `old` = Længst siden spillet / `size` = De største / `hours` = Dem med færrest egne timer (3.4.0) |
| `room_real` | til | Skaf plads på fulde drev – Træk først min idling fra. Kun kørsler, som dette program har noteret, kan trækkes fra. Uden dette tæller et spil, der blev idlet i går, som spillet i går. (3.4.0) |
| `room_rest` | 90 | Skaf plads på fulde drev – Spil, der virkelig er spillet inden for de seneste … dage, bliver (0 = ligegyldigt) [0–3650] (3.4.0) |
| `room_fresh` | 14 | Skaf plads på fulde drev – Uprøvede spil bliver i … dage efter installation eller opdatering [0–365] (3.4.0) |
| `room_hours` | 0 | Skaf plads på fulde drev – Spil med … egne timer eller mere bliver (0 = ligegyldigt) [0–100000] (3.4.0) |
| `room_min_mb` | 1000 | Skaf plads på fulde drev – Foreslå ikke spil under … MB [0–1000000] (3.4.0) |
| `room_leftovers` | til | Skaf plads på fulde drev – Tæl først det, Steam har glemt. Shadercache, Workshop-filer og downloads af spil, der ikke længere er installeret. De ryger i papirkurven under »Rester«, så færre spil behøver at ryge. (3.4.0) |
| `room_never` | `[]` | Skaf plads på fulde drev – Foreslå aldrig disse spil. AppID'er, adskilt med komma. Listen i vinduet og telefonappen har en knap til det. (3.4.0) |
| `room_skip` | `""` | Skaf plads på fulde drev – Lad disse drev være i fred. For eksempel D: eller /media/games, flere adskilt med semikolon. (3.4.0) |
| `room_every` | 60 | Skaf plads på fulde drev – Kig hvert … minut [5–1440] (3.4.0) |
| `room_again` | 7 | Skaf plads på fulde drev – Mind mig om det igen efter … dage (0 = kun én gang) [0–365] (3.4.0) |
| `room_desktop` | til | Skaf plads på fulde drev – Besked på denne pc (3.4.0) |
| `room_phone` | til | Skaf plads på fulde drev – Besked på telefonen (3.4.0) |
| `diary_on` | til | Spildagbog – Før dagbog (3.4.1) |
| `diary_min` | 3 | Spildagbog – Kortere sessioner tæller ikke (minutter) [0–120] (3.4.1) |
| `diary_gap` | 10 | Spildagbog – En pause på op til … minutter er stadig den samme session [0–240]. Ved en genstart eller et nedbrud. Selve pausen tælles ikke som spil. (3.4.1) |
| `diary_break` | 0 | Spildagbog – Mind mig om en pause efter … minutter (0 = aldrig) [0–1440] (3.4.1) |
| `diary_limit` | 0 | Spildagbog – Sig til, når jeg har spillet … minutter på én dag (0 = aldrig) [0–1440] (3.4.1) |
| `diary_report` | `none` | Spildagbog – Opsummér: `none` = Aldrig / `week` = Hver uge, om mandagen / `month` = Hver måned, den første (3.4.1) |
| `diary_max` | 24 | Spildagbog – Længere sessioner tæller ikke (timer) [0–168]. Nogen har glemt at lukke spillet. 0 = alle sessioner tæller. (3.4.1) |
| `diary_day` | 0 | Spildagbog – En dag begynder klokken … [0–12]. Med 5 hører en spillenat til klokken fire med til aftenen før. (3.4.1) |
| `diary_never` | `[]` | Spildagbog – Ikke i dagbogen. AppID'er, adskilt med kommaer: for eksempel programmer fra Steam, der kører hele dagen. (3.4.1) |
| `diary_keep` | 0 | Spildagbog – Glem sessioner efter … dage [0–36500]. 0 = behold dem for altid. Det, der er glemt, kan ikke hentes tilbage. (3.4.1) |
| `diary_break_again` | 30 | Spildagbog – … og igen hvert … minut (0 = kun én gang) [0–1440] (3.4.1) |
| `diary_hour` | 9 | Spildagbog – Opsummering tidligst kl [0–23] (3.4.1) |
| `diary_desktop` | til | Spildagbog – Besked på denne pc (3.4.1) |
| `diary_phone` | til | Spildagbog – Besked på telefonen (3.4.1) |
| `trophy_own` | fra | Trofæskab – Kun spil uden dette programs hjælp. Udelader hvert spil, hvor præstationstilstanden nogensinde har kørt, eller som den har gjort færdigt, så langt dette program kan huske. (3.4.3) |
| `trophy_on` | fra | Trofæskab – Kig efter nye af sig selv (3.4.3) |
| `trophy_hours` | 24 | Trofæskab – Kig hver … time [1–336] (3.4.3) |
| `trophy_tell` | `none` | Trofæskab – Sig til, når der er kommet en sjælden: `none` = Aldrig / `own` = Kun spil uden dette programs hjælp / `all` = Alle spil (3.4.3) |
| `trophy_rare` | 5 | Trofæskab – Sjælden nok til en besked: op til … % af spillerne [0.1–50] (3.4.3) |
| `trophy_secret` | til | Trofæskab – Vis teksten for skjulte præstationer (3.4.3) |
| `trophy_zero` | til | Trofæskab – Medregn præstationer på 0,0 %. Steam skriver også 0,0 %, når en præstation er helt ny, eller dens tal er i stykker. (3.4.3) |
| `trophy_per_game` | 0 | Trofæskab – Højst … fra hvert spil på listen [0–50]. 0 = de 50 sjældneste fra hvert spil. Summerne tæller altid dem alle. (3.4.3) |
| `trophy_most` | 0 | Trofæskab – Udelad spil med mere end … præstationer [0–10000]. 0 = ingen grænse. Nogle spil deler tusindvis ud for ingenting. (3.4.3) |
| `trophy_skip` | `[]` | Trofæskab – Udelad disse spil. AppID'er med komma imellem. De tæller hverken på listen eller i summerne. (3.4.3) |
| `trophy_days` | 30 | Trofæskab – Læs procenttallene igen efter … dage [1–365]. Ind imellem spørges kun om spil med nye præstationer. Det sparer Steam og dig for meget ventetid i et stort bibliotek. (3.4.3) |
| `trophy_batch` | 50 | Trofæskab – Spil pr. spørgsmål til Steam [5–100] (3.4.3) |
| `trophy_pause` | 1 | Trofæskab – Pause mellem to spørgsmål, sekunder [0.5–30] (3.4.3) |
| `trophy_desktop` | til | Trofæskab – Besked på denne pc (3.4.3) |
| `trophy_phone` | til | Trofæskab – Besked på telefonen (3.4.3) |
| `pile_on` | til | Skammens bunke – Hold øje med bunken. Kigger et par gange om dagen og noterer én gang dagligt, hvor høj bunken er, til diagrammet og beskederne. Steam bliver ikke spurgt om noget til det. (3.4.4) |
| `pile_touch` | 15 | Skammens bunke – Virkelig spillet i mindre end … minutter = aldrig rørt [0–600] (3.4.4) |
| `pile_rest` | 60 | Skammens bunke – Ladt liggende efter … dage uden at spille [1–3650] (3.4.4) |
| `pile_time` | `main` | Skammens bunke – Hvilken gennemspilningstid der tæller: `main` = Historie (anbefales) / `extra` = Historie med ekstra / `full` = Alt (100 %). Hvis den mangler, bruges den nærmeste anden. Dine egne tider vinder altid. (3.4.4) |
| `pile_done` | 100 | Skammens bunke – Gennemført fra … % af gennemspilningstiden [10–500]. Steam siger ikke, om du har set rulleteksterne, så timerne må række. Hvis et spil er forkert, så sæt det manuelt på listen. (3.4.4) |
| `pile_full` | til | Skammens bunke – Alle præstationer = mestret. Kun hvis du selv låste dem op. Spil, hvor dette program låste præstationer op, tæller ikke, og det gør spil, du aldrig har spillet, heller ikke. (3.4.4) |
| `pile_guess` | 0 | Skammens bunke – Spil uden en kendt tid: antag … timer (0 = lad stå åbent) [0–1000]. Bruges til den resterende tid og til »gennemført«. Sådanne tider er markeret med ~. (3.4.4) |
| `pile_igdb` | til | Skammens bunke – Spørg IGDB om manglende tider. Kun med din egen gratis IGDB-nøgle, den samme som til gennemspilningstiderne i biblioteket. Uden den tæller kun gemte og egne tider. (3.4.4) |
| `pile_going` | til | Skammens bunke – Spil, jeg er i gang med lige nu, er også i bunken (3.4.4) |
| `pile_free` | fra | Skammens bunke – Medregn gratis spil (3.4.4) |
| `pile_family` | fra | Skammens bunke – Medregn spil lånt fra Steam-familien (3.4.4) |
| `pile_never` | `[]` | Skammens bunke – Ikke i bunken. AppID'er adskilt med komma: benchmarks og værktøjer, for eksempel. (3.4.4) |
| `pile_order` | `near` | Skammens bunke – Hvad du skal gennemføre som det næste: `near` = Længst fremme først / `short` = Mindst tid tilbage først / `old` = Dem, der har ventet længst, først / `long` = Mest tid tilbage først (3.4.4) |
| `pile_next_max` | 0 | Skammens bunke – Foreslå kun spil med højst … timer tilbage (0 = alle) [0–10000] (3.4.4) |
| `pile_pace` | 0 | Skammens bunke – Jeg spiller … timer om ugen (0 = regn det ud) [0–168]. Regnet ud fra din spildagbog eller fra de seneste to uger hos Steam, mens dagbogen er ny. Idling er ikke at spille. (3.4.4) |
| `pile_pace_days` | 30 | Skammens bunke – Regn det ud fra de seneste … dage [7–365] (3.4.4) |
| `pile_cheer` | fra | Skammens bunke – Fortæl mig det, når jeg har gennemført et spil (3.4.4) |
| `pile_report` | `none` | Skammens bunke – Opsummér: `none` = Aldrig / `week` = Hver uge, om mandagen / `month` = Hver måned, den første (3.4.4) |
| `pile_hour` | 9 | Skammens bunke – Opsummering tidligst kl [0–23] (3.4.4) |
| `pile_desktop` | til | Skammens bunke – Besked på denne pc (3.4.4) |
| `pile_phone` | til | Skammens bunke – Besked på telefonen (3.4.4) |
| `gone_on` | til | Ikke længere til salg – Hold selv øje med butikken. Kun så kendes den dag, et spil forsvinder. Det kræver ét spørgsmål til Steam pr. 200 spil, uden nøgle og uden login. (3.4.7) |
| `gone_tell` | `none` | Ikke længere til salg – Send en besked: `none` = Aldrig / `gone` = Når et spil forsvinder / `both` = Når et forsvinder eller kommer tilbage (3.4.7) |
| `gone_order` | `newest` | Ikke længere til salg – Listens rækkefølge: `newest` = Sidst forsvundne kommer først / `name` = Efter navn / `hours` = Mest spillede først (3.4.7) |
| `gone_wishes` | fra | Ikke længere til salg – Hold også øje med min ønskeliste. Det, der forsvinder dér, kan du slet ikke købe på Steam længere. Sådanne spil er markeret med et hjerte på listen. (3.4.7) |
| `gone_elsewhere` | til | Ikke længere til salg – Tjek, om det stadig sælges i et andet land. Spørger butikken i USA om de manglende spil (i USA den britiske). Det, der sælges dér, står som »ikke i dit land«. Dit eget land er det, der er valgt til ønskelisten. (3.4.7) |
| `gone_apps` / `gone_tools` | fra / fra | Ikke længere til salg – Også programmer / Også værktøjer (4.0.6) |
| `gone_demos` | fra | Ikke længere til salg – Også demoer og testversioner. De var aldrig til salg alene. Når butikssiden er væk, fortæller kun navnet, hvad det var, for eksempel »Playtest« eller »Demo«. (4.0.6) |
| `gone_family` | fra | Ikke længere til salg – Medregn spil lånt fra Steam-familien (3.4.7) |
| `gone_sure` | 12 | Ikke længere til salg – Kig en gang til efter … timer, før det tæller [0–72]. Steams butik har en dårlig dag en gang imellem. 0 = det første kig tæller. (3.4.7) |
| `gone_hours` | 24 | Ikke længere til salg – Kig hver … time [6–336] (3.4.7) |
| `gone_batch` | 200 | Ikke længere til salg – Spil pr. spørgsmål til Steam [20–200] (3.4.7) |
| `gone_pause` | 2 | Ikke længere til salg – Pause mellem to spørgsmål, sekunder [0.5–30] (3.4.7) |
| `gone_skip` | `[]` | Ikke længere til salg – Udelad disse spil. AppID'er med komma imellem. De tæller hverken på listen eller i summerne. (3.4.7) |
| `gone_desktop` | til | Ikke længere til salg – Besked på denne pc (3.4.7) |
| `gone_phone` | til | Ikke længere til salg – Besked på telefonen (3.4.7) |
| `addon_on` | til | DLC'er til dine spil – Hold selv priserne opdateret. Én forespørgsel til Steam for hver 200 spil og hver 200 DLC'er, uden nøgle og uden login. (3.4.9) |
| `addon_tell` | `none` | DLC'er til dine spil – Send en besked: `none` = Aldrig / `sale` = Når et manglende DLC er på tilbud / `new` = Når der er et nyt DLC / `both` = Begge dele (3.4.9) |
| `addon_cut` | 50 | DLC'er til dine spil – Fra denne rabat i % [1–100] (3.4.9) |
| `addon_max` | 0 | DLC'er til dine spil – Kun op til denne pris (0 = alle) [0–1000]. I din butiks valuta. Det gælder kun for meddelelser, listen viser altid alt. (3.4.9) |
| `addon_order` | `cut` | DLC'er til dine spil – Listens rækkefølge: `cut` = Største rabat først / `price` = Billigste først / `name` = Efter navn / `game` = Efter spil / `newest` = Nyeste udgivelse først (3.4.9) |
| `addon_games_order` | `near` | DLC'er til dine spil – Rækkefølge af spillene: `near` = Færrest manglende først / `cost` = Billigst at gøre komplet først / `name` = Efter navn / `hours` = Mest spillede først (3.4.9) |
| `addon_music` | til | DLC'er til dine spil – Medregn soundtracks (3.4.9) |
| `addon_soon` | fra | DLC'er til dine spil – Vis også annoncerede DLC'er (3.4.9) |
| `addon_off` | fra | DLC'er til dine spil – Vis DLC'er, der ikke kan købes. De tæller aldrig som manglende, for på den måde kan ingen gøre et spil komplet. (3.4.9) |
| `addon_family` | fra | DLC'er til dine spil – Medregn spil lånt fra Steam-familien (3.4.9) |
| `addon_played` | 0 | DLC'er til dine spil – Kun spil med mindst … timer [0–10000] (3.4.9) |
| `addon_hours` | 24 | DLC'er til dine spil – Kig hver … time [6–336] (3.4.9) |
| `addon_days` | 7 | DLC'er til dine spil – Se efter nye DLC'er hver … dag [1–90] (3.4.9) |
| `addon_batch` | 200 | DLC'er til dine spil – Spil pr. spørgsmål til Steam [20–200] (3.4.9) |
| `addon_pause` | 2 | DLC'er til dine spil – Pause mellem to spørgsmål, sekunder [0.5–30] (3.4.9) |
| `addon_skip` | `[]` | DLC'er til dine spil – Udelad disse spil. AppID'er for spil eller enkelte DLC'er, adskilt med kommaer. De tæller hverken med på listen eller i summerne. (3.4.9) |
| `addon_desktop` | til | DLC'er til dine spil – Besked på denne pc (3.4.9) |
| `addon_phone` | til | DLC'er til dine spil – Besked på telefonen (3.4.9) |
| `lo_on` | til | Startparametre – Kig af sig selv. Læser den ene fil på denne pc. Steam bliver ikke spurgt om noget. (3.5.0) |
| `lo_auto` | til | Startparametre – Skriv ændringer, så snart Steam er lukket. Fra: De venter, til du trykker på »Skriv nu«. Steam lukkes aldrig på grund af dette. (3.5.0) |
| `lo_notice` | til | Startparametre – Notér, hvad der ændres uden for dette program. Uden dette kan intet, som Steam har glemt, hentes tilbage. (3.5.0) |
| `lo_order` | `name` | Startparametre – Listens rækkefølge: `name` = Efter navn / `hours` = Mest spillede først / `changed` = Senest ændrede kommer først (3.5.0) |
| `lo_minutes` | 60 | Startparametre – Kig hvert … minut [5–1440] (3.5.0) |
| `lo_wait` | 10 | Startparametre – Vent … sekunder, efter Steam er lukket [0–120] (3.5.0) |
| `lo_hints` | til | Startparametre – Sig til, når noget ligner en fejl. Et åbent anførselstegn, et ord to gange, %command% mangler. Kun tip: Hvad et spil forstår, ved kun spillet selv. (3.5.0) |
| `lo_tools` | fra | Startparametre – Også det, der ikke er i dit bibliotek. Refunderede spil og værktøjer efterlader ofte deres startparametre. Steam oplyser kun deres nummer her. (3.5.0) |
| `lo_keep` | 365 | Startparametre – Gem ændringerne i … dage (0 = for altid) [0–3650] (3.5.0) |
| `lo_backups` | 10 | Startparametre – Kopier af Steams fil [1–50]. Der laves en før hver skrivning. Den ældste ryger, når der er flere. (3.5.0) |
| `lo_desktop` | til | Startparametre – Besked på denne pc (3.5.0) |
| `lo_templates` | `["-novid -nojoy", "-windowed -noborder", "gamemoderun %command%"]` | Startparametre – Gem som skabelon (3.5.0) |
| `players_on` | til | Spillertal – Kig af sig selv. Steam svarer for ét spil pr. spørgsmål. Et stort bibliotek spørges derfor i mindre portioner fordelt over dagen, uden nøgle og uden login. (3.5.2) |
| `players_hours` | 24 | Spillertal – Kig hver … time [3–336] (3.5.2) |
| `players_tell` | `none` | Spillertal – Send en besked: `none` = Aldrig / `wake` = Når et spil vågner / `fall` = Når et spil falder i søvn / `both` = Begge dele (3.5.2) |
| `players_order` | `most` | Spillertal – Listens rækkefølge: `most` = Flest spillere først / `least` = Færrest spillere først / `change` = Største forskel først / `name` = Efter navn / `hours` = Mest spillede først (3.5.2) |
| `players_tiny` | 20 | Spillertal – Næsten ingen: færre end … spillere [2–1000] (3.5.2) |
| `players_big` | 10000 | Spillertal – Fyldt: fra … spillere [100–1000000] (3.5.2) |
| `players_rise` | 200 | Spillertal – Vågner: mindst … % flere end normalt [20–5000] (3.5.2) |
| `players_fall` | 70 | Spillertal – Falder i søvn: mindst … % færre end normalt [20–95] (3.5.2) |
| `players_least` | 50 | Spillertal – … og med mindst så mange spillere [1–100000]. Fra én spiller til fire ville ellers være et rykind på 300 %. (3.5.2) |
| `players_days` | 14 | Spillertal – Normalt er midten af de seneste … dage [3–60]. Programmet skal bruge tre dage selv, før det kan sige, hvad der er normalt for et spil. (3.5.2) |
| `players_sure` | 3 | Spillertal – Tæller kun, når det stadig er sådan efter … timer [0–72]. Klokken fire om morgenen er hvert spil stille. 0 = det første kig tæller. (3.5.2) |
| `players_played` | fra | Spillertal – Kun spil, jeg har spillet (3.5.2) |
| `players_apps` / `players_tools` / `players_demos` | fra / fra / fra | Spillertal – Også programmer / Også værktøjer / Også demoer (4.0.6) |
| `players_family` | til | Spillertal – Medregn spil lånt fra Steam-familien (3.5.2) |
| `players_skip` | `[]` | Spillertal – Udelad disse spil. AppID'er med komma imellem. De tæller hverken på listen eller i summerne. (3.5.2) |
| `players_batch` | 200 | Spillertal – Spil pr. kig [20–2000]. Et automatisk kig spørger om så mange spil, de næste følger 15 minutter senere. Knappen spørger om dem alle. (3.5.2) |
| `players_pause` | 1.5 | Spillertal – Pause mellem to spørgsmål, sekunder [0.5–30] (3.5.2) |
| `players_keep` | 60 | Spillertal – Gem hver dags tal i … dage [7–365] (3.5.2) |
| `players_desktop` | til | Spillertal – Besked på denne pc (3.5.2) |
| `players_phone` | til | Spillertal – Besked på telefonen (3.5.2) |
| `cl_on` | til | Gemte spil i Steam Cloud – Hold listen opdateret. Kræver web-login fra gratispakkerne og én forespørgsel til Steam hver gang. (3.5.3) |
| `cl_days` | 3 | Gemte spil i Steam Cloud – Kig hver … dag [1–90] (3.5.3) |
| `cl_copy` | fra | Gemte spil i Steam Cloud – Kopiér selv nye og ændrede filer. Første gang kan det tage et stykke tid: Hvert spil koster én forespørgsel, hver fil én download. (3.5.3) |
| `cl_dir` | `""` | Gemte spil i Steam Cloud – Mappe til kopierne. Tomt = »Steam-Cloud« i dine dokumenter. Hvert spil får sin egen mappe. (3.5.3) |
| `cl_scope` | `all` | Gemte spil i Steam Cloud – Hvilke spil: `all` = Alle med filer i skyen / `only` = Kun dem på listen / `except` = Alle undtagen dem på listen / `absent` = Kun spil, der ikke er installeret på denne pc (3.5.3) |
| `cl_games` | `[]` | Gemte spil i Steam Cloud – Liste over spil (AppID'er). Tal med komma, for eksempel 620, 440. AppID'et står i butikssidens adresse. (3.5.3) |
| `cl_hidden` | fra | Gemte spil i Steam Cloud – Kopiér også filerne fra skjulte spil. Deres navn ville så stå på en mappe, hvor alle kan se det. (3.5.3) |
| `cl_keep` | 3 | Gemte spil i Steam Cloud – Ældre versioner af hver fil, der beholdes [0–50]. De ligger i spillets mappe »_old«. 0 = den nye version erstatter den gamle. (3.5.3) |
| `cl_recheck` | 14 | Gemte spil i Steam Cloud – Kig i alle spil igen efter … dage [1–365]. Steams liste viser kun antallet og den afrundede størrelse. En fil, der har ændret sig uden at vokse, findes på denne måde. (3.5.3) |
| `cl_file_mb` | 500 | Gemte spil i Steam Cloud – Udelad filer større end … MB [1–10000] (3.5.3) |
| `cl_free_mb` | 1000 | Gemte spil i Steam Cloud – Lad mindst … MB være ledige på drevet (0 = tjek ikke) [0–1000000] (3.5.3) |
| `cl_pause` | 1 | Gemte spil i Steam Cloud – Pause mellem to spørgsmål, sekunder [0.5–30] (3.5.3) |
| `cl_order` | `size` | Gemte spil i Steam Cloud – Listens rækkefølge: `size` = Største først / `name` = Efter navn / `files` = Flest filer først / `copied` = Senest kopierede først (3.5.3) |
| `cl_tell` | `trouble` | Gemte spil i Steam Cloud – Meddelelser om kopierede filer: `trouble` = Kun når noget gik galt / `all` = Når noget blev kopieret / `none` = Aldrig (3.5.3) |
| `cl_desktop` | til | Gemte spil i Steam Cloud – Besked på denne pc (3.5.3) |
| `cl_phone` | til | Gemte spil i Steam Cloud – Besked på telefonen (3.5.3) |
| `jot_tell` | `none` | Spilnoter – Mind mig om det: `none` = Aldrig / `start` = Når et spil starter / `stop` = Når et spil slutter / `both` = Begge dele. Når et spil starter, dukker dets note op, og til sidst bliver du spurgt, hvor du stoppede. Spil, som programmet idler, tæller ikke. (3.5.5) |
| `jot_scale` | `stars` | Spilnoter – Bedømmelser som: `stars` = Fem stjerner, også halve / `ten` = 1 til 10 / `hundred` = 1 til 100 (3.5.5) |
| `jot_order` | `changed` | Spilnoter – Listens rækkefølge: `changed` = Senest ændrede først / `name` = Efter navn / `rating` = Bedste bedømmelse først / `hours` = Mest spillede først (3.5.5) |
| `jot_pinned` | fra | Spilnoter – Mind kun om fastgjorte spil (3.5.5) |
| `jot_known` | fra | Spilnoter – Spørg kun til sidst, når spillet allerede har en note (3.5.5) |
| `jot_after` | 10 | Spilnoter – Spørg først efter så mange minutters spil [0–600] (3.5.5) |
| `jot_again` | 60 | Spilnoter – Vis tidligst den samme note igen efter … minutter [0–1440] (3.5.5) |
| `jot_show` | 300 | Spilnoter – Tegn fra noten i en besked [20–1000] (3.5.5) |
| `jot_never` | `[]` | Spilnoter – Mind aldrig om disse spil (AppID'er med komma imellem) (3.5.5) |
| `jot_desktop` | til | Spilnoter – Besked på denne pc (3.5.5) |
| `jot_phone` | fra | Spilnoter – Besked på telefonen. Beskeden nævner spillet og siger, at der er en note. Det, du skrev, står ikke i den. (3.5.5) |
| `shops_on` | fra | Spil fra andre butikker – Læs listerne af sig selv. Kun nødvendigt til beskeder. Uden det læses filerne, når du åbner siden. (3.5.6) |
| `shops_hours` | 24 | Spil fra andre butikker – Kig hver … time [1–336] (3.5.6) |
| `shops_tell` | `none` | Spil fra andre butikker – Send en besked: `none` = Aldrig / `double` = Når jeg ejer et spil to gange / `wish` = Når jeg allerede ejer et ønske et andet sted / `both` = Begge dele (3.5.6) |
| `shops_order` | `name` | Spil fra andre butikker – Listens rækkefølge: `name` = Efter navn / `shop` = Efter butik / `hours` = Mest spillede først (3.5.6) |
| `shops_epic` | til | Spil fra andre butikker – Epic Games Launcher. Kender dine installerede spil og som regel også resten af dit Epic-bibliotek. (3.5.6) |
| `shops_galaxy` | til | Spil fra andre butikker – GOG Galaxy (3.5.6) |
| `shops_linked` | til | Spil fra andre butikker – Også det, der er knyttet til GOG Galaxy. Hvis du har tilknyttet Epic, Xbox, Ubisoft eller andre i Galaxy, vises deres spil også. Steam udelades. (3.5.6) |
| `shops_heroic` | til | Spil fra andre butikker – Heroic Games Launcher. Kender Epic, GOG og Amazon, også på Linux og Mac. (3.5.6) |
| `shops_amazon` | til | Spil fra andre butikker – Amazon Games (3.5.6) |
| `shops_loose` | til | Spil fra andre butikker – Se bort fra udgaven ved sammenligning. »Ultimate Edition« eller »GOTY« efter et navn tæller ikke. Sådanne træffere markeres med »sandsynligvis«. Remasters forbliver selvstændige spil. (3.5.6) |
| `shops_family` | fra | Spil fra andre butikker – Medregn spil lånt fra Steam-familien (3.5.6) |
| `shops_wishes` | til | Spil fra andre butikker – Sammenlign med min Steam-ønskeliste. Bruger ønskelisten, som dette program sidst læste den, så Steam spørges ikke om det. (3.5.6) |
| `shops_apart` | `[]` | Spil fra andre butikker – Sammenlign aldrig disse spil. Navne med komma imellem, til spil, der kun tilfældigvis deler navn. Et højreklik på listen gør det samme. (3.5.6) |
| `shops_desktop` | til | Spil fra andre butikker – Besked på denne pc (3.5.6) |
| `shops_phone` | til | Spil fra andre butikker – Besked på telefonen (3.5.6) |
| `comp_on` | til | Programmer til dine spil – Start og luk programmerne automatisk. Fra: Intet starter længere. Det, der er åbent lige nu, lukkes stadig efter spillet. (3.5.8) |
| `comp_linger` | 15 | Programmer til dine spil – Vent efter spillet (sekunder) [0–600]. Et spil, der går ned eller starter igen inden for denne tid, lukker ikke programmerne. (3.5.8) |
| `comp_grace` | 10 | Programmer til dine spil – Tid til at lukke (sekunder) [1–120]. Derefter tæller det som ikke lukket. Kun med magt, hvor du har valgt det for programmet. (3.5.8) |
| `comp_keep` | 100 | Programmer til dine spil – Poster i historikken (0 = ingen) [0–1000] (3.5.8) |
| `comp_tell` | `trouble` | Programmer til dine spil – Send en besked: `none` = Aldrig / `trouble` = Kun når noget går galt / `all` = Hver start og hver afslutning (3.5.8) |
| `comp_never` | `[]` | Programmer til dine spil – Spil, der aldrig starter et program (AppID'er med kommaer imellem) (3.5.8) |
| `comp_desktop` | til | Programmer til dine spil – Besked på denne pc (3.5.8) |
| `comp_phone` | fra | Programmer til dine spil – Besked på telefonen (3.5.8) |
| `mods_on` | til | Workshop-mods – Hold øje med mine mods. Ét spørgsmål til Steam pr. 100 mods, uden nøgle og uden login. (3.5.9) |
| `mods_hours` | 12 | Workshop-mods – Kig hver … time [1–336] (3.5.9) |
| `mods_fresh` | 14 | Workshop-mods – Tæller som nyligt opdateret i … dage [1–365] (3.5.9) |
| `mods_sure` | 6 | Workshop-mods – Meld først et forsvundet mod efter … timer [0–72]. Til den tid skal et kig mere sige det samme. Nogle skabere skjuler kun et mod et øjeblik, mens de arbejder på det. (3.5.9) |
| `mods_skip` | `[]` | Workshop-mods – Udelad mods til disse spil. Tal med komma, for eksempel 620, 440. AppID'et står i butikssidens adresse. (3.5.9) |
| `mods_copy` | fra | Workshop-mods – Kopiér selv nye og ændrede mods. Kræver lige så meget plads igen som selve modsene. Listen viser, hvor meget det er. (3.5.9) |
| `mods_dir` | `` | Workshop-mods – Mappe til kopierne. Tomt = »Steam-Workshop« i dine dokumenter. I den en mappe for hvert spil og i den en for hvert mod. (3.5.9) |
| `mods_scope` | `all` | Workshop-mods – Kopiér mods til hvilke spil: `all` = Alle spil med mods / `only` = Kun dem på listen / `except` = Alle undtagen dem på listen (3.5.9) |
| `mods_games` | `[]` | Workshop-mods – Liste over spil (AppID'er). Tal med komma, for eksempel 620, 440. AppID'et står i butikssidens adresse. (3.5.9) |
| `mods_gone_only` | fra | Workshop-mods – Kopiér kun mods, der er forsvundet. Sparer en masse plads, men Steam kan være hurtigere og slette filerne, før programmet opdager det. (3.5.9) |
| `mods_hidden` | fra | Workshop-mods – Kopiér også mods til skjulte spil. Deres navn ville så stå på en mappe, hvor alle kan se det. (3.5.9) |
| `mods_keep` | 1 | Workshop-mods – Ældre versioner af hvert mod, der gemmes [0–20]. De ligger i spillets mappe »_old«: vejen tilbage, når en opdatering ødelægger dit gemte spil. 0 = den nye version erstatter den gamle. (3.5.9) |
| `mods_item_mb` | 5000 | Workshop-mods – Udelad mods, der er større end … MB [1–200000] (3.5.9) |
| `mods_free_mb` | 5000 | Workshop-mods – Lad mindst … MB være ledige på drevet (0 = tjek ikke) [0–1000000] (3.5.9) |
| `mods_order` | `state` | Workshop-mods – Listens rækkefølge: `state` = Det, der kræver opmærksomhed, først / `changed` = Senest ændrede først / `name` = Efter navn / `game` = Efter spil / `size` = Største først (3.5.9) |
| `mods_tell` | `none` | Workshop-mods – Beskeder om mods: `none` = Aldrig / `gone` = Kun når et er forsvundet / `update` = Kun om opdateringer / `both` = Om begge dele (3.5.9) |
| `mods_desktop` | til | Workshop-mods – Besked på denne pc (3.5.9) |
| `mods_phone` | til | Workshop-mods – Besked på telefonen (3.5.9) |
| `dl_on` | til | Steam-downloads – Hold øje med Steams downloads. Læser det, Steam alligevel skriver på denne pc, og fører en liste over det, der er blevet færdigt. Der spørges ikke hos Steam online til det. (3.4.6) |
| `dl_yield` | fra | Steam-downloads – Idlingen gør plads til downloads. Kun når Steam holder en download tilbage, fordi noget idles. Spilletid, præstationer og byttekort holder pause, til alt er hentet, og fortsætter derefter af sig selv. Hvis du tillader downloads under spil i Steam, er det ikke nødvendigt. (3.4.6) |
| `dl_power` | `wait` | Steam-downloads – Downloads og pc'ens dvale: `off` = Har intet med hinanden at gøre / `wait` = Pc'en forbliver vågen, til alt er hentet (anbefales) / `alone` = … og downloads alene kan slukke den bagefter. Hvad der sker til sidst, bestemmer du under »Pc'ens dvale«; så længe intet er valgt dér, forbliver pc'en bare vågen. Downloads, du har sat på pause, eller som Steam har planlagt til senere, tæller ikke. (3.4.6) |
| `dl_tell` | `none` | Steam-downloads – Sig til, når noget er færdigt: `none` = Aldrig / `each` = Hvert spil / `all` = Én gang, når alt er der (3.4.6) |
| `dl_held` | fra | Steam-downloads – Sig til, når Steam holder en download tilbage (3.4.6) |
| `dl_unit` | `bytes` | Steam-downloads – Vis hastigheden i: `bytes` = MB/s / `bits` = Mbit/s (3.4.6) |
| `dl_held_after` | 10 | Steam-downloads – Reagér, når den er holdt tilbage i … minutter [1–1440] (3.4.6) |
| `dl_yield_max` | 120 | Steam-downloads – Gør plads i højst … minutter [5–1440]. Derefter fortsætter idlingen, og den gør kun plads igen til en anden download. Hvis intet hentes, selvom den gjorde plads, fortsætter den efter 15 minutter. (3.4.6) |
| `dl_yield_from` | 0 | Steam-downloads – Gør først plads fra kl [0–23] (3.4.6) |
| `dl_yield_to` | 0 | Steam-downloads – … til kl [0–23]. Samme klokkeslæt to gange betyder hele dagen. (3.4.6) |
| `dl_every` | 15 | Steam-downloads – Mens noget er åbent: kig hvert … sekund [5–600] (3.4.6) |
| `dl_calm` | 60 | Steam-downloads – Ellers: kig hvert … sekund [10–3600] (3.4.6) |
| `dl_min_mb` | 0 | Steam-downloads – Sig kun til fra … MB [0–1000000] (3.4.6) |
| `dl_tools` | fra | Steam-downloads – Medregn Steams egne værktøjer (Proton, redistributables) (3.4.6) |
| `dl_never` | `[]` | Steam-downloads – Ignorér disse spil. AppID'er, adskilt med kommaer. Hverken vist eller meldt, og idlingen gør ikke plads til dem. (3.4.6) |
| `dl_keep` | 365 | Steam-downloads – Behold listen i … dage (0 = for altid) [0–3650] (3.4.6) |
| `dl_desktop` | til | Steam-downloads – Besked på denne pc (3.4.6) |
| `dl_phone` | til | Steam-downloads – Besked på telefonen (3.4.6) |
| `savegame_ludusavi`, `savegame_ludusavi_scope`, `_save` / `_config` / `_untagged` / `_other_os` / `_proton` / `_registry` / `_cloud`, `_max_files` / `_max_mb`, `_extra_roots`, `_url` | true, library, true/true/true/false/true/true/true, 20000/4096, [], "" | gemte spil (Ludusavi, 1.3.9) |
| `savegame_nonsteam` | true | Led også efter deres gemte spil (anbefales) (2.5.5) |
| `savegame_nonsteam_shortcuts` | true | Spil, du selv har føjet til Steam (2.5.5) |
| `savegame_nonsteam_hidden` | true | Også dem, der er skjult i Steam (2.5.5) |
| `savegame_nonsteam_unknown` | true | Vis dem, selvom intet gemmested er kendt (2.5.5) |
| `savegame_nonsteam_match` | mappe | Find i databasen (2.5.5) |
| `savegame_nonsteam_steam_places` | false | Tjek også steder, der kun er beregnet til Steam-versionen (2.5.5) |
| `savegame_nonsteam_folders` | [] | Mapper med andre spil (adskilt med ;) (2.5.5) |
| `savegame_own_games` | [] | Egne spil (2.5.5) |
| `savegame_registry_machine` | true | Også nøgler for alle pc'ens brugere (gendannelse kræver administratorrettigheder) (2.5.5) |
| `savegame_registry_mode` | flet | Ved gendannelse (2.5.5) |
| `savegame_registry_max_kb` | 10240 | Sikkerhedsbremse – højst KB pr. spil (2.5.5) |
| `save_editor_backup` / `_backup_keep` / `_full_backup`, `_confirm`, `_keep_types`, `_check_changed`, `_decompress`, `_hex_fallback`, `_max_mb`, `_sqlite_rows`, `_case` / `_regex` / `_keys` / `_values` / `_whole`, `_hex_width`, `_endian`, `_json_indent`, `_encoding`, `_registry`, `_list_all`, `_format_map` | true / 20 / false, true, true, true, true, true, 64, 5000, false/false/true/true/false, 16, little, auto, auto, true, false, "" | editor til gemte spil (1.4.1) |
| `savetab_show`, `_autoscan`, `_extra`, `_backups`, `_sort`, `_double` | all, true, true, true, name, edit | 💾 Gemte spil (1.4.7) |
| `cheats_prefer`, `_only_library`, `_confirm`, `_verify`, `_clamp`, `_check_running`, `_group_digits`, `_mod_updates`, `_own_file` | true, false, true, true, true, true, true, true, "" | Gemte spil med almindelige ord, snydemenu og mods (1.5.7) |
| `collections_rules` / `collections_prefix` | `tag`, `playtime` / `SIA · ` | ryd op i samlinger |
| `collections_auto_rules` | [] | egne automatiske regler for samlinger (1.5.3) |
| `collections_min_size` | 2 | mindste samling for de indbyggede regler (1.5.3) |
| `store_search_facts_limit` | 200 | spil, der spørges om pr. klik på »Indlæs gennemspilningstider og ProtonDB« i butikssøgningen (1.9.0) |
| `proton_cache_days` | 30 | dage, før ProtonDB spørges igen om et spil (1.9.0) |
| `proton_pause_ms` | 300 | pause mellem to spørgsmål til ProtonDB i millisekunder (1.9.0) |
| `bundles_auto` | til | Opdater automatisk, når listen er for gammel (2.1.1) |
| `bundles_cache_hours` | 24 | For gammel efter (timer) (2.1.1) |
| `bundles_full_days` | 14 | Gennemgå alle numre igen efter (dage) (2.1.1) |
| `bundles_pause_ms` | 500 | Pause mellem forespørgsler (ms) (2.1.1) |
| `bundles_limit` | 5000 | Rækker vist, højst (0 = alle, anbefalet 5000) (2.1.1) |
| `bundles_double` | butik | Dobbeltklik (2.1.1) |
| `cart_max_items` | 50 | Højst pr. klik (2.1.1) |
| `cart_batch` | 10 | Sendes sammen (2.1.1) |
| `cart_pause_ms` | 1000 | Pause mellem to portioner (ms) (2.1.1) |
| `cart_confirm` | til | Vis først listen med dagens priser (2.1.1) |
| `cart_warn_total` | 50 | Spørg en gang til over (€, 0 = aldrig) (2.1.1) |
| `cart_unmark` | til | Fjern markeringerne bagefter (2.1.1) |
| `cart_open` | browser | Bagefter (2.1.1) |
| `pkgs_on` | fra | Gem hele pakkekataloget i cachen (2.1.9) |
| `pkgs_scope` | skjult | Hvor meget (2.1.9) |
| `pkgs_stream` | til | Opdater ændrede pakker fra Steams liste over ændringer (2.1.9) |
| `pkgs_minutes` | 5 | Kig på listen over ændringer hver (minutter) (2.1.9) |
| `pkgs_full_days` | 30 | Gennemgå alt igen efter (dage) (2.1.9) |
| `pkgs_recent` | 100000 | Nyeste pakkenumre i den korte gennemgang (2.1.9) |
| `pkgs_pause_ms` | 500 | Pause mellem forespørgsler (ms) (2.1.9) |
| `pkgs_single` | fra | Vis også pakker med et enkelt spil i pakkesøgningen (2.1.9) |
| `mkt_on` | fra | Hold hele Steams marked i cachen (2.3.8) |
| `mkt_scope` | alle | Hvad der indlæses (2.3.8) |
| `mkt_auto` | til | Opdater automatisk (2.3.8) |
| `mkt_days` | 7 | Opdater hver (dage) (2.3.8) |
| `mkt_pause` | 5 | Pause mellem to spørgsmål (sekunder) (2.3.8) |
| `mkt_rest_minutes` | 5 | Pause efter »for mange forespørgsler« (minutter, fordobles hver gang) (2.3.8) |
| `mkt_only` | "" | Kun disse spil (AppID'er) (2.3.8) |
| `mkt_skip` | "" | Udelad disse spil (AppID'er) (2.3.8) |
| `mkt_points` | 60 | Tidligere priser, der gemmes pr. genstand (2.3.8) |
| `mkt_results` | 1000 | Flest træffere, en søgning viser (2.3.8) |
| `mkt_convert` | til | Omregn priser til min valuta (2.3.8) |
| `mh_on` | fra | Indlæs prishistorikken for hver genstand (2.4.4) |
| `mh_scope` | alle | Hvad der indlæses (2.4.4) |
| `mh_own_first` | til | Mine egne genstande før alt andet (2.4.4) |
| `mh_order` | tilbud | Hvad der kommer først (2.4.4) |
| `mh_days` | 0 | Spørg Steam om en historik igen (2.4.4) |
| `mh_keep_days` | 0 | Hvor meget historik der gemmes (2.4.4) |
| `mh_min_offers` | 0 | Kun genstande med mindst så mange tilbud (2.4.4) |
| `mh_min_price` | 0.0 | Kun genstande fra denne pris (amerikanske dollars) (2.4.4) |
| `mh_only` | "" | Kun disse spil (AppID'er) (2.4.4) |
| `mh_skip` | "" | Udelad disse spil (AppID'er) (2.4.4) |
| `mh_pause` | 8 | Pause mellem to spørgsmål (sekunder) (2.4.4) |
| `mh_adapt` | til | Gå selv langsommere efter »for mange forespørgsler« (2.4.4) |
| `mh_rest_minutes` | 5 | Pause efter »for mange forespørgsler« (minutter, fordobles hver gang) (2.4.4) |
| `mh_cap_gb` | 10 | Denne fil må højst vokse til (GB) (2.4.4) |
| `mh_min_free_gb` | 5 | Lad altid så meget være ledigt på drevet (GB) (2.4.4) |
| `swap_need` | mangler | Byt kort – Du får (2.6.5) |
| `swap_fair` | mangler | Byt kort – Den anden person får (2.6.5) |
| `swap_keep` | 1 | Byt kort – Hvor mange du beholder af hvert kort (2.6.5) |
| `swap_max` | 20 | Byt kort – Højst så mange bytter pr. tilbud (0 = alle) (2.6.5) |
| `swap_foil` | til | Byt kort – Byt også foliekort (kun folie mod folie) (2.6.5) |
| `swap_skip_full` | til | Byt kort – Udelad emblemer, der allerede er på højeste niveau (2.6.5) |
| `swap_keep_theirs` | 1 | Byt kort – Hvor mange den anden person beholder af hvert kort (2.6.5) |
| `swap_max_loss` | 0.0 | Byt kort – Dit kort må højst være så meget mere værd (0 = uanset hvor meget) (2.6.5) |
| `swap_skip_games` | – | Byt kort – Spring disse spil over (AppID'er) (2.6.5) |
| `swap_remember_days` | 3 | Byt kort – Læg kortene i et åbnet tilbud til side i så mange dage (0 = nej) (2.6.5) |
| `swap_most` | 50 | Byt kort – Højst så mange personer pr. søgning (0 = alle) (2.6.5) |
| `swap_pause` | 8 | Byt kort – Pause mellem to spørgsmål (sekunder) (2.6.5) |
| `swap_login` | fra | Byt kort – Læs med dit eget login (viser også lagre, der kun er åbne for venner) (2.6.5) |
| `swap_fill` | til | Byt kort – Nævn kortene i linket til byttesiden (2.6.5) |
| `swap_only` | fra | Byt kort – Vis kun personer med passende bytter (2.6.5) |
| `swap_hours` | 12 | Byt kort – Venners kort tæller som aktuelle i så mange timer (2.6.5) |
| `swap_people` | [] | Byt kort – Tilføj person (2.6.5) |
| `swap_hidden` | [] | Byt kort – Spørg aldrig denne person (2.6.5) |
| `buy_goal` | `set` | Køb manglende kort – Mål: `set` = gør hvert sæt færdigt én gang / `level` = op til det valgte emblemniveau (4.0.1) |
| `buy_level` | 5 | Køb manglende kort – Saml kort op til dette emblemniveau [1–5] (3.2.7) |
| `buy_foil` | fra | Køb manglende kort – Også folieemblemer (dyrt) (3.2.7) |
| `buy_min_have` | 1 | Køb manglende kort – Kun sæt med mindst så mange forskellige kort (0 = også sæt, der aldrig er påbegyndt) [0–20] (3.2.7) |
| `buy_min_share` | 0 | Køb manglende kort – Kun sæt, der er komplette til mindst denne procent [0–100] (3.2.7) |
| `buy_min_hours` | 0 | Køb manglende kort – Kun spil med mindst så mange timer [0–100000] (3.2.7) |
| `buy_max_sets` | 10 | Køb manglende kort – Så mange sæt på én gang (0 = alle) [0–500] (3.2.7) |
| `buy_order` | `fewest` | Køb manglende kort – Hvilke sæt der kommer først: `fewest` = færrest manglende kort / `cheap` = billigste / `played` = mest spillede først / `name` = efter navn (3.2.7) |
| `buy_max_card` | 0 | Køb manglende kort – Udelad sæt med et kort, der er dyrere end dette (0 = ingen grænse) [0–1000] (3.2.7) |
| `buy_max_set` | 0 | Køb manglende kort – Udelad sæt, der koster mere end dette i alt (0 = ingen grænse) [0–10000] (3.2.7) |
| `buy_budget` | 0 | Køb manglende kort – Gå ikke over dette beløb på én gang (0 = ingen grænse) [0–100000] (3.2.7) |
| `buy_skip_drops` | fra | Køb manglende kort – Udelad spil, der stadig giver kort gratis (3.2.7) |
| `buy_skip_games` | – | Køb manglende kort – Spring disse spil over (AppID'er) (3.2.7) |
| `buy_again_days` | 1 | Køb manglende kort – Foreslå ikke et sæt igen i så mange dage, efter at det er åbnet hos Steam [0–60] (3.2.7) |
| `buy_per_page` | 15 | Køb manglende kort – Forskellige kort på én Steam-side [1–100] (3.2.7) |
| `buy_open` | til | Køb manglende kort – Læs det, der er for gammelt, når siden åbnes (3.2.7) |
| `buy_pause` | 3 | Køb manglende kort – Pause mellem to spørgsmål (sekunder) [1–60] (3.2.7) |
| `buy_hours` | 6 | Køb manglende kort – Kort og priser regnes for aktuelle i så mange timer [1–720] (3.2.7) |
| `buy_all` | til | Køb manglende kort – Læs priserne på alle passende sæt lidt efter lidt i baggrunden (3.9.8) |
| `buy_all_pause` | 8 | Køb manglende kort – Pause mellem to spørgsmål i baggrunden (sekunder) [3–120] (3.9.8) |
| `buy_all_days` | 7 | Køb manglende kort – Læs priser i baggrunden igen efter så mange dage [1–90] (3.9.8) |
| `fc_by` | `total` | Sammenlign med venner – Placeringerne tæller: `total` = alle timer / `recent` = de seneste to uger (3.1.2) |
| `fc_view` | `friends` | Sammenlign med venner – Vis først: `friends` = Venner / `together` = Én ven / `games` = Spil for spil (3.1.2) |
| `fc_open` | til | Sammenlign med venner – Læs det, der er for gammelt, når siden åbnes (3.1.2) |
| `fc_free` | til | Sammenlign med venner – Medregn gratis spil, der er spillet (3.1.2) |
| `fc_private` | til | Sammenlign med venner – Vis også venner uden synlige timer (3.1.2) |
| `fc_played` | fra | Sammenlign med venner – Kun spil, begge har spillet (3.1.2) |
| `fc_min_hours` | 0 | Sammenlign med venner – Spil: kun fra så mange timer (0 = alle) [0–10000] (3.1.2) |
| `fc_skip_games` | – | Sammenlign med venner – Spring disse spil over (AppID'er) (3.1.2) |
| `fc_most` | 0 | Sammenlign med venner – Højst så mange venner på én gang (0 = alle) [0–2000] (3.1.2) |
| `fc_pause` | 1 | Sammenlign med venner – Pause mellem to spørgsmål (sekunder) [0–60] (3.1.2) |
| `fc_hours` | 24 | Sammenlign med venner – Venners timer regnes for aktuelle i så mange timer [1–720] (3.1.2) |
| `fc_hidden` | [] | Sammenlign med venner – Spørg aldrig denne person (3.1.2) |
| `ng_kind` | `any` | Spilaften – Hvad det kan: `any` = Alle multiplayerspil / `online` = Online / `coop` = Sammen (co-op) / `versus` = Mod hinanden / `couch` = På én sofa / `lan` = På et lokalt netværk (3.6.7) |
| `ng_show` | `any` | Spilaften – Hvem har det: `any` = Alt, der fungerer / `all` = Alle har det / `share` = Ét eksemplar er nok / `buy` = Nogen mangler det (3.6.7) |
| `ng_sort` | `played` | Spilaften – Rækkefølge: `played` = Flest timer sammen / `fresh` = Næsten ikke spillet først / `liked` = Bedste anmeldelser først / `name` = Efter navn / `price` = Billigste først (3.6.7) |
| `ng_played` | `any` | Spilaften – Spillet indtil nu: `any` = Nyt og kendt / `new` = Nyt for alle / `known` = Alle kender det (3.6.7) |
| `ng_missing` | 1 | Spilaften – Foreslå køb, når højst så mange mangler spillet (0 = aldrig) [0–10] (3.6.7) |
| `ng_price` | 0 | Spilaften – Foreslå køb op til denne pris pr. person (0 = enhver pris) [0–500] (3.6.7) |
| `ng_reviews` | 0 | Spilaften – Anmeldelser: mindst så mange procent positive (0 = alle) [0–100] (3.6.7) |
| `ng_share` | til | Spilaften – Medregn spil med Remote Play Together, hvor ét eksemplar er nok (3.6.7) |
| `ng_free` | til | Spilaften – Vis gratis spil, som nogen stadig skal tilføje (3.6.7) |
| `ng_most` | 2000 | Spilaften – Spørg butikken om højst så mange spil [100–20000] (3.6.7) |
| `ng_open` | til | Spilaften – Læs det, der mangler, så snart gruppen ændres (3.6.7) |
| `ng_names` | til | Spilaften – Skriv i den kopierede tekst, hvem der mangler et spil (3.6.7) |
| `ng_skip` | – | Spilaften – Spring disse spil over (AppID'er) (3.6.7) |
| `ng_hours` | 24 | Spilaften – Det, butikken har sagt, gælder i så mange timer [1–168] (3.6.7) |
| `fa_by` | `unlocked` | Sammenlign præstationer – Placeringerne tæller: `unlocked` = oplåste præstationer / `perfect` = spil på 100 % / `average` = gennemsnitlig gennemførelse (3.2.6) |
| `fa_view` | `friends` | Sammenlign præstationer – Vis først: `friends` = Venner / `together` = Én ven / `games` = Spil for spil (3.2.6) |
| `fa_show` | `all` | Sammenlign præstationer – Vis hos en ven: `all` = alle spil / `theirs` = din ven har flere / `mine` = du har flere (3.2.6) |
| `fa_open` | til | Sammenlign præstationer – Læs det, der er for gammelt, når siden åbnes (3.2.6) |
| `fa_secret` | fra | Sammenlign præstationer – Vis teksten for skjulte præstationer (3.2.6) |
| `fa_started` | fra | Sammenlign præstationer – Kun spil, begge har påbegyndt (3.2.6) |
| `fa_min_total` | 0 | Sammenlign præstationer – Spil: kun fra så mange præstationer (0 = alle) [0–5000] (3.2.6) |
| `fa_unplayed` | fra | Sammenlign præstationer – Spørg også om spil uden spilletid (flere forespørgsler til Steam) (3.2.6) |
| `fa_most` | 0 | Sammenlign præstationer – Højst så mange venner på én gang (0 = alle) [0–2000] (3.2.6) |
| `fa_pause` | 1 | Sammenlign præstationer – Pause mellem to spørgsmål (sekunder) [0–60] (3.2.6) |
| `fa_single` | 50 | Sammenlign præstationer – Hvis Steam kun svarer spil for spil: spørg højst om så mange spil pr. ven (0 = ingen) [0–500] (3.2.6) |
| `fa_hours` | 72 | Sammenlign præstationer – Venners præstationer regnes for aktuelle i så mange timer [1–720] (3.2.6) |
| `boom_timer_seconds` | 120 | Selvdestruktionstilstand – Sikkerhedsnedtælling (sekunder, mindst 120) (2.6.6) |
| `boom_what` | `idle` | Selvdestruktionstilstand – Type selvdestruktion. »For alvor« betyder: Steam starter spillet, som om du havde klikket på Spil. Programmer, værktøjer og spil, der stadig mangler en opdatering, holdes udenfor, og det samme gør alt, hvad beskyttelserne holder ude. Spil, der kører gennem en anden launcher, må du måske selv lukke. `idle` = Hele biblioteket idler / `real` = Alle installerede spil for alvor / `both` = Begge dele: de installerede for alvor, resten idler (3.0.2) |
| `boom_phone` | fra | Selvdestruktionstilstand – Telefoner må starte denne tilstand. Fra (anbefales): Ingen telefon kan starte den, heller ikke en administratortelefon. Det er altid muligt at stoppe. Denne kontakt kan kun ændres her på pc'en. (3.0.2) |
| `boom_real_pause` | 5.0 | Selvdestruktionstilstand – Rigtige spil: pause mellem to (sekunder) (3.0.2) |
| `boom_real_max` | 0 | Selvdestruktionstilstand – Rigtige spil: højst (0 = alle) (3.0.2) |
| `boom_real_grace` | 10 | Selvdestruktionstilstand – Rigtige spil: tid til selv at lukke (sekunder) (3.0.2) |
| `boom_kinds` | game, free, app, tool, extra, family | Selvdestruktionstilstand – Hvad der starter (2.6.6) |
| `boom_excluded` | fra | Selvdestruktionstilstand – Start også udelukkede spil (2.6.6) |
| `boom_wave` | 10 | Selvdestruktionstilstand – Spil pr. bølge (2.6.6) |
| `boom_wave_pause` | 1.0 | Selvdestruktionstilstand – Pause mellem to bølger (sekunder) (2.6.6) |
| `boom_minutes` | 0 | Selvdestruktionstilstand – Afslut efter (minutter, 0 = til jeg stopper det) (2.6.6) |
| `boom_min_free_mb` | 0 | Selvdestruktionstilstand – Nødbremse: afslut under (MB ledig hukommelse, 0 = fra) (2.6.6) |
| `boom_low_priority` | til | Selvdestruktionstilstand – Lad Windows og loggen få processoren først (2.6.6) |
| `boom_resume` | til | Selvdestruktionstilstand – Fortsæt bagefter med det, der kørte før (2.6.6) |
| `boom_backup` | til | Selvdestruktionstilstand – Sikkerhedskopiér indstillinger og databaser før start (2.6.6) |
| `boom_beat_seconds` | 1.0 | Selvdestruktionstilstand – Nedbrudslog: notér tilstanden hver (sekunder) (2.6.6) |
| `boom_keep_logs` | 10 | Selvdestruktionstilstand – Nedbrudslogge, der beholdes (2.6.6) |
| `mw_on` | til | Prisalarm – Tjek priserne på huskelisten (anbefales) (2.6.1) |
| `mw_minutes` | 30 | Prisalarm – Tjek hvert … minut (2.6.1) |
| `mw_desktop` | til | Prisalarm – Besked på denne pc (2.6.1) |
| `mw_phone` | til | Prisalarm – Besked på telefonen (2.6.1) |
| `mw_quiet` | fra | Prisalarm – Stilletid: ingen alarm i dette tidsrum (2.6.1) |
| `mw_quiet_from` | 22 | Prisalarm – Stille fra (time) (2.6.1) |
| `mw_quiet_to` | 8 | Prisalarm – Stille til (time) (2.6.1) |
| `mw_quiet_do` | senere | Prisalarm – Alarmer fra stilletiden (2.6.1) |
| `mw_new_drop` | 10 | Prisalarm – Fortæl mig det, når den falder med … % (0 = nej) (2.6.1) |
| `mw_new_rise` | 0 | Prisalarm – Fortæl mig det, når den stiger med … % (0 = nej) (2.6.1) |
| `mw_new_days` | 7 | Prisalarm – Ændringen tæller inden for (2.6.1) |
| `mw_new_once` | fra | Prisalarm – Ring kun én gang, slå så fra (2.6.1) |
| `mw_source` | laveste | Prisalarm – Hvilken pris der tæller (2.6.1) |
| `mw_confirm` | 1 | Prisalarm – Ring kun efter så mange tjek i træk (2.6.1) |
| `mw_rearm` | 3 | Prisalarm – Klar til at ringe igen, når prisen er gået tilbage med … % (2.6.1) |
| `mw_more` | 10 | Prisalarm – Ring igen, hvis prisen flytter sig yderligere … % (0 = nej) (2.6.1) |
| `mw_repeat_hours` | 0 | Prisalarm – Mind mig hver … time, så længe det varer (0 = nej) (2.6.1) |
| `mw_min_sold` | 0 | Prisalarm – Ring kun, hvis mindst så mange blev solgt på 24 timer (2.6.1) |
| `mw_pause` | 8 | Prisalarm – Pause mellem to spørgsmål (sekunder) (2.6.1) |
| `mw_adapt` | til | Prisalarm – Gå selv langsommere efter »for mange forespørgsler« (2.6.1) |
| `mw_rest_minutes` | 5 | Prisalarm – Pause efter »for mange forespørgsler« (minutter, fordobles hver gang) (2.6.1) |
| `mw_log_most` | 200 | Prisalarm – Hvor mange tidligere alarmer der gemmes (2.6.1) |
| `cleanup_steam_leftovers` | til | Steam-rester |

## Telefonfjernbetjening
| Nøgle | Standard | Betydning |
|---|---|---|
| `remote_enabled` | fra | til/Fra |
| `remote_port` | 8765 | port |
| `remote_address` (2.2.3) | – | Adresse i QR-koden; tom = den første (hjemmenetværk) |
| `remote_tls` | til | kryptering |
| `remote_cert_renew` / `remote_cert_every` / `remote_cert_unit` | `start` / 30 / `days` | fornyelse af certifikat |
| `remote_relay` (2.1.6) | fra | Derhjemme og på farten |
| `remote_relay_url` | – | Postkassens adresse |
| `remote_relay_access` / `remote_relay_key` | – | Postkassens to nøgler, gemt krypteret |
| `remote_relay_actions` | til | Styr også på farten (fra: kun kigge) |
| `remote_relay_login` | til | Steam-login også på farten |
| `remote_relay_log` | til | Vis også loggen på farten |
| `remote_phones` (2.5.7) | – | De parrede telefoner med deres nøgler og rettigheder, gemt krypteret |
| `remote_new_role` | `control` | Rettigheder for nyparrede telefoner (`read`, `control`) |
| `remote_relay_admin` | til | Administratortelefoner må også administrere telefoner på farten |
| `remote_control_login` | til | Telefoner med »Styre« må også logge på Steam |
| `remote_control_settings` (2.9.8) | til | Telefoner med »Styre« må ændre programmets indstillinger. Sider om adgang, login og andre tjenester kræver altid en administratortelefon. |
| `remote_sync_phones` (3.1.5) | til | Parrede telefoner, der må ændre indstillinger, deler denne pc's indstillinger |
| `remote_friends` (3.2.1) | `all` | Telefoner må se sammenligningen med venner: `all` = Alle parrede telefoner / `control` = Kun telefoner med »Styre« eller »Administrator« / `admin` = Kun administratortelefoner / `off` = Ingen telefon, kun denne pc. Dine venners navne og timer sendes så fra denne pc til telefonen, altid over den krypterede forbindelse. Telefonen gemmer intet af det. |
| `remote_friend_achievements` (3.2.6) | `same` | Telefoner må se sammenligningen af præstationer: `same` = Samme som for timerne / `all` = Alle parrede telefoner / `control` = Kun telefoner med »Styre« eller »Administrator« / `admin` = Kun administratortelefoner / `off` = Ingen telefon, kun denne pc. Dine venners navne og deres præstationer sendes så fra denne pc til telefonen, altid over den krypterede forbindelse. Steam viser alligevel begge dele til alle, og telefonen gemmer intet af det. |
| `remote_night` (3.6.7) | `same` | Telefoner må se spilaftenen: `same` = Samme som for timerne / `all` = Alle parrede telefoner / `control` = Kun telefoner med »Styre« eller »Administrator« / `admin` = Kun administratortelefoner / `off` = Ingen telefon, kun denne pc. Navnene på dine venner, og hvilke spil de har, går så fra denne pc til telefonen, altid over den krypterede linje. Steam viser alligevel begge dele til alle, og telefonen gemmer intet af det. |
| `remote_paid` (3.3.0) | `admin` | Hvilke telefoner må se de betalte priser: `all` = Alle parrede telefoner / `control` = Kun telefoner med »Styre« eller »Administrator« / `admin` = Kun administratortelefoner / `off` = Ingen telefon, kun denne pc. Hvad du har købt, og hvad det kostede, sendes så fra denne pc til de telefoner, kun over den krypterede forbindelse. Ingen betalingsdata læses eller sendes. |
| `remote_wishes` (3.3.3) | `all` | Hvilke telefoner må se ønskelisten: `all` = Alle parrede telefoner / `control` = Kun telefoner med »Styre« eller »Administrator« / `admin` = Kun administratortelefoner / `off` = Ingen telefon, kun denne pc. Listen, dens priser og dine ønsker går så fra denne pc til de telefoner, kun over den krypterede linje. At ændre et ønske kræver en telefon, der må styre. |
| `remote_saves` (3.3.4) | `all` | Hvilke telefoner må se sikkerhedskopierne af gemte spil: `all` = Alle parrede telefoner / `control` = Kun telefoner med »Styre« eller »Administrator« / `admin` = Kun administratortelefoner / `off` = Ingen telefon, kun denne pc. Kun spillenes navne og sikkerhedskopiernes dato og størrelse går til de telefoner, aldrig en fil. En telefon, der må styre, kan også starte en sikkerhedskopiering. |
| `remote_level` (3.3.5) | `all` | Hvilke telefoner må se Steam-niveauet: `all` = Alle parrede telefoner / `control` = Kun telefoner med »Styre« eller »Administrator« / `admin` = Kun administratortelefoner / `off` = Ingen telefon, kun denne pc. Dit niveau, dine XP og emblemerne på den billigste vej går til de telefoner. En telefon, der må styre, kan også få pc'en til at spørge Steam igen. |
| `remote_steam_check` (3.3.7) | `all` | Telefoner må se Steam-tjekket: `all` = Alle parrede telefoner / `control` = Kun telefoner med »Styre« eller »Administrator« / `admin` = Kun administratortelefoner / `off` = Ingen telefon, kun denne pc. Siden viser kun, hvilke svar der er som forventet, aldrig hvad der står i dem. |
| `remote_shots` (3.3.8) | `all` | Hvilke telefoner må se, hvor mange skærmbilleder der er: `all` = Alle parrede telefoner / `control` = Kun telefoner med »Styre« eller »Administrator« / `admin` = Kun administratortelefoner / `off` = Ingen telefon, kun denne pc. Kun spillenes navne, tal, datoer og størrelser går til de telefoner. En telefon, der må styre, kan også få nye billeder kopieret. |
| `remote_shot_pics` (3.3.8) | `off` | Hvilke telefoner må se små billeder af skærmbillederne: `all` = Alle parrede telefoner / `control` = Kun telefoner med »Styre« eller »Administrator« / `admin` = Kun administratortelefoner / `off` = Ingen telefon, kun denne pc. Slået fra, til du slår det til, fordi skærmbilleder kan vise chats eller navne. Kun Steams lille forhåndsvisning sendes, cirka 200 pixels bred, over den krypterede linje, og kun når du åbner et spil i appen. Telefonen gemmer den ikke. |
| `remote_room` (3.4.0) | `all` | Hvem der ser drevene og de installerede spil: `all` = Alle parrede telefoner / `control` = Kun telefoner med »Styre« eller »Administrator« / `admin` = Kun administratortelefoner / `off` = Ingen telefon, kun denne pc. Telefonen får hvert drevs korte navn, dets ledige plads samt hvert spils navn, størrelse, egne timer, seneste spil og alderen på sikkerhedskopien af de gemte spil. Ingen mapper. Intet kan afinstalleres fra telefonen. |
| `remote_diary` (3.4.1) | `all` | Hvem der ser spildagbogen: `all` = Alle parrede telefoner / `control` = Kun telefoner med »Styre« eller »Administrator« / `admin` = Kun administratortelefoner / `off` = Ingen telefon, kun denne pc. Telefonen får, hvornår du spillede hvilket spil og hvor længe, og de rigtige timer i dit bibliotek. Intet kan ændres eller slettes fra telefonen. |
| `remote_trophies` (3.4.3) | `all` | Trofæskab på telefoner: `all` = Alle parrede telefoner / `control` = Kun telefoner med »Styre« eller »Administrator« / `admin` = Kun administratortelefoner / `off` = Ingen telefon, kun denne pc. Telefonen får navnene på dine sjældneste præstationer med deres spil, pointene og summerne. Skjulte spil holdes ude. |
| `remote_pile` (3.4.4) | `all` | Hvem der ser skammens bunke: `all` = Alle parrede telefoner / `control` = Kun telefoner med »Styre« eller »Administrator« / `admin` = Kun administratortelefoner / `off` = Ingen telefon, kun denne pc. Telefonen får navnene på dine spil med deres tilstand, dine egne timer, gennemspilningstiden, og hvornår du sidst virkelig spillede. Den kan også sætte et spils tilstand. |
| `remote_gone` (3.4.7) | `all` | Spil, der ikke længere er til salg, på telefoner: `all` = Alle parrede telefoner / `control` = Kun telefoner med »Styre« eller »Administrator« / `admin` = Kun administratortelefoner / `off` = Ingen telefon, kun denne pc. Telefonen får navnene på disse spil, hvor længe de har været væk, og dine timer i dem, efter ønske også dem på din ønskeliste. Skjulte spil holdes udenfor. |
| `remote_addons` (3.4.9) | `all` | DLC'er til dine spil på telefoner: `all` = Alle parrede telefoner / `control` = Kun telefoner med »Styre« eller »Administrator« / `admin` = Kun administratortelefoner / `off` = Ingen telefon, kun denne pc. Telefonen får navne og priser på de manglende DLC'er, og hvor mange DLC'er du har til hvert spil. Skjulte spil holdes udenfor. |
| `remote_launch` (3.5.0) | `control` | Startparametre på telefoner: `all` = Alle parrede telefoner / `control` = Kun telefoner med »Styre« eller »Administrator« / `admin` = Kun administratortelefoner / `off` = Ingen telefon, kun denne pc. Kun til at læse: Startparametre kan starte ethvert program, så de ændres kun på pc'en. Adgangskoder og nøgler i dem er overstreget, skjulte spil holdes udenfor. |
| `remote_players` (3.5.2) | `all` | Spillertal på telefoner: `all` = Alle parrede telefoner / `control` = Kun telefoner med »Styre« eller »Administrator« / `admin` = Kun administratortelefoner / `off` = Ingen telefon, kun denne pc. Telefonen får navnene på dine spil, hvor mange der spiller dem, og dine egne timer. Skjulte spil holdes udenfor. |
| `remote_cloud` (3.5.3) | `all` | Steam Cloud på telefoner: `all` = Alle parrede telefoner / `control` = Kun telefoner med »Styre« eller »Administrator« / `admin` = Kun administratortelefoner / `off` = Ingen telefon, kun denne pc. Telefoner ser spillene med antal og størrelse på deres filer, aldrig filnavne eller indhold. Kopierne går altid til pc'en. Skjulte spil holdes udenfor. |
| `remote_jotter` (3.5.5) | `control` | Spilnoter på telefoner: `all` = Alle parrede telefoner / `control` = Kun telefoner med »Styre« eller »Administrator« / `admin` = Kun administratortelefoner / `off` = Ingen telefon, kun denne pc. Telefonen får alt, hvad du har skrevet, dine bedømmelser, tilstandene og dine timer, altid krypteret. Den gemmer intet af det. Telefoner, der må styre, kan også skrive. Skjulte spil holdes udenfor. |
| `remote_shops` (3.5.6) | `all` | Spil fra andre butikker på telefoner: `all` = Alle parrede telefoner / `control` = Kun telefoner med »Styre« eller »Administrator« / `admin` = Kun administratortelefoner / `off` = Ingen telefon, kun denne pc. Telefonen får navnene, butikkerne, om et spil er installeret, dine timer og sammenligningen med Steam. Den får aldrig en mappe. Skjulte spil holdes ude. |
| `remote_companions` (3.5.8) | `control` | Programmer til spil på telefoner: `all` = Alle parrede telefoner / `control` = Kun telefoner med »Styre« eller »Administrator« / `admin` = Kun administratortelefoner / `off` = Ingen telefon, kun denne pc. Telefonen ser navnene på programmerne, om de er åbne, og hvad der skete sidst, aldrig en fil eller mappe. Telefoner, der må styre, kan slå et program til eller fra. De kan hverken tilføje eller starte et. |
| `remote_mods` (3.5.9) | `all` | Workshop-mods på telefoner: `all` = Alle parrede telefoner / `control` = Kun telefoner med »Styre« eller »Administrator« / `admin` = Kun administratortelefoner / `off` = Ingen telefon, kun denne pc. Telefoner ser modsene med tilstand og størrelse, aldrig en mappe på denne pc. Kopier havner altid på pc'en. Skjulte spil forbliver skjult. |
| `remote_downloads` (3.4.6) | `all` | Hvem der ser Steams downloads: `all` = Alle parrede telefoner / `control` = Kun telefoner med »Styre« eller »Administrator« / `admin` = Kun administratortelefoner / `off` = Ingen telefon, kun denne pc. Telefonen får navne og størrelser på det, Steam henter og har hentet, hastigheden, og om idlingen gør plads. Ingen mapper. En telefon, der må styre, kan lade idlingen gøre plads eller fortsætte. |
| `remote_read_log` | til | Telefoner med »Kun kigge« må se loggen |
| `remote_phone_note` | til | Besked på denne pc, når en telefon parres |
| `remote_away_days` | 0 | Log telefoner af, der ikke er set i så mange dage (0 = aldrig) |
| `remote_patch_show` (2.9.4) | til | Vis datoen for sikkerhedsopdateringen på Android-telefoner |
| `remote_patch_days` | 90 | Markér sikkerhedsopdateringer, der er ældre end så mange dage (0 = aldrig) |
| `remote_relay_pair` (2.7.2) | til | Par nye telefoner via postkassen |
| `remote_invite_minutes` | 10 | Parring hvor som helst: minutter, til QR-koden udløber |
| `remote_invite_phones` | 1 | Parring hvor som helst: telefoner, én QR-kode lukker ind |
| `chat_on` (2.5.8) | til | Messenger mellem denne pc og telefonerne |
| `chat_between` | til | Telefoner må skrive til hinanden |
| `chat_read_only` | til | Telefoner, der kun må kigge, må skrive |
| `chat_road` | til | Også på farten, via din Cloudflare-postkasse |
| `chat_receipts` | til | Fortæl de andre, hvad jeg har læst |
| `chat_sound` | til | Lyd ved nye beskeder |
| `chat_secret` | fra | Dæk nye beskeder til (tophemmeligt) |
| `chat_enter` | til | Enter sender, Skift + Enter laver en ny linje |
| `chat_note` | `name` | Notifikation ved nye beskeder (`off`, `some`, `name`, `full`) |
| `chat_burn` | 0 | Nye beskeder destruerer sig selv efter læsning (`0`, `10`, `60`, `3600`, `86400`) |
| `chat_keep_days` | 0 | Slet beskeder på denne enhed efter (`0`, `1`, `7`, `30`, `90`, `365`) |
| `chat_days` | 14 | Uafhentede beskeder venter i (`1`, `7`, `14`, `30`) |
| `chat_key_days` | 7 | Ny brevnøgle efter (`1`, `7`, `30`) |
| `chat_sync_what` (2.9.5) | `note, receipts, secret, burn, keep, keys, groups` | Samme indstillinger på alle enheder: Delt fra messengeren (`note` = Notifikation ved nye beskeder, `receipts` = Fortæl de andre, hvad jeg har læst, `secret` = Dæk nye beskeder til (tophemmeligt), `burn` = Nye beskeder destruerer sig selv efter læsning, `keep` = Slet beskeder på denne enhed efter, `keys` = Ny brevnøgle efter, `groups` = Ændr grupper fra enhver enhed) |
| `chat_sync_more` (2.9.7) | `news_others, news_tests, net_ask, update_told, update_back` | Samme indstillinger på alle enheder: Delt fra de andre indstillinger (`news_others` = `update_log_others`, `news_tests` = `update_log_tests`, `net_ask` = `net_public_ip`, `update_told` = `update_tell_after`, `update_back` = `update_back_updates`) |
| `ping_keep` (2.3.3) | til | Gem en historik over pingene |
| `ping_keep_days` | 365 | Gem ping i (dage). 0 = for altid. Højst de nyeste 4.000 målinger gemmes. |
| `nb_way` (2.9.6) | `calm` | Hvornår skal beskeden komme? `calm` = Samlet, så snart der ikke kommer mere nyt (anbefales), `every` = Samlet, med et fast interval, `daily` = Samlet, én gang om dagen, `each` = Med det samme, hver eneste (mange beskeder) |
| `nb_kinds` | `free, game` | Hvad der samles: `free` = Nye gratispakker tilføjet, `game` = Et spil har nået sit mål, `other` = Alt andet (Steam-begivenheder, priser, internetafbrydelse …) |
| `nb_quiet_minutes` / `nb_max_minutes` | 5 / 60 | Intet nyt i (minutter) / Men vent ikke længere end (minutter) |
| `nb_every_minutes` / `nb_hour` | 60 / 18 | Interval (minutter) / På dette klokkeslæt (0–23) |
| `nb_names` | 5 | Nævn så mange pakker eller spil (0 = kun antallet) |
| `nb_ver_way` (4.0.2) | `pace` | Nye versioner af dette program: `pace` = Den første med det samme, de næste samlet (anbefales), `daily` = Samlet, én gang om dagen, `each` = Med det samme, hver eneste (mange beskeder) |
| `nb_ver_hours` / `nb_ver_hour` | 6 / 18 | Næste besked tidligst efter (timer) / På dette klokkeslæt (0–23) |
| `push_enabled` (1.8.8) | fra | Send beskeder til telefonen |
| `push_tell` | `game, finished, stopped, standby, free, notice, offline` | Hvad der meldes: `game` = Et spil har nået sit mål, `finished` = Alt færdigt, `stopped` = Stoppet med arbejde tilbage, `standby` = Venter på nye spil, `free` = Nye gratispakker tilføjet, `notice` = Steam-begivenheder (udsalg, klistermærker, datoer), `offline` = Alarm: pc'en kan ikke længere nås, `started` = Noget blev startet |
| `push_topic` | – | Privat kanal (hold den hemmelig som en adgangskode) |
| `push_server` / `push_token` | `https://ntfy.sh` / – | ntfy-server / Adgangstoken (valgfrit) |
| `push_offline_minutes` / `push_offline_running` | 30 / til | Offlinealarm efter (minutter) / Kun offlinealarm, mens noget kører |
| `push_names` / `push_pc_name` | til / fra | Nævn spillenes navne / Nævn denne pc's navn |
| `push_collect_minutes` | 5 | Saml færdige spil i (minutter, 0 = meld med det samme) |
| `push_priority` | 3 | Vigtighed (1 = uden lyd, 5 = haster) |
| `push_quiet` / `push_quiet_from` / `push_quiet_to` | fra / 22 / 8 | Stilletid: kommer uden lyd / Stille fra (time) / Stille til (time) |
| `push_alarm_loud` | fra | Offlinealarmen må ringe også da |
| `push_day_max` | 100 | Beskeder pr. dag, højst |
| `push_click` | til | Et tryk på en besked åbner vores telefonapp |
| `out_discord_on` / `out_telegram_on` / `out_home_on` / `out_web_on` | fra | Nyt til Discord, Telegram og mere – Send nyt hertil (2.6.0) |
| `out_discord_tell` / `out_telegram_tell` / `out_home_tell` / `out_web_tell` | `game, finished, stopped, standby, free, event, check, limit, net, morning, price, giveaway, release, news, power, paid, cards, wish, saves, level, steam, shots, room, diary, trophy, pile, download, gone, addon, players, cloud, mods, shops` | Hvad der meldes: `game` = Et spil har nået sit mål, `finished` = Alt færdigt, `stopped` = Stoppet med arbejde tilbage, `standby` = Venter på nye spil, `free` = Nye gratispakker tilføjet, `event` = Steam-begivenheder (udsalg, klistermærker, datoer), `check` = Snubletråd: hold øje med spilletiden, `limit` = Alle Steam-pladser er optaget, `net` = Internetafbrydelse, `morning` = Godmorgenrapport, `price` = Prisalarm, `giveaway` = Gratis spil i andre butikker, `release` = Udgivelseskalender, `news` = Nyheder om dine spil, `power` = Pc'ens slumre, `started` = Noget blev startet, `paid` = Betalte priser (3.3.0), `cards` = Kortvagt (3.3.1), `wish` = Ønskeliste og tilbudsalarm (3.3.3), `saves` = Sikkerhedskopiér gemte spil automatisk (3.3.4), `level` = Steam-niveau (3.3.5), `steam` = Steam-tjek (3.3.7), `shots` = Kopiér skærmbilleder automatisk (3.3.8), `room` = Skaf plads på fulde drev (3.4.0), `diary` = Spildagbog (3.4.1), `trophy` = Trofæskab (3.4.3), `pile` = Skammens bunke (3.4.4), `download` = Steam-downloads (3.4.6), `gone` = Ikke længere til salg (3.4.7), `addon` = DLC'er til dine spil (3.4.9), `players` = Spillertal (3.5.2), `cloud` = Gemte spil i Steam Cloud (3.5.3), `mods` = Workshop-mods (3.5.9), `shops` = Spil fra andre butikker (3.5.6) |
| `out_discord_names` / `out_telegram_names` / `out_home_names` / `out_web_names` | til | Nævn spillenes navne |
| `out_discord_silent` / `out_telegram_silent` / `out_home_silent` / `out_web_silent` | fra | Ankom altid uden lyd |
| `out_discord_url` / `out_discord_card` | – / til | Discord: Webhook-URL (hold den hemmelig) / Som et farvet kort i stedet for almindelig tekst |
| `out_telegram_token` / `out_telegram_chat` / `out_telegram_topic` | – / – / 0 | Telegram: Din bots token / Chattens nummer eller @channel / Emne i en gruppe (nummer, 0 = intet) |
| `out_home_way` | `panel` | Home Assistant: Ankommer som: `panel` = Bemærkning i Home Assistant, `notify` = Besked til en enhed (notify), `event` = Begivenhed til automatiseringer, `webhook` = Webhook (uden token) |
| `out_home_url` / `out_home_token` / `out_home_service` / `out_home_hook` | – | Home Assistants adresse / Langlivet adgangstoken / Tjeneste, f.eks. mobile_app_my_phone / Webhookens ID (hold det hemmeligt) |
| `out_web_url` / `out_web_token` | – | Din egen adresse (webhook): Adresse (https://…) / Adgangstoken (valgfrit, sendes som Bearer) |
| `out_web_form` | `json` | Format: `json` = JSON med alle detaljer, `slack` = Slack (også Mattermost, Rocket.Chat), `text` = Almindelig tekst |
| `out_home_alive` / `out_web_alive` | 0 | Livstegn hver (minutter, 0 = intet) |
| `out_quiet` / `out_quiet_from` / `out_quiet_to` | fra / 22 / 8 | Stilletid: kommer uden lyd / Stille fra (time) / Stille til (time) |
| `out_collect_minutes` / `out_pc_name` / `out_day_max` | 5 / fra / 200 | Saml færdige spil i (minutter, 0 = meld med det samme) / Nævn denne pc's navn / Beskeder pr. dag, højst |
| `phone_login` (2.0.3) | til | Steam-login med telefonen: Tillad login med telefonen |
| `phone_login_keep` | til | Gem dette login krypteret, og forny det af sig selv |
| `phone_login_notify` | til | Giv telefonen besked, når der skal logges på |
| `phone_login_screen` | til | Vis QR-koden på pc'ens skærm |
| `phone_login_warn` | til | Advar tidligt, når loginet ikke længere kan forny sig selv |
| `phone_login_minutes` | 5 | Vent på godkendelsen (minutter) (1–30) |
| `phone_login_name` | – | Navn, Steam viser for denne pc (tomt = automatisk) |
| `morning_enabled` (1.9.6) | til | Godmorgenrapport: Send rapporten |
| `morning_hour` / `morning_minute` | 8 / 0 | Time (0–23) / Minut (0–59) |
| `morning_days` | [0,1,2,3,4,5,6] | På disse dage |
| `morning_late_hours` | 6 | Pc'en var slukket: send den alligevel op til så mange timer senere (0 = kun til tiden) |
| `morning_parts` | `hours, games, free, ach, errors, now, total, joke` | Hvad der er i den: `hours` = Timer spillet, `games` = Spil med flest timer, `free` = Nye gratis spil, `ach` = Nye præstationer, `errors` = Fejl, `now` = Hvad der kører lige nu, `total` = Samlet spilletid, `joke` = En afsluttende bemærkning |
| `morning_top` | 3 | Navne pr. linje, højst |
| `morning_skip_empty` | fra | Send intet, når intet er sket |
| `morning_phone` / `morning_desktop` | til / fra | Besked på telefonen / Besked på denne pc |
| `morning_push_names` | fra | Send også spilnavne gennem den fremmede push-server (ntfy) |

## AI-assistenter (MCP)
| Nøgle | Standard | Betydning |
|---|---|---|
| `ai_enabled` | fra | AI-assistenter til/fra |
| `ai_control` | fra | tillad styring (fra = kun læsning) |
| `ai_port` | 8766 | port (kun 127.0.0.1) |
| `ai_key` | – | endepunktets nøgle |
| `ai_blocked_tools` | `[]` | Hvad en AI må bruge: Fjern hakket ved noget, så ser ingen AI-app det længere. Alt med hak = anbefales. |
| `ai_max_page` | 200 | Flest poster pr. svar (10–1000) |
| `ai_lock_tries` | 10 | Forkerte nøgler, før der spærres (3–100) |
| `ai_lock_seconds` | 60 | Spærretid i sekunder (10–3600) |
| `ai_plugin_link` | fra | Lad udvidelsen/pluginet til Claude selv finde adresse og nøgle (en fil kun til din brugerkonto) |

## Browserudvidelse (2.7.8)

Viser på Steams sider i din browser, hvor langt et spil er her: timer, mål, præstationer, kører eller ej. Et klik starter eller stopper det.

| Nøgle | Standard | Betydning |
|---|---|---|
| `browser_enabled` | fra | Luk browserudvidelsen ind |
| `browser_control` | til | Udvidelsen må starte og stoppe spil. Fra: Den kigger kun. Den kan aldrig låse præstationer op, og spil, du har udeladt, forbliver udeladt. |
| `browser_port` | 8767 | port (kun 127.0.0.1) |
| `browser_key` | – | endepunktets nøgle |
| `browser_lock_tries` | 10 | Forkerte nøgler, før der spærres (3–100) |
| `browser_lock_seconds` | 60 | Spærretid i sekunder (10–3600) |

## Kommandolinje og servertilstand (1.5.5)
| Nøgle | Standard | Betydning |
|---|---|---|
| `cli_enabled` | til | Dette vindue svarer kommandolinjen (anbefales) |
| `cli_achievements` | til | Kommandoer må begynde at låse præstationer op (hver gang kun med --yes) |
| `server_start` | `playtime` | Servertilstand starter `playtime` / `achievements` / `both` / `resume` / `none` |
| `server_wait_minutes` | 10 | Minutter at vente på Steam og dets login ved starten (0 = for altid) |
| `server_check_seconds` | 60 | Sekunder mellem to kig efter, om Steam stadig er der (0 = aldrig) |
| `server_status_minutes` | 30 | Minutter mellem to statuslinjer i loggen (0 = aldrig) |
| `server_exit_when_done` | fra | Afslut servertilstanden, når der ikke er mere at gøre |
| `server_remote` | til | Servertilstand betjener også telefonfjernbetjeningen (når den er slået til) |
| `server_ai` | til | Servertilstand betjener også AI-assistenter (når de er slået til) |

## Cacher
**Alt under Indstillinger → »Cache og Steam-katalog«:** Valgmulighederne for lager, historik, markedspriser, spilbundter, ProtonDB, gennemspilningstid, præstationsprocenter, familie, ranglister, ping og billeder var spredt over andre sider og vinduer. De er flyttet hertil, sorteret efter emne; alle dine værdier er, som de var. (2.4.3)

| Nøgle | Standard | Betydning |
|---|---|---|
| `cache_storage` | `file` | `file` = `steam_cache.db`, `memory` = kun i hukommelsen, bygges op igen efter hver start (1.3.1) |
| `catalog_memory` | `auto` | hvor meget af Steam-kataloget der ligger i RAM: `full` = alt, `part` = kun den aktive del, `auto` = afhænger af den indbyggede RAM (2.0.2) |
| `catalog_memory_auto_gb` | `24` | `auto`: alt i RAM fra så mange GB (2–1024) |
| `catalog_memory_entries` | `5000` | `part`: apps, hvis fulde data bliver i RAM (500–400000) |
| `cache_refresh` | `{}` | opdateringsregel pr. cache: `auto`, `never` eller hver N `minutes`/`hours`/`days`, når den er komplet; mindst 60 min (katalog, profilkontrol, Gratispakker) eller 15 min (1.3.1) |
| `catalog_prices` | `false` | gem den aktuelle og historisk laveste pris for hver betalt app i kataloget, højst én gang om dagen (1.3.1) |
| `profile_scan_scope` | `catalog` | hvilke spil kontrollen af Steam-profilen omfatter: `library` = kun dit bibliotek, `catalog` = dit bibliotek, så resten af Steam-kataloget (anbefales); dens svar er friske i mindst 7 dage, uanset hvad `cache_refresh` siger (1.4.6) |
| `profile_page_delay` | `2.0` | sekunder mellem to butikssider ved kontrollen af Steam-profilen, 1–60 (1.4.6) |

## Idle-tidsplaner
| Nøgle | Standard | Betydning |
|---|---|---|
| `schedule_enabled` | `false` | tidsplaner til/fra (1.3.8) |
| `schedule_rules` | `[]` | op til 50 regler: `name`, `enabled`, `action` (`allow`/`block`), `days` (0 = mandag), `start`/`end` (`HH:MM`, slut før start = hen over midnat, ens = hele dagen), `modes` (`playtime`, `achievements`, `cards`, `free`), `date_from`/`date_until` (`YYYY-MM-DD[ HH:MM]`), `max_parallel` (0 = uændret) |
| `schedule_modes` | `{}` | pr. funktion: `outside` (`pause`, `stop`, `ignore`) og `auto_start` |
| `schedule_log` | `true` | skriv hvert skift i loggen |
| `schedule_apply_parallel` | `true` | regler må sænke antallet af spil på samme tid |

## Log
| Nøgle | Standard | Betydning |
|---|---|---|
| `debug_log_level` | `important` | `off` / `important` / `all` |
| `log_rotate_mb` | 10 | del loggen ved denne størrelse, 0 = aldrig |
| `log_keep_files` | 3 | gamle dele, der beholdes, 0 = alle |

## Statistik- og præstationseditor (1.3.7)
| Nøgle | Standard | Betydning |
|---|---|---|
| `stats_editor_enabled` | `true` | tilbyd statistikeditoren (højreklik → *Rediger statistik*) |
| `stats_confirm` | `always` | spørg før der gemmes: `always` / `warnings` / `never` |
| `stats_respect_limits` | `true` | overhold spillets min./maks. |
| `stats_respect_increment_only` | `true` | overhold »må kun stige« (`false` = kun advarsel) |
| `stats_respect_max_change` | `true` | advar om større spring, end spillet tillader pr. lagring |
| `stats_edit_protected` | `false` | ændr beskyttede statistikker alligevel |
| `stats_show_protected` / `stats_show_avgrate` | `true` / `true` | vis beskyttede statistikker / gennemsnit |
| `stats_warn_percent` / `stats_warn_absolute` | 1000 / 1000000 | advar fra en ændring på så mange procent / så meget, 0 = aldrig |
| `stats_backup` / `stats_backup_keep` | `true` / 20 | sikkerhedskopiér før lagring / sikkerhedskopier, der beholdes pr. spil, 0 = alle |
| `stats_reset_enabled` / `stats_reset_achievements_too` | `false` / `false` | vis *Nulstil alt* / nulstil også præstationer |
| `stats_save_wait_seconds` | 5 | sekunder at vente, til Steam har gemt |
| `stats_float_decimals` | 2 | viste decimaler |
| `achv_confirm` / `achv_fetch_percent` | `true` / `true` | spørg før oplåsning/låsning / indlæs procenter på verdensplan |
| `achv_default_filter` | `all` | filter ved åbning: `all` / `unlocked` / `locked` / `reachable` / `closed` |
| `achv_allow_protected` | `false` | ændr beskyttede præstationer alligevel |
| `achv_allow_closed` | `false` | Prøv også præstationer fra manglende DLC'er og arkiverede (2.5.9) |
