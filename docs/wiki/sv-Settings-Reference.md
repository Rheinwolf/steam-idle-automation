# Inställningsreferens

Alla inställningar sparas i `config.json` i datamappen. Namnet i `code` är nyckeln i filen.

På en bred skärm visar inställningssidan sina grupper i upp till tre kolumner: Python från omkring 2100 px fönsterbredd (två från 1300 px). Smalare fönster behåller en kolumn.

## Allmänt
| Nyckel | Standard | Betydelse |
|---|---|---|
| `api_key` | tomt | Steam Web API-nyckel (valfri, 32 tecken) |
| `steam_id` | auto | ditt 17-siffriga SteamID64 |
| `language` | auto | programmets språk: tomt = systemets språk (annars engelska), eller ett av `en` `de` `fr` `es` `it` `pt-BR` `nl` `pl` `ru` `uk` `tr` `ja` `zh-CN` `zh-TW` `ko` `ar` `hi` `id` `vi` `th` `bn` `ur` `es-419` `pt-PT` `ms` `cs` `hu` `ro` `sv` `el` `bg` `da` `fi` `nb` `hr` `sk` `lt` `sl` `lv` `et` `ga`; gäller efter en omstart (1.4.0) |
| `language_autofetch` | på | Hämta saknade språk automatiskt. Det valda språket, ett som är föråldrat efter en uppdatering och språket på en telefon som frågar. Utan detta bara när du säger till. (3.6.0) |
| `setup_show` | `first` | Visa installationsguiden: `first` (Bara första gången), `always` (Vid varje start), `never` (Aldrig). Den går igenom de viktigaste inställningarna steg för steg. Efter en start tillsammans med datorn eller en uppdatering öppnas den aldrig av sig själv. (2.9.1) |
| `steam_path` | auto | Steam-mapp |
| `steam_library` | `steamclient` | `steamclient` = Steams egen `steamclient64.dll` (rekommenderas); `game` = felsökning: ett spels `steam_api64.dll`, annars Steams egen. Det gamla `auto` blir `steamclient` |
| `check_updates` | på | `update_mode` = `off`: Leta fortfarande efter nya versioner och säg bara till |
| `update_mode` | `load` | Automatiska uppdateringar: `off` = Av, `load` = Hämta bara, och säg till när uppdateringen är klar (rekommenderas), `auto` = Installera av sig självt, spel som körs fortsätter (1.7.7) |
| `update_check_start` / `update_check_plan` | true / `every` | Leta efter uppdateringar när programmet startar / Leta efter uppdateringar medan det körs: `every` = Om och om igen efter ett tag (rekommenderas), `push` = Så snart en version kommer ut (push) (1.7.7, 1.8.5) |
| `update_check_every` / `update_check_unit` | 6 / `hours` | Titta var (1–999) / Enhet: `minutes` = minuter, `hours` = timmar, `days` = dagar, `weeks` = veckor, `months` = månader (30 dagar) (1.7.7) |
| `update_push_rest_hours` / `update_push_spread_seconds` | 24 / 30 | Push: titta för säkerhets skull ändå med mellanrum på (timmar) / Push: vänta efter meddelandet en slumpvis tid på upp till (sekunder) (1.8.5) |
| `update_install_when` / `update_quiet_minutes` | `unused` / 5 | Bra tillfälle: `unused` = När jag inte har använt det här programmet på ett tag (rekommenderas), `away` = När ingen är vid datorn (ingen mus, inget tangentbord), `no_games` = När inget spel körs här, `start` = Bara direkt efter att programmet har startats, `now` = Genast, så snart den är hämtad / Vänta så här länge utan användning (minuter) (1.7.7) |
| `update_hours_on` / `update_hours_from` / `update_hours_to` | false / 2 / 7 | Installera bara vissa tider på dygnet / Från (klockan, 0 till 23) / Till (klockan, 0 till 23) (1.7.7) |
| `update_countdown_seconds` / `update_later_hours` / `update_tell_after` | 30 / 4 / true | Meddela det så här långt i förväg (sekunder, 0 = inte alls) / ”Senare” betyder: fråga igen efter (timmar) / Säg till efteråt vad som installerades (1.7.7) |
| `qt_update_note` | `system` | Visa uppdateringsmeddelanden: `system` = Som en Windows-avisering, `window` = I programfönstret, `both` = Båda. Om Windows behåller aviseringen för sig själv (avstängt, fokussession) visas den i fönstret. (2.3.5) |
| `qt_title_update` / `qt_title_log` | true / true | Uppdateringsknapp i titelraden / Knapp för ändringsloggen i titelraden (2.3.5) |
| `qt_title_click` | `now` | Ett klick på ”Uppdatera till v…”: `now` = Uppdaterar direkt, `window` = Visar först vad som är nytt (2.3.5) |
| `qt_update_card` | true | Litet kort medan fönstret är borta för en uppdatering. Talar om att en uppdatering pågår. Visas inte om fönstret var dolt eller minimerat. (2.3.5) |
| `update_min_age_hours` / `update_min_gap_hours` | 0 / 0 | Installera bara versioner som har varit ute i minst (timmar) / Lämna minst så här mycket tid mellan två automatiska uppdateringar (timmar) (1.7.7) |
| `update_unfinished` | `previous` | När den nyaste versionen fortfarande byggs: `previous` = Ta den nyaste färdiga versionen (rekommenderas), `wait` = Vänta på den nyaste versionen, `early` = Ta den så snart filen för den här datorn finns (1.7.1) |
| `update_pending_minutes` | 15 | Medan en version byggs, titta igen med mellanrum på (minuter) (1.7.1) |
| `update_log_language` / `update_log_others` / `update_log_tests` | "" / false / false | Ändringsloggens språk ("" = Samma som programmet) / Ändringslogg: visa även telefonappen / Ändringslogg: visa även raderna om nya tester (1.7.1) |
| `update_back_updates` | "stay" | Automatiska uppdateringar efter en nedgradering: `stay` = Av, men säg fortfarande till om nya versioner / `quiet` = Av, och leta inte efter nya versioner / `keep` = Lämna dem som de är (kan genast dra upp programmet igen) (2.2.0) |
| `update_back_backup` / `update_back_keep` | true / 5 | Kopiera inställningar och listor före en nedgradering / Behåll så många av de här kopiorna, 1–50 (2.2.0) |
| `setup_live_update` / `setup_live_wait_minutes` | true / 10 | En Setup du själv startar får uppdatera programmet medan det körs: spelen fortsätter, programmet startar om av sig självt. Av: Setup frågar och stänger programmet först, som tidigare. Spelen stoppas då. / Vänta högst så länge på Setup (minuter), 1–60 (1.7.3) |
| `autostart` | av | starta med datorn (en post vid inloggningen per utgåva) |
| `autostart_resume` | på | fortsätt efter en omstart med de lägen som kördes |
| `autostart_minimized` | på | starta minimerat när det startar med datorn |
| `autostart_delay` | 60 | sekunder att vänta efter inloggningen innan det fortsätter (0–900); väntar också på Steam |
| `start_order` | `staged` | `staged` = fönster och översikt först, resten ett i taget, `together` = allt på en gång (2.0.4) |
| `start_wait_seconds` | `3` | `staged`: sekunder att vänta när översikten är klar (0–120) |
| `start_pause_seconds` | `2` | `staged`: sekunder mellan två delar (0–60) |
| `start_limit_seconds` | `90` | `staged`: fortsätt utan översikten efter så här många sekunder (10–600) |
| `start_pages` | `quiet` | Sidor bakom översikten: `quiet` = Bygg dem i en lugn stund efter starten (rekommenderas) · `needed` = Först när jag öppnar dem (sparar minne) · `together` = Alla innan fönstret visas (2.5.6) |
| `start_pages_seconds` | `1` | `quiet`: Så länge måste musen vila före nästa sida (sekunder) (0–30) (2.5.6) |
| `close_action` | fråga | vad fönstrets X gör: `ask`, `tray` (fortsätt köra bredvid klockan) eller `quit` |
| `minimize_to_tray` | av | även minimera-knappen döljer fönstret bredvid klockan |
| `tray_always` | på | Visa alltid ikonen bredvid klockan medan programmet körs (1.8.7) |
| `tray_keep_shown` | på | Håll ikonen påslagen i aktivitetsfältets inställningar (2.7.0) |
| `remember_window` | på | öppna igen på samma bildskärm, plats och i samma storlek, maximerat/helskärm som senast |
| `stop_all_buttons` | `both` | Knappar i fönstret (1.9.7): `both` = Båda (rekommenderas) / `stop` = Bara ”Stoppa allt” / `quit` = Bara ”Stoppa allt och avsluta” / `none` = Ingen (finns ändå i menyn bredvid klockan) |
| `stop_all_hold` | `manual` | Automatiska starter efteråt: `manual` = Vila tills jag startar något (rekommenderas) / `minutes` = Vila en bestämd tid / `none` = Tillåtna direkt (ett schema kan starta igen) |
| `stop_all_hold_minutes` | 60 | Minuters vila |
| `stop_all_parts` | `playtime, achievements, free, cards, tools, events, pictures, scans` | Vad ”Stoppa allt” stoppar: `playtime` = Speltid / `achievements` = Prestationer / `free` = Free Packages / `cards` = Samlarkort / `tools` = Marknad, nycklar och licensstädning / `events` = Evenemangshjälpare / `pictures` = Hämtning av butiksbilder / `scans` = Sökningar (katalog, gratislista, priser, önskelista) |
| `stop_all_ask` | `never` | Fråga före stopp: `never` = Aldrig, ett klick räcker (rekommenderas) / `running` = Bara medan något körs / `always` = Alltid |
| `stop_quit_ask` | `never` | Fråga före stopp och avslut: `never` = Aldrig, ett klick räcker (rekommenderas) / `running` = Bara medan något körs / `always` = Alltid |
| `stop_quit_wait_seconds` | 15 | Sekunder spelen får på sig att avslutas ordentligt |
| `stop_quit_resume` | på | Nästa automatiska start fortsätter det som kördes |
| `stop_quit_server` | på | Avsluta även ett serverläge som körs i bakgrunden |
| `ui_window` | `qt` | Python (1.5.8 till 2.2.7): vilket fönster som öppnades. Utan verkan sedan 2.2.8, det finns bara Qt-fönstret |
| `qt_design`, `qt_theme`, `qt_accent`, `qt_glow*` | `fluent`, `auto`, `#66c0f4`, `window` | Python (1.5.8): utseende, egna färger och ljuset som löper runt (plats, stil, färger, hastighet, bredd …) |
| `rgb_sync` (2.0.9) | av | Python: Synka datorns belysning med appen. Experimentellt: inte testat med riktiga RGB-enheter än. Vare sig det fungerar för dig eller inte, berätta gärna i ett GitHub-ärende. |
| `rgb_source` | `auto` | Anslutning: `auto` = Automatiskt: OpenRGB, annars Windows, `openrgb` = Bara OpenRGB, `windows` = Bara Windows Dynamic Lighting |
| `rgb_host` / `rgb_port` | `127.0.0.1` / 6742 | OpenRGB-serverns adress / OpenRGB-serverns port |
| `rgb_effect` | `app` | Effekt: `app` = Som i fönstret, `loop`, `comet`, `pulse`, `static` |
| `rgb_colors` | `app` | Färger: `app` = Som i fönstret, `design`, `accent`, `rainbow` |
| `rgb_spread` | `device` | Hur ljuset fördelas: `device` = Varje enhet visar ett helt varv, `chain` = Ett ljus löper genom alla enheter, `same` = Alla lampor i samma färg |
| `rgb_when` | `always` | När datorn lyser: `always` = Alltid, `window` = Bara medan det här fönstret ligger överst, `games` = Bara medan spel körs |
| `rgb_brightness` | 100 | Ljusstyrka (procent), 5–100 |
| `rgb_seconds` / `rgb_fps` | 0 / 30 | Sekunder per varv (0 = som i fönstret) / Bilder per sekund (30 rekommenderas) |
| `rgb_reverse` / `rgb_restore` | av / på | Löp åt andra hållet / Återställ den gamla belysningen efteråt |
| `rgb_skip` | [] | Enheter som deltar: ✗ |
| `qt_smooth_scroll`, `qt_scroll_*`, `qt_row_height`, `qt_font_scale` | true, `row`, 30, 100 | Python (1.5.8): mjuk rullning, stanna på hela rader, rader per hjulsteg, radhöjd, textstorlek |
| `qt_font` | `""` | Typsnitt – Typsnitt för texten (3.6.1) |
| `qt_font_title` | `""` | Typsnitt – Typsnitt för rubrikerna (3.6.1) |
| `qt_font_list` | `""` | Typsnitt – Typsnitt för listorna (3.6.1) |
| `qt_font_mono` | `""` | Typsnitt – Typsnitt för kod och löpande siffror (3.6.1) |
| `font_folders` | `[]` | Typsnitt – Egna mappar (3.6.1) |
| `font_web` | på | Typsnitt – Visa gratis typsnitt som kan hämtas (3.6.1) |
| `font_shuffle` | `false` | Typsnitt – Byt typsnitt slumpvis (3.6.6) |
| `font_shuffle_every` | `1` | Typsnitt – Byt med mellanrummet (3.6.6) |
| `font_shuffle_unit` | `"days"` | Typsnitt – Enhet (3.6.6) |
| `font_shuffle_from` | `"program"` | Typsnitt – Från vilka typsnitt (3.6.6) |
| `font_shuffle_parts` | `"one"` | Typsnitt – Vad som byts (3.6.6) |
| `font_shuffle_kinds` | `sans, serif, display, hand, mono, other` | Typsnitt – Vilka sorter (3.6.6) |
| `font_shuffle_start` | `false` | Typsnitt – Vid varje start av programmet också (3.6.6) |
| `font_shuffle_fair` | `true` | Typsnitt – Inget två gånger innan alla har haft sin tur (3.6.6) |
| `font_shuffle_tell` | `true` | Typsnitt – Säg kort vilket typsnitt det är nu (3.6.6) |
| `font_favourites` | `[]` | Typsnitt – Favoriter (3.6.6) |
| `font_sample` | `""` | Typsnitt – Din testtext (3.6.6) |
| `font_sample_size` | `22` | Typsnitt – Din provtext (px) (3.6.6) |
| `font_sample_list` | `false` | Typsnitt – I listan också (3.6.6) |
| `qt_list_zoom`, `qt_ui_zoom`, `qt_nav_open` | 115, 100, true | Python (1.7.9): zoom för listorna och för hela fönstret i procent, meny med dess namn |
| `qt_zoom_snap` | `true` | Zoomstegen fäster vid hela rader (rekommenderas) (3.0.5) |
| `qt_zoom_rows` | `1` | Rader fler eller färre per zoomsteg (1 rekommenderas), 1–5 (3.0.5) |
| `review_top` | 8 | Årsöversikt: Spel på tjänstelistan (3–12) (Python, 1.9.8) |
| `review_ach_runs` | på | Årsöversikt: Räkna körningar som bara låser upp prestationer (Python, 1.9.8) |
| `review_names` | på | Årsöversikt: Visa spelens namn (även i sparade bilder) (Python, 1.9.8) |
| `review_humor` | på | Årsöversikt: Arbetsintyg med glimten i ögat (Python, 1.9.8) |
| `review_animate` | på | Årsöversikt: Sidor och stämpel rör sig (Python, 1.9.8) |
| `review_remind` | på | Årsöversikt: Påminn om den runt nyår (Python, 1.9.8) |
| `review_steam` | på | Årsöversikt: Sida med siffrorna från Steam Replay. Frågar Steam om din Replay när du öppnar årsöversikten. Inget av det sparas. (2.6.8) |
| `review_steam_compare` | på | Årsöversikt: Visa appens egna siffror bredvid (2.6.8) |
| `review_steam_months` | på | Årsöversikt: Timmar per månad, räknade av Steam (2.6.8) |
| `review_steam_top` | 5 | Årsöversikt: Mest spelade spel, räknade av Steam (0–10) (2.6.8) |
| `review_steam_open` | `browser` | Årsöversikt: Öppna Steams egen sida: `browser` = i webbläsaren, `steam` = i Steam (2.6.8) |
| `qt_scroll_style` / `qt_row_cache` | `direct` / på | Python: Glidets känsla: `direct` = Startar direkt, slutar mjukt (rekommenderas), `soft` = Startar och slutar mjukt / Håll ritade rader redo (mjukare rullning, rekommenderas) (1.7.2) |
| `row_numbers` | på | Python: Numrera raderna i spellistorna (bara en hjälp vid rullning, sorterar inget) (1.7.6) |
| `test_appid` | 480 | spel för testknappen |
| `account_confirm` / `account_show_login` / `account_allow_unsaved` | på / av / av | Fråga före bytet / Visa inloggningsnamn / Tillåt även konton utan sparad inloggning (Steam frågar då efter lösenordet) |
| `account_after` | `none` (`same`, `last`) | Steam-konton – Efter bytet: `none` = Starta ingenting, `same` = Fortsätt med det som kördes innan, `last` = Starta det som senast kördes på det kontot |
| `account_parts` | `lists, free, targets, library` | Separat för varje konto: `lists` = Färdiga spel, `free` = Historik för Free Packages, `targets` = Inställningar för speltid och prestationer, `library` = Undantag och biblioteksfilter |
| `account_start_steam` / `account_silent` / `account_go_online` | på / på / på | Starta Steam igen efteråt / Starta Steam minimerat / Stäng av Steams offlineläge för kontot |
| `account_force_close` / `account_shutdown_seconds` / `account_login_seconds` / `account_backup_keep` | av / 60 / 120 / 10 | Tvinga Steam att avslutas om det inte stängs (molnsparningar kan bli ofullständiga) / Sekunder att vänta tills Steam har stängts / Sekunder att vänta på inloggningen / Säkerhetskopior att behålla (0 = alla) |
| `shots_show` | `all` | Skärmbilder: `all` = Alla bilder, `local` = Bara ej uppladdade, `uploaded` = Bara uppladdade, `unlisted` = Bara de som saknas i Steams lista |
| `shots_sort` | `newest` | Skärmbilder – Ordning: `newest` = Nyaste först, `oldest` = Äldsta först, `largest` = Störst först, `smallest` = Minsta först |
| `shots_double` / `workshop_double` | `open` / `web` | Dubbelklick: `open` = Öppna, `folder` = Öppna mapp, `steam` = Steams skärmbildshanterare / `web` = Workshop-sidan, `steam` = Öppna i Steam, `folder` = Öppna mapp |
| `shots_thumb_size` / `shots_autoscan` / `shots_all_accounts` | `160` / på / av | Förhandsvisningens bredd i pixlar / Läs när sidan öppnas / Visa alla Steam-konton på den här datorn |
| `shots_export_kind` / `shots_export_readable` / `shots_export_folders` | `zip` / på / på | Exportera: `zip` = En ZIP-fil, `folder` = En mapp / Namnge filerna efter spel och datum / En mapp per spel |
| `shots_add_date` / `shots_add_quality` / `shots_add_max_side` | `file` / `90` / `0` | Lägga till bilder: `file` = Använd filens datum, `now` = Använd dagens datum / JPG-kvalitet i procent / Längsta sidan i pixlar (0 = så stor som Steam tillåter) |
| `shots_backup_dir` / `shots_backup_keep` | "" / `20` | Mapp för säkerhetskopior / Säkerhetskopior att behålla (0 = alla) |
| `workshop_show` / `workshop_titles` | `all` / på | Workshop: `all` = Alla objekt, `outdated` = Bara med en väntande uppdatering, `problems` = Bara med problem, `orphan` = Bara spel som inte är installerade / Fråga Steam om namn och nyaste versioner |
| `event_mode` | `remind` (`off`, `auto`) | Steam-evenemang – Vad appen får göra: `off` = Ingenting, `remind` = Bara påminna mig (ändrar inget på Steam), `auto` = Gå igenom kön och ta gratisföremål av sig självt |
| `event_queue_type` | `new` (`soon`, `releases`) | Steam-evenemang – Vilken kö: `new` = Nytt för dig, `soon` = Kommer snart, `releases` = Alla nya släpp |
| `event_queue` / `event_queue_always` / `event_sticker` / `event_desktop` / `event_phone` | på / av / på / på / på | Steam-evenemang – Gå igenom Discovery-kön när rean ger något för det / Även utan rea (ger ingenting) / Ta dagens gratis klistermärke, om rean har ett / Meddelande på den här datorn / Meddelande på telefonen |
| `event_check_hours` / `event_start_hour` / `event_queues_max` / `event_item_seconds` / `event_days_before` / `event_last_days` | 6 / 0 / 3 / 5 / 1 / 2 | Steam-evenemang – Timmar mellan två kontroller [1–48] / Tidigast den här timmen på dygnet (0–23) [0–23] / Högst antal köer per dag [1–10] / Paus per spel i sekunder [1–60] / Meddela så här många dagar i förväg (0 = bara vid starten) [0–14] / Varna så här många dagar före slutet (0 = aldrig) [0–14] |
| `event_notify` | `sale, open, ending, awards, nextfest` | Steam-evenemang – Meddela mig om: `sale` = Början på en stor rea, `open` = Föremål kvar i dag, `ending` = Slutet på en rea med föremål kvar, `awards` = Steam Awards, `nextfest` = Next Fest med gratis demon, `fest` = Temafestivaler |
| `gw_on` / `gw_on_time` / `gw_upcoming` / `gw_desktop` / `gw_phone` | på / på / på / på / på | Gratisspel i andra butiker – Leta efter gratisspel i andra butiker / Titta igen strax efter att ett utannonserat spel börjar / Visa även kommande spel / Meddelande på den här datorn / Meddelande på telefonen |
| `gw_stores` | `epic, gog, prime` | Gratisspel i andra butiker – Butiker: `epic` = Epic Games, `gog` = GOG, `prime` = Prime Gaming |
| `gw_tell` | `new` | Gratisspel i andra butiker – Meddela mig om: `new` = nya gratisspel, `ending` = erbjudanden som slutar snart, `next` = kommande spel |
| `gw_hours` / `gw_end_hours` | 6 / 6 | Gratisspel i andra butiker – Titta med så här många timmars mellanrum [1–168] / ”Slutar snart” från (timmar före slutet) [1–72] |
| `gw_prime_days` | 34 | Gratisspel i andra butiker – Behåll Prime-spel i listan i (dagar) [7–120]. Amazon anger bara dagen då ett spel börjar, aldrig slutet. Efter så här många dagar lämnar spelet listan; det kan fortfarande finnas kvar. |
| `gw_extras` / `gw_hide_done` | av / av | Gratisspel i andra butiker – Visa även gratis tillägg (DLC) / Dölj spel jag redan har |
| `gw_country` | – | Gratisspel i andra butiker – Butikens land. Två bokstäver, avgör valutan (DE = euro). |
| `cal_on` / `cal_on_time` / `cal_desktop` / `cal_phone` | på / på / på / på | Släppkalender – Bevaka önskelistans släppdatum / Titta igen strax efter den planerade släpptiden / Meddelande på den här datorn / Meddelande på telefonen |
| `cal_tell` | `soon, out, moved, dated` | Släppkalender – Meddela mig om: `soon` = Släppet är nära, `out` = Är ute nu, `moved` = Datum flyttades, `dated` = Datum meddelades |
| `cal_days_before` / `cal_days_first` / `cal_from_hour` | 1 / 0 / 9 | Släppkalender – Påminn mig så här många dagar innan [1–60] / Extra påminnelse, dagar innan (0 = ingen) [0–180] / Påminnelser inte före (klockan) [0–23] |
| `cal_extras` / `cal_early` / `cal_rough` / `cal_undated` | på / på / på / på | Släppkalender – Även DLC, soundtrack och programvara / Även släpp i Early Access / Även spel med bara månad, kvartal eller år / Även spel helt utan datum |
| `cal_hours` / `cal_past_days` | 12 / 30 | Släppkalender – Titta med så här många timmars mellanrum [1–168] / Behåll släppta spel i listan i (dagar) [0–365] |
| `cal_view` | `month` | Släppkalender – Kalendern öppnas som: `month` = Månad, `list` = Lista |
| `cal_week` | `auto` | Släppkalender – Veckan börjar på: `auto` = Som i ditt system, `monday` = Måndag, `sunday` = Söndag |
| `gn_on` | på | Nyheter om dina spel – Samla nyheterna om mina spel (3.2.4) |
| `gn_games` | `all` | Nyheter om dina spel – Titta på: `all` = alla spel i biblioteket / `played` = spel jag har spelat / `recent` = spel från de senaste två veckorna (3.2.4) |
| `gn_notify` | `star` | Nyheter om dina spel – Meddela mig om nyheter för: `off` = inget spel / `star` = spel med stjärna / `recent` = spel från de senaste två veckorna och med stjärna / `played` = alla spel jag har spelat / `all` = alla spel (3.2.4) |
| `gn_tell` | `patch, news` | Nyheter om dina spel – Meddela mig om: `patch` = Uppdateringsinformation / `news` = Nyheter / `press` = Press (3.2.4) |
| `gn_hours_recent` | 6 | Nyheter om dina spel – Spel med stjärna och från de senaste två veckorna: timmar mellan frågorna [1–168] (3.2.4) |
| `gn_hours_played` | 24 | Nyheter om dina spel – Andra spel jag har spelat: timmar mellan frågorna [1–720] (3.2.4) |
| `gn_hours_rest` | 168 | Nyheter om dina spel – Resten: var (timmar) [6–2160] (3.2.4) |
| `gn_most_hour` | 240 | Nyheter om dina spel – Högst antal frågor till Steam per timme [10–1200] (3.2.4) |
| `gn_pause` | 2 | Nyheter om dina spel – Paus mellan två frågor (sekunder) [1–60] (3.2.4) |
| `gn_each` | 5 | Nyheter om dina spel – Nyaste inlägg per spel [1–20] (3.2.4) |
| `gn_keep_days` | 90 | Nyheter om dina spel – Inlägg försvinner ur listan efter (dagar) [7–730] (3.2.4) |
| `gn_bundle` | 60 | Nyheter om dina spel – Samla nyheter till ett meddelande (minuter, 0 = direkt) [0–1440] (3.2.4) |
| `gn_press` | av | Nyheter om dina spel – Även artiklar från pressen (3.2.4) |
| `gn_guess` | på | Nyheter om dina spel – Rubriker som ”Update 1.2” räknas som uppdateringsinformation, även utan Steams markering (3.2.4) |
| `gn_translate` | på | Nyheter om dina spel – Visa den översatta texten där det finns en (3.2.4) |
| `gn_open_reads` | på | Nyheter om dina spel – Att öppna ett inlägg markerar det som läst (3.2.4) |
| `gn_unread` | av | Nyheter om dina spel – Börja med bara olästa inlägg (3.2.4) |
| `gn_view` | `all` | Nyheter om dina spel – Visa först: `all` = Allt / `patch` = Uppdateringsinformation / `news` = Nyheter / `press` = Press (3.2.4) |
| `gn_desktop` | på | Nyheter om dina spel – Meddelande på den här datorn (3.2.4) |
| `gn_phone` | på | Nyheter om dina spel – Meddelande på telefonen (3.2.4) |
| `tripwire` / `tripwire_stall` / `tripwire_diff` | på / på / på | Snubbeltråd – Bevaka speltiden (rekommenderas) / Säg till när Steam inte lägger till någon speltid / Säg till när appen och Steam visar olika timmar |
| `tripwire_minutes` | 120 | Snubbeltråd – Minuter utan ny speltid före ett larm (30–1440, rekommenderat 120) |
| `tripwire_diff_hours` | 3 | Snubbeltråd – Tillåten skillnad i timmar (0,5–100, rekommenderat 3) |
| `tripwire_check_minutes` | 10 | Snubbeltråd – Fråga Steam med … minuters mellanrum (5–120, rekommenderat 10) |
| `tripwire_confirm` | 3 | Snubbeltråd – Kontroller i rad före ett larm (1–20, rekommenderat 3) |
| `tripwire_repeat_hours` | 24 | Snubbeltråd – Påminn mig om samma problem efter … timmar (0 = aldrig, rekommenderat 24) |
| `tripwire_learn` / `tripwire_recovered` / `tripwire_desktop` / `tripwire_phone` | på / på / på / på | Snubbeltråd – Lär hur sent Steam brukar rapportera och vänta längre vid behov (rekommenderas) / Säg även till när det är bra igen / Meddelande på den här datorn / Meddelande på telefonen |
| `tripwire_restart` | på | Snubbeltråd – Avsluta och starta om ett spel som Steam inte längre räknar (2.8.6) |
| `tripwire_catch_up` | på | Snubbeltråd – Kör ikapp tiden som saknas hos Steam (2.8.6) |
| `tripwire_tries` | 2 | Snubbeltråd – Försök per spel innan appen ger upp (2.8.6) |
| `tripwire_done_minutes` | 30 | Snubbeltråd – Färdiga spel: tillåten avvikelse i minuter (2.8.6) |
| `tripwire_ignore` | tomt | Snubbeltråd – Kontrollera aldrig de här spelen (AppID, åtskilda med komma) |
| `dice_state` | `any` | Vad ska jag spela i dag? – Vilka spel (2.8.0): `any` = alla, `new` = aldrig riktigt spelade, `started` = startat, `forgotten` = bortglömda |
| `dice_players` | `any` | Vad ska jag spela i dag? – Vem som spelar: `any` = spelar ingen roll, `solo` = ensam, `coop` = tillsammans (co-op), `couch` = i samma soffa, `multi` = flera spelare |
| `dice_installed` / `dice_genres` | `any` / `[]` | Vad ska jag spela i dag? – Installerade: `any`, `yes`, `no` / Genre |
| `dice_time` / `dice_time_from` / `dice_reviews` | 0 / 0 / 0 | Vad ska jag spela i dag? – Genomspelat på högst … timmar [0–500] / Genomspelat på minst … timmar [0–500] / Minst … % positiva recensioner [0–100]; 0 = spelar ingen roll |
| `dice_count` | 1 | Vad ska jag spela i dag? – Spel per kast [1–6] |
| `dice_weight` | `equal` | Vad ska jag spela i dag? – Kommer upp oftare: `equal` = alla lika, `new` = knappt spelade, `reviews` = bra recensioner, `short` = snabbt genomspelade, `forgotten` = länge orörda |
| `dice_new_hours` / `dice_rest_days` / `dice_repeat` | 1 / 180 / 20 | Vad ska jag spela i dag? – ”Aldrig riktigt spelat” upp till … timmar [0–100] / ”Bortglömt” efter … dagar utan att spelas [1–3650] / Upprepa inte de senaste … förslagen [0–500] |
| `dice_real` / `dice_free` / `dice_family` | på / på / på | Vad ska jag spela i dag? – Räkna bara riktigt spelande: dra bort tiden som den här appen idlat / Gratisspel också / Spel från Steam-familjen också |
| `dice_apps` / `dice_tools` / `dice_demos` / `dice_other` / `dice_unknown` / `dice_animate` | av / av / av / av / av / på | Vad ska jag spela i dag? – Program också / Verktyg också / Demon också / Soundtrack och annat extra också / Även spel vars uppgifter saknas / Låt tärningen rulla |
| `chase_pace` / `chase_pace_hours` | `nonstop` / 12 | Ikappräknare – Mina timmar per dag (3.0.8): `nonstop` = dygnet runt, `weeks` = som de senaste två veckorna, `own` = eget antal [1–24] |
| `chase_lead` | 1 | Ikappräknare – Så många timmar före räknas som omkörning |
| `chase_still` / `chase_same` / `chase_nonstop` | på / på / på | Ikappräknare – Visa de här fallen: Om det upphör / Om det fortsätter som förut / Om det körs dygnet runt |
| `chase_sort` | `hours` | Ikappräknare – Ordning: `hours` = flest timmar först, `soon` = snabbast passerad först |
| `chase_refresh_hours` | 12 | Ikappräknare – Läs offentliga profiler igen efter … timmar (0 = bara med knappen) |
| `chase_game` / `chase_rivals` | 0 / `{}` | Ikappräknare – Hitta ett spel (AppID) / Spelare |
| `dice_conds` / `dice_match` | `[]` / `all` | Vad ska jag spela i dag? – Egna villkor / Ett spel passar om det uppfyller: `all` = alla villkor, `any` = minst ett villkor |
| `dice_never` / `dice_last` | `[]` / `[]` | Vad ska jag spela i dag? – Aldrig föreslagna (AppID) / Upprepa inte de senaste … förslagen (AppID) |
| `awake_on` | på | Datorns sömn – Håll datorn vaken medan något körs (2.7.9) |
| `awake_parts` | `playtime, achievements, free, cards` | Datorns sömn – Håll vaken för: `playtime` = Speltid, `achievements` = Prestationer, `free` = Free Packages, `cards` = Kortinsamling |
| `awake_display` / `awake_paused` / `awake_standby` / `awake_battery` | av / på / av / av | Datorns sömn – Håll även skärmen på / Även när något bara väntar (eget spel, schema, internet, Steam) / Även när det bara väntar på nya spel / Även på batteri |
| `awake_battery_min` | 30 | Datorns sömn – På batteri bara ner till (procent) [5–100] |
| `inv_on` | av | Osynlig för vänner – Dölj mig för vänner medan spel idlas (3.2.9) |
| `inv_status` | `invisible` | Osynlig för vänner – Status under idlandet: `invisible` = Osynlig, chatten fortsätter fungera (rekommenderas) / `offline` = Offline, utan chatt (3.2.9) |
| `inv_after` | `before` | Osynlig för vänner – Status efteråt: `before` = Som tidigare (rekommenderas) / `online` = Online / `away` = Borta / `busy` = Upptagen / `nothing` = Förbli dold (3.2.9) |
| `inv_parts` | `playtime, achievements, cards` | Osynlig för vänner – Dölj mig under: `playtime` = Speltid / `achievements` = Prestationer / `cards` = Kortinsamling (3.2.9) |
| `inv_paused` | på | Osynlig för vänner – Förbli dold medan spelen är pausade (3.2.9) |
| `inv_own` | av | Osynlig för vänner – Visa mig medan jag själv spelar ett spel (3.2.9) |
| `inv_delay` | 60 | Osynlig för vänner – Kom tillbaka efter det sista spelet (sekunder) [0–3600] (3.2.9) |
| `inv_respect` | på | Osynlig för vänner – Låt min status vara om jag har ändrat den under tiden (3.2.9) |
| `inv_strict` | av | Osynlig för vänner – Starta spel först när jag är dold (3.2.9) |
| `inv_window` | av | Osynlig för vänner – Bara vissa tider (3.2.9) |
| `inv_from` | 8 | Osynlig för vänner – Från (klockan) [0–23] (3.2.9) |
| `inv_to` | 18 | Osynlig för vänner – Till (klockan) [0–23] (3.2.9) |
| `inv_tell` | `trouble` | Osynlig för vänner – Meddelande på dator och telefon: `trouble` = Bara om något går fel / `all` = Varje gång / `none` = Aldrig (3.2.9) |
| `after_action` | `none` | Datorns sömn – När allt är färdigt: `none` = Förbli på, `sleep` = Försättas i strömsparläge, `hibernate` = Försättas i viloläge, `shutdown` = Stängas av |
| `after_parts` | `playtime, achievements, free, cards` | Datorns sömn – Det här måste vara färdigt |
| `after_idle_minutes` / `after_countdown` / `after_snooze` | 10 / 120 / 30 | Datorns sömn – Ingen vid mus och tangentbord på (minuter, 0 = titta inte efter) [0–240] / Nedräkning för att avbryta det (sekunder) [30–3600] / ”Senare” väntar (minuter) [5–480] |
| `after_schedule` / `after_respect` / `after_repeat` | av / på / av | Datorns sömn – Slutet på ett schemas timmar räknas som färdigt / Vänta medan ett annat program håller datorn vaken (film, hämtning) / Varje gång (annars bara en gång, sedan förblir den på igen) |
| `after_window` / `after_from` / `after_to` | av / 22 / 7 | Datorns sömn – Bara vissa tider / Från (klockan) / Till (klockan) |
| `after_desktop` / `after_phone` | på / på | Datorns sömn – Meddelande på den här datorn / Meddelande på telefonen |
| `cost_on` | på | Elkostnad – Visa elkostnaden (3.0.9) |
| `cost_watts` | 60 | Elkostnad – Datorns förbrukning medan den idlar (watt) [1–3000] (3.0.9) |
| `cost_price` / `cost_currency` | 0.373 / `EUR` | Elkostnad – Pris per kWh [0–10000] / Valuta (3.0.9) |
| `cost_anyway` | `never` | Elkostnad – Skulle datorn vara på ändå?: `never` = Nej, den är bara på för att idla, `hours` = Ja, vissa tider, `always` = Ja, alltid (3.0.9) |
| `cost_from` / `cost_to` | 8 / 23 | Elkostnad – Ändå på från (klockan) / Ändå på till (klockan) (3.0.9) |
| `cost_days` | `0, 1, 2, 3, 4, 5, 6` | Elkostnad – De här dagarna: `0` = mån, `1` = tis, `2` = ons, `3` = tors, `4` = fre, `5` = lör, `6` = sön (3.0.9) |
| `cost_extra_watts` | 5 | Elkostnad – Idlandets extra förbrukning medan datorn ändå är på (watt) [0–1000] (3.0.9) |
| `cost_parts` | `playtime, achievements` | Elkostnad – Vad som räknas: `playtime` = Speltid, `achievements` = Prestationer (3.0.9) |
| `cost_main` | `month` | Elkostnad – Stort tal: `today` = I dag, `week` = Senaste 7 dagarna, `month` = Den här månaden, `year` = Det här året, `all` = Allt registrerat (3.0.9) |
| `cost_night` | av | Elkostnad – Ett andra pris vissa tider (nattaxa) (3.0.9) |
| `cost_night_price` / `cost_night_from` / `cost_night_to` | 0.3 / 22 / 6 | Elkostnad – Andra priset per kWh [0–10000] / Andra priset från (klockan) / Andra priset till (klockan) (3.0.9) |
| `net_watch` | på | Internetavbrott – Märk när internet är borta (rekommenderas) (2.5.1) |
| `net_check_minutes` | 1 | Internetavbrott – Kontrollera med … minuters mellanrum om internet finns (1–60, rekommenderat 1) (2.5.1) |
| `net_compare` | på | Internetavbrott – Jämför med Steam efteråt (rekommenderas) (2.5.1) |
| `net_compare_minutes` | 120 | Internetavbrott – Ge Steam så här många minuter att rapportera (30–720, rekommenderat 120) (2.5.1) |
| `net_catch_up` | på | Internetavbrott – Ta igen saknad speltid och saknade prestationer (rekommenderas) (2.5.1) |
| `net_min_minutes` | 2 | Internetavbrott – Rapportera avbrott först från så här många minuter (0–120, rekommenderat 2) (2.5.1) |
| `net_note_back` | på | Internetavbrott – Säg till när internet är tillbaka (rekommenderas) (2.5.1) |
| `net_note_result` | på | Internetavbrott – Säg till vad jämförelsen visade (rekommenderas) (2.5.1) |
| `net_board` | på | Internetavbrott – Visa resultatet en gång som en tavla i telefonappen (rekommenderas) (2.5.1) |
| `net_desktop` | på | Internetavbrott – Meddelande på den här datorn (2.5.1) |
| `net_phone` | på | Internetavbrott – Meddelande på telefonen (2.5.1) |
| `net_keep` | på | Internetavbrott – Spara historik över internetavbrotten. Varje avbrott skrivs till den här datorns cachedatabas med start, slut och längd och med vad jämförelsen med Steam visade. Dator och telefon visar det under ”Internet och IP-adresser”. (2.8.5) |
| `net_keep_days` | 365 | Internetavbrott – Behåll avbrott i (dagar). 0 = för alltid. Högst de 5 000 nyaste avbrotten behålls. (2.8.5) |
| `net_keep_short` | på | Internetavbrott – Anteckna även korta avbrott utan meddelande (2.8.5) |
| `net_public_ip` | på | Internetavbrott – Slå upp adressen på internet. Frågar Cloudflare från vilken adress den här datorn kommer, och bara medan någon tittar på översikten på datorn eller telefonen. Inget annat skickas. (2.8.5) |

## Bibliotek
| Nyckel | Standard | Betydelse |
|---|---|---|
| `include_games` / `include_free` / `include_apps` / `include_tools` / `include_extra` | på | vad som räknas som bibliotek |
| `include_demos` | av | Demon. Av: Ingen demo får speltid, hur den än skulle startas. Det är Steam självt som säger vad som är en demo, inte namnet. (4.0.6) |
| `include_unclear` | av | Titlar som Steam inte klassar. Steam säger inte om det här är demon. Så länge detta är av får de ingen speltid. (4.0.6) |
| `extra_appids` | tomt | AppID tillagda för hand |
| `excluded` | spel med anti-cheat | startas aldrig |
| `hidden_games` | `[]` | Dolda spel (AppID) (3.2.2) |
| `hide_places` | `library, tools, files, phone` | Dölj i: `library` = Speltid och prestationer, `tools` = Statistik, rapporter och verktyg, `files` = Sparfiler, skärmbilder och Workshop, `phone` = Telefonappar, röst och AI (3.2.2) |
| `hide_running` | av | Visa ett dolt spel medan det körs (3.2.2) |
| `hide_alone` | av | Idla inte dolda spel och lås inte upp deras prestationer (3.2.2) |
| `hide_sums` | på | Räkna med dolda spel i totaler och framsteg (3.2.2) |
| `hide_note` | på | Visa under listan hur många spel som är dolda (3.2.2) |
| `auto_refresh_minutes` | 3 | läs in biblioteket igen under körning, 0 = av |
| `watch_for_new_games` | på | vänteläge i stället för att sluta |
| `pic_library` / `pic_steam_lookup` / `pic_sgdb` | på / på / på | Spelbilder – Visa bilder i bibliotekslistan / Slå upp bilden till nyare spel hos Steam / Fyll luckorna från SteamGridDB (1.6.8) |
| `sgdb_key` | tomt | SteamGridDB-nyckel. Gratis: logga in där med Steam och kopiera nyckeln från API-sidan. Den sparas krypterad. |
| `pic_sgdb_style` | `any` | Stil på bilderna från SteamGridDB: `any` = Bäst betyg, valfri stil, `alternate` = Annan grafik, `blurred` = Suddig bakgrund, `white_logo` = Vit logotyp, `material` = Platt och enkelt, `no_logo` = Utan logotyp |
| `pic_sgdb_humor` / `pic_sgdb_nsfw` | av / av | Tillåt skämtbilder / Tillåt bilder märkta som vuxeninnehåll |
| `pic_retry_days` | 14 | Sök igen efter saknade bilder efter (dagar), 1–365 |
| `qt_pic_preload` / `qt_pic_prefetch` / `qt_pic_memory_mb` | på / på / 256 | Python: Läs in alla sparade bilder i minnet efter starten (rekommenderas) / Hämta i lugn och ro hela bibliotekets saknade bilder från Steam (rekommenderas) / Minne för bilder (MB, 256 rekommenderas), 8–8192 (1.7.2, 1.7.4) |
| `pic_store_lists` | på | Visa bilder även i butikssökningen och Free Packages (1.7.4) |
| `spic_on` / `spic_paused` | av / av | Bilder för hela Steam-butiken / Pausat av dig (1.7.4) |
| `spic_scope` | `store` | Vilka bilder: `store` = Hela butiken (bibliotek och önskelista först), `library` = Bara mitt bibliotek, `wishlist` = Bara min önskelista (1.7.4) |
| `spic_size` | `normal` | Bildstorlek: `small` = Liten, 231 x 87 (ungefär 12 KB styck), `normal` = Normal, 460 x 215 (ungefär 42 KB styck, rekommenderas), `large` = Stor, 920 x 430 (ungefär 95 KB styck) (1.7.4) |
| `spic_games` / `spic_dlc` / `spic_demos` / `spic_software` / `spic_other` / `spic_soon` | på / på / på / på / på / på | Bilder på spel / Bilder på DLC / Bilder på demon / Bilder på programvara / Allt annat (soundtrack, videor, moddar, hårdvara) / Även det som inte är släppt än (1.7.4) |
| `spic_min_reviews` | 0 | Bara spel med minst så här många recensioner (0 = alla) (1.7.4) |
| `spic_folder` | "" | Var de här bilderna ligger (1.7.4) |
| `spic_cap_gb` / `spic_min_free_gb` | 0 / 5 | Högst så mycket plats för de här bilderna (GB, 0 = ingen gräns) / Lämna alltid så här mycket ledigt på enheten (GB) (1.7.4) |
| `spic_parallel` / `spic_per_second` / `spic_mbit` | 6 / 20 / 0 | Bilder samtidigt (6 rekommenderas) / Högst så många bilder per sekund (20 rekommenderas, skonar Steams servrar) / Hastighetsgräns (Mbit/s, 0 = ingen) (1.7.4) |
| `spic_when` | `always` | När det hämtas: `always` = Alltid, i bakgrunden (rekommenderas), `idle` = Bara när appen inte gör något annat, `window` = Bara vissa tider (1.7.4) |
| `spic_from_hour` / `spic_to_hour` | 22 / 7 | Från (timme, 0–23) / Till (timme, 0–23) (1.7.4) |
| `spic_pause_playing` / `spic_refresh_days` | på / 90 | Pausa medan jag spelar (rekommenderas) / Leta efter ändrade bilder efter (dagar, 0 = aldrig) (1.7.4) |
| `family_enabled` / `include_family` / `family_show_all` / `family_owner_column` / `family_playtime` | på / på / på / på / på | Steam-familj (lånade spel) (1.6.9) – Läs in Steam-familjen / Familj (lånat) / Lista även spel som går att låna men som jag aldrig spelat / Visa kolumnen ”Ägare” i biblioteket / Läs vem som spelade vilket spel och när |
| `family_idle` / `family_achievements` | av / av | Idla lånade spel (speltid) / Lås upp prestationer i lånade spel |
| `family_quiet_days` | 14 | Låt ett spel vara om andra spelat det de senaste … dagarna (0 = av) [0–365] |
| `family_min_copies` | 1 | Bara spel som familjen äger minst … gånger [1–6] |
| `family_max_parallel` | 0 | Lånade spel samtidigt (0 = ingen extra gräns) [0–32] |
| `family_guard_own_days` | 0 | Låt även mina egna delade spel vara om andra spelat dem de senaste … dagarna (0 = av) [0–365] |
| `family_skip_members` | tomt | Idla aldrig spel från de här personerna (Namn eller SteamID64, åtskilda med komma) |
| `family_refresh_hours` | 24 | Fråga Steam igen efter … timmar [1–720] |

## Speltid
| Nyckel | Standard | Betydelse |
|---|---|---|
| `skip_above_hours` | 100 | målspeltid, 0 = inget mål |
| `hours_per_game` | 12 | övre gräns per körning, 0 = ingen |
| `max_parallel` | 30 | spel samtidigt (1–32) |
| `slot_share` | av | Använd lediga prestationsplatser för speltid |
| `slot_share_total` | 32 | Platser för båda lägena tillsammans (1–32) |
| `slot_share_pick` | `most_left` | Vilket spel som gör plats: `most_left` = Längst från sitt mål / `least_left` = Närmast sitt mål / `newest` = Startat sist / `longest_run` = Har kört längst |
| `slot_share_same_game` | på | Om spelet som väntar själv idlar använder det sin egen plats |
| `playlist_active` | `""` | Vad som körs (2.0.8): `""` = Hela biblioteket / `@paid` = Bara köpta spel / `@free` = Bara gratisspel / `@free_first` = Gratisspel först, sedan köpta spel / `@paid_first` = Köpta spel först, sedan gratisspel / `@touch` = Spela varje spel några minuter (3.0.3) / `id` = Spellistor |
| `playlists` | `[]` | Spellistor: `name`, `games` (≤ 32), `goal` = `endless` (tills du stoppar det) / `total` (tills varje spel har X h) / `each` (X h per spel, sedan stopp) / `app` (mål från inställningarna), `hours`, `parallel` (Spel samtidigt (0 = automatiskt)), `order` = `list` (som i den här listan) / `app` (som valt ovanför biblioteket), `excluded` (Kör även spel från undantagslistan) |
| `playlist_paid` | `goal: app` | Bara köpta spel: `goal`, `hours`, `parallel`, `unsold` (Även spel som Steam inte längre säljer (okänt pris)) |
| `playlist_split` | `goal: app` | Gratisspel först, sedan köpta spel / Köpta spel först, sedan gratisspel / Bara gratisspel: `goal`, `hours`, `parallel`, `fill` (Låt den nedre tabellen använda platser som den övre lämnar tomma), `unknown` (Spel utan pris), `family` (Spel lånade från familjen) = `free` / `paid` / `skip` (3.0.3) |
| `touch_minutes` | `5` | Spela varje spel några minuter: Minuter per spel, 1–600 (3.0.3) |
| `touch_games` | `all` | Vilka spel: `all` = Alla spel tillsammans / `free_first` / `paid_first` / `free` / `paid` (3.0.3) |
| `touch_extra_minutes` | `1` | Extra minuter, 0–30. Steam räknar hela minuter och lite sent. Med en liten reserv nås målet säkert. (3.0.3) |
| `touch_parallel` | `0` | Spela varje spel några minuter: Spel samtidigt (0 = automatiskt), 0–32 (3.0.3) |
| `run_save_restart` | `all` | När du sparar medan spel körs,: `all` = Stoppa alla spel, starta sedan igen / `needed` = Starta bara om spel vars tid ändras. För inställningarna med en Spara-knapp. Tiden spelen kördes räknas i båda fallen. (3.1.6) |
| `plan_active` | `""` | Vilken plan som körs: `id` (3.1.7) |
| `plans` | `[]` | En plan består av block som körs efter varandra. Varje block säger vilka spel, hur länge och i vilken ordning. `name`, `blocks`: `games` = `all` / `paid` / `free` / `list:id`; `goal` = `hours` / `random` / `each` / `price` / `combo` / `beat` / `touch` / `list` / `endless`; `hours`, `cap`, `low`, `high`, `share`, `minutes`, `parallel`, `order`, `wait`, `remember` (3.1.7) |
| `list_start_tab` | `all` | En vys första lista: `all` = Alla / `open` = Öppna / `done` = Klara / `skipped` = Överhoppade (3.0.3) |
| `list_start_when` | `switch` | När den väljs: `switch` = Varje gång du byter till en vy / `start` = Bara vid programstart, sedan minns varje vy sin lista (3.0.3) |
| `list_start_playtime` | `""` | En vys första lista – Speltid: `""` = Samma som för alla vyer (3.0.3) |
| `list_start_achievements` | `""` | En vys första lista – Prestationer: `""` = Samma som för alla vyer / `checked` = Kontrollerade (3.0.3) |
| `list_start_free` | `""` | En vys första lista – Free Packages: `""` = Samma som för alla vyer (3.0.3) |
| `slot_share_resume` | `first` | Pausade spel fortsätter: `first` = först, före alla andra / `queue` = i den vanliga ordningen |
| `slot_share_batch` | 1 | Gör plats när så här många spel väntar |
| `slot_share_wait_minutes` | 60 | … eller efter så här många minuters väntan (0 = aldrig) |
| `slot_share_keep_minutes` | 5 | Pausa inte spel som blir klara inom (minuter) |
| `slot_share_min_run_minutes` | 0 | Låt varje spel köra minst (minuter) |
| `slot_share_return_seconds` | 30 | Lämna tillbaka platsen efter (sekunder) |
| `slot_share_slow_minutes` | 30 | Upplåsning räknas som långsam från (minuter per spel) |
| `slot_share_slow_max` | 0 | Långsamma upplåsningar samtidigt (0 = ingen extra gräns) |
| `playtime_order` | `least_left` | ordning |
| `target_mode` | `hours` | `hours`, `price`, `combo`, `beat` |
| `price_source` / `price_goal` / `price_max_hours` / `price_country` / `itad_key` | `regular` / 0.00 / 0 / `DE` / tomt | mål för pris per timme |
| `paid_on` | av | Betalda priser – Läs köphistoriken av sig självt (3.3.0) |
| `paid_days` | 1 | Betalda priser – Läs igen efter dagar [1–30] (3.3.0) |
| `paid_else` | `regular` | Betalda priser – Spel utan känt köp: `regular` = Använd det vanliga Steam-priset / `current` = Använd dagens Steam-pris / `none` = Utelämna dem (3.3.0) |
| `paid_split` | `price` | Betalda priser – Flera spel i ett köp: `price` = Dela efter de vanliga priserna / `even` = Dela lika (3.3.0) |
| `paid_dlc` | av | Betalda priser – Lägg DLC och soundtrack till priset för deras spel (3.3.0) |
| `paid_gifts` | på | Betalda priser – Räkna gåvor till andra som utgift (3.3.0) |
| `paid_ingame` | på | Betalda priser – Räkna köp inuti spel som utgift (3.3.0) |
| `paid_guard` | på | Betalda priser – Återbetalningsskyddet räknar från den verkliga köpdagen (3.3.0) |
| `paid_tell` | `deadline, cheaper` | Betalda priser – Meddela mig om: `deadline` = Återbetalningstiden går snart ut / `cheaper` = Ett spel som jag fortfarande kan återlämna blev billigare (3.3.0) |
| `paid_tell_days` | 2 | Betalda priser – Säg till dagar före sista dagen [1–13] (3.3.0) |
| `paid_cheaper` | 20 | Betalda priser – Säg till från så här många procent billigare [1–90] (3.3.0) |
| `paid_desktop` | på | Betalda priser – Meddelande på den här datorn (3.3.0) |
| `paid_phone` | på | Betalda priser – Meddelande på telefonen (3.3.0) |
| `beat_kind` / `beat_next_best` / `beat_factor` / `beat_extra_hours` / `beat_min_hours` / `beat_max_hours` / `beat_min_reports` / `beat_missing` | `main` / `true` / 100 / 0 / 0 / 0 / 1 / `skip` | genomspelningstiden som mål (1.6.4) |
| `igdb_client_id` / `igdb_client_secret` / `beat_column` / `beat_cache_days` | – / – / `true` / 30 | IGDB-åtkomst, kolumn i biblioteket, dagar tills IGDB frågas igen (1.6.4) |
| `refund_guard` / `refund_guard_days` / `refund_guard_hours` | på / 14 / 2.0 | återbetalningsskydd |
| `licence_check` / `licence_retry_days` | på / 7 | Utelämna spel utan licens / Fråga Steam igen efter (dagar) [1–365] (1.7.5) |
| `dlc_check` | på | Utelämna prestationer från DLC som inte finns på kontot (2.4.5) |
| `dlc_archived` | på | Utelämna även arkiverade prestationer (2.4.5) |
| `dlc_button` | på | Visa ”DLC som saknas” ovanför listan (2.4.5) |
| `dlc_prices` | på | Slå upp vad de DLC som saknas kostar (2.4.5) |
| `dlc_retry_days` | 7 | Kontrollera sådana spel igen efter (dagar) (2.4.5) |
| `dlc_click_minutes` | 10 | Kontrollera igen efter att en DLC öppnats i Steam (minuter) (2.4.5) |
| `dlc_price_hours` | 24 | Behåll priser på DLC som saknas i (timmar) (2.4.5) |
| `achs_on` | på | Sidan ”Set” i prestationsfönstret (2.5.9) |
| `achs_run` | på | Den automatiska körningen håller sig till målen (2.5.9) |
| `achs_goal` | 100 | Mål per set (%) (2.5.9) |
| `achs_goal_dlc` | 100 | Mål per DLC-set (%) (2.5.9) |
| `achs_pick` | common | Vilka som kommer först under 100 %: `common` = Vanligaste först (rekommenderas), `rare` = Sällsyntaste först, `order` = I spelets ordning, `random` = Slumpvis (2.5.9) |
| `achs_sort` | steam | Ordning på seten: `steam` = Som på Steam, `name` = Efter namn, `least` = Minst framsteg först, `most` = Mest framsteg först, `size` = Största setet först (2.5.9) |
| `achs_show` | alla | Set som visas först: `all` = Alla set, `open` = Kvar att göra, `done` = Vid sitt mål, `closed` = Utom räckhåll (2.5.9) |
| `achs_single` | på | Även för spel med ett enda set (2.5.9) |
| `achs_column` | på | Kolumnen ”Set” i listan över prestationer (2.5.9) |
| `achs_english` | av | Setens namn på engelska (2.5.9) |
| `pause_when_playing` / `pause_ignore` | på / tomt | pausa medan du spelar |
| `limit_watch` | på | Säg till när jag själv startar ett spel och alla Steam-platser är upptagna (1.9.9) |
| `limit_watch_action` | `room` | Vad som händer då: `tell` = Säg bara till mig / `room` = Säg till, och ett idlat spel lämnar plats |
| `limit_watch_pick` | `most_left` | Vilket spel som gör plats: `most_left` = Längst från sitt mål / `least_left` = Närmast sitt mål / `newest` = Startat sist / `longest_run` = Har kört längst |
| `limit_watch_total` | 32 | Räknas som fullt över så här många spel (1–32) |
| `limit_watch_seconds` | 5 | Kontrollera med … sekunders mellanrum |
| `limit_watch_after_seconds` | 0 | Först när mitt spel har körts i (sekunder) |
| `limit_watch_repeat_minutes` | 0 | Påminn mig med … minuters mellanrum (0 = en gång per spel) |
| `limit_watch_desktop` | på | Avisering på den här datorn |
| `limit_watch_phone` | på | Meddelande i telefonappen |
| `limit_watch_room_default` | på | Engångsbytet till `room` (2.1.7) är gjort |
| `other_device_enabled` / `other_device_action` / `other_device_modes` | på / `pause` (`notify`) / `playtime, achievements, cards` | Spelande på en annan enhet |
| `other_device_check_seconds` / `other_device_resume_minutes` / `other_device_error_minutes` | 60 / 2 / 15 | Sekunder mellan två kontroller / Minuter att vänta efter att spelet avslutats / Fortsätt efter så här många minuter utan svar (0 = fortsätt vänta) |
| `other_device_devices` / `other_device_profile` / `other_device_nonsteam` / `other_device_skip_devices` | på / på / av / tomt | Fråga mina inloggade Steam-enheter (Steam-inloggning) / Fråga Steam-profilen (Web API-nyckel) / Räkna även spel utanför Steam (bara enhetslistan) / Enheter som inte räknas |
| `rank_card` | på | Visa rankningsjägaren på statistiksidan (1.9.5) |
| `rank_cards_first` | på | Visa sifferkorten ovanför rankningsjägaren (3.0.1) |
| `rank_view` | `all` | Nedräkning och etappmål för: `all` = Allt / `paid` = Bara köpta spel / `known` = Steam räknar (2.4.9) |
| `rank_table` | på | Visa tabellen ”allt / bara köpta spel” (2.4.9) |
| `rank_goal_mode` | `list` | Etappmål: `list` = från en lista / `step` = med så många timmars mellanrum |
| `rank_goals` | `10000; 20000; 50000; 100000; 250000; 500000; 1000000` | Lista över etappmål. Åtskilda med semikolon, 50k går bra. Ett namn gör det till en rival: Vän = 40k. Rivaler räknas i båda lägena. |
| `rank_step_hours` | 2000 | Ett etappmål med … timmars mellanrum |
| `rank_step_rows` | 5 | Så många av dem visas |
| `rank_far_goal` | 100000 | Ett andra mål bredvid, i timmar (0–100000000). Ett avlägset mål med egen nedräkning, bredvid den för nästa etapp. 0 stänger av det; när det är nått försvinner det. |
| `rank_stripes` | `rows` | Skugga listan över platser och etappmål: `rows` = varannan rad / `columns` = varannan kolumn / `both` = rader och kolumner / `off` = inte alls (3.0.1) |
| `rank_clock` | `seconds` | Nedräkning: `seconds` = på sekunden / `minutes` = på minuten / `days` = i dagar |
| `rank_titles` | på | Visa min rankningstitel |
| `rank_decimals` | 3 | Decimaler för den totala speltiden (0–20). För det stora talet på statistiksidan och i telefonappen; små kort förblir korta. Steam självt räknar bara minuter, programmet räknar allt finare live. Dess klocka slutar vid nanosekunder: ps, fs och as därunder är ren show. |
| `rank_split` | på | Från 4 decimaler, dela upp i timmar, minuter, sekunder, millisekunder och så vidare |
| `rank_live_rate` | 10 | Uppdateringar per sekund när den är uppdelad (1–30) |
| `rank_days` | `total` | Räkna om den totala speltiden till dagar under den: `total` = Dagar med decimal (730,4 dagar) / `split` = Dagar, timmar, minuter och sekunder / `off` = Av |
| `rank_pace` | `auto` | Takt: `auto` = automatiskt / `measured` = uppmätt av appen / `two_weeks` = Steams senaste två veckor / `plan` = bästa fallet (alla platser dygnet runt) |
| `rank_window_days` | 7 | Mät över de senaste … dagarna |
| `rank_min_hours` | 12 | Lita på mätningen efter … timmar |
| `rank_history_days` | 0 | Behåll den uppmätta historiken i … dagar. 0 = för alltid. Historiken är en siffra i timmen, senare en om dagen. |
| `rank_count_free` | på | Räkna gratisspel |
| `rank_count_apps` | på | Räkna program |
| `rank_count_tools` | på | Räkna verktyg (4.0.6) |
| `rank_count_family` | av | Räkna lånade familjespel |
| `rank_paid_unsold` | av | Räkna spel som inte längre säljs som köpta (2.4.9) |
| `rank_ladder` | av | Fråga Steam Ladder om min plats. Skickar ditt Steam-ID och din nyckel till steamladder.com, inget annat. Allt ovanför fungerar utan det. (2.1.2) |
| `ladder_key` | `""` | Steam Ladder-nyckel. Kommer från ditt konto på steamladder.com. Den sparas krypterad. |
| `rank_ladder_area` | `country` | Visa rivaler från: `country` = mitt land / `region` = min region (3.0.0) / `world` = hela världen |
| `rank_ladder_minutes` | 10 | Läs in siffrorna från Steam Ladder igen med … minuters mellanrum. 0 = bara med knappen. (3.0.0) |
| `rank_ladder_rows` | 5 | Så många rivaler visas |
| `rank_ladder_patron` | av | Jag stöder Steam Ladder på Patreon. Steam Ladder uppdaterar då din profil av sig själv varje timme. Appen sätter inte längre i gång det, den läser bara in siffrorna. (4.0.7) |
| `rank_ladder_refresh` | på | Låt Steam Ladder läsa min profil igen innan du frågar. Utan det här kan din plats bygga på gamla timmar. Högst var fjärde timme. (2.9.2) |
| `rank_ladder_refresh_hours` | 4 | Låt mina timmar läsas igen med … timmars mellanrum. På fasta tider, räknat från midnatt. 4 = klockan 0, 4, 8, 12, 16 och 20. Om Steam Ladder nekar försöker appen igen varje minut. (3.0.0) |
| `rank_places` | på | Visa nästa platser, även långt under topp 100 (2.9.2) |
| `rank_place_rows` | 5 | Så många nästa platser visas (2.9.2) |
| `rank_place_step` | 0 | Steg mellan platserna. 1 = varenda plats. 0 = automatiskt: runda tal som passar din plats. (2.9.2) |
| `rank_place_since` | `day` | Jämför min plats med: `day` = dagen före, `week` = för en vecka sedan, `month` = för en månad sedan, `start` = den allra första titten (2.9.2) |
| `party_on` | på | Fira när den totala speltiden når ett mål (3.0.7) |
| `party_goals` | `20000` | Mål att fira. Skilj dem åt med ; och ge dem ett namn om du vill: 20k; Halvvägs = 50000 (3.0.7) |
| `party_source` | `own` | Fira: `own` = bara de här målen / `countdown` = nedräkningens mål / `both` = båda (3.0.7) |
| `party_view` | `all` | Totalen som räknas: `all` = Allt / `paid` = Bara köpta spel / `known` = Steam räknar (3.0.7) |
| `party_late_days` | 7 | Ta igen en fest upp till … dagar senare. För mål som passerades innan appen kunde fira dem. 0 = aldrig. (3.0.7) |
| `party_show` | `note` | På datorn: `note` = en liten notis med en knapp / `open` = bilden direkt, om fönstret ligger överst / `off` = inget, bara en rad i statistiken (3.0.7) |
| `party_animate` | på | Låt lite konfetti falla (3.0.7) |
| `party_wait_play` | på | Vänta medan jag spelar (3.0.7) |
| `party_quiet` | på | Vänta under de tysta timmarna (3.0.7) |
| `party_quiet_from` | 22 | Tyst från (klockan) (3.0.7) |
| `party_quiet_to` | 8 | Tyst till (klockan) (3.0.7) |
| `party_phone` | på | Säg även till i telefonappen (3.0.7) |
| `party_humor` | på | En torr kommentar under siffran (3.0.7) |
| `party_pic_form` | `wide` | Format: `wide` = liggande (1920 × 1080) / `square` = kvadratisk (1080 × 1080) / `story` = stående (1080 × 1920) (3.0.7) |
| `party_pic_look` | `auto` | Färger: `auto` = som fönstret / `dark` = mörka / `light` = ljusa (3.0.7) |
| `party_pic_name` | – | Namn på bilden. Lämna tomt för en bild utan namn. (3.0.7) |
| `party_pic_date` | på | Datum på bilden (3.0.7) |
| `party_pic_days` | på | Dagar utan avbrott på bilden (3.0.7) |
| `party_pic_games` | på | Antal spel på bilden (3.0.7) |

## Prestationer
| Nyckel | Standard | Betydelse |
|---|---|---|
| `achievements_max_parallel` | 1 | spel samtidigt |
| `achievements_max` | 0 | högst per spel, 0 = alla |
| `achievements_delay_seconds` / `achievements_delay_max_seconds` | 0 / 0 | paus mellan prestationer |
| `achievements_natural` | av | vanliga först |
| `ach_pace_mode` | `manual` | Ordning och pauser: `manual` = Manuellt (egen paus i sekunder) / `global` = Från upplåsningsandelarna i hela världen / `friend` = Som en väns offentliga profil |
| `ach_pace_basis` | `game` | Tiden anges som `game` = timmar per spel / `achievement` = genomsnittliga minuter per prestation |
| `ach_pace_hours` | 10 | Timmar för ett spels alla prestationer |
| `ach_pace_minutes` | 15 | Minuter per prestation (genomsnitt) |
| `ach_pace_even_share` | 25 | Andel av tiden som sprids jämnt (%) |
| `ach_pace_jitter` | 30 | Slumpvis variation av varje paus (± %) |
| `ach_pace_min_gap_seconds` | 20 | Kortaste pausen (sekunder) |
| `ach_pace_max_gap_minutes` | 180 | Längsta pausen (minuter, 0 = ingen gräns) |
| `ach_pace_first_delay_minutes` | 5 | Vänta före den första prestationen (minuter) |
| `ach_pace_friend` | – | Vän (SteamID64, profillänk eller eget namn) |
| `ach_pace_friend_speed` | 1 | Hastighet (2 = dubbelt så fort som vännen) |
| `ach_pace_missing` | `global` | Prestationer som vännen inte har: `global` = lås upp dem efteråt efter andelen i hela världen / `blend` = lås upp däremellan, där andelen i hela världen passar / `skip` = lämna dem låsta |
| `ach_pace_fallback` | `global` | När profilen inte visar något för ett spel: `global` = använd upplåsningsandelarna i hela världen / `skip` = lämna spelet i fred |
| `ach_pace_more` | – | Fler profiler (åtskilda med komma) (2.5.4) |
| `ach_pace_pick` | `first` | Med flera profiler: `first` = ta den första som passar / `most` = ta den med flest prestationer (2.5.4) |
| `ach_pace_take` | `both` | Hämta från profilen: `both` = ordning och pauser / `order` = bara ordningen (2.5.4) |
| `ach_pace_stretch` | `speed` | Ett spels längd: `speed` = som i profilen, ändrad av hastigheten / `total` = sträck ut eller krymp till tiden nedan (2.5.4) |
| `ach_pace_min_cover` | 20 | Prestationer med upplåsningstid som profilen måste ha (%, 0 = valfritt) (2.5.4) |
| `ach_pace_max_bulk` | 50 | Hoppa över en profil om fler kom i samma ögonblick (%, 100 = aldrig) (2.5.4) |
| `ach_pace_keep_days` | 30 | Behåll mallar (dagar, 0 = fråga Steam varje gång) (2.5.4) |
| `ach_pace_night` | av | Lås inte upp något på natten (2.5.4) |
| `ach_pace_night_from` | 23 | Tyst från (klockan) (2.5.4) |
| `ach_pace_night_to` | 7 | Tyst till (klockan) (2.5.4) |
| `ach_pace_night_spread` | 45 | Fortsätt slumpvis upp till … minuter efter natten (2.5.4) |
| `ach_pace_games` | – | Egen profil för det här spelet (2.5.4) |
| `ach_fast_*` | `effort`, 0, 0, 0 … | Snabbaste 100 %: ordning (`effort`, `rarest`, `open`, `progress`, `hours`), högst antal öppna prestationer, lägsta andel, minsta framsteg, vilka spel som utelämnas, vikt för sällsynta |
| `ach_rates_days`, `ach_scan_parallel`, `ach_scan_delay_ms` | 30, 4, 200 | Hur länge andelarna i världen är färska, spel som läses samtidigt, paus mellan två frågor |
| `ach_guide_*` | `steam` | Guidesökning: webbplats (`steam`, `google`, `duckduckgo`, `bing`, `youtube`, `custom`), egen adress, extra ord, exakt fras, ordning på Steam |
| `ach_chart_*` | 90, `day`, `auto` | Diagram: period i dagar (0 = allt), stapel per `day`/`week`/`month`/`year`, källa, logaritmisk skala, löpande summa |
| `ach_count_library` | på | räkna alla prestationer i biblioteket |
| `ach_count_steam` | på | räkna som Steam-profilen (1.0.9) |
| `ach_table_on` | på | Visa tabellen ”bibliotek, gratispaket, hela Steam” på fliken Prestationer (2.2.1) |
| `ach_table_games` | på | Kolumn med antalet spel (2.2.1) |
| `ach_table_have` | på | Kolumn med det du redan har (2.2.1) |
| `ach_table_gone` | av | Räkna även spel som inte längre säljs (2.2.1) |
| `ach_table_only_games` | av | ”Alla spel på Steam”: bara riktiga spel, inga demon eller program (2.2.1) |
| `perfect_on` | `true` | Håll koll på spelen som är på 100 % (3.2.0) |
| `perfect_hours` | `12` | Titta var (timmar) (1–168) (3.2.0) |
| `perfect_tell` | `["new", "gone"]` | Meddela mig om: `new` Nya prestationer har lagts till / `gone` Prestationer har återställts / `back` Ett spel är på 100 % igen (3.2.0) |
| `perfect_min` | `1` | Meddela från så här många nya prestationer (1–100) (3.2.0) |
| `perfect_again` | `"run"` | När prestationsläget låser upp de nya: `run` Nästa gång det körs / `wait` Först efter några dagar / `hand` Bara när jag säger till (3.2.0) |
| `perfect_wait_days` | `7` | Vänta så här många dagar (1–90) (3.2.0) |
| `perfect_family` | `false` | Även spel lånade från Steam-familjen (3.2.0) |
| `perfect_keep_days` | `365` | Behåll spel som är på 100 % igen i listan (dagar) (0–3650) (3.2.0) |
| `perfect_desktop` | `true` | Meddelande på den här datorn (3.2.0) |
| `perfect_phone` | `true` | Meddelande på telefonen (3.2.0) |
| `catalog_cache` | av | cacha svar för alla appar på Steam, inte bara ditt bibliotek (1.1.9) |
| `cache_dir` | tomt | egen mapp för alla cacheminnen; tomt = `<data folder>\cache` (1.1.9) |
| `log_dir` | tomt | egen mapp för loggfilerna; tomt = datamappen (1.8.3) |
| `move_compare` | `content` | hur en flyttad kopia jämförs: `content` eller `size` (1.8.3) |
| `move_originals` | `delete` | originalen efter en flytt: `delete` eller `keep` (1.8.3) |
| `connect_settings` | `old` | vems inställningar som gäller när en gammal mapp ansluts: `old` (mappens) eller `new` (den här datorns) (2.1.5) |
| `achievements_order` | `progress` | ordning |

## Free Packages
| Nyckel | Standard | Betydelse |
|---|---|---|
| `free_include_games` / `_demos` / `_dlc` / `_software` / `_soundtracks` / `_mods` | på/av/på/på/av/av | typer |
| `free_only_achievements` / `free_only_trading_cards` | på / av | egenskaper |
| `free_skip_owned` / `free_owned_from_steam` / `free_precheck` / `free_skip_ignored` | på | kontroller före inlösning |
| `free_only_wishlist` / `free_only_promos` | av | avgränsa |
| `free_reload_search` / `free_reload_details` / `free_reload_auto_skips` / `free_reload_manual_skips` | på / på / på / av | 🔄 Dialogen Läs in igen: vad som rensas (senaste valet sparas) |
| `free_window_limit` / `free_window_minutes` / `free_cooldown_minutes` | 30 / 90 / 91 | Steams aktiveringsgräns |
| `free_random_checks` | 2 | slumpvisa paket som avgör efter ett nekande, 0 = tills ett fungerar |
| `free_request_delay` | 1.5 | sekunder mellan frågor |
| `free_include_playtests` / `free_playtest_request` | av / av | speltester som typ; be om åtkomst till stängda |
| `free_min_rating` / `free_min_reviews` / `free_keep_unrated` / `free_rating_from_base` | 0 / 0 / av / på | lägsta betyg i %, minsta antal recensioner, behåll titlar utan recensioner, använd grundspelets betyg |
| `free_tags_include` / `free_tags_exclude` / `free_tags_mode` | – / – / valfritt | Steam-tagg-ID som önskas / oönskade; `any` eller `all` av dem |
| `free_languages` / `free_languages_mode` / `free_language_audio` / `free_keep_unknown` | – / valfritt / av / på | Steams språknummer; `any` eller `all`, bara med fullt ljud, behåll titlar utan uppgifter |
| `free_pause_when_playing` / `free_pause_resume_minutes` | på / 0 | pausa inlösningen medan du spelar; extra minuter efter att spelet stängts |
| `free_watch_hours` / `free_watch_claim` | 0 / på | väktare |
| `free_live` / `free_live_minutes` | på / 5 | läs Steams ändringslista; minuter mellan två titt (1–1440) |
| `free_live_first` / `free_live_tell` | alla / alla | vad som går först / vad som meddelas: `all`, `timed` (bara med slutdatum), `off` |
| `free_live_claim` | av | lägg till fynd direkt, även när Free Packages inte körs |
| `free_live_unreleased` / `free_live_recheck_hours` / `free_live_keep_days` | på / 6 / 30 | kom ihåg paket som inte är släppta än; titta på dem igen var … timme; glöm ett fynd efter … dagar |
| `free_live_catalog` | på | skriv ändrade spel i Steam-katalogen (behöver `catalog_cache`) |
| `free_dlc` | på | Leta efter gratis-DLC till varje spel (2.4.6) |
| `free_dlc_own` | på | Även spel du redan har (2.4.6) |
| `free_dlc_first` | ny | Längst fram i kön: `new` = DLC till spel som just lagts till, `all` = All gratis-DLC, `off` = Inga, behåll listans ordning (2.4.6) |
| `free_dlc_claim` | ny | Lägg till utan ”Starta”: `new` = Direkt efter att deras spel lades till, `all` = Alla, `off` = Aldrig, bara medan Free Packages körs (2.4.6) |
| `free_dlc_always` | på | Även när DLC är avstängda ovan (2.4.6) |
| `free_dlc_steam` | av | Öppna DLC i Steam som bara Steam självt kan lägga till (2.4.6) |
| `free_dlc_tell` | på | Säg till när några har hittats (2.4.6) |
| `free_dlc_days` | 14 | Titta på ett spel igen efter (dagar) (2.4.6) |
| `free_dlc_pause_ms` | 1000 | Paus mellan två frågor (ms) (2.4.6) |
| `pipeline_loop` | på | ändlös slinga: nästa paket efter väntetiden (kedjans övriga steg togs bort i 1.0.5) |

## Verktyg
| Nyckel | Standard | Betydelse |
|---|---|---|
| `cards_parallel` / `cards_check_minutes` | 4 / 20 | samlarkort |
| `cards_order` | fewest_drops | Ordning: `fewest_drops` minst kort kvar först, `most_drops` mest kort kvar först, `least_played` minst spelat först, `most_played` mest spelat först, `name` efter namn, `appid` efter AppID, `random` slumpvis (1.6.1) |
| `cards_warmup_hours` / `cards_warmup_parallel` | 0 / 20 | Uppvärmning: kör först spel under så här många timmar tillsammans (0 = av) / Spel samtidigt under uppvärmningen (1.6.1) |
| `cards_mode` | `sweep` | Samlarkort – Hur: `sweep` = I en enda runda (rekommenderas) / `all` = Alla samtidigt / `own` = Mina egna siffror (3.0.4) |
| `cards_sweep_hours` | 3.0 | Samlarkort – Timmar ett spel behöver först (3.0.4) |
| `cards_quick_minutes` | 5 | Samlarkort – Leta efter nya kort med så här många minuters mellanrum (3.0.4) |
| `cards_skip_hours` | 6.0 | Samlarkort – Timmar utan kort innan de andra får gå före (3.0.4) |
| `cards_hold_others` | på | Samlarkort – Pausa Speltid och Prestationer under tiden (3.0.4) |
| `cards_tell` | `card` | Samlarkort – Meddelande till telefonen: `card` = för varje kort / `game` = för varje färdigt spel / `end` = bara när allt är klart / `off` = aldrig (3.0.4) |
| `cw_on` | av | Kortvakt – Leta efter öppna samlarkort av sig självt (3.3.1) |
| `cw_hours` | 12 | Kortvakt – Titta med så här många timmars mellanrum [1–168] (3.3.1) |
| `cw_do` | `start` | Kortvakt – När det finns öppna kort: `start` = Samla in dem / `tell` = Säg bara till mig (3.3.1) |
| `cw_which` | `all` | Kortvakt – Vilka kort som räknas: `all` = Alla öppna kort / `new` = Bara kort som tillkommit sedan förra titten (3.3.1) |
| `cw_only` | av | Kortvakt – Samla bara in från spelen med nya kort (3.3.1) |
| `cw_min` | 1 | Kortvakt – Starta först från så här många öppna kort [1–100] (3.3.1) |
| `cw_busy` | `now` | Kortvakt – Om speltid eller prestationer körs: `now` = Starta korten ändå / `wait` = Vänta tills de är klara (3.3.1) |
| `cw_refund` | på | Kortvakt – Låt spel som fortfarande kan återbetalas vara i fred (3.3.1) |
| `cw_desktop` | på | Kortvakt – Meddelande på den här datorn (3.3.1) |
| `cw_phone` | på | Kortvakt – Meddelande på telefonen (3.3.1) |
| `market_sell_enabled` | av | Tillåt försäljning (alltid med förhandsvisning och fråga) (1.6.1) |
| `market_strategy` | lägsta | Prisregel: `lowest` samma som det billigaste erbjudandet, `undercut` strax under det billigaste erbjudandet, `median` medianen av de senaste försäljningarna, `higher` det högre av erbjudande och median (1.6.1) |
| `market_undercut` | 1 | Underbjud med (cent) (1.6.1) |
| `market_adjust_percent` | 0 | Höj eller sänk priset (%) (1.6.1) |
| `market_min_price` | 0.05 | Lägsta pris som köparen betalar (1.6.1) |
| `market_review_above` | 2 | Över det här priset bara ett åt gången (0 = av) (1.6.1) |
| `market_keep_copies` | 1 | Exemplar av varje föremål som blir kvar (1.6.1) |
| `market_keep_foil` | på | Sälj aldrig foliekort (1.6.1) |
| `market_kinds` | kort | ”Föreslå” väljer: `card` Kort, `foil` Foliekort, `booster` Boosterpaket, `background` Bakgrund, `emoticon` Uttryckssymbol, `gems` Ädelstenar, `other` Annat (1.6.1) |
| `market_exclude` | "" | Sälj aldrig föremål från de här spelen (AppID) (1.6.1) |
| `market_daily_items` | 50 | Högst antal per dag (0 = ingen gräns) (1.6.1) |
| `market_daily_value` | 0 | Högst belopp per dag (0 = ingen gräns) (1.6.1) |
| `market_price_pause` | 4 | Paus mellan priser (sekunder) (1.6.1) |
| `market_sell_pause` | 10 | Paus mellan försäljningar (sekunder) (1.6.1) |
| `market_sell_block` | 0 | Längre paus efter så här många föremål (0 = aldrig) (3.2.5) |
| `market_sell_rest` | 5 | Den pausens längd (minuter) (3.2.5) |
| `market_sell_waiting` | 0 | Vänta medan så här många annonser är obekräftade (0 = kontrollera inte) (3.2.5) |
| `market_sell_order` | `list` | Försäljningens ordning: `list` = som i listan, `dear` = dyrast först, `cheap` = billigast först, `game` = spel för spel (3.2.5) |
| `market_backoff_minutes` | 5 | Väntan efter ”för många förfrågningar” (minuter) (1.6.1) |
| `market_price_hours` | 12 | Använd ett pris i (timmar) (1.6.1) |
| `market_currency` | 3 | Valuta medan plånboken är okänd (1.6.1) |
| `market_destroy_enabled` | av | Tillåt ädelstenar, märken och boosterpaket (går inte att ångra) (1.6.1) |
| `market_orders_with_prices` | av | ”Hämta priser” frågar även efter den högsta köpordern (1.8.9) |
| `market_order_min_percent` | 70 | Sälj till en köporder först från den här andelen av det billigaste erbjudandet (%, 0 = alltid) (1.8.9) |
| `market_order_levels` | 1 | Hur många prissteg av köporder som används (1.8.9) |
| `market_reprice_raise` | på | Nya priser får även vara högre (1.8.9) |
| `market_reprice_max_drop` | 50 | Sänk aldrig ett pris med mer än (%) (1.8.9) |
| `market_reprice_min_change` | 1 | Låt mindre prisändringar vara (cent) (1.8.9) |
| `market_reprice_min_days` | 0 | Bara annonser som är minst så här många dagar gamla (1.8.9) |
| `market_booster_keep` | 0 | Boosterpaket per spel som förblir stängda (1.8.9) |
| `market_booster_gems_keep` | 0 | Ädelstenar som behålls (1.8.9) |
| `market_booster_untradable` | av | Använd även ädelstenar som ger ett paket som inte kan bytas (1.8.9) |
| `market_booster_max` | 10 | Boosterpaket som högst tillverkas på en gång (0 = ingen gräns) (1.8.9) |
| `market_trade_bot` | på | Visa saknade kort hos bytesboten (SteamCardExchange) (1.9.1) |
| `market_trade_filter` | alla | Märkeslistan visar: `all` alla märken, `some` bara med kort hos bytesboten, `complete` bara om bytesboten har alla saknade kort (1.9.1) |
| `market_trade_max_missing` | 0 | Med det här filtret: högst så många saknade kort (0 = valfritt) (1.9.1) |
| `market_trade_max_credits` | 0 | Med det här filtret: högst så många poäng per kort (0 = valfritt) (1.9.1) |
| `market_trade_auto` | av | Fråga bytesboten varje gång märkena läses in (1.9.1) |
| `market_trade_details` | på | ”Saknade kort” läser även bytesbotens sida om det spelet (1.9.1) |
| `market_trade_hours` | 6 | Använd bytesbotens lager i (timmar) (1.9.1) |
| `inventory_filter` | {} | Filter (1.9.3) |
| `inventory_protect` | [] | Skydda / ta bort skyddet (1.9.3) |
| `inventory_kinds` | card, foil, booster, background, emoticon, other | ”Sälj allt” omfattar (1.9.3) |
| `inventory_keep_copies` | 0 | Exemplar av varje föremål som blir kvar (1.9.3) |
| `inventory_keep_foil` | av | Sälj aldrig foliekort (1.9.3) |
| `inventory_min_price` | 0.03 | Lägsta pris som köparen betalar (1.9.3) |
| `inventory_review_above` | 2.0 | Över det här priset bara ett åt gången (0 = av) (1.9.3) |
| `inventory_daily_items` | 0 | Högst antal per dag (0 = ingen gräns) (1.9.3) |
| `inventory_daily_value` | 0.0 | Högst belopp per dag (0 = ingen gräns) (1.9.3) |
| `inventory_fresh_hours` | 6 | Före en försäljning: fråga igen om priser äldre än (timmar) (1.9.3) |
| `inventory_autoload` | på | Läs in förrådet när den här sidan öppnas (1.9.3) |
| `inventory_autoprice` | av | Hämta priserna direkt efter inläsningen (1.9.3) |
| `inventory_skip_games` | "" | Läs inte in förråden för de här spelen (AppID) (1.9.3) |
| `inventory_load_pause` | 3.0 | Paus mellan två förråd (sekunder) (1.9.3) |
| `inventory_double` | market | Dubbelklick (1.9.3) |
| `inventory_columns` | name, game, kind, count, net, total, state | Kolumner (1.9.3) |
| `inventory_old_prices` | på | Fortsätt visa gamla priser (grå) tills det finns nya (2.3.8) |
| `inventory_worth` | på | Skriv upp en gång om dagen vad förrådet är värt (2.3.8) |
| `inventory_history_auto` | av | Läs in prishistoriken tillsammans med priserna (en fråga till per föremål) (2.3.8) |
| `inventory_update_days` | 1 | Mina föremål (innehåll och priser) (2.4.4) |
| `inventory_history_hours` | 168 | Fråga om prishistoriken igen efter (timmar) (2.3.8) |
| `inventory_history_days` | 0 | Dagar av historik att behålla per föremål (0 = allt) (2.3.8) |
| `inventory_log_keep` | av | Hur länge det behålls (2.4.0) |
| `inventory_log_own_days` | 60 | Eget antal dagar (äldre poster raderas) (2.4.0) |
| `inventory_log_counts` | på | Anteckna när antalet ändras (2.4.0) |
| `inventory_log_prices` | på | Anteckna när priset ändras (2.4.0) |
| `inventory_log_step` | ändring | Hur noga priser följs (2.4.0) |
| `inventory_log_auto_hours` | 24 | Läs förrådet av sig självt med … timmars mellanrum (0 = bara när du trycker på Läs in) (2.4.0) |
| `inventory_log_auto_prices` | av | Fråga även om priserna då (en fråga per föremål) (2.4.0) |
| `inventory_log_items` | {} | Behåll det här föremålet (2.4.0) |
| `wishlist_check_hours` / `wishlist_min_discount` / `wishlist_max_price` / `wishlist_country` | 0 / 50 / 0 / auto | realarm |
| `wp_scope` | `all` | Önskelista och realarm – Meddela mig om: `all` = alla spel på önskelistan / `own` = bara spel med eget önskepris (3.3.3) |
| `wp_low` | `off` | Önskelista och realarm – Alla spel: även vid lägsta priset: `off` = nej / `match` = när det är nått / `new` = bara när det underskrids (3.3.3) |
| `wp_ends` | 0 | Önskelista och realarm – Påminn mig … timmar innan ett erbjudande tar slut (0 = nej) [0–168] (3.3.3) |
| `wp_desktop` | på | Önskelista och realarm – Meddelande på den här datorn (3.3.3) |
| `wp_phone` | på | Önskelista och realarm – Meddelande på telefonen (3.3.3) |
| `savegame_dir` / `savegame_keep` | datamapp / 10 | sparfiler |
| `asv_on` | av | Säkerhetskopiera sparfiler automatiskt – Säkerhetskopiera efter spelandet (3.3.4) |
| `asv_keep` | 5 | Säkerhetskopiera sparfiler automatiskt – Automatiska säkerhetskopior per spel (0 = alla) [0–999] (3.3.4) |
| `asv_scope` | `all` | Säkerhetskopiera sparfiler automatiskt – Vilka spel: `all` = Alla som jag spelar / `only` = Bara dem i listan / `except` = Alla utom dem i listan (3.3.4) |
| `asv_games` | `[]` | Säkerhetskopiera sparfiler automatiskt – Lista över spel (AppID) (3.3.4) |
| `asv_wait` | 20 | Säkerhetskopiera sparfiler automatiskt – Sekunder att vänta efter att spelet har avslutats [5–600] (3.3.4) |
| `asv_start` | av | Säkerhetskopiera sparfiler automatiskt – Säkerhetskopiera även när ett spel startar (3.3.4) |
| `asv_every` | 0 | Säkerhetskopiera sparfiler automatiskt – Även under spelandet, med … minuters mellanrum (0 = nej) [0–240] (3.3.4) |
| `asv_min` | 0 | Säkerhetskopiera sparfiler automatiskt – Först efter minst … minuters spelande [0–120] (3.3.4) |
| `asv_days` | 0 | Säkerhetskopiera sparfiler automatiskt – Radera automatiska säkerhetskopior efter … dagar (0 = aldrig) [0–3650] (3.3.4) |
| `asv_max_mb` | 500 | Säkerhetskopiera sparfiler automatiskt – Utelämna spel med sparfiler över … MB [1–100000] (3.3.4) |
| `asv_total_mb` | 0 | Säkerhetskopiera sparfiler automatiskt – Utrymme för alla automatiska säkerhetskopior tillsammans i MB (0 = ingen gräns) [0–10000000] (3.3.4) |
| `asv_tell` | `trouble` | Säkerhetskopiera sparfiler automatiskt – Meddelanden om automatiska säkerhetskopior: `trouble` = Bara när något gick fel / `all` = Efter varje säkerhetskopia / `none` = Aldrig (3.3.4) |
| `asv_desktop` | på | Säkerhetskopiera sparfiler automatiskt – Meddelande på den här datorn (3.3.4) |
| `asv_phone` | på | Säkerhetskopiera sparfiler automatiskt – Meddelande på telefonen (3.3.4) |
| `lv_on` | av | Steam-nivå – Titta på min nivå regelbundet (3.3.5) |
| `lv_hours` | 12 | Steam-nivå – Titta med så här många timmars mellanrum [1–168] (3.3.5) |
| `lv_goal` | `next` | Steam-nivå – Mål: `next` = Nästa nivå / `ten` = Nästa jämna tiotal (ny monter) / `own` = En egen nivå (3.3.5) |
| `lv_own` | 100 | Steam-nivå – Mitt mål: nivå [1–5000] (3.3.5) |
| `lv_badge` | 5 | Steam-nivå – Skapa märken upp till den här nivån [1–5] (3.3.5) |
| `lv_foil` | av | Steam-nivå – Även foliemärken (dyrt) (3.3.5) |
| `lv_skip_drops` | på | Steam-nivå – Utelämna spel som fortfarande ger kort gratis (3.3.5) |
| `lv_step` | 0 | Steam-nivå – Högst för en märkesnivå (0 = ingen gräns) [0–1000] (3.3.5) |
| `lv_budget` | 0 | Steam-nivå – Högst sammanlagt (0 = ingen gräns) [0–100000] (3.3.5) |
| `lv_sets` | 10 | Steam-nivå – Räkna ut så många set på en gång [1–200] (3.3.5) |
| `lv_tell` | `up` | Steam-nivå – Säg till: `up` = Vid varje ny nivå / `goal` = Bara när mitt eget mål är nått / `none` = Aldrig (3.3.5) |
| `lv_desktop` | på | Steam-nivå – Meddelande på den här datorn (3.3.5) |
| `lv_phone` | på | Steam-nivå – Meddelande på telefonen (3.3.5) |
| `sc_on` | av | Steam-kontroll – Kontrollera Steam regelbundet (3.3.7) |
| `sc_tell` | `changed` | Steam-kontroll – Meddela mig om: `changed` = Bara när Steam har ändrat något / `all` = Även vid utgången inloggning, fel nyckel eller ett fel / `none` = Aldrig (3.3.7) |
| `sc_hours` | 24 | Steam-kontroll – Titta med så här många timmars mellanrum [1–336] (3.3.7) |
| `sc_sure` | 2 | Steam-kontroll – Rapportera först efter så här många titter i rad [1–5] (3.3.7) |
| `sc_well` | på | Steam-kontroll – Säg även till när det fungerar igen (3.3.7) |
| `sc_pause` | 1 | Steam-kontroll – Paus mellan två frågor (sekunder) [0.5–30] (3.3.7) |
| `sc_slow` | 10 | Steam-kontroll – Ett svar räknas som långsamt från (sekunder, 0 = aldrig) [0–60] (3.3.7) |
| `sc_probes` | `all` | Steam-kontroll – Vad Steam ska tillfrågas om: `price` = Priser i butiken / `dlcs` = Ett spels DLC (3.4.9) / `details` = Detaljer om ett spel / `page` = Ett spels butikssida / `search` = Sökning efter gratisspel / `tags` = Taggarnas namn / `rare` = Hur sällsynta prestationer är / `sets` = Prestationslista med dess set / `news` = Nyheter om ett spel / `players` = Hur många som spelar ett spel (3.5.2) / `mods` = Versioner av Workshop-moddar (3.5.9) / `servers` = Lista över Steams servrar / `market` = Priser på marknaden / `library` = Dina spel och deras timmar / `counts` = Dina prestationer per spel / `trophies` = Hur sällsynta dina prestationer är (3.4.3) / `level` = Din nivå och dina märken / `profile` = Din profil / `wishes` = Din önskelista / `friends` = Din vänlista / `owned` = Vad ditt konto äger / `licences` = Dina licenser / `history` = Din köphistorik / `cloud` = Filer i Steam Cloud (3.5.3) / `badges` = Din märkessida med kort kvar / `inventory` = Ditt förråd / `wallet` = Din plånboks valuta och avgifter / `listings` = Dina annonser på marknaden / `boosters` = Sidan för att skapa boosterpaket / `family` = Din Steam-familj / `devices` = Enheter inloggade på Steam (3.3.7) |
| `sc_desktop` | på | Steam-kontroll – Meddelande på den här datorn (3.3.7) |
| `sc_phone` | på | Steam-kontroll – Meddelande på telefonen (3.3.7) |
| `ssg_on` | av | Kopiera skärmbilder automatiskt – Kopiera nya skärmbilder av sig självt (3.3.8) |
| `ssg_dir` | `""` | Kopiera skärmbilder automatiskt – Mapp för kopiorna. Tomt = ”Steam-Screenshots” bland dina bilder. Väljer du en mapp som ditt moln håller synkad, till exempel Proton Drive eller OneDrive, hamnar bilderna där av sig själva. (3.3.8) |
| `ssg_layout` | `game` | Kopiera skärmbilder automatiskt – Hur kopiorna sorteras: `game` = En mapp per spel / `game_year` = Spel, sedan år / `year_game` = År, sedan spel / `month` = En mapp per månad / `flat` = Alla i en mapp (3.3.8) |
| `ssg_scope` | `all` | Kopiera skärmbilder automatiskt – Vilka spel: `all` = Alla som jag spelar / `only` = Bara dem i listan / `except` = Alla utom dem i listan (3.3.8) |
| `ssg_games` | `[]` | Kopiera skärmbilder automatiskt – Lista över spel (AppID) (3.3.8) |
| `ssg_play` | på | Kopiera skärmbilder automatiskt – Titta när jag slutar spela ett spel (3.3.8) |
| `ssg_wait` | 10 | Kopiera skärmbilder automatiskt – Sekunder att vänta efter att spelet har avslutats [5–600] (3.3.8) |
| `ssg_every` | 60 | Kopiera skärmbilder automatiskt – Titta även med … minuters mellanrum (0 = nej) [0–1440] (3.3.8) |
| `ssg_start` | på | Kopiera skärmbilder automatiskt – Titta även efter att programmet har startat (3.3.8) |
| `ssg_past` | på | Kopiera skärmbilder automatiskt – Kopiera även de äldre bilderna (3.3.8) |
| `ssg_readable` | på | Kopiera skärmbilder automatiskt – Namnge filerna efter spel och datum (3.3.8) |
| `ssg_hidden` | av | Kopiera skärmbilder automatiskt – Kopiera även bilderna från dolda spel (3.3.8) |
| `ssg_accounts` | av | Kopiera skärmbilder automatiskt – Bilderna från alla Steam-konton på den här datorn (3.3.8) |
| `ssg_free_mb` | 1000 | Kopiera skärmbilder automatiskt – Lämna minst … MB ledigt på enheten (0 = kontrollera inte) [0–1000000] (3.3.8) |
| `ssg_tell` | `trouble` | Kopiera skärmbilder automatiskt – Meddelanden om kopierade skärmbilder: `trouble` = Bara när något gick fel / `all` = Varje gång något har kopierats / `none` = Aldrig (3.3.8) |
| `ssg_desktop` | på | Kopiera skärmbilder automatiskt – Meddelande på den här datorn (3.3.8) |
| `ssg_phone` | på | Kopiera skärmbilder automatiskt – Meddelande på telefonen (3.3.8) |
| `room_on` | av | Frigör utrymme på fulla enheter – Bevaka enheterna och säg till när en är nästan full (3.4.0) |
| `room_mode` | `gb` | Frigör utrymme på fulla enheter – En enhet räknas som nästan full: `gb` = under ett antal GB / `percent` = under en andel av enheten (3.4.0) |
| `room_gb` | 50 | Frigör utrymme på fulla enheter – Säg till under … GB ledigt [1–100000] (3.4.0) |
| `room_percent` | 10 | Frigör utrymme på fulla enheter – Säg till under … procent ledigt [1–90] (3.4.0) |
| `room_goal` | 100 | Frigör utrymme på fulla enheter – Så många GB bör vara lediga till slut [1–100000]. Programmet markerar bara så många spel som behövs för det. På små enheter begär det högst 90 procent. (3.4.0) |
| `room_order` | `mix` | Frigör utrymme på fulla enheter – Föreslå först: `mix` = Stora och länge ospelade / `old` = Längst ospelade / `size` = De största / `hours` = De med minst egna timmar (3.4.0) |
| `room_real` | på | Frigör utrymme på fulla enheter – Dra av mitt idlande först. Bara körningar som det här programmet har noterat kan dras av. Utan detta räknas ett spel som idlades i går som spelat i går. (3.4.0) |
| `room_rest` | 90 | Frigör utrymme på fulla enheter – Spel som verkligen spelats de senaste … dagarna får vara kvar (0 = spelar ingen roll) [0–3650] (3.4.0) |
| `room_fresh` | 14 | Frigör utrymme på fulla enheter – Oprövade spel får vara kvar i … dagar efter installation eller uppdatering [0–365] (3.4.0) |
| `room_hours` | 0 | Frigör utrymme på fulla enheter – Spel med … egna timmar eller mer får vara kvar (0 = spelar ingen roll) [0–100000] (3.4.0) |
| `room_min_mb` | 1000 | Frigör utrymme på fulla enheter – Föreslå inte spel under … MB [0–1000000] (3.4.0) |
| `room_leftovers` | på | Frigör utrymme på fulla enheter – Räkna först det som Steam glömt. Shadercache, verkstadsfiler och hämtningar för spel som inte längre är installerade. De hamnar i Papperskorgen under ”Rester”, och sedan behöver färre spel bort. (3.4.0) |
| `room_never` | `[]` | Frigör utrymme på fulla enheter – Föreslå aldrig de här spelen. AppID, åtskilda med komma. Listan i fönstret och telefonappen har en knapp för det. (3.4.0) |
| `room_skip` | `""` | Frigör utrymme på fulla enheter – Lämna de här enheterna i fred. Till exempel D: eller /media/games, flera åtskilda med semikolon. (3.4.0) |
| `room_every` | 60 | Frigör utrymme på fulla enheter – Titta med … minuters mellanrum [5–1440] (3.4.0) |
| `room_again` | 7 | Frigör utrymme på fulla enheter – Påminn mig igen efter … dagar (0 = bara en gång) [0–365] (3.4.0) |
| `room_desktop` | på | Frigör utrymme på fulla enheter – Meddelande på den här datorn (3.4.0) |
| `room_phone` | på | Frigör utrymme på fulla enheter – Meddelande på telefonen (3.4.0) |
| `diary_on` | på | Speldagbok – För dagbok (3.4.1) |
| `diary_min` | 3 | Speldagbok – Kortare spelpass räknas inte (minuter) [0–120] (3.4.1) |
| `diary_gap` | 10 | Speldagbok – En paus på upp till … minuter är fortfarande samma spelpass [0–240]. För en omstart eller en krasch. Själva pausen räknas inte som speltid. (3.4.1) |
| `diary_break` | 0 | Speldagbok – Påminn mig om en paus efter … minuter (0 = aldrig) [0–1440] (3.4.1) |
| `diary_limit` | 0 | Speldagbok – Säg till när jag har spelat … minuter på en dag (0 = aldrig) [0–1440] (3.4.1) |
| `diary_report` | `none` | Speldagbok – Sammanfatta: `none` = Aldrig / `week` = Varje vecka, på måndag / `month` = Varje månad, den första (3.4.1) |
| `diary_max` | 24 | Speldagbok – Längre spelpass räknas inte (timmar) [0–168]. Någon glömde stänga spelet. 0 = alla spelpass räknas. (3.4.1) |
| `diary_day` | 0 | Speldagbok – En dag börjar klockan … [0–12]. Med 5 hör en spelnatt till klockan fyra till kvällen innan. (3.4.1) |
| `diary_never` | `[]` | Speldagbok – Inte i dagboken. AppID, åtskilda med komma: program från Steam som är igång hela dagen, till exempel. (3.4.1) |
| `diary_keep` | 0 | Speldagbok – Glöm spelpass efter … dagar [0–36500]. 0 = behåll dem för gott. Det som glöms går inte att få tillbaka. (3.4.1) |
| `diary_break_again` | 30 | Speldagbok – … och igen med … minuters mellanrum (0 = bara en gång) [0–1440] (3.4.1) |
| `diary_hour` | 9 | Speldagbok – Sammanfattning tidigast kl [0–23] (3.4.1) |
| `diary_desktop` | på | Speldagbok – Meddelande på den här datorn (3.4.1) |
| `diary_phone` | på | Speldagbok – Meddelande på telefonen (3.4.1) |
| `trophy_own` | av | Troféskåp – Bara spel utan det här programmets hjälp. Utelämnar varje spel där prestationsläget någonsin har körts eller som det har blivit klart med, såvitt programmet minns. (3.4.3) |
| `trophy_on` | av | Troféskåp – Leta efter nya av sig självt (3.4.3) |
| `trophy_hours` | 24 | Troféskåp – Titta med … timmars mellanrum [1–336] (3.4.3) |
| `trophy_tell` | `none` | Troféskåp – Säg till när en sällsynt har kommit: `none` = Aldrig / `own` = Bara spel utan det här programmets hjälp / `all` = Alla spel (3.4.3) |
| `trophy_rare` | 5 | Troféskåp – Sällsynt nog för ett meddelande: upp till … % av spelarna [0.1–50] (3.4.3) |
| `trophy_secret` | på | Troféskåp – Visa texten för dolda prestationer (3.4.3) |
| `trophy_zero` | på | Troféskåp – Räkna prestationer på 0,0 %. Steam skriver 0,0 % även när en prestation är helt ny eller dess siffror är trasiga. (3.4.3) |
| `trophy_per_game` | 0 | Troféskåp – Högst … från varje spel i listan [0–50]. 0 = de 50 mest sällsynta från varje spel. Summorna räknar alltid alla. (3.4.3) |
| `trophy_most` | 0 | Troféskåp – Utelämna spel med fler än … prestationer [0–10000]. 0 = ingen gräns. Vissa spel delar ut tusentals för ingenting. (3.4.3) |
| `trophy_skip` | `[]` | Troféskåp – Utelämna de här spelen. AppID med komma emellan. De räknas varken i listan eller i summorna. (3.4.3) |
| `trophy_days` | 30 | Troféskåp – Läs procentsatserna igen efter … dagar [1–365]. Däremellan tillfrågas bara spel med nya prestationer. Det besparar Steam och dig mycket väntan i ett stort bibliotek. (3.4.3) |
| `trophy_batch` | 50 | Troféskåp – Spel per fråga till Steam [5–100] (3.4.3) |
| `trophy_pause` | 1 | Troféskåp – Paus mellan två frågor, sekunder [0.5–30] (3.4.3) |
| `trophy_desktop` | på | Troféskåp – Meddelande på den här datorn (3.4.3) |
| `trophy_phone` | på | Troféskåp – Meddelande på telefonen (3.4.3) |
| `pile_on` | på | Skamhögen – Håll ett öga på högen. Tittar några gånger om dagen och noterar en gång om dagen hur hög högen är, för diagrammet och meddelandena. Inget frågas av Steam för det. (3.4.4) |
| `pile_touch` | 15 | Skamhögen – Verkligen spelat i mindre än … minuter = aldrig rört [0–600] (3.4.4) |
| `pile_rest` | 60 | Skamhögen – Lämnat liggande efter … dagar utan att spela [1–3650] (3.4.4) |
| `pile_time` | `main` | Skamhögen – Vilken genomspelningstid som räknas: `main` = Berättelsen (rekommenderas) / `extra` = Berättelsen med extrainnehåll / `full` = Allt (100 %). Saknas den används den närmaste andra. Dina egna tider vinner alltid. (3.4.4) |
| `pile_done` | 100 | Skamhögen – Klart från … % av genomspelningstiden [10–500]. Steam talar inte om ifall du såg eftertexterna, så timmarna får duga. Blir ett spel fel anger du det för hand i listan. (3.4.4) |
| `pile_full` | på | Skamhögen – Alla prestationer = bemästrat. Bara om du själv har låst upp dem. Spel där det här programmet låste upp prestationer räknas inte, och inte heller spel du aldrig har spelat. (3.4.4) |
| `pile_guess` | 0 | Skamhögen – Spel utan känd tid: anta … timmar (0 = lämna öppet) [0–1000]. Används för tiden kvar och för ”klart”. Sådana tider märks med ~. (3.4.4) |
| `pile_igdb` | på | Skamhögen – Fråga IGDB om saknade tider. Bara med din egen IGDB-nyckel (gratis), samma som för genomspelningstiderna i biblioteket. Utan den räknas bara sparade och egna tider. (3.4.4) |
| `pile_going` | på | Skamhögen – Spel jag spelar just nu är också i högen (3.4.4) |
| `pile_free` | av | Skamhögen – Räkna gratisspel (3.4.4) |
| `pile_family` | av | Skamhögen – Räkna spel lånade från Steam-familjen (3.4.4) |
| `pile_never` | `[]` | Skamhögen – Inte i högen. AppID, åtskilda med komma: till exempel prestandatester och verktyg. (3.4.4) |
| `pile_order` | `near` | Skamhögen – Vad du kan spela klart härnäst: `near` = Längst kommen först / `short` = Minst tid kvar först / `old` = Den som väntat längst först / `long` = Mest tid kvar först (3.4.4) |
| `pile_next_max` | 0 | Skamhögen – Föreslå bara spel med högst … timmar kvar (0 = valfritt) [0–10000] (3.4.4) |
| `pile_pace` | 0 | Skamhögen – Jag spelar … timmar i veckan (0 = räkna ut det) [0–168]. Räknas ut från din speldagbok, eller från de senaste två veckorna hos Steam medan dagboken är ung. Idlande är inte spelande. (3.4.4) |
| `pile_pace_days` | 30 | Skamhögen – Räkna ut det från de senaste … dagarna [7–365] (3.4.4) |
| `pile_cheer` | av | Skamhögen – Säg till när jag har blivit klar med ett spel (3.4.4) |
| `pile_report` | `none` | Skamhögen – Sammanfatta: `none` = Aldrig / `week` = Varje vecka, på måndag / `month` = Varje månad, den första (3.4.4) |
| `pile_hour` | 9 | Skamhögen – Sammanfattning tidigast kl [0–23] (3.4.4) |
| `pile_desktop` | på | Skamhögen – Meddelande på den här datorn (3.4.4) |
| `pile_phone` | på | Skamhögen – Meddelande på telefonen (3.4.4) |
| `gone_on` | på | Inte längre till salu – Håll koll på butiken av sig självt. Bara då går det att veta vilken dag ett spel försvinner. Det krävs en fråga till Steam per 200 spel, utan nyckel och utan inloggning. (3.4.7) |
| `gone_tell` | `none` | Inte längre till salu – Skicka ett meddelande: `none` = Aldrig / `gone` = När ett spel försvinner / `both` = När ett försvinner eller kommer tillbaka (3.4.7) |
| `gone_order` | `newest` | Inte längre till salu – Listans ordning: `newest` = Senast försvunna kommer först / `name` = Efter namn / `hours` = Mest spelade först (3.4.7) |
| `gone_wishes` | av | Inte längre till salu – Håll koll på min önskelista också. Det som försvinner där kan du inte längre köpa av Steam alls. Sådana spel märks i listan med ett hjärta. (3.4.7) |
| `gone_elsewhere` | på | Inte längre till salu – Kontrollera om det fortfarande säljs i ett annat land. Frågar USA:s butik om de saknade spelen (i USA den brittiska). Det som säljs där listas som ”inte i ditt land”. Ditt eget land är det som är inställt för önskelistan. (3.4.7) |
| `gone_apps` / `gone_tools` | av / av | Inte längre till salu – Program också / Verktyg också (4.0.6) |
| `gone_demos` | av | Inte längre till salu – Demon och testversioner också. De har aldrig varit till salu för sig. När butikssidan är borta avslöjar bara namnet vad det var, till exempel ”Playtest” eller ”Demo”. (4.0.6) |
| `gone_family` | av | Inte längre till salu – Räkna spel lånade från Steam-familjen (3.4.7) |
| `gone_sure` | 12 | Inte längre till salu – Titta en andra gång efter … timmar innan det räknas [0–72]. Steams butik har en dålig dag då och då. 0 = den första titten räknas. (3.4.7) |
| `gone_hours` | 24 | Inte längre till salu – Titta med … timmars mellanrum [6–336] (3.4.7) |
| `gone_batch` | 200 | Inte längre till salu – Spel per fråga till Steam [20–200] (3.4.7) |
| `gone_pause` | 2 | Inte längre till salu – Paus mellan två frågor, sekunder [0.5–30] (3.4.7) |
| `gone_skip` | `[]` | Inte längre till salu – Utelämna de här spelen. AppID med komma emellan. De räknas varken i listan eller i summorna. (3.4.7) |
| `gone_desktop` | på | Inte längre till salu – Meddelande på den här datorn (3.4.7) |
| `gone_phone` | på | Inte längre till salu – Meddelande på telefonen (3.4.7) |
| `addon_on` | på | DLC till dina spel – Håll priserna aktuella av sig självt. En fråga till Steam per 200 spel och per 200 DLC, utan nyckel eller inloggning. (3.4.9) |
| `addon_tell` | `none` | DLC till dina spel – Skicka ett meddelande: `none` = Aldrig / `sale` = När en DLC som saknas är på rea / `new` = När det finns en ny DLC / `both` = Båda (3.4.9) |
| `addon_cut` | 50 | DLC till dina spel – Från den här rabatten i % [1–100] (3.4.9) |
| `addon_max` | 0 | DLC till dina spel – Bara upp till det här priset (0 = valfritt) [0–1000]. I din butiks valuta. Det gäller bara meddelanden, listan visar alltid allt. (3.4.9) |
| `addon_order` | `cut` | DLC till dina spel – Listans ordning: `cut` = Största rabatten först / `price` = Billigast först / `name` = Efter namn / `game` = Efter spel / `newest` = Nyaste släppet först (3.4.9) |
| `addon_games_order` | `near` | DLC till dina spel – Ordning på spelen: `near` = Minst som saknas först / `cost` = Billigast att göra kompletta först / `name` = Efter namn / `hours` = Mest spelade först (3.4.9) |
| `addon_music` | på | DLC till dina spel – Räkna soundtrack (3.4.9) |
| `addon_soon` | av | DLC till dina spel – Visa även annonserade DLC (3.4.9) |
| `addon_off` | av | DLC till dina spel – Visa DLC som inte går att köpa. De räknas aldrig som saknade, för så kan ingen göra ett spel komplett. (3.4.9) |
| `addon_family` | av | DLC till dina spel – Räkna spel lånade från Steam-familjen (3.4.9) |
| `addon_played` | 0 | DLC till dina spel – Bara spel med minst … timmar [0–10000] (3.4.9) |
| `addon_hours` | 24 | DLC till dina spel – Titta med … timmars mellanrum [6–336] (3.4.9) |
| `addon_days` | 7 | DLC till dina spel – Leta efter nya DLC med … dagars mellanrum [1–90] (3.4.9) |
| `addon_batch` | 200 | DLC till dina spel – Spel per fråga till Steam [20–200] (3.4.9) |
| `addon_pause` | 2 | DLC till dina spel – Paus mellan två frågor, sekunder [0.5–30] (3.4.9) |
| `addon_skip` | `[]` | DLC till dina spel – Utelämna de här spelen. AppID för spel eller enstaka DLC, med komma emellan. De räknas varken i listan eller i summorna. (3.4.9) |
| `addon_desktop` | på | DLC till dina spel – Meddelande på den här datorn (3.4.9) |
| `addon_phone` | på | DLC till dina spel – Meddelande på telefonen (3.4.9) |
| `lo_on` | på | Startalternativ – Titta av sig självt. Läser en enda fil på den här datorn. Steam tillfrågas inte. (3.5.0) |
| `lo_auto` | på | Startalternativ – Skriv ändringar så snart Steam är stängt. Av: de väntar tills du trycker på ”Skriv nu”. Steam stängs aldrig för den här sakens skull. (3.5.0) |
| `lo_notice` | på | Startalternativ – Anteckna det som ändras utanför det här programmet. Utan detta går det inte att ta tillbaka något som Steam har glömt. (3.5.0) |
| `lo_order` | `name` | Startalternativ – Listans ordning: `name` = Efter namn / `hours` = Mest spelade först / `changed` = Senast ändrade kommer först (3.5.0) |
| `lo_minutes` | 60 | Startalternativ – Titta med … minuters mellanrum [5–1440] (3.5.0) |
| `lo_wait` | 10 | Startalternativ – Vänta … sekunder efter att Steam har stängts [0–120] (3.5.0) |
| `lo_hints` | på | Startalternativ – Säg till om det som ser ut som ett misstag. Ett öppet citattecken, ett ord två gånger, %command% saknas. Bara tips: vad ett spel förstår vet bara spelet självt. (3.5.0) |
| `lo_tools` | av | Startalternativ – Även det som inte finns i ditt bibliotek. Återbetalade spel och verktyg lämnar ofta kvar sina startalternativ. Steam anger bara deras nummer här. (3.5.0) |
| `lo_keep` | 365 | Startalternativ – Behåll ändringarna i … dagar (0 = för alltid) [0–3650] (3.5.0) |
| `lo_backups` | 10 | Startalternativ – Kopior av Steams fil [1–50]. En görs före varje skrivning. Den äldsta försvinner när det blir fler. (3.5.0) |
| `lo_desktop` | på | Startalternativ – Meddelande på den här datorn (3.5.0) |
| `lo_templates` | `["-novid -nojoy", "-windowed -noborder", "gamemoderun %command%"]` | Startalternativ – Spara som mall (3.5.0) |
| `players_on` | på | Spelarantal – Titta av sig självt. Steam svarar för ett spel per fråga. Ett stort bibliotek frågas därför om i små portioner utspridda över dagen, utan nyckel och utan inloggning. (3.5.2) |
| `players_hours` | 24 | Spelarantal – Titta med … timmars mellanrum [3–336] (3.5.2) |
| `players_tell` | `none` | Spelarantal – Skicka ett meddelande: `none` = Aldrig / `wake` = När ett spel vaknar / `fall` = När ett spel somnar in / `both` = Båda (3.5.2) |
| `players_order` | `most` | Spelarantal – Listans ordning: `most` = Flest spelare först / `least` = Minst antal spelare först / `change` = Största skillnaden först / `name` = Efter namn / `hours` = Mest spelade först (3.5.2) |
| `players_tiny` | 20 | Spelarantal – Nästan ingen: färre än … spelare [2–1000] (3.5.2) |
| `players_big` | 10000 | Spelarantal – Fullt hus: från … spelare [100–1000000] (3.5.2) |
| `players_rise` | 200 | Spelarantal – Vaknar: minst … % fler än vanligt [20–5000] (3.5.2) |
| `players_fall` | 70 | Spelarantal – Somnar in: minst … % färre än vanligt [20–95] (3.5.2) |
| `players_least` | 50 | Spelarantal – … och med minst så här många spelare [1–100000]. Från en spelare till fyra vore annars en rusning på 300 %. (3.5.2) |
| `players_days` | 14 | Spelarantal – Vanligt är mitten av de senaste … dagarna [3–60]. Programmet behöver tre egna dagar innan det kan säga vad som är vanligt för ett spel. (3.5.2) |
| `players_sure` | 3 | Spelarantal – Räknas bara när det fortfarande är så efter … timmar [0–72]. Klockan fyra på morgonen är varje spel tyst. 0 = den första titten räknas. (3.5.2) |
| `players_played` | av | Spelarantal – Bara spel jag har spelat (3.5.2) |
| `players_apps` / `players_tools` / `players_demos` | av / av / av | Spelarantal – Program också / Verktyg också / Demon också (4.0.6) |
| `players_family` | på | Spelarantal – Räkna spel lånade från Steam-familjen (3.5.2) |
| `players_skip` | `[]` | Spelarantal – Utelämna de här spelen. AppID med komma emellan. De räknas varken i listan eller i summorna. (3.5.2) |
| `players_batch` | 200 | Spelarantal – Spel per titt [20–2000]. En titt av sig självt frågar om så här många spel, nästa följer 15 minuter senare. Knappen frågar om alla. (3.5.2) |
| `players_pause` | 1.5 | Spelarantal – Paus mellan två frågor, sekunder [0.5–30] (3.5.2) |
| `players_keep` | 60 | Spelarantal – Behåll varje dags siffror i … dagar [7–365] (3.5.2) |
| `players_desktop` | på | Spelarantal – Meddelande på den här datorn (3.5.2) |
| `players_phone` | på | Spelarantal – Meddelande på telefonen (3.5.2) |
| `cl_on` | på | Sparfiler i Steam Cloud – Håll listan aktuell. Behöver webbinloggningen från gratispaketen och en fråga till Steam varje gång. (3.5.3) |
| `cl_days` | 3 | Sparfiler i Steam Cloud – Titta med … dagars mellanrum [1–90] (3.5.3) |
| `cl_copy` | av | Sparfiler i Steam Cloud – Kopiera nya och ändrade filer av sig självt. Första gången kan det ta en stund: varje spel kostar en fråga, varje fil en hämtning. (3.5.3) |
| `cl_dir` | `""` | Sparfiler i Steam Cloud – Mapp för kopiorna. Tomt = ”Steam-Cloud” i dina dokument. Varje spel får en egen mapp. (3.5.3) |
| `cl_scope` | `all` | Sparfiler i Steam Cloud – Vilka spel: `all` = Alla med filer i molnet / `only` = Bara dem i listan / `except` = Alla utom dem i listan / `absent` = Bara spel som inte är installerade på den här datorn (3.5.3) |
| `cl_games` | `[]` | Sparfiler i Steam Cloud – Lista över spel (AppID). Tal med komma emellan, till exempel 620, 440. AppID står i butikssidans adress. (3.5.3) |
| `cl_hidden` | av | Sparfiler i Steam Cloud – Kopiera även filerna för dolda spel. Deras namn skulle då stå på en mapp som alla kan se. (3.5.3) |
| `cl_keep` | 3 | Sparfiler i Steam Cloud – Äldre versioner av varje fil att behålla [0–50]. De ligger i spelets mapp ”_old”. 0 = den nya versionen ersätter den gamla. (3.5.3) |
| `cl_recheck` | 14 | Sparfiler i Steam Cloud – Titta i varje spel igen efter … dagar [1–365]. Steams lista visar bara antalet och den avrundade storleken. En fil som ändrats utan att växa hittas på det här sättet. (3.5.3) |
| `cl_file_mb` | 500 | Sparfiler i Steam Cloud – Utelämna filer större än … MB [1–10000] (3.5.3) |
| `cl_free_mb` | 1000 | Sparfiler i Steam Cloud – Lämna minst … MB ledigt på enheten (0 = kontrollera inte) [0–1000000] (3.5.3) |
| `cl_pause` | 1 | Sparfiler i Steam Cloud – Paus mellan två frågor, sekunder [0.5–30] (3.5.3) |
| `cl_order` | `size` | Sparfiler i Steam Cloud – Listans ordning: `size` = Störst först / `name` = Efter namn / `files` = Flest filer först / `copied` = Senast kopierade först (3.5.3) |
| `cl_tell` | `trouble` | Sparfiler i Steam Cloud – Meddelanden om kopierade filer: `trouble` = Bara när något gick fel / `all` = Varje gång något har kopierats / `none` = Aldrig (3.5.3) |
| `cl_desktop` | på | Sparfiler i Steam Cloud – Meddelande på den här datorn (3.5.3) |
| `cl_phone` | på | Sparfiler i Steam Cloud – Meddelande på telefonen (3.5.3) |
| `jot_tell` | `none` | Spelanteckningar – Påminn mig: `none` = Aldrig / `start` = När ett spel startar / `stop` = När ett spel slutar / `both` = Båda. När ett spel startar visas dess anteckning, vid slutet får du frågan var du slutade. Spel som det här programmet idlar räknas inte. (3.5.5) |
| `jot_scale` | `stars` | Spelanteckningar – Betyg som: `stars` = Fem stjärnor, även halva / `ten` = 1 till 10 / `hundred` = 1 till 100 (3.5.5) |
| `jot_order` | `changed` | Spelanteckningar – Listans ordning: `changed` = Senast ändrade först / `name` = Efter namn / `rating` = Bästa betyget först / `hours` = Mest spelade först (3.5.5) |
| `jot_pinned` | av | Spelanteckningar – Påminn bara om fästa spel (3.5.5) |
| `jot_known` | av | Spelanteckningar – Fråga vid slutet bara när spelet redan har en anteckning (3.5.5) |
| `jot_after` | 10 | Spelanteckningar – Fråga först efter så här många minuters spelande [0–600] (3.5.5) |
| `jot_again` | 60 | Spelanteckningar – Visa samma anteckning igen tidigast efter … minuter [0–1440] (3.5.5) |
| `jot_show` | 300 | Spelanteckningar – Tecken av anteckningen i ett meddelande [20–1000] (3.5.5) |
| `jot_never` | `[]` | Spelanteckningar – Påminn aldrig om de här spelen (AppID med komma emellan) (3.5.5) |
| `jot_desktop` | på | Spelanteckningar – Meddelande på den här datorn (3.5.5) |
| `jot_phone` | av | Spelanteckningar – Meddelande på telefonen. Meddelandet nämner spelet och säger att det finns en anteckning. Det du skrev står inte i det. (3.5.5) |
| `shops_on` | av | Spel från andra butiker – Läs listorna av sig självt. Behövs bara för meddelanden. Utan det läses filerna när du öppnar sidan. (3.5.6) |
| `shops_hours` | 24 | Spel från andra butiker – Titta med … timmars mellanrum [1–336] (3.5.6) |
| `shops_tell` | `none` | Spel från andra butiker – Skicka ett meddelande: `none` = Aldrig / `double` = När jag äger ett spel dubbelt / `wish` = När jag redan äger en önskning någon annanstans / `both` = Båda (3.5.6) |
| `shops_order` | `name` | Spel från andra butiker – Listans ordning: `name` = Efter namn / `shop` = Efter butik / `hours` = Mest spelade först (3.5.6) |
| `shops_epic` | på | Spel från andra butiker – Epic Games Launcher. Känner till dina installerade spel, och oftast även resten av ditt Epic-bibliotek. (3.5.6) |
| `shops_galaxy` | på | Spel från andra butiker – GOG Galaxy (3.5.6) |
| `shops_linked` | på | Spel från andra butiker – Även det som är länkat till GOG Galaxy. Har du länkat Epic, Xbox, Ubisoft eller andra i Galaxy listas även deras spel. Steam utelämnas. (3.5.6) |
| `shops_heroic` | på | Spel från andra butiker – Heroic Games Launcher. Känner till Epic, GOG och Amazon, även på Linux och Mac. (3.5.6) |
| `shops_amazon` | på | Spel från andra butiker – Amazon Games (3.5.6) |
| `shops_loose` | på | Spel från andra butiker – Bortse från utgåvan vid jämförelsen. ”Ultimate Edition” eller ”GOTY” efter ett namn räknas inte. Sådana träffar märks med ”troligen”. Remastrar förblir egna spel. (3.5.6) |
| `shops_family` | av | Spel från andra butiker – Räkna spel lånade från Steam-familjen (3.5.6) |
| `shops_wishes` | på | Spel från andra butiker – Jämför med min Steam-önskelista. Använder önskelistan som programmet senast läste den, så Steam tillfrågas inte för det här. (3.5.6) |
| `shops_apart` | `[]` | Spel från andra butiker – Jämför aldrig de här spelen. Namn med komma emellan, för spel som bara råkar heta likadant. Ett högerklick i listan gör samma sak. (3.5.6) |
| `shops_desktop` | på | Spel från andra butiker – Meddelande på den här datorn (3.5.6) |
| `shops_phone` | på | Spel från andra butiker – Meddelande på telefonen (3.5.6) |
| `comp_on` | på | Program för dina spel – Starta och stäng programmen av sig själva. Av: ingenting startar längre. Det som är öppet just nu stängs ändå efter spelet. (3.5.8) |
| `comp_linger` | 15 | Program för dina spel – Vänta efter spelet (sekunder) [0–600]. Ett spel som kraschar eller startar igen inom den här tiden stänger inte programmen. (3.5.8) |
| `comp_grace` | 10 | Program för dina spel – Tid för att stänga (sekunder) [1–120]. Därefter räknas det som inte stängt. Med våld bara där du har valt det för programmet. (3.5.8) |
| `comp_keep` | 100 | Program för dina spel – Poster i historiken (0 = inga) [0–1000] (3.5.8) |
| `comp_tell` | `trouble` | Program för dina spel – Skicka ett meddelande: `none` = Aldrig / `trouble` = Bara när något går fel / `all` = Varje start och varje avslut (3.5.8) |
| `comp_never` | `[]` | Program för dina spel – Spel som aldrig startar ett program (AppID med komma emellan) (3.5.8) |
| `comp_desktop` | på | Program för dina spel – Meddelande på den här datorn (3.5.8) |
| `comp_phone` | av | Program för dina spel – Meddelande på telefonen (3.5.8) |
| `mods_on` | på | Workshop-moddar – Håll koll på mina moddar. En fråga till Steam per 100 moddar, utan nyckel och utan inloggning. (3.5.9) |
| `mods_hours` | 12 | Workshop-moddar – Titta med … timmars mellanrum [1–336] (3.5.9) |
| `mods_fresh` | 14 | Workshop-moddar – Räknas som nyligen uppdaterad i … dagar [1–365] (3.5.9) |
| `mods_sure` | 6 | Workshop-moddar – Rapportera en försvunnen mod först efter … timmar [0–72]. Då måste en andra titt säga samma sak. Vissa skapare döljer bara en mod en stund medan de arbetar med den. (3.5.9) |
| `mods_skip` | `[]` | Workshop-moddar – Utelämna moddarna till de här spelen. Tal med komma emellan, till exempel 620, 440. AppID står i butikssidans adress. (3.5.9) |
| `mods_copy` | av | Workshop-moddar – Kopiera nya och ändrade moddar av sig självt. Behöver lika mycket plats till som moddarna själva. Listan visar hur mycket det är. (3.5.9) |
| `mods_dir` | `` | Workshop-moddar – Mapp för kopiorna. Tomt = ”Steam-Workshop” i dina dokument. I den en mapp för varje spel, och i den en för varje mod. (3.5.9) |
| `mods_scope` | `all` | Workshop-moddar – Kopiera moddarna till vilka spel: `all` = Alla spel med moddar / `only` = Bara dem i listan / `except` = Alla utom dem i listan (3.5.9) |
| `mods_games` | `[]` | Workshop-moddar – Lista över spel (AppID). Tal med komma emellan, till exempel 620, 440. AppID står i butikssidans adress. (3.5.9) |
| `mods_gone_only` | av | Workshop-moddar – Kopiera bara moddar som har försvunnit. Sparar mycket plats, men Steam kan hinna före och radera filerna innan programmet märker det. (3.5.9) |
| `mods_hidden` | av | Workshop-moddar – Kopiera även moddarna till dolda spel. Deras namn skulle då stå på en mapp som alla kan se. (3.5.9) |
| `mods_keep` | 1 | Workshop-moddar – Äldre versioner av varje mod att behålla [0–20]. De ligger i spelets mapp ”_old”: vägen tillbaka när en uppdatering förstör din sparfil. 0 = den nya versionen ersätter den gamla. (3.5.9) |
| `mods_item_mb` | 5000 | Workshop-moddar – Utelämna moddar större än … MB [1–200000] (3.5.9) |
| `mods_free_mb` | 5000 | Workshop-moddar – Lämna minst … MB ledigt på enheten (0 = kontrollera inte) [0–1000000] (3.5.9) |
| `mods_order` | `state` | Workshop-moddar – Listans ordning: `state` = Det som behöver uppmärksamhet först / `changed` = Senast ändrade först / `name` = Efter namn / `game` = Efter spel / `size` = Störst först (3.5.9) |
| `mods_tell` | `none` | Workshop-moddar – Meddelanden om moddar: `none` = Aldrig / `gone` = Bara när en har försvunnit / `update` = Bara om uppdateringar / `both` = Om båda (3.5.9) |
| `mods_desktop` | på | Workshop-moddar – Meddelande på den här datorn (3.5.9) |
| `mods_phone` | på | Workshop-moddar – Meddelande på telefonen (3.5.9) |
| `dl_on` | på | Steam-hämtningar – Håll ett öga på Steams hämtningar. Läser det som Steam ändå skriver på den här datorn och för en lista över det som blivit klart. Ingenting frågas hos Steam på nätet för det. (3.4.6) |
| `dl_yield` | av | Steam-hämtningar – Idlandet lämnar plats för hämtningar. Bara när Steam håller tillbaka en hämtning för att något idlas. Speltid, prestationer och samlarkort pausar tills allt är hämtat och fortsätter sedan av sig själva. Om du tillåter hämtningar under spel i Steam behövs det här inte. (3.4.6) |
| `dl_power` | `wait` | Steam-hämtningar – Hämtningar och datorns sömn: `off` = Har inget med varandra att göra / `wait` = Datorn hålls vaken tills allt är hämtat (rekommenderas) / `alone` = … och enbart hämtningar kan stänga av den efteråt. Vad som händer på slutet bestämmer du under ”Datorns viloläge”; så länge inget är valt där hålls datorn bara vaken. Hämtningar som du pausat eller som Steam har planerat till senare räknas inte. (3.4.6) |
| `dl_tell` | `none` | Steam-hämtningar – Säg till när något är klart: `none` = Aldrig / `each` = Varje spel / `all` = En gång, när allt är på plats (3.4.6) |
| `dl_held` | av | Steam-hämtningar – Säg till när Steam håller tillbaka en hämtning (3.4.6) |
| `dl_unit` | `bytes` | Steam-hämtningar – Visa hastigheten i: `bytes` = MB/s / `bits` = Mbit/s (3.4.6) |
| `dl_held_after` | 10 | Steam-hämtningar – Agera när den hållits tillbaka i … minuter [1–1440] (3.4.6) |
| `dl_yield_max` | 120 | Steam-hämtningar – Lämna plats i högst … minuter [5–1440]. Därefter fortsätter idlandet, och det lämnar plats igen först för en annan hämtning. Om ingenting hämtas trots att det lämnat plats fortsätter det efter 15 minuter. (3.4.6) |
| `dl_yield_from` | 0 | Steam-hämtningar – Lämna plats bara från kl [0–23] (3.4.6) |
| `dl_yield_to` | 0 | Steam-hämtningar – … till kl [0–23]. Samma klockslag två gånger betyder hela dagen. (3.4.6) |
| `dl_every` | 15 | Steam-hämtningar – Medan något är öppet: titta med … sekunders mellanrum [5–600] (3.4.6) |
| `dl_calm` | 60 | Steam-hämtningar – Annars: titta med … sekunders mellanrum [10–3600] (3.4.6) |
| `dl_min_mb` | 0 | Steam-hämtningar – Säg till först från … MB [0–1000000] (3.4.6) |
| `dl_tools` | av | Steam-hämtningar – Räkna Steams egna verktyg (Proton, redistributables) (3.4.6) |
| `dl_never` | `[]` | Steam-hämtningar – Ignorera de här spelen. AppID, åtskilda med komma. De varken visas eller meddelas, och idlandet lämnar inte plats för dem. (3.4.6) |
| `dl_keep` | 365 | Steam-hämtningar – Behåll listan i … dagar (0 = för alltid) [0–3650] (3.4.6) |
| `dl_desktop` | på | Steam-hämtningar – Meddelande på den här datorn (3.4.6) |
| `dl_phone` | på | Steam-hämtningar – Meddelande på telefonen (3.4.6) |
| `savegame_ludusavi`, `savegame_ludusavi_scope`, `_save` / `_config` / `_untagged` / `_other_os` / `_proton` / `_registry` / `_cloud`, `_max_files` / `_max_mb`, `_extra_roots`, `_url` | true, library, true/true/true/false/true/true/true, 20000/4096, [], "" | sparfiler (Ludusavi, 1.3.9) |
| `savegame_nonsteam` | true | Leta även efter deras sparfiler (rekommenderas) (2.5.5) |
| `savegame_nonsteam_shortcuts` | true | Spel du själv har lagt till i Steam (2.5.5) |
| `savegame_nonsteam_hidden` | true | Även de som är dolda i Steam (2.5.5) |
| `savegame_nonsteam_unknown` | true | Lista dem även om ingen sparplats är känd (2.5.5) |
| `savegame_nonsteam_match` | mapp | Hitta i databasen (2.5.5) |
| `savegame_nonsteam_steam_places` | false | Kontrollera även platser som bara är avsedda för Steam-versionen (2.5.5) |
| `savegame_nonsteam_folders` | [] | Mappar med andra spel (åtskilda med ;) (2.5.5) |
| `savegame_own_games` | [] | Egna spel (2.5.5) |
| `savegame_registry_machine` | true | Även nycklar för alla datorns användare (att återställa dem kräver administratörsrättigheter) (2.5.5) |
| `savegame_registry_mode` | merge | Vid återställning (2.5.5) |
| `savegame_registry_max_kb` | 10240 | Säkerhetsbroms – högst KB per spel (2.5.5) |
| `save_editor_backup` / `_backup_keep` / `_full_backup`, `_confirm`, `_keep_types`, `_check_changed`, `_decompress`, `_hex_fallback`, `_max_mb`, `_sqlite_rows`, `_case` / `_regex` / `_keys` / `_values` / `_whole`, `_hex_width`, `_endian`, `_json_indent`, `_encoding`, `_registry`, `_list_all`, `_format_map` | true / 20 / false, true, true, true, true, true, 64, 5000, false/false/true/true/false, 16, little, auto, auto, true, false, "" | sparfilsredigerare (1.4.1) |
| `savetab_show`, `_autoscan`, `_extra`, `_backups`, `_sort`, `_double` | all, true, true, true, name, edit | 💾 Sparfiler (1.4.7) |
| `cheats_prefer`, `_only_library`, `_confirm`, `_verify`, `_clamp`, `_check_running`, `_group_digits`, `_mod_updates`, `_own_file` | true, false, true, true, true, true, true, true, "" | Sparfiler i klartext, fuskmeny och moddar (1.5.7) |
| `collections_rules` / `collections_prefix` | `tag`, `playtime` / `SIA · ` | ordna samlingar |
| `collections_auto_rules` | [] | egna automatiska regler för samlingar (1.5.3) |
| `collections_min_size` | 2 | minsta samling för de inbyggda reglerna (1.5.3) |
| `store_search_facts_limit` | 200 | spel som frågas per klick på ”Läs in genomspelningstider och ProtonDB” i butikssökningen (1.9.0) |
| `proton_cache_days` | 30 | dagar tills ProtonDB frågas igen om ett spel (1.9.0) |
| `proton_pause_ms` | 300 | paus mellan två frågor till ProtonDB i millisekunder (1.9.0) |
| `bundles_auto` | på | Uppdatera automatiskt när listan är för gammal (2.1.1) |
| `bundles_cache_hours` | 24 | För gammal efter (timmar) (2.1.1) |
| `bundles_full_days` | 14 | Gå igenom alla nummer igen efter (dagar) (2.1.1) |
| `bundles_pause_ms` | 500 | Paus mellan frågor (ms) (2.1.1) |
| `bundles_limit` | 5000 | Högst så många rader visas (0 = alla, rekommenderat 5000) (2.1.1) |
| `bundles_double` | butik | Dubbelklick (2.1.1) |
| `cart_max_items` | 50 | Högst per klick (2.1.1) |
| `cart_batch` | 10 | Skickas tillsammans (2.1.1) |
| `cart_pause_ms` | 1000 | Paus mellan två omgångar (ms) (2.1.1) |
| `cart_confirm` | på | Visa först listan med dagens priser (2.1.1) |
| `cart_warn_total` | 50 | Fråga en gång till över (€, 0 = aldrig) (2.1.1) |
| `cart_unmark` | på | Ta bort markeringarna efteråt (2.1.1) |
| `cart_open` | browser | Efteråt (2.1.1) |
| `pkgs_on` | av | Cacha hela paketkatalogen (2.1.9) |
| `pkgs_scope` | dolda | Hur mycket (2.1.9) |
| `pkgs_stream` | på | Uppdatera ändrade paket från Steams ändringslista (2.1.9) |
| `pkgs_minutes` | 5 | Titta på ändringslistan med mellanrum på (minuter) (2.1.9) |
| `pkgs_full_days` | 30 | Gå igenom allt igen efter (dagar) (2.1.9) |
| `pkgs_recent` | 100000 | Nyaste paketnumren i den korta körningen (2.1.9) |
| `pkgs_pause_ms` | 500 | Paus mellan frågor (ms) (2.1.9) |
| `pkgs_single` | av | Visa även paket med ett enda spel i paketsökningen (2.1.9) |
| `mkt_on` | av | Behåll hela Steam-marknaden i cachen (2.3.8) |
| `mkt_scope` | alla | Vad som läses in (2.3.8) |
| `mkt_auto` | på | Uppdatera automatiskt (2.3.8) |
| `mkt_days` | 7 | Uppdatera med mellanrum på (dagar) (2.3.8) |
| `mkt_pause` | 5 | Paus mellan två frågor (sekunder) (2.3.8) |
| `mkt_rest_minutes` | 5 | Paus efter ”för många förfrågningar” (minuter, fördubblas varje gång) (2.3.8) |
| `mkt_only` | "" | Bara de här spelen (AppID) (2.3.8) |
| `mkt_skip` | "" | Utelämna de här spelen (AppID) (2.3.8) |
| `mkt_points` | 60 | Tidigare priser att behålla per föremål (2.3.8) |
| `mkt_results` | 1000 | Högst så många träffar visar en sökning (2.3.8) |
| `mkt_convert` | på | Räkna om priserna till min valuta (2.3.8) |
| `mh_on` | av | Läs in varje föremåls prishistorik (2.4.4) |
| `mh_scope` | alla | Vad som läses in (2.4.4) |
| `mh_own_first` | på | Mina egna föremål före allt annat (2.4.4) |
| `mh_order` | annonser | Vad som kommer först (2.4.4) |
| `mh_days` | 0 | Fråga Steam om en historik igen (2.4.4) |
| `mh_keep_days` | 0 | Hur mycket historik som behålls (2.4.4) |
| `mh_min_offers` | 0 | Bara föremål med minst så här många erbjudanden (2.4.4) |
| `mh_min_price` | 0.0 | Bara föremål från det här priset (US-dollar) (2.4.4) |
| `mh_only` | "" | Bara de här spelen (AppID) (2.4.4) |
| `mh_skip` | "" | Utelämna de här spelen (AppID) (2.4.4) |
| `mh_pause` | 8 | Paus mellan två frågor (sekunder) (2.4.4) |
| `mh_adapt` | på | Gå långsammare av sig självt efter ”för många förfrågningar” (2.4.4) |
| `mh_rest_minutes` | 5 | Paus efter ”för många förfrågningar” (minuter, fördubblas varje gång) (2.4.4) |
| `mh_cap_gb` | 10 | Den här filen får växa till högst (GB) (2.4.4) |
| `mh_min_free_gb` | 5 | Lämna alltid så här mycket ledigt på enheten (GB) (2.4.4) |
| `swap_need` | saknas | Byt kort – Du får (2.6.5) |
| `swap_fair` | saknas | Byt kort – Den andra personen får (2.6.5) |
| `swap_keep` | 1 | Byt kort – Så många av varje kort behåller du (2.6.5) |
| `swap_max` | 20 | Byt kort – Högst så många byten per erbjudande (0 = alla) (2.6.5) |
| `swap_foil` | på | Byt kort – Byt även foliekort (folie bara mot folie) (2.6.5) |
| `swap_skip_full` | på | Byt kort – Utelämna märken som redan är på högsta nivån (2.6.5) |
| `swap_keep_theirs` | 1 | Byt kort – Så många av varje kort behåller den andra personen (2.6.5) |
| `swap_max_loss` | 0.0 | Byt kort – Ditt kort får vara värt högst så mycket mer (0 = hur mycket som helst) (2.6.5) |
| `swap_skip_games` | – | Byt kort – Hoppa över de här spelen (AppID) (2.6.5) |
| `swap_remember_days` | 3 | Byt kort – Lägg undan korten i ett öppnat erbjudande i så många dagar (0 = nej) (2.6.5) |
| `swap_most` | 50 | Byt kort – Högst så många personer per sökning (0 = alla) (2.6.5) |
| `swap_pause` | 8 | Byt kort – Paus mellan två frågor (sekunder) (2.6.5) |
| `swap_login` | av | Byt kort – Läs med din egen inloggning (visar även förråd som bara är öppna för vänner) (2.6.5) |
| `swap_fill` | på | Byt kort – Nämn korten i länken till bytessidan (2.6.5) |
| `swap_only` | av | Byt kort – Lista bara personer med passande byten (2.6.5) |
| `swap_hours` | 12 | Byt kort – Vänners kort räknas som aktuella i så många timmar (2.6.5) |
| `swap_people` | [] | Byt kort – Lägg till person (2.6.5) |
| `swap_hidden` | [] | Byt kort – Fråga aldrig den här personen (2.6.5) |
| `buy_goal` | `set` | Köp kort som saknas – Mål: `set` = gör klart varje set en gång / `level` = upp till vald märkesnivå (4.0.1) |
| `buy_level` | 5 | Köp kort som saknas – Samla kort upp till den här märkesnivån [1–5] (3.2.7) |
| `buy_foil` | av | Köp kort som saknas – Även foliemärken (dyrt) (3.2.7) |
| `buy_min_have` | 1 | Köp kort som saknas – Bara set med minst så här många olika kort (0 = även set du aldrig börjat på) [0–20] (3.2.7) |
| `buy_min_share` | 0 | Köp kort som saknas – Bara set som är kompletta till minst den här procenten [0–100] (3.2.7) |
| `buy_min_hours` | 0 | Köp kort som saknas – Bara spel med minst så här många timmar [0–100000] (3.2.7) |
| `buy_max_sets` | 10 | Köp kort som saknas – Så här många set på en gång (0 = alla) [0–500] (3.2.7) |
| `buy_order` | `fewest` | Köp kort som saknas – Vilka set som kommer först: `fewest` = minst antal kort som saknas / `cheap` = billigast / `played` = mest spelade först / `name` = efter namn (3.2.7) |
| `buy_max_card` | 0 | Köp kort som saknas – Utelämna set med ett kort som är dyrare än så här (0 = ingen gräns) [0–1000] (3.2.7) |
| `buy_max_set` | 0 | Köp kort som saknas – Utelämna set som totalt kostar mer än så här (0 = ingen gräns) [0–10000] (3.2.7) |
| `buy_budget` | 0 | Köp kort som saknas – Överskrid inte det här beloppet på en gång (0 = ingen gräns) [0–100000] (3.2.7) |
| `buy_skip_drops` | av | Köp kort som saknas – Utelämna spel som fortfarande ger kort gratis (3.2.7) |
| `buy_skip_games` | – | Köp kort som saknas – Hoppa över de här spelen (AppID) (3.2.7) |
| `buy_again_days` | 1 | Köp kort som saknas – Föreslå inte ett set igen så här många dagar efter att det öppnats hos Steam [0–60] (3.2.7) |
| `buy_per_page` | 15 | Köp kort som saknas – Olika kort på en Steam-sida [1–100] (3.2.7) |
| `buy_open` | på | Köp kort som saknas – Läs det som är för gammalt när sidan öppnas (3.2.7) |
| `buy_pause` | 3 | Köp kort som saknas – Paus mellan två frågor (sekunder) [1–60] (3.2.7) |
| `buy_hours` | 6 | Köp kort som saknas – Kort och priser räknas som aktuella i så här många timmar [1–720] (3.2.7) |
| `buy_all` | på | Köp kort som saknas – Läs in priserna på alla set som passar i bakgrunden, lite i taget (3.9.8) |
| `buy_all_pause` | 8 | Köp kort som saknas – Paus mellan två frågor i bakgrunden (sekunder) [3–120] (3.9.8) |
| `buy_all_days` | 7 | Köp kort som saknas – Läs in priser i bakgrunden igen efter så här många dagar [1–90] (3.9.8) |
| `fc_by` | `total` | Jämför med vänner – Placeringarna räknar: `total` = alla timmar / `recent` = de senaste två veckorna (3.1.2) |
| `fc_view` | `friends` | Jämför med vänner – Visa först: `friends` = Vänner / `together` = En vän / `games` = Spel för spel (3.1.2) |
| `fc_open` | på | Jämför med vänner – Läs det som är för gammalt när sidan öppnas (3.1.2) |
| `fc_free` | på | Jämför med vänner – Räkna gratisspel som har spelats (3.1.2) |
| `fc_private` | på | Jämför med vänner – Lista även vänner utan synliga timmar (3.1.2) |
| `fc_played` | av | Jämför med vänner – Bara spel som båda har spelat (3.1.2) |
| `fc_min_hours` | 0 | Jämför med vänner – Spel: bara från så här många timmar (0 = alla) [0–10000] (3.1.2) |
| `fc_skip_games` | – | Jämför med vänner – Hoppa över de här spelen (AppID) (3.1.2) |
| `fc_most` | 0 | Jämför med vänner – Högst så här många vänner på en gång (0 = alla) [0–2000] (3.1.2) |
| `fc_pause` | 1 | Jämför med vänner – Paus mellan två frågor (sekunder) [0–60] (3.1.2) |
| `fc_hours` | 24 | Jämför med vänner – Vänners timmar räknas som aktuella i så här många timmar [1–720] (3.1.2) |
| `fc_hidden` | [] | Jämför med vänner – Fråga aldrig den här personen (3.1.2) |
| `ng_kind` | `any` | Spelkväll – Vad det kan: `any` = Alla flerspelarspel / `online` = Online / `coop` = Tillsammans (co-op) / `versus` = Mot varandra / `couch` = I samma soffa / `lan` = I ett lokalt nätverk (3.6.7) |
| `ng_show` | `any` | Spelkväll – Vem som har det: `any` = Allt som fungerar / `all` = Alla har det / `share` = Ett exemplar räcker / `buy` = Någon saknar det (3.6.7) |
| `ng_sort` | `played` | Spelkväll – Ordning: `played` = Flest timmar tillsammans / `fresh` = Knappt spelade först / `liked` = Bästa recensionerna först / `name` = Efter namn / `price` = Billigast först (3.6.7) |
| `ng_played` | `any` | Spelkväll – Spelat hittills: `any` = Nya och kända / `new` = Nytt för alla / `known` = Alla känner till det (3.6.7) |
| `ng_missing` | 1 | Spelkväll – Föreslå köp när högst så här många saknar spelet (0 = aldrig) [0–10] (3.6.7) |
| `ng_price` | 0 | Spelkväll – Föreslå köp upp till det här priset per person (0 = valfritt pris) [0–500] (3.6.7) |
| `ng_reviews` | 0 | Spelkväll – Recensioner: minst så här många procent positiva (0 = valfritt) [0–100] (3.6.7) |
| `ng_share` | på | Spelkväll – Räkna spel med Remote Play Together, där ett exemplar räcker (3.6.7) |
| `ng_free` | på | Spelkväll – Visa gratisspel som någon fortfarande måste lägga till (3.6.7) |
| `ng_most` | 2000 | Spelkväll – Fråga butiken om högst så här många spel [100–20000] (3.6.7) |
| `ng_open` | på | Spelkväll – Läs det som saknas så snart gruppen ändras (3.6.7) |
| `ng_names` | på | Spelkväll – Ange i den kopierade texten vem som saknar ett spel (3.6.7) |
| `ng_skip` | – | Spelkväll – Hoppa över de här spelen (AppID) (3.6.7) |
| `ng_hours` | 24 | Spelkväll – Det butiken sade gäller i så här många timmar [1–168] (3.6.7) |
| `fa_by` | `unlocked` | Jämför prestationer – Placeringarna räknar: `unlocked` = upplåsta prestationer / `perfect` = spel på 100 % / `average` = genomsnittligt framsteg (3.2.6) |
| `fa_view` | `friends` | Jämför prestationer – Visa först: `friends` = Vänner / `together` = En vän / `games` = Spel för spel (3.2.6) |
| `fa_show` | `all` | Jämför prestationer – Visa från en vän: `all` = alla spel / `theirs` = din vän har fler / `mine` = du har fler (3.2.6) |
| `fa_open` | på | Jämför prestationer – Läs det som är för gammalt när sidan öppnas (3.2.6) |
| `fa_secret` | av | Jämför prestationer – Visa texten för dolda prestationer (3.2.6) |
| `fa_started` | av | Jämför prestationer – Bara spel som båda har börjat på (3.2.6) |
| `fa_min_total` | 0 | Jämför prestationer – Spel: bara från så här många prestationer (0 = alla) [0–5000] (3.2.6) |
| `fa_unplayed` | av | Jämför prestationer – Fråga även om spel utan speltid (fler frågor till Steam) (3.2.6) |
| `fa_most` | 0 | Jämför prestationer – Högst så här många vänner på en gång (0 = alla) [0–2000] (3.2.6) |
| `fa_pause` | 1 | Jämför prestationer – Paus mellan två frågor (sekunder) [0–60] (3.2.6) |
| `fa_single` | 50 | Jämför prestationer – Om Steam bara svarar spel för spel: fråga om högst så här många spel per vän (0 = inga) [0–500] (3.2.6) |
| `fa_hours` | 72 | Jämför prestationer – Vänners prestationer räknas som aktuella i så här många timmar [1–720] (3.2.6) |
| `boom_timer_seconds` | 120 | Självförstöringsläge – Säkerhetstimer (sekunder, minst 120) (2.6.6) |
| `boom_what` | `idle` | Självförstöringsläge – Typ av självförstöring. ”På riktigt” betyder: Steam startar spelet som om du hade klickat på Spela. Program, verktyg och spel som fortfarande behöver en uppdatering hålls utanför, liksom allt som skydden håller borta. Spel som körs via en annan startare kan du behöva stänga själv. `idle` = Hela biblioteket idlar / `real` = Alla installerade spel på riktigt / `both` = Båda: installerade på riktigt, resten idlar (3.0.2) |
| `boom_phone` | av | Självförstöringsläge – Telefoner får starta det här läget. Av (rekommenderas): ingen telefon kan starta det, inte ens en administratörstelefon. Att stoppa fungerar alltid. Den här brytaren kan bara ändras här på datorn. (3.0.2) |
| `boom_real_pause` | 5.0 | Självförstöringsläge – Riktiga spel: paus mellan två (sekunder) (3.0.2) |
| `boom_real_max` | 0 | Självförstöringsläge – Riktiga spel: högst (0 = alla) (3.0.2) |
| `boom_real_grace` | 10 | Självförstöringsläge – Riktiga spel: tid att stänga av sig själva (sekunder) (3.0.2) |
| `boom_kinds` | game, free, app, tool, extra, family | Självförstöringsläge – Vad som startar (2.6.6) |
| `boom_excluded` | av | Självförstöringsläge – Starta även undantagna spel (2.6.6) |
| `boom_wave` | 10 | Självförstöringsläge – Spel per våg (2.6.6) |
| `boom_wave_pause` | 1.0 | Självförstöringsläge – Paus mellan två vågor (sekunder) (2.6.6) |
| `boom_minutes` | 0 | Självförstöringsläge – Avsluta efter (minuter, 0 = tills jag stoppar det) (2.6.6) |
| `boom_min_free_mb` | 0 | Självförstöringsläge – Nödbroms: avsluta under (MB ledigt minne, 0 = av) (2.6.6) |
| `boom_low_priority` | på | Självförstöringsläge – Låt Windows och loggen få processorn först (2.6.6) |
| `boom_resume` | på | Självförstöringsläge – Fortsätt efteråt med det som kördes innan (2.6.6) |
| `boom_backup` | på | Självförstöringsläge – Säkerhetskopiera inställningar och databaser före starten (2.6.6) |
| `boom_beat_seconds` | 1.0 | Självförstöringsläge – Kraschlogg: anteckna läget med så här många sekunders mellanrum (2.6.6) |
| `boom_keep_logs` | 10 | Självförstöringsläge – Kraschloggar att behålla (2.6.6) |
| `mw_on` | på | Prisalarm – Kontrollera priserna på bevakningslistan (rekommenderas) (2.6.1) |
| `mw_minutes` | 30 | Prisalarm – Kontrollera med … minuters mellanrum (2.6.1) |
| `mw_desktop` | på | Prisalarm – Meddelande på den här datorn (2.6.1) |
| `mw_phone` | på | Prisalarm – Meddelande på telefonen (2.6.1) |
| `mw_quiet` | av | Prisalarm – Tysta timmar: inget alarm under den här tiden (2.6.1) |
| `mw_quiet_from` | 22 | Prisalarm – Tyst från (klockan) (2.6.1) |
| `mw_quiet_to` | 8 | Prisalarm – Tyst till (klockan) (2.6.1) |
| `mw_quiet_do` | senare | Prisalarm – Alarm från de tysta timmarna (2.6.1) |
| `mw_new_drop` | 10 | Prisalarm – Säg till när det faller med … % (0 = nej) (2.6.1) |
| `mw_new_rise` | 0 | Prisalarm – Säg till när det stiger med … % (0 = nej) (2.6.1) |
| `mw_new_days` | 7 | Prisalarm – Ändringen räknas inom (2.6.1) |
| `mw_new_once` | av | Prisalarm – Larma bara en gång, stäng sedan av (2.6.1) |
| `mw_source` | lägsta | Prisalarm – Vilket pris som räknas (2.6.1) |
| `mw_confirm` | 1 | Prisalarm – Larma först efter så här många kontroller i rad (2.6.1) |
| `mw_rearm` | 3 | Prisalarm – Redo att larma igen när priset har gått tillbaka med … % (2.6.1) |
| `mw_more` | 10 | Prisalarm – Larma igen om priset rör sig ytterligare … % (0 = nej) (2.6.1) |
| `mw_repeat_hours` | 0 | Prisalarm – Påminn mig med … timmars mellanrum så länge det varar (0 = nej) (2.6.1) |
| `mw_min_sold` | 0 | Prisalarm – Larma bara om minst så här många såldes på 24 timmar (2.6.1) |
| `mw_pause` | 8 | Prisalarm – Paus mellan två frågor (sekunder) (2.6.1) |
| `mw_adapt` | på | Prisalarm – Gå långsammare av sig självt efter ”för många förfrågningar” (2.6.1) |
| `mw_rest_minutes` | 5 | Prisalarm – Paus efter ”för många förfrågningar” (minuter, fördubblas varje gång) (2.6.1) |
| `mw_log_most` | 200 | Prisalarm – Hur många tidigare alarm som behålls (2.6.1) |
| `cleanup_steam_leftovers` | på | Steam-rester |

## Telefonfjärrkontroll
| Nyckel | Standard | Betydelse |
|---|---|---|
| `remote_enabled` | av | på/Av |
| `remote_port` | 8765 | port |
| `remote_address` (2.2.3) | – | Adress i QR-koden; tomt = den första (hemnätverket) |
| `remote_tls` | på | kryptering |
| `remote_cert_renew` / `remote_cert_every` / `remote_cert_unit` | `start` / 30 / `days` | förnyelse av certifikatet |
| `remote_relay` (2.1.6) | av | Hemma och på språng |
| `remote_relay_url` | – | Brevlådans adress |
| `remote_relay_access` / `remote_relay_key` | – | Brevlådans två nycklar, sparade krypterat |
| `remote_relay_actions` | på | Styra även på språng (av: bara titta) |
| `remote_relay_login` | på | Steam-inloggning även på språng |
| `remote_relay_log` | på | Visa loggen även på språng |
| `remote_phones` (2.5.7) | – | De kopplade telefonerna med sina nycklar och rättigheter, sparade krypterat |
| `remote_new_role` | `control` | Rättigheter för nykopplade telefoner (`read`, `control`) |
| `remote_relay_admin` | på | Administratörstelefoner får hantera telefoner även på språng |
| `remote_control_login` | på | Telefoner med ”Styra” får också logga in på Steam |
| `remote_control_settings` (2.9.8) | på | Telefoner med ”Styra” får ändra programmets inställningar. Sidor om åtkomst, inloggningar och andra tjänster kräver alltid en administratörstelefon. |
| `remote_sync_phones` (3.1.5) | på | Kopplade telefoner som får ändra inställningar delar den här datorns inställningar |
| `remote_friends` (3.2.1) | `all` | Telefoner får se jämförelsen med vänner,: `all` = Alla kopplade telefoner / `control` = Bara telefoner med ”Styra” eller ”Administratör” / `admin` = Bara administratörstelefoner / `off` = Ingen telefon, bara den här datorn. Dina vänners namn och timmar går då från den här datorn till telefonen, alltid via den krypterade linjen. Telefonen sparar inget av det. |
| `remote_friend_achievements` (3.2.6) | `same` | Telefoner får se jämförelsen av prestationer,: `same` = Samma som för timmarna / `all` = Alla kopplade telefoner / `control` = Bara telefoner med ”Styra” eller ”Administratör” / `admin` = Bara administratörstelefoner / `off` = Ingen telefon, bara den här datorn. Dina vänners namn och deras prestationer går då från den här datorn till telefonen, alltid via den krypterade linjen. Steam visar ändå båda för alla, och telefonen sparar inget av det. |
| `remote_night` (3.6.7) | `same` | Telefoner får se spelkvällen,: `same` = Samma som för timmarna / `all` = Alla kopplade telefoner / `control` = Bara telefoner med ”Styra” eller ”Administratör” / `admin` = Bara administratörstelefoner / `off` = Ingen telefon, bara den här datorn. Dina vänners namn och vilka spel de har går då från den här datorn till telefonen, alltid via den krypterade linjen. Steam visar ändå båda för alla, och telefonen sparar inget av det. |
| `remote_paid` (3.3.0) | `admin` | Vilka telefoner som får se de betalda priserna,: `all` = Alla kopplade telefoner / `control` = Bara telefoner med ”Styra” eller ”Administratör” / `admin` = Bara administratörstelefoner / `off` = Ingen telefon, bara den här datorn. Vad du köpte och vad det kostade går då från den här datorn till de telefonerna, bara via den krypterade linjen. Inga betalningsuppgifter läses eller skickas. |
| `remote_wishes` (3.3.3) | `all` | Vilka telefoner som får se önskelistan,: `all` = Alla kopplade telefoner / `control` = Bara telefoner med ”Styra” eller ”Administratör” / `admin` = Bara administratörstelefoner / `off` = Ingen telefon, bara den här datorn. Listan, dess priser och dina önskningar går då från den här datorn till de telefonerna, bara via den krypterade linjen. Att ändra en önskning kräver en telefon som får styra. |
| `remote_saves` (3.3.4) | `all` | Vilka telefoner som får se säkerhetskopiorna av sparfiler,: `all` = Alla kopplade telefoner / `control` = Bara telefoner med ”Styra” eller ”Administratör” / `admin` = Bara administratörstelefoner / `off` = Ingen telefon, bara den här datorn. Bara spelens namn och säkerhetskopiornas datum och storlek går till de telefonerna, aldrig en fil. En telefon som får styra kan även starta en säkerhetskopiering. |
| `remote_level` (3.3.5) | `all` | Vilka telefoner som får se Steam-nivån,: `all` = Alla kopplade telefoner / `control` = Bara telefoner med ”Styra” eller ”Administratör” / `admin` = Bara administratörstelefoner / `off` = Ingen telefon, bara den här datorn. Din nivå, dina XP och den billigaste vägens märken går till de telefonerna. En telefon som får styra kan även låta datorn fråga Steam igen. |
| `remote_steam_check` (3.3.7) | `all` | Telefoner får se Steam-kontrollen: `all` = Alla kopplade telefoner / `control` = Bara telefoner med ”Styra” eller ”Administratör” / `admin` = Bara administratörstelefoner / `off` = Ingen telefon, bara den här datorn. Sidan visar bara vilka svar som är som väntat, aldrig vad som står i dem. |
| `remote_shots` (3.3.8) | `all` | Vilka telefoner som får se hur många skärmbilder det finns,: `all` = Alla kopplade telefoner / `control` = Bara telefoner med ”Styra” eller ”Administratör” / `admin` = Bara administratörstelefoner / `off` = Ingen telefon, bara den här datorn. Bara spelens namn, antal, datum och storlekar går till de telefonerna. En telefon som får styra kan även låta kopiera nya bilder. |
| `remote_shot_pics` (3.3.8) | `off` | Vilka telefoner som får se små bilder av skärmbilderna,: `all` = Alla kopplade telefoner / `control` = Bara telefoner med ”Styra” eller ”Administratör” / `admin` = Bara administratörstelefoner / `off` = Ingen telefon, bara den här datorn. Av tills du slår på det, eftersom skärmbilder kan visa chattar eller namn. Bara Steams lilla förhandsbild skickas, ungefär 200 pixlar bred, via den krypterade linjen, och bara när du öppnar ett spel i appen. Telefonen sparar den inte. |
| `remote_room` (3.4.0) | `all` | Vem som ser enheterna och de installerade spelen,: `all` = Alla kopplade telefoner / `control` = Bara telefoner med ”Styra” eller ”Administratör” / `admin` = Bara administratörstelefoner / `off` = Ingen telefon, bara den här datorn. Telefonen får varje enhets korta namn, dess lediga utrymme och för varje spel namn, storlek, egna timmar, senaste spelande och säkerhetskopians ålder. Inga mappar. Inget kan avinstalleras från telefonen. |
| `remote_diary` (3.4.1) | `all` | Vem som ser speldagboken: `all` = Alla kopplade telefoner / `control` = Bara telefoner med ”Styra” eller ”Administratör” / `admin` = Bara administratörstelefoner / `off` = Ingen telefon, bara den här datorn. Telefonen får veta när du spelade vilket spel och hur länge, samt de riktiga timmarna i ditt bibliotek. Ingenting kan ändras eller raderas från telefonen. |
| `remote_trophies` (3.4.3) | `all` | Troféskåpet på telefoner: `all` = Alla kopplade telefoner / `control` = Bara telefoner med ”Styra” eller ”Administratör” / `admin` = Bara administratörstelefoner / `off` = Ingen telefon, bara den här datorn. Telefonen får namnen på dina mest sällsynta prestationer med deras spel, poängen och summorna. Dolda spel hålls utanför. |
| `remote_pile` (3.4.4) | `all` | Vem som ser skamhögen: `all` = Alla kopplade telefoner / `control` = Bara telefoner med ”Styra” eller ”Administratör” / `admin` = Bara administratörstelefoner / `off` = Ingen telefon, bara den här datorn. Telefonen får namnen på dina spel med deras läge, dina egna timmar, genomspelningstiden och när du senast verkligen spelade. Den kan också ange ett spels läge. |
| `remote_gone` (3.4.7) | `all` | Spel som inte längre är till salu på telefoner,: `all` = Alla kopplade telefoner / `control` = Bara telefoner med ”Styra” eller ”Administratör” / `admin` = Bara administratörstelefoner / `off` = Ingen telefon, bara den här datorn. Telefonen får namnen på de här spelen, sedan när de är borta och dina timmar i dem, på begäran även dem på din önskelista. Dolda spel utelämnas. |
| `remote_addons` (3.4.9) | `all` | DLC till dina spel på telefoner,: `all` = Alla kopplade telefoner / `control` = Bara telefoner med ”Styra” eller ”Administratör” / `admin` = Bara administratörstelefoner / `off` = Ingen telefon, bara den här datorn. Telefonen får namn och priser på de DLC som saknas och hur många DLC du har till varje spel. Dolda spel hålls utanför. |
| `remote_launch` (3.5.0) | `control` | Startalternativ på telefoner: `all` = Alla kopplade telefoner / `control` = Bara telefoner med ”Styra” eller ”Administratör” / `admin` = Bara administratörstelefoner / `off` = Ingen telefon, bara den här datorn. Bara för läsning: startalternativ kan starta vilket program som helst, så de ändras bara på datorn. Lösenord och nycklar i dem svärtas över, dolda spel utelämnas. |
| `remote_players` (3.5.2) | `all` | Spelarantal på telefoner: `all` = Alla kopplade telefoner / `control` = Bara telefoner med ”Styra” eller ”Administratör” / `admin` = Bara administratörstelefoner / `off` = Ingen telefon, bara den här datorn. Telefonen får namnen på dina spel, hur många som spelar dem och dina egna timmar. Dolda spel utelämnas. |
| `remote_cloud` (3.5.3) | `all` | Steam Cloud på telefoner: `all` = Alla kopplade telefoner / `control` = Bara telefoner med ”Styra” eller ”Administratör” / `admin` = Bara administratörstelefoner / `off` = Ingen telefon, bara den här datorn. Telefoner ser spelen med antalet filer och deras storlek, aldrig filnamn eller innehåll. Kopiorna hamnar alltid på datorn. Dolda spel hålls utanför. |
| `remote_jotter` (3.5.5) | `control` | Spelanteckningar på telefoner: `all` = Alla kopplade telefoner / `control` = Bara telefoner med ”Styra” eller ”Administratör” / `admin` = Bara administratörstelefoner / `off` = Ingen telefon, bara den här datorn. Telefonen får allt du har skrivit, dina betyg, lägena och dina timmar, alltid krypterat. Den sparar inget av det. Telefoner som får styra kan också skriva. Dolda spel utelämnas. |
| `remote_shops` (3.5.6) | `all` | Spel från andra butiker på telefoner,: `all` = Alla kopplade telefoner / `control` = Bara telefoner med ”Styra” eller ”Administratör” / `admin` = Bara administratörstelefoner / `off` = Ingen telefon, bara den här datorn. Telefonen får namnen, butikerna, om ett spel är installerat, dina timmar och träffen mot Steam. Den får aldrig en mapp. Dolda spel hålls utanför. |
| `remote_companions` (3.5.8) | `control` | Program för spel på telefoner,: `all` = Alla kopplade telefoner / `control` = Bara telefoner med ”Styra” eller ”Administratör” / `admin` = Bara administratörstelefoner / `off` = Ingen telefon, bara den här datorn. Telefonen ser programmens namn, om de är öppna och vad som hände senast, aldrig en fil eller mapp. Telefoner som får styra kan slå på eller av ett program. De kan varken lägga till eller starta något. |
| `remote_mods` (3.5.9) | `all` | Workshop-moddar på telefoner: `all` = Alla kopplade telefoner / `control` = Bara telefoner med ”Styra” eller ”Administratör” / `admin` = Bara administratörstelefoner / `off` = Ingen telefon, bara den här datorn. Telefoner ser moddarna med läge och storlek, aldrig en mapp på den här datorn. Kopior hamnar alltid på datorn. Dolda spel förblir dolda. |
| `remote_downloads` (3.4.6) | `all` | Vem som ser Steams hämtningar: `all` = Alla kopplade telefoner / `control` = Bara telefoner med ”Styra” eller ”Administratör” / `admin` = Bara administratörstelefoner / `off` = Ingen telefon, bara den här datorn. Telefonen får namn och storlek på det som Steam hämtar och har hämtat, hastigheten och om idlandet lämnar plats. Inga mappar. En telefon som får styra kan låta idlandet lämna plats eller fortsätta. |
| `remote_read_log` | på | Telefoner med ”Bara titta” får se loggen |
| `remote_phone_note` | på | Meddelande på den här datorn när en telefon kopplas |
| `remote_away_days` | 0 | Logga ut telefoner som inte har setts på så här många dagar (0 = aldrig) |
| `remote_patch_show` (2.9.4) | på | Visa säkerhetsuppdateringens datum för Android-telefoner |
| `remote_patch_days` | 90 | Märk säkerhetsuppdateringar äldre än så här många dagar (0 = aldrig) |
| `remote_relay_pair` (2.7.2) | på | Koppla nya telefoner via brevlådan |
| `remote_invite_minutes` | 10 | Koppling var du än är: minuter tills QR-koden går ut |
| `remote_invite_phones` | 1 | Koppling var du än är: telefoner som en QR-kod släpper in |
| `chat_on` (2.5.8) | på | Messenger mellan den här datorn och telefonerna |
| `chat_between` | på | Telefoner får skriva till varandra |
| `chat_read_only` | på | Telefoner som bara får titta får skriva |
| `chat_road` | på | Även på språng, via din Cloudflare-brevlåda |
| `chat_receipts` | på | Tala om för de andra vad jag har läst |
| `chat_sound` | på | Ljud för nya meddelanden |
| `chat_secret` | av | Täck över nya meddelanden (topphemligt) |
| `chat_enter` | på | Enter skickar, Skift + Enter ger en ny rad |
| `chat_note` | `name` | Avisering om nya meddelanden (`off`, `some`, `name`, `full`) |
| `chat_burn` | 0 | Nya meddelanden förstör sig själva efter läsning (`0`, `10`, `60`, `3600`, `86400`) |
| `chat_keep_days` | 0 | Radera meddelanden på den här enheten efter (`0`, `1`, `7`, `30`, `90`, `365`) |
| `chat_days` | 14 | Meddelanden som inte levererats väntar i (`1`, `7`, `14`, `30`) |
| `chat_key_days` | 7 | Ny brevnyckel efter (`1`, `7`, `30`) |
| `chat_sync_what` (2.9.5) | `note, receipts, secret, burn, keep, keys, groups` | Samma inställningar på alla enheter: Delas från messengern (`note` = Avisering om nya meddelanden, `receipts` = Tala om för de andra vad jag har läst, `secret` = Täck över nya meddelanden (topphemligt), `burn` = Nya meddelanden förstör sig själva efter läsning, `keep` = Radera meddelanden på den här enheten efter, `keys` = Ny brevnyckel efter, `groups` = Ändra grupper från alla enheter) |
| `chat_sync_more` (2.9.7) | `news_others, news_tests, net_ask, update_told, update_back` | Samma inställningar på alla enheter: Delas från de övriga inställningarna (`news_others` = `update_log_others`, `news_tests` = `update_log_tests`, `net_ask` = `net_public_ip`, `update_told` = `update_tell_after`, `update_back` = `update_back_updates`) |
| `ping_keep` (2.3.3) | på | Spara historik över pingarna |
| `ping_keep_days` | 365 | Behåll pingar i (dagar). 0 = för gott. Högst de 4 000 nyaste mätningarna behålls. |
| `nb_way` (2.9.6) | `calm` | När ska meddelandet komma? `calm` = Samlat, så snart inget nytt kommer in (rekommenderas), `every` = Samlat, med fast mellanrum, `daily` = Samlat, en gång om dagen, `each` = Direkt, vart och ett (många meddelanden) |
| `nb_kinds` | `free, game` | Vad som samlas: `free` = Nya gratispaket tillagda, `game` = Ett spel har nått sitt mål, `other` = Allt annat (Steam-evenemang, priser, internetavbrott …) |
| `nb_quiet_minutes` / `nb_max_minutes` | 5 / 60 | Inget nytt på (minuter) / Men vänta inte längre än (minuter) |
| `nb_every_minutes` / `nb_hour` | 60 / 18 | Mellanrum (minuter) / Den här timmen (0–23) |
| `nb_names` | 5 | Nämn så här många paket eller spel (0 = bara antalet) |
| `nb_ver_way` (4.0.2) | `pace` | Nya versioner av det här programmet: `pace` = Den första direkt, nästa samlat (rekommenderas), `daily` = Samlat, en gång om dagen, `each` = Direkt, vart och ett (många meddelanden) |
| `nb_ver_hours` / `nb_ver_hour` | 6 / 18 | Nästa meddelande tidigast efter (timmar) / Den här timmen (0–23) |
| `push_enabled` (1.8.8) | av | Skicka meddelanden till telefonen |
| `push_tell` | `game, finished, stopped, standby, free, notice, offline` | Vad som meddelas: `game` = Ett spel har nått sitt mål, `finished` = Allt färdigt, `stopped` = Stoppat med arbete kvar, `standby` = Väntar på nya spel, `free` = Nya gratispaket tillagda, `notice` = Steam-evenemang (reor, klistermärken, datum), `offline` = Alarm: datorn kan inte längre nås, `started` = Något startades |
| `push_topic` | – | Privat kanal (håll den hemlig som ett lösenord) |
| `push_server` / `push_token` | `https://ntfy.sh` / – | ntfy-server / Åtkomsttoken (valfritt) |
| `push_offline_minutes` / `push_offline_running` | 30 / på | Offlinelarm efter (minuter) / Offlinelarm bara medan något körs |
| `push_names` / `push_pc_name` | på / av | Nämn spelens namn / Nämn den här datorns namn |
| `push_collect_minutes` | 5 | Samla klara spel i (minuter, 0 = säg till direkt) |
| `push_priority` | 3 | Vikt (1 = utan ljud, 5 = brådskande) |
| `push_quiet` / `push_quiet_from` / `push_quiet_to` | av / 22 / 8 | Tysta timmar: kommer utan ljud / Tyst från (klockan) / Tyst till (klockan) |
| `push_alarm_loud` | av | Offlinelarmet får ringa även då |
| `push_day_max` | 100 | Högst så många meddelanden per dag |
| `push_click` | på | Ett tryck på ett meddelande öppnar vår telefonapp |
| `out_discord_on` / `out_telegram_on` / `out_home_on` / `out_web_on` | av | Nyheter till Discord, Telegram med flera – Skicka nyheter hit (2.6.0) |
| `out_discord_tell` / `out_telegram_tell` / `out_home_tell` / `out_web_tell` | `game, finished, stopped, standby, free, event, check, limit, net, morning, price, giveaway, release, news, power, paid, cards, wish, saves, level, steam, shots, room, diary, trophy, pile, download, gone, addon, players, cloud, mods, shops` | Vad som meddelas: `game` = Ett spel har nått sitt mål, `finished` = Allt färdigt, `stopped` = Stoppat med arbete kvar, `standby` = Väntar på nya spel, `free` = Nya gratispaket tillagda, `event` = Steam-evenemang (reor, klistermärken, datum), `check` = Snubbeltråd: övervaka speltiden, `limit` = Alla Steam-platser är upptagna, `net` = Internetavbrott, `morning` = God morgon-rapport, `price` = Prisalarm, `giveaway` = Gratisspel i andra butiker, `release` = Släppkalender, `news` = Nyheter om dina spel, `power` = Datorns sömn, `started` = Något startades, `paid` = Betalda priser (3.3.0), `cards` = Kortvakt (3.3.1), `wish` = Önskelista och realarm (3.3.3), `saves` = Säkerhetskopiera sparfiler automatiskt (3.3.4), `level` = Steam-nivå (3.3.5), `steam` = Steam-kontroll (3.3.7), `shots` = Kopiera skärmbilder automatiskt (3.3.8), `room` = Frigör utrymme på fulla enheter (3.4.0), `diary` = Speldagbok (3.4.1), `trophy` = Troféskåp (3.4.3), `pile` = Skamhögen (3.4.4), `download` = Steam-hämtningar (3.4.6), `gone` = Inte längre till salu (3.4.7), `addon` = DLC till dina spel (3.4.9), `players` = Spelarantal (3.5.2), `cloud` = Sparfiler i Steam Cloud (3.5.3), `mods` = Workshop-moddar (3.5.9), `shops` = Spel från andra butiker (3.5.6) |
| `out_discord_names` / `out_telegram_names` / `out_home_names` / `out_web_names` | på | Nämn spelens namn |
| `out_discord_silent` / `out_telegram_silent` / `out_home_silent` / `out_web_silent` | av | Kom alltid fram utan ljud |
| `out_discord_url` / `out_discord_card` | – / på | Discord: Webhookens URL (håll den hemlig) / Som ett färgat kort i stället för vanlig text |
| `out_telegram_token` / `out_telegram_chat` / `out_telegram_topic` | – / – / 0 | Telegram: Din bots token / Chattens nummer eller @kanal / Ämne i en grupp (nummer, 0 = inget) |
| `out_home_way` | `panel` | Home Assistant: Kommer fram som: `panel` = Notis i Home Assistant, `notify` = Meddelande till en enhet (notify), `event` = Händelse för automationer, `webhook` = Webhook (utan token) |
| `out_home_url` / `out_home_token` / `out_home_service` / `out_home_hook` | – | Adress till Home Assistant / Långlivad åtkomsttoken / Tjänst, till exempel mobile_app_my_phone / Webhookens ID (håll det hemligt) |
| `out_web_url` / `out_web_token` | – | Egen adress (webhook): Adress (https://…) / Åtkomsttoken (valfri, skickas som Bearer) |
| `out_web_form` | `json` | Format: `json` = JSON med alla detaljer, `slack` = Slack (även Mattermost, Rocket.Chat), `text` = Vanlig text |
| `out_home_alive` / `out_web_alive` | 0 | Livstecken med … minuters mellanrum (0 = inget) |
| `out_quiet` / `out_quiet_from` / `out_quiet_to` | av / 22 / 8 | Tysta timmar: kommer utan ljud / Tyst från (klockan) / Tyst till (klockan) |
| `out_collect_minutes` / `out_pc_name` / `out_day_max` | 5 / av / 200 | Samla klara spel i (minuter, 0 = säg till direkt) / Nämn den här datorns namn / Högst så många meddelanden per dag |
| `phone_login` (2.0.3) | på | Steam-inloggning med telefonen: Tillåt inloggning med telefonen |
| `phone_login_keep` | på | Spara den här inloggningen krypterad och förnya den av sig själv |
| `phone_login_notify` | på | Säg till på telefonen när en inloggning behövs |
| `phone_login_screen` | på | Visa QR-koden på datorns skärm |
| `phone_login_warn` | på | Varna i god tid när inloggningen inte längre kan förnya sig själv |
| `phone_login_minutes` | 5 | Vänta på godkännandet (minuter) (1–30) |
| `phone_login_name` | – | Namn som Steam visar för den här datorn (tomt = automatiskt) |
| `morning_enabled` (1.9.6) | på | God morgon-rapport: Skicka rapporten |
| `morning_hour` / `morning_minute` | 8 / 0 | Timme (0–23) / Minut (0–59) |
| `morning_days` | [0,1,2,3,4,5,6] | De här dagarna |
| `morning_late_hours` | 6 | Datorn var av: skicka den ändå upp till så här många timmar senare (0 = bara i tid) |
| `morning_parts` | `hours, games, free, ach, errors, now, total, joke` | Vad som står i den: `hours` = Spelade timmar, `games` = Spel med flest timmar, `free` = Nya gratisspel, `ach` = Nya prestationer, `errors` = Fel, `now` = Vad som körs just nu, `total` = Total speltid, `joke` = Ett ord på vägen |
| `morning_top` | 3 | Högst antal namn per rad |
| `morning_skip_empty` | av | Skicka inget när inget har hänt |
| `morning_phone` / `morning_desktop` | på / av | Meddelande på telefonen / Meddelande på den här datorn |
| `morning_push_names` | av | Skicka även spelnamn via den främmande pushservern (ntfy) |

## AI-assistenter (MCP)
| Nyckel | Standard | Betydelse |
|---|---|---|
| `ai_enabled` | av | AI-assistenter på/av |
| `ai_control` | av | tillåt styrning (av = bara läsning) |
| `ai_port` | 8766 | port (bara 127.0.0.1) |
| `ai_key` | – | nyckel till slutpunkten |
| `ai_blocked_tools` | `[]` | Vad en AI får använda: Bocka av något så ser ingen AI-app det längre. Allt förbockat = rekommenderas. |
| `ai_max_page` | 200 | Flest poster per svar (10–1000) |
| `ai_lock_tries` | 10 | Felaktiga nycklar tills det låses (3–100) |
| `ai_lock_seconds` | 60 | Låstid i sekunder (10–3600) |
| `ai_plugin_link` | av | Låt Claude-tillägget/insticksprogrammet hitta adress och nyckel självt (en fil bara för ditt användarkonto) |

## Webbläsartillägg (2.7.8)

Visar på Steams sidor i webbläsaren hur långt ett spel har kommit här: timmar, mål, prestationer, om det körs eller inte. Ett klick startar eller stoppar det.

| Nyckel | Standard | Betydelse |
|---|---|---|
| `browser_enabled` | av | Släpp in webbläsartillägget |
| `browser_control` | på | Tillägget får starta och stoppa spel. Av: det tittar bara. Det kan aldrig låsa upp prestationer, och spel du har utelämnat förblir utelämnade. |
| `browser_port` | 8767 | port (bara 127.0.0.1) |
| `browser_key` | – | nyckel till slutpunkten |
| `browser_lock_tries` | 10 | Felaktiga nycklar tills det låses (3–100) |
| `browser_lock_seconds` | 60 | Låstid i sekunder (10–3600) |

## Kommandorad och serverläge (1.5.5)
| Nyckel | Standard | Betydelse |
|---|---|---|
| `cli_enabled` | på | Det här fönstret svarar kommandoraden (rekommenderas) |
| `cli_achievements` | på | Kommandon får börja låsa upp prestationer (varje gång bara med --yes) |
| `server_start` | `playtime` | Serverläget startar `playtime` / `achievements` / `both` / `resume` / `none` |
| `server_wait_minutes` | 10 | Minuter att vänta på Steam och dess inloggning vid starten (0 = för evigt) |
| `server_check_seconds` | 60 | Sekunder mellan två titter om Steam fortfarande är där (0 = aldrig) |
| `server_status_minutes` | 30 | Minuter mellan två statusrader i loggen (0 = aldrig) |
| `server_exit_when_done` | av | Avsluta serverläget när inget finns kvar att göra |
| `server_remote` | på | Serverläget betjänar även telefonfjärrkontrollen (när den är påslagen) |
| `server_ai` | på | Serverläget betjänar även AI-assistenter (när de är påslagna) |

## Cacheminnen
**Allt under Inställningar → ”Cache och Steam-katalog”:** Alternativen för förråd, historik, marknadspriser, spelpaket, ProtonDB, genomspelningstid, prestationsandelar, familj, topplistor, pingar och bilder låg utspridda över andra sidor och fönster. De har flyttat hit, sorterade efter ämne; alla dina värden är som de var. (2.4.3)

| Nyckel | Standard | Betydelse |
|---|---|---|
| `cache_storage` | `file` | `file` = `steam_cache.db`, `memory` = bara minne, byggs upp på nytt efter varje start (1.3.1) |
| `catalog_memory` | `auto` | hur mycket av Steam-katalogen som ligger i RAM: `full` = allt, `part` = bara den aktiva delen, `auto` = beror på datorns RAM (2.0.2) |
| `catalog_memory_auto_gb` | `24` | `auto`: allt i RAM från så här många GB och uppåt (2–1024) |
| `catalog_memory_entries` | `5000` | `part`: appar vars fullständiga data stannar i RAM (500–400000) |
| `cache_refresh` | `{}` | uppdateringsregel per cache: `auto`, `never` eller var N:e `minutes`/`hours`/`days` när den är komplett; minst 60 min (katalog, profilkontroll, Free Packages) eller 15 min (1.3.1) |
| `catalog_prices` | `false` | spara aktuellt och historiskt lägsta pris för varje betalapp i katalogen, högst en gång om dagen (1.3.1) |
| `profile_scan_scope` | `catalog` | vilka spel kontrollen av Steam-profilen omfattar: `library` = bara ditt bibliotek, `catalog` = ditt bibliotek, sedan resten av Steam-katalogen (rekommenderas); dess svar är färska i minst 7 dagar vad `cache_refresh` än säger (1.4.6) |
| `profile_page_delay` | `2.0` | sekunder mellan två butikssidor i kontrollen av Steam-profilen, 1–60 (1.4.6) |

## Idlingsscheman
| Nyckel | Standard | Betydelse |
|---|---|---|
| `schedule_enabled` | `false` | scheman på/av (1.3.8) |
| `schedule_rules` | `[]` | upp till 50 regler: `name`, `enabled`, `action` (`allow`/`block`), `days` (0 = måndag), `start`/`end` (`HH:MM`, slut före start = över midnatt, lika = hela dagen), `modes` (`playtime`, `achievements`, `cards`, `free`), `date_from`/`date_until` (`YYYY-MM-DD[ HH:MM]`), `max_parallel` (0 = oförändrat) |
| `schedule_modes` | `{}` | per funktion: `outside` (`pause`, `stop`, `ignore`) och `auto_start` |
| `schedule_log` | `true` | skriv varje växling i loggen |
| `schedule_apply_parallel` | `true` | regler får sänka antalet spel samtidigt |

## Logg
| Nyckel | Standard | Betydelse |
|---|---|---|
| `debug_log_level` | `important` | `off` / `important` / `all` |
| `log_rotate_mb` | 10 | dela loggen vid den här storleken, 0 = aldrig |
| `log_keep_files` | 3 | gamla delar som behålls, 0 = alla |

## Redigerare för statistik och prestationer (1.3.7)
| Nyckel | Standard | Betydelse |
|---|---|---|
| `stats_editor_enabled` | `true` | erbjud statistikredigeraren (högerklicka → *Redigera statistik*) |
| `stats_confirm` | `always` | fråga innan det sparas: `always` / `warnings` / `never` |
| `stats_respect_limits` | `true` | håll spelets min./max. |
| `stats_respect_increment_only` | `true` | håll ”får bara öka” (`false` = varna bara) |
| `stats_respect_max_change` | `true` | varna för större hopp än spelet tillåter per sparning |
| `stats_edit_protected` | `false` | ändra skyddad statistik ändå |
| `stats_show_protected` / `stats_show_avgrate` | `true` / `true` | visa skyddad statistik / genomsnittsvärden |
| `stats_warn_percent` / `stats_warn_absolute` | 1000 / 1000000 | varna från en ändring på så här många procent / så här mycket, 0 = aldrig |
| `stats_backup` / `stats_backup_keep` | `true` / 20 | säkerhetskopiera före sparning / säkerhetskopior som behålls per spel, 0 = alla |
| `stats_reset_enabled` / `stats_reset_achievements_too` | `false` / `false` | visa *Återställ allt* / återställ prestationer också |
| `stats_save_wait_seconds` | 5 | sekunder att vänta tills Steam har sparat |
| `stats_float_decimals` | 2 | antal decimaler som visas |
| `achv_confirm` / `achv_fetch_percent` | `true` / `true` | fråga före upplåsning/låsning / läs in globala procentsatser |
| `achv_default_filter` | `all` | filter när den öppnas: `all` / `unlocked` / `locked` / `reachable` / `closed` |
| `achv_allow_protected` | `false` | ändra skyddade prestationer ändå |
| `achv_allow_closed` | `false` | Försök även med prestationer från DLC som saknas och arkiverade (2.5.9) |
