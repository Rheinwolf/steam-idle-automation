# Iestatījumu uzziņa

Visi iestatījumi tiek glabāti failā `config.json` datu mapē. Nosaukums formā `code` ir atslēga šajā failā.

Platā ekrānā iestatījumu lapa rāda savas grupas līdz trim kolonnām: Python no apmēram 2100 px loga platuma (divas no 1300 px). Šaurākos logos paliek viena kolonna.

## Vispārīgi
| Atslēga | Noklusējums | Nozīme |
|---|---|---|
| `api_key` | tukšs | Steam Web API atslēga (pēc izvēles, 32 zīmes) |
| `steam_id` | automātiski | jūsu 17 ciparu SteamID64 |
| `language` | automātiski | programmas valoda: tukšs = sistēmas valoda (citādi angļu) vai viena no `en` `de` `fr` `es` `it` `pt-BR` `nl` `pl` `ru` `uk` `tr` `ja` `zh-CN` `zh-TW` `ko` `ar` `hi` `id` `vi` `th` `bn` `ur` `es-419` `pt-PT` `ms` `cs` `hu` `ro` `sv` `el` `bg` `da` `fi` `nb` `hr` `sk` `lt` `sl` `lv` `et` `ga`; stājas spēkā pēc restartēšanas (1.4.0) |
| `language_autofetch` | ieslēgta | Trūkstošās valodas iegūt automātiski. Izvēlēto valodu, valodu, kas pēc atjaunināšanas novecojusi, un tālruņa valodu, kas to prasa. Bez šī tikai tad, kad pats to liekat. (3.6.0) |
| `setup_show` | `first` | Rādīt iestatīšanas palīgu: `first` (Tikai pirmajā reizē), `always` (Katrā palaišanas reizē), `never` (Nekad). Tas soli pa solim izved cauri svarīgākajiem iestatījumiem. Pēc palaišanas kopā ar datoru vai pēc atjauninājuma tas pats nekad neatveras. (2.9.1) |
| `steam_path` | automātiski | Steam mape |
| `steam_library` | `steamclient` | `steamclient` = paša Steam `steamclient64.dll` (ieteicams); `game` = atkļūdošana: kādas spēles `steam_api64.dll`, citādi paša Steam. Vecā vērtība `auto` kļūst par `steamclient` |
| `check_updates` | ieslēgta | `update_mode` = `off`: Jaunas versijas meklēt joprojām un tikai pateikt man |
| `update_mode` | `load` | Automātiskie atjauninājumi: `off` = Izslēgts, `load` = Tikai ielādēt un pateikt man, kad atjauninājums ir gatavs (ieteicams), `auto` = Uzstādīt pašai, darbojošās spēles turpinās (1.7.7) |
| `update_check_start` / `update_check_plan` | true / `every` | Meklēt atjauninājumus, kad programma sākas / Darbības laikā meklēt atjauninājumus: `every` = Atkal un atkal pēc kāda laika (ieteicams), `push` = Tiklīdz versija iznāk (push) (1.7.7, 1.8.5) |
| `update_check_every` / `update_check_unit` | 6 / `hours` | Skatīties ik pēc (1–999) / Vienība: `minutes` = minūtēm, `hours` = stundām, `days` = dienām, `weeks` = nedēļas, `months` = mēneši (30 dienas) (1.7.7) |
| `update_push_rest_hours` / `update_push_spread_seconds` | 24 / 30 | Push: drošības pēc tomēr skatīties ik pēc (stundas) / Push: pēc ziņas gaidīt nejaušu laiku līdz (sekundes) (1.8.5) |
| `update_install_when` / `update_quiet_minutes` | `unused` / 5 | Piemērots brīdis: `unused` = Kad kādu laiku neesmu lietojis šo programmu (ieteicams), `away` = Kad pie datora neviena nav (ne peles, ne tastatūras), `no_games` = Kad šeit nedarbojas neviena spēle, `start` = Tikai tūlīt pēc programmas palaišanas, `now` = Uzreiz, tiklīdz ielādēts / Gaidīt tik ilgi bez lietošanas (minūtes) (1.7.7) |
| `update_hours_on` / `update_hours_from` / `update_hours_to` | false / 2 / 7 | Uzstādīt tikai noteiktās diennakts stundās / No (stunda, 0 līdz 23) / Līdz (stunda, 0 līdz 23) (1.7.7) |
| `update_countdown_seconds` / `update_later_hours` / `update_tell_after` | 30 / 4 / true | Paziņot tik ilgi iepriekš (sekundes, 0 = nemaz) / “Vēlāk” nozīmē: pajautāt vēlreiz pēc (stundas) / Pēc tam pateikt man, kas uzstādīts (1.7.7) |
| `qt_update_note` | `system` | Rādīt atjauninājumu paziņojumus: `system` = Kā Windows paziņojums, `window` = Programmas logā, `both` = Abi. Ja Windows paziņojumu patur sev (izslēgts, fokusa sesija), tas parādās logā. (2.3.5) |
| `qt_title_update` / `qt_title_log` | true / true | Atjaunināšanas poga virsraksta joslā / Izmaiņu žurnāla poga virsraksta joslā (2.3.5) |
| `qt_title_click` | `now` | Klikšķis uz “Atjaunināt uz v…”: `now` = Atjaunina uzreiz, `window` = Vispirms parāda, kas jauns (2.3.5) |
| `qt_update_card` | true | Maza kartīte, kamēr logs atjauninājuma dēļ ir prom. Pasaka, ka notiek atjaunināšana. Netiek rādīta, ja logs bija paslēpts vai minimizēts. (2.3.5) |
| `update_min_age_hours` / `update_min_gap_hours` | 0 / 0 | Uzstādīt tikai versijas, kas iznākušas vismaz pirms (stundas) / Starp diviem automātiskiem atjauninājumiem atstāt vismaz tik laika (stundas) (1.7.7) |
| `update_unfinished` | `previous` | Ja jaunākā versija vēl tiek būvēta: `previous` = Ņemt jaunāko gatavo versiju (ieteicams), `wait` = Gaidīt jaunāko versiju, `early` = Ņemt to, tiklīdz ir fails šim datoram (1.7.1) |
| `update_pending_minutes` | 15 | Kamēr versija tiek būvēta, skatīties vēlreiz ik pēc (minūtes) (1.7.1) |
| `update_log_language` / `update_log_others` / `update_log_tests` | "" / false / false | Izmaiņu žurnāla valoda (“” = Tāda pati kā programmai) / Izmaiņu žurnāls: rādīt arī tālruņa lietotni / Izmaiņu žurnāls: rādīt arī rindas par jauniem testiem (1.7.1) |
| `update_back_updates` | “stay” | Automātiskie atjauninājumi pēc pazemināšanas: `stay` = Izslēgt, bet par jaunām versijām ziņot / `quiet` = Izslēgt un nemeklēt jaunas versijas / `keep` = Atstāt, kā ir (programma var uzreiz atkal tikt pacelta) (2.2.0) |
| `update_back_backup` / `update_back_keep` | true / 5 | Pirms pazemināšanas nokopēt iestatījumus un sarakstus / Paturēt tik šo kopiju, 1–50 (2.2.0) |
| `setup_live_update` / `setup_live_wait_minutes` | true / 10 | Instalētājs, ko palaižat pats, drīkst atjaunināt programmu darbības laikā: spēles turpinās, programma restartējas pati. Izslēgts: instalētājs kā līdz šim vispirms pajautā un aizver programmu. Spēles tad apstājas. / Cik ilgi ne vairāk gaidīt instalētāju (minūtes), 1–60 (1.7.3) |
| `autostart` | izslēgta | palaist kopā ar datoru (viens pierakstīšanās ieraksts katram izdevumam) |
| `autostart_resume` | ieslēgta | pēc restartēšanas turpināt režīmus, kas darbojās |
| `autostart_minimized` | ieslēgta | palaižot kopā ar datoru, sākt minimizētu |
| `autostart_delay` | 60 | cik sekundes pēc pierakstīšanās gaidīt pirms turpināšanas (0–900); gaida arī Steam |
| `start_order` | `staged` | `staged` = vispirms logs un pārskats, pārējais pēc kārtas, `together` = visu uzreiz (2.0.4) |
| `start_wait_seconds` | `3` | `staged`: cik sekundes gaidīt, kad pārskats jau ir klāt (0–120) |
| `start_pause_seconds` | `2` | `staged`: sekundes starp divām daļām (0–60) |
| `start_limit_seconds` | `90` | `staged`: pēc tik sekundēm turpināt bez pārskata (10–600) |
| `start_pages` | `quiet` | Lapas aiz pārskata: `quiet` = Uzbūvēt tās mierīgā brīdī pēc palaišanas (ieteicams) · `needed` = Tikai tad, kad tās atveru (taupa atmiņu) · `together` = Visas, pirms parādās logs (2.5.6) |
| `start_pages_seconds` | `1` | `quiet`: Cik ilgi pelei jāstāv mierā līdz nākamajai lapai (sekundes) (0–30) (2.5.6) |
| `close_action` | jautāt | ko dara loga poga X: `ask`, `tray` (turpināt darboties blakus pulkstenim) vai `quit` |
| `minimize_to_tray` | izslēgta | arī minimizēšanas poga paslēpj logu blakus pulkstenim |
| `tray_always` | ieslēgta | Vienmēr rādīt ikonu blakus pulkstenim, kamēr programma darbojas (1.8.7) |
| `tray_keep_shown` | ieslēgta | Uzturēt ikonu ieslēgtu uzdevumjoslas iestatījumos (2.7.0) |
| `remember_window` | ieslēgta | atvērt tajā pašā monitorā, vietā un lielumā, maksimizētu/pilnekrānā kā pēdējoreiz |
| `stop_all_buttons` | `both` | Pogas logā (1.9.7): `both` = Abas (ieteicams) / `stop` = Tikai “Apturēt visu” / `quit` = Tikai “Apturēt visu un iziet” / `none` = Neviena (joprojām izvēlnē blakus pulkstenim) |
| `stop_all_hold` | `manual` | Automātiskie sākumi pēc tam: `manual` = Atpūsties, līdz es kaut ko sāku (ieteicams) / `minutes` = Atpūsties noteiktu laiku / `none` = Uzreiz atļauti (grafiks var atkal sākt) |
| `stop_all_hold_minutes` | 60 | Atpūtas minūtes |
| `stop_all_parts` | `playtime, achievements, free, cards, tools, events, pictures, scans` | Ko aptur “Apturēt visu”: `playtime` = Spēles laiks / `achievements` = Sasniegumi / `free` = Bezmaksas pakotnes / `cards` = Kolekcijas kārtis / `tools` = Tirgus, atslēgas un licenču tīrīšana / `events` = Pasākumu palīgs / `pictures` = Veikala attēlu ielāde / `scans` = Meklēšanas (katalogs, bezmaksas saraksts, cenas, vēlmju saraksts) |
| `stop_all_ask` | `never` | Pirms apturēšanas pajautāt: `never` = Nekad, pietiek ar vienu klikšķi (ieteicams) / `running` = Tikai tad, kad kaut kas darbojas / `always` = Vienmēr |
| `stop_quit_ask` | `never` | Pirms apturēšanas un iziešanas pajautāt: `never` = Nekad, pietiek ar vienu klikšķi (ieteicams) / `running` = Tikai tad, kad kaut kas darbojas / `always` = Vienmēr |
| `stop_quit_wait_seconds` | 15 | Sekundes, ko izejot dot spēlēm kārtīgai beigšanai |
| `stop_quit_resume` | ieslēgta | Nākamais automātiskais sākums turpina to, kas darbojās |
| `stop_quit_server` | ieslēgta | Beigt arī servera režīmu, kas darbojas fonā |
| `ui_window` | `qt` | Python (no 1.5.8 līdz 2.2.7): kurš logs atvērās. Kopš 2.2.8 bez ietekmes, ir tikai Qt logs |
| `qt_design`, `qt_theme`, `qt_accent`, `qt_glow*` | `fluent`, `auto`, `#66c0f4`, `window` | Python (1.5.8): dizains, savas krāsas un skrejošā gaisma (vieta, stils, krāsas, ātrums, platums …) |
| `rgb_sync` (2.0.9) | izslēgta | Python: Sinhronizēt datora apgaismojumu ar programmu. Eksperimentāli: vēl nav pārbaudīts ar īstām RGB ierīcēm. Vai tas jums darbojas vai ne, lūdzu, pastāstiet mums GitHub pieteikumā. |
| `rgb_source` | `auto` | Savienojums: `auto` = Automātiski: OpenRGB, citādi Windows, `openrgb` = Tikai OpenRGB, `windows` = Tikai Windows Dynamic Lighting |
| `rgb_host` / `rgb_port` | `127.0.0.1` / 6742 | OpenRGB servera adrese / OpenRGB servera ports |
| `rgb_effect` | `app` | Efekts: `app` = Kā logā, `loop`, `comet`, `pulse`, `static` |
| `rgb_colors` | `app` | Krāsas: `app` = Kā logā, `design`, `accent`, `rainbow` |
| `rgb_spread` | `device` | Kā gaisma sadalās: `device` = Katra ierīce rāda pilnu apli, `chain` = Viena gaisma skrien cauri visām ierīcēm, `same` = Visas lampiņas vienā krāsā |
| `rgb_when` | `always` | Kad dators spīd: `always` = Vienmēr, `window` = Tikai tad, kad šis logs ir priekšplānā, `games` = Tikai tad, kad darbojas spēles |
| `rgb_brightness` | 100 | Spilgtums (procenti), 5–100 |
| `rgb_seconds` / `rgb_fps` | 0 / 30 | Sekundes vienam aplim (0 = kā logā) / Attēli sekundē (ieteicams 30) |
| `rgb_reverse` / `rgb_restore` | izslēgta / ieslēgta | Skriet otrādi / Pēc tam atjaunot iepriekšējo apgaismojumu |
| `rgb_skip` | [] | Ierīces, kas piedalās: ✗ |
| `qt_smooth_scroll`, `qt_scroll_*`, `qt_row_height`, `qt_font_scale` | true, `row`, 30, 100 | Python (1.5.8): plūstoša ritināšana, apstāties pie veselām rindām, rindas uz ritenīša soli, rindas augstums, teksta lielums |
| `qt_font` | `""` | Fonti – Teksta fonts (3.6.1) |
| `qt_font_title` | `""` | Fonti – Virsrakstu fonts (3.6.1) |
| `qt_font_list` | `""` | Fonti – Sarakstu fonts (3.6.1) |
| `qt_font_mono` | `""` | Fonti – Koda un skrejošo ciparu fonts (3.6.1) |
| `font_folders` | `[]` | Fonti – Savas mapes (3.6.1) |
| `font_web` | ieslēgta | Fonti – Rādīt ielādējamus bezmaksas fontus (3.6.1) |
| `font_shuffle` | `false` | Fonti – Fontu mainīt nejauši (3.6.6) |
| `font_shuffle_every` | `1` | Fonti – Mainīt ik pēc (3.6.6) |
| `font_shuffle_unit` | `"days"` | Fonti – Vienība (3.6.6) |
| `font_shuffle_from` | `"program"` | Fonti – No kuriem fontiem (3.6.6) |
| `font_shuffle_parts` | `"one"` | Fonti – Kas mainās (3.6.6) |
| `font_shuffle_kinds` | `sans, serif, display, hand, mono, other` | Fonti – Kādi veidi (3.6.6) |
| `font_shuffle_start` | `false` | Fonti – Arī katrā programmas palaišanas reizē (3.6.6) |
| `font_shuffle_fair` | `true` | Fonti – Nevienu otrreiz, kamēr nav bijuši visi (3.6.6) |
| `font_shuffle_tell` | `true` | Fonti – Īsi pateikt, kurš fonts tagad ir (3.6.6) |
| `font_favourites` | `[]` | Fonti – Izlase (3.6.6) |
| `font_sample` | `""` | Fonti – Jūsu izmēģinājuma teksts (3.6.6) |
| `font_sample_size` | `22` | Fonti – Jūsu izmēģinājuma teksts (px) (3.6.6) |
| `font_sample_list` | `false` | Fonti – Arī sarakstā (3.6.6) |
| `qt_list_zoom`, `qt_ui_zoom`, `qt_nav_open` | 115, 100, true | Python (1.7.9): sarakstu un visa loga tālummaiņa procentos, izvēlne ar to nosaukumiem |
| `qt_zoom_snap` | `true` | Tālummaiņas soļi pieķeras veselām rindām (ieteicams) (3.0.5) |
| `qt_zoom_rows` | `1` | Par cik rindām vairāk vai mazāk katrā tālummaiņas solī (ieteicams 1), 1–5 (3.0.5) |
| `review_top` | 8 | Gada pārskats: Spēles dežūru sarakstā (3–12) (Python, 1.9.8) |
| `review_ach_runs` | ieslēgta | Gada pārskats: Ieskaitīt izpildes, kas tikai atbloķē sasniegumus (Python, 1.9.8) |
| `review_names` | ieslēgta | Gada pārskats: Rādīt spēļu nosaukumus (arī saglabātajos attēlos) (Python, 1.9.8) |
| `review_humor` | ieslēgta | Gada pārskats: Rekomendācijas vēstule ar humoru (Python, 1.9.8) |
| `review_animate` | ieslēgta | Gada pārskats: Lapas un zīmogs kustas (Python, 1.9.8) |
| `review_remind` | ieslēgta | Gada pārskats: Ap Jauno gadu uz to norādīt (Python, 1.9.8) |
| `review_steam` | ieslēgta | Gada pārskats: Lapa ar Steam Replay skaitļiem. Vaicā Steam jūsu Replay, kad atverat gada pārskatu. Nekas no tā netiek saglabāts. (2.6.8) |
| `review_steam_compare` | ieslēgta | Gada pārskats: Blakus rādīt programmas skaitļus (2.6.8) |
| `review_steam_months` | ieslēgta | Gada pārskats: Stundas mēnesī pēc Steam skaitījuma (2.6.8) |
| `review_steam_top` | 5 | Gada pārskats: Visvairāk spēlētās spēles pēc Steam skaitījuma (0–10) (2.6.8) |
| `review_steam_open` | `browser` | Gada pārskats: Atvērt paša Steam lapu: `browser` = pārlūkā, `steam` = programmā Steam (2.6.8) |
| `qt_scroll_style` / `qt_row_cache` | `direct` / ieslēgta | Python: Slīdēšanas sajūta: `direct` = Sākas uzreiz, beidzas maigi (ieteicams), `soft` = Sākas un beidzas maigi / Turēt uzzīmētās rindas gatavas (plūdenāka ritināšana, ieteicams) (1.7.2) |
| `row_numbers` | ieslēgta | Python: Numurēt spēļu sarakstu rindas (tikai orientieris ritinot, neko nekārto) (1.7.6) |
| `test_appid` | 480 | spēle testa pogai |
| `account_confirm` / `account_show_login` / `account_allow_unsaved` | ieslēgta / izslēgta / izslēgta | Jautāt pirms pārslēgšanās / Rādīt pierakstīšanās vārdus / Atļaut arī kontus bez saglabātas pierakstīšanās (Steam tad jautās paroli) |
| `account_after` | `none` (`same`, `last`) | Steam konti – Pēc maiņas: `none` = Nesākt neko, `same` = Turpināt to, kas darbojās iepriekš, `last` = Sākt to, kas šajā kontā darbojās pēdējoreiz |
| `account_parts` | `lists, free, targets, library` | Katram kontam atsevišķi: `lists` = Pabeigtās spēles, `free` = Bezmaksas pakotņu vēsture, `targets` = Spēles laika un sasniegumu iestatījumi, `library` = Izņēmumi un bibliotēkas filtri |
| `account_start_steam` / `account_silent` / `account_go_online` | ieslēgta / ieslēgta / ieslēgta | Pēc tam atkal sākt Steam / Sākt Steam minimizētu / Kontam izslēgt Steam bezsaistes režīmu |
| `account_force_close` / `account_shutdown_seconds` / `account_login_seconds` / `account_backup_keep` | izslēgta / 60 / 120 / 10 | Aizvērt Steam piespiedu kārtā, ja tas neaizveras pats (mākoņa saglabājumi var būt nepilnīgi) / Cik sekundes gaidīt, līdz Steam ir aizvērts / Cik sekundes gaidīt pierakstīšanos / Cik rezerves kopiju glabāt (0 = visas) |
| `shots_show` | `all` | Ekrānuzņēmumi: `all` = Visi attēli, `local` = Tikai neaugšupielādētie, `uploaded` = Tikai augšupielādētie, `unlisted` = Tikai tie, kuru trūkst Steam sarakstā |
| `shots_sort` | `newest` | Ekrānuzņēmumi – Secība: `newest` = Vispirms jaunākās, `oldest` = Vispirms vecākie, `largest` = Vispirms lielākie, `smallest` = Vispirms mazākie |
| `shots_double` / `workshop_double` | `open` / `web` | Dubultklikšķis: `open` = Atlikušie, `folder` = Atvērt mapi, `steam` = Steam ekrānuzņēmumu pārvaldnieks / `web` = Darbnīcas lapa, `steam` = Atvērt programmā Steam, `folder` = Atvērt mapi |
| `shots_thumb_size` / `shots_autoscan` / `shots_all_accounts` | `160` / ieslēgta / izslēgta | Priekšskatījuma platums pikseļos / Nolasīt, kad lapa tiek atvērta / Rādīt visus šī datora Steam kontus |
| `shots_export_kind` / `shots_export_readable` / `shots_export_folders` | `zip` / ieslēgta / ieslēgta | Eksportēt: `zip` = Viens ZIP fails, `folder` = Mape / Failus nosaukt pēc spēles un datuma / Katrai spēlei sava mape |
| `shots_add_date` / `shots_add_quality` / `shots_add_max_side` | `file` / `90` / `0` | Attēlu pievienošana: `file` = Izmantot faila datumu, `now` = Izmantot šodienas datumu / JPG kvalitāte procentos / Garākā mala pikseļos (0 = tik liela, cik Steam atļauj) |
| `shots_backup_dir` / `shots_backup_keep` | "" / `20` | Rezerves kopiju mape / Cik rezerves kopiju glabāt (0 = visas) |
| `workshop_show` / `workshop_titles` | `all` / ieslēgta | Darbnīca: `all` = Visi vienumi, `outdated` = Tikai ar gaidošu atjauninājumu, `problems` = Tikai ar problēmu, `orphan` = Tikai neinstalētās spēles / Vaicāt Steam nosaukumus un jaunākās versijas |
| `event_mode` | `remind` (`off`, `auto`) | Steam pasākumi – Ko programma drīkst: `off` = Neko, `remind` = Tikai atgādināt man (platformā Steam nekas nemainās), `auto` = Pašai iziet rindu un paņemt bezmaksas priekšmetus |
| `event_queue_type` | `new` (`soon`, `releases`) | Steam pasākumi – Kura rinda: `new` = Jums jaunas, `soon` = Drīzumā, `releases` = Visi jaunumi |
| `event_queue` / `event_queue_always` / `event_sticker` / `event_desktop` / `event_phone` | ieslēgta / izslēgta / ieslēgta / ieslēgta / ieslēgta | Steam pasākumi – Iziet atklājumu rindu, kad izpārdošana par to kaut ko dod / Arī bez izpārdošanas (neko nedod) / Paņemt dienas bezmaksas uzlīmi, ja izpārdošanā tāda ir / Ziņojums šajā datorā / Ziņojums tālrunī |
| `event_check_hours` / `event_start_hour` / `event_queues_max` / `event_item_seconds` / `event_days_before` / `event_last_days` | 6 / 0 / 3 / 5 / 1 / 2 | Steam pasākumi – Stundas starp divām pārbaudēm [1–48] / Ne agrāk par šo dienas stundu (0–23) [0–23] / Ne vairāk rindu dienā [1–10] / Pauze pēc katras spēles sekundēs [1–60] / Paziņot tik dienas iepriekš (0 = tikai sākumā) [0–14] / Brīdināt tik dienas pirms beigām (0 = nekad) [0–14] |
| `event_notify` | `sale, open, ending, awards, nextfest` | Steam pasākumi – Paziņot par: `sale` = Lielas izpārdošanas sākums, `open` = Šodien vēl atvērtie priekšmeti, `ending` = Izpārdošanas beigas ar atvērtiem priekšmetiem, `awards` = Steam Awards, `nextfest` = Next Fest ar bezmaksas demoversijām, `fest` = Tematiskie festivāli |
| `gw_on` / `gw_on_time` / `gw_upcoming` / `gw_desktop` / `gw_phone` | ieslēgta / ieslēgta / ieslēgta / ieslēgta / ieslēgta | Bezmaksas spēles citos veikalos – Meklēt bezmaksas spēles citos veikalos / Paskatīties vēlreiz drīz pēc pieteiktas spēles sākuma / Rādīt arī pieteiktās spēles / Ziņojums šajā datorā / Ziņojums tālrunī |
| `gw_stores` | `epic, gog, prime` | Bezmaksas spēles citos veikalos – Veikali: `epic` = Epic Games, `gog` = GOG, `prime` = Prime Gaming |
| `gw_tell` | `new` | Bezmaksas spēles citos veikalos – Paziņot par: `new` = jaunām bezmaksas spēlēm, `ending` = piedāvājumiem, kas drīz beigsies, `next` = pieteiktām spēlēm |
| `gw_hours` / `gw_end_hours` | 6 / 6 | Bezmaksas spēles citos veikalos – Skatīties ik pēc (stundām) [1–168] / “Drīz beigsies” no (stundas pirms beigām) [1–72] |
| `gw_prime_days` | 34 | Bezmaksas spēles citos veikalos – Prime spēles sarakstā paturēt (dienas) [7–120]. Amazon nosauc tikai dienu, kad spēle sākas, nekad beigas. Pēc tik dienām spēle pazūd no saraksta; iespējams, tā joprojām ir pieejama. |
| `gw_extras` / `gw_hide_done` | izslēgta / izslēgta | Bezmaksas spēles citos veikalos – Rādīt arī bezmaksas papildinājumus (DLC) / Paslēpt spēles, kas man jau ir |
| `gw_country` | – | Bezmaksas spēles citos veikalos – Veikala valsts. Divi burti, nosaka valūtu (DE = eiro). |
| `cal_on` / `cal_on_time` / `cal_desktop` / `cal_phone` | ieslēgta / ieslēgta / ieslēgta / ieslēgta | Iznākšanas kalendārs – Uzraudzīt vēlmju saraksta iznākšanas datumus / Paskatīties vēlreiz drīz pēc plānotās iznākšanas stundas / Ziņojums šajā datorā / Ziņojums tālrunī |
| `cal_tell` | `soon, out, moved, dated` | Iznākšanas kalendārs – Paziņot par: `soon` = Iznākšana ir tuvu, `out` = Tagad ir iznākusi, `moved` = Datums pārcelts, `dated` = Paziņots datums |
| `cal_days_before` / `cal_days_first` / `cal_from_hour` | 1 / 0 / 9 | Iznākšanas kalendārs – Atgādināt tik dienu iepriekš [1–60] / Papildu atgādinājums, dienas iepriekš (0 = nav) [0–180] / Atgādinājumi ne agrāk par (stunda) [0–23] |
| `cal_extras` / `cal_early` / `cal_rough` / `cal_undated` | ieslēgta / ieslēgta / ieslēgta / ieslēgta | Iznākšanas kalendārs – Arī DLC, skaņu celiņi un programmatūra / Arī iznākšana agrīnajā piekļuvē / Arī spēles, kurām ir tikai mēnesis, ceturksnis vai gads / Arī spēles pavisam bez datuma |
| `cal_hours` / `cal_past_days` | 12 / 30 | Iznākšanas kalendārs – Skatīties ik pēc (stundām) [1–168] / Iznākušās spēles paturēt sarakstā (dienas) [0–365] |
| `cal_view` | `month` | Iznākšanas kalendārs – Kalendārs atveras kā: `month` = Mēnesis, `list` = Saraksts |
| `cal_week` | `auto` | Iznākšanas kalendārs – Nedēļa sākas: `auto` = Kā jūsu sistēmā, `monday` = Pirmdien, `sunday` = Svētdien |
| `gn_on` | ieslēgta | Jūsu spēļu jaunumi – Krāt manu spēļu jaunumus (3.2.4) |
| `gn_games` | `all` | Jūsu spēļu jaunumi – Skatīties: `all` = visas bibliotēkas spēles / `played` = spēles, ko esmu spēlējis / `recent` = pēdējo divu nedēļu spēles (3.2.4) |
| `gn_notify` | `star` | Jūsu spēļu jaunumi – Paziņot par jaunumiem: `off` = nevienai spēlei / `star` = spēlēm ar zvaigznīti / `recent` = pēdējo divu nedēļu spēlēm un ar zvaigznīti / `played` = visām spēlēm, ko esmu spēlējis / `all` = visas spēles (3.2.4) |
| `gn_tell` | `patch, news` | Jūsu spēļu jaunumi – Paziņot par: `patch` = Ielāpu piezīmes / `news` = Jaunumi / `press` = Prese (3.2.4) |
| `gn_hours_recent` | 6 | Jūsu spēļu jaunumi – Spēles ar zvaigznīti un pēdējo divu nedēļu: ik pēc (stundām) [1–168] (3.2.4) |
| `gn_hours_played` | 24 | Jūsu spēļu jaunumi – Citas spēles, ko esmu spēlējis: ik pēc (stundām) [1–720] (3.2.4) |
| `gn_hours_rest` | 168 | Jūsu spēļu jaunumi – Viss pārējais: ik pēc (stundām) [6–2160] (3.2.4) |
| `gn_most_hour` | 240 | Jūsu spēļu jaunumi – Ne vairāk jautājumu Steam stundā [10–1200] (3.2.4) |
| `gn_pause` | 2 | Jūsu spēļu jaunumi – Pauze starp diviem jautājumiem (sekundes) [1–60] (3.2.4) |
| `gn_each` | 5 | Jūsu spēļu jaunumi – Jaunākie ieraksti katrai spēlei [1–20] (3.2.4) |
| `gn_keep_days` | 90 | Jūsu spēļu jaunumi – Ieraksti pazūd no saraksta pēc (dienām) [7–730] (3.2.4) |
| `gn_bundle` | 60 | Jūsu spēļu jaunumi – Krāt jaunumus vienam ziņojumam (minūtes, 0 = uzreiz) [0–1440] (3.2.4) |
| `gn_press` | izslēgta | Jūsu spēļu jaunumi – Arī preses raksti (3.2.4) |
| `gn_guess` | ieslēgta | Jūsu spēļu jaunumi – Tādi virsraksti kā “Update 1.2” skaitās kā ielāpu piezīmes arī bez Steam atzīmes (3.2.4) |
| `gn_translate` | ieslēgta | Jūsu spēļu jaunumi – Rādīt tulkoto tekstu, ja tāds ir (3.2.4) |
| `gn_open_reads` | ieslēgta | Jūsu spēļu jaunumi – Atverot ierakstu, tas tiek atzīmēts kā izlasīts (3.2.4) |
| `gn_unread` | izslēgta | Jūsu spēļu jaunumi – Sākumā rādīt tikai neizlasītos ierakstus (3.2.4) |
| `gn_view` | `all` | Jūsu spēļu jaunumi – Vispirms rādīt: `all` = Viss / `patch` = Ielāpu piezīmes / `news` = Jaunumi / `press` = Prese (3.2.4) |
| `gn_desktop` | ieslēgta | Jūsu spēļu jaunumi – Ziņojums šajā datorā (3.2.4) |
| `gn_phone` | ieslēgta | Jūsu spēļu jaunumi – Ziņojums tālrunī (3.2.4) |
| `tripwire` / `tripwire_stall` / `tripwire_diff` | ieslēgta / ieslēgta / ieslēgta | Signālstieple – Uzraudzīt spēles laiku (ieteicams) / Pateikt man, kad Steam nepieliek spēles laiku / Pateikt man, kad programma un Steam rāda atšķirīgas stundas |
| `tripwire_minutes` | 120 | Signālstieple – Minūtes bez jauna spēles laika līdz trauksmei (30–1440, ieteicams 120) |
| `tripwire_diff_hours` | 3 | Signālstieple – Atļautā starpība stundās (0,5–100, ieteicams 3) |
| `tripwire_check_minutes` | 10 | Signālstieple – Vaicāt Steam ik pēc … minūtēm (5–120, ieteicams 10) |
| `tripwire_confirm` | 3 | Signālstieple – Pārbaudes pēc kārtas līdz trauksmei (1–20, ieteicams 3) |
| `tripwire_repeat_hours` | 24 | Signālstieple – Atgādināt par to pašu problēmu pēc … stundām (0 = nekad, ieteicams 24) |
| `tripwire_learn` / `tripwire_recovered` / `tripwire_desktop` / `tripwire_phone` | ieslēgta / ieslēgta / ieslēgta / ieslēgta | Signālstieple – Iemācīties, cik vēlu Steam parasti ziņo, un vajadzības gadījumā gaidīt ilgāk (ieteicams) / Pateikt arī tad, kad atkal ir kārtībā / Ziņojums šajā datorā / Ziņojums tālrunī |
| `tripwire_restart` | ieslēgta | Signālstieple – Beigt un restartēt spēli, ko Steam vairs neieskaita (2.8.6) |
| `tripwire_catch_up` | ieslēgta | Signālstieple – Atgūt laiku, kas trūkst Steam uzskaitē (2.8.6) |
| `tripwire_tries` | 2 | Signālstieple – Mēģinājumi vienai spēlei, līdz programma padodas (2.8.6) |
| `tripwire_done_minutes` | 30 | Signālstieple – Pabeigtās spēles: pieļaujamā nobīde minūtēs (2.8.6) |
| `tripwire_ignore` | tukšs | Signālstieple – Šīs spēles nekad nepārbaudīt (AppID, atdalīti ar komatiem) |
| `dice_state` | `any` | Ko es šodien spēlēju? – Kuras spēles (2.8.0): `any` = visas, `new` = nekad īsti nespēlētas, `started` = sākta, `forgotten` = aizmirstas |
| `dice_players` | `any` | Ko es šodien spēlēju? – Kas spēlē: `any` = vienalga, `solo` = viens, `coop` = kopā (co-op), `couch` = uz viena dīvāna, `multi` = vairāki spēlētāji |
| `dice_installed` / `dice_genres` | `any` / `[]` | Ko es šodien spēlēju? – Instalētas: `any`, `yes`, `no` / Žanrs |
| `dice_time` / `dice_time_from` / `dice_reviews` | 0 / 0 / 0 | Ko es šodien spēlēju? – Izejamas ne ilgāk kā … stundās [0–500] / Izejamas vismaz … stundās [0–500] / Vismaz … % pozitīvu atsauksmju [0–100]; 0 = nav svarīgi |
| `dice_count` | 1 | Ko es šodien spēlēju? – Spēles vienā metienā [1–6] |
| `dice_weight` | `equal` | Ko es šodien spēlēju? – Uzkrīt biežāk: `equal` = visas vienādi, `new` = maz spēlētas, `reviews` = labi novērtētas, `short` = ātri izejamas, `forgotten` = sen neaiztiktas |
| `dice_new_hours` / `dice_rest_days` / `dice_repeat` | 1 / 180 / 20 | Ko es šodien spēlēju? – “Nekad īsti nespēlētas” līdz … stundām [0–100] / “Aizmirstas” pēc … dienām bez spēlēšanas [1–3650] / Neatkārtot pēdējos … ieteikumus [0–500] |
| `dice_real` / `dice_free` / `dice_family` | ieslēgta / ieslēgta / ieslēgta | Ko es šodien spēlēju? – Skaitīt tikai īstu spēlēšanu: atņemt laiku, ko idloja šī programma / Arī bezmaksas spēles / Arī Steam ģimenes spēles |
| `dice_apps` / `dice_tools` / `dice_demos` / `dice_other` / `dice_unknown` / `dice_animate` | izslēgta / izslēgta / izslēgta / izslēgta / izslēgta / ieslēgta | Ko es šodien spēlēju? – Arī programmas / Arī rīki / Arī demoversijas / Arī skaņu celiņi un citi papildinājumi / Arī spēles, par kurām trūkst ziņu / Ļaut kauliņam ripot |
| `chase_pace` / `chase_pace_hours` | `nonstop` / 12 | Panākšanas kalkulators – Manas stundas dienā (3.0.8): `nonstop` = visu diennakti, `weeks` = kā pēdējās divās nedēļās, `own` = savs skaitlis [1–24] |
| `chase_lead` | 1 | Panākšanas kalkulators – Tik stundu pārsvars skaitās kā apsteigts |
| `chase_still` / `chase_same` / `chase_nonstop` | ieslēgta / ieslēgta / ieslēgta | Panākšanas kalkulators – Rādīt šos gadījumus: Ja pārstāj / Ja turpina kā līdz šim / Ja tas darbina spēli 24/7 |
| `chase_sort` | `hours` | Panākšanas kalkulators – Secība: `hours` = vispirms visvairāk stundu, `soon` = vispirms visātrāk apsteidzamie |
| `chase_refresh_hours` | 12 | Panākšanas kalkulators – Publiskos profilus lasīt vēlreiz pēc … stundām (0 = tikai ar pogu) |
| `chase_game` / `chase_rivals` | 0 / `{}` | Panākšanas kalkulators – Atrast spēli (AppID) / Spēlētājs |
| `dice_conds` / `dice_match` | `[]` / `all` | Ko es šodien spēlēju? – Savi nosacījumi / Spēle atbilst, ja izpildās: `all` = visi nosacījumi, `any` = vismaz viens nosacījums |
| `dice_never` / `dice_last` | `[]` / `[]` | Ko es šodien spēlēju? – Nekad neieteikt (AppID) / Neatkārtot pēdējos … ieteikumus (AppID) |
| `awake_on` | ieslēgta | Datora miegs – Turēt datoru nomodā, kamēr kaut kas darbojas (2.7.9) |
| `awake_parts` | `playtime, achievements, free, cards` | Datora miegs – Turēt nomodā, kad darbojas: `playtime` = Spēles laiks, `achievements` = Sasniegumi, `free` = Bezmaksas pakotnes, `cards` = Kāršu vākšana |
| `awake_display` / `awake_paused` / `awake_standby` / `awake_battery` | izslēgta / ieslēgta / izslēgta / izslēgta | Datora miegs – Turēt ieslēgtu arī ekrānu / Arī tad, kad kaut kas tikai gaida (sava spēle, grafiks, internets, Steam) / Arī tad, kad tikai gaida jaunas spēles / Arī ar akumulatoru |
| `awake_battery_min` | 30 | Datora miegs – Ar akumulatoru tikai līdz (procenti) [5–100] |
| `inv_on` | izslēgta | Neredzams draugiem – Slēpt mani no draugiem, kamēr spēles tiek idlotas (3.2.9) |
| `inv_status` | `invisible` | Neredzams draugiem – Statuss idlošanas laikā: `invisible` = Neredzams, sarakste turpina darboties (ieteicams) / `offline` = Bezsaistē, bez sarakstes (3.2.9) |
| `inv_after` | `before` | Neredzams draugiem – Statuss pēc tam: `before` = Kā iepriekš (ieteicams) / `online` = Tiešsaistē / `away` = Prom / `busy` = Aizņemts / `nothing` = Palikt paslēptam (3.2.9) |
| `inv_parts` | `playtime, achievements, cards` | Neredzams draugiem – Slēpt mani, kad darbojas: `playtime` = Spēles laiks / `achievements` = Sasniegumi / `cards` = Kāršu vākšana (3.2.9) |
| `inv_paused` | ieslēgta | Neredzams draugiem – Palikt paslēptam, kamēr spēles ir pauzē (3.2.9) |
| `inv_own` | izslēgta | Neredzams draugiem – Rādīt mani, kamēr es pats spēlēju (3.2.9) |
| `inv_delay` | 60 | Neredzams draugiem – Atgriezties pēc pēdējās spēles (sekundes) [0–3600] (3.2.9) |
| `inv_respect` | ieslēgta | Neredzams draugiem – Neaiztikt manu statusu, ja es to pa vidu mainīju (3.2.9) |
| `inv_strict` | izslēgta | Neredzams draugiem – Sākt spēles tikai tad, kad esmu paslēpts (3.2.9) |
| `inv_window` | izslēgta | Neredzams draugiem – Tikai noteiktās stundās (3.2.9) |
| `inv_from` | 8 | Neredzams draugiem – No (stunda) [0–23] (3.2.9) |
| `inv_to` | 18 | Neredzams draugiem – Līdz (stunda) [0–23] (3.2.9) |
| `inv_tell` | `trouble` | Neredzams draugiem – Ziņojums datorā un tālrunī: `trouble` = Tikai tad, ja kaut kas neizdodas / `all` = Katru reizi / `none` = Nekad (3.2.9) |
| `after_action` | `none` | Datora miegs – Kad viss ir pabeigts: `none` = Palikt ieslēgtam, `sleep` = Aizmigt, `hibernate` = Hibernēt, `shutdown` = Izslēgties |
| `after_parts` | `playtime, achievements, free, cards` | Datora miegs – Kam jābūt pabeigtam |
| `after_idle_minutes` / `after_countdown` / `after_snooze` | 10 / 120 / 30 | Datora miegs – Neviens nelieto peli un tastatūru (minūtes, 0 = neskatīties) [0–240] / Atpakaļskaitīšana atcelšanai (sekundes) [30–3600] / “Vēlāk” gaida (minūtes) [5–480] |
| `after_schedule` / `after_respect` / `after_repeat` | izslēgta / ieslēgta / izslēgta | Datora miegs – Grafika laika beigas skaitās kā pabeigts / Gaidīt, kamēr datoru nomodā tur cita programma (filma, lejupielāde) / Katru reizi (citādi tikai vienreiz, tad atkal paliek ieslēgts) |
| `after_window` / `after_from` / `after_to` | izslēgta / 22 / 7 | Datora miegs – Tikai noteiktās stundās / No (stunda) / Līdz (stunda) |
| `after_desktop` / `after_phone` | ieslēgta / ieslēgta | Datora miegs – Ziņojums šajā datorā / Ziņojums tālrunī |
| `cost_on` | ieslēgta | Elektrības izmaksas – Rādīt elektrības izmaksas (3.0.9) |
| `cost_watts` | 60 | Elektrības izmaksas – Datora patēriņš idlošanas laikā (vati) [1–3000] (3.0.9) |
| `cost_price` / `cost_currency` | 0.373 / `EUR` | Elektrības izmaksas – Cena par kWh [0–10000] / Valūta (3.0.9) |
| `cost_anyway` | `never` | Elektrības izmaksas – Vai dators tik un tā būtu ieslēgts?: `never` = Nē, tas darbojas tikai idlošanai, `hours` = Jā, noteiktās stundās, `always` = Jā, vienmēr (3.0.9) |
| `cost_from` / `cost_to` | 8 / 23 | Elektrības izmaksas – Tik un tā ieslēgts no (stunda) / Tik un tā ieslēgts līdz (stunda) (3.0.9) |
| `cost_days` | `0, 1, 2, 3, 4, 5, 6` | Elektrības izmaksas – Šajās dienās: `0` = P, `1` = O, `2` = T, `3` = C, `4` = Pk, `5` = S, `6` = Sv (3.0.9) |
| `cost_extra_watts` | 5 | Elektrības izmaksas – Idlošanas papildu patēriņš, kamēr dators tik un tā ir ieslēgts (vati) [0–1000] (3.0.9) |
| `cost_parts` | `playtime, achievements` | Elektrības izmaksas – Kas skaitās: `playtime` = Spēles laiks, `achievements` = Sasniegumi (3.0.9) |
| `cost_main` | `month` | Elektrības izmaksas – Lielais skaitlis: `today` = Šodien, `week` = Pēdējās 7 dienas, `month` = Šis mēnesis, `year` = Šis gads, `all` = Viss reģistrētais (3.0.9) |
| `cost_night` | izslēgta | Elektrības izmaksas – Otra cena noteiktās stundās (nakts tarifs) (3.0.9) |
| `cost_night_price` / `cost_night_from` / `cost_night_to` | 0.3 / 22 / 6 | Elektrības izmaksas – Otra cena par kWh [0–10000] / Otra cena no (stunda) / Otra cena līdz (stunda) (3.0.9) |
| `net_watch` | ieslēgta | Interneta pārtraukums – Pamanīt, kad internets pazūd (ieteicams) (2.5.1) |
| `net_check_minutes` | 1 | Interneta pārtraukums – Ik pēc … minūtēm pārbaudīt, vai internets ir (1–60, ieteicams 1) (2.5.1) |
| `net_compare` | ieslēgta | Interneta pārtraukums – Pēc tam salīdzināt ar Steam (ieteicams) (2.5.1) |
| `net_compare_minutes` | 120 | Interneta pārtraukums – Dot Steam tik minūšu, lai paziņotu (30–720, ieteicams 120) (2.5.1) |
| `net_catch_up` | ieslēgta | Interneta pārtraukums – Atgūt trūkstošo spēles laiku un sasniegumus (ieteicams) (2.5.1) |
| `net_min_minutes` | 2 | Interneta pārtraukums – Ziņot tikai par pārtraukumiem no tik minūtēm (0–120, ieteicams 2) (2.5.1) |
| `net_note_back` | ieslēgta | Interneta pārtraukums – Pateikt man, kad internets atgriežas (ieteicams) (2.5.1) |
| `net_note_result` | ieslēgta | Interneta pārtraukums – Pateikt man, ko atrada salīdzināšana (ieteicams) (2.5.1) |
| `net_board` | ieslēgta | Interneta pārtraukums – Vienreiz parādīt rezultātu kā tāfeli tālruņa lietotnē (ieteicams) (2.5.1) |
| `net_desktop` | ieslēgta | Interneta pārtraukums – Ziņojums šajā datorā (2.5.1) |
| `net_phone` | ieslēgta | Interneta pārtraukums – Ziņojums tālrunī (2.5.1) |
| `net_keep` | ieslēgta | Interneta pārtraukums – Glabāt interneta pārtraukumu vēsturi. Katrs pārtraukums tiek ierakstīts šī datora kešatmiņas datubāzē ar sākumu, beigām, ilgumu un to, ko atrada salīdzināšana ar Steam. Dators un tālrunis to rāda sadaļā “Internets un IP adreses”. (2.8.5) |
| `net_keep_days` | 365 | Interneta pārtraukums – Glabāt pārtraukumus (dienas). 0 = mūžīgi. Tiek glabāti ne vairāk kā 5 000 jaunākie pārtraukumi. (2.8.5) |
| `net_keep_short` | ieslēgta | Interneta pārtraukums – Pierakstīt arī īsus pārtraukumus bez ziņojuma (2.8.5) |
| `net_public_ip` | ieslēgta | Interneta pārtraukums – Noskaidrot adresi internetā. Vaicā Cloudflare, no kuras adreses nāk šis dators, un tikai tad, kad kāds skatās pārskatu datorā vai tālrunī. Nekas cits netiek sūtīts. (2.8.5) |

## Bibliotēka
| Atslēga | Noklusējums | Nozīme |
|---|---|---|
| `include_games` / `include_free` / `include_apps` / `include_tools` / `include_extra` | ieslēgta | kas skaitās bibliotēka |
| `include_demos` | izslēgta | Demoversijas. Izslēgts: neviena demoversija nesaņem spēles laiku, lai kā to sāktu. Kas ir demoversija, saka pats Steam, nevis nosaukums. (4.0.6) |
| `include_unclear` | izslēgta | Nosaukumi, kurus Steam neatpazīst. Steam nesaka, vai tās ir demoversijas. Kamēr šis ir izslēgts, tās nesaņem spēles laiku. (4.0.6) |
| `extra_appids` | tukšs | ar roku pievienotie AppID |
| `excluded` | spēles ar pretkrāpšanas aizsardzību | nekad nesāktas |
| `hidden_games` | `[]` | Paslēptās spēles (AppID) (3.2.2) |
| `hide_places` | `library, tools, files, phone` | Slēpt: `library` = Spēles laiks un sasniegumi, `tools` = Statistika, pārskati un rīki, `files` = Saglabājumi, ekrānuzņēmumi un darbnīca, `phone` = Tālruņa lietotnes, balss un MI (3.2.2) |
| `hide_running` | izslēgta | Rādīt paslēptu spēli, kamēr tā darbojas (3.2.2) |
| `hide_alone` | izslēgta | Neidlot paslēptās spēles un neatbloķēt to sasniegumus (3.2.2) |
| `hide_sums` | ieslēgta | Ieskaitīt paslēptās spēles kopsummās un progresā (3.2.2) |
| `hide_note` | ieslēgta | Zem saraksta rādīt, cik spēļu ir paslēpts (3.2.2) |
| `auto_refresh_minutes` | 3 | pārlādēt bibliotēku izpildes laikā, 0 = izslēgts |
| `watch_for_new_games` | ieslēgta | gaidstāve beigšanas vietā |
| `pic_library` / `pic_steam_lookup` / `pic_sgdb` | ieslēgta / ieslēgta / ieslēgta | Spēļu attēli – Rādīt attēlus bibliotēkas sarakstā / Jaunāku spēļu attēlu meklēt platformā Steam / Aizpildīt robus no SteamGridDB (1.6.8) |
| `sgdb_key` | tukšs | SteamGridDB atslēga. Bez maksas: pierakstieties tur ar Steam un nokopējiet atslēgu no API lapas. Tā tiek glabāta šifrēta. |
| `pic_sgdb_style` | `any` | SteamGridDB attēlu stils: `any` = Augstāk novērtētais, jebkurš stils, `alternate` = Cits noformējums, `blurred` = Izpludināts fons, `white_logo` = Balts logotips, `material` = Plakans un vienkāršs, `no_logo` = Bez logotipa |
| `pic_sgdb_humor` / `pic_sgdb_nsfw` | izslēgta / izslēgta | Atļaut joku attēlus / Atļaut attēlus, kas atzīmēti kā pieaugušajiem |
| `pic_retry_days` | 14 | Trūkstošos attēlus meklēt vēlreiz pēc (dienas), 1–365 |
| `qt_pic_preload` / `qt_pic_prefetch` / `qt_pic_memory_mb` | ieslēgta / ieslēgta / 256 | Python: Pēc palaišanas nolasīt atmiņā visus saglabātos attēlus (ieteicams) / Klusām iegūt no Steam visas bibliotēkas trūkstošos attēlus (ieteicams) / Atmiņa attēliem (MB, ieteicams 256), 8–8192 (1.7.2, 1.7.4) |
| `pic_store_lists` | ieslēgta | Rādīt attēlus arī veikala meklēšanā un bezmaksas pakotnēs (1.7.4) |
| `spic_on` / `spic_paused` | izslēgta / izslēgta | Visa Steam veikala attēli / Jūs to pauzējāt (1.7.4) |
| `spic_scope` | `store` | Kuri attēli: `store` = Viss veikals (vispirms bibliotēka un vēlmju saraksts), `library` = Tikai mana bibliotēka, `wishlist` = Tikai mans vēlmju saraksts (1.7.4) |
| `spic_size` | `normal` | Attēlu lielums: `small` = Mazi, 231 x 87 (apmēram 12 KB katrs), `normal` = Parasti, 460 x 215 (apmēram 42 KB katrs, ieteicams), `large` = Lieli, 920 x 430 (apmēram 95 KB katrs) (1.7.4) |
| `spic_games` / `spic_dlc` / `spic_demos` / `spic_software` / `spic_other` / `spic_soon` | ieslēgta / ieslēgta / ieslēgta / ieslēgta / ieslēgta / ieslēgta | Spēļu attēli / DLC attēli / Demoversiju attēli / Programmatūras attēli / Viss pārējais (skaņu celiņi, video, modifikācijas, aparatūra) / Arī tas, kas vēl nav iznācis (1.7.4) |
| `spic_min_reviews` | 0 | Tikai spēles ar vismaz tik atsauksmēm (0 = visas) (1.7.4) |
| `spic_folder` | "" | Kur šie attēli tiek glabāti (1.7.4) |
| `spic_cap_gb` / `spic_min_free_gb` | 0 / 5 | Vieta šiem attēliem, ne vairāk kā (GB, 0 = bez ierobežojuma) / Vienmēr atstāt diskā tik brīvas vietas (GB) (1.7.4) |
| `spic_parallel` / `spic_per_second` / `spic_mbit` | 6 / 20 / 0 | Attēli vienlaikus (ieteicams 6) / Attēli sekundē, ne vairāk kā (ieteicams 20, saudzē Steam serverus) / Ātruma ierobežojums (Mbit/s, 0 = nav) (1.7.4) |
| `spic_when` | `always` | Kad ielādēt: `always` = Vienmēr, fonā (ieteicams), `idle` = Tikai tad, kad programma neko citu nedara, `window` = Tikai noteiktās stundās (1.7.4) |
| `spic_from_hour` / `spic_to_hour` | 22 / 7 | No (stunda, 0–23) / Līdz (stunda, 0–23) (1.7.4) |
| `spic_pause_playing` / `spic_refresh_days` | ieslēgta / 90 | Pauze, kamēr es spēlēju (ieteicams) / Meklēt mainītus attēlus pēc (dienas, 0 = nekad) (1.7.4) |
| `family_enabled` / `include_family` / `family_show_all` / `family_owner_column` / `family_playtime` | ieslēgta / ieslēgta / ieslēgta / ieslēgta / ieslēgta | Steam ģimene (aizņemtās spēles) (1.6.9) – Nolasīt Steam ģimeni / Ģimene (aizņemta) / Rādīt arī aizņemamās spēles, ko nekad neesmu spēlējis / Bibliotēkā rādīt kolonnu “Īpašnieks” / Nolasīt, kas kuru spēli kad spēlējis |
| `family_idle` / `family_achievements` | izslēgta / izslēgta | Idlot aizņemtās spēles (spēles laiks) / Atbloķēt sasniegumus aizņemtās spēlēs |
| `family_quiet_days` | 14 | Likt spēli mierā, ja citi to spēlējuši pēdējās … dienās (0 = izslēgts) [0–365] |
| `family_min_copies` | 1 | Tikai spēles, kas ģimenei pieder vismaz … reizes [1–6] |
| `family_max_parallel` | 0 | Aizņemtās spēles vienlaikus (0 = bez papildu ierobežojuma) [0–32] |
| `family_guard_own_days` | 0 | Likt mierā arī manas koplietotās spēles, ja citi tās spēlējuši pēdējās … dienās (0 = izslēgts) [0–365] |
| `family_skip_members` | tukšs | Nekad neidlot šo cilvēku spēles (Vārdi vai SteamID64, atdalīti ar komatiem) |
| `family_refresh_hours` | 24 | Jautāt Steam vēlreiz pēc … stundām [1–720] |

## Spēles laiks
| Atslēga | Noklusējums | Nozīme |
|---|---|---|
| `skip_above_hours` | 100 | mērķa spēles laiks, 0 = bez mērķa |
| `hours_per_game` | 12 | augšējā robeža vienai izpildei, 0 = bez |
| `max_parallel` | 30 | spēles reizē (1–32) |
| `slot_share` | izslēgta | Brīvās sasniegumu vietas izmantot spēles laikam |
| `slot_share_total` | 32 | Vietas abiem režīmiem kopā (1–32) |
| `slot_share_pick` | `most_left` | Kura spēle atbrīvo vietu: `most_left` = Vistālāk no sava mērķa / `least_left` = Vistuvāk savam mērķim / `newest` = Sākta pēdējā / `longest_run` = Visilgāk darbojas |
| `slot_share_same_game` | ieslēgta | Ja gaidošā spēle pati idlo, tā izmanto savu vietu |
| `playlist_active` | `""` | Kas darbojas (2.0.8): `""` = Visa bibliotēka / `@paid` = Tikai maksas spēles / `@free` = Tikai bezmaksas spēles / `@free_first` = Vispirms bezmaksas spēles, tad maksas spēles / `@paid_first` = Vispirms maksas spēles, tad bezmaksas spēles / `@touch` = Katru spēli dažas minūtes paspēlēt (3.0.3) / `id` = Spēlēšanas saraksti |
| `playlists` | `[]` | Spēlēšanas saraksti: `name`, `games` (≤ 32), `goal` = `endless` (līdz apturat) / `total` (līdz katrai spēlei ir X h) / `each` (X h katrai spēlei, tad stop) / `app` (mērķis no iestatījumiem), `hours`, `parallel` (Spēles vienlaikus (0 = automātiski)), `order` = `list` (kā šajā sarakstā) / `app` (kā izvēlēts virs bibliotēkas), `excluded` (Darbināt arī spēles no izņēmumu saraksta) |
| `playlist_paid` | `goal: app` | Tikai maksas spēles: `goal`, `hours`, `parallel`, `unsold` (Arī spēles, ko Steam vairs nepārdod (cena nezināma)) |
| `playlist_split` | `goal: app` | Vispirms bezmaksas spēles, tad maksas spēles / Vispirms maksas spēles, tad bezmaksas spēles / Tikai bezmaksas spēles: `goal`, `hours`, `parallel`, `fill` (Ļaut apakšējai tabulai izmantot vietas, ko augšējā atstāj tukšas), `unknown` (Spēles bez cenas), `family` (No ģimenes aizņemtās spēles) = `free` / `paid` / `skip` (3.0.3) |
| `touch_minutes` | `5` | Katru spēli dažas minūtes paspēlēt: Minūtes katrai spēlei, 1–600 (3.0.3) |
| `touch_games` | `all` | Kuras spēles: `all` = Visas spēles kopā / `free_first` / `paid_first` / `free` / `paid` (3.0.3) |
| `touch_extra_minutes` | `1` | Papildu minūtes, 0–30. Steam skaita veselas minūtes un mazliet vēlu. Ar nelielu rezervi mērķis noteikti tiek sasniegts. (3.0.3) |
| `touch_parallel` | `0` | Katru spēli dažas minūtes paspēlēt: Spēles vienlaikus (0 = automātiski), 0–32 (3.0.3) |
| `run_save_restart` | `all` | Kad saglabājat, kamēr darbojas spēles: `all` = Apturēt visas spēles, tad sākt no jauna / `needed` = Restartēt tikai tās spēles, kuru laiks mainās. Iestatījumiem ar pogu “Saglabāt”. Laiks, ko spēles darbojās, skaitās tik un tā. (3.1.6) |
| `plan_active` | `""` | Kurš plāns darbojas: `id` (3.1.7) |
| `plans` | `[]` | Plāns sastāv no blokiem, kas darbojas cits pēc cita. Katrs bloks pasaka, kuras spēles, cik ilgi un kādā secībā. `name`, `blocks`: `games` = `all` / `paid` / `free` / `list:id`; `goal` = `hours` / `random` / `each` / `price` / `combo` / `beat` / `touch` / `list` / `endless`; `hours`, `cap`, `low`, `high`, `share`, `minutes`, `parallel`, `order`, `wait`, `remember` (3.1.7) |
| `list_start_tab` | `all` | Skata pirmais saraksts: `all` = Visi / `open` = Atlikušie / `done` = Pabeigtās / `skipped` = Izlaistas (3.0.3) |
| `list_start_when` | `switch` | Kad to izvēlēties: `switch` = Katru reizi, kad pārslēdzaties uz skatu / `start` = Tikai palaižot programmu, pēc tam katrs skats atceras savu sarakstu (3.0.3) |
| `list_start_playtime` | `""` | Skata pirmais saraksts – Spēles laiks: `""` = Tāpat kā visiem skatiem (3.0.3) |
| `list_start_achievements` | `""` | Skata pirmais saraksts – Sasniegumi: `""` = Tāpat kā visiem skatiem / `checked` = Pārbaudītās (3.0.3) |
| `list_start_free` | `""` | Skata pirmais saraksts – Bezmaksas pakotnes: `""` = Tāpat kā visiem skatiem (3.0.3) |
| `slot_share_resume` | `first` | Pauzētās spēles turpina: `first` = pirmās, pirms visām citām / `queue` = parastajā secībā |
| `slot_share_batch` | 1 | Atbrīvot vietu, kad gaida tik spēļu |
| `slot_share_wait_minutes` | 60 | … vai pēc tik gaidīšanas minūtēm (0 = nekad) |
| `slot_share_keep_minutes` | 5 | Nepauzēt spēles, kas beigsies tuvāko (minūšu) laikā |
| `slot_share_min_run_minutes` | 0 | Ļaut katrai spēlei darboties vismaz (minūtes) |
| `slot_share_return_seconds` | 30 | Atdot vietu pēc (sekundes) |
| `slot_share_slow_minutes` | 30 | Atbloķēšana skaitās lēna no (minūtes vienai spēlei) |
| `slot_share_slow_max` | 0 | Lēnas atbloķēšanas vienlaikus (0 = bez papildu ierobežojuma) |
| `playtime_order` | `least_left` | secība |
| `target_mode` | `hours` | `hours`, `price`, `combo`, `beat` |
| `price_source` / `price_goal` / `price_max_hours` / `price_country` / `itad_key` | `regular` / 0.00 / 0 / `DE` / tukšs | cenas par stundu mērķis |
| `paid_on` | izslēgta | Samaksātās cenas – Pašam nolasīt pirkumu vēsturi (3.3.0) |
| `paid_days` | 1 | Samaksātās cenas – Nolasīt vēlreiz pēc (dienas) [1–30] (3.3.0) |
| `paid_else` | `regular` | Samaksātās cenas – Spēles bez zināma pirkuma: `regular` = Izmantot parasto Steam cenu / `current` = Izmantot šodienas Steam cenu / `none` = Izlaist tās (3.3.0) |
| `paid_split` | `price` | Samaksātās cenas – Vairākas spēles vienā pirkumā: `price` = Sadalīt pēc parastajām cenām / `even` = Sadalīt vienādi (3.3.0) |
| `paid_dlc` | izslēgta | Samaksātās cenas – Pieskaitīt DLC un skaņu celiņus to spēles cenai (3.3.0) |
| `paid_gifts` | ieslēgta | Samaksātās cenas – Dāvanas citiem skaitīt kā tērētu (3.3.0) |
| `paid_ingame` | ieslēgta | Samaksātās cenas – Pirkumus spēlēs skaitīt kā tērētu (3.3.0) |
| `paid_guard` | ieslēgta | Samaksātās cenas – Atdošanas aizsardzība skaita no īstās pirkuma dienas (3.3.0) |
| `paid_tell` | `deadline, cheaper` | Samaksātās cenas – Paziņot par: `deadline` = Drīz beidzas atdošanas termiņš / `cheaper` = Spēle, ko vēl varu atdot, kļuvusi lētāka (3.3.0) |
| `paid_tell_days` | 2 | Samaksātās cenas – Pateikt man tik dienu pirms termiņa [1–13] (3.3.0) |
| `paid_cheaper` | 20 | Samaksātās cenas – Pateikt man, ja lētāk vismaz par tik procentiem [1–90] (3.3.0) |
| `paid_desktop` | ieslēgta | Samaksātās cenas – Ziņojums šajā datorā (3.3.0) |
| `paid_phone` | ieslēgta | Samaksātās cenas – Ziņojums tālrunī (3.3.0) |
| `beat_kind` / `beat_next_best` / `beat_factor` / `beat_extra_hours` / `beat_min_hours` / `beat_max_hours` / `beat_min_reports` / `beat_missing` | `main` / `true` / 100 / 0 / 0 / 0 / 1 / `skip` | iziešanas laiks kā mērķis (1.6.4) |
| `igdb_client_id` / `igdb_client_secret` / `beat_column` / `beat_cache_days` | – / – / `true` / 30 | piekļuve IGDB, kolonna bibliotēkā, pēc cik dienām IGDB vaicā no jauna (1.6.4) |
| `refund_guard` / `refund_guard_days` / `refund_guard_hours` | ieslēgta / 14 / 2.0 | atdošanas aizsardzība |
| `licence_check` / `licence_retry_days` | ieslēgta / 7 | Izlaist spēles bez licences / Steam vaicāt vēlreiz pēc (dienas) [1–365] (1.7.5) |
| `dlc_check` | ieslēgta | Izlaist to DLC sasniegumus, kuru kontā nav (2.4.5) |
| `dlc_archived` | ieslēgta | Izlaist arī arhivētos sasniegumus (2.4.5) |
| `dlc_button` | ieslēgta | Virs saraksta rādīt “Trūkstošie DLC” (2.4.5) |
| `dlc_prices` | ieslēgta | Noskaidrot, cik maksā trūkstošie DLC (2.4.5) |
| `dlc_retry_days` | 7 | Šādas spēles pārbaudīt vēlreiz pēc (dienām) (2.4.5) |
| `dlc_click_minutes` | 10 | Pārbaudīt vēlreiz pēc tam, kad DLC atvērts programmā Steam (minūtes) (2.4.5) |
| `dlc_price_hours` | 24 | Trūkstošo DLC cenas glabāt (stundas) (2.4.5) |
| `achs_on` | ieslēgta | Lapa “Kopas” sasniegumu logā (2.5.9) |
| `achs_run` | ieslēgta | Automātiskā izpilde ievēro mērķus (2.5.9) |
| `achs_goal` | 100 | Mērķis katrai kopai (%) (2.5.9) |
| `achs_goal_dlc` | 100 | Mērķis katrai DLC kopai (%) (2.5.9) |
| `achs_pick` | common | Kuri ir pirmie, ja mērķis ir zem 100 %: `common` = Vispirms biežākie (ieteicams), `rare` = Vispirms retākie, `order` = Spēles secībā, `random` = Nejauši (2.5.9) |
| `achs_sort` | steam | Kopu secība: `steam` = Kā platformā Steam, `name` = Pēc nosaukuma, `least` = Vispirms mazākais progress, `most` = Vispirms lielākais progress, `size` = Vispirms lielākā kopa (2.5.9) |
| `achs_show` | visas | Kopas, kuras rādīt vispirms: `all` = Visas kopas, `open` = Vēl jāpaveic, `done` = Pie sava mērķa, `closed` = Nesasniedzami (2.5.9) |
| `achs_single` | ieslēgta | Arī spēlēm ar vienu vienīgu kopu (2.5.9) |
| `achs_column` | ieslēgta | Kolonna “Kopa” sasniegumu sarakstā (2.5.9) |
| `achs_english` | izslēgta | Kopu nosaukumi angļu valodā (2.5.9) |
| `pause_when_playing` / `pause_ignore` | ieslēgta / tukšs | pauze, kamēr spēlējat |
| `limit_watch` | ieslēgta | Pateikt man, kad es pats palaižu spēli un visas Steam vietas ir aizņemtas (1.9.9) |
| `limit_watch_action` | `room` | Kas tad notiek: `tell` = Tikai paziņot man / `room` = Pateikt man, un idlotā spēle atbrīvo vietu |
| `limit_watch_pick` | `most_left` | Kura spēle atbrīvo vietu: `most_left` = Vistālāk no sava mērķa / `least_left` = Vistuvāk savam mērķim / `newest` = Sākta pēdējā / `longest_run` = Visilgāk darbojas |
| `limit_watch_total` | 32 | Skaitās pilns, ja spēļu ir vairāk par (1–32) |
| `limit_watch_seconds` | 5 | Pārbaudīt ik pēc (sekundes) |
| `limit_watch_after_seconds` | 0 | Tikai tad, kad mana spēle ir darbojusies (sekundes) |
| `limit_watch_repeat_minutes` | 0 | Atgādināt ik pēc (minūtes, 0 = reizi katrā spēlē) |
| `limit_watch_desktop` | ieslēgta | Paziņojums šajā datorā |
| `limit_watch_phone` | ieslēgta | Ziņojums tālruņa lietotnē |
| `limit_watch_room_default` | ieslēgta | Vienreizējā pārslēgšanās uz `room` (2.1.7) ir veikta |
| `other_device_enabled` / `other_device_action` / `other_device_modes` | ieslēgta / `pause` (`notify`) / `playtime, achievements, cards` | Spēlēšana citā ierīcē |
| `other_device_check_seconds` / `other_device_resume_minutes` / `other_device_error_minutes` | 60 / 2 / 15 | Sekundes starp divām pārbaudēm / Cik minūšu gaidīt pēc spēles beigām / Turpināt pēc tik minūtēm bez atbildes (0 = gaidīt tālāk) |
| `other_device_devices` / `other_device_profile` / `other_device_nonsteam` / `other_device_skip_devices` | ieslēgta / ieslēgta / izslēgta / tukšs | Vaicāt manas pierakstītās Steam ierīces (Steam pierakstīšanās) / Vaicāt Steam profilu (Web API atslēga) / Ieskaitīt arī spēles ārpus Steam (tikai ierīču sarakstā) / Ierīces, kas neskaitās |
| `rank_card` | ieslēgta | Rādīt rangu mednieku statistikas lapā (1.9.5) |
| `rank_cards_first` | ieslēgta | Rādīt skaitļu kartītes virs rangu mednieka (3.0.1) |
| `rank_view` | `all` | Atpakaļskaitīšana un mērķi: `all` = Viss / `paid` = Tikai maksas spēles / `known` = Steam ieskaita (2.4.9) |
| `rank_table` | ieslēgta | Rādīt tabulu “viss / tikai maksas spēles” (2.4.9) |
| `rank_goal_mode` | `list` | Mērķi: `list` = no saraksta / `step` = ik pēc tik stundām |
| `rank_goals` | `10000; 20000; 50000; 100000; 250000; 500000; 1000000` | Mērķu saraksts. Atdalīti ar semikoliem, der arī 50k. Ar vārdu tas kļūst par sāncensi: Draugs = 40k. Sāncenši skaitās abos režīmos. |
| `rank_step_hours` | 2000 | Mērķis ik pēc … stundām |
| `rank_step_rows` | 5 | Cik no tiem rādīt |
| `rank_far_goal` | 100000 | Blakus otrs mērķis, stundās (0–100000000). Tāls mērķis ar savu atpakaļskaitīšanu blakus nākamā soļa atpakaļskaitīšanai. 0 to izslēdz; kad sasniegts, tas pazūd. |
| `rank_stripes` | `rows` | Iekrāsot vietu un mērķu sarakstu: `rows` = katru otro rindu / `columns` = katru otro kolonnu / `both` = rindas un kolonnas / `off` = nemaz (3.0.1) |
| `rank_clock` | `seconds` | Atpakaļskaitīšana: `seconds` = līdz sekundei / `minutes` = līdz minūtei / `days` = dienās |
| `rank_titles` | ieslēgta | Rādīt manu ranga titulu |
| `rank_decimals` | 3 | Kopējā spēles laika zīmes aiz komata (0–20). Lielajam skaitlim statistikas lapā un tālruņa lietotnē; mazās kartītes paliek īsas. Pats Steam skaita tikai minūtes, visu sīkāko programma skaita tiešraidē. Tās pulkstenis beidzas pie nanosekundēm: ps, fs un as zem tām ir tikai priekš skata. |
| `rank_split` | ieslēgta | No 4 zīmēm aiz komata sadalīt stundās, minūtēs, sekundēs, milisekundēs un tā tālāk |
| `rank_live_rate` | 10 | Atjauninājumi sekundē, ja sadalīts (1–30) |
| `rank_days` | `total` | Zem kopējā spēles laika pārrēķināt to dienās: `total` = Dienas ar decimāldaļu (730,4 dienas) / `split` = Dienas, stundas, minūtes un sekundes / `off` = Izslēgts |
| `rank_pace` | `auto` | Temps: `auto` = automātiski / `measured` = programmas izmērīts / `two_weeks` = Steam pēdējās divas nedēļas / `plan` = labākajā gadījumā (visas vietas visu diennakti) |
| `rank_window_days` | 7 | Mērīt pēdējās … dienās |
| `rank_min_hours` | 12 | Uzticēties mērījumam pēc … stundām |
| `rank_history_days` | 0 | Glabāt izmērīto vēsturi … dienas. 0 = mūžīgi. Vēsture ir viens skaitlis stundā, vēlāk viens dienā. |
| `rank_count_free` | ieslēgta | Ieskaitīt bezmaksas spēles |
| `rank_count_apps` | ieslēgta | Ieskaitīt programmas |
| `rank_count_tools` | ieslēgta | Ieskaitīt rīkus (4.0.6) |
| `rank_count_family` | izslēgta | Ieskaitīt aizņemtās ģimenes spēles |
| `rank_paid_unsold` | izslēgta | Spēles, ko vairs nepārdod, skaitīt kā maksas (2.4.9) |
| `rank_ladder` | izslēgta | Vaicāt Steam Ladder manu vietu. Nosūta uz steamladder.com jūsu Steam ID un atslēgu, neko citu. Viss augstāk redzamais darbojas bez tā. (2.1.2) |
| `ladder_key` | `""` | Steam Ladder atslēga. Nāk no jūsu konta vietnē steamladder.com. Tiek glabāta šifrēta. |
| `rank_ladder_area` | `country` | Rādīt sāncenšus no: `country` = manas valsts / `region` = mana reģiona (3.0.0) / `world` = visas pasaules |
| `rank_ladder_minutes` | 10 | Ielādēt Steam Ladder skaitļus no jauna ik pēc … minūtēm. 0 = tikai ar pogu. (3.0.0) |
| `rank_ladder_rows` | 5 | Cik sāncenšu rādīt |
| `rank_ladder_patron` | izslēgta | Atbalstu Steam Ladder vietnē Patreon. Steam Ladder tad pats katru stundu atjaunina jūsu profilu. Programma to vairs neierosina, tā tikai ielādē skaitļus. (4.0.7) |
| `rank_ladder_refresh` | ieslēgta | Pirms vaicāšanas likt Steam Ladder vēlreiz nolasīt manu profilu. Bez šī jūsu vieta var balstīties uz vecām stundām. Ne biežāk kā ik pēc 4 stundām. (2.9.2) |
| `rank_ladder_refresh_hours` | 4 | Likt manas stundas nolasīt vēlreiz ik pēc … stundām. Noteiktos laikos, skaitot no pusnakts. 4 = plkst. 0, 4, 8, 12, 16 un 20. Ja Steam Ladder atsaka, programma mēģina vēlreiz katru minūti. (3.0.0) |
| `rank_places` | ieslēgta | Rādīt nākamās vietas, arī tālu zem labāko 100 (2.9.2) |
| `rank_place_rows` | 5 | Cik nākamo vietu rādīt (2.9.2) |
| `rank_place_step` | 0 | Soļi starp vietām. 1 = katra atsevišķa vieta. 0 = automātiski: apaļi skaitļi, kas der jūsu vietai. (2.9.2) |
| `rank_place_since` | `day` | Salīdzināt manu vietu ar: `day` = iepriekšējo dienu, `week` = pirms nedēļas, `month` = pirms mēneša, `start` = pašu pirmo skatienu (2.9.2) |
| `party_on` | ieslēgta | Svinēt, kad kopējais spēles laiks sasniedz mērķi (3.0.7) |
| `party_goals` | `20000` | Mērķi, ko svinēt. Atdaliet tos ar ; un, ja gribat, dodiet nosaukumu: 20k; Puse = 50000 (3.0.7) |
| `party_source` | `own` | Svinēt: `own` = tikai šos mērķus / `countdown` = atpakaļskaitīšanas mērķus / `both` = abus (3.0.7) |
| `party_view` | `all` | Kopējais laiks, kas skaitās: `all` = Viss / `paid` = Tikai maksas spēles / `known` = Steam ieskaita (3.0.7) |
| `party_late_days` | 7 | Atgūt svinības līdz … dienām vēlāk. Mērķiem, kas sasniegti, pirms programma tos varēja nosvinēt. 0 = nekad. (3.0.7) |
| `party_show` | `note` | Datorā: `note` = maza zīmīte ar pogu / `open` = uzreiz attēls, ja logs ir priekšplānā / `off` = nekas, tikai rinda statistikā (3.0.7) |
| `party_animate` | ieslēgta | Ļaut nobirt mazliet konfeti (3.0.7) |
| `party_wait_play` | ieslēgta | Pagaidīt, kamēr spēlēju (3.0.7) |
| `party_quiet` | ieslēgta | Kluso stundu laikā pagaidīt (3.0.7) |
| `party_quiet_from` | 22 | Kluss no (stunda) (3.0.7) |
| `party_quiet_to` | 8 | Kluss līdz (stunda) (3.0.7) |
| `party_phone` | ieslēgta | Pateikt arī tālruņa lietotnei (3.0.7) |
| `party_humor` | ieslēgta | Viens sauss teikums zem skaitļa (3.0.7) |
| `party_pic_form` | `wide` | Formāts: `wide` = plats (1920 × 1080) / `square` = kvadrātveida (1080 × 1080) / `story` = stāvs (1080 × 1920) (3.0.7) |
| `party_pic_look` | `auto` | Krāsas: `auto` = kā logam / `dark` = tumšas / `light` = gaišas (3.0.7) |
| `party_pic_name` | – | Vārds attēlā. Atstājiet tukšu, lai attēlā nebūtu vārda. (3.0.7) |
| `party_pic_date` | ieslēgta | Datums attēlā (3.0.7) |
| `party_pic_days` | ieslēgta | Dienas bez pārtraukuma attēlā (3.0.7) |
| `party_pic_games` | ieslēgta | Spēļu skaits attēlā (3.0.7) |

## Sasniegumi
| Atslēga | Noklusējums | Nozīme |
|---|---|---|
| `achievements_max_parallel` | 1 | spēles reizē |
| `achievements_max` | 0 | ne vairāk kā spēlei, 0 = visi |
| `achievements_delay_seconds` / `achievements_delay_max_seconds` | 0 / 0 | pauze starp sasniegumiem |
| `achievements_natural` | izslēgta | vispirms biežākie |
| `ach_pace_mode` | `manual` | Secība un pauzes: `manual` = Ar roku (sava pauze sekundēs) / `global` = Pēc pasaules atbloķēšanas rādītājiem / `friend` = Kā drauga publiskajā profilā |
| `ach_pace_basis` | `game` | Laiks norādīts kā `game` = stundas uz spēli / `achievement` = vidēji minūtes uz sasniegumu |
| `ach_pace_hours` | 10 | Stundas visiem spēles sasniegumiem |
| `ach_pace_minutes` | 15 | Minūtes uz sasniegumu (vidēji) |
| `ach_pace_even_share` | 25 | Laika daļa, kas sadalīta vienmērīgi (%) |
| `ach_pace_jitter` | 30 | Katras pauzes nejauša novirze (± %) |
| `ach_pace_min_gap_seconds` | 20 | Īsākā pauze (sekundes) |
| `ach_pace_max_gap_minutes` | 180 | Garākā pauze (minūtes, 0 = bez ierobežojuma) |
| `ach_pace_first_delay_minutes` | 5 | Gaidīt pirms pirmā sasnieguma (minūtes) |
| `ach_pace_friend` | – | Draugs (SteamID64, profila saite vai izvēlēts vārds) |
| `ach_pace_friend_speed` | 1 | Ātrums (2 = divreiz ātrāk nekā draugs) |
| `ach_pace_missing` | `global` | Sasniegumi, kuru draugam nav: `global` = atbloķēt pēc tam pēc pasaules rādītāja / `blend` = atbloķēt pa vidu, kur atbilst pasaules rādītājs / `skip` = atstāt bloķētus |
| `ach_pace_fallback` | `global` | Ja profils par spēli neko nerāda: `global` = izmantot pasaules atbloķēšanas rādītājus / `skip` = atstāt spēli mierā |
| `ach_pace_more` | – | Vēl profili (atdalīti ar komatiem) (2.5.4) |
| `ach_pace_pick` | `first` | Ja ir vairāki profili: `first` = ņemt pirmo, kas der / `most` = ņemt to, kuram ir visvairāk sasniegumu (2.5.4) |
| `ach_pace_take` | `both` | Ņemt no profila: `both` = secību un pauzes / `order` = tikai secību (2.5.4) |
| `ach_pace_stretch` | `speed` | Spēles ilgums: `speed` = kā profilā, mainīts ar ātrumu / `total` = izstiept vai saspiest līdz zemāk iestatītajam laikam (2.5.4) |
| `ach_pace_min_cover` | 20 | Cik sasniegumiem profilā jābūt ar atbloķēšanas laiku (%, 0 = vienalga) (2.5.4) |
| `ach_pace_max_bulk` | 50 | Izlaist profilu, ja vienā mirklī iegūts vairāk nekā (%, 100 = nekad) (2.5.4) |
| `ach_pace_keep_days` | 30 | Glabāt veidnes (dienas, 0 = vaicāt Steam katru reizi) (2.5.4) |
| `ach_pace_night` | izslēgta | Naktī neko neatbloķēt (2.5.4) |
| `ach_pace_night_from` | 23 | Kluss no (stunda) (2.5.4) |
| `ach_pace_night_to` | 7 | Kluss līdz (stunda) (2.5.4) |
| `ach_pace_night_spread` | 45 | Turpināt nejauši līdz … minūtēm pēc nakts (2.5.4) |
| `ach_pace_games` | – | Savs profils šai spēlei (2.5.4) |
| `ach_fast_*` | `effort`, 0, 0, 0 … | Ātrākie 100 %: secība (`effort`, `rarest`, `open`, `progress`, `hours`), visvairāk atlikušo sasniegumu, zemākais rādītājs, mazākais progress, kuras spēles ir izlaistas, reto svars |
| `ach_rates_days`, `ach_scan_parallel`, `ach_scan_delay_ms` | 30, 4, 200 | Cik ilgi pasaules rādītāji paliek svaigi, cik spēļu lasa reizē, pauze starp diviem pieprasījumiem |
| `ach_guide_*` | `steam` | Ceļvežu meklēšana: vietne (`steam`, `google`, `duckduckgo`, `bing`, `youtube`, `custom`), sava adrese, papildu vārdi, precīza frāze, secība platformā Steam |
| `ach_chart_*` | 90, `day`, `auto` | Diagramma: laikposms dienās (0 = viss), stabiņš par `day`/`week`/`month`/`year`, avots, logaritmiska skala, uzkrātā summa |
| `ach_count_library` | ieslēgta | skaitīt katru bibliotēkas sasniegumu |
| `ach_count_steam` | ieslēgta | skaitīt kā Steam profils (1.0.9) |
| `ach_table_on` | ieslēgta | Sasniegumu cilnē rādīt tabulu “bibliotēka, bezmaksas pakotnes, viss Steam” (2.2.1) |
| `ach_table_games` | ieslēgta | Kolonna ar spēļu skaitu (2.2.1) |
| `ach_table_have` | ieslēgta | Kolonna ar to, kas jums jau ir (2.2.1) |
| `ach_table_gone` | izslēgta | Ieskaitīt arī spēles, kas vairs netiek pārdotas (2.2.1) |
| `ach_table_only_games` | izslēgta | “Visas spēles platformā Steam”: tikai īstas spēles, bez demoversijām un programmatūras (2.2.1) |
| `perfect_on` | `true` | Uzraudzīt spēles, kurām ir 100 % (3.2.0) |
| `perfect_hours` | `12` | Skatīties ik pēc (stundām) (1–168) (3.2.0) |
| `perfect_tell` | `["new", "gone"]` | Paziņot par: `new` Pievienoti jauni sasniegumi / `gone` Sasniegumi tika atiestatīti / `back` Spēlei atkal ir 100 % (3.2.0) |
| `perfect_min` | `1` | Ziņot no tik jauniem sasniegumiem (1–100) (3.2.0) |
| `perfect_again` | `"run"` | Kad sasniegumu režīms atbloķē jaunos: `run` Nākamajā reizē, kad tas darbojas / `wait` Tikai pēc dažām dienām / `hand` Tikai tad, kad es saku (3.2.0) |
| `perfect_wait_days` | `7` | Gaidīt tik dienu (1–90) (3.2.0) |
| `perfect_family` | `false` | Arī no Steam ģimenes aizņemtās spēles (3.2.0) |
| `perfect_keep_days` | `365` | Spēles, kurām atkal ir 100 %, paturēt sarakstā (dienas) (0–3650) (3.2.0) |
| `perfect_desktop` | `true` | Ziņojums šajā datorā (3.2.0) |
| `perfect_phone` | `true` | Ziņojums tālrunī (3.2.0) |
| `catalog_cache` | izslēgta | glabāt kešatmiņā atbildes par visām Steam programmām, ne tikai par jūsu bibliotēku (1.1.9) |
| `cache_dir` | tukšs | sava mape visām kešatmiņām; tukšs = `<data folder>\cache` (1.1.9) |
| `log_dir` | tukšs | sava mape žurnāla failiem; tukšs = datu mape (1.8.3) |
| `move_compare` | `content` | kā salīdzina pārvietoto kopiju: `content` vai `size` (1.8.3) |
| `move_originals` | `delete` | oriģināli pēc pārvietošanas: `delete` vai `keep` (1.8.3) |
| `connect_settings` | `old` | kura iestatījumi ir spēkā, pievienojot vecu mapi: `old` (mapes) vai `new` (šī datora) (2.1.5) |
| `achievements_order` | `progress` | secība |

## Bezmaksas pakotnes
| Atslēga | Noklusējums | Nozīme |
|---|---|---|
| `free_include_games` / `_demos` / `_dlc` / `_software` / `_soundtracks` / `_mods` | iesl./izsl./iesl./iesl./izsl./izsl. | veidi |
| `free_only_achievements` / `free_only_trading_cards` | ieslēgt / izslēgt | īpašības |
| `free_skip_owned` / `free_owned_from_steam` / `free_precheck` / `free_skip_ignored` | ieslēgta | pārbaudes pirms aktivizēšanas |
| `free_only_wishlist` / `free_only_promos` | izslēgta | sašaurināt izvēli |
| `free_reload_search` / `free_reload_details` / `free_reload_auto_skips` / `free_reload_manual_skips` | ieslēgta / ieslēgta / ieslēgta / izslēgta | 🔄 pārlādes dialogs: kas tiek izdzēsts (pēdējā izvēle tiek atcerēta) |
| `free_window_limit` / `free_window_minutes` / `free_cooldown_minutes` | 30 / 90 / 91 | Steam aktivizēšanas ierobežojums |
| `free_random_checks` | 2 | nejaušas pakotnes, kas izšķir pēc noraidījuma, 0 = līdz kāda izdodas |
| `free_request_delay` | 1.5 | sekundes starp pieprasījumiem |
| `free_include_playtests` / `free_playtest_request` | izslēgta / izslēgta | spēles testi (playtest) kā veids; pieprasīt piekļuvi slēgtajiem |
| `free_min_rating` / `free_min_reviews` / `free_keep_unrated` / `free_rating_from_base` | 0 / 0 / izslēgta / ieslēgta | mazākais vērtējums %, mazākais atsauksmju skaits, paturēt nosaukumus bez atsauksmēm, lietot pamatspēles vērtējumu |
| `free_tags_include` / `free_tags_exclude` / `free_tags_mode` | – / – / jebkāds | vēlamie Steam birku ID / nevēlamas; `any` vai `all` |
| `free_languages` / `free_languages_mode` / `free_language_audio` / `free_keep_unknown` | – / jebkāds / izslēgta / ieslēgta | Steam valodu numuri; `any` vai `all`, tikai ar pilnu audio, paturēt nosaukumus bez datiem |
| `free_pause_when_playing` / `free_pause_resume_minutes` | ieslēgta / 0 | pauzēt aktivizēšanu, kamēr spēlējat; papildu minūtes pēc spēles aizvēršanas |
| `free_watch_hours` / `free_watch_claim` | 0 / ieslēgta | sargs |
| `free_live` / `free_live_minutes` | ieslēgta / 5 | lasīt Steam izmaiņu sarakstu; minūtes starp divām skatīšanās reizēm (1–1440) |
| `free_live_first` / `free_live_tell` | visas / visas | kas nonāk priekšā / par ko tiek ziņots: `all`, `timed` (tikai ar beigu datumu), `off` |
| `free_live_claim` | izslēgta | atradumus pievienot uzreiz, pat ja Bezmaksas pakotnes nedarbojas |
| `free_live_unreleased` / `free_live_recheck_hours` / `free_live_keep_days` | ieslēgta / 6 / 30 | atcerēties pakotnes, kas vēl nav iznākušas; skatīties tās vēlreiz ik pēc … stundām; atradumu aizmirst pēc … dienām |
| `free_live_catalog` | ieslēgta | ierakstīt mainītās spēles Steam katalogā (vajag `catalog_cache`) |
| `free_dlc` | ieslēgta | Meklēt bezmaksas DLC katrai spēlei (2.4.6) |
| `free_dlc_own` | ieslēgta | Arī spēles, kas jums jau ir (2.4.6) |
| `free_dlc_first` | jauna | Rindas priekšgalā: `new` = Tikko pievienoto spēļu DLC, `all` = Visus bezmaksas DLC, `off` = Nevienu, paturēt saraksta secību (2.4.6) |
| `free_dlc_claim` | jauna | Pievienot bez “Sākt”: `new` = Uzreiz pēc to spēles pievienošanas, `all` = Visus, `off` = Nekad, tikai kamēr darbojas Bezmaksas pakotnes (2.4.6) |
| `free_dlc_always` | ieslēgta | Arī tad, ja DLC augstāk ir izslēgti (2.4.6) |
| `free_dlc_steam` | izslēgta | Atvērt programmā Steam tos DLC, kurus var pievienot tikai pats Steam (2.4.6) |
| `free_dlc_tell` | ieslēgta | Paziņot, kad kādi ir atrasti (2.4.6) |
| `free_dlc_days` | 14 | Spēli apskatīt vēlreiz pēc (dienām) (2.4.6) |
| `free_dlc_pause_ms` | 1000 | Pauze starp diviem jautājumiem (ms) (2.4.6) |
| `pipeline_loop` | ieslēgta | bezgalīgs cikls: nākamās pakotnes pēc atpūtas (pārējie norises soļi tika noņemti versijā 1.0.5) |

## Rīki
| Atslēga | Noklusējums | Nozīme |
|---|---|---|
| `cards_parallel` / `cards_check_minutes` | 4 / 20 | kolekcijas kārtis |
| `cards_order` | fewest_drops | Secība: `fewest_drops` vispirms vismazāk atlikušo kāršu, `most_drops` vispirms visvairāk atlikušo kāršu, `least_played` vispirms vismazāk spēlētās, `most_played` vispirms visvairāk spēlētās, `name` pēc nosaukuma, `appid` pēc AppID, `random` nejauši (1.6.1) |
| `cards_warmup_hours` / `cards_warmup_parallel` | 0 / 20 | Iesildīšanās: spēles ar mazāk stundām par šo vispirms darbina kopā (0 = izslēgts) / Spēles vienlaikus iesildīšanās laikā (1.6.1) |
| `cards_mode` | `sweep` | Kolekcijas kārtis – Kā: `sweep` = Vienā piegājienā (ieteicams) / `all` = Visas vienlaikus / `own` = Savi skaitļi (3.0.4) |
| `cards_sweep_hours` | 3.0 | Kolekcijas kārtis – Stundas, kas spēlei vispirms vajadzīgas (3.0.4) |
| `cards_quick_minutes` | 5 | Kolekcijas kārtis – Skatīties pēc jaunām kārtīm ik pēc (minūtēm) (3.0.4) |
| `cards_skip_hours` | 6.0 | Kolekcijas kārtis – Stundas bez kārts, līdz pārējās iet pirmās (3.0.4) |
| `cards_hold_others` | ieslēgta | Kolekcijas kārtis – Pa to laiku apturēt Spēles laiku un Sasniegumus (3.0.4) |
| `cards_tell` | `card` | Kolekcijas kārtis – Ziņojums tālrunim: `card` = par katru kārti / `game` = par katru pabeigto spēli / `end` = tikai kad viss ir pabeigts / `off` = nekad (3.0.4) |
| `cw_on` | izslēgta | Kāršu sargs – Pašam meklēt atvērtās kolekcijas kārtis (3.3.1) |
| `cw_hours` | 12 | Kāršu sargs – Skatīties ik pēc (stundām) [1–168] (3.3.1) |
| `cw_do` | `start` | Kāršu sargs – Kad ir atvērtas kārtis: `start` = Savākt tās / `tell` = Tikai paziņot man (3.3.1) |
| `cw_which` | `all` | Kāršu sargs – Kuras kārtis skaitās: `all` = Visas atvērtās kārtis / `new` = Tikai kārtis, kas nākušas klāt kopš pēdējās apskates (3.3.1) |
| `cw_only` | izslēgta | Kāršu sargs – Vākt tikai no spēlēm, kurās ir jaunas kārtis (3.3.1) |
| `cw_min` | 1 | Kāršu sargs – Sākt tikai no tik daudzām atvērtām kārtīm [1–100] (3.3.1) |
| `cw_busy` | `now` | Kāršu sargs – Ja darbojas spēles laiks vai sasniegumi: `now` = Kārtis sākt tik un tā / `wait` = Gaidīt, līdz tie ir pabeigti (3.3.1) |
| `cw_refund` | ieslēgta | Kāršu sargs – Likt mierā spēles, kuras vēl var atdot (3.3.1) |
| `cw_desktop` | ieslēgta | Kāršu sargs – Ziņojums šajā datorā (3.3.1) |
| `cw_phone` | ieslēgta | Kāršu sargs – Ziņojums tālrunī (3.3.1) |
| `market_sell_enabled` | izslēgta | Atļaut pārdošanu (vienmēr ar priekšskatījumu un jautājumu) (1.6.1) |
| `market_strategy` | zemākā | Cenas kārtula: `lowest` tāda pati kā lētākajam piedāvājumam, `undercut` mazliet zem lētākā piedāvājuma, `median` pēdējo pārdevumu mediāna, `higher` lielākais no piedāvājuma un mediānas (1.6.1) |
| `market_undercut` | 1 | Lētāk par (centi) (1.6.1) |
| `market_adjust_percent` | 0 | Paaugstināt vai pazemināt cenu (%) (1.6.1) |
| `market_min_price` | 0.05 | Zemākā cena, ko maksā pircējs (1.6.1) |
| `market_review_above` | 2 | Virs šīs cenas tikai pa vienam (0 = izslēgts) (1.6.1) |
| `market_keep_copies` | 1 | Katra priekšmeta eksemplāri, kas paliek (1.6.1) |
| `market_keep_foil` | ieslēgta | Nekad nepārdot spīdīgās kārtis (1.6.1) |
| `market_kinds` | kārts | “Ieteikt” izvēlas: `card` Kārts, `foil` Spīdīgā kārts, `booster` Kāršu paka, `background` Fons, `emoticon` Emocijzīme, `gems` Dārgakmeņi, `other` Cits (1.6.1) |
| `market_exclude` | "" | Nekad nepārdot šo spēļu priekšmetus (AppID) (1.6.1) |
| `market_daily_items` | 50 | Ne vairāk gabalu dienā (0 = bez ierobežojuma) (1.6.1) |
| `market_daily_value` | 0 | Ne lielāka summa dienā (0 = bez ierobežojuma) (1.6.1) |
| `market_price_pause` | 4 | Pauze starp cenām (sekundes) (1.6.1) |
| `market_sell_pause` | 10 | Pauze starp pārdošanām (sekundes) (1.6.1) |
| `market_sell_block` | 0 | Garāks pārtraukums pēc tik priekšmetiem (0 = nekad) (3.2.5) |
| `market_sell_rest` | 5 | Šī pārtraukuma ilgums (minūtes) (3.2.5) |
| `market_sell_waiting` | 0 | Gaidīt, kamēr neapstiprināti ir tik piedāvājumi (0 = nepārbaudīt) (3.2.5) |
| `market_sell_order` | `list` | Pārdošanas secība: `list` = kā sarakstā, `dear` = vispirms dārgākie, `cheap` = vispirms lētākie, `game` = spēle pēc spēles (3.2.5) |
| `market_backoff_minutes` | 5 | Gaidīt pēc “par daudz pieprasījumu” (minūtes) (1.6.1) |
| `market_price_hours` | 12 | Izmantot cenu (stundas) (1.6.1) |
| `market_currency` | 3 | Valūta, kamēr maks nav zināms (1.6.1) |
| `market_destroy_enabled` | izslēgta | Atļaut dārgakmeņus, nozīmītes un kāršu pakas (nevar atsaukt) (1.6.1) |
| `market_orders_with_prices` | izslēgta | “Iegūt cenas” vaicā arī augstāko pirkšanas pieprasījumu (1.8.9) |
| `market_order_min_percent` | 70 | Pārdot pirkšanas pieprasījumam tikai no šādas daļas no lētākā piedāvājuma (%, 0 = vienmēr) (1.8.9) |
| `market_order_levels` | 1 | Cik pirkšanas pieprasījumu cenu pakāpes izmantot (1.8.9) |
| `market_reprice_raise` | ieslēgta | Jaunās cenas drīkst būt arī augstākas (1.8.9) |
| `market_reprice_max_drop` | 50 | Nekad nepazemināt cenu vairāk par (%) (1.8.9) |
| `market_reprice_min_change` | 1 | Mazākas cenu izmaiņas neaiztikt (centi) (1.8.9) |
| `market_reprice_min_days` | 0 | Tikai piedāvājumi, kas ir vismaz tik dienu veci (1.8.9) |
| `market_booster_keep` | 0 | Katras spēles kāršu pakas, kas paliek neatvērtas (1.8.9) |
| `market_booster_gems_keep` | 0 | Dārgakmeņi, kurus paturēt (1.8.9) |
| `market_booster_untradable` | izslēgta | Izmantot arī dārgakmeņus, no kuriem paka kļūst nemaināma (1.8.9) |
| `market_booster_max` | 10 | Ne vairāk kāršu paku vienā reizē (0 = bez ierobežojuma) (1.8.9) |
| `market_trade_bot` | ieslēgta | Rādīt trūkstošās kārtis, kas ir maiņas botam (SteamCardExchange) (1.9.1) |
| `market_trade_filter` | visas | Nozīmīšu saraksts rāda: `all` visas nozīmītes, `some` tikai ar kārtīm, kas ir maiņas botam, `complete` tikai tad, ja maiņas botam ir visas trūkstošās kārtis (1.9.1) |
| `market_trade_max_missing` | 0 | Ar šo filtru: trūkstošās kārtis, ne vairāk kā (0 = vienalga) (1.9.1) |
| `market_trade_max_credits` | 0 | Ar šo filtru: kredīti par kārti, ne vairāk kā (0 = vienalga) (1.9.1) |
| `market_trade_auto` | izslēgta | Vaicāt maiņas botam ikreiz, kad ielādē nozīmītes (1.9.1) |
| `market_trade_details` | ieslēgta | “Trūkstošās kārtis” nolasa arī maiņas bota lapu par šo spēli (1.9.1) |
| `market_trade_hours` | 6 | Izmantot maiņas bota krājumu (stundas) (1.9.1) |
| `inventory_filter` | {} | Filtrs (1.9.3) |
| `inventory_protect` | [] | Aizsargāt / noņemt aizsardzību (1.9.3) |
| `inventory_kinds` | card, foil, booster, background, emoticon, other | “Pārdot visu” ietver (1.9.3) |
| `inventory_keep_copies` | 0 | Katra priekšmeta eksemplāri, kas paliek (1.9.3) |
| `inventory_keep_foil` | izslēgta | Nekad nepārdot spīdīgās kārtis (1.9.3) |
| `inventory_min_price` | 0.03 | Zemākā cena, ko maksā pircējs (1.9.3) |
| `inventory_review_above` | 2.0 | Virs šīs cenas tikai pa vienam (0 = izslēgts) (1.9.3) |
| `inventory_daily_items` | 0 | Ne vairāk gabalu dienā (0 = bez ierobežojuma) (1.9.3) |
| `inventory_daily_value` | 0.0 | Ne lielāka summa dienā (0 = bez ierobežojuma) (1.9.3) |
| `inventory_fresh_hours` | 6 | Pirms pārdošanas vēlreiz vaicāt cenas, kas vecākas par (stundas) (1.9.3) |
| `inventory_autoload` | ieslēgta | Ielādēt inventāru, kad šī lapa tiek atvērta (1.9.3) |
| `inventory_autoprice` | izslēgta | Uzreiz pēc ielādes iegūt cenas (1.9.3) |
| `inventory_skip_games` | "" | Neielādēt šo spēļu inventārus (AppID) (1.9.3) |
| `inventory_load_pause` | 3.0 | Pauze starp diviem inventāriem (sekundes) (1.9.3) |
| `inventory_double` | market | Dubultklikšķis (1.9.3) |
| `inventory_columns` | name, game, kind, count, net, total, state | Kolonnas (1.9.3) |
| `inventory_old_prices` | ieslēgta | Turpināt rādīt vecās cenas (pelēkas), līdz ir jaunas (2.3.8) |
| `inventory_worth` | ieslēgta | Reizi dienā pierakstīt, cik vērts ir inventārs (2.3.8) |
| `inventory_history_auto` | izslēgta | Ielādēt cenu vēsturi kopā ar cenām (vēl viens jautājums katram priekšmetam) (2.3.8) |
| `inventory_update_days` | 1 | Mani priekšmeti (saturs un cenas) (2.4.4) |
| `inventory_history_hours` | 168 | Cenu vēsturi vaicāt vēlreiz pēc (stundas) (2.3.8) |
| `inventory_history_days` | 0 | Cik vēstures dienu glabāt katram priekšmetam (0 = visu) (2.3.8) |
| `inventory_log_keep` | izslēgta | Cik ilgi glabāt (2.4.0) |
| `inventory_log_own_days` | 60 | Savs dienu skaits (vecāki ieraksti tiek dzēsti) (2.4.0) |
| `inventory_log_counts` | ieslēgta | Pierakstīt, kad mainās gabalu skaits (2.4.0) |
| `inventory_log_prices` | ieslēgta | Pierakstīt, kad mainās cena (2.4.0) |
| `inventory_log_step` | izmaiņa | Cik cieši sekot cenām (2.4.0) |
| `inventory_log_auto_hours` | 24 | Pašam nolasīt inventāru ik pēc … stundām (0 = tikai tad, kad nospiežat “Ielādēt”) (2.4.0) |
| `inventory_log_auto_prices` | izslēgta | Tad vaicāt arī cenas (viens jautājums katram priekšmetam) (2.4.0) |
| `inventory_log_items` | {} | Šim priekšmetam glabāt (2.4.0) |
| `wishlist_check_hours` / `wishlist_min_discount` / `wishlist_max_price` / `wishlist_country` | 0 / 50 / 0 / auto | piedāvājumu signāls |
| `wp_scope` | `all` | Vēlmju saraksts un piedāvājumu signāls – Paziņot par: `all` = visām vēlmju saraksta spēlēm / `own` = tikai spēlēm ar savu vēlmes cenu (3.3.3) |
| `wp_low` | `off` | Vēlmju saraksts un piedāvājumu signāls – Visas spēles: arī pie zemākās cenas: `off` = nē / `match` = kad tā ir sasniegta / `new` = tikai tad, kad ir vēl lētāk (3.3.3) |
| `wp_ends` | 0 | Vēlmju saraksts un piedāvājumu signāls – Atgādināt man … stundas pirms piedāvājuma beigām (0 = nē) [0–168] (3.3.3) |
| `wp_desktop` | ieslēgta | Vēlmju saraksts un piedāvājumu signāls – Ziņojums šajā datorā (3.3.3) |
| `wp_phone` | ieslēgta | Vēlmju saraksts un piedāvājumu signāls – Ziņojums tālrunī (3.3.3) |
| `savegame_dir` / `savegame_keep` | datu mape / 10 | saglabājumi |
| `asv_on` | izslēgta | Dublēt saglabājumus automātiski – Dublēt pēc spēlēšanas (3.3.4) |
| `asv_keep` | 5 | Dublēt saglabājumus automātiski – Automātiskās rezerves kopijas katrai spēlei (0 = visas) [0–999] (3.3.4) |
| `asv_scope` | `all` | Dublēt saglabājumus automātiski – Kuras spēles: `all` = Visas, ko spēlēju / `only` = Tikai sarakstā esošās / `except` = Visas, izņemot sarakstā esošās (3.3.4) |
| `asv_games` | `[]` | Dublēt saglabājumus automātiski – Spēļu saraksts (AppID) (3.3.4) |
| `asv_wait` | 20 | Dublēt saglabājumus automātiski – Sekundes, cik gaidīt pēc spēles beigām [5–600] (3.3.4) |
| `asv_start` | izslēgta | Dublēt saglabājumus automātiski – Dublēt arī tad, kad spēle sākas (3.3.4) |
| `asv_every` | 0 | Dublēt saglabājumus automātiski – Arī spēlēšanas laikā, ik pēc … minūtēm (0 = nē) [0–240] (3.3.4) |
| `asv_min` | 0 | Dublēt saglabājumus automātiski – Tikai pēc vismaz … spēlēšanas minūtēm [0–120] (3.3.4) |
| `asv_days` | 0 | Dublēt saglabājumus automātiski – Dzēst automātiskās rezerves kopijas pēc … dienām (0 = nekad) [0–3650] (3.3.4) |
| `asv_max_mb` | 500 | Dublēt saglabājumus automātiski – Izlaist spēles, kuru saglabājumi pārsniedz … MB [1–100000] (3.3.4) |
| `asv_total_mb` | 0 | Dublēt saglabājumus automātiski – Vieta visām automātiskajām rezerves kopijām kopā MB (0 = bez ierobežojuma) [0–10000000] (3.3.4) |
| `asv_tell` | `trouble` | Dublēt saglabājumus automātiski – Ziņojumi par automātiskajām rezerves kopijām: `trouble` = Tikai tad, ja kaut kas nogāja greizi / `all` = Pēc katras rezerves kopijas / `none` = Nekad (3.3.4) |
| `asv_desktop` | ieslēgta | Dublēt saglabājumus automātiski – Ziņojums šajā datorā (3.3.4) |
| `asv_phone` | ieslēgta | Dublēt saglabājumus automātiski – Ziņojums tālrunī (3.3.4) |
| `lv_on` | izslēgta | Steam līmenis – Regulāri apskatīt manu līmeni (3.3.5) |
| `lv_hours` | 12 | Steam līmenis – Skatīties ik pēc (stundām) [1–168] (3.3.5) |
| `lv_goal` | `next` | Steam līmenis – Mērķis: `next` = Nākamais līmenis / `ten` = Nākamais pilnais desmits (jauna vitrīna) / `own` = Savs līmenis (3.3.5) |
| `lv_own` | 100 | Steam līmenis – Mans mērķis: līmenis [1–5000] (3.3.5) |
| `lv_badge` | 5 | Steam līmenis – Izgatavot nozīmītes līdz šim līmenim [1–5] (3.3.5) |
| `lv_foil` | izslēgta | Steam līmenis – Arī spīdīgās nozīmītes (dārgi) (3.3.5) |
| `lv_skip_drops` | ieslēgta | Steam līmenis – Izlaist spēles, kurās kārtis vēl krīt par velti (3.3.5) |
| `lv_step` | 0 | Steam līmenis – Ne vairāk vienam nozīmītes līmenim (0 = bez ierobežojuma) [0–1000] (3.3.5) |
| `lv_budget` | 0 | Steam līmenis – Ne vairāk kopā (0 = bez ierobežojuma) [0–100000] (3.3.5) |
| `lv_sets` | 10 | Steam līmenis – Cik komplektu aprēķināt vienā reizē [1–200] (3.3.5) |
| `lv_tell` | `up` | Steam līmenis – Pateikt man: `up` = Pie katra jauna līmeņa / `goal` = Tikai tad, kad sasniegts mans mērķis / `none` = Nekad (3.3.5) |
| `lv_desktop` | ieslēgta | Steam līmenis – Ziņojums šajā datorā (3.3.5) |
| `lv_phone` | ieslēgta | Steam līmenis – Ziņojums tālrunī (3.3.5) |
| `sc_on` | izslēgta | Steam pārbaude – Regulāri pārbaudīt Steam (3.3.7) |
| `sc_tell` | `changed` | Steam pārbaude – Paziņot par: `changed` = Tikai tad, ja Steam kaut ko ir mainījis / `all` = Arī par beigušos pierakstīšanos, nepareizu atslēgu vai traucējumu / `none` = Nekad (3.3.7) |
| `sc_hours` | 24 | Steam pārbaude – Skatīties ik pēc (stundām) [1–336] (3.3.7) |
| `sc_sure` | 2 | Steam pārbaude – Ziņot tikai pēc tik pārbaudēm pēc kārtas [1–5] (3.3.7) |
| `sc_well` | ieslēgta | Steam pārbaude – Pateikt arī tad, kad atkal darbojas (3.3.7) |
| `sc_pause` | 1 | Steam pārbaude – Pauze starp diviem jautājumiem (sekundes) [0.5–30] (3.3.7) |
| `sc_slow` | 10 | Steam pārbaude – Atbilde skaitās lēna no (sekundes, 0 = nekad) [0–60] (3.3.7) |
| `sc_probes` | `all` | Steam pārbaude – Ko jautāt Steam: `price` = Cenas veikalā / `dlcs` = Spēles DLC (3.4.9) / `details` = Vienas spēles dati / `page` = Spēles veikala lapa / `search` = Bezmaksas spēļu meklēšana / `tags` = Birku nosaukumi / `rare` = Cik reti ir sasniegumi / `sets` = Sasniegumu saraksts ar kopām / `news` = Spēles jaunumi / `players` = Cik cilvēku spēlē kādu spēli (3.5.2) / `mods` = Darbnīcas modifikāciju versijas (3.5.9) / `servers` = Steam serveru saraksts / `market` = Cenas tirgū / `library` = Jūsu spēles un to stundas / `counts` = Jūsu sasniegumi pa spēlēm / `trophies` = Cik reti ir jūsu sasniegumi (3.4.3) / `level` = Jūsu līmenis un nozīmītes / `profile` = Jūsu profils / `wishes` = Jūsu vēlmju saraksts / `friends` = Jūsu draugu saraksts / `owned` = Kas pieder jūsu kontam / `licences` = Jūsu licences / `history` = Jūsu pirkumu vēsture / `cloud` = Faili Steam mākonī (3.5.3) / `badges` = Jūsu nozīmīšu lapa ar kāršu krišanu / `inventory` = Jūsu inventārs / `wallet` = Jūsu maka valūta un maksas / `listings` = Jūsu piedāvājumi tirgū / `boosters` = Kāršu paku izgatavošanas lapa / `family` = Jūsu Steam ģimene / `devices` = Ierīces, kas pierakstītas Steam (3.3.7) |
| `sc_desktop` | ieslēgta | Steam pārbaude – Ziņojums šajā datorā (3.3.7) |
| `sc_phone` | ieslēgta | Steam pārbaude – Ziņojums tālrunī (3.3.7) |
| `ssg_on` | izslēgta | Kopēt ekrānuzņēmumus automātiski – Jaunos ekrānuzņēmumus kopēt pašai (3.3.8) |
| `ssg_dir` | `""` | Kopēt ekrānuzņēmumus automātiski – Kopiju mape. Tukšs = “Steam-Screenshots” jūsu attēlu mapē. Ja izvēlaties mapi, ko sinhronizē jūsu mākonis, piemēram, Proton Drive vai OneDrive, attēli tur nonāk paši. (3.3.8) |
| `ssg_layout` | `game` | Kopēt ekrānuzņēmumus automātiski – Kā kopijas ir sakārtotas: `game` = Katrai spēlei sava mape / `game_year` = Spēle, tajā gads / `year_game` = Gads, tajā spēle / `month` = Sava mape katram mēnesim / `flat` = Visi vienā mapē (3.3.8) |
| `ssg_scope` | `all` | Kopēt ekrānuzņēmumus automātiski – Kuras spēles: `all` = Visas, ko spēlēju / `only` = Tikai sarakstā esošās / `except` = Visas, izņemot sarakstā esošās (3.3.8) |
| `ssg_games` | `[]` | Kopēt ekrānuzņēmumus automātiski – Spēļu saraksts (AppID) (3.3.8) |
| `ssg_play` | ieslēgta | Kopēt ekrānuzņēmumus automātiski – Skatīties, kad beidzu spēlēt (3.3.8) |
| `ssg_wait` | 10 | Kopēt ekrānuzņēmumus automātiski – Sekundes, cik gaidīt pēc spēles beigām [5–600] (3.3.8) |
| `ssg_every` | 60 | Kopēt ekrānuzņēmumus automātiski – Skatīties arī ik pēc … minūtēm (0 = nē) [0–1440] (3.3.8) |
| `ssg_start` | ieslēgta | Kopēt ekrānuzņēmumus automātiski – Skatīties arī pēc programmas palaišanas (3.3.8) |
| `ssg_past` | ieslēgta | Kopēt ekrānuzņēmumus automātiski – Kopēt arī vecākos attēlus (3.3.8) |
| `ssg_readable` | ieslēgta | Kopēt ekrānuzņēmumus automātiski – Failus nosaukt pēc spēles un datuma (3.3.8) |
| `ssg_hidden` | izslēgta | Kopēt ekrānuzņēmumus automātiski – Kopēt arī paslēpto spēļu attēlus (3.3.8) |
| `ssg_accounts` | izslēgta | Kopēt ekrānuzņēmumus automātiski – Visu šī datora Steam kontu attēli (3.3.8) |
| `ssg_free_mb` | 1000 | Kopēt ekrānuzņēmumus automātiski – Atstāt diskā brīvus vismaz … MB (0 = nepārbaudīt) [0–1000000] (3.3.8) |
| `ssg_tell` | `trouble` | Kopēt ekrānuzņēmumus automātiski – Ziņojumi par nokopētajiem ekrānuzņēmumiem: `trouble` = Tikai tad, ja kaut kas nogāja greizi / `all` = Ikreiz, kad kaut kas nokopēts / `none` = Nekad (3.3.8) |
| `ssg_desktop` | ieslēgta | Kopēt ekrānuzņēmumus automātiski – Ziņojums šajā datorā (3.3.8) |
| `ssg_phone` | ieslēgta | Kopēt ekrānuzņēmumus automātiski – Ziņojums tālrunī (3.3.8) |
| `room_on` | izslēgta | Atbrīvot vietu pilnos diskos – Uzraudzīt diskus un pateikt man, kad kāds ir gandrīz pilns (3.4.0) |
| `room_mode` | `gb` | Atbrīvot vietu pilnos diskos – Disks skaitās gandrīz pilns: `gb` = zem noteikta GB skaita / `percent` = zem noteiktas diska daļas (3.4.0) |
| `room_gb` | 50 | Atbrīvot vietu pilnos diskos – Pateikt man, ja brīvi mazāk par … GB [1–100000] (3.4.0) |
| `room_percent` | 10 | Atbrīvot vietu pilnos diskos – Pateikt man, ja brīvi mazāk par … procentiem [1–90] (3.4.0) |
| `room_goal` | 100 | Atbrīvot vietu pilnos diskos – Cik GB galu galā jābūt brīviem [1–100000]. Programma atzīmē tikai tik spēļu, cik tam vajag. Maziem diskiem tā prasa ne vairāk kā 90 procentus. (3.4.0) |
| `room_order` | `mix` | Atbrīvot vietu pilnos diskos – Vispirms ieteikt: `mix` = Lielas un sen nespēlētas / `old` = Visilgāk nespēlētās / `size` = Lielākās / `hours` = Tās, kurās jums vismazāk stundu (3.4.0) |
| `room_real` | ieslēgta | Atbrīvot vietu pilnos diskos – Vispirms atņemt manu idlošanu. Atņemt var tikai izpildes, ko šī programma ir pierakstījusi. Bez šī vakar idlota spēle skaitās vakar spēlēta. (3.4.0) |
| `room_rest` | 90 | Atbrīvot vietu pilnos diskos – Spēles, kas tiešām spēlētas pēdējās … dienās, paliek (0 = vienalga) [0–3650] (3.4.0) |
| `room_fresh` | 14 | Atbrīvot vietu pilnos diskos – Neizmēģinātas spēles paliek … dienas pēc instalēšanas vai atjaunināšanas [0–365] (3.4.0) |
| `room_hours` | 0 | Atbrīvot vietu pilnos diskos – Spēles ar … vai vairāk jūsu stundām paliek (0 = vienalga) [0–100000] (3.4.0) |
| `room_min_mb` | 1000 | Atbrīvot vietu pilnos diskos – Neieteikt spēles, kas mazākas par … MB [0–1000000] (3.4.0) |
| `room_leftovers` | ieslēgta | Atbrīvot vietu pilnos diskos – Vispirms ieskaitīt to, ko Steam aizmirsis. Ēnotāju kešatmiņa, darbnīcas faili un vairs neinstalētu spēļu lejupielādes. Tie zem “Pārpalikumi” nonāk atkritnē, tad jāiet mazāk spēlēm. (3.4.0) |
| `room_never` | `[]` | Atbrīvot vietu pilnos diskos – Nekad neieteikt šīs spēles. AppID, atdalīti ar komatiem. Logā redzamajā sarakstā un tālruņa lietotnē tam ir poga. (3.4.0) |
| `room_skip` | `""` | Atbrīvot vietu pilnos diskos – Likt mierā šos diskus. Piemēram, D: vai /media/games, vairākus atdaliet ar semikoliem. (3.4.0) |
| `room_every` | 60 | Atbrīvot vietu pilnos diskos – Skatīties ik pēc … minūtēm [5–1440] (3.4.0) |
| `room_again` | 7 | Atbrīvot vietu pilnos diskos – Atgādināt vēlreiz pēc … dienām (0 = tikai vienreiz) [0–365] (3.4.0) |
| `room_desktop` | ieslēgta | Atbrīvot vietu pilnos diskos – Ziņojums šajā datorā (3.4.0) |
| `room_phone` | ieslēgta | Atbrīvot vietu pilnos diskos – Ziņojums tālrunī (3.4.0) |
| `diary_on` | ieslēgta | Spēļu dienasgrāmata – Rakstīt dienasgrāmatu (3.4.1) |
| `diary_min` | 3 | Spēļu dienasgrāmata – Īsākas sesijas neskaitās (minūtes) [0–120] (3.4.1) |
| `diary_gap` | 10 | Spēļu dienasgrāmata – Pauze līdz … minūtēm vēl ir tā pati sesija [0–240]. Restartēšanai vai avārijai. Pati pauze netiek skaitīta kā spēlēšana. (3.4.1) |
| `diary_break` | 0 | Spēļu dienasgrāmata – Atgādināt par pauzi pēc … minūtēm (0 = nekad) [0–1440] (3.4.1) |
| `diary_limit` | 0 | Spēļu dienasgrāmata – Paziņot, kad vienā dienā nospēlētas … minūtes (0 = nekad) [0–1440] (3.4.1) |
| `diary_report` | `none` | Spēļu dienasgrāmata – Sūtīt kopsavilkumu: `none` = Nekad / `week` = Katru nedēļu, pirmdien / `month` = Katru mēnesi, pirmajā datumā (3.4.1) |
| `diary_max` | 24 | Spēļu dienasgrāmata – Garākas sesijas neskaitās (stundas) [0–168]. Kāds aizmirsa aizvērt spēli. 0 = skaitās katra sesija. (3.4.1) |
| `diary_day` | 0 | Spēļu dienasgrāmata – Diena sākas pulksten … [0–12]. Ar 5 nakts, kad spēlēts līdz četriem, pieder iepriekšējam vakaram. (3.4.1) |
| `diary_never` | `[]` | Spēļu dienasgrāmata – Nerakstīt dienasgrāmatā. AppID, atdalīti ar komatiem: piemēram, Steam programmas, kas darbojas visu dienu. (3.4.1) |
| `diary_keep` | 0 | Spēļu dienasgrāmata – Aizmirst sesijas pēc … dienām [0–36500]. 0 = glabāt uz visiem laikiem. Aizmirsto nevar atgūt. (3.4.1) |
| `diary_break_again` | 30 | Spēļu dienasgrāmata – … un atkal ik pēc … minūtēm (0 = tikai vienreiz) [0–1440] (3.4.1) |
| `diary_hour` | 9 | Spēļu dienasgrāmata – Kopsavilkums ne agrāk kā pulksten [0–23] (3.4.1) |
| `diary_desktop` | ieslēgta | Spēļu dienasgrāmata – Ziņojums šajā datorā (3.4.1) |
| `diary_phone` | ieslēgta | Spēļu dienasgrāmata – Ziņojums tālrunī (3.4.1) |
| `trophy_own` | izslēgta | Trofeju skapis – Tikai spēles bez šīs programmas palīdzības. Izlaiž katru spēli, kurā jebkad darbojies sasniegumu režīms vai ko tas ir pabeidzis, cik šī programma atceras. (3.4.3) |
| `trophy_on` | izslēgta | Trofeju skapis – Jaunos meklēt pašai (3.4.3) |
| `trophy_hours` | 24 | Trofeju skapis – Skatīties ik pēc … stundām [1–336] (3.4.3) |
| `trophy_tell` | `none` | Trofeju skapis – Pateikt, kad pievienojies rets: `none` = Nekad / `own` = Tikai spēles bez šīs programmas palīdzības / `all` = Visas spēles (3.4.3) |
| `trophy_rare` | 5 | Trofeju skapis – Rets ziņojumam: līdz … % spēlētāju [0.1–50] (3.4.3) |
| `trophy_secret` | ieslēgta | Trofeju skapis – Rādīt slēpto sasniegumu tekstu (3.4.3) |
| `trophy_zero` | ieslēgta | Trofeju skapis – Skaitīt sasniegumus ar 0,0 %. Steam raksta 0,0 % arī tad, ja sasniegums ir pavisam jauns vai tā skaitļi ir bojāti. (3.4.3) |
| `trophy_per_game` | 0 | Trofeju skapis – Sarakstā no katras spēles ne vairāk kā … [0–50]. 0 = katras spēles 50 retākie. Summās vienmēr skaitās visi. (3.4.3) |
| `trophy_most` | 0 | Trofeju skapis – Izlaist spēles, kurās vairāk par … sasniegumiem [0–10000]. 0 = bez ierobežojuma. Dažas spēles tos par neko izdala tūkstošiem. (3.4.3) |
| `trophy_skip` | `[]` | Trofeju skapis – Izlaist šīs spēles. AppID, atdalīti ar komatiem. Tās neskaitās ne sarakstā, ne summās. (3.4.3) |
| `trophy_days` | 30 | Trofeju skapis – Nolasīt procentus vēlreiz pēc … dienām [1–365]. Pa vidu tiek jautāts tikai par spēlēm ar jauniem sasniegumiem. Lielā bibliotēkā tas Steam un jums aiztaupa daudz gaidīšanas. (3.4.3) |
| `trophy_batch` | 50 | Trofeju skapis – Spēles vienā jautājumā Steam [5–100] (3.4.3) |
| `trophy_pause` | 1 | Trofeju skapis – Pauze starp diviem jautājumiem, sekundes [0.5–30] (3.4.3) |
| `trophy_desktop` | ieslēgta | Trofeju skapis – Ziņojums šajā datorā (3.4.3) |
| `trophy_phone` | ieslēgta | Trofeju skapis – Ziņojums tālrunī (3.4.3) |
| `pile_on` | ieslēgta | Kauna kaudze – Paturēt kaudzi acīs. Paskatās dažas reizes dienā un reizi dienā pieraksta, cik augsta ir kaudze – grafikam un ziņojumiem. Steam par to nekas netiek vaicāts. (3.4.4) |
| `pile_touch` | 15 | Kauna kaudze – Tiešām spēlēta mazāk par … minūtēm = nekad neaiztikta [0–600] (3.4.4) |
| `pile_rest` | 60 | Kauna kaudze – Pamesta pēc … dienām bez spēlēšanas [1–3650] (3.4.4) |
| `pile_time` | `main` | Kauna kaudze – Kurš iziešanas laiks skaitās: `main` = Stāsts (ieteicams) / `extra` = Stāsts ar papildinājumiem / `full` = Viss (100 %). Ja tā trūkst, tiek izmantots tuvākais cits. Jūsu pašu laiki vienmēr ir svarīgāki. (3.4.4) |
| `pile_done` | 100 | Kauna kaudze – Pabeigta, sākot no … % iziešanas laika [10–500]. Steam nepasaka, vai redzējāt beigu titrus, tāpēc jāiztiek ar stundām. Ja kāda spēle ir nepareizi, iestatiet to sarakstā ar roku. (3.4.4) |
| `pile_full` | ieslēgta | Kauna kaudze – Visi sasniegumi = meistarībā apgūta. Tikai tad, ja tos atbloķējāt pats. Spēles, kurās sasniegumus atbloķēja šī programma, neskaitās, tāpat kā spēles, ko nekad neesat spēlējis. (3.4.4) |
| `pile_guess` | 0 | Kauna kaudze – Spēlēm bez zināma laika pieņemt … stundas (0 = atstāt atvērtu) [0–1000]. Izmanto atlikušajam laikam un stāvoklim “pabeigta”. Šādi laiki ir atzīmēti ar ~. (3.4.4) |
| `pile_igdb` | ieslēgta | Kauna kaudze – Trūkstošos laikus vaicāt IGDB. Tikai ar jūsu bezmaksas IGDB atslēgu, to pašu, ko iziešanas laikiem bibliotēkā. Bez tās skaitās tikai saglabātie un jūsu laiki. (3.4.4) |
| `pile_going` | ieslēgta | Kauna kaudze – Kaudzē ir arī spēles, ko pašlaik spēlēju (3.4.4) |
| `pile_free` | izslēgta | Kauna kaudze – Ieskaitīt bezmaksas spēles (3.4.4) |
| `pile_family` | izslēgta | Kauna kaudze – Ieskaitīt no Steam ģimenes aizņemtās spēles (3.4.4) |
| `pile_never` | `[]` | Kauna kaudze – Nav kaudzē. AppID, atdalīti ar komatiem: piemēram, veiktspējas testi un rīki. (3.4.4) |
| `pile_order` | `near` | Kauna kaudze – Ko pabeigt nākamo: `near` = Vispirms vistālāk tikušās / `short` = Vispirms vismazāk atlikušā laika / `old` = Vispirms tās, kas gaida visilgāk / `long` = Vispirms visvairāk atlikušā laika (3.4.4) |
| `pile_next_max` | 0 | Kauna kaudze – Ieteikt tikai spēles, kurām atlikušas ne vairāk kā … stundas (0 = jebkuras) [0–10000] (3.4.4) |
| `pile_pace` | 0 | Kauna kaudze – Es spēlēju … stundas nedēļā (0 = aprēķināt) [0–168]. Aprēķināts no jūsu spēļu dienasgrāmatas vai, kamēr tā ir jauna, no pēdējām divām nedēļām platformā Steam. Idlošana nav spēlēšana. (3.4.4) |
| `pile_pace_days` | 30 | Kauna kaudze – Aprēķināt no pēdējām … dienām [7–365] (3.4.4) |
| `pile_cheer` | izslēgta | Kauna kaudze – Pateikt man, kad esmu pabeidzis spēli (3.4.4) |
| `pile_report` | `none` | Kauna kaudze – Sūtīt kopsavilkumu: `none` = Nekad / `week` = Katru nedēļu, pirmdien / `month` = Katru mēnesi, pirmajā datumā (3.4.4) |
| `pile_hour` | 9 | Kauna kaudze – Kopsavilkums ne agrāk kā pulksten [0–23] (3.4.4) |
| `pile_desktop` | ieslēgta | Kauna kaudze – Ziņojums šajā datorā (3.4.4) |
| `pile_phone` | ieslēgta | Kauna kaudze – Ziņojums tālrunī (3.4.4) |
| `gone_on` | ieslēgta | Vairs nav nopērkams – Pašam uzraudzīt veikalu. Tikai tad ir zināma diena, kurā spēle pazūd. Tam vajag vienu jautājumu Steam uz katrām 200 spēlēm, bez atslēgas un pierakstīšanās. (3.4.7) |
| `gone_tell` | `none` | Vairs nav nopērkams – Sūtīt ziņojumu: `none` = Nekad / `gone` = Kad spēle pazūd / `both` = Kad kāda pazūd vai atgriežas (3.4.7) |
| `gone_order` | `newest` | Vairs nav nopērkams – Saraksta secība: `newest` = Pēdējās pazudušās ir pirmās / `name` = Pēc nosaukuma / `hours` = Vispirms visvairāk spēlētās (3.4.7) |
| `gone_wishes` | izslēgta | Vairs nav nopērkams – Uzraudzīt arī manu vēlmju sarakstu. Kas pazūd tur, to no Steam vairs nemaz nevar nopirkt. Šādas spēles sarakstā ir atzīmētas ar sirdi. (3.4.7) |
| `gone_elsewhere` | ieslēgta | Vairs nav nopērkams – Pārbaudīt, vai to vēl pārdod citā valstī. Par trūkstošajām spēlēm jautā ASV veikalam (ASV lietotājiem – Lielbritānijas). Kas tur tiek pārdots, sarakstā ir kā “nav jūsu valstī”. Jūsu valsts ir tā, kas iestatīta vēlmju sarakstam. (3.4.7) |
| `gone_apps` / `gone_tools` | izslēgta / izslēgta | Vairs nav nopērkams – Arī programmas / Arī rīki (4.0.6) |
| `gone_demos` | izslēgta | Vairs nav nopērkams – Arī demoversijas un izmēģinājuma versijas. Atsevišķi tās nekad netika pārdotas. Kad veikala lapa pazūd, tikai nosaukums pasaka, kas tas bija, piemēram, “Playtest” vai “Demo”. (4.0.6) |
| `gone_family` | izslēgta | Vairs nav nopērkams – Ieskaitīt no Steam ģimenes aizņemtās spēles (3.4.7) |
| `gone_sure` | 12 | Vairs nav nopērkams – Paskatīties otrreiz pēc … stundām, pirms tas skaitās [0–72]. Steam veikalam ik pa laikam ir slikta diena. 0 = skaitās jau pirmais skatiens. (3.4.7) |
| `gone_hours` | 24 | Vairs nav nopērkams – Skatīties ik pēc … stundām [6–336] (3.4.7) |
| `gone_batch` | 200 | Vairs nav nopērkams – Spēles vienā jautājumā Steam [20–200] (3.4.7) |
| `gone_pause` | 2 | Vairs nav nopērkams – Pauze starp diviem jautājumiem, sekundes [0.5–30] (3.4.7) |
| `gone_skip` | `[]` | Vairs nav nopērkams – Izlaist šīs spēles. AppID, atdalīti ar komatiem. Tās neskaitās ne sarakstā, ne summās. (3.4.7) |
| `gone_desktop` | ieslēgta | Vairs nav nopērkams – Ziņojums šajā datorā (3.4.7) |
| `gone_phone` | ieslēgta | Vairs nav nopērkams – Ziņojums tālrunī (3.4.7) |
| `addon_on` | ieslēgta | Jūsu spēļu DLC – Cenas automātiski uzturēt aktuālas. Viens jautājums Steam par katrām 200 spēlēm un katriem 200 DLC, bez atslēgas un pierakstīšanās. (3.4.9) |
| `addon_tell` | `none` | Jūsu spēļu DLC – Sūtīt ziņojumu: `none` = Nekad / `sale` = Kad trūkstošam DLC ir atlaide / `new` = Kad parādās jauns DLC / `both` = Abi (3.4.9) |
| `addon_cut` | 50 | Jūsu spēļu DLC – No šīs atlaides % [1–100] (3.4.9) |
| `addon_max` | 0 | Jūsu spēļu DLC – Tikai līdz šai cenai (0 = vienalga) [0–1000]. Jūsu veikala valūtā. Attiecas tikai uz ziņojumiem, saraksts vienmēr rāda visu. (3.4.9) |
| `addon_order` | `cut` | Jūsu spēļu DLC – Saraksta secība: `cut` = Vispirms lielākā atlaide / `price` = Vispirms lētākie / `name` = Pēc nosaukuma / `game` = Pēc spēles / `newest` = Vispirms jaunākie izdevumi (3.4.9) |
| `addon_games_order` | `near` | Jūsu spēļu DLC – Spēļu secība: `near` = Vispirms tās, kurām trūkst vismazāk / `cost` = Vispirms lētāk papildināmās / `name` = Pēc nosaukuma / `hours` = Vispirms visvairāk spēlētās (3.4.9) |
| `addon_music` | ieslēgta | Jūsu spēļu DLC – Ieskaitīt skaņu celiņus (3.4.9) |
| `addon_soon` | izslēgta | Jūsu spēļu DLC – Rādīt arī izziņotos DLC (3.4.9) |
| `addon_off` | izslēgta | Jūsu spēļu DLC – Rādīt DLC, ko nevar nopirkt. Tie nekad netiek skaitīti kā trūkstoši, jo tā neviens nevar iegūt pilnu spēli. (3.4.9) |
| `addon_family` | izslēgta | Jūsu spēļu DLC – Ieskaitīt no Steam ģimenes aizņemtās spēles (3.4.9) |
| `addon_played` | 0 | Jūsu spēļu DLC – Tikai spēles ar vismaz … stundām [0–10000] (3.4.9) |
| `addon_hours` | 24 | Jūsu spēļu DLC – Skatīties ik pēc … stundām [6–336] (3.4.9) |
| `addon_days` | 7 | Jūsu spēļu DLC – Meklēt jaunus DLC ik pēc … dienām [1–90] (3.4.9) |
| `addon_batch` | 200 | Jūsu spēļu DLC – Spēles vienā jautājumā Steam [20–200] (3.4.9) |
| `addon_pause` | 2 | Jūsu spēļu DLC – Pauze starp diviem jautājumiem, sekundes [0.5–30] (3.4.9) |
| `addon_skip` | `[]` | Jūsu spēļu DLC – Izlaist šīs spēles. Spēļu vai atsevišķu DLC AppID, atdalīti ar komatiem. Tie netiek skaitīti ne sarakstā, ne summās. (3.4.9) |
| `addon_desktop` | ieslēgta | Jūsu spēļu DLC – Ziņojums šajā datorā (3.4.9) |
| `addon_phone` | ieslēgta | Jūsu spēļu DLC – Ziņojums tālrunī (3.4.9) |
| `lo_on` | ieslēgta | Palaišanas opcijas – Pašam skatīties. Lasa vienu failu šajā datorā. Steam netiek jautāts nekas. (3.5.0) |
| `lo_auto` | ieslēgta | Palaišanas opcijas – Ierakstīt izmaiņas, tiklīdz Steam ir aizvērts. Izslēgts: tās gaida, līdz nospiežat “Ierakstīt tagad”. Steam šim nolūkam nekad netiek aizvērts. (3.5.0) |
| `lo_notice` | ieslēgta | Palaišanas opcijas – Pierakstīt, kas tiek mainīts ārpus šīs programmas. Bez šī nevar atgūt neko, ko Steam ir aizmirsis. (3.5.0) |
| `lo_order` | `name` | Palaišanas opcijas – Saraksta secība: `name` = Pēc nosaukuma / `hours` = Vispirms visvairāk spēlētās / `changed` = Vispirms pēdējās mainītās (3.5.0) |
| `lo_minutes` | 60 | Palaišanas opcijas – Skatīties ik pēc … minūtēm [5–1440] (3.5.0) |
| `lo_wait` | 10 | Palaišanas opcijas – Gaidīt … sekundes pēc tam, kad Steam ir aizvērts [0–120] (3.5.0) |
| `lo_hints` | ieslēgta | Palaišanas opcijas – Pateikt, kas izskatās pēc kļūmes. Neaizvērtas pēdiņas, divreiz ierakstīts vārds, trūkst %command%. Tikai norādes: ko spēle saprot, to zina tikai tā pati. (3.5.0) |
| `lo_tools` | izslēgta | Palaišanas opcijas – Arī tas, kā nav jūsu bibliotēkā. Atdotas spēles un rīki bieži atstāj savas palaišanas opcijas. Steam šeit nosauc tikai to numuru. (3.5.0) |
| `lo_keep` | 365 | Palaišanas opcijas – Izmaiņas glabāt … dienas (0 = mūžīgi) [0–3650] (3.5.0) |
| `lo_backups` | 10 | Palaišanas opcijas – Steam faila kopijas [1–50]. Viena tiek izveidota pirms katras rakstīšanas. Ja to ir vairāk, pazūd vecākā. (3.5.0) |
| `lo_desktop` | ieslēgta | Palaišanas opcijas – Ziņojums šajā datorā (3.5.0) |
| `lo_templates` | `["-novid -nojoy", "-windowed -noborder", "gamemoderun %command%"]` | Palaišanas opcijas – Saglabāt kā veidni (3.5.0) |
| `players_on` | ieslēgta | Spēlētāju skaits – Pašam skatīties. Steam uz vienu jautājumu atbild par vienu spēli. Tāpēc par lielu bibliotēku vaicā pa saujām visas dienas garumā, bez atslēgas un bez pierakstīšanās. (3.5.2) |
| `players_hours` | 24 | Spēlētāju skaits – Skatīties ik pēc … stundām [3–336] (3.5.2) |
| `players_tell` | `none` | Spēlētāju skaits – Sūtīt ziņojumu: `none` = Nekad / `wake` = Kad spēle mostas / `fall` = Kad spēle iemieg / `both` = Abi (3.5.2) |
| `players_order` | `most` | Spēlētāju skaits – Saraksta secība: `most` = Vispirms visvairāk spēlētāju / `least` = Vispirms vismazāk spēlētāju / `change` = Vispirms lielākā starpība / `name` = Pēc nosaukuma / `hours` = Vispirms visvairāk spēlētās (3.5.2) |
| `players_tiny` | 20 | Spēlētāju skaits – Gandrīz neviena: mazāk par … spēlētājiem [2–1000] (3.5.2) |
| `players_big` | 10000 | Spēlētāju skaits – Pilna māja: no … spēlētājiem [100–1000000] (3.5.2) |
| `players_rise` | 200 | Spēlētāju skaits – Mostas: vismaz par … % vairāk nekā parasti [20–5000] (3.5.2) |
| `players_fall` | 70 | Spēlētāju skaits – Iemieg: vismaz par … % mazāk nekā parasti [20–95] (3.5.2) |
| `players_least` | 50 | Spēlētāju skaits – … un vismaz par tik spēlētājiem [1–100000]. Citādi pāreja no viena spēlētāja uz četriem būtu 300 % pieplūdums. (3.5.2) |
| `players_days` | 14 | Spēlētāju skaits – Parasti ir pēdējo … dienu vidus [3–60]. Programmai vajag trīs savas dienas, pirms tā var pateikt, kas spēlei ir parasti. (3.5.2) |
| `players_sure` | 3 | Spēlētāju skaits – Skaitās tikai tad, ja tā ir vēl pēc … stundām [0–72]. Četros no rīta klusa ir katra spēle. 0 = skaitās pirmais skatiens. (3.5.2) |
| `players_played` | izslēgta | Spēlētāju skaits – Tikai spēles, ko esmu spēlējis (3.5.2) |
| `players_apps` / `players_tools` / `players_demos` | izslēgta / izslēgta / izslēgta | Spēlētāju skaits – Arī programmas / Arī rīki / Arī demoversijas (4.0.6) |
| `players_family` | ieslēgta | Spēlētāju skaits – Ieskaitīt no Steam ģimenes aizņemtās spēles (3.5.2) |
| `players_skip` | `[]` | Spēlētāju skaits – Izlaist šīs spēles. AppID, atdalīti ar komatiem. Tās neskaitās ne sarakstā, ne summās. (3.5.2) |
| `players_batch` | 200 | Spēlētāju skaits – Spēles vienā skatienā [20–2000]. Automātiskais skatiens vaicā par tik spēlēm, nākamās seko pēc 15 minūtēm. Poga vaicā par visām. (3.5.2) |
| `players_pause` | 1.5 | Spēlētāju skaits – Pauze starp diviem jautājumiem, sekundes [0.5–30] (3.5.2) |
| `players_keep` | 60 | Spēlētāju skaits – Katras dienas skaitļus glabāt … dienas [7–365] (3.5.2) |
| `players_desktop` | ieslēgta | Spēlētāju skaits – Ziņojums šajā datorā (3.5.2) |
| `players_phone` | ieslēgta | Spēlētāju skaits – Ziņojums tālrunī (3.5.2) |
| `cl_on` | ieslēgta | Saglabājumi Steam mākonī – Uzturēt sarakstu aktuālu. Vajadzīga bezmaksas pakotņu tīmekļa pierakstīšanās un katru reizi viens jautājums Steam. (3.5.3) |
| `cl_days` | 3 | Saglabājumi Steam mākonī – Skatīties ik pēc … dienām [1–90] (3.5.3) |
| `cl_copy` | izslēgta | Saglabājumi Steam mākonī – Pašam kopēt jaunus un mainītus failus. Pirmajā reizē tas var ieilgt: katra spēle maksā vienu jautājumu, katrs fails – vienu lejupielādi. (3.5.3) |
| `cl_dir` | `""` | Saglabājumi Steam mākonī – Kopiju mape. Tukšs = “Steam-Cloud” jūsu dokumentos. Katrai spēlei ir sava mape. (3.5.3) |
| `cl_scope` | `all` | Saglabājumi Steam mākonī – Kuras spēles: `all` = Visas, kurām ir faili mākonī / `only` = Tikai sarakstā esošās / `except` = Visas, izņemot sarakstā esošās / `absent` = Tikai spēles, kas šajā datorā nav instalētas (3.5.3) |
| `cl_games` | `[]` | Saglabājumi Steam mākonī – Spēļu saraksts (AppID). Skaitļi ar komatiem, piemēram, 620, 440. AppID ir veikala lapas adresē. (3.5.3) |
| `cl_hidden` | izslēgta | Saglabājumi Steam mākonī – Kopēt arī slēpto spēļu failus. To nosaukums tad būtu uz mapes, kur to var redzēt visi. (3.5.3) |
| `cl_keep` | 3 | Saglabājumi Steam mākonī – Cik vecāku versiju glabāt katram failam [0–50]. Tās atrodas spēles mapē “_old”. 0 = jaunā versija aizstāj veco. (3.5.3) |
| `cl_recheck` | 14 | Saglabājumi Steam mākonī – Katrā spēlē ieskatīties vēlreiz pēc … dienām [1–365]. Steam sarakstā ir tikai skaits un noapaļots lielums. Tā tiek atrasts fails, kas mainījies, bet nav kļuvis lielāks. (3.5.3) |
| `cl_file_mb` | 500 | Saglabājumi Steam mākonī – Izlaist failus, kas lielāki par … MB [1–10000] (3.5.3) |
| `cl_free_mb` | 1000 | Saglabājumi Steam mākonī – Atstāt diskā brīvus vismaz … MB (0 = nepārbaudīt) [0–1000000] (3.5.3) |
| `cl_pause` | 1 | Saglabājumi Steam mākonī – Pauze starp diviem jautājumiem, sekundes [0.5–30] (3.5.3) |
| `cl_order` | `size` | Saglabājumi Steam mākonī – Saraksta secība: `size` = Vispirms lielākie / `name` = Pēc nosaukuma / `files` = Vispirms ar visvairāk failiem / `copied` = Vispirms pēdējie kopētie (3.5.3) |
| `cl_tell` | `trouble` | Saglabājumi Steam mākonī – Ziņojumi par nokopētajiem failiem: `trouble` = Tikai tad, ja kaut kas nogāja greizi / `all` = Ikreiz, kad kaut kas nokopēts / `none` = Nekad (3.5.3) |
| `cl_desktop` | ieslēgta | Saglabājumi Steam mākonī – Ziņojums šajā datorā (3.5.3) |
| `cl_phone` | ieslēgta | Saglabājumi Steam mākonī – Ziņojums tālrunī (3.5.3) |
| `jot_tell` | `none` | Spēļu piezīmes – Atgādināt man: `none` = Nekad / `start` = Kad spēle sākas / `stop` = Kad spēle beidzas / `both` = Abi. Spēles sākumā parādās tās piezīme, beigās tiek jautāts, kur apstājāties. Spēles, kuras idlo šī programma, neskaitās. (3.5.5) |
| `jot_scale` | `stars` | Spēļu piezīmes – Vērtējumi kā: `stars` = Piecas zvaigznes, arī pusītes / `ten` = no 1 līdz 10 / `hundred` = no 1 līdz 100 (3.5.5) |
| `jot_order` | `changed` | Spēļu piezīmes – Saraksta secība: `changed` = Vispirms pēdējās mainītās / `name` = Pēc nosaukuma / `rating` = Vispirms labākais vērtējums / `hours` = Vispirms visvairāk spēlētās (3.5.5) |
| `jot_pinned` | izslēgta | Spēļu piezīmes – Atgādināt tikai par piespraustajām spēlēm (3.5.5) |
| `jot_known` | izslēgta | Spēļu piezīmes – Beigās jautāt tikai tad, ja spēlei jau ir piezīme (3.5.5) |
| `jot_after` | 10 | Spēļu piezīmes – Jautāt tikai pēc tik spēlētām minūtēm [0–600] (3.5.5) |
| `jot_again` | 60 | Spēļu piezīmes – To pašu piezīmi vēlreiz rādīt ne agrāk kā pēc … minūtēm [0–1440] (3.5.5) |
| `jot_show` | 300 | Spēļu piezīmes – Piezīmes rakstzīmes ziņojumā [20–1000] (3.5.5) |
| `jot_never` | `[]` | Spēļu piezīmes – Nekad neatgādināt par šīm spēlēm (AppID, atdalīti ar komatiem) (3.5.5) |
| `jot_desktop` | ieslēgta | Spēļu piezīmes – Ziņojums šajā datorā (3.5.5) |
| `jot_phone` | izslēgta | Spēļu piezīmes – Ziņojums tālrunī. Ziņojums nosauc spēli un pasaka, ka ir piezīme. Uzrakstītā tajā nav. (3.5.5) |
| `shops_on` | izslēgta | Spēles no citiem veikaliem – Nolasīt sarakstus pašai. Vajadzīgs tikai ziņojumiem. Bez tā failus nolasa, kad atverat lapu. (3.5.6) |
| `shops_hours` | 24 | Spēles no citiem veikaliem – Skatīties ik pēc … stundām [1–336] (3.5.6) |
| `shops_tell` | `none` | Spēles no citiem veikaliem – Sūtīt ziņojumu: `none` = Nekad / `double` = Kad man spēle pieder divreiz / `wish` = Kad vēlme man jau pieder citur / `both` = Abi (3.5.6) |
| `shops_order` | `name` | Spēles no citiem veikaliem – Saraksta secība: `name` = Pēc nosaukuma / `shop` = Pēc veikala / `hours` = Vispirms visvairāk spēlētās (3.5.6) |
| `shops_epic` | ieslēgta | Spēles no citiem veikaliem – Epic Games Launcher. Pazīst jūsu instalētās spēles un parasti arī pārējo Epic bibliotēku. (3.5.6) |
| `shops_galaxy` | ieslēgta | Spēles no citiem veikaliem – GOG Galaxy (3.5.6) |
| `shops_linked` | ieslēgta | Spēles no citiem veikaliem – Arī tas, kas saistīts ar GOG Galaxy. Ja Galaxy esat piesaistījis Epic, Xbox, Ubisoft vai citus, arī to spēles ir sarakstā. Steam tiek izlaists. (3.5.6) |
| `shops_heroic` | ieslēgta | Spēles no citiem veikaliem – Heroic Games Launcher. Pazīst Epic, GOG un Amazon, arī Linux un Mac datoros. (3.5.6) |
| `shops_amazon` | ieslēgta | Spēles no citiem veikaliem – Amazon Games (3.5.6) |
| `shops_loose` | ieslēgta | Spēles no citiem veikaliem – Salīdzinot neņemt vērā izdevumu. "Ultimate Edition" vai "GOTY" aiz nosaukuma neskaitās. Tādas sakritības ir atzīmētas ar “droši vien”. Remasterētās versijas paliek atsevišķas spēles. (3.5.6) |
| `shops_family` | izslēgta | Spēles no citiem veikaliem – Ieskaitīt no Steam ģimenes aizņemtās spēles (3.5.6) |
| `shops_wishes` | ieslēgta | Spēles no citiem veikaliem – Salīdzināt ar manu Steam vēlmju sarakstu. Izmanto vēlmju sarakstu, kādu šī programma to nolasīja pēdējoreiz, tāpēc Steam netiek vaicāts. (3.5.6) |
| `shops_apart` | `[]` | Spēles no citiem veikaliem – Nekad nesalīdzināt šīs spēles. Nosaukumi, atdalīti ar komatiem, spēlēm, kurām nosaukums sakrīt tikai nejauši. To pašu izdara labais klikšķis sarakstā. (3.5.6) |
| `shops_desktop` | ieslēgta | Spēles no citiem veikaliem – Ziņojums šajā datorā (3.5.6) |
| `shops_phone` | ieslēgta | Spēles no citiem veikaliem – Ziņojums tālrunī (3.5.6) |
| `comp_on` | ieslēgta | Programmas jūsu spēlēm – Programmas sākt un aizvērt automātiski. Izslēgts: vairs nekas nesākas. Kas pašlaik ir atvērts, pēc spēles vēl tiek aizvērts. (3.5.8) |
| `comp_linger` | 15 | Programmas jūsu spēlēm – Gaidīt pēc spēles (sekundes) [0–600]. Spēle, kas šajā laikā avarē vai sākas no jauna, programmas neaizver. (3.5.8) |
| `comp_grace` | 10 | Programmas jūsu spēlēm – Laiks aizvēršanai (sekundes) [1–120]. Pēc tam tas skaitās kā neaizvērts. Piespiedu kārtā tikai tad, ja to izvēlējāties šai programmai. (3.5.8) |
| `comp_keep` | 100 | Programmas jūsu spēlēm – Ieraksti vēsturē (0 = nekādi) [0–1000] (3.5.8) |
| `comp_tell` | `trouble` | Programmas jūsu spēlēm – Sūtīt ziņojumu: `none` = Nekad / `trouble` = Tikai ja kaut kas noiet greizi / `all` = Katru sākumu un katras beigas (3.5.8) |
| `comp_never` | `[]` | Programmas jūsu spēlēm – Spēles, kas nekad nesāk programmu (AppID, atdalīti ar komatiem) (3.5.8) |
| `comp_desktop` | ieslēgta | Programmas jūsu spēlēm – Ziņojums šajā datorā (3.5.8) |
| `comp_phone` | izslēgta | Programmas jūsu spēlēm – Ziņojums tālrunī (3.5.8) |
| `mods_on` | ieslēgta | Darbnīcas modifikācijas – Uzraudzīt manas modifikācijas. Viens jautājums Steam uz 100 modifikācijām, bez atslēgas un bez pierakstīšanās. (3.5.9) |
| `mods_hours` | 12 | Darbnīcas modifikācijas – Skatīties ik pēc … stundām [1–336] (3.5.9) |
| `mods_fresh` | 14 | Darbnīcas modifikācijas – Par nesen atjauninātu skaitās … dienas [1–365] (3.5.9) |
| `mods_sure` | 6 | Darbnīcas modifikācijas – Par pazudušu modifikāciju ziņot tikai pēc … stundām [0–72]. Līdz tam to pašu jāpasaka otrajam skatienam. Daži autori modifikāciju paslēpj tikai uz brīdi, kamēr pie tās strādā. (3.5.9) |
| `mods_skip` | `[]` | Darbnīcas modifikācijas – Izlaist šo spēļu modifikācijas. Skaitļi ar komatiem, piemēram, 620, 440. AppID ir veikala lapas adresē. (3.5.9) |
| `mods_copy` | izslēgta | Darbnīcas modifikācijas – Pašam kopēt jaunas un mainītas modifikācijas. Vajag vēlreiz tikpat daudz vietas, cik pašām modifikācijām. Cik tas ir, rāda saraksts. (3.5.9) |
| `mods_dir` | `` | Darbnīcas modifikācijas – Kopiju mape. Tukšs = “Steam-Workshop” jūsu dokumentos. Tajā katrai spēlei ir sava mape un tajā – katrai modifikācijai sava. (3.5.9) |
| `mods_scope` | `all` | Darbnīcas modifikācijas – Kuru spēļu modifikācijas kopēt: `all` = Visas spēles ar modifikācijām / `only` = Tikai sarakstā esošās / `except` = Visas, izņemot sarakstā esošās (3.5.9) |
| `mods_games` | `[]` | Darbnīcas modifikācijas – Spēļu saraksts (AppID). Skaitļi ar komatiem, piemēram, 620, 440. AppID ir veikala lapas adresē. (3.5.9) |
| `mods_gone_only` | izslēgta | Darbnīcas modifikācijas – Kopēt tikai pazudušās modifikācijas. Ietaupa daudz vietas, bet Steam var būt ātrāks un izdzēst failus, pirms programma to pamana. (3.5.9) |
| `mods_hidden` | izslēgta | Darbnīcas modifikācijas – Kopēt arī paslēpto spēļu modifikācijas. To nosaukums tad būtu uz mapes, kur to var redzēt visi. (3.5.9) |
| `mods_keep` | 1 | Darbnīcas modifikācijas – Cik katras modifikācijas vecāko versiju paturēt [0–20]. Tās ir spēles mapē “_old”: ceļš atpakaļ, ja atjauninājums sabojā saglabājumu. 0 = jaunā versija aizstāj veco. (3.5.9) |
| `mods_item_mb` | 5000 | Darbnīcas modifikācijas – Izlaist modifikācijas, kas lielākas par … MB [1–200000] (3.5.9) |
| `mods_free_mb` | 5000 | Darbnīcas modifikācijas – Atstāt diskā brīvus vismaz … MB (0 = nepārbaudīt) [0–1000000] (3.5.9) |
| `mods_order` | `state` | Darbnīcas modifikācijas – Saraksta secība: `state` = Vispirms tas, kam jāpievērš uzmanība / `changed` = Vispirms pēdējās mainītās / `name` = Pēc nosaukuma / `game` = Pēc spēles / `size` = Vispirms lielākie (3.5.9) |
| `mods_tell` | `none` | Darbnīcas modifikācijas – Ziņojumi par modifikācijām: `none` = Nekad / `gone` = Tikai tad, kad kāda pazūd / `update` = Tikai par atjauninājumiem / `both` = Par abiem (3.5.9) |
| `mods_desktop` | ieslēgta | Darbnīcas modifikācijas – Ziņojums šajā datorā (3.5.9) |
| `mods_phone` | ieslēgta | Darbnīcas modifikācijas – Ziņojums tālrunī (3.5.9) |
| `dl_on` | ieslēgta | Steam lejupielādes – Uzraudzīt Steam lejupielādes. Lasa to, ko Steam šajā datorā raksta tik un tā, un glabā sarakstu ar pabeigto. Steam tiešsaistē par to netiek jautāts nekas. (3.4.6) |
| `dl_yield` | izslēgta | Steam lejupielādes – Idlošana atbrīvo vietu lejupielādēm. Tikai tad, ja Steam aiztur lejupielādi, jo kaut kas tiek idlots. Spēles laiks, sasniegumi un kolekcijas kārtis ietur pauzi, līdz viss ir ielādēts, un tad turpinās paši. Ja programmā Steam atļaujat lejupielādes spēlēšanas laikā, tas nav vajadzīgs. (3.4.6) |
| `dl_power` | `wait` | Steam lejupielādes – Lejupielādes un datora miegs: `off` = Savstarpēji nav saistīti / `wait` = Dators paliek nomodā, līdz viss ir ielādēts (ieteicams) / `alone` = … un pēc tam lejupielādes vienas pašas var to izslēgt. Kas notiek beigās, izlemjat sadaļā “Datora miegs”; kamēr tur nekas nav izvēlēts, dators tikai paliek nomodā. Lejupielādes, kuras esat apturējis vai kuras Steam ieplānojis vēlākam laikam, neskaitās. (3.4.6) |
| `dl_tell` | `none` | Steam lejupielādes – Paziņot, kad kaut kas ir pabeigts: `none` = Nekad / `each` = Par katru spēli / `all` = Vienreiz, kad viss ir klāt (3.4.6) |
| `dl_held` | izslēgta | Steam lejupielādes – Paziņot, kad Steam aiztur lejupielādi (3.4.6) |
| `dl_unit` | `bytes` | Steam lejupielādes – Ātrumu rādīt: `bytes` = MB/s / `bits` = Mbit/s (3.4.6) |
| `dl_held_after` | 10 | Steam lejupielādes – Rīkoties, ja aizturēta … minūtes [1–1440] (3.4.6) |
| `dl_yield_max` | 120 | Steam lejupielādes – Atbrīvot vietu ne ilgāk kā … minūtes [5–1440]. Pēc tam idlošana turpinās un vietu atbrīvo tikai nākamajai lejupielādei. Ja vieta ir atbrīvota, bet nekas nelādējas, tā turpinās pēc 15 minūtēm. (3.4.6) |
| `dl_yield_from` | 0 | Steam lejupielādes – Atbrīvot vietu tikai no pulksten [0–23] (3.4.6) |
| `dl_yield_to` | 0 | Steam lejupielādes – … līdz pulksten [0–23]. Divreiz viena un tā pati stunda nozīmē visu dienu. (3.4.6) |
| `dl_every` | 15 | Steam lejupielādes – Kamēr kaut kas ir atvērts: skatīties ik pēc … sekundēm [5–600] (3.4.6) |
| `dl_calm` | 60 | Steam lejupielādes – Citādi: skatīties ik pēc … sekundēm [10–3600] (3.4.6) |
| `dl_min_mb` | 0 | Steam lejupielādes – Paziņot tikai no … MB [0–1000000] (3.4.6) |
| `dl_tools` | izslēgta | Steam lejupielādes – Skaitīt paša Steam rīkus (Proton, izplatāmās bibliotēkas) (3.4.6) |
| `dl_never` | `[]` | Steam lejupielādes – Neņemt vērā šīs spēles. AppID, atdalīti ar komatiem. Netiek ne rādītas, ne ziņotas, un idlošana tām vietu neatbrīvo. (3.4.6) |
| `dl_keep` | 365 | Steam lejupielādes – Glabāt sarakstu … dienas (0 = mūžīgi) [0–3650] (3.4.6) |
| `dl_desktop` | ieslēgta | Steam lejupielādes – Ziņojums šajā datorā (3.4.6) |
| `dl_phone` | ieslēgta | Steam lejupielādes – Ziņojums tālrunī (3.4.6) |
| `savegame_ludusavi`, `savegame_ludusavi_scope`, `_save` / `_config` / `_untagged` / `_other_os` / `_proton` / `_registry` / `_cloud`, `_max_files` / `_max_mb`, `_extra_roots`, `_url` | true, library, true/true/true/false/true/true/true, 20000/4096, [], "" | saglabājumi (Ludusavi, 1.3.9) |
| `savegame_nonsteam` | true | Meklēt arī to saglabājumus (ieteicams) (2.5.5) |
| `savegame_nonsteam_shortcuts` | true | Spēles, ko pats pievienojāt Steam (2.5.5) |
| `savegame_nonsteam_hidden` | true | Arī tās, kas programmā Steam paslēptas (2.5.5) |
| `savegame_nonsteam_unknown` | true | Rādīt arī tad, ja nav zināma neviena saglabājumu vieta (2.5.5) |
| `savegame_nonsteam_match` | mape | Atrast datubāzē (2.5.5) |
| `savegame_nonsteam_steam_places` | false | Pārbaudīt arī vietas, kas domātas tikai Steam versijai (2.5.5) |
| `savegame_nonsteam_folders` | [] | Mapes ar citām spēlēm (atdalītas ar ;) (2.5.5) |
| `savegame_own_games` | [] | Savas spēles (2.5.5) |
| `savegame_registry_machine` | true | Arī atslēgas visiem datora lietotājiem (to atjaunošanai vajag administratora tiesības) (2.5.5) |
| `savegame_registry_mode` | merge | Atjaunojot (2.5.5) |
| `savegame_registry_max_kb` | 10240 | Drošības bremze – ne vairāk kā KB spēlei (2.5.5) |
| `save_editor_backup` / `_backup_keep` / `_full_backup`, `_confirm`, `_keep_types`, `_check_changed`, `_decompress`, `_hex_fallback`, `_max_mb`, `_sqlite_rows`, `_case` / `_regex` / `_keys` / `_values` / `_whole`, `_hex_width`, `_endian`, `_json_indent`, `_encoding`, `_registry`, `_list_all`, `_format_map` | true / 20 / false, true, true, true, true, true, 64, 5000, false/false/true/true/false, 16, little, auto, auto, true, false, "" | saglabājumu redaktors (1.4.1) |
| `savetab_show`, `_autoscan`, `_extra`, `_backups`, `_sort`, `_double` | all, true, true, true, name, edit | 💾 Saglabājumi (1.4.7) |
| `cheats_prefer`, `_only_library`, `_confirm`, `_verify`, `_clamp`, `_check_running`, `_group_digits`, `_mod_updates`, `_own_file` | true, false, true, true, true, true, true, true, "" | Saglabājumi vienkāršiem vārdiem, kodu izvēlne un modifikācijas (1.5.7) |
| `collections_rules` / `collections_prefix` | `tag`, `playtime` / `SIA · ` | kolekciju sakārtošana |
| `collections_auto_rules` | [] | savas automātiskās kolekciju kārtulas (1.5.3) |
| `collections_min_size` | 2 | iebūvēto kārtulu mazākā kolekcija (1.5.3) |
| `store_search_facts_limit` | 200 | par cik spēlēm jautāt ar vienu klikšķi uz “Ielādēt iziešanas laikus un ProtonDB” veikala meklēšanā (1.9.0) |
| `proton_cache_days` | 30 | pēc cik dienām ProtonDB par spēli vaicā no jauna (1.9.0) |
| `proton_pause_ms` | 300 | pauze starp diviem jautājumiem ProtonDB milisekundēs (1.9.0) |
| `bundles_auto` | ieslēgta | Atjaunināt automātiski, kad saraksts ir par vecu (2.1.1) |
| `bundles_cache_hours` | 24 | Par vecu pēc (stundām) (2.1.1) |
| `bundles_full_days` | 14 | Visus numurus pārlūkot no jauna pēc (dienām) (2.1.1) |
| `bundles_pause_ms` | 500 | Pauze starp jautājumiem (ms) (2.1.1) |
| `bundles_limit` | 5000 | Redzamās rindas, ne vairāk kā (0 = visas, ieteicams 5000) (2.1.1) |
| `bundles_double` | veikals | Dubultklikšķis (2.1.1) |
| `cart_max_items` | 50 | Ne vairāk par klikšķi (2.1.1) |
| `cart_batch` | 10 | Sūtīt kopā (2.1.1) |
| `cart_pause_ms` | 1000 | Pauze starp diviem sūtījumiem (ms) (2.1.1) |
| `cart_confirm` | ieslēgta | Vispirms rādīt sarakstu ar šodienas cenām (2.1.1) |
| `cart_warn_total` | 50 | Vēlreiz pajautāt virs (€, 0 = nekad) (2.1.1) |
| `cart_unmark` | ieslēgta | Pēc tam noņemt atzīmes (2.1.1) |
| `cart_open` | browser | Pēc tam (2.1.1) |
| `pkgs_on` | izslēgta | Glabāt kešatmiņā visu pakotņu katalogu (2.1.9) |
| `pkgs_scope` | paslēpta | Cik daudz (2.1.9) |
| `pkgs_stream` | ieslēgta | Atsvaidzināt mainītās pakotnes no Steam izmaiņu saraksta (2.1.9) |
| `pkgs_minutes` | 5 | Skatīt izmaiņu sarakstu ik pēc (minūtes) (2.1.9) |
| `pkgs_full_days` | 30 | Izskatīt visu no jauna pēc (dienas) (2.1.9) |
| `pkgs_recent` | 100000 | Jaunākie pakotņu numuri īsajā izpildē (2.1.9) |
| `pkgs_pause_ms` | 500 | Pauze starp jautājumiem (ms) (2.1.9) |
| `pkgs_single` | izslēgta | Paku meklēšanā rādīt arī pakotnes ar vienu spēli (2.1.9) |
| `mkt_on` | izslēgta | Glabāt visu Steam tirgu kešatmiņā (2.3.8) |
| `mkt_scope` | visas | Ko ielādēt (2.3.8) |
| `mkt_auto` | ieslēgta | Atjaunināt automātiski (2.3.8) |
| `mkt_days` | 7 | Atjaunināt ik pēc (dienas) (2.3.8) |
| `mkt_pause` | 5 | Pauze starp diviem jautājumiem (sekundes) (2.3.8) |
| `mkt_rest_minutes` | 5 | Pārtraukums pēc “par daudz pieprasījumu” (minūtes, katru reizi divkāršojas) (2.3.8) |
| `mkt_only` | "" | Tikai šīs spēles (AppID) (2.3.8) |
| `mkt_skip` | "" | Izlaist šīs spēles (AppID) (2.3.8) |
| `mkt_points` | 60 | Cik agrāko cenu glabāt katram priekšmetam (2.3.8) |
| `mkt_results` | 1000 | Cik daudz atrasto meklēšana rāda (2.3.8) |
| `mkt_convert` | ieslēgta | Pārrēķināt cenas manā valūtā (2.3.8) |
| `mh_on` | izslēgta | Ielādēt katra priekšmeta cenu vēsturi (2.4.4) |
| `mh_scope` | visas | Ko ielādēt (2.4.4) |
| `mh_own_first` | ieslēgta | Mani priekšmeti pirms visa pārējā (2.4.4) |
| `mh_order` | piedāvājumi | Kas ir pirmais (2.4.4) |
| `mh_days` | 0 | Vēsturi no Steam vaicāt vēlreiz (2.4.4) |
| `mh_keep_days` | 0 | Cik daudz vēstures glabāt (2.4.4) |
| `mh_min_offers` | 0 | Tikai priekšmeti ar vismaz tik piedāvājumiem (2.4.4) |
| `mh_min_price` | 0.0 | Tikai priekšmeti no šīs cenas (ASV dolāri) (2.4.4) |
| `mh_only` | "" | Tikai šīs spēles (AppID) (2.4.4) |
| `mh_skip` | "" | Izlaist šīs spēles (AppID) (2.4.4) |
| `mh_pause` | 8 | Pauze starp diviem jautājumiem (sekundes) (2.4.4) |
| `mh_adapt` | ieslēgta | Pašam palēnināties pēc “par daudz pieprasījumu” (2.4.4) |
| `mh_rest_minutes` | 5 | Pārtraukums pēc “par daudz pieprasījumu” (minūtes, katru reizi divkāršojas) (2.4.4) |
| `mh_cap_gb` | 10 | Šis fails drīkst izaugt līdz (GB) (2.4.4) |
| `mh_min_free_gb` | 5 | Vienmēr atstāt diskā tik brīvas vietas (GB) (2.4.4) |
| `swap_need` | trūkst | Mainīt kārtis – Jūs saņemat (2.6.5) |
| `swap_fair` | trūkst | Mainīt kārtis – Otrs cilvēks saņem (2.6.5) |
| `swap_keep` | 1 | Mainīt kārtis – Cik katras kārts eksemplāru paturat (2.6.5) |
| `swap_max` | 20 | Mainīt kārtis – Ne vairāk kā tik maiņu vienā piedāvājumā (0 = visas) (2.6.5) |
| `swap_foil` | ieslēgta | Mainīt kārtis – Mainīt arī spīdīgās kārtis (spīdīgās tikai pret spīdīgajām) (2.6.5) |
| `swap_skip_full` | ieslēgta | Mainīt kārtis – Izlaist nozīmītes, kurām jau ir augstākais līmenis (2.6.5) |
| `swap_keep_theirs` | 1 | Mainīt kārtis – Cik katras kārts eksemplāru patur otrs cilvēks (2.6.5) |
| `swap_max_loss` | 0.0 | Mainīt kārtis – Par cik dārgāka drīkst būt jūsu kārts, ne vairāk kā (0 = vienalga) (2.6.5) |
| `swap_skip_games` | – | Mainīt kārtis – Izlaist šīs spēles (AppID) (2.6.5) |
| `swap_remember_days` | 3 | Mainīt kārtis – Atvērta piedāvājuma kārtis nolikt malā uz tik dienām (0 = nē) (2.6.5) |
| `swap_most` | 50 | Mainīt kārtis – Ne vairāk kā tik cilvēku vienā meklēšanā (0 = visi) (2.6.5) |
| `swap_pause` | 8 | Mainīt kārtis – Pauze starp diviem jautājumiem (sekundes) (2.6.5) |
| `swap_login` | izslēgta | Mainīt kārtis – Lasīt ar savu pierakstīšanos (rāda arī inventārus, kas atvērti tikai draugiem) (2.6.5) |
| `swap_fill` | ieslēgta | Mainīt kārtis – Nosaukt kārtis apmaiņas lapas saitē (2.6.5) |
| `swap_only` | izslēgta | Mainīt kārtis – Rādīt tikai cilvēkus ar derīgām maiņām (2.6.5) |
| `swap_hours` | 12 | Mainīt kārtis – Cik stundas draugu kārtis skaitās aktuālas (2.6.5) |
| `swap_people` | [] | Mainīt kārtis – Pievienot cilvēku (2.6.5) |
| `swap_hidden` | [] | Mainīt kārtis – Šo cilvēku nekad nejautāt (2.6.5) |
| `buy_goal` | `set` | Pirkt trūkstošās kārtis – Mērķis: `set` = katru komplektu pabeigt vienreiz / `level` = līdz izvēlētajam nozīmītes līmenim (4.0.1) |
| `buy_level` | 5 | Pirkt trūkstošās kārtis – Vākt kārtis līdz šim nozīmītes līmenim [1–5] (3.2.7) |
| `buy_foil` | izslēgta | Pirkt trūkstošās kārtis – Arī spīdīgās nozīmītes (dārgi) (3.2.7) |
| `buy_min_have` | 1 | Pirkt trūkstošās kārtis – Tikai komplekti, kuros ir vismaz tik dažādu kāršu (0 = arī nekad neiesākti komplekti) [0–20] (3.2.7) |
| `buy_min_share` | 0 | Pirkt trūkstošās kārtis – Tikai komplekti, kas savākti vismaz par tik procentiem [0–100] (3.2.7) |
| `buy_min_hours` | 0 | Pirkt trūkstošās kārtis – Tikai spēles ar vismaz tik stundām [0–100000] (3.2.7) |
| `buy_max_sets` | 10 | Pirkt trūkstošās kārtis – Tik komplektu vienā reizē (0 = visi) [0–500] (3.2.7) |
| `buy_order` | `fewest` | Pirkt trūkstošās kārtis – Kuri komplekti ir pirmie: `fewest` = ar vismazāk trūkstošām kārtīm / `cheap` = lētākie / `played` = vispirms visvairāk spēlētās / `name` = pēc nosaukuma (3.2.7) |
| `buy_max_card` | 0 | Pirkt trūkstošās kārtis – Izlaist komplektus, kuros kāda kārts ir dārgāka par (0 = bez ierobežojuma) [0–1000] (3.2.7) |
| `buy_max_set` | 0 | Pirkt trūkstošās kārtis – Izlaist komplektus, kas kopā maksā vairāk par (0 = bez ierobežojuma) [0–10000] (3.2.7) |
| `buy_budget` | 0 | Pirkt trūkstošās kārtis – Vienā reizē nepārsniegt šo summu (0 = bez ierobežojuma) [0–100000] (3.2.7) |
| `buy_skip_drops` | izslēgta | Pirkt trūkstošās kārtis – Izlaist spēles, kurās kārtis vēl krīt par velti (3.2.7) |
| `buy_skip_games` | – | Pirkt trūkstošās kārtis – Izlaist šīs spēles (AppID) (3.2.7) |
| `buy_again_days` | 1 | Pirkt trūkstošās kārtis – Tik dienu nepiedāvāt komplektu vēlreiz pēc tā atvēršanas platformā Steam [0–60] (3.2.7) |
| `buy_per_page` | 15 | Pirkt trūkstošās kārtis – Dažādas kārtis vienā Steam lapā [1–100] (3.2.7) |
| `buy_open` | ieslēgta | Pirkt trūkstošās kārtis – Atverot lapu, nolasīt to, kas ir par vecu (3.2.7) |
| `buy_pause` | 3 | Pirkt trūkstošās kārtis – Pauze starp diviem jautājumiem (sekundes) [1–60] (3.2.7) |
| `buy_hours` | 6 | Pirkt trūkstošās kārtis – Kārtis un cenas skaitās aktuālas tik stundu [1–720] (3.2.7) |
| `buy_all` | ieslēgta | Pirkt trūkstošās kārtis – Visu atbilstošo komplektu cenas lasīt fonā, pamazām (3.9.8) |
| `buy_all_pause` | 8 | Pirkt trūkstošās kārtis – Pauze starp diviem jautājumiem fonā (sekundes) [3–120] (3.9.8) |
| `buy_all_days` | 7 | Pirkt trūkstošās kārtis – Cenas fonā nolasīt vēlreiz pēc tik dienām [1–90] (3.9.8) |
| `fc_by` | `total` | Salīdzināt ar draugiem – Vietās skaitās: `total` = visas stundas / `recent` = pēdējās divas nedēļas (3.1.2) |
| `fc_view` | `friends` | Salīdzināt ar draugiem – Vispirms rādīt: `friends` = Draugi / `together` = Viens draugs / `games` = Spēle pēc spēles (3.1.2) |
| `fc_open` | ieslēgta | Salīdzināt ar draugiem – Atverot lapu, nolasīt to, kas ir par vecu (3.1.2) |
| `fc_free` | ieslēgta | Salīdzināt ar draugiem – Ieskaitīt spēlētās bezmaksas spēles (3.1.2) |
| `fc_private` | ieslēgta | Salīdzināt ar draugiem – Rādīt arī draugus bez redzamām stundām (3.1.2) |
| `fc_played` | izslēgta | Salīdzināt ar draugiem – Tikai spēles, ko spēlējuši abi (3.1.2) |
| `fc_min_hours` | 0 | Salīdzināt ar draugiem – Spēles: tikai no tik stundām (0 = visas) [0–10000] (3.1.2) |
| `fc_skip_games` | – | Salīdzināt ar draugiem – Izlaist šīs spēles (AppID) (3.1.2) |
| `fc_most` | 0 | Salīdzināt ar draugiem – Ne vairāk kā tik draugu vienā reizē (0 = visi) [0–2000] (3.1.2) |
| `fc_pause` | 1 | Salīdzināt ar draugiem – Pauze starp diviem jautājumiem (sekundes) [0–60] (3.1.2) |
| `fc_hours` | 24 | Salīdzināt ar draugiem – Draugu stundas skaitās aktuālas tik stundu [1–720] (3.1.2) |
| `fc_hidden` | [] | Salīdzināt ar draugiem – Šo cilvēku nekad nejautāt (3.1.2) |
| `ng_kind` | `any` | Spēļu vakars – Ko tā prot: `any` = Visas daudzspēlētāju spēles / `online` = Tiešsaistē / `coop` = Kopā (co-op) / `versus` = Viens pret otru / `couch` = Uz viena dīvāna / `lan` = Lokālajā tīklā (3.6.7) |
| `ng_show` | `any` | Spēļu vakars – Kam tā ir: `any` = Viss, kas der / `all` = Ir visiem / `share` = Pietiek ar vienu eksemplāru / `buy` = Kādam trūkst (3.6.7) |
| `ng_sort` | `played` | Spēļu vakars – Secība: `played` = Visvairāk kopīgu stundu / `fresh` = Vispirms maz spēlētās / `liked` = Vispirms labākās atsauksmes / `name` = Pēc nosaukuma / `price` = Vispirms lētākie (3.6.7) |
| `ng_played` | `any` | Spēļu vakars – Līdz šim spēlēts: `any` = Jaunas un zināmas / `new` = Visiem jauna / `known` = Visi to zina (3.6.7) |
| `ng_missing` | 1 | Spēļu vakars – Ieteikt pirkšanu, ja spēles trūkst ne vairāk kā tik cilvēkiem (0 = nekad) [0–10] (3.6.7) |
| `ng_price` | 0 | Spēļu vakars – Ieteikt pirkšanu līdz šai cenai par cilvēku (0 = jebkura cena) [0–500] (3.6.7) |
| `ng_reviews` | 0 | Spēļu vakars – Atsauksmes: vismaz tik procentu pozitīvu (0 = jebkurš) [0–100] (3.6.7) |
| `ng_share` | ieslēgta | Spēļu vakars – Ieskaitīt spēles ar Remote Play Together, kurām pietiek ar vienu eksemplāru (3.6.7) |
| `ng_free` | ieslēgta | Spēļu vakars – Rādīt bezmaksas spēles, kuras kādam vēl jāpievieno (3.6.7) |
| `ng_most` | 2000 | Spēļu vakars – Veikalam jautāt par ne vairāk kā tik spēlēm [100–20000] (3.6.7) |
| `ng_open` | ieslēgta | Spēļu vakars – Trūkstošo nolasīt, tiklīdz grupa mainās (3.6.7) |
| `ng_names` | ieslēgta | Spēļu vakars – Nokopētajā tekstā pateikt, kam spēles trūkst (3.6.7) |
| `ng_skip` | – | Spēļu vakars – Izlaist šīs spēles (AppID) (3.6.7) |
| `ng_hours` | 24 | Spēļu vakars – Veikala atbilde ir derīga tik stundu [1–168] (3.6.7) |
| `fa_by` | `unlocked` | Salīdzināt sasniegumus – Vietās skaitās: `unlocked` = atbloķētie sasniegumi / `perfect` = spēles ar 100 % / `average` = vidējais progress (3.2.6) |
| `fa_view` | `friends` | Salīdzināt sasniegumus – Vispirms rādīt: `friends` = Draugi / `together` = Viens draugs / `games` = Spēle pēc spēles (3.2.6) |
| `fa_show` | `all` | Salīdzināt sasniegumus – No viena drauga rādīt: `all` = visas spēles / `theirs` = draugam ir vairāk / `mine` = jums ir vairāk (3.2.6) |
| `fa_open` | ieslēgta | Salīdzināt sasniegumus – Atverot lapu, nolasīt to, kas ir par vecu (3.2.6) |
| `fa_secret` | izslēgta | Salīdzināt sasniegumus – Rādīt slēpto sasniegumu tekstu (3.2.6) |
| `fa_started` | izslēgta | Salīdzināt sasniegumus – Tikai spēles, ko iesākuši abi (3.2.6) |
| `fa_min_total` | 0 | Salīdzināt sasniegumus – Spēles: tikai no tik sasniegumiem (0 = visas) [0–5000] (3.2.6) |
| `fa_unplayed` | izslēgta | Salīdzināt sasniegumus – Jautāt arī par spēlēm bez spēles laika (vairāk jautājumu Steam) (3.2.6) |
| `fa_most` | 0 | Salīdzināt sasniegumus – Ne vairāk kā tik draugu vienā reizē (0 = visi) [0–2000] (3.2.6) |
| `fa_pause` | 1 | Salīdzināt sasniegumus – Pauze starp diviem jautājumiem (sekundes) [0–60] (3.2.6) |
| `fa_single` | 50 | Salīdzināt sasniegumus – Ja Steam atbild tikai spēli pa spēlei: jautāt ne vairāk kā par tik spēlēm katram draugam (0 = nevienu) [0–500] (3.2.6) |
| `fa_hours` | 72 | Salīdzināt sasniegumus – Draugu sasniegumi skaitās aktuāli tik stundu [1–720] (3.2.6) |
| `boom_timer_seconds` | 120 | Pašiznīcināšanās režīms – Drošības taimeris (sekundes, vismaz 120) (2.6.6) |
| `boom_what` | `idle` | Pašiznīcināšanās režīms – Pašiznīcināšanās veids. “Pa īstam” nozīmē: Steam sāk spēli tā, it kā jūs būtu noklikšķinājuši uz “Spēlēt”. Programmas, rīki un spēles, kurām vēl vajag atjauninājumu, paliek ārpusē, tāpat kā viss, ko neļauj aizsardzība. Spēles, kas darbojas caur citu palaidēju, iespējams, būs jāaizver pašiem. `idle` = Idlo visa bibliotēka / `real` = Visas instalētās spēles pa īstam / `both` = Abi: instalētās pa īstam, pārējās idlo (3.0.2) |
| `boom_phone` | izslēgta | Pašiznīcināšanās režīms – Tālruņi drīkst sākt šo režīmu. Izslēgts (ieteicams): neviens tālrunis to nevar sākt, pat ne administratora tālrunis. Apturēt var vienmēr. Šo slēdzi var mainīt tikai šeit, datorā. (3.0.2) |
| `boom_real_pause` | 5.0 | Pašiznīcināšanās režīms – Īstās spēles: pauze starp divām (sekundes) (3.0.2) |
| `boom_real_max` | 0 | Pašiznīcināšanās režīms – Īstās spēles: ne vairāk kā (0 = visas) (3.0.2) |
| `boom_real_grace` | 10 | Pašiznīcināšanās režīms – Īstās spēles: laiks aizvērties pašām (sekundes) (3.0.2) |
| `boom_kinds` | game, free, app, tool, extra, family | Pašiznīcināšanās režīms – Kas tiek sākts (2.6.6) |
| `boom_excluded` | izslēgta | Pašiznīcināšanās režīms – Sākt arī izslēgtās spēles (2.6.6) |
| `boom_wave` | 10 | Pašiznīcināšanās režīms – Spēles vienā vilnī (2.6.6) |
| `boom_wave_pause` | 1.0 | Pašiznīcināšanās režīms – Pauze starp diviem viļņiem (sekundes) (2.6.6) |
| `boom_minutes` | 0 | Pašiznīcināšanās režīms – Beigt pēc (minūtēm, 0 = līdz apturēšu) (2.6.6) |
| `boom_min_free_mb` | 0 | Pašiznīcināšanās režīms – Avārijas bremze: beigt zem (MB brīvas atmiņas, 0 = izslēgts) (2.6.6) |
| `boom_low_priority` | ieslēgta | Pašiznīcināšanās režīms – Vispirms procesoru atstāt Windows un žurnālam (2.6.6) |
| `boom_resume` | ieslēgta | Pašiznīcināšanās režīms – Pēc tam turpināt to, kas darbojās iepriekš (2.6.6) |
| `boom_backup` | ieslēgta | Pašiznīcināšanās režīms – Pirms sākuma izveidot iestatījumu un datubāzu rezerves kopiju (2.6.6) |
| `boom_beat_seconds` | 1.0 | Pašiznīcināšanās režīms – Avārijas žurnāls: stāvokli pierakstīt ik pēc (sekundēm) (2.6.6) |
| `boom_keep_logs` | 10 | Pašiznīcināšanās režīms – Cik avārijas žurnālu glabāt (2.6.6) |
| `mw_on` | ieslēgta | Cenas signāls – Pārbaudīt novērojumu saraksta cenas (ieteicams) (2.6.1) |
| `mw_minutes` | 30 | Cenas signāls – Pārbaudīt ik pēc … minūtēm (2.6.1) |
| `mw_desktop` | ieslēgta | Cenas signāls – Ziņojums šajā datorā (2.6.1) |
| `mw_phone` | ieslēgta | Cenas signāls – Ziņojums tālrunī (2.6.1) |
| `mw_quiet` | izslēgta | Cenas signāls – Klusās stundas: šajā laikā nav signālu (2.6.1) |
| `mw_quiet_from` | 22 | Cenas signāls – Kluss no (stunda) (2.6.1) |
| `mw_quiet_to` | 8 | Cenas signāls – Kluss līdz (stunda) (2.6.1) |
| `mw_quiet_do` | vēlāk | Cenas signāls – Signāli no klusajām stundām (2.6.1) |
| `mw_new_drop` | 10 | Cenas signāls – Pateikt man, kad krītas par … % (0 = nē) (2.6.1) |
| `mw_new_rise` | 0 | Cenas signāls – Pateikt man, kad kāpj par … % (0 = nē) (2.6.1) |
| `mw_new_days` | 7 | Cenas signāls – Izmaiņa skaitās šādā laikā (2.6.1) |
| `mw_new_once` | izslēgta | Cenas signāls – Signalizēt tikai vienreiz, tad izslēgt (2.6.1) |
| `mw_source` | zemākā | Cenas signāls – Kura cena skaitās (2.6.1) |
| `mw_confirm` | 1 | Cenas signāls – Signalizēt tikai pēc tik pārbaudēm pēc kārtas (2.6.1) |
| `mw_rearm` | 3 | Cenas signāls – Gatavs signalizēt vēlreiz, kad cena atgriezusies par … % (2.6.1) |
| `mw_more` | 10 | Cenas signāls – Signalizēt vēlreiz, ja cena mainās vēl par … % (0 = nē) (2.6.1) |
| `mw_repeat_hours` | 0 | Cenas signāls – Atgādināt ik pēc … stundām, kamēr tas turpinās (0 = nē) (2.6.1) |
| `mw_min_sold` | 0 | Cenas signāls – Signalizēt tikai tad, ja 24 stundās pārdoti vismaz (2.6.1) |
| `mw_pause` | 8 | Cenas signāls – Pauze starp diviem jautājumiem (sekundes) (2.6.1) |
| `mw_adapt` | ieslēgta | Cenas signāls – Pašam palēnināties pēc “par daudz pieprasījumu” (2.6.1) |
| `mw_rest_minutes` | 5 | Cenas signāls – Pārtraukums pēc “par daudz pieprasījumu” (minūtes, katru reizi divkāršojas) (2.6.1) |
| `mw_log_most` | 200 | Cenas signāls – Cik agrāko signālu glabāt (2.6.1) |
| `cleanup_steam_leftovers` | ieslēgta | Steam atliekas |

## Tālvadība no tālruņa
| Atslēga | Noklusējums | Nozīme |
|---|---|---|
| `remote_enabled` | izslēgta | iesl./izsl |
| `remote_port` | 8765 | ports |
| `remote_address` (2.2.3) | – | Adrese QR kodā; tukšs = pirmā (mājas tīkls) |
| `remote_tls` | ieslēgta | šifrēšana |
| `remote_cert_renew` / `remote_cert_every` / `remote_cert_unit` | `start` / 30 / `days` | sertifikāta atjaunošana |
| `remote_relay` (2.1.6) | izslēgta | Mājās un ceļā |
| `remote_relay_url` | – | Pastkastes adrese |
| `remote_relay_access` / `remote_relay_key` | – | Abas pastkastes atslēgas, glabātas šifrētas |
| `remote_relay_actions` | ieslēgta | Vadīt arī ceļā (izslēgts: tikai skatīties) |
| `remote_relay_login` | ieslēgta | Steam pierakstīšanās arī ceļā |
| `remote_relay_log` | ieslēgta | Rādīt žurnālu arī ceļā |
| `remote_phones` (2.5.7) | – | Savienotie tālruņi ar savām atslēgām un tiesībām, glabāti šifrēti |
| `remote_new_role` | `control` | Jaunu savienoto tālruņu tiesības (`read`, `control`) |
| `remote_relay_admin` | ieslēgta | Administratora tālruņi drīkst pārvaldīt tālruņus arī ceļā |
| `remote_control_login` | ieslēgta | Arī tālruņi ar tiesībām “Vadīt” drīkst pierakstīties Steam |
| `remote_control_settings` (2.9.8) | ieslēgta | Tālruņi ar tiesībām “Vadīt” drīkst mainīt programmas iestatījumus. Lapām par piekļuvi, pierakstīšanos un citiem pakalpojumiem vienmēr vajag administratora tālruni. |
| `remote_sync_phones` (3.1.5) | ieslēgta | Savienotajiem tālruņiem, kas drīkst mainīt iestatījumus, ir kopīgi iestatījumi ar šo datoru |
| `remote_friends` (3.2.1) | `all` | Tālruņi drīkst redzēt salīdzinājumu ar draugiem: `all` = Visi savienotie tālruņi / `control` = Tikai tālruņi ar tiesībām “Vadīt” vai “Administrators” / `admin` = Tikai administratora tālruņi / `off` = Neviens tālrunis, tikai šis dators. Jūsu draugu vārdi un stundas tad no šī datora nonāk tālrunī, vienmēr pa šifrēto līniju. Tālrunis neko no tā neglabā. |
| `remote_friend_achievements` (3.2.6) | `same` | Tālruņi drīkst redzēt sasniegumu salīdzinājumu: `same` = Tāpat kā stundām / `all` = Visi savienotie tālruņi / `control` = Tikai tālruņi ar tiesībām “Vadīt” vai “Administrators” / `admin` = Tikai administratora tālruņi / `off` = Neviens tālrunis, tikai šis dators. Jūsu draugu vārdi un sasniegumi tad no šī datora nonāk tālrunī, vienmēr pa šifrēto līniju. Abus Steam tāpat rāda visiem, un tālrunis neko no tā neglabā. |
| `remote_night` (3.6.7) | `same` | Tālruņi drīkst redzēt spēļu vakaru: `same` = Tāpat kā stundām / `all` = Visi savienotie tālruņi / `control` = Tikai tālruņi ar tiesībām “Vadīt” vai “Administrators” / `admin` = Tikai administratora tālruņi / `off` = Neviens tālrunis, tikai šis dators. Jūsu draugu vārdi un viņu spēles tad no šī datora nonāk tālrunī, vienmēr pa šifrētu līniju. Steam abus tik un tā rāda visiem, un tālrunis neko no tā nesaglabā. |
| `remote_paid` (3.3.0) | `admin` | Kuri tālruņi drīkst redzēt samaksātās cenas: `all` = Visi savienotie tālruņi / `control` = Tikai tālruņi ar tiesībām “Vadīt” vai “Administrators” / `admin` = Tikai administratora tālruņi / `off` = Neviens tālrunis, tikai šis dators. Tas, ko pirkāt un cik tas toreiz maksāja, no šī datora tad nonāk šajos tālruņos, tikai pa šifrēto līniju. Maksājumu dati netiek ne lasīti, ne sūtīti. |
| `remote_wishes` (3.3.3) | `all` | Kuri tālruņi drīkst redzēt vēlmju sarakstu: `all` = Visi savienotie tālruņi / `control` = Tikai tālruņi ar tiesībām “Vadīt” vai “Administrators” / `admin` = Tikai administratora tālruņi / `off` = Neviens tālrunis, tikai šis dators. Saraksts, tā cenas un jūsu vēlmes tad no šī datora nonāk uz šiem tālruņiem, tikai pa šifrēto savienojumu. Lai mainītu vēlmi, tālrunim jādrīkst vadīt. |
| `remote_saves` (3.3.4) | `all` | Kuri tālruņi drīkst redzēt saglabājumu rezerves kopijas: `all` = Visi savienotie tālruņi / `control` = Tikai tālruņi ar tiesībām “Vadīt” vai “Administrators” / `admin` = Tikai administratora tālruņi / `off` = Neviens tālrunis, tikai šis dators. Uz šiem tālruņiem nonāk tikai spēļu nosaukumi un rezerves kopiju datums un lielums, nekad fails. Tālrunis, kas drīkst vadīt, var arī sākt dublēšanu. |
| `remote_level` (3.3.5) | `all` | Kuri tālruņi drīkst redzēt Steam līmeni: `all` = Visi savienotie tālruņi / `control` = Tikai tālruņi ar tiesībām “Vadīt” vai “Administrators” / `admin` = Tikai administratora tālruņi / `off` = Neviens tālrunis, tikai šis dators. Uz šiem tālruņiem nonāk jūsu līmenis, jūsu XP un lētākā ceļa nozīmītes. Tālrunis, kas drīkst vadīt, var arī likt datoram vēlreiz vaicāt Steam. |
| `remote_steam_check` (3.3.7) | `all` | Tālruņi drīkst redzēt Steam pārbaudi: `all` = Visi savienotie tālruņi / `control` = Tikai tālruņi ar tiesībām “Vadīt” vai “Administrators” / `admin` = Tikai administratora tālruņi / `off` = Neviens tālrunis, tikai šis dators. Lapa rāda tikai to, kuras atbildes ir tādas, kā gaidīts, nekad to saturu. |
| `remote_shots` (3.3.8) | `all` | Kuri tālruņi drīkst redzēt, cik ekrānuzņēmumu ir: `all` = Visi savienotie tālruņi / `control` = Tikai tālruņi ar tiesībām “Vadīt” vai “Administrators” / `admin` = Tikai administratora tālruņi / `off` = Neviens tālrunis, tikai šis dators. Uz šiem tālruņiem nonāk tikai spēļu nosaukumi, skaitļi, datumi un lielumi. Tālrunis, kas drīkst vadīt, var arī likt nokopēt jaunos attēlus. |
| `remote_shot_pics` (3.3.8) | `off` | Kuri tālruņi drīkst redzēt mazos ekrānuzņēmumu attēlus: `all` = Visi savienotie tālruņi / `control` = Tikai tālruņi ar tiesībām “Vadīt” vai “Administrators” / `admin` = Tikai administratora tālruņi / `off` = Neviens tālrunis, tikai šis dators. Izslēgts, līdz to ieslēdzat, jo ekrānuzņēmumos var būt redzamas sarakstes vai vārdi. Tiek sūtīts tikai Steam mazais priekšskatījums, apmēram 200 pikseļu plats, pa šifrēto savienojumu un tikai tad, kad lietotnē atverat spēli. Tālrunis to neglabā. |
| `remote_room` (3.4.0) | `all` | Kas redz diskus un instalētās spēles: `all` = Visi savienotie tālruņi / `control` = Tikai tālruņi ar tiesībām “Vadīt” vai “Administrators” / `admin` = Tikai administratora tālruņi / `off` = Neviens tālrunis, tikai šis dators. Tālrunis saņem katra diska īso nosaukumu, tā brīvo vietu un katras spēles nosaukumu, lielumu, jūsu stundas, pēdējo spēlēšanu un saglabājuma rezerves kopijas vecumu. Mapes ne. No tālruņa neko nevar atinstalēt. |
| `remote_diary` (3.4.1) | `all` | Kas redz spēļu dienasgrāmatu: `all` = Visi savienotie tālruņi / `control` = Tikai tālruņi ar tiesībām “Vadīt” vai “Administrators” / `admin` = Tikai administratora tālruņi / `off` = Neviens tālrunis, tikai šis dators. Tālrunis saņem, kad un cik ilgi spēlējāt kuru spēli, un jūsu bibliotēkas īstās stundas. No tālruņa neko nevar mainīt vai dzēst. |
| `remote_trophies` (3.4.3) | `all` | Trofeju skapis tālruņos: `all` = Visi savienotie tālruņi / `control` = Tikai tālruņi ar tiesībām “Vadīt” vai “Administrators” / `admin` = Tikai administratora tālruņi / `off` = Neviens tālrunis, tikai šis dators. Tālrunis saņem jūsu retāko sasniegumu nosaukumus ar to spēlēm, punktus un summas. Paslēptās spēles paliek ārpusē. |
| `remote_pile` (3.4.4) | `all` | Kas redz kauna kaudzi: `all` = Visi savienotie tālruņi / `control` = Tikai tālruņi ar tiesībām “Vadīt” vai “Administrators” / `admin` = Tikai administratora tālruņi / `off` = Neviens tālrunis, tikai šis dators. Tālrunis saņem jūsu spēļu nosaukumus ar to stāvokli, jūsu paša stundas, iziešanas laiku un to, kad pēdējoreiz tiešām spēlējāt. Tas var arī iestatīt spēles stāvokli. |
| `remote_gone` (3.4.7) | `all` | Vairs nenopērkamās spēles tālruņos: `all` = Visi savienotie tālruņi / `control` = Tikai tālruņi ar tiesībām “Vadīt” vai “Administrators” / `admin` = Tikai administratora tālruņi / `off` = Neviens tālrunis, tikai šis dators. Tālrunis saņem šo spēļu nosaukumus, kopš kura laika tās ir pazudušas un cik stundu tajās esat nospēlējis, pēc izvēles arī jūsu vēlmju saraksta spēles. Paslēptās spēles netiek sūtītas. |
| `remote_addons` (3.4.9) | `all` | Jūsu spēļu DLC tālruņos: `all` = Visi savienotie tālruņi / `control` = Tikai tālruņi ar tiesībām “Vadīt” vai “Administrators” / `admin` = Tikai administratora tālruņi / `off` = Neviens tālrunis, tikai šis dators. Tālrunis saņem trūkstošo DLC nosaukumus un cenas, kā arī to, cik DLC jums ir katrai spēlei. Slēptās spēles netiek rādītas. |
| `remote_launch` (3.5.0) | `control` | Palaišanas opcijas tālruņos: `all` = Visi savienotie tālruņi / `control` = Tikai tālruņi ar tiesībām “Vadīt” vai “Administrators” / `admin` = Tikai administratora tālruņi / `off` = Neviens tālrunis, tikai šis dators. Tikai lasīšanai: palaišanas opcijas var palaist jebkuru programmu, tāpēc tās maina tikai datorā. Paroles un atslēgas tajās ir aizkrāsotas, paslēptās spēles netiek sūtītas. |
| `remote_players` (3.5.2) | `all` | Spēlētāju skaits tālruņos: `all` = Visi savienotie tālruņi / `control` = Tikai tālruņi ar tiesībām “Vadīt” vai “Administrators” / `admin` = Tikai administratora tālruņi / `off` = Neviens tālrunis, tikai šis dators. Tālrunis saņem jūsu spēļu nosaukumus, cik cilvēku tās spēlē un jūsu paša stundas. Paslēptās spēles netiek sūtītas. |
| `remote_cloud` (3.5.3) | `all` | Steam mākonis tālruņos: `all` = Visi savienotie tālruņi / `control` = Tikai tālruņi ar tiesībām “Vadīt” vai “Administrators” / `admin` = Tikai administratora tālruņi / `off` = Neviens tālrunis, tikai šis dators. Tālruņi redz spēles ar to failu skaitu un lielumu, bet nekad failu nosaukumus vai saturu. Kopijas vienmēr nonāk datorā. Slēptās spēles paliek ārpusē. |
| `remote_jotter` (3.5.5) | `control` | Spēļu piezīmes tālruņos: `all` = Visi savienotie tālruņi / `control` = Tikai tālruņi ar tiesībām “Vadīt” vai “Administrators” / `admin` = Tikai administratora tālruņi / `off` = Neviens tālrunis, tikai šis dators. Tālrunis saņem visu, ko uzrakstījāt, jūsu vērtējumus, stāvokļus un stundas, vienmēr šifrēti. Neko no tā tas nepatur. Tālruņi, kas drīkst vadīt, var arī rakstīt. Paslēptās spēles netiek sūtītas. |
| `remote_shops` (3.5.6) | `all` | Spēles no citiem veikaliem tālruņos: `all` = Visi savienotie tālruņi / `control` = Tikai tālruņi ar tiesībām “Vadīt” vai “Administrators” / `admin` = Tikai administratora tālruņi / `off` = Neviens tālrunis, tikai šis dators. Tālrunis saņem nosaukumus, veikalus, vai spēle ir instalēta, jūsu stundas un sakritību ar Steam. Mapi tas nesaņem nekad. Paslēptās spēles paliek ārpusē. |
| `remote_companions` (3.5.8) | `control` | Spēļu programmas tālruņos: `all` = Visi savienotie tālruņi / `control` = Tikai tālruņi ar tiesībām “Vadīt” vai “Administrators” / `admin` = Tikai administratora tālruņi / `off` = Neviens tālrunis, tikai šis dators. Tālrunis redz programmu nosaukumus, vai tās ir atvērtas un kas noticis pēdējais, bet nekad failu vai mapi. Tālruņi, kas drīkst vadīt, programmu var ieslēgt vai izslēgt. Pievienot vai sākt tie nevar. |
| `remote_mods` (3.5.9) | `all` | Darbnīcas modifikācijas tālruņos: `all` = Visi savienotie tālruņi / `control` = Tikai tālruņi ar tiesībām “Vadīt” vai “Administrators” / `admin` = Tikai administratora tālruņi / `off` = Neviens tālrunis, tikai šis dators. Tālruņi redz modifikācijas ar to stāvokli un lielumu, bet nekad šī datora mapi. Kopijas vienmēr nonāk datorā. Paslēptās spēles paliek paslēptas. |
| `remote_downloads` (3.4.6) | `all` | Kas redz Steam lejupielādes: `all` = Visi savienotie tālruņi / `control` = Tikai tālruņi ar tiesībām “Vadīt” vai “Administrators” / `admin` = Tikai administratora tālruņi / `off` = Neviens tālrunis, tikai šis dators. Tālrunis saņem tā nosaukumus un lielumus, ko Steam lādē un ir ielādējis, ātrumu un to, vai idlošana atbrīvo vietu. Mapes ne. Tālrunis, kas drīkst vadīt, var likt idlošanai atbrīvot vietu vai turpināt. |
| `remote_read_log` | ieslēgta | Tālruņi ar tiesībām “Tikai skatīties” drīkst redzēt žurnālu |
| `remote_phone_note` | ieslēgta | Ziņojums šajā datorā, kad tiek savienots tālrunis |
| `remote_away_days` | 0 | Izrakstīt tālruņus, kas nav redzēti tik dienu (0 = nekad) |
| `remote_patch_show` (2.9.4) | ieslēgta | Rādīt Android tālruņu drošības atjauninājuma datumu |
| `remote_patch_days` | 90 | Atzīmēt drošības atjauninājumus, kas vecāki par tik dienām (0 = nekad) |
| `remote_relay_pair` (2.7.2) | ieslēgta | Savienot jaunus tālruņus caur pastkasti |
| `remote_invite_minutes` | 10 | Savienošana no jebkurienes: minūtes, līdz QR koda derīgums beidzas |
| `remote_invite_phones` | 1 | Savienošana no jebkurienes: cik tālruņu ielaiž viens QR kods |
| `chat_on` (2.5.8) | ieslēgta | Ziņapmaiņa starp šo datoru un tālruņiem |
| `chat_between` | ieslēgta | Tālruņi drīkst rakstīt cits citam |
| `chat_read_only` | ieslēgta | Tālruņi, kas drīkst tikai skatīties, drīkst rakstīt |
| `chat_road` | ieslēgta | Arī ceļā, caur jūsu Cloudflare pastkasti |
| `chat_receipts` | ieslēgta | Paziņot pārējiem, ko esmu izlasījis |
| `chat_sound` | ieslēgta | Skaņa jaunām ziņām |
| `chat_secret` | izslēgta | Apslēpt jaunās ziņas (stingri slepeni) |
| `chat_enter` | ieslēgta | Enter nosūta, Shift + Enter sāk jaunu rindu |
| `chat_note` | `name` | Paziņojums par jaunām ziņām (`off`, `some`, `name`, `full`) |
| `chat_burn` | 0 | Jaunas ziņas pēc izlasīšanas pašas iznīcinās (`0`, `10`, `60`, `3600`, `86400`) |
| `chat_keep_days` | 0 | Dzēst ziņas šajā ierīcē pēc (`0`, `1`, `7`, `30`, `90`, `365`) |
| `chat_days` | 14 | Nepiegādātās ziņas gaida (`1`, `7`, `14`, `30`) |
| `chat_key_days` | 7 | Jauna vēstuļu atslēga pēc (`1`, `7`, `30`) |
| `chat_sync_what` (2.9.5) | `note, receipts, secret, burn, keep, keys, groups` | Vienādi iestatījumi visās ierīcēs: Koplietots no ziņapmaiņas (`note` = Paziņojums par jaunām ziņām, `receipts` = Paziņot pārējiem, ko esmu izlasījis, `secret` = Apslēpt jaunās ziņas (stingri slepeni), `burn` = Jaunas ziņas pēc izlasīšanas pašas iznīcinās, `keep` = Dzēst ziņas šajā ierīcē pēc, `keys` = Jauna vēstuļu atslēga pēc, `groups` = Mainīt grupas no jebkuras ierīces) |
| `chat_sync_more` (2.9.7) | `news_others, news_tests, net_ask, update_told, update_back` | Vienādi iestatījumi visās ierīcēs: Koplietots no pārējiem iestatījumiem (`news_others` = `update_log_others`, `news_tests` = `update_log_tests`, `net_ask` = `net_public_ip`, `update_told` = `update_tell_after`, `update_back` = `update_back_updates`) |
| `ping_keep` (2.3.3) | ieslēgta | Glabāt ping vēsturi |
| `ping_keep_days` | 365 | Glabāt ping mērījumus (dienas). 0 = uz visiem laikiem. Tiek glabāti ne vairāk kā 4 000 jaunākie mērījumi. |
| `nb_way` (2.9.6) | `calm` | Kad ziņojumam jāatnāk? `calm` = Apvienoti, tiklīdz nekas jauns vairs nenāk (ieteicams), `every` = Apvienoti, ar fiksētu intervālu, `daily` = Apvienoti, reizi dienā, `each` = Uzreiz, katrs atsevišķi (daudz ziņojumu) |
| `nb_kinds` | `free, game` | Kas tiek apvienots: `free` = Pievienotas jaunas bezmaksas pakotnes, `game` = Spēle sasniedza savu mērķi, `other` = Viss pārējais (Steam pasākumi, cenas, interneta pārtraukums …) |
| `nb_quiet_minutes` / `nb_max_minutes` | 5 / 60 | Nekas jauns (minūtes) / Bet negaidīt ilgāk par (minūtes) |
| `nb_every_minutes` / `nb_hour` | 60 / 18 | Intervāls (minūtes) / Šajā stundā (0–23) |
| `nb_names` | 5 | Nosaukt tik pakotņu vai spēļu (0 = tikai skaitu) |
| `nb_ver_way` (4.0.2) | `pace` | Šīs programmas jaunās versijas: `pace` = Pirmā uzreiz, nākamās kopā (ieteicams), `daily` = Apvienoti, reizi dienā, `each` = Uzreiz, katrs atsevišķi (daudz ziņojumu) |
| `nb_ver_hours` / `nb_ver_hour` | 6 / 18 | Nākamais ziņojums ne agrāk kā pēc (stundām) / Šajā stundā (0–23) |
| `push_enabled` (1.8.8) | izslēgta | Sūtīt ziņojumus uz tālruni |
| `push_tell` | `game, finished, stopped, standby, free, notice, offline` | Par ko ziņot: `game` = Spēle sasniedza savu mērķi, `finished` = Viss pabeigts, `stopped` = Apturēts, lai gan darbs vēl palicis, `standby` = Gaida jaunas spēles, `free` = Pievienotas jaunas bezmaksas pakotnes, `notice` = Steam pasākumi (izpārdošanas, uzlīmes, datumi), `offline` = Signāls: dators vairs nav sasniedzams, `started` = Kaut kas tika sākts |
| `push_topic` | – | Privāts kanāls (turiet noslēpumā kā paroli) |
| `push_server` / `push_token` | `https://ntfy.sh` / – | ntfy serveris / Piekļuves pilnvara (pēc izvēles) |
| `push_offline_minutes` / `push_offline_running` | 30 / ieslēgta | Bezsaistes trauksme pēc (minūtes) / Bezsaistes trauksme tikai tad, kad kaut kas darbojas |
| `push_names` / `push_pc_name` | ieslēgt / izslēgt | Nosaukt spēļu nosaukumus / Nosaukt šī datora nosaukumu |
| `push_collect_minutes` | 5 | Pabeigtās spēles krāt (minūtes, 0 = paziņot uzreiz) |
| `push_priority` | 3 | Svarīgums (1 = bez skaņas, 5 = steidzami) |
| `push_quiet` / `push_quiet_from` / `push_quiet_to` | izslēgta / 22 / 8 | Klusās stundas: pienāk bez skaņas / Kluss no (stunda) / Kluss līdz (stunda) |
| `push_alarm_loud` | izslēgta | Bezsaistes trauksme drīkst skanēt arī tad |
| `push_day_max` | 100 | Ne vairāk ziņojumu dienā |
| `push_click` | ieslēgta | Pieskāriens ziņojumam atver mūsu tālruņa lietotni |
| `out_discord_on` / `out_telegram_on` / `out_home_on` / `out_web_on` | izslēgta | Ziņojumi uz Discord, Telegram un citur – Sūtīt ziņojumus šurp (2.6.0) |
| `out_discord_tell` / `out_telegram_tell` / `out_home_tell` / `out_web_tell` | `game, finished, stopped, standby, free, event, check, limit, net, morning, price, giveaway, release, news, power, paid, cards, wish, saves, level, steam, shots, room, diary, trophy, pile, download, gone, addon, players, cloud, mods, shops` | Par ko ziņot: `game` = Spēle sasniedza savu mērķi, `finished` = Viss pabeigts, `stopped` = Apturēts, lai gan darbs vēl palicis, `standby` = Gaida jaunas spēles, `free` = Pievienotas jaunas bezmaksas pakotnes, `event` = Steam pasākumi (izpārdošanas, uzlīmes, datumi), `check` = Signālstieple: uzraudzīt spēles laiku, `limit` = Visas Steam vietas ir aizņemtas, `net` = Interneta pārtraukums, `morning` = Labrīta pārskats, `price` = Cenas signāls, `giveaway` = Bezmaksas spēles citos veikalos, `release` = Iznākšanas kalendārs, `news` = Jūsu spēļu jaunumi, `power` = Datora miegs, `started` = Kaut kas tika sākts, `paid` = Samaksātās cenas (3.3.0), `cards` = Kāršu sargs (3.3.1), `wish` = Vēlmju saraksts un piedāvājumu signāls (3.3.3), `saves` = Dublēt saglabājumus automātiski (3.3.4), `level` = Steam līmenis (3.3.5), `steam` = Steam pārbaude (3.3.7), `shots` = Kopēt ekrānuzņēmumus automātiski (3.3.8), `room` = Atbrīvot vietu pilnos diskos (3.4.0), `diary` = Spēļu dienasgrāmata (3.4.1), `trophy` = Trofeju skapis (3.4.3), `pile` = Kauna kaudze (3.4.4), `download` = Steam lejupielādes (3.4.6), `gone` = Vairs nav nopērkams (3.4.7), `addon` = Jūsu spēļu DLC (3.4.9), `players` = Spēlētāju skaits (3.5.2), `cloud` = Saglabājumi Steam mākonī (3.5.3), `mods` = Darbnīcas modifikācijas (3.5.9), `shops` = Spēles no citiem veikaliem (3.5.6) |
| `out_discord_names` / `out_telegram_names` / `out_home_names` / `out_web_names` | ieslēgta | Nosaukt spēļu nosaukumus |
| `out_discord_silent` / `out_telegram_silent` / `out_home_silent` / `out_web_silent` | izslēgta | Vienmēr pienākt bez skaņas |
| `out_discord_url` / `out_discord_card` | – / ieslēgta | Discord: Webhook URL (turiet noslēpumā) / Kā krāsaina kartīte, nevis vienkāršs teksts |
| `out_telegram_token` / `out_telegram_chat` / `out_telegram_topic` | – / – / 0 | Telegram: Jūsu bota pilnvara / Sarakstes numurs vai @kanāls / Grupas temats (numurs, 0 = nav) |
| `out_home_way` | `panel` | Home Assistant: Pienāk kā: `panel` = Piezīme vidē Home Assistant, `notify` = Ziņojums ierīcei (notify), `event` = Notikums automatizācijām, `webhook` = Webhook (bez pilnvaras) |
| `out_home_url` / `out_home_token` / `out_home_service` / `out_home_hook` | – | Home Assistant adrese / Ilgtermiņa piekļuves pilnvara / Pakalpojums, piemēram, mobile_app_my_phone / Webhook ID (turiet noslēpumā) |
| `out_web_url` / `out_web_token` | – | Sava adrese (webhook): Adrese (https://…) / Piekļuves pilnvara (pēc izvēles, tiek sūtīta kā Bearer) |
| `out_web_form` | `json` | Formāts: `json` = JSON ar visām detaļām, `slack` = Slack (arī Mattermost, Rocket.Chat), `text` = Vienkāršs teksts |
| `out_home_alive` / `out_web_alive` | 0 | Dzīvības zīme ik pēc (minūtes, 0 = nav) |
| `out_quiet` / `out_quiet_from` / `out_quiet_to` | izslēgta / 22 / 8 | Klusās stundas: pienāk bez skaņas / Kluss no (stunda) / Kluss līdz (stunda) |
| `out_collect_minutes` / `out_pc_name` / `out_day_max` | 5 / izslēgta / 200 | Pabeigtās spēles krāt (minūtes, 0 = paziņot uzreiz) / Nosaukt šī datora nosaukumu / Ne vairāk ziņojumu dienā |
| `phone_login` (2.0.3) | ieslēgta | Steam pierakstīšanās ar tālruni: Atļaut pierakstīšanos ar tālruni |
| `phone_login_keep` | ieslēgta | Glabāt šo pierakstīšanos šifrētu un pašam to atjaunot |
| `phone_login_notify` | ieslēgta | Pateikt tālrunim, kad vajadzīga pierakstīšanās |
| `phone_login_screen` | ieslēgta | Rādīt QR kodu datora ekrānā |
| `phone_login_warn` | ieslēgta | Laikus brīdināt, kad pierakstīšanās pati vairs nevar atjaunoties |
| `phone_login_minutes` | 5 | Gaidīt apstiprinājumu (minūtes) (1–30) |
| `phone_login_name` | – | Nosaukums, ko Steam rāda šim datoram (tukšs = automātiski) |
| `morning_enabled` (1.9.6) | ieslēgta | Labrīta pārskats: Sūtīt pārskatu |
| `morning_hour` / `morning_minute` | 8 / 0 | Stunda (0–23) / Minūte (0–59) |
| `morning_days` | [0,1,2,3,4,5,6] | Šajās dienās |
| `morning_late_hours` | 6 | Dators bija izslēgts: tik un tā nosūtīt līdz tik stundām vēlāk (0 = tikai laikā) |
| `morning_parts` | `hours, games, free, ach, errors, now, total, joke` | Kas tajā ir: `hours` = Spēlētās stundas, `games` = Spēles ar visvairāk stundām, `free` = Jaunas bezmaksas spēles, `ach` = Jauni sasniegumi, `errors` = Kļūdas, `now` = Kas pašlaik darbojas, `total` = Kopējais spēles laiks, `joke` = Nobeiguma piezīme |
| `morning_top` | 3 | Ne vairāk nosaukumu rindā |
| `morning_skip_empty` | izslēgta | Nesūtīt neko, ja nekas nav noticis |
| `morning_phone` / `morning_desktop` | ieslēgt / izslēgt | Ziņojums tālrunī / Ziņojums šajā datorā |
| `morning_push_names` | izslēgta | Sūtīt arī spēļu nosaukumus caur svešo push serveri (ntfy) |

## MI asistenti (MCP)
| Atslēga | Noklusējums | Nozīme |
|---|---|---|
| `ai_enabled` | izslēgta | MI asistenti iesl./izsl. |
| `ai_control` | izslēgta | atļaut vadību (izslēgts = tikai lasīt) |
| `ai_port` | 8766 | ports (tikai 127.0.0.1) |
| `ai_key` | – | galapunkta atslēga |
| `ai_blocked_tools` | `[]` | Ko MI drīkst izmantot: Noņemiet ķeksīti, un neviena MI lietotne to vairs neredzēs. Viss atzīmēts = ieteicams. |
| `ai_max_page` | 200 | Ne vairāk ierakstu vienā atbildē (10–1000) |
| `ai_lock_tries` | 10 | Nepareizas atslēgas līdz bloķēšanai (3–100) |
| `ai_lock_seconds` | 60 | Bloķēšanas laiks sekundēs (10–3600) |
| `ai_plugin_link` | izslēgta | Ļaut Claude paplašinājumam/spraudnim pašam atrast adresi un atslēgu (fails tikai jūsu lietotāja kontam) |

## Pārlūka paplašinājums (2.7.8)

Steam lapās jūsu pārlūkā rāda, cik tālu spēle šeit ir: stundas, mērķis, sasniegumi, darbojas vai ne. Viens klikšķis to sāk vai aptur.

| Atslēga | Noklusējums | Nozīme |
|---|---|---|
| `browser_enabled` | izslēgta | Ielaist pārlūka paplašinājumu |
| `browser_control` | ieslēgta | Paplašinājums drīkst sākt un apturēt spēles. Izslēgts: tas tikai skatās. Sasniegumus tas nekad nevar atbloķēt, un jūsu izlaistās spēles paliek izlaistas. |
| `browser_port` | 8767 | ports (tikai 127.0.0.1) |
| `browser_key` | – | galapunkta atslēga |
| `browser_lock_tries` | 10 | Nepareizas atslēgas līdz bloķēšanai (3–100) |
| `browser_lock_seconds` | 60 | Bloķēšanas laiks sekundēs (10–3600) |

## Komandrinda un servera režīms (1.5.5)
| Atslēga | Noklusējums | Nozīme |
|---|---|---|
| `cli_enabled` | ieslēgta | Šis logs atbild komandrindai (ieteicams) |
| `cli_achievements` | ieslēgta | Komandas drīkst sākt sasniegumu atbloķēšanu (katru reizi tikai ar --yes) |
| `server_start` | `playtime` | Servera režīms palaiž `playtime` / `achievements` / `both` / `resume` / `none` |
| `server_wait_minutes` | 10 | Minūtes, cik sākumā gaidīt Steam un pierakstīšanos tajā (0 = bezgalīgi) |
| `server_check_seconds` | 60 | Sekundes starp pārbaudēm, vai Steam vēl ir (0 = nekad) |
| `server_status_minutes` | 30 | Minūtes starp divām stāvokļa rindām žurnālā (0 = nekad) |
| `server_exit_when_done` | izslēgta | Beigt servera režīmu, kad vairs nav ko darīt |
| `server_remote` | ieslēgta | Servera režīms apkalpo arī tālvadību no tālruņa (ja tā ir ieslēgta) |
| `server_ai` | ieslēgta | Servera režīms apkalpo arī MI palīgus (ja tie ir ieslēgti) |

## Kešatmiņas
**Viss sadaļā Iestatījumi → “Kešatmiņa un Steam katalogs”:** opcijas inventāram, vēsturei, tirgus cenām, spēļu komplektiem, ProtonDB, iziešanas laikam, sasniegumu rādītājiem, ģimenei, līderu sarakstiem, pingiem un attēliem bija izkaisītas pa citām lapām un logiem. Tās ir pārvākušās šurp, sakārtotas pa tēmām; visas jūsu vērtības palika, kā bija. (2.4.3)

| Atslēga | Noklusējums | Nozīme |
|---|---|---|
| `cache_storage` | `file` | `file` = `steam_cache.db`, `memory` = tikai atmiņā, pēc katra starta veidots no jauna (1.3.1) |
| `catalog_memory` | `auto` | cik daudz no Steam kataloga atrodas RAM: `full` = visu, `part` = tikai aktīvā daļa, `auto` = atkarībā no iebūvētā RAM (2.0.2) |
| `catalog_memory_auto_gb` | `24` | `auto`: viss RAM, sākot no tik GB (2–1024) |
| `catalog_memory_entries` | `5000` | `part`: programmas, kuru pilnie dati paliek RAM (500–400000) |
| `cache_refresh` | `{}` | atsvaidzināšanas kārtula katrai kešatmiņai: `auto`, `never` vai ik pēc N `minutes`/`hours`/`days`, kad tā ir pilna; vismaz 60 min (katalogs, profila pārbaude, bezmaksas pakotnes) vai 15 min (1.3.1) |
| `catalog_prices` | `false` | katrai kataloga maksas programmai glabāt pašreizējo un līdz šim zemāko cenu, ne biežāk kā reizi dienā (1.3.1) |
| `profile_scan_scope` | `catalog` | kuras spēles aptver Steam profila pārbaude: `library` = tikai jūsu bibliotēku, `catalog` = jūsu bibliotēku, tad pārējo Steam katalogu (ieteicams); tās atbildes paliek svaigas vismaz 7 dienas, lai ko teiktu `cache_refresh` (1.4.6) |
| `profile_page_delay` | `2.0` | sekundes starp divām veikala lapām Steam profila pārbaudē, 1–60 (1.4.6) |

## Idlošanas grafiki
| Atslēga | Noklusējums | Nozīme |
|---|---|---|
| `schedule_enabled` | `false` | grafiki iesl./izsl. (1.3.8) |
| `schedule_rules` | `[]` | līdz 50 kārtulām: `name`, `enabled`, `action` (`allow`/`block`), `days` (0 = pirmdiena), `start`/`end` (`HH:MM`, beigas pirms sākuma = pāri pusnaktij, vienādi = visa diena), `modes` (`playtime`, `achievements`, `cards`, `free`), `date_from`/`date_until` (`YYYY-MM-DD[ HH:MM]`), `max_parallel` (0 = nemainīts) |
| `schedule_modes` | `{}` | katrai funkcijai: `outside` (`pause`, `stop`, `ignore`) un `auto_start` |
| `schedule_log` | `true` | katru pārslēgšanu ierakstīt žurnālā |
| `schedule_apply_parallel` | `true` | kārtulas drīkst samazināt spēļu skaitu reizē |

## Žurnāls
| Atslēga | Noklusējums | Nozīme |
|---|---|---|
| `debug_log_level` | `important` | `off` / `important` / `all` |
| `log_rotate_mb` | 10 | sadalīt žurnālu pie šī lieluma, 0 = nekad |
| `log_keep_files` | 3 | cik veco daļu paturēt, 0 = visas |

## Statistikas un sasniegumu redaktors (1.3.7)
| Atslēga | Noklusējums | Nozīme |
|---|---|---|
| `stats_editor_enabled` | `true` | piedāvāt statistikas redaktoru (labais klikšķis → *Rediģēt statistiku*) |
| `stats_confirm` | `always` | jautāt pirms saglabāšanas: `always` / `warnings` / `never` |
| `stats_respect_limits` | `true` | ievērot spēles min./maks. |
| `stats_respect_increment_only` | `true` | ievērot “drīkst tikai augt” (`false` = tikai brīdināt) |
| `stats_respect_max_change` | `true` | brīdināt par lielākiem lēcieniem, nekā spēle atļauj vienā saglabāšanā |
| `stats_edit_protected` | `false` | aizsargātu statistiku tik un tā mainīt |
| `stats_show_protected` / `stats_show_avgrate` | `true` / `true` | rādīt aizsargāto statistiku / vidējos rādītājus |
| `stats_warn_percent` / `stats_warn_absolute` | 1000 / 1000000 | brīdināt no izmaiņas par tik procentiem / par tik, 0 = nekad |
| `stats_backup` / `stats_backup_keep` | `true` / 20 | dublēt pirms saglabāšanas / cik rezerves kopiju paturēt katrai spēlei, 0 = visas |
| `stats_reset_enabled` / `stats_reset_achievements_too` | `false` / `false` | rādīt *Atiestatīt visu* / atiestatīt arī sasniegumus |
| `stats_save_wait_seconds` | 5 | cik sekundes gaidīt, līdz Steam ir saglabājis |
| `stats_float_decimals` | 2 | rādītās zīmes aiz komata |
| `achv_confirm` / `achv_fetch_percent` | `true` / `true` | jautāt pirms atbloķēšanas/aizslēgšanas / ielādēt pasaules procentus |
| `achv_default_filter` | `all` | filtrs atverot: `all` / `unlocked` / `locked` / `reachable` / `closed` |
| `achv_allow_protected` | `false` | aizsargātus sasniegumus tik un tā mainīt |
| `achv_allow_closed` | `false` | Mēģināt arī trūkstošo DLC sasniegumus un arhivētos (2.5.9) |
