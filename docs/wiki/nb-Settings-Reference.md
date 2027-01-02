# Oversikt over innstillingene

Alle innstillinger lagres i `config.json` i datamappen. Navnet i `code` er nøkkelen i filen.

På en bred skjerm viser innstillingssiden gruppene sine i opptil tre kolonner: Python fra omtrent 2100 px vindusbredde (to fra 1300 px). Smalere vinduer beholder én kolonne.

## Generelt
| Nøkkel | Standard | Betydning |
|---|---|---|
| `api_key` | tomt | Steam Web API-nøkkel (valgfri, 32 tegn) |
| `steam_id` | auto | den 17-sifrede SteamID64-en din |
| `language` | auto | språket til programmet: tom = systemspråket (ellers engelsk), eller ett av `en` `de` `fr` `es` `it` `pt-BR` `nl` `pl` `ru` `uk` `tr` `ja` `zh-CN` `zh-TW` `ko` `ar` `hi` `id` `vi` `th` `bn` `ur` `es-419` `pt-PT` `ms` `cs` `hu` `ro` `sv` `el` `bg` `da` `fi` `nb` `hr` `sk` `lt` `sl` `lv` `et` `ga`; gjelder etter en omstart (1.4.0) |
| `language_autofetch` | på | Hent språk som mangler, automatisk. Det valgte språket, et som er utdatert etter en oppdatering, og språket til en telefon som spør. Uten dette bare når du sier fra. (3.6.0) |
| `setup_show` | `first` | Vis oppsettveiviseren: `first` (Bare første gang), `always` (Ved hver start), `never` (Aldri). Den går gjennom de viktigste innstillingene trinn for trinn. Etter en start sammen med datamaskinen eller en oppdatering åpnes den aldri av seg selv. (2.9.1) |
| `steam_path` | auto | Steam-mappe |
| `steam_library` | `steamclient` | `steamclient` = Steams egen `steamclient64.dll` (anbefales); `game` = feilsøking: `steam_api64.dll` fra et spill, ellers Steams egen. Den gamle `auto` blir til `steamclient` |
| `check_updates` | på | `update_mode` = `off`: Se fortsatt etter nye versjoner og bare si fra |
| `update_mode` | `load` | Automatiske oppdateringer: `off` = Av, `load` = Bare last ned, og si fra når oppdateringen er klar (anbefales), `auto` = Installer av seg selv, spill som kjører, fortsetter (1.7.7) |
| `update_check_start` / `update_check_plan` | true / `every` | Se etter oppdateringer når programmet starter / Se etter oppdateringer mens det kjører: `every` = Igjen og igjen etter en stund (anbefales), `push` = Så snart en versjon kommer ut (push) (1.7.7, 1.8.5) |
| `update_check_every` / `update_check_unit` | 6 / `hours` | Se etter hver (1–999) / Enhet: `minutes` = minutter, `hours` = timer, `days` = dager, `weeks` = uker, `months` = måneder (30 dager) (1.7.7) |
| `update_push_rest_hours` / `update_push_spread_seconds` | 24 / 30 | Push: se for sikkerhets skyld likevel etter hver (time) / Push: vent etter meldingen en tilfeldig tid på opptil (sekunder) (1.8.5) |
| `update_install_when` / `update_quiet_minutes` | `unused` / 5 | Godt øyeblikk: `unused` = Når jeg ikke har brukt dette programmet på en stund (anbefales), `away` = Når ingen er ved PC-en (ingen mus, ikke noe tastatur), `no_games` = Når ikke noe spill kjører her, `start` = Bare rett etter at programmet ble startet, `now` = Med en gang, så snart den er lastet ned / Vent så lenge uten bruk (minutter) (1.7.7) |
| `update_hours_on` / `update_hours_from` / `update_hours_to` | false / 2 / 7 | Installer bare på bestemte tider av døgnet / Fra (time, 0 til 23) / Til (time, 0 til 23) (1.7.7) |
| `update_countdown_seconds` / `update_later_hours` / `update_tell_after` | 30 / 4 / true | Varsle så lenge før (sekunder, 0 = ikke i det hele tatt) / «Senere» betyr: spør igjen etter (timer) / Fortell meg etterpå hva som ble installert (1.7.7) |
| `qt_update_note` | `system` | Vis oppdateringsvarsler: `system` = Som et Windows-varsel, `window` = I programvinduet, `both` = Begge. Holder Windows varselet for seg selv (slått av, fokusøkt), vises det i vinduet. (2.3.5) |
| `qt_title_update` / `qt_title_log` | true / true | Oppdateringsknapp i tittellinjen / Endringslogg-knapp i tittellinjen (2.3.5) |
| `qt_title_click` | `now` | Et klikk på «Oppdater til v…»: `now` = Oppdaterer med en gang, `window` = Viser først hva som er nytt (2.3.5) |
| `qt_update_card` | true | Lite kort mens vinduet er borte for en oppdatering. Sier at en oppdatering pågår. Vises ikke hvis vinduet var skjult eller minimert. (2.3.5) |
| `update_min_age_hours` / `update_min_gap_hours` | 0 / 0 | Installer bare versjoner som har vært ute i minst (timer) / La det gå minst så lang tid mellom to automatiske oppdateringer (timer) (1.7.7) |
| `update_unfinished` | `previous` | Når den nyeste versjonen fortsatt bygges: `previous` = Ta den nyeste ferdige versjonen (anbefales), `wait` = Vent på den nyeste versjonen, `early` = Ta den så snart filen for denne PC-en er der (1.7.1) |
| `update_pending_minutes` | 15 | Mens en versjon bygges, se etter igjen hvert (minutt) (1.7.1) |
| `update_log_language` / `update_log_others` / `update_log_tests` | "" / false / false | Språk i endringsloggen ("" = Samme som programmet) / Endringslogg: vis også telefonappen / Endringslogg: vis også linjene om nye tester (1.7.1) |
| `update_back_updates` | "stay" | Automatiske oppdateringer etter en nedgradering: `stay` = Av, men si fortsatt fra om nye versjoner / `quiet` = Av, og ikke se etter nye versjoner / `keep` = La dem være som de er (kan trekke programmet opp igjen med en gang) (2.2.0) |
| `update_back_backup` / `update_back_keep` | true / 5 | Kopier innstillinger og lister før en nedgradering / Behold så mange av disse kopiene, 1–50 (2.2.0) |
| `setup_live_update` / `setup_live_wait_minutes` | true / 10 | Et installasjonsprogram du selv starter, får oppdatere programmet mens det kjører: spillene fortsetter, programmet starter på nytt av seg selv. Av: installasjonsprogrammet spør og lukker programmet først, som før. Spillene stopper da. / Vent høyst så lenge på installasjonsprogrammet (minutter), 1–60 (1.7.3) |
| `autostart` | av | start med PC-en (én påloggingsoppføring per utgave) |
| `autostart_resume` | på | fortsett etter en omstart med modusene som kjørte |
| `autostart_minimized` | på | start minimert når det starter med PC-en |
| `autostart_delay` | 60 | sekunder å vente etter pålogging før det fortsetter (0–900); venter også på Steam |
| `start_order` | `staged` | `staged` = vinduet og oversikten først, resten én etter én, `together` = alt på én gang (2.0.4) |
| `start_wait_seconds` | `3` | `staged`: sekunder å vente etter at oversikten er der (0–120) |
| `start_pause_seconds` | `2` | `staged`: sekunder mellom to deler (0–60) |
| `start_limit_seconds` | `90` | `staged`: gå videre uten oversikten etter så mange sekunder (10–600) |
| `start_pages` | `quiet` | Sidene bak oversikten: `quiet` = Bygg dem i et rolig øyeblikk etter starten (anbefales) · `needed` = Bare når jeg åpner dem (sparer minne) · `together` = Alle sammen før vinduet vises (2.5.6) |
| `start_pages_seconds` | `1` | `quiet`: Musen må hvile så lenge før neste side (sekunder) (0–30) (2.5.6) |
| `close_action` | spør | hva X-knappen på vinduet gjør: `ask`, `tray` (fortsett ved siden av klokken) eller `quit` |
| `minimize_to_tray` | av | minimerknappen skjuler også vinduet ved siden av klokken |
| `tray_always` | på | Vis alltid ikonet ved siden av klokken mens programmet kjører (1.8.7) |
| `tray_keep_shown` | på | Hold ikonet slått på i oppgavelinjeinnstillingene (2.7.0) |
| `remember_window` | på | åpne igjen på samme skjerm, sted og størrelse, maksimert/fullskjerm som sist |
| `stop_all_buttons` | `both` | Knapper i vinduet (1.9.7): `both` = Begge (anbefales) / `stop` = Bare «Stopp alt» / `quit` = Bare «Stopp alt og avslutt» / `none` = Ingen (fortsatt i menyen ved siden av klokken) |
| `stop_all_hold` | `manual` | Automatiske starter etterpå: `manual` = Hvil til jeg starter noe (anbefales) / `minutes` = Hvil en bestemt tid / `none` = Tillatt med en gang (en tidsplan kan starte igjen) |
| `stop_all_hold_minutes` | 60 | Minutter med hvile |
| `stop_all_parts` | `playtime, achievements, free, cards, tools, events, pictures, scans` | Hva «Stopp alt» stopper: `playtime` = Spilletid / `achievements` = Prestasjoner / `free` = Gratispakker / `cards` = Samlekort / `tools` = Marked, nøkler og lisensopprydding / `events` = Arrangementshjelper / `pictures` = Innlasting av butikkbilder / `scans` = Søk (katalog, gratisliste, priser, ønskeliste) |
| `stop_all_ask` | `never` | Spør før stopp: `never` = Aldri, ett klikk er nok (anbefales) / `running` = Bare mens noe kjører / `always` = Alltid |
| `stop_quit_ask` | `never` | Spør før stopp og avslutning: `never` = Aldri, ett klikk er nok (anbefales) / `running` = Bare mens noe kjører / `always` = Alltid |
| `stop_quit_wait_seconds` | 15 | Sekunder spill får til å avslutte ryddig ved avslutning |
| `stop_quit_resume` | på | Neste automatiske start fortsetter det som kjørte |
| `stop_quit_server` | på | Avslutt også en servermodus som kjører i bakgrunnen |
| `ui_window` | `qt` | Python (1.5.8 til 2.2.7): hvilket vindu som ble åpnet. Uten virkning siden 2.2.8, det finnes bare Qt-vinduet |
| `qt_design`, `qt_theme`, `qt_accent`, `qt_glow*` | `fluent`, `auto`, `#66c0f4`, `window` | Python (1.5.8): design, egne farger og lyset som løper rundt (sted, stil, farger, fart, bredde …) |
| `rgb_sync` (2.0.9) | av | Python: Synkroniser PC-belysningen med programmet. Eksperimentelt: ikke testet med ekte RGB-enheter ennå. Enten det virker hos deg eller ikke, si gjerne fra i en GitHub-sak. |
| `rgb_source` | `auto` | Forbindelse: `auto` = Automatisk: OpenRGB, ellers Windows, `openrgb` = Bare OpenRGB, `windows` = Bare Windows Dynamic Lighting |
| `rgb_host` / `rgb_port` | `127.0.0.1` / 6742 | Adressen til OpenRGB-serveren / Porten til OpenRGB-serveren |
| `rgb_effect` | `app` | Effekt: `app` = Som i vinduet, `loop`, `comet`, `pulse`, `static` |
| `rgb_colors` | `app` | Farger: `app` = Som i vinduet, `design`, `accent`, `rainbow` |
| `rgb_spread` | `device` | Hvordan lyset fordeles: `device` = Hver enhet viser en hel runde, `chain` = Ett lys løper gjennom alle enhetene, `same` = Alle lamper i samme farge |
| `rgb_when` | `always` | Når PC-en lyser: `always` = Alltid, `window` = Bare mens dette vinduet er fremst, `games` = Bare mens spill kjører |
| `rgb_brightness` | 100 | Lysstyrke (prosent), 5–100 |
| `rgb_seconds` / `rgb_fps` | 0 / 30 | Sekunder per runde (0 = som i vinduet) / Bilder per sekund (30 anbefales) |
| `rgb_reverse` / `rgb_restore` | av / på | Løp den andre veien / Sett tilbake den gamle belysningen etterpå |
| `rgb_skip` | [] | Enheter som er med: ✗ |
| `qt_smooth_scroll`, `qt_scroll_*`, `qt_row_height`, `qt_font_scale` | true, `row`, 30, 100 | Python (1.5.8): myk rulling, stopp på hele rader, rader per hakk på musehjulet, radhøyde, tekststørrelse |
| `qt_font` | `""` | Skrifter – Skrift for teksten (3.6.1) |
| `qt_font_title` | `""` | Skrifter – Skrift for overskriftene (3.6.1) |
| `qt_font_list` | `""` | Skrifter – Skrift i listene (3.6.1) |
| `qt_font_mono` | `""` | Skrifter – Skrift for kode og løpende sifre (3.6.1) |
| `font_folders` | `[]` | Skrifter – Egne mapper (3.6.1) |
| `font_web` | på | Skrifter – Vis gratis skrifter som kan lastes ned (3.6.1) |
| `font_shuffle` | `false` | Skrifter – Bytt skrift tilfeldig (3.6.6) |
| `font_shuffle_every` | `1` | Skrifter – Bytt hver (3.6.6) |
| `font_shuffle_unit` | `"days"` | Skrifter – Enhet (3.6.6) |
| `font_shuffle_from` | `"program"` | Skrifter – Blant hvilke skrifter (3.6.6) |
| `font_shuffle_parts` | `"one"` | Skrifter – Hva som byttes (3.6.6) |
| `font_shuffle_kinds` | `sans, serif, display, hand, mono, other` | Skrifter – Hvilke typer (3.6.6) |
| `font_shuffle_start` | `false` | Skrifter – Også hver gang programmet starter (3.6.6) |
| `font_shuffle_fair` | `true` | Skrifter – Ingen to ganger før alle har hatt sin tur (3.6.6) |
| `font_shuffle_tell` | `true` | Skrifter – Si kort hvilken skrift det er nå (3.6.6) |
| `font_favourites` | `[]` | Skrifter – Favoritter (3.6.6) |
| `font_sample` | `""` | Skrifter – Testteksten din (3.6.6) |
| `font_sample_size` | `22` | Skrifter – Testteksten din (px) (3.6.6) |
| `font_sample_list` | `false` | Skrifter – I listen også (3.6.6) |
| `qt_list_zoom`, `qt_ui_zoom`, `qt_nav_open` | 115, 100, true | Python (1.7.9): zoom for listene og for hele vinduet i prosent, meny med navn |
| `qt_zoom_snap` | `true` | Zoomtrinn låser seg til hele rader (anbefales) (3.0.5) |
| `qt_zoom_rows` | `1` | Rader flere eller færre per zoomtrinn (1 anbefales), 1–5 (3.0.5) |
| `review_top` | 8 | Året i tilbakeblikk: Spill på vaktlisten (3–12) (Python, 1.9.8) |
| `review_ach_runs` | på | Året i tilbakeblikk: Tell kjøringer som bare låser opp prestasjoner (Python, 1.9.8) |
| `review_names` | på | Året i tilbakeblikk: Vis navnene på spill (også i lagrede bilder) (Python, 1.9.8) |
| `review_humor` | på | Året i tilbakeblikk: Attest med glimt i øyet (Python, 1.9.8) |
| `review_animate` | på | Året i tilbakeblikk: Sider og stempel beveger seg (Python, 1.9.8) |
| `review_remind` | på | Året i tilbakeblikk: Minn om det rundt nyttår (Python, 1.9.8) |
| `review_steam` | på | Året i tilbakeblikk: Side med tallene fra Steam Replay. Spør Steam om din Replay når du åpner året i tilbakeblikk. Ingenting av det lagres. (2.6.8) |
| `review_steam_compare` | på | Året i tilbakeblikk: Vis programmets egne tall ved siden av (2.6.8) |
| `review_steam_months` | på | Året i tilbakeblikk: Timer per måned, talt av Steam (2.6.8) |
| `review_steam_top` | 5 | Året i tilbakeblikk: Mest spilte spill, talt av Steam (0–10) (2.6.8) |
| `review_steam_open` | `browser` | Året i tilbakeblikk: Åpne Steams egen side: `browser` = i nettleseren, `steam` = i Steam (2.6.8) |
| `qt_scroll_style` / `qt_row_cache` | `direct` / på | Python: Følelsen når det glir: `direct` = Starter med en gang, slutter mykt (anbefales), `soft` = Starter og slutter mykt / Hold tegnede rader klare (mykere rulling, anbefales) (1.7.2) |
| `row_numbers` | på | Python: Nummerer radene i spillistene (bare en hjelp under rulling, sorterer ingenting) (1.7.6) |
| `test_appid` | 480 | spill for testknappen |
| `account_confirm` / `account_show_login` / `account_allow_unsaved` | på / av / av | Spør før bytte / Vis innloggingsnavn / Tillat også kontoer uten husket innlogging (Steam spør da om passordet) |
| `account_after` | `none` (`same`, `last`) | Steam-kontoer – Etter byttet: `none` = Ikke start noe, `same` = Fortsett med det som kjørte før, `last` = Start det som sist kjørte på den kontoen |
| `account_parts` | `lists, free, targets, library` | Separat for hver konto: `lists` = Ferdige spill, `free` = Historikk for Gratispakker, `targets` = Innstillinger for spilletid og prestasjoner, `library` = Utelukkelser og bibliotekfiltre |
| `account_start_steam` / `account_silent` / `account_go_online` | på / på / på | Start Steam igjen etterpå / Start Steam minimert / Slå av Steams frakoblede modus for kontoen |
| `account_force_close` / `account_shutdown_seconds` / `account_login_seconds` / `account_backup_keep` | av / 60 / 120 / 10 | Avslutt Steam med makt hvis det ikke lukkes (skylagringer kan bli ufullstendige) / Sekunder det ventes til Steam er lukket / Sekunder det ventes på innloggingen / Sikkerhetskopier som beholdes (0 = alle) |
| `shots_show` | `all` | Skjermbilder: `all` = Alle bilder, `local` = Bare de som ikke er lastet opp, `uploaded` = Bare opplastede, `unlisted` = Bare de som mangler i Steams liste |
| `shots_sort` | `newest` | Skjermbilder – Rekkefølge: `newest` = Nyeste først, `oldest` = Eldste først, `largest` = Størst først, `smallest` = Minst først |
| `shots_double` / `workshop_double` | `open` / `web` | Dobbeltklikk: `open` = Åpne, `folder` = Åpne mappe, `steam` = Steams skjermbildebehandling / `web` = Workshop-side, `steam` = Åpne i Steam, `folder` = Åpne mappe |
| `shots_thumb_size` / `shots_autoscan` / `shots_all_accounts` | `160` / på / av | Bredde på forhåndsvisningen i piksler / Les når siden åpnes / Vis alle Steam-kontoene på denne PC-en |
| `shots_export_kind` / `shots_export_readable` / `shots_export_folders` | `zip` / på / på | Eksporter: `zip` = Én ZIP-fil, `folder` = En mappe / Navngi filene etter spill og dato / Én mappe per spill |
| `shots_add_date` / `shots_add_quality` / `shots_add_max_side` | `file` / `90` / `0` | Legger til bilder: `file` = Bruk datoen til filen, `now` = Bruk dagens dato / JPG-kvalitet i prosent / Lengste side i piksler (0 = så stor som Steam tillater) |
| `shots_backup_dir` / `shots_backup_keep` | "" / `20` | Mappe for sikkerhetskopier / Sikkerhetskopier som beholdes (0 = alle) |
| `workshop_show` / `workshop_titles` | `all` / på | Workshop: `all` = Alle bidrag, `outdated` = Bare med en oppdatering som venter, `problems` = Bare med et problem, `orphan` = Bare spill som ikke er installert / Spør Steam om navn og nyeste versjoner |
| `event_mode` | `remind` (`off`, `auto`) | Steam-arrangementer – Hva appen får gjøre: `off` = Ingenting, `remind` = Bare minn meg på det (endrer ingenting hos Steam), `auto` = Gå gjennom køen og ta gratis gjenstander av seg selv |
| `event_queue_type` | `new` (`soon`, `releases`) | Steam-arrangementer – Hvilken kø: `new` = Nytt for deg, `soon` = Kommer snart, `releases` = Alle nye utgivelser |
| `event_queue` / `event_queue_always` / `event_sticker` / `event_desktop` / `event_phone` | på / av / på / på / på | Steam-arrangementer – Gå gjennom oppdagelseskøen når salget gir noe for det / Også uten et salg (gir ingenting) / Ta dagens gratis klistremerke hvis salget har et / Melding på denne PC-en / Melding på telefonen |
| `event_check_hours` / `event_start_hour` / `event_queues_max` / `event_item_seconds` / `event_days_before` / `event_last_days` | 6 / 0 / 3 / 5 / 1 / 2 | Steam-arrangementer – Timer mellom to kontroller [1–48] / Ikke før denne timen på dagen (0–23) [0–23] / Høyst så mange køer per dag [1–10] / Pause per spill i sekunder [1–60] / Varsle så mange dager i forveien (0 = bare ved starten) [0–14] / Varsle så mange dager før slutten (0 = aldri) [0–14] |
| `event_notify` | `sale, open, ending, awards, nextfest` | Steam-arrangementer – Si fra om: `sale` = Starten på et stort salg, `open` = Gjenstander som fortsatt er åpne i dag, `ending` = Slutten på et salg med åpne gjenstander, `awards` = Steam-prisene, `nextfest` = Next Fest med gratis demoer, `fest` = Temafestivaler |
| `gw_on` / `gw_on_time` / `gw_upcoming` / `gw_desktop` / `gw_phone` | på / på / på / på / på | Gratisspill i andre butikker – Se etter gratisspill i andre butikker / Se etter igjen rett etter at et varslet spill begynner / Vis også varslede spill / Melding på denne PC-en / Melding på telefonen |
| `gw_stores` | `epic, gog, prime` | Gratisspill i andre butikker – Butikker: `epic` = Epic Games, `gog` = GOG, `prime` = Prime Gaming |
| `gw_tell` | `new` | Gratisspill i andre butikker – Si fra om: `new` = nye gratisspill, `ending` = tilbud som slutter snart, `next` = varslede spill |
| `gw_hours` / `gw_end_hours` | 6 / 6 | Gratisspill i andre butikker – Se etter hver (time) [1–168] / «Slutter snart» fra (timer før slutten) [1–72] |
| `gw_prime_days` | 34 | Gratisspill i andre butikker – Behold Prime-spill i listen i (dager) [7–120]. Amazon oppgir bare dagen et spill begynner, aldri slutten. Etter så mange dager forsvinner spillet fra listen; det kan fortsatt være tilgjengelig. |
| `gw_extras` / `gw_hide_done` | av / av | Gratisspill i andre butikker – Vis også gratis tillegg (DLC) / Skjul spill jeg allerede har |
| `gw_country` | – | Gratisspill i andre butikker – Butikkland. To bokstaver, avgjør valutaen (DE = euro). |
| `cal_on` / `cal_on_time` / `cal_desktop` / `cal_phone` | på / på / på / på | Lanseringskalender – Følg med på lanseringsdatoene i ønskelisten / Se etter igjen like etter den planlagte timen for en lansering / Melding på denne PC-en / Melding på telefonen |
| `cal_tell` | `soon, out, moved, dated` | Lanseringskalender – Si fra om: `soon` = Lanseringen er nær, `out` = Er ute nå, `moved` = Datoen ble flyttet, `dated` = Datoen ble kunngjort |
| `cal_days_before` / `cal_days_first` / `cal_from_hour` | 1 / 0 / 9 | Lanseringskalender – Minn meg på det så mange dager før [1–60] / Ekstra påminnelse, dager før (0 = ingen) [0–180] / Påminnelser ikke før (time) [0–23] |
| `cal_extras` / `cal_early` / `cal_rough` / `cal_undated` | på / på / på / på | Lanseringskalender – Også DLC-er, lydspor og programvare / Også lanseringer i tidlig tilgang / Også spill med bare en måned, et kvartal eller et år / Også spill helt uten dato |
| `cal_hours` / `cal_past_days` | 12 / 30 | Lanseringskalender – Se etter hver (time) [1–168] / Behold lanserte spill i listen i (dager) [0–365] |
| `cal_view` | `month` | Lanseringskalender – Kalenderen åpnes som: `month` = Måned, `list` = Liste |
| `cal_week` | `auto` | Lanseringskalender – Uken begynner på: `auto` = Som i systemet ditt, `monday` = Mandag, `sunday` = Søndag |
| `gn_on` | på | Nytt om spillene dine – Samle nyheter om spillene mine (3.2.4) |
| `gn_games` | `all` | Nytt om spillene dine – Se etter hos: `all` = alle spill i biblioteket / `played` = spill jeg har spilt / `recent` = spill fra de siste to ukene (3.2.4) |
| `gn_notify` | `star` | Nytt om spillene dine – Si fra om nytt om: `off` = ingen spill / `star` = spill med stjerne / `recent` = spill fra de siste to ukene og med stjerne / `played` = alle spill jeg har spilt / `all` = alle spill (3.2.4) |
| `gn_tell` | `patch, news` | Nytt om spillene dine – Si fra om: `patch` = Oppdateringsnotater / `news` = Nyheter / `press` = Presse (3.2.4) |
| `gn_hours_recent` | 6 | Nytt om spillene dine – Spill med stjerne og fra de siste to ukene: hver (time) [1–168] (3.2.4) |
| `gn_hours_played` | 24 | Nytt om spillene dine – Andre spill jeg har spilt: hver (time) [1–720] (3.2.4) |
| `gn_hours_rest` | 168 | Nytt om spillene dine – Alt det andre: hver (time) [6–2160] (3.2.4) |
| `gn_most_hour` | 240 | Nytt om spillene dine – Høyst så mange spørsmål til Steam per time [10–1200] (3.2.4) |
| `gn_pause` | 2 | Nytt om spillene dine – Pause mellom to spørsmål (sekunder) [1–60] (3.2.4) |
| `gn_each` | 5 | Nytt om spillene dine – Nyeste innlegg per spill [1–20] (3.2.4) |
| `gn_keep_days` | 90 | Nytt om spillene dine – Innlegg forsvinner fra listen etter (dager) [7–730] (3.2.4) |
| `gn_bundle` | 60 | Nytt om spillene dine – Samle nyheter til én melding (minutter, 0 = med en gang) [0–1440] (3.2.4) |
| `gn_press` | av | Nytt om spillene dine – Også artikler fra pressen (3.2.4) |
| `gn_guess` | på | Nytt om spillene dine – Titler som «Update 1.2» regnes som oppdateringsnotater, også uten Steams merke (3.2.4) |
| `gn_translate` | på | Nytt om spillene dine – Vis den oversatte teksten der det finnes en (3.2.4) |
| `gn_open_reads` | på | Nytt om spillene dine – Å åpne et innlegg merker det som lest (3.2.4) |
| `gn_unread` | av | Nytt om spillene dine – Begynn med bare uleste innlegg (3.2.4) |
| `gn_view` | `all` | Nytt om spillene dine – Vis først: `all` = Alt / `patch` = Oppdateringsnotater / `news` = Nyheter / `press` = Presse (3.2.4) |
| `gn_desktop` | på | Nytt om spillene dine – Melding på denne PC-en (3.2.4) |
| `gn_phone` | på | Nytt om spillene dine – Melding på telefonen (3.2.4) |
| `tripwire` / `tripwire_stall` / `tripwire_diff` | på / på / på | Snubletråd – Overvåk spilletiden (anbefales) / Si fra når Steam ikke legger til spilletid / Si fra når programmet og Steam viser ulike timer |
| `tripwire_minutes` | 120 | Snubletråd – Minutter uten ny spilletid før en alarm (30–1440, anbefalt 120) |
| `tripwire_diff_hours` | 3 | Snubletråd – Tillatt forskjell i timer (0,5–100, anbefalt 3) |
| `tripwire_check_minutes` | 10 | Snubletråd – Spør Steam hvert … minutt (5–120, anbefalt 10) |
| `tripwire_confirm` | 3 | Snubletråd – Kontroller på rad før en alarm (1–20, anbefalt 3) |
| `tripwire_repeat_hours` | 24 | Snubletråd – Minn meg på det samme problemet etter … timer (0 = aldri, anbefalt 24) |
| `tripwire_learn` / `tripwire_recovered` / `tripwire_desktop` / `tripwire_phone` | på / på / på / på | Snubletråd – Lær hvor sent Steam vanligvis melder, og vent lenger om nødvendig (anbefales) / Si også fra når alt er i orden igjen / Melding på denne PC-en / Melding på telefonen |
| `tripwire_restart` | på | Snubletråd – Avslutt og start på nytt et spill Steam ikke lenger teller (2.8.6) |
| `tripwire_catch_up` | på | Snubletråd – Ta igjen tiden som mangler hos Steam (2.8.6) |
| `tripwire_tries` | 2 | Snubletråd – Forsøk per spill før programmet gir opp (2.8.6) |
| `tripwire_done_minutes` | 30 | Snubletråd – Ferdige spill: tillatt avvik i minutter (2.8.6) |
| `tripwire_ignore` | tomt | Snubletråd – Kontroller aldri disse spillene (AppID-er med komma imellom) |
| `dice_state` | `any` | Hva spiller jeg i dag? – Hvilke spill (2.8.0): `any` = alle, `new` = aldri ordentlig spilt, `started` = startet, `forgotten` = glemte |
| `dice_players` | `any` | Hva spiller jeg i dag? – Hvem som spiller: `any` = spiller ingen rolle, `solo` = alene, `coop` = sammen (samarbeid), `couch` = på én sofa, `multi` = flerspiller |
| `dice_installed` / `dice_genres` | `any` / `[]` | Hva spiller jeg i dag? – Installert: `any`, `yes`, `no` / Sjanger |
| `dice_time` / `dice_time_from` / `dice_reviews` | 0 / 0 / 0 | Hva spiller jeg i dag? – Gjennomspilt på høyst … timer [0–500] / Gjennomspilt på minst … timer [0–500] / Minst … % positive anmeldelser [0–100]; 0 = spiller ingen rolle |
| `dice_count` | 1 | Hva spiller jeg i dag? – Spill per kast [1–6] |
| `dice_weight` | `equal` | Hva spiller jeg i dag? – Kommer oftere opp: `equal` = alle likt, `new` = knapt spilt, `reviews` = godt vurdert, `short` = raskt gjennomspilt, `forgotten` = lenge urørt |
| `dice_new_hours` / `dice_rest_days` / `dice_repeat` | 1 / 180 / 20 | Hva spiller jeg i dag? – «Aldri ordentlig spilt» opptil … timer [0–100] / «Glemt» etter … dager uten spilling [1–3650] / Ikke gjenta de siste … forslagene [0–500] |
| `dice_real` / `dice_free` / `dice_family` | på / på / på | Hva spiller jeg i dag? – Tell bare ekte spilling: trekk fra tiden denne appen har idlet / Gratisspill også / Spill fra Steam-familien også |
| `dice_apps` / `dice_tools` / `dice_demos` / `dice_other` / `dice_unknown` / `dice_animate` | av / av / av / av / av / på | Hva spiller jeg i dag? – Programmer også / Verktøy også / Demoer også / Lydspor og annet ekstra også / Også spill som mangler detaljer / La terningen rulle |
| `chase_pace` / `chase_pace_hours` | `nonstop` / 12 | Innhentingskalkulator – Mine timer per dag (3.0.8): `nonstop` = døgnet rundt, `weeks` = som de siste to ukene, `own` = eget tall [1–24] |
| `chase_lead` | 1 | Innhentingskalkulator – Så mange timer foran teller som forbi |
| `chase_still` / `chase_same` / `chase_nonstop` | på / på / på | Innhentingskalkulator – Vis disse tilfellene: Hvis de slutter / Hvis de fortsetter som før / Hvis de kjører det døgnet rundt |
| `chase_sort` | `hours` | Innhentingskalkulator – Rekkefølge: `hours` = flest timer først, `soon` = raskest forbi først |
| `chase_refresh_hours` | 12 | Innhentingskalkulator – Les offentlige profiler på nytt etter … timer (0 = bare med knappen) |
| `chase_game` / `chase_rivals` | 0 / `{}` | Innhentingskalkulator – Finn et spill (AppID) / Spiller |
| `dice_conds` / `dice_match` | `[]` / `all` | Hva spiller jeg i dag? – Egne betingelser / Et spill passer hvis det oppfyller: `all` = alle betingelser, `any` = minst én betingelse |
| `dice_never` / `dice_last` | `[]` / `[]` | Hva spiller jeg i dag? – Aldri foreslått (AppID-er) / Ikke gjenta de siste … forslagene (AppID-er) |
| `awake_on` | på | PC-ens hvile – Hold PC-en våken mens noe kjører (2.7.9) |
| `awake_parts` | `playtime, achievements, free, cards` | PC-ens hvile – Hold våken for: `playtime` = Spilletid, `achievements` = Prestasjoner, `free` = Gratispakker, `cards` = Kortinnsamling |
| `awake_display` / `awake_paused` / `awake_standby` / `awake_battery` | av / på / av / av | PC-ens hvile – La også skjermen være på / Også mens noe bare venter (eget spill, tidsplan, internett, Steam) / Også mens det bare venter på nye spill / Også på batteri |
| `awake_battery_min` | 30 | PC-ens hvile – På batteri bare ned til (prosent) [5–100] |
| `inv_on` | av | Usynlig for venner – Skjul meg for venner mens spill idles (3.2.9) |
| `inv_status` | `invisible` | Usynlig for venner – Status under idling: `invisible` = Usynlig, chatten virker fortsatt (anbefales) / `offline` = Frakoblet, uten chat (3.2.9) |
| `inv_after` | `before` | Usynlig for venner – Status etterpå: `before` = Som før (anbefales) / `online` = På nettet / `away` = Borte / `busy` = Opptatt / `nothing` = Forbli skjult (3.2.9) |
| `inv_parts` | `playtime, achievements, cards` | Usynlig for venner – Skjul meg under: `playtime` = Spilletid / `achievements` = Prestasjoner / `cards` = Kortinnsamling (3.2.9) |
| `inv_paused` | på | Usynlig for venner – Forbli skjult mens spillene er på pause (3.2.9) |
| `inv_own` | av | Usynlig for venner – Vis meg mens jeg spiller et spill selv (3.2.9) |
| `inv_delay` | 60 | Usynlig for venner – Kom tilbake etter det siste spillet (sekunder) [0–3600] (3.2.9) |
| `inv_respect` | på | Usynlig for venner – La statusen min være hvis jeg har endret den i mellomtiden (3.2.9) |
| `inv_strict` | av | Usynlig for venner – Start spill først når jeg er skjult (3.2.9) |
| `inv_window` | av | Usynlig for venner – Bare på bestemte tider (3.2.9) |
| `inv_from` | 8 | Usynlig for venner – Fra (time) [0–23] (3.2.9) |
| `inv_to` | 18 | Usynlig for venner – Til (time) [0–23] (3.2.9) |
| `inv_tell` | `trouble` | Usynlig for venner – Melding på PC og telefon: `trouble` = Bare hvis noe går galt / `all` = Hver gang / `none` = Aldri (3.2.9) |
| `after_action` | `none` | PC-ens hvile – Når alt er ferdig: `none` = Forbli på, `sleep` = Gå i hvilemodus, `hibernate` = Gå i dvale, `shutdown` = Slå seg av |
| `after_parts` | `playtime, achievements, free, cards` | PC-ens hvile – Disse må være ferdige |
| `after_idle_minutes` / `after_countdown` / `after_snooze` | 10 / 120 / 30 | PC-ens hvile – Ingen ved mus og tastatur på (minutter, 0 = ikke se etter) [0–240] / Nedtelling for å avbryte (sekunder) [30–3600] / «Senere» venter (minutter) [5–480] |
| `after_schedule` / `after_respect` / `after_repeat` | av / på / av | PC-ens hvile – Slutten på timene i en tidsplan regnes som ferdig / Vent mens et annet program holder PC-en våken (film, nedlasting) / Hver gang (ellers bare én gang, deretter forblir den på igjen) |
| `after_window` / `after_from` / `after_to` | av / 22 / 7 | PC-ens hvile – Bare på bestemte tider / Fra (time) / Til (time) |
| `after_desktop` / `after_phone` | på / på | PC-ens hvile – Melding på denne PC-en / Melding på telefonen |
| `cost_on` | på | Strømkostnader – Vis strømkostnadene (3.0.9) |
| `cost_watts` | 60 | Strømkostnader – PC-ens strømforbruk under idling (watt) [1–3000] (3.0.9) |
| `cost_price` / `cost_currency` | 0.373 / `EUR` | Strømkostnader – Pris per kWh [0–10000] / Valuta (3.0.9) |
| `cost_anyway` | `never` | Strømkostnader – Ville PC-en vært på uansett?: `never` = Nei, den kjører bare for idlingen, `hours` = Ja, på bestemte tider, `always` = Ja, alltid (3.0.9) |
| `cost_from` / `cost_to` | 8 / 23 | Strømkostnader – Uansett på fra (time) / Uansett på til (time) (3.0.9) |
| `cost_days` | `0, 1, 2, 3, 4, 5, 6` | Strømkostnader – På disse dagene: `0` = man, `1` = tirs, `2` = ons, `3` = tors, `4` = fre, `5` = lør, `6` = søn (3.0.9) |
| `cost_extra_watts` | 5 | Strømkostnader – Ekstra forbruk ved idling mens PC-en uansett er på (watt) [0–1000] (3.0.9) |
| `cost_parts` | `playtime, achievements` | Strømkostnader – Hva som teller: `playtime` = Spilletid, `achievements` = Prestasjoner (3.0.9) |
| `cost_main` | `month` | Strømkostnader – Stort tall: `today` = I dag, `week` = Siste 7 dager, `month` = Denne måneden, `year` = I år, `all` = Alt som er notert (3.0.9) |
| `cost_night` | av | Strømkostnader – En annen pris på bestemte tider (nattpris) (3.0.9) |
| `cost_night_price` / `cost_night_from` / `cost_night_to` | 0.3 / 22 / 6 | Strømkostnader – Den andre prisen per kWh [0–10000] / Den andre prisen fra (time) / Den andre prisen til (time) (3.0.9) |
| `net_watch` | på | Internettbrudd – Merk når internett er borte (anbefales) (2.5.1) |
| `net_check_minutes` | 1 | Internettbrudd – Kontroller hvert … minutt om internett er der (1–60, anbefalt 1) (2.5.1) |
| `net_compare` | på | Internettbrudd – Sammenlign med Steam etterpå (anbefales) (2.5.1) |
| `net_compare_minutes` | 120 | Internettbrudd – Gi Steam så mange minutter til å melde fra (30–720, anbefalt 120) (2.5.1) |
| `net_catch_up` | på | Internettbrudd – Ta igjen manglende spilletid og prestasjoner (anbefales) (2.5.1) |
| `net_min_minutes` | 2 | Internettbrudd – Meld bare brudd fra og med så mange minutter (0–120, anbefalt 2) (2.5.1) |
| `net_note_back` | på | Internettbrudd – Si fra når internett er tilbake (anbefales) (2.5.1) |
| `net_note_result` | på | Internettbrudd – Si fra hva sammenligningen fant (anbefales) (2.5.1) |
| `net_board` | på | Internettbrudd – Vis resultatet én gang som en tavle i telefonappen (anbefales) (2.5.1) |
| `net_desktop` | på | Internettbrudd – Melding på denne PC-en (2.5.1) |
| `net_phone` | på | Internettbrudd – Melding på telefonen (2.5.1) |
| `net_keep` | på | Internettbrudd – Ta vare på historikken over internettbrudd. Hvert brudd skrives inn i hurtigbufferdatabasen på denne PC-en med start, slutt og varighet, og med det sammenligningen med Steam fant. PC og telefon viser det under «Internett og IP-adresser». (2.8.5) |
| `net_keep_days` | 365 | Internettbrudd – Behold brudd i (dager). 0 = for alltid. Høyst de nyeste 5000 bruddene beholdes. (2.8.5) |
| `net_keep_short` | på | Internettbrudd – Noter også korte brudd uten melding (2.8.5) |
| `net_public_ip` | på | Internettbrudd – Slå opp adressen på internett. Spør Cloudflare hvilken adresse denne PC-en kommer fra, og bare mens noen ser på oversikten på PC-en eller telefonen. Ingenting annet sendes. (2.8.5) |

## Bibliotek
| Nøkkel | Standard | Betydning |
|---|---|---|
| `include_games` / `include_free` / `include_apps` / `include_tools` / `include_extra` | på | hva som regnes som bibliotek |
| `include_demos` | av | Demoer. Av: Ingen demo får spilletid, uansett hvordan den ville blitt startet. Det er Steam selv som sier hva som er en demo, ikke navnet. (4.0.6) |
| `include_unclear` | av | Titler Steam ikke plasserer. Steam sier ikke om dette er demoer. Så lenge dette er av, får de ingen spilletid. (4.0.6) |
| `extra_appids` | tomt | AppID-er lagt til for hånd |
| `excluded` | spill med antijuks | aldri startet |
| `hidden_games` | `[]` | Skjulte spill (AppID-er) (3.2.2) |
| `hide_places` | `library, tools, files, phone` | Skjul i: `library` = Spilletid og prestasjoner, `tools` = Statistikk, rapporter og verktøy, `files` = Spillagringer, skjermbilder og Workshop, `phone` = Telefonapper, tale og KI (3.2.2) |
| `hide_running` | av | Vis et skjult spill mens det kjører (3.2.2) |
| `hide_alone` | av | Ikke idle skjulte spill eller lås opp prestasjonene deres (3.2.2) |
| `hide_sums` | på | Tell skjulte spill med i summer og fremdrift (3.2.2) |
| `hide_note` | på | Vis under listen hvor mange spill som er skjult (3.2.2) |
| `auto_refresh_minutes` | 3 | last inn biblioteket på nytt under kjøringen, 0 = av |
| `watch_for_new_games` | på | beredskap i stedet for å avslutte |
| `pic_library` / `pic_steam_lookup` / `pic_sgdb` | på / på / på | Spillbilder – Vis bilder i biblioteklisten / Slå opp bildet til nyere spill hos Steam / Fyll hullene fra SteamGridDB (1.6.8) |
| `sgdb_key` | tomt | SteamGridDB-nøkkel. Gratis: logg inn der med Steam og kopier nøkkelen fra API-siden. Den lagres kryptert. |
| `pic_sgdb_style` | `any` | Stil på SteamGridDB-bildene: `any` = Best vurdert, uansett stil, `alternate` = Annen grafikk, `blurred` = Uskarp bakgrunn, `white_logo` = Hvit logo, `material` = Flatt og enkelt, `no_logo` = Uten logo |
| `pic_sgdb_humor` / `pic_sgdb_nsfw` | av / av | Tillat spøkebilder / Tillat bilder merket for voksne |
| `pic_retry_days` | 14 | Let igjen etter manglende bilder etter (dager), 1–365 |
| `qt_pic_preload` / `qt_pic_prefetch` / `qt_pic_memory_mb` | på / på / 256 | Python: Les alle lagrede bilder inn i minnet etter starten (anbefales) / Hent i stillhet manglende bilder for hele biblioteket fra Steam (anbefales) / Minne for bilder (MB, 256 anbefales), 8–8192 (1.7.2, 1.7.4) |
| `pic_store_lists` | på | Vis bilder også i butikksøket og Gratispakker (1.7.4) |
| `spic_on` / `spic_paused` | av / av | Bilder fra hele Steam-butikken / Satt på pause av deg (1.7.4) |
| `spic_scope` | `store` | Hvilke bilder: `store` = Hele butikken (bibliotek og ønskeliste først), `library` = Bare biblioteket mitt, `wishlist` = Bare ønskelisten min (1.7.4) |
| `spic_size` | `normal` | Bildestørrelse: `small` = Liten, 231 x 87 (omtrent 12 KB hver), `normal` = Vanlig, 460 x 215 (omtrent 42 KB hver, anbefales), `large` = Stor, 920 x 430 (omtrent 95 KB hver) (1.7.4) |
| `spic_games` / `spic_dlc` / `spic_demos` / `spic_software` / `spic_other` / `spic_soon` | på / på / på / på / på / på | Bilder av spill / Bilder av DLC-er / Bilder av demoer / Bilder av programvare / Alt annet (lydspor, videoer, modder, maskinvare) / Også det som ikke er lansert ennå (1.7.4) |
| `spic_min_reviews` | 0 | Bare spill med minst så mange anmeldelser (0 = alle) (1.7.4) |
| `spic_folder` | "" | Hvor disse bildene ligger (1.7.4) |
| `spic_cap_gb` / `spic_min_free_gb` | 0 / 5 | Plass til disse bildene, høyst (GB, 0 = ingen grense) / La alltid så mye være ledig på disken (GB) (1.7.4) |
| `spic_parallel` / `spic_per_second` / `spic_mbit` | 6 / 20 / 0 | Bilder samtidig (6 anbefales) / Bilder per sekund, høyst (20 anbefales, skåner Steams servere) / Hastighetsgrense (Mbit/s, 0 = ingen) (1.7.4) |
| `spic_when` | `always` | Når det lastes inn: `always` = Alltid, i bakgrunnen (anbefales), `idle` = Bare når programmet ikke gjør noe annet, `window` = Bare på bestemte tider (1.7.4) |
| `spic_from_hour` / `spic_to_hour` | 22 / 7 | Fra (time, 0–23) / Til (time, 0–23) (1.7.4) |
| `spic_pause_playing` / `spic_refresh_days` | på / 90 | Pause mens jeg spiller (anbefales) / Se etter endrede bilder etter (dager, 0 = aldri) (1.7.4) |
| `family_enabled` / `include_family` / `family_show_all` / `family_owner_column` / `family_playtime` | på / på / på / på / på | Steam-familie (lånte spill) (1.6.9) – Les Steam-familien / Familie (lånt) / Vis også spill jeg kan låne, men aldri har spilt / Vis kolonnen «Eier» i biblioteket / Les hvem som spilte hvilket spill og når |
| `family_idle` / `family_achievements` | av / av | Idle lånte spill (spilletid) / Lås opp prestasjoner i lånte spill |
| `family_quiet_days` | 14 | La et spill være i fred hvis andre har spilt det de siste … dagene (0 = av) [0–365] |
| `family_min_copies` | 1 | Bare spill familien eier minst … ganger [1–6] |
| `family_max_parallel` | 0 | Lånte spill samtidig (0 = ingen ekstra grense) [0–32] |
| `family_guard_own_days` | 0 | La også mine egne delte spill være i fred hvis andre har spilt dem de siste … dagene (0 = av) [0–365] |
| `family_skip_members` | tomt | Aldri idle spill fra disse personene (Navn eller SteamID64, skilt med komma) |
| `family_refresh_hours` | 24 | Spør Steam på nytt etter … timer [1–720] |

## Spilletid
| Nøkkel | Standard | Betydning |
|---|---|---|
| `skip_above_hours` | 100 | spilletidsmål, 0 = ikke noe mål |
| `hours_per_game` | 12 | øvre grense per kjøring, 0 = ingen |
| `max_parallel` | 30 | spill samtidig (1–32) |
| `slot_share` | av | Bruk ledige prestasjonsplasser til spilletid |
| `slot_share_total` | 32 | Plasser for begge modusene til sammen (1–32) |
| `slot_share_pick` | `most_left` | Hvilket spill som gjør plass: `most_left` = Lengst fra målet sitt / `least_left` = Nærmest målet sitt / `newest` = Startet sist / `longest_run` = Har kjørt lengst |
| `slot_share_same_game` | på | Idles spillet som venter, allerede selv, bruker det sin egen plass |
| `playlist_active` | `""` | Hva som kjører (2.0.8): `""` = Hele biblioteket / `@paid` = Bare betalte spill / `@free` = Bare gratisspill / `@free_first` = Gratisspill først, deretter betalte spill / `@paid_first` = Betalte spill først, deretter gratisspill / `@touch` = Spill hvert spill i noen minutter (3.0.3) / `id` = Spillelister |
| `playlists` | `[]` | Spillelister: `name`, `games` (≤ 32), `goal` = `endless` (til du stopper det) / `total` (til hvert spill har X t) / `each` (X t per spill, så stopp) / `app` (mål fra innstillingene), `hours`, `parallel` (Spill samtidig (0 = automatisk)), `order` = `list` (som i denne listen) / `app` (som valgt over biblioteket), `excluded` (Kjør også spill fra utelukkelseslisten) |
| `playlist_paid` | `goal: app` | Bare betalte spill: `goal`, `hours`, `parallel`, `unsold` (Også spill Steam ikke lenger selger (ukjent pris)) |
| `playlist_split` | `goal: app` | Gratisspill først, deretter betalte spill / Betalte spill først, deretter gratisspill / Bare gratisspill: `goal`, `hours`, `parallel`, `fill` (La den nederste tabellen bruke plasser den øverste lar stå tomme), `unknown` (Spill uten pris), `family` (Spill lånt fra familien) = `free` / `paid` / `skip` (3.0.3) |
| `touch_minutes` | `5` | Spill hvert spill i noen minutter: Minutter per spill, 1–600 (3.0.3) |
| `touch_games` | `all` | Hvilke spill: `all` = Alle spill sammen / `free_first` / `paid_first` / `free` / `paid` (3.0.3) |
| `touch_extra_minutes` | `1` | Ekstra minutter, 0–30. Steam teller hele minutter og litt sent. Med en liten reserve nås målet sikkert. (3.0.3) |
| `touch_parallel` | `0` | Spill hvert spill i noen minutter: Spill samtidig (0 = automatisk), 0–32 (3.0.3) |
| `run_save_restart` | `all` | Når du lagrer mens spill kjører: `all` = Stopp alle spill, og start dem igjen / `needed` = Start bare spill på nytt som får endret tid. For innstillingene med en Lagre-knapp. Tiden spillene kjørte, teller uansett. (3.1.6) |
| `plan_active` | `""` | Hvilken plan som kjører: `id` (3.1.7) |
| `plans` | `[]` | En plan består av blokker som kjører etter hverandre. Hver blokk sier hvilke spill, hvor lenge og i hvilken rekkefølge. `name`, `blocks`: `games` = `all` / `paid` / `free` / `list:id`; `goal` = `hours` / `random` / `each` / `price` / `combo` / `beat` / `touch` / `list` / `endless`; `hours`, `cap`, `low`, `high`, `share`, `minutes`, `parallel`, `order`, `wait`, `remember` (3.1.7) |
| `list_start_tab` | `all` | Første liste i en visning: `all` = Alle / `open` = Åpne / `done` = Ferdige / `skipped` = Hoppet over (3.0.3) |
| `list_start_when` | `switch` | Når den velges: `switch` = Hver gang du bytter til en visning / `start` = Bare når programmet starter, deretter husker hver visning listen sin (3.0.3) |
| `list_start_playtime` | `""` | Første liste i en visning – Spilletid: `""` = Som for alle visninger (3.0.3) |
| `list_start_achievements` | `""` | Første liste i en visning – Prestasjoner: `""` = Som for alle visninger / `checked` = Kontrollert (3.0.3) |
| `list_start_free` | `""` | Første liste i en visning – Gratispakker: `""` = Som for alle visninger (3.0.3) |
| `slot_share_resume` | `first` | Spill på pause fortsetter: `first` = først, før alle andre / `queue` = i vanlig rekkefølge |
| `slot_share_batch` | 1 | Gjør plass når så mange spill venter |
| `slot_share_wait_minutes` | 60 | … eller etter så mange minutters venting (0 = aldri) |
| `slot_share_keep_minutes` | 5 | Ikke sett spill på pause som blir ferdige innen (minutter) |
| `slot_share_min_run_minutes` | 0 | La hvert spill kjøre i minst (minutter) |
| `slot_share_return_seconds` | 30 | Gi plassen tilbake etter (sekunder) |
| `slot_share_slow_minutes` | 30 | Opplåsing regnes som langsom fra (minutter per spill) |
| `slot_share_slow_max` | 0 | Langsomme opplåsinger samtidig (0 = ingen ekstra grense) |
| `playtime_order` | `least_left` | rekkefølge |
| `target_mode` | `hours` | `hours`, `price`, `combo`, `beat` |
| `price_source` / `price_goal` / `price_max_hours` / `price_country` / `itad_key` | `regular` / 0.00 / 0 / `DE` / tomt | mål for pris per time |
| `paid_on` | av | Betalte priser – Les kjøpshistorikken av seg selv (3.3.0) |
| `paid_days` | 1 | Betalte priser – Les på nytt etter dager [1–30] (3.3.0) |
| `paid_else` | `regular` | Betalte priser – Spill uten et kjent kjøp: `regular` = Bruk den vanlige Steam-prisen / `current` = Bruk dagens Steam-pris / `none` = Utelat dem (3.3.0) |
| `paid_split` | `price` | Betalte priser – Flere spill i ett kjøp: `price` = Del etter vanlige priser / `even` = Del likt (3.3.0) |
| `paid_dlc` | av | Betalte priser – Legg DLC-er og lydspor til prisen på spillet deres (3.3.0) |
| `paid_gifts` | på | Betalte priser – Regn gaver til andre som brukt (3.3.0) |
| `paid_ingame` | på | Betalte priser – Regn kjøp inne i spill som brukt (3.3.0) |
| `paid_guard` | på | Betalte priser – Refusjonsvernet regner fra den virkelige kjøpsdagen (3.3.0) |
| `paid_tell` | `deadline, cheaper` | Betalte priser – Si fra om: `deadline` = Refusjonsfristen går snart ut / `cheaper` = Et spill jeg fortsatt kan returnere, ble billigere (3.3.0) |
| `paid_tell_days` | 2 | Betalte priser – Si fra så mange dager før fristen [1–13] (3.3.0) |
| `paid_cheaper` | 20 | Betalte priser – Si fra når det er så mange prosent billigere [1–90] (3.3.0) |
| `paid_desktop` | på | Betalte priser – Melding på denne PC-en (3.3.0) |
| `paid_phone` | på | Betalte priser – Melding på telefonen (3.3.0) |
| `beat_kind` / `beat_next_best` / `beat_factor` / `beat_extra_hours` / `beat_min_hours` / `beat_max_hours` / `beat_min_reports` / `beat_missing` | `main` / `true` / 100 / 0 / 0 / 0 / 1 / `skip` | gjennomspillingstid som mål (1.6.4) |
| `igdb_client_id` / `igdb_client_secret` / `beat_column` / `beat_cache_days` | – / – / `true` / 30 | IGDB-tilgang, kolonne i biblioteket, dager til IGDB spørres igjen (1.6.4) |
| `refund_guard` / `refund_guard_days` / `refund_guard_hours` | på / 14 / 2.0 | refusjonsvern |
| `licence_check` / `licence_retry_days` | på / 7 | Utelat spill uten lisens / Spør Steam igjen etter (dager) [1–365] (1.7.5) |
| `dlc_check` | på | Utelat prestasjoner fra DLC-er som ikke er på kontoen (2.4.5) |
| `dlc_archived` | på | Utelat også arkiverte prestasjoner (2.4.5) |
| `dlc_button` | på | Vis «DLC-er som mangler» over listen (2.4.5) |
| `dlc_prices` | på | Slå opp hva DLC-ene som mangler, koster (2.4.5) |
| `dlc_retry_days` | 7 | Kontroller slike spill på nytt etter (dager) (2.4.5) |
| `dlc_click_minutes` | 10 | Kontroller på nytt etter at en DLC ble åpnet i Steam (minutter) (2.4.5) |
| `dlc_price_hours` | 24 | Behold priser på DLC-er som mangler, i (timer) (2.4.5) |
| `achs_on` | på | Siden «Sett» i prestasjonsvinduet (2.5.9) |
| `achs_run` | på | Den automatiske kjøringen holder seg til målene (2.5.9) |
| `achs_goal` | 100 | Mål per sett (%) (2.5.9) |
| `achs_goal_dlc` | 100 | Mål per DLC-sett (%) (2.5.9) |
| `achs_pick` | vanlig | Hvilke som kommer først under 100 %: `common` = Vanligste først (anbefales), `rare` = Sjeldneste først, `order` = I spillets rekkefølge, `random` = Tilfeldig (2.5.9) |
| `achs_sort` | steam | Rekkefølge på settene: `steam` = Som på Steam, `name` = Etter navn, `least` = Minst fremdrift først, `most` = Mest fremdrift først, `size` = Største sett først (2.5.9) |
| `achs_show` | alle | Sett som vises først: `all` = Alle sett, `open` = Gjenstår, `done` = Ved målet, `closed` = Utenfor rekkevidde (2.5.9) |
| `achs_single` | på | Også for spill med bare ett sett (2.5.9) |
| `achs_column` | på | Kolonnen «Sett» i listen over prestasjoner (2.5.9) |
| `achs_english` | av | Navn på settene på engelsk (2.5.9) |
| `pause_when_playing` / `pause_ignore` | på / tomt | pause mens du spiller |
| `limit_watch` | på | Si fra når jeg starter et spill selv og alle Steam-plassene er opptatt (1.9.9) |
| `limit_watch_action` | `room` | Hva som skjer da: `tell` = Bare si fra til meg / `room` = Si fra, og et idlet spill gjør plass |
| `limit_watch_pick` | `most_left` | Hvilket spill som gjør plass: `most_left` = Lengst fra målet sitt / `least_left` = Nærmest målet sitt / `newest` = Startet sist / `longest_run` = Har kjørt lengst |
| `limit_watch_total` | 32 | Regnes som fullt over så mange spill (1–32) |
| `limit_watch_seconds` | 5 | Se etter hvert (sekund) |
| `limit_watch_after_seconds` | 0 | Først når spillet mitt har kjørt i (sekunder) |
| `limit_watch_repeat_minutes` | 0 | Minn meg på det hvert (minutt, 0 = én gang per spill) |
| `limit_watch_desktop` | på | Varsel på denne PC-en |
| `limit_watch_phone` | på | Melding i telefonappen |
| `limit_watch_room_default` | på | Engangsbyttet til `room` (2.1.7) er gjort |
| `other_device_enabled` / `other_device_action` / `other_device_modes` | på / `pause` (`notify`) / `playtime, achievements, cards` | Spilling på en annen enhet |
| `other_device_check_seconds` / `other_device_resume_minutes` / `other_device_error_minutes` | 60 / 2 / 15 | Sekunder mellom to kontroller / Minutter å vente etter at spillet er slutt / Fortsett etter så mange minutter uten svar (0 = fortsett å vente) |
| `other_device_devices` / `other_device_profile` / `other_device_nonsteam` / `other_device_skip_devices` | på / på / av / tomt | Spør de innloggede Steam-enhetene mine (Steam-innlogging) / Spør Steam-profilen (Web API-nøkkel) / Tell også spill utenfor Steam (bare enhetslisten) / Enheter som ikke teller |
| `rank_card` | på | Vis ranglistejegeren på statistikksiden (1.9.5) |
| `rank_cards_first` | på | Vis tallkortene over ranglistejegeren (3.0.1) |
| `rank_view` | `all` | Nedtelling og mål for: `all` = Alt / `paid` = Bare betalte spill / `known` = Steam teller (2.4.9) |
| `rank_table` | på | Vis tabellen «alt / bare betalte spill» (2.4.9) |
| `rank_goal_mode` | `list` | Mål: `list` = fra en liste / `step` = hver så mange timer |
| `rank_goals` | `10000; 20000; 50000; 100000; 250000; 500000; 1000000` | Liste over mål. Med semikolon imellom, 50k går fint. Et navn gjør det til en rival: Venn = 40k. Rivaler teller i begge måtene. |
| `rank_step_hours` | 2000 | Et mål hver … time |
| `rank_step_rows` | 5 | Hvor mange av dem som vises |
| `rank_far_goal` | 100000 | Et annet mål ved siden av, i timer (0–100000000). Et fjernt mål med egen nedtelling, ved siden av det for neste trinn. 0 slår det av; når det er nådd, forsvinner det. |
| `rank_stripes` | `rows` | Skyggelegg listen over plasser og mål: `rows` = annenhver rad / `columns` = annenhver kolonne / `both` = rader og kolonner / `off` = ikke i det hele tatt (3.0.1) |
| `rank_clock` | `seconds` | Nedtelling: `seconds` = på sekundet / `minutes` = på minuttet / `days` = i dager |
| `rank_titles` | på | Vis rangtittelen min |
| `rank_decimals` | 3 | Desimaler i den totale spilletiden (0–20). For det store tallet på statistikksiden og i telefonappen; små kort forblir korte. Steam selv teller bare minutter, programmet teller alt finere direkte. Klokken dets slutter på nanosekunder: ps, fs og as under det er bare til pynt. |
| `rank_split` | på | Fra og med 4 desimaler, delt i timer, minutter, sekunder, millisekunder og så videre |
| `rank_live_rate` | 10 | Oppdateringer per sekund når den er delt opp (1–30) |
| `rank_days` | `total` | Regn den totale spilletiden om til dager under den: `total` = Dager med en desimal (730,4 dager) / `split` = Dager, timer, minutter og sekunder / `off` = Av |
| `rank_pace` | `auto` | Tempo: `auto` = automatisk / `measured` = målt av programmet / `two_weeks` = Steams siste to uker / `plan` = beste tilfelle (alle plasser døgnet rundt) |
| `rank_window_days` | 7 | Mål over de siste … dagene |
| `rank_min_hours` | 12 | Stol på målingen etter … timer |
| `rank_history_days` | 0 | Behold den målte historikken i … dager. 0 = for alltid. Historikken er ett tall i timen, senere ett om dagen. |
| `rank_count_free` | på | Tell gratisspill |
| `rank_count_apps` | på | Tell programmer |
| `rank_count_tools` | på | Tell verktøy (4.0.6) |
| `rank_count_family` | av | Tell lånte familiespill |
| `rank_paid_unsold` | av | Regn spill som ikke lenger selges, som betalte (2.4.9) |
| `rank_ladder` | av | Spør Steam Ladder om plassen min. Sender Steam-ID-en din og nøkkelen din til steamladder.com, ingenting annet. Alt ovenfor virker uten det. (2.1.2) |
| `ladder_key` | `""` | Steam Ladder-nøkkel. Kommer fra kontoen din på steamladder.com. Den lagres kryptert. |
| `rank_ladder_area` | `country` | Vis rivaler fra: `country` = landet mitt / `region` = regionen min (3.0.0) / `world` = hele verden |
| `rank_ladder_minutes` | 10 | Last inn tallene fra Steam Ladder på nytt hvert … minutt. 0 = bare med knappen. (3.0.0) |
| `rank_ladder_rows` | 5 | Hvor mange rivaler som vises |
| `rank_ladder_patron` | av | Jeg støtter Steam Ladder på Patreon. Steam Ladder oppdaterer da profilen din av seg selv hver time. Appen setter det ikke lenger i gang, den laster bare inn tallene. (4.0.7) |
| `rank_ladder_refresh` | på | La Steam Ladder lese profilen min på nytt før det spørres. Uten dette kan plassen din bygge på gamle timer. Høyst hver 4. time. (2.9.2) |
| `rank_ladder_refresh_hours` | 4 | La timene mine leses på nytt hver … time. Til faste tider, regnet fra midnatt. 4 = kl. 0, 4, 8, 12, 16 og 20. Sier Steam Ladder nei, prøver programmet igjen hvert minutt. (3.0.0) |
| `rank_places` | på | Vis de neste plassene, også langt under topp 100 (2.9.2) |
| `rank_place_rows` | 5 | Hvor mange neste plasser som vises (2.9.2) |
| `rank_place_step` | 0 | Trinn mellom plassene. 1 = hver eneste plass. 0 = automatisk: runde tall som passer til plassen din. (2.9.2) |
| `rank_place_since` | `day` | Sammenlign plassen min med: `day` = dagen før, `week` = for en uke siden, `month` = for en måned siden, `start` = det aller første blikket (2.9.2) |
| `party_on` | på | Feir når den totale spilletiden når et mål (3.0.7) |
| `party_goals` | `20000` | Mål å feire. Skill dem med ; og gi dem et navn om du vil: 20k; Halvveis = 50000 (3.0.7) |
| `party_source` | `own` | Feire: `own` = bare disse målene / `countdown` = målene i nedtellingen / `both` = begge (3.0.7) |
| `party_view` | `all` | Summen som gjelder: `all` = Alt / `paid` = Bare betalte spill / `known` = Steam teller (3.0.7) |
| `party_late_days` | 7 | Ta igjen en fest opptil … dager senere. For mål som ble nådd før programmet kunne feire dem. 0 = aldri. (3.0.7) |
| `party_show` | `note` | På PC-en: `note` = et lite hint med en knapp / `open` = bildet med en gang, hvis vinduet er fremst / `off` = ingenting, bare en linje i statistikken (3.0.7) |
| `party_animate` | på | La litt konfetti falle (3.0.7) |
| `party_wait_play` | på | Vent mens jeg spiller (3.0.7) |
| `party_quiet` | på | Vent i stilletiden (3.0.7) |
| `party_quiet_from` | 22 | Stille fra (time) (3.0.7) |
| `party_quiet_to` | 8 | Stille til (time) (3.0.7) |
| `party_phone` | på | Si også fra til telefonappen (3.0.7) |
| `party_humor` | på | Én tørr setning under tallet (3.0.7) |
| `party_pic_form` | `wide` | Format: `wide` = bredt (1920 × 1080) / `square` = kvadratisk (1080 × 1080) / `story` = stående (1080 × 1920) (3.0.7) |
| `party_pic_look` | `auto` | Farger: `auto` = som vinduet / `dark` = mørkt / `light` = lyst (3.0.7) |
| `party_pic_name` | – | Navn på bildet. La det stå tomt for et bilde uten navn. (3.0.7) |
| `party_pic_date` | på | Dato på bildet (3.0.7) |
| `party_pic_days` | på | Dager i strekk på bildet (3.0.7) |
| `party_pic_games` | på | Antall spill på bildet (3.0.7) |

## Prestasjoner
| Nøkkel | Standard | Betydning |
|---|---|---|
| `achievements_max_parallel` | 1 | spill samtidig |
| `achievements_max` | 0 | høyst per spill, 0 = alle |
| `achievements_delay_seconds` / `achievements_delay_max_seconds` | 0 / 0 | pause mellom prestasjoner |
| `achievements_natural` | av | vanlige først |
| `ach_pace_mode` | `manual` | Rekkefølge og pauser: `manual` = Manuelt (egen pause i sekunder) / `global` = Fra verdensandelene for opplåsing / `friend` = Som den offentlige profilen til en venn |
| `ach_pace_basis` | `game` | Tiden settes som `game` = timer per spill / `achievement` = gjennomsnittlige minutter per prestasjon |
| `ach_pace_hours` | 10 | Timer for alle prestasjonene i et spill |
| `ach_pace_minutes` | 15 | Minutter per prestasjon (gjennomsnitt) |
| `ach_pace_even_share` | 25 | Andel av tiden som fordeles jevnt (%) |
| `ach_pace_jitter` | 30 | Tilfeldig variasjon i hver pause (± %) |
| `ach_pace_min_gap_seconds` | 20 | Korteste pause (sekunder) |
| `ach_pace_max_gap_minutes` | 180 | Lengste pause (minutter, 0 = ingen grense) |
| `ach_pace_first_delay_minutes` | 5 | Vent før den første prestasjonen (minutter) |
| `ach_pace_friend` | – | Venn (SteamID64, profillenke eller selvvalgt navn) |
| `ach_pace_friend_speed` | 1 | Hastighet (2 = dobbelt så raskt som vennen) |
| `ach_pace_missing` | `global` | Prestasjoner vennen ikke har: `global` = lås opp etterpå etter verdensandel / `blend` = lås opp innimellom, der verdensandelen passer / `skip` = la dem være låst |
| `ach_pace_fallback` | `global` | Når profilen ikke viser noe for et spill: `global` = bruk verdensandelene for opplåsing / `skip` = la spillet være i fred |
| `ach_pace_more` | – | Flere profiler (med komma imellom) (2.5.4) |
| `ach_pace_pick` | `first` | Med flere profiler: `first` = ta den første som passer / `most` = ta den med flest prestasjoner (2.5.4) |
| `ach_pace_take` | `both` | Ta fra profilen: `both` = rekkefølge og pauser / `order` = bare rekkefølgen (2.5.4) |
| `ach_pace_stretch` | `speed` | Varigheten til et spill: `speed` = som i profilen, endret av hastigheten / `total` = strekk eller krymp til tiden som er satt nedenfor (2.5.4) |
| `ach_pace_min_cover` | 20 | Prestasjoner med opplåsingstid som profilen må ha (%, 0 = uansett) (2.5.4) |
| `ach_pace_max_bulk` | 50 | Hopp over en profil hvis mer enn så mange kom i ett øyeblikk (%, 100 = aldri) (2.5.4) |
| `ach_pace_keep_days` | 30 | Behold maler (dager, 0 = spør Steam hver gang) (2.5.4) |
| `ach_pace_night` | av | Lås ikke opp noe om natten (2.5.4) |
| `ach_pace_night_from` | 23 | Stille fra (time) (2.5.4) |
| `ach_pace_night_to` | 7 | Stille til (time) (2.5.4) |
| `ach_pace_night_spread` | 45 | Fortsett tilfeldig opptil … minutter etter natten (2.5.4) |
| `ach_pace_games` | – | Egen profil for dette spillet (2.5.4) |
| `ach_fast_*` | `effort`, 0, 0, 0 … | Raskeste 100 %: rekkefølge (`effort`, `rarest`, `open`, `progress`, `hours`), flest åpne prestasjoner, laveste andel, minst fremdrift, hvilke spill som utelates, vekten til de sjeldne |
| `ach_rates_days`, `ach_scan_parallel`, `ach_scan_delay_ms` | 30, 4, 200 | Hvor lenge verdensandelene holder seg ferske, spill lest samtidig, pause mellom to forespørsler |
| `ach_guide_*` | `steam` | Søk etter veiledning: nettsted (`steam`, `google`, `duckduckgo`, `bing`, `youtube`, `custom`), egen adresse, ekstra ord, nøyaktig uttrykk, rekkefølge på Steam |
| `ach_chart_*` | 90, `day`, `auto` | Diagram: periode i dager (0 = alt), stolpe per `day`/`week`/`month`/`year`, kilde, logaritmisk skala, løpende sum |
| `ach_count_library` | på | tell hver prestasjon i biblioteket |
| `ach_count_steam` | på | tell som Steam-profilen (1.0.9) |
| `ach_table_on` | på | Vis tabellen «bibliotek, gratispakker, hele Steam» i fanen Prestasjoner (2.2.1) |
| `ach_table_games` | på | Kolonne med antall spill (2.2.1) |
| `ach_table_have` | på | Kolonne med det du allerede har (2.2.1) |
| `ach_table_gone` | av | Ta også med spill som ikke selges lenger (2.2.1) |
| `ach_table_only_games` | av | «Alle spill på Steam»: bare ordentlige spill, ingen demoer eller programvare (2.2.1) |
| `perfect_on` | `true` | Følg med på spillene som er på 100 % (3.2.0) |
| `perfect_hours` | `12` | Se etter hver (time) (1–168) (3.2.0) |
| `perfect_tell` | `["new", "gone"]` | Si fra om: `new` Nye prestasjoner kom til / `gone` Prestasjoner ble nullstilt / `back` Et spill er på 100 % igjen (3.2.0) |
| `perfect_min` | `1` | Meld fra og med så mange nye prestasjoner (1–100) (3.2.0) |
| `perfect_again` | `"run"` | Når prestasjonsmodusen låser opp de nye: `run` Neste gang den kjører / `wait` Først etter noen dager / `hand` Bare når jeg sier fra (3.2.0) |
| `perfect_wait_days` | `7` | Vent så mange dager (1–90) (3.2.0) |
| `perfect_family` | `false` | Også spill lånt fra Steam-familien (3.2.0) |
| `perfect_keep_days` | `365` | Behold spill som er på 100 % igjen, i listen (dager) (0–3650) (3.2.0) |
| `perfect_desktop` | `true` | Melding på denne PC-en (3.2.0) |
| `perfect_phone` | `true` | Melding på telefonen (3.2.0) |
| `catalog_cache` | av | hurtigbufre svar for hver app på Steam, ikke bare biblioteket ditt (1.1.9) |
| `cache_dir` | tomt | egen mappe for alle hurtigbuffere; tom = `<data folder>\cache` (1.1.9) |
| `log_dir` | tomt | egen mappe for loggfilene; tom = datamappen (1.8.3) |
| `move_compare` | `content` | hvordan en flyttet kopi sammenlignes: `content` eller `size` (1.8.3) |
| `move_originals` | `delete` | originaler etter en flytting: `delete` eller `keep` (1.8.3) |
| `connect_settings` | `old` | hvem sine innstillinger som gjelder når en gammel mappe kobles til: `old` (mappens) eller `new` (denne PC-ens) (2.1.5) |
| `achievements_order` | `progress` | rekkefølge |

## Gratispakker
| Nøkkel | Standard | Betydning |
|---|---|---|
| `free_include_games` / `_demos` / `_dlc` / `_software` / `_soundtracks` / `_mods` | på/av/på/på/av/av | typer |
| `free_only_achievements` / `free_only_trading_cards` | på / av | egenskaper |
| `free_skip_owned` / `free_owned_from_steam` / `free_precheck` / `free_skip_ignored` | på | kontroller før innløsning |
| `free_only_wishlist` / `free_only_promos` | av | avgrens |
| `free_reload_search` / `free_reload_details` / `free_reload_auto_skips` / `free_reload_manual_skips` | på / på / på / av | 🔄 Dialogen for ny innlasting: hva som tømmes (det siste valget huskes) |
| `free_window_limit` / `free_window_minutes` / `free_cooldown_minutes` | 30 / 90 / 91 | Steams aktiveringsgrense |
| `free_random_checks` | 2 | tilfeldige pakker som avgjør saken etter et avslag, 0 = til en virker |
| `free_request_delay` | 1.5 | sekunder mellom forespørsler |
| `free_include_playtests` / `free_playtest_request` | av / av | spilltester som type; be om tilgang til lukkede |
| `free_min_rating` / `free_min_reviews` / `free_keep_unrated` / `free_rating_from_base` | 0 / 0 / av / på | minste vurdering i %, minste antall anmeldelser, behold titler uten anmeldelser, bruk vurderingen til hovedspillet |
| `free_tags_include` / `free_tags_exclude` / `free_tags_mode` | – / – / hvilken som helst | ønskede ID-er for Steam-merkelapper / uønsket; `any` (én av dem) eller `all` (alle) |
| `free_languages` / `free_languages_mode` / `free_language_audio` / `free_keep_unknown` | – / hvilken som helst / av / på | språknumrene til Steam; `any` eller `all`, bare med full lyd, behold titler uten detaljer |
| `free_pause_when_playing` / `free_pause_resume_minutes` | på / 0 | sett innløsningen på pause mens du spiller; ekstra minutter etter at spillet ble lukket |
| `free_watch_hours` / `free_watch_claim` | 0 / på | vakt |
| `free_live` / `free_live_minutes` | på / 5 | les Steams liste over endringer; minutter mellom to runder (1–1440) |
| `free_live_first` / `free_live_tell` | alle / alle | hva som går først / hva som meldes: `all`, `timed` (bare med sluttdato), `off` |
| `free_live_claim` | av | legg til funn med en gang, også når Gratispakker ikke kjører |
| `free_live_unreleased` / `free_live_recheck_hours` / `free_live_keep_days` | på / 6 / 30 | husk pakker som ikke er ute ennå; se på dem igjen hver … time; glem et funn etter … dager |
| `free_live_catalog` | på | skriv endrede spill inn i Steam-katalogen (krever `catalog_cache`) |
| `free_dlc` | på | Se etter gratis DLC-er til hvert spill (2.4.6) |
| `free_dlc_own` | på | Også spill du allerede har (2.4.6) |
| `free_dlc_first` | ny | Foran i køen: `new` = DLC-er til spill som nettopp ble lagt til, `all` = Alle gratis DLC-er, `off` = Ingen, behold rekkefølgen i listen (2.4.6) |
| `free_dlc_claim` | ny | Legg til uten «Start»: `new` = Rett etter at spillet deres ble lagt til, `all` = Alle sammen, `off` = Aldri, bare mens Gratispakker kjører (2.4.6) |
| `free_dlc_always` | på | Også når DLC-er er slått av over (2.4.6) |
| `free_dlc_steam` | av | Åpne DLC-er i Steam som bare Steam selv kan legge til (2.4.6) |
| `free_dlc_tell` | på | Si fra når noen er funnet (2.4.6) |
| `free_dlc_days` | 14 | Se på et spill igjen etter (dager) (2.4.6) |
| `free_dlc_pause_ms` | 1000 | Pause mellom to spørsmål (ms) (2.4.6) |
| `pipeline_loop` | på | endeløs løkke: neste pakker etter ventetiden (de andre trinnene ble fjernet i 1.0.5) |

## Verktøy
| Nøkkel | Standard | Betydning |
|---|---|---|
| `cards_parallel` / `cards_check_minutes` | 4 / 20 | samlekort |
| `cards_order` | fewest_drops | Rekkefølge: `fewest_drops` færrest kort først, `most_drops` flest kort først, `least_played` minst spilt først, `most_played` mest spilt først, `name` etter navn, `appid` etter AppID, `random` tilfeldig (1.6.1) |
| `cards_warmup_hours` / `cards_warmup_parallel` | 0 / 20 | Oppvarming: kjør først spill under så mange timer sammen (0 = av) / Spill samtidig under oppvarmingen (1.6.1) |
| `cards_mode` | `sweep` | Samlekort – Hvordan: `sweep` = I én runde (anbefales) / `all` = Alle samtidig / `own` = Mine egne tall (3.0.4) |
| `cards_sweep_hours` | 3.0 | Samlekort – Timer et spill trenger først (3.0.4) |
| `cards_quick_minutes` | 5 | Samlekort – Se etter nye kort hvert (minutt) (3.0.4) |
| `cards_skip_hours` | 6.0 | Samlekort – Timer uten kort før de andre går foran (3.0.4) |
| `cards_hold_others` | på | Samlekort – Sett Spilletid og Prestasjoner på pause imens (3.0.4) |
| `cards_tell` | `card` | Samlekort – Melding til telefonen: `card` = for hvert kort / `game` = for hvert ferdige spill / `end` = bare når alt er ferdig / `off` = aldri (3.0.4) |
| `cw_on` | av | Kortvakt – Se etter åpne samlekort av seg selv (3.3.1) |
| `cw_hours` | 12 | Kortvakt – Se etter hver (time) [1–168] (3.3.1) |
| `cw_do` | `start` | Kortvakt – Når det er åpne kort: `start` = Saml dem / `tell` = Bare si fra til meg (3.3.1) |
| `cw_which` | `all` | Kortvakt – Hvilke kort som teller: `all` = Alle åpne kort / `new` = Bare kort som er kommet til siden forrige titt (3.3.1) |
| `cw_only` | av | Kortvakt – Saml bare fra spillene med nye kort (3.3.1) |
| `cw_min` | 1 | Kortvakt – Start først fra så mange åpne kort [1–100] (3.3.1) |
| `cw_busy` | `now` | Kortvakt – Hvis spilletid eller prestasjoner er i gang: `now` = Start kortene likevel / `wait` = Vent til de er ferdige (3.3.1) |
| `cw_refund` | på | Kortvakt – La spill som fortsatt kan refunderes, være i fred (3.3.1) |
| `cw_desktop` | på | Kortvakt – Melding på denne PC-en (3.3.1) |
| `cw_phone` | på | Kortvakt – Melding på telefonen (3.3.1) |
| `market_sell_enabled` | av | Tillat salg (alltid med forhåndsvisning og et spørsmål) (1.6.1) |
| `market_strategy` | lavest | Prisregel: `lowest` samme som det billigste tilbudet, `undercut` like under det billigste tilbudet, `median` medianen av de siste salgene, `higher` den høyeste av tilbud og median (1.6.1) |
| `market_undercut` | 1 | Underby med (øre/cent) (1.6.1) |
| `market_adjust_percent` | 0 | Øk eller senk prisen (%) (1.6.1) |
| `market_min_price` | 0.05 | Laveste pris kjøperen betaler (1.6.1) |
| `market_review_above` | 2 | Over denne prisen bare ett om gangen (0 = av) (1.6.1) |
| `market_keep_copies` | 1 | Eksemplarer av hver gjenstand som blir igjen (1.6.1) |
| `market_keep_foil` | på | Selg aldri foliekort (1.6.1) |
| `market_kinds` | kort | «Foreslå» velger: `card` Kort, `foil` Foliekort, `booster` Booster-pakke, `background` Bakgrunn, `emoticon` Uttrykksikon, `gems` Edelstener, `other` Annet (1.6.1) |
| `market_exclude` | "" | Selg aldri gjenstander fra disse spillene (AppID-er) (1.6.1) |
| `market_daily_items` | 50 | Antall per dag, høyst (0 = ingen grense) (1.6.1) |
| `market_daily_value` | 0 | Beløp per dag, høyst (0 = ingen grense) (1.6.1) |
| `market_price_pause` | 4 | Pause mellom priser (sekunder) (1.6.1) |
| `market_sell_pause` | 10 | Pause mellom salg (sekunder) (1.6.1) |
| `market_sell_block` | 0 | Lengre pause etter så mange gjenstander (0 = aldri) (3.2.5) |
| `market_sell_rest` | 5 | Varighet på den pausen (minutter) (3.2.5) |
| `market_sell_waiting` | 0 | Vent mens så mange salg er ubekreftet (0 = ikke kontroller) (3.2.5) |
| `market_sell_order` | `list` | Rekkefølge på salget: `list` = som i listen, `dear` = dyrest først, `cheap` = billigst først, `game` = spill for spill (3.2.5) |
| `market_backoff_minutes` | 5 | Vent etter «for mange forespørsler» (minutter) (1.6.1) |
| `market_price_hours` | 12 | Bruk en pris i (timer) (1.6.1) |
| `market_currency` | 3 | Valuta mens lommeboken er ukjent (1.6.1) |
| `market_destroy_enabled` | av | Tillat edelstener, merker og booster-pakker (kan ikke angres) (1.6.1) |
| `market_orders_with_prices` | av | «Hent priser» spør også om den høyeste kjøpsordren (1.8.9) |
| `market_order_min_percent` | 70 | Selg til en kjøpsordre bare fra denne andelen av det billigste tilbudet (%, 0 = alltid) (1.8.9) |
| `market_order_levels` | 1 | Hvor mange prisnivåer av kjøpsordrer som brukes (1.8.9) |
| `market_reprice_raise` | på | Nye priser kan også være høyere (1.8.9) |
| `market_reprice_max_drop` | 50 | Senk aldri en pris med mer enn (%) (1.8.9) |
| `market_reprice_min_change` | 1 | La mindre prisendringer være (øre/cent) (1.8.9) |
| `market_reprice_min_days` | 0 | Bare salg som er minst så mange dager gamle (1.8.9) |
| `market_booster_keep` | 0 | Booster-pakker fra hvert spill som forblir lukket (1.8.9) |
| `market_booster_gems_keep` | 0 | Edelstener som beholdes (1.8.9) |
| `market_booster_untradable` | av | Bruk også edelstener som gir en pakke som ikke kan byttes (1.8.9) |
| `market_booster_max` | 10 | Booster-pakker som lages i én omgang, høyst (0 = ingen grense) (1.8.9) |
| `market_trade_bot` | på | Vis manglende kort hos bytteboten (SteamCardExchange) (1.9.1) |
| `market_trade_filter` | alle | Merkelisten viser: `all` alle merker, `some` bare med kort hos bytteboten, `complete` bare hvis bytteboten har alle manglende kort (1.9.1) |
| `market_trade_max_missing` | 0 | Med dette filteret: manglende kort, høyst (0 = uansett) (1.9.1) |
| `market_trade_max_credits` | 0 | Med dette filteret: kreditter per kort, høyst (0 = uansett) (1.9.1) |
| `market_trade_auto` | av | Spør bytteboten hver gang merkene lastes inn (1.9.1) |
| `market_trade_details` | på | «Manglende kort» leser også byttebotens side for det spillet (1.9.1) |
| `market_trade_hours` | 6 | Bruk byttebotens lager i (timer) (1.9.1) |
| `inventory_filter` | {} | Filter (1.9.3) |
| `inventory_protect` | [] | Beskytt / frigi (1.9.3) |
| `inventory_kinds` | card, foil, booster, background, emoticon, other | «Selg alt» omfatter (1.9.3) |
| `inventory_keep_copies` | 0 | Eksemplarer av hver gjenstand som blir igjen (1.9.3) |
| `inventory_keep_foil` | av | Selg aldri foliekort (1.9.3) |
| `inventory_min_price` | 0.03 | Laveste pris kjøperen betaler (1.9.3) |
| `inventory_review_above` | 2.0 | Over denne prisen bare ett om gangen (0 = av) (1.9.3) |
| `inventory_daily_items` | 0 | Antall per dag, høyst (0 = ingen grense) (1.9.3) |
| `inventory_daily_value` | 0.0 | Beløp per dag, høyst (0 = ingen grense) (1.9.3) |
| `inventory_fresh_hours` | 6 | Spør på nytt før et salg om priser som er eldre enn (timer) (1.9.3) |
| `inventory_autoload` | på | Last inn lageret når denne siden åpnes (1.9.3) |
| `inventory_autoprice` | av | Hent prisene rett etter innlastingen (1.9.3) |
| `inventory_skip_games` | "" | Ikke last inn lagrene til disse spillene (AppID-er) (1.9.3) |
| `inventory_load_pause` | 3.0 | Pause mellom to lagre (sekunder) (1.9.3) |
| `inventory_double` | marked | Dobbeltklikk (1.9.3) |
| `inventory_columns` | name, game, kind, count, net, total, state | Kolonner (1.9.3) |
| `inventory_old_prices` | på | Fortsett å vise gamle priser (grå) til det finnes nye (2.3.8) |
| `inventory_worth` | på | Noter én gang om dagen hva lageret er verdt (2.3.8) |
| `inventory_history_auto` | av | Last inn prishistorikken sammen med prisene (ett spørsmål til per gjenstand) (2.3.8) |
| `inventory_update_days` | 1 | Mine gjenstander (innhold og priser) (2.4.4) |
| `inventory_history_hours` | 168 | Spør om en prishistorikk igjen etter (timer) (2.3.8) |
| `inventory_history_days` | 0 | Dager med historikk som beholdes per gjenstand (0 = alt) (2.3.8) |
| `inventory_log_keep` | av | Hvor lenge det beholdes (2.4.0) |
| `inventory_log_own_days` | 60 | Eget antall dager (eldre oppføringer slettes) (2.4.0) |
| `inventory_log_counts` | på | Noter når antallet endres (2.4.0) |
| `inventory_log_prices` | på | Noter når prisen endres (2.4.0) |
| `inventory_log_step` | endring | Hvor nøye prisene følges (2.4.0) |
| `inventory_log_auto_hours` | 24 | Les lageret av seg selv hver … time (0 = bare når du trykker på Last inn) (2.4.0) |
| `inventory_log_auto_prices` | av | Spør da også om prisene (ett spørsmål per gjenstand) (2.4.0) |
| `inventory_log_items` | {} | Ta vare på denne gjenstanden (2.4.0) |
| `wishlist_check_hours` / `wishlist_min_discount` / `wishlist_max_price` / `wishlist_country` | 0 / 50 / 0 / auto | tilbudsalarm |
| `wp_scope` | `all` | Ønskeliste og tilbudsalarm – Si fra om: `all` = alle spillene på ønskelisten / `own` = bare spill med egen ønskepris (3.3.3) |
| `wp_low` | `off` | Ønskeliste og tilbudsalarm – Alle spill: også ved den laveste prisen: `off` = nei / `match` = når den er nådd / `new` = bare når den er slått (3.3.3) |
| `wp_ends` | 0 | Ønskeliste og tilbudsalarm – Minn meg på det … timer før et tilbud slutter (0 = nei) [0–168] (3.3.3) |
| `wp_desktop` | på | Ønskeliste og tilbudsalarm – Melding på denne PC-en (3.3.3) |
| `wp_phone` | på | Ønskeliste og tilbudsalarm – Melding på telefonen (3.3.3) |
| `savegame_dir` / `savegame_keep` | datamappe / 10 | spillagringer |
| `asv_on` | av | Sikkerhetskopier spillagringer automatisk – Sikkerhetskopier etter spilling (3.3.4) |
| `asv_keep` | 5 | Sikkerhetskopier spillagringer automatisk – Automatiske sikkerhetskopier per spill (0 = alle) [0–999] (3.3.4) |
| `asv_scope` | `all` | Sikkerhetskopier spillagringer automatisk – Hvilke spill: `all` = Alle jeg spiller / `only` = Bare dem i listen / `except` = Alle unntatt dem i listen (3.3.4) |
| `asv_games` | `[]` | Sikkerhetskopier spillagringer automatisk – Liste over spill (AppID-er) (3.3.4) |
| `asv_wait` | 20 | Sikkerhetskopier spillagringer automatisk – Sekunder å vente etter at spillet er slutt [5–600] (3.3.4) |
| `asv_start` | av | Sikkerhetskopier spillagringer automatisk – Sikkerhetskopier også når et spill starter (3.3.4) |
| `asv_every` | 0 | Sikkerhetskopier spillagringer automatisk – Også mens du spiller, hvert … minutt (0 = nei) [0–240] (3.3.4) |
| `asv_min` | 0 | Sikkerhetskopier spillagringer automatisk – Først etter minst … minutters spilling [0–120] (3.3.4) |
| `asv_days` | 0 | Sikkerhetskopier spillagringer automatisk – Slett automatiske sikkerhetskopier etter … dager (0 = aldri) [0–3650] (3.3.4) |
| `asv_max_mb` | 500 | Sikkerhetskopier spillagringer automatisk – Utelat spill med spillagringer over … MB [1–100000] (3.3.4) |
| `asv_total_mb` | 0 | Sikkerhetskopier spillagringer automatisk – Plass til alle automatiske sikkerhetskopier til sammen i MB (0 = ingen grense) [0–10000000] (3.3.4) |
| `asv_tell` | `trouble` | Sikkerhetskopier spillagringer automatisk – Meldinger om automatiske sikkerhetskopier: `trouble` = Bare når noe gikk galt / `all` = Etter hver sikkerhetskopi / `none` = Aldri (3.3.4) |
| `asv_desktop` | på | Sikkerhetskopier spillagringer automatisk – Melding på denne PC-en (3.3.4) |
| `asv_phone` | på | Sikkerhetskopier spillagringer automatisk – Melding på telefonen (3.3.4) |
| `lv_on` | av | Steam-nivå – Se på nivået mitt jevnlig (3.3.5) |
| `lv_hours` | 12 | Steam-nivå – Se etter hver (time) [1–168] (3.3.5) |
| `lv_goal` | `next` | Steam-nivå – Mål: `next` = Det neste nivået / `ten` = Den neste hele tieren (ny utstilling) / `own` = Et eget nivå (3.3.5) |
| `lv_own` | 100 | Steam-nivå – Målet mitt: nivå [1–5000] (3.3.5) |
| `lv_badge` | 5 | Steam-nivå – Lag merker opp til dette nivået [1–5] (3.3.5) |
| `lv_foil` | av | Steam-nivå – Også foliemerker (dyrt) (3.3.5) |
| `lv_skip_drops` | på | Steam-nivå – Utelat spill som fortsatt slipper kort gratis (3.3.5) |
| `lv_step` | 0 | Steam-nivå – Høyst for ett merkenivå (0 = ingen grense) [0–1000] (3.3.5) |
| `lv_budget` | 0 | Steam-nivå – Høyst til sammen (0 = ingen grense) [0–100000] (3.3.5) |
| `lv_sets` | 10 | Steam-nivå – Regn ut så mange sett på én gang [1–200] (3.3.5) |
| `lv_tell` | `up` | Steam-nivå – Si fra: `up` = Ved hvert nytt nivå / `goal` = Bare når mitt eget mål er nådd / `none` = Aldri (3.3.5) |
| `lv_desktop` | på | Steam-nivå – Melding på denne PC-en (3.3.5) |
| `lv_phone` | på | Steam-nivå – Melding på telefonen (3.3.5) |
| `sc_on` | av | Steam-sjekk – Sjekk Steam jevnlig (3.3.7) |
| `sc_tell` | `changed` | Steam-sjekk – Si fra om: `changed` = Bare når Steam har endret noe / `all` = Også ved utløpt innlogging, feil nøkkel eller en feil / `none` = Aldri (3.3.7) |
| `sc_hours` | 24 | Steam-sjekk – Se etter hver (time) [1–336] (3.3.7) |
| `sc_sure` | 2 | Steam-sjekk – Meld først etter så mange blikk på rad [1–5] (3.3.7) |
| `sc_well` | på | Steam-sjekk – Si også fra når det virker igjen (3.3.7) |
| `sc_pause` | 1 | Steam-sjekk – Pause mellom to spørsmål (sekunder) [0.5–30] (3.3.7) |
| `sc_slow` | 10 | Steam-sjekk – Et svar regnes som tregt fra (sekunder, 0 = aldri) [0–60] (3.3.7) |
| `sc_probes` | `all` | Steam-sjekk – Hva Steam spørres om: `price` = Priser i butikken / `dlcs` = DLC-ene til et spill (3.4.9) / `details` = Detaljer om ett spill / `page` = Butikksiden til et spill / `search` = Søk etter gratisspill / `tags` = Navn på merkelappene / `rare` = Hvor sjeldne prestasjoner er / `sets` = Prestasjonsliste med settene / `news` = Nyheter om et spill / `players` = Hvor mange som spiller et spill (3.5.2) / `mods` = Versjoner av Workshop-modder (3.5.9) / `servers` = Liste over Steams servere / `market` = Priser på markedet / `library` = Spillene dine og timene deres / `counts` = Prestasjonene dine per spill / `trophies` = Hvor sjeldne prestasjonene dine er (3.4.3) / `level` = Nivået og merkene dine / `profile` = Profilen din / `wishes` = Ønskelisten din / `friends` = Vennelisten din / `owned` = Hva kontoen din eier / `licences` = Lisensene dine / `history` = Kjøpshistorikken din / `cloud` = Filer i Steam Cloud (3.5.3) / `badges` = Merkesiden din med kortdropp / `inventory` = Lageret ditt / `wallet` = Valuta og gebyrer for lommeboken din / `listings` = Salgene dine på markedet / `boosters` = Siden for å lage booster-pakker / `family` = Steam-familien din / `devices` = Enheter logget inn på Steam (3.3.7) |
| `sc_desktop` | på | Steam-sjekk – Melding på denne PC-en (3.3.7) |
| `sc_phone` | på | Steam-sjekk – Melding på telefonen (3.3.7) |
| `ssg_on` | av | Kopier skjermbilder automatisk – Kopier nye skjermbilder av seg selv (3.3.8) |
| `ssg_dir` | `""` | Kopier skjermbilder automatisk – Mappe for kopiene. Tomt = «Steam-Screenshots» i bildene dine. Velger du en mappe som skyen din holder synkronisert, for eksempel Proton Drive eller OneDrive, havner bildene der av seg selv. (3.3.8) |
| `ssg_layout` | `game` | Kopier skjermbilder automatisk – Hvordan kopiene sorteres: `game` = Én mappe per spill / `game_year` = Spill, deretter år / `year_game` = År, deretter spill / `month` = Én mappe per måned / `flat` = Alle i én mappe (3.3.8) |
| `ssg_scope` | `all` | Kopier skjermbilder automatisk – Hvilke spill: `all` = Alle jeg spiller / `only` = Bare dem i listen / `except` = Alle unntatt dem i listen (3.3.8) |
| `ssg_games` | `[]` | Kopier skjermbilder automatisk – Liste over spill (AppID-er) (3.3.8) |
| `ssg_play` | på | Kopier skjermbilder automatisk – Se etter når jeg slutter å spille et spill (3.3.8) |
| `ssg_wait` | 10 | Kopier skjermbilder automatisk – Sekunder å vente etter at spillet er slutt [5–600] (3.3.8) |
| `ssg_every` | 60 | Kopier skjermbilder automatisk – Se også etter hvert … minutt (0 = nei) [0–1440] (3.3.8) |
| `ssg_start` | på | Kopier skjermbilder automatisk – Se også etter når programmet har startet (3.3.8) |
| `ssg_past` | på | Kopier skjermbilder automatisk – Kopier også de eldre bildene (3.3.8) |
| `ssg_readable` | på | Kopier skjermbilder automatisk – Navngi filene etter spill og dato (3.3.8) |
| `ssg_hidden` | av | Kopier skjermbilder automatisk – Kopier også bildene fra skjulte spill (3.3.8) |
| `ssg_accounts` | av | Kopier skjermbilder automatisk – Bildene til alle Steam-kontoer på denne PC-en (3.3.8) |
| `ssg_free_mb` | 1000 | Kopier skjermbilder automatisk – La minst … MB være ledig på disken (0 = ikke kontroller) [0–1000000] (3.3.8) |
| `ssg_tell` | `trouble` | Kopier skjermbilder automatisk – Meldinger om kopierte skjermbilder: `trouble` = Bare når noe gikk galt / `all` = Hver gang noe ble kopiert / `none` = Aldri (3.3.8) |
| `ssg_desktop` | på | Kopier skjermbilder automatisk – Melding på denne PC-en (3.3.8) |
| `ssg_phone` | på | Kopier skjermbilder automatisk – Melding på telefonen (3.3.8) |
| `room_on` | av | Frigjør plass på fulle disker – Hold øye med diskene og si fra når en er nesten full (3.4.0) |
| `room_mode` | `gb` | Frigjør plass på fulle disker – En disk regnes som nesten full: `gb` = under et antall GB / `percent` = under en andel av disken (3.4.0) |
| `room_gb` | 50 | Frigjør plass på fulle disker – Si fra under … GB ledig [1–100000] (3.4.0) |
| `room_percent` | 10 | Frigjør plass på fulle disker – Si fra under … prosent ledig [1–90] (3.4.0) |
| `room_goal` | 100 | Frigjør plass på fulle disker – Så mange GB skal være ledig til slutt [1–100000]. Programmet merker bare så mange spill som trengs til dette. På små disker ber det om høyst 90 prosent. (3.4.0) |
| `room_order` | `mix` | Frigjør plass på fulle disker – Foreslå først: `mix` = Store og lenge ikke spilt / `old` = Lengst ikke spilt / `size` = De største / `hours` = De med færrest egne timer (3.4.0) |
| `room_real` | på | Frigjør plass på fulle disker – Trekk først fra idlingen min. Bare kjøringer dette programmet har notert, kan trekkes fra. Uten dette regnes et spill som ble idlet i går, som spilt i går. (3.4.0) |
| `room_rest` | 90 | Frigjør plass på fulle disker – Spill som virkelig er spilt de siste … dagene, blir (0 = ikke viktig) [0–3650] (3.4.0) |
| `room_fresh` | 14 | Frigjør plass på fulle disker – Uprøvde spill blir i … dager etter installering eller oppdatering [0–365] (3.4.0) |
| `room_hours` | 0 | Frigjør plass på fulle disker – Spill med … egne timer eller mer blir (0 = ikke viktig) [0–100000] (3.4.0) |
| `room_min_mb` | 1000 | Frigjør plass på fulle disker – Ikke foreslå spill under … MB [0–1000000] (3.4.0) |
| `room_leftovers` | på | Frigjør plass på fulle disker – Regn først med det Steam har glemt. Shaderbuffer, Workshop-filer og nedlastinger fra spill som ikke lenger er installert. De går til papirkurven under «Rester», så må færre spill vike. (3.4.0) |
| `room_never` | `[]` | Frigjør plass på fulle disker – Foreslå aldri disse spillene. AppID-er med komma imellom. Listen i vinduet og telefonappen har en knapp for det. (3.4.0) |
| `room_skip` | `""` | Frigjør plass på fulle disker – La disse diskene være i fred. For eksempel D: eller /media/games, flere med semikolon imellom. (3.4.0) |
| `room_every` | 60 | Frigjør plass på fulle disker – Se etter hvert … minutt [5–1440] (3.4.0) |
| `room_again` | 7 | Frigjør plass på fulle disker – Minn meg på det igjen etter … dager (0 = bare én gang) [0–365] (3.4.0) |
| `room_desktop` | på | Frigjør plass på fulle disker – Melding på denne PC-en (3.4.0) |
| `room_phone` | på | Frigjør plass på fulle disker – Melding på telefonen (3.4.0) |
| `diary_on` | på | Spilldagbok – Før dagboken (3.4.1) |
| `diary_min` | 3 | Spilldagbok – Kortere økter teller ikke (minutter) [0–120] (3.4.1) |
| `diary_gap` | 10 | Spilldagbok – En pause på opptil … minutter er fortsatt samme økt [0–240]. For en omstart eller et krasj. Selve pausen regnes ikke som spilling. (3.4.1) |
| `diary_break` | 0 | Spilldagbok – Minn meg på en pause etter … minutter (0 = aldri) [0–1440] (3.4.1) |
| `diary_limit` | 0 | Spilldagbok – Si fra når jeg har spilt … minutter på én dag (0 = aldri) [0–1440] (3.4.1) |
| `diary_report` | `none` | Spilldagbok – Oppsummer: `none` = Aldri / `week` = Hver uke, på mandag / `month` = Hver måned, den første (3.4.1) |
| `diary_max` | 24 | Spilldagbok – Lengre økter teller ikke (timer) [0–168]. Noen glemte å lukke spillet. 0 = alle økter teller. (3.4.1) |
| `diary_day` | 0 | Spilldagbok – En dag begynner kl. … [0–12]. Med 5 hører en spillenatt til klokken fire til kvelden før. (3.4.1) |
| `diary_never` | `[]` | Spilldagbok – Ikke i dagboken. AppID-er skilt med komma: for eksempel programmer fra Steam som kjører hele dagen. (3.4.1) |
| `diary_keep` | 0 | Spilldagbok – Glem økter etter … dager [0–36500]. 0 = behold dem for godt. Det som er glemt, kan ikke hentes tilbake. (3.4.1) |
| `diary_break_again` | 30 | Spilldagbok – … og igjen hvert … minutt (0 = bare én gang) [0–1440] (3.4.1) |
| `diary_hour` | 9 | Spilldagbok – Oppsummering ikke før kl [0–23] (3.4.1) |
| `diary_desktop` | på | Spilldagbok – Melding på denne PC-en (3.4.1) |
| `diary_phone` | på | Spilldagbok – Melding på telefonen (3.4.1) |
| `trophy_own` | av | Troféskap – Bare spill uten hjelp fra dette programmet. Utelater hvert spill der prestasjonsmodusen noen gang har kjørt eller som den har fullført, så langt dette programmet husker. (3.4.3) |
| `trophy_on` | av | Troféskap – Se etter nye av seg selv (3.4.3) |
| `trophy_hours` | 24 | Troféskap – Se etter hver … time [1–336] (3.4.3) |
| `trophy_tell` | `none` | Troféskap – Si fra når en sjelden er kommet: `none` = Aldri / `own` = Bare spill uten hjelp fra dette programmet / `all` = Alle spill (3.4.3) |
| `trophy_rare` | 5 | Troféskap – Sjelden nok for en melding: opptil … % av spillerne [0.1–50] (3.4.3) |
| `trophy_secret` | på | Troféskap – Vis teksten til skjulte prestasjoner (3.4.3) |
| `trophy_zero` | på | Troféskap – Tell prestasjoner på 0,0 %. Steam skriver også 0,0 % når en prestasjon er helt ny eller tallene dens er ødelagt. (3.4.3) |
| `trophy_per_game` | 0 | Troféskap – Høyst … fra hvert spill i listen [0–50]. 0 = de 50 sjeldneste fra hvert spill. Summene teller alltid alle. (3.4.3) |
| `trophy_most` | 0 | Troféskap – Utelat spill med mer enn … prestasjoner [0–10000]. 0 = ingen grense. Noen spill deler ut tusenvis for ingenting. (3.4.3) |
| `trophy_skip` | `[]` | Troféskap – Utelat disse spillene. AppID-er med komma imellom. De teller verken i listen eller i summene. (3.4.3) |
| `trophy_days` | 30 | Troféskap – Les prosentene på nytt etter … dager [1–365]. I mellomtiden spørres det bare om spill med nye prestasjoner. Det sparer Steam og deg for mye venting i et stort bibliotek. (3.4.3) |
| `trophy_batch` | 50 | Troféskap – Spill per spørsmål til Steam [5–100] (3.4.3) |
| `trophy_pause` | 1 | Troféskap – Pause mellom to spørsmål, sekunder [0.5–30] (3.4.3) |
| `trophy_desktop` | på | Troféskap – Melding på denne PC-en (3.4.3) |
| `trophy_phone` | på | Troféskap – Melding på telefonen (3.4.3) |
| `pile_on` | på | Skambunken – Hold øye med bunken. Ser etter noen ganger om dagen og noterer én gang om dagen hvor høy bunken er, til diagrammet og meldingene. Steam spørres ikke om noe for dette. (3.4.4) |
| `pile_touch` | 15 | Skambunken – Virkelig spilt i mindre enn … minutter = aldri rørt [0–600] (3.4.4) |
| `pile_rest` | 60 | Skambunken – Regnes som liggende etter … dager uten spilling [1–3650] (3.4.4) |
| `pile_time` | `main` | Skambunken – Hvilken gjennomspillingstid som gjelder: `main` = Historien (anbefales) / `extra` = Historien med ekstra / `full` = Alt (100 %). Mangler den, brukes den nærmeste andre. Dine egne tider vinner alltid. (3.4.4) |
| `pile_done` | 100 | Skambunken – Fullført fra og med … % av gjennomspillingstiden [10–500]. Steam sier ikke om du så rulleteksten, så timene må duge. Er et spill feil, setter du det for hånd i listen. (3.4.4) |
| `pile_full` | på | Skambunken – Alle prestasjoner = mestret. Bare hvis du låste dem opp selv. Spill der dette programmet låste opp prestasjoner, teller ikke, og det gjør heller ikke spill du aldri har spilt. (3.4.4) |
| `pile_guess` | 0 | Skambunken – Spill uten kjent tid: anta … timer (0 = la det stå åpent) [0–1000]. Brukes til tiden igjen og til «fullført». Slike tider er merket med ~. (3.4.4) |
| `pile_igdb` | på | Skambunken – Spør IGDB om manglende tider. Bare med din egen gratis IGDB-nøkkel, den samme som for gjennomspillingstidene i biblioteket. Uten den teller bare lagrede og egne tider. (3.4.4) |
| `pile_going` | på | Skambunken – Spill jeg spiller akkurat nå, ligger også i bunken (3.4.4) |
| `pile_free` | av | Skambunken – Tell gratisspill (3.4.4) |
| `pile_family` | av | Skambunken – Tell spill lånt fra Steam-familien (3.4.4) |
| `pile_never` | `[]` | Skambunken – Ikke i bunken. AppID-er med komma imellom: ytelsestester og verktøy, for eksempel. (3.4.4) |
| `pile_order` | `near` | Skambunken – Hva som bør fullføres nå: `near` = Lengst kommet først / `short` = Minst tid igjen først / `old` = Ventet lengst først / `long` = Mest tid igjen først (3.4.4) |
| `pile_next_max` | 0 | Skambunken – Foreslå bare spill med høyst … timer igjen (0 = uansett) [0–10000] (3.4.4) |
| `pile_pace` | 0 | Skambunken – Jeg spiller … timer i uken (0 = regn det ut) [0–168]. Regnet ut fra spilldagboken din, eller fra de siste to ukene hos Steam mens dagboken er ung. Idling er ikke spilling. (3.4.4) |
| `pile_pace_days` | 30 | Skambunken – Regn det ut fra de siste … dagene [7–365] (3.4.4) |
| `pile_cheer` | av | Skambunken – Si fra når jeg har fullført et spill (3.4.4) |
| `pile_report` | `none` | Skambunken – Oppsummer: `none` = Aldri / `week` = Hver uke, på mandag / `month` = Hver måned, den første (3.4.4) |
| `pile_hour` | 9 | Skambunken – Oppsummering ikke før kl [0–23] (3.4.4) |
| `pile_desktop` | på | Skambunken – Melding på denne PC-en (3.4.4) |
| `pile_phone` | på | Skambunken – Melding på telefonen (3.4.4) |
| `gone_on` | på | Ikke lenger til salgs – Følg med på butikken av seg selv. Bare da er dagen kjent når et spill forsvinner. Det tar ett spørsmål til Steam per 200 spill, uten nøkkel eller innlogging. (3.4.7) |
| `gone_tell` | `none` | Ikke lenger til salgs – Send en melding: `none` = Aldri / `gone` = Når et spill forsvinner / `both` = Når et forsvinner eller kommer tilbake (3.4.7) |
| `gone_order` | `newest` | Ikke lenger til salgs – Rekkefølge i listen: `newest` = Sist forsvunnet først / `name` = Etter navn / `hours` = Mest spilt først (3.4.7) |
| `gone_wishes` | av | Ikke lenger til salgs – Følg med på ønskelisten min også. Det som forsvinner der, kan du ikke lenger kjøpe hos Steam i det hele tatt. Slike spill er merket med et hjerte i listen. (3.4.7) |
| `gone_elsewhere` | på | Ikke lenger til salgs – Kontroller om det fortsatt selges i et annet land. Spør den amerikanske butikken om spillene som mangler (i USA den britiske). Det som selges der, står som «ikke i landet ditt». Ditt eget land er det som er satt for ønskelisten. (3.4.7) |
| `gone_apps` / `gone_tools` | av / av | Ikke lenger til salgs – Programmer også / Verktøy også (4.0.6) |
| `gone_demos` | av | Ikke lenger til salgs – Demoer og testversjoner også. De var aldri til salgs for seg selv. Når butikksiden er borte, forteller bare navnet hva det var, for eksempel «Playtest» eller «Demo». (4.0.6) |
| `gone_family` | av | Ikke lenger til salgs – Tell spill lånt fra Steam-familien (3.4.7) |
| `gone_sure` | 12 | Ikke lenger til salgs – Se etter en gang til etter … timer før det teller [0–72]. Steams butikk har en dårlig dag av og til. 0 = den første titten teller. (3.4.7) |
| `gone_hours` | 24 | Ikke lenger til salgs – Se etter hver … time [6–336] (3.4.7) |
| `gone_batch` | 200 | Ikke lenger til salgs – Spill per spørsmål til Steam [20–200] (3.4.7) |
| `gone_pause` | 2 | Ikke lenger til salgs – Pause mellom to spørsmål, sekunder [0.5–30] (3.4.7) |
| `gone_skip` | `[]` | Ikke lenger til salgs – Utelat disse spillene. AppID-er med komma imellom. De teller verken i listen eller i summene. (3.4.7) |
| `gone_desktop` | på | Ikke lenger til salgs – Melding på denne PC-en (3.4.7) |
| `gone_phone` | på | Ikke lenger til salgs – Melding på telefonen (3.4.7) |
| `addon_on` | på | DLC-er til spillene dine – Hold prisene oppdatert av seg selv. Ett spørsmål til Steam for hvert 200. spill og hver 200. DLC, uten nøkkel eller innlogging. (3.4.9) |
| `addon_tell` | `none` | DLC-er til spillene dine – Send en melding: `none` = Aldri / `sale` = Når en DLC som mangler, er på tilbud / `new` = Når det kommer en ny DLC / `both` = Begge (3.4.9) |
| `addon_cut` | 50 | DLC-er til spillene dine – Fra denne rabatten i % [1–100] (3.4.9) |
| `addon_max` | 0 | DLC-er til spillene dine – Bare opp til denne prisen (0 = alle) [0–1000]. I valutaen til butikken din. Det gjelder bare meldinger, listen viser alltid alt. (3.4.9) |
| `addon_order` | `cut` | DLC-er til spillene dine – Rekkefølge i listen: `cut` = Største rabatt først / `price` = Billigste først / `name` = Etter navn / `game` = Etter spill / `newest` = Nyeste utgivelse først (3.4.9) |
| `addon_games_order` | `near` | DLC-er til spillene dine – Rekkefølge på spillene: `near` = Færrest som mangler, først / `cost` = Billigst å fullføre først / `name` = Etter navn / `hours` = Mest spilt først (3.4.9) |
| `addon_music` | på | DLC-er til spillene dine – Ta med soundtracks (3.4.9) |
| `addon_soon` | av | DLC-er til spillene dine – Vis også annonserte DLC-er (3.4.9) |
| `addon_off` | av | DLC-er til spillene dine – Vis DLC-er som ikke kan kjøpes. De teller aldri som manglende, for ingen kan fullføre et spill på den måten. (3.4.9) |
| `addon_family` | av | DLC-er til spillene dine – Tell spill lånt fra Steam-familien (3.4.9) |
| `addon_played` | 0 | DLC-er til spillene dine – Bare spill med minst … timer [0–10000] (3.4.9) |
| `addon_hours` | 24 | DLC-er til spillene dine – Se etter hver … time [6–336] (3.4.9) |
| `addon_days` | 7 | DLC-er til spillene dine – Se etter nye DLC-er hver … dag [1–90] (3.4.9) |
| `addon_batch` | 200 | DLC-er til spillene dine – Spill per spørsmål til Steam [20–200] (3.4.9) |
| `addon_pause` | 2 | DLC-er til spillene dine – Pause mellom to spørsmål, sekunder [0.5–30] (3.4.9) |
| `addon_skip` | `[]` | DLC-er til spillene dine – Utelat disse spillene. AppID-er for spill eller enkelte DLC-er, med komma mellom. De teller verken i listen eller i summene. (3.4.9) |
| `addon_desktop` | på | DLC-er til spillene dine – Melding på denne PC-en (3.4.9) |
| `addon_phone` | på | DLC-er til spillene dine – Melding på telefonen (3.4.9) |
| `lo_on` | på | Startalternativer – Se etter av seg selv. Leser den ene filen på denne PC-en. Steam spørres ikke om noe. (3.5.0) |
| `lo_auto` | på | Startalternativer – Skriv endringer så snart Steam er lukket. Av: de venter til du trykker på «Skriv nå». Steam lukkes aldri for dette. (3.5.0) |
| `lo_notice` | på | Startalternativer – Noter det som endres utenfor dette programmet. Uten dette kan ingenting som Steam har glemt, hentes tilbake. (3.5.0) |
| `lo_order` | `name` | Startalternativer – Rekkefølge i listen: `name` = Etter navn / `hours` = Mest spilt først / `changed` = Sist endret først (3.5.0) |
| `lo_minutes` | 60 | Startalternativer – Se etter hvert … minutt [5–1440] (3.5.0) |
| `lo_wait` | 10 | Startalternativer – Vent … sekunder etter at Steam er lukket [0–120] (3.5.0) |
| `lo_hints` | på | Startalternativer – Si fra om det som ser ut som en glipp. Et åpent anførselstegn, et ord to ganger, %command% mangler. Bare hint: hva et spill forstår, vet bare spillet selv. (3.5.0) |
| `lo_tools` | av | Startalternativer – Også det som ikke er i biblioteket ditt. Refunderte spill og verktøy etterlater ofte startalternativene sine. Steam oppgir bare nummeret deres her. (3.5.0) |
| `lo_keep` | 365 | Startalternativer – Ta vare på endringene i … dager (0 = for alltid) [0–3650] (3.5.0) |
| `lo_backups` | 10 | Startalternativer – Kopier av Steams fil [1–50]. En lages før hver skriving. Den eldste forsvinner når det blir flere. (3.5.0) |
| `lo_desktop` | på | Startalternativer – Melding på denne PC-en (3.5.0) |
| `lo_templates` | `["-novid -nojoy", "-windowed -noborder", "gamemoderun %command%"]` | Startalternativer – Lagre som mal (3.5.0) |
| `players_on` | på | Spillertall – Se etter av seg selv. Steam svarer for ett spill per spørsmål. Et stort bibliotek spørres derfor om i håndfuller fordelt over dagen, uten nøkkel eller innlogging. (3.5.2) |
| `players_hours` | 24 | Spillertall – Se etter hver … time [3–336] (3.5.2) |
| `players_tell` | `none` | Spillertall – Send en melding: `none` = Aldri / `wake` = Når et spill våkner / `fall` = Når et spill sovner / `both` = Begge (3.5.2) |
| `players_order` | `most` | Spillertall – Rekkefølge i listen: `most` = Flest spillere først / `least` = Færrest spillere først / `change` = Størst forskjell først / `name` = Etter navn / `hours` = Mest spilt først (3.5.2) |
| `players_tiny` | 20 | Spillertall – Knapt noen: færre enn … spillere [2–1000] (3.5.2) |
| `players_big` | 10000 | Spillertall – Fullt hus: fra … spillere [100–1000000] (3.5.2) |
| `players_rise` | 200 | Spillertall – Våkner: minst … % flere enn vanlig [20–5000] (3.5.2) |
| `players_fall` | 70 | Spillertall – Sovner: minst … % færre enn vanlig [20–95] (3.5.2) |
| `players_least` | 50 | Spillertall – … og med minst så mange spillere [1–100000]. Fra én spiller til fire ville ellers vært et rush på 300 %. (3.5.2) |
| `players_days` | 14 | Spillertall – Vanlig er midten av de siste … dagene [3–60]. Programmet trenger tre egne dager før det kan si hva som er vanlig for et spill. (3.5.2) |
| `players_sure` | 3 | Spillertall – Gjelder bare når det fortsatt er slik etter … timer [0–72]. Klokken fire om morgenen er hvert spill stille. 0 = det første blikket gjelder. (3.5.2) |
| `players_played` | av | Spillertall – Bare spill jeg har spilt (3.5.2) |
| `players_apps` / `players_tools` / `players_demos` | av / av / av | Spillertall – Programmer også / Verktøy også / Demoer også (4.0.6) |
| `players_family` | på | Spillertall – Tell spill lånt fra Steam-familien (3.5.2) |
| `players_skip` | `[]` | Spillertall – Utelat disse spillene. AppID-er med komma imellom. De teller verken i listen eller i summene. (3.5.2) |
| `players_batch` | 200 | Spillertall – Spill per runde [20–2000]. En runde av seg selv spør om så mange spill, de neste følger 15 minutter senere. Knappen spør om alle. (3.5.2) |
| `players_pause` | 1.5 | Spillertall – Pause mellom to spørsmål, sekunder [0.5–30] (3.5.2) |
| `players_keep` | 60 | Spillertall – Behold tallene for hver dag i … dager [7–365] (3.5.2) |
| `players_desktop` | på | Spillertall – Melding på denne PC-en (3.5.2) |
| `players_phone` | på | Spillertall – Melding på telefonen (3.5.2) |
| `cl_on` | på | Spillagringer i Steam Cloud – Hold listen oppdatert. Trenger nettinnloggingen til gratispakkene og ett spørsmål til Steam hver gang. (3.5.3) |
| `cl_days` | 3 | Spillagringer i Steam Cloud – Se etter hver … dag [1–90] (3.5.3) |
| `cl_copy` | av | Spillagringer i Steam Cloud – Kopier nye og endrede filer av seg selv. Den første gangen kan dette ta en stund: hvert spill koster ett spørsmål, hver fil én nedlasting. (3.5.3) |
| `cl_dir` | `""` | Spillagringer i Steam Cloud – Mappe for kopiene. Tomt = «Steam-Cloud» i dokumentene dine. Hvert spill får sin egen mappe. (3.5.3) |
| `cl_scope` | `all` | Spillagringer i Steam Cloud – Hvilke spill: `all` = Alle med filer i skyen / `only` = Bare dem i listen / `except` = Alle unntatt dem i listen / `absent` = Bare spill som ikke er installert på denne PC-en (3.5.3) |
| `cl_games` | `[]` | Spillagringer i Steam Cloud – Liste over spill (AppID-er). Tall med komma imellom, for eksempel 620, 440. AppID-en står i adressen til butikksiden. (3.5.3) |
| `cl_hidden` | av | Spillagringer i Steam Cloud – Kopier også filene til skjulte spill. Navnet deres ville da stå på en mappe der alle kan se det. (3.5.3) |
| `cl_keep` | 3 | Spillagringer i Steam Cloud – Eldre versjoner av hver fil som beholdes [0–50]. De ligger i mappen «_old» til spillet. 0 = den nye versjonen erstatter den gamle. (3.5.3) |
| `cl_recheck` | 14 | Spillagringer i Steam Cloud – Se i alle spill på nytt etter … dager [1–365]. Steams liste viser bare antallet og den avrundede størrelsen. En fil som er endret uten å vokse, blir funnet på denne måten. (3.5.3) |
| `cl_file_mb` | 500 | Spillagringer i Steam Cloud – Utelat filer som er større enn … MB [1–10000] (3.5.3) |
| `cl_free_mb` | 1000 | Spillagringer i Steam Cloud – La minst … MB være ledig på disken (0 = ikke kontroller) [0–1000000] (3.5.3) |
| `cl_pause` | 1 | Spillagringer i Steam Cloud – Pause mellom to spørsmål, sekunder [0.5–30] (3.5.3) |
| `cl_order` | `size` | Spillagringer i Steam Cloud – Rekkefølge i listen: `size` = Størst først / `name` = Etter navn / `files` = Flest filer først / `copied` = Sist kopiert først (3.5.3) |
| `cl_tell` | `trouble` | Spillagringer i Steam Cloud – Meldinger om kopierte filer: `trouble` = Bare når noe gikk galt / `all` = Hver gang noe ble kopiert / `none` = Aldri (3.5.3) |
| `cl_desktop` | på | Spillagringer i Steam Cloud – Melding på denne PC-en (3.5.3) |
| `cl_phone` | på | Spillagringer i Steam Cloud – Melding på telefonen (3.5.3) |
| `jot_tell` | `none` | Spillnotater – Minn meg på det: `none` = Aldri / `start` = Når et spill starter / `stop` = Når et spill slutter / `both` = Begge. Når et spill starter, vises notatet til det, på slutten blir du spurt hvor du sluttet. Spill dette programmet idler, teller ikke. (3.5.5) |
| `jot_scale` | `stars` | Spillnotater – Vurderinger som: `stars` = Fem stjerner, med halve / `ten` = 1 til 10 / `hundred` = 1 til 100 (3.5.5) |
| `jot_order` | `changed` | Spillnotater – Rekkefølge i listen: `changed` = Sist endret først / `name` = Etter navn / `rating` = Beste vurdering først / `hours` = Mest spilt først (3.5.5) |
| `jot_pinned` | av | Spillnotater – Minn meg bare på festede spill (3.5.5) |
| `jot_known` | av | Spillnotater – Spør på slutten bare når spillet allerede har et notat (3.5.5) |
| `jot_after` | 10 | Spillnotater – Spør først etter så mange minutters spilling [0–600] (3.5.5) |
| `jot_again` | 60 | Spillnotater – Vis det samme notatet igjen tidligst etter … minutter [0–1440] (3.5.5) |
| `jot_show` | 300 | Spillnotater – Tegn fra notatet i en melding [20–1000] (3.5.5) |
| `jot_never` | `[]` | Spillnotater – Minn meg aldri på disse spillene (AppID-er med komma imellom) (3.5.5) |
| `jot_desktop` | på | Spillnotater – Melding på denne PC-en (3.5.5) |
| `jot_phone` | av | Spillnotater – Melding på telefonen. Meldingen nevner spillet og sier at det finnes et notat. Det du skrev, står ikke i den. (3.5.5) |
| `shops_on` | av | Spill fra andre butikker – Les listene av seg selv. Trengs bare for meldinger. Uten det leses filene når du åpner siden. (3.5.6) |
| `shops_hours` | 24 | Spill fra andre butikker – Se etter hver … time [1–336] (3.5.6) |
| `shops_tell` | `none` | Spill fra andre butikker – Send en melding: `none` = Aldri / `double` = Når jeg eier et spill to ganger / `wish` = Når jeg allerede eier et ønske et annet sted / `both` = Begge (3.5.6) |
| `shops_order` | `name` | Spill fra andre butikker – Rekkefølge i listen: `name` = Etter navn / `shop` = Etter butikk / `hours` = Mest spilt først (3.5.6) |
| `shops_epic` | på | Spill fra andre butikker – Epic Games Launcher. Kjenner de installerte spillene dine, og vanligvis resten av Epic-biblioteket ditt også. (3.5.6) |
| `shops_galaxy` | på | Spill fra andre butikker – GOG Galaxy (3.5.6) |
| `shops_linked` | på | Spill fra andre butikker – Også det som er koblet til GOG Galaxy. Har du koblet Epic, Xbox, Ubisoft eller andre til Galaxy, kommer spillene deres også i listen. Steam er utelatt. (3.5.6) |
| `shops_heroic` | på | Spill fra andre butikker – Heroic Games Launcher. Kjenner Epic, GOG og Amazon, også på Linux og Mac. (3.5.6) |
| `shops_amazon` | på | Spill fra andre butikker – Amazon Games (3.5.6) |
| `shops_loose` | på | Spill fra andre butikker – Se bort fra utgaven ved sammenligning. «Ultimate Edition» eller «GOTY» bak et navn teller ikke. Slike treff merkes med «sannsynligvis». Remastere forblir egne spill. (3.5.6) |
| `shops_family` | av | Spill fra andre butikker – Tell spill lånt fra Steam-familien (3.5.6) |
| `shops_wishes` | på | Spill fra andre butikker – Sammenlign med Steam-ønskelisten min. Bruker ønskelisten slik dette programmet sist leste den, så Steam spørres ikke om dette. (3.5.6) |
| `shops_apart` | `[]` | Spill fra andre butikker – Sammenlign aldri disse spillene. Navn med komma imellom, for spill som bare tilfeldigvis har samme navn. Et høyreklikk i listen gjør det samme. (3.5.6) |
| `shops_desktop` | på | Spill fra andre butikker – Melding på denne PC-en (3.5.6) |
| `shops_phone` | på | Spill fra andre butikker – Melding på telefonen (3.5.6) |
| `comp_on` | på | Programmer til spillene dine – Start og lukk programmene av seg selv. Av: ingenting starter lenger. Det som er åpent akkurat nå, lukkes fortsatt etter spillet. (3.5.8) |
| `comp_linger` | 15 | Programmer til spillene dine – Vent etter spillet (sekunder) [0–600]. Et spill som krasjer eller starter igjen innen denne tiden, lukker ikke programmene. (3.5.8) |
| `comp_grace` | 10 | Programmer til spillene dine – Tid til å lukke (sekunder) [1–120]. Deretter regnes det som ikke lukket. Med makt bare der du har valgt det for programmet. (3.5.8) |
| `comp_keep` | 100 | Programmer til spillene dine – Oppføringer i historikken (0 = ingen) [0–1000] (3.5.8) |
| `comp_tell` | `trouble` | Programmer til spillene dine – Send en melding: `none` = Aldri / `trouble` = Bare når noe går galt / `all` = Hver start og hver slutt (3.5.8) |
| `comp_never` | `[]` | Programmer til spillene dine – Spill som aldri starter et program (AppID-er med komma imellom) (3.5.8) |
| `comp_desktop` | på | Programmer til spillene dine – Melding på denne PC-en (3.5.8) |
| `comp_phone` | av | Programmer til spillene dine – Melding på telefonen (3.5.8) |
| `mods_on` | på | Workshop-modder – Følg med på moddene mine. Ett spørsmål til Steam per 100 modder, uten nøkkel og uten innlogging. (3.5.9) |
| `mods_hours` | 12 | Workshop-modder – Se etter hver … time [1–336] (3.5.9) |
| `mods_fresh` | 14 | Workshop-modder – Regnes som nylig oppdatert i … dager [1–365] (3.5.9) |
| `mods_sure` | 6 | Workshop-modder – Meld en forsvunnet modd først etter … timer [0–72]. Innen da må et nytt blikk si det samme. Noen skapere skjuler bare en modd en liten stund mens de jobber med den. (3.5.9) |
| `mods_skip` | `[]` | Workshop-modder – Utelat moddene til disse spillene. Tall med komma imellom, for eksempel 620, 440. AppID-en står i adressen til butikksiden. (3.5.9) |
| `mods_copy` | av | Workshop-modder – Kopier nye og endrede modder av seg selv. Trenger like mye plass en gang til som moddene selv. Listen viser hvor mye det er. (3.5.9) |
| `mods_dir` | `` | Workshop-modder – Mappe for kopiene. Tomt = «Steam-Workshop» i dokumentene dine. I den en mappe for hvert spill, og i den en for hver modd. (3.5.9) |
| `mods_scope` | `all` | Workshop-modder – Kopier moddene til hvilke spill: `all` = Alle spill med modder / `only` = Bare dem i listen / `except` = Alle unntatt dem i listen (3.5.9) |
| `mods_games` | `[]` | Workshop-modder – Liste over spill (AppID-er). Tall med komma imellom, for eksempel 620, 440. AppID-en står i adressen til butikksiden. (3.5.9) |
| `mods_gone_only` | av | Workshop-modder – Kopier bare modder som er forsvunnet. Sparer mye plass, men Steam kan være raskere og slette filene før programmet merker det. (3.5.9) |
| `mods_hidden` | av | Workshop-modder – Kopier også moddene til skjulte spill. Navnet deres ville da stå på en mappe der alle kan se det. (3.5.9) |
| `mods_keep` | 1 | Workshop-modder – Eldre versjoner som beholdes av hver modd [0–20]. De ligger i mappen «_old» hos spillet: veien tilbake når en oppdatering ødelegger spillagringen din. 0 = den nye versjonen erstatter den gamle. (3.5.9) |
| `mods_item_mb` | 5000 | Workshop-modder – Utelat modder over … MB [1–200000] (3.5.9) |
| `mods_free_mb` | 5000 | Workshop-modder – La minst … MB være ledig på disken (0 = ikke kontroller) [0–1000000] (3.5.9) |
| `mods_order` | `state` | Workshop-modder – Rekkefølge i listen: `state` = Det som trenger oppmerksomhet, først / `changed` = Sist endret først / `name` = Etter navn / `game` = Etter spill / `size` = Størst først (3.5.9) |
| `mods_tell` | `none` | Workshop-modder – Meldinger om modder: `none` = Aldri / `gone` = Bare når en er forsvunnet / `update` = Bare om oppdateringer / `both` = Om begge deler (3.5.9) |
| `mods_desktop` | på | Workshop-modder – Melding på denne PC-en (3.5.9) |
| `mods_phone` | på | Workshop-modder – Melding på telefonen (3.5.9) |
| `dl_on` | på | Steam-nedlastinger – Hold øye med Steams nedlastinger. Leser det Steam uansett skriver på denne PC-en, og fører en liste over det som er blitt ferdig. Steam spørres ikke om noe på nettet til dette. (3.4.6) |
| `dl_yield` | av | Steam-nedlastinger – Idlingen gjør plass for nedlastinger. Bare når Steam holder en nedlasting tilbake fordi noe idles. Spilletid, prestasjoner og samlekort tar pause til alt er lastet ned, og fortsetter så av seg selv. Hvis du tillater nedlastinger under spilling i Steam, trengs ikke dette. (3.4.6) |
| `dl_power` | `wait` | Steam-nedlastinger – Nedlastinger og PC-ens hvilemodus: `off` = Har ingenting med hverandre å gjøre / `wait` = PC-en holder seg våken til alt er lastet ned (anbefales) / `alone` = … og nedlastinger alene kan slå den av etterpå. Hva som skjer til slutt, bestemmer du under «PC-ens hvilemodus»; så lenge ingenting er valgt der, holder PC-en seg bare våken. Nedlastinger du har satt på pause, eller som Steam har planlagt til senere, teller ikke. (3.4.6) |
| `dl_tell` | `none` | Steam-nedlastinger – Si fra når noe er ferdig: `none` = Aldri / `each` = Hvert spill / `all` = Én gang, når alt er på plass (3.4.6) |
| `dl_held` | av | Steam-nedlastinger – Si fra når Steam holder en nedlasting tilbake (3.4.6) |
| `dl_unit` | `bytes` | Steam-nedlastinger – Vis hastigheten i: `bytes` = MB/s / `bits` = Mbit/s (3.4.6) |
| `dl_held_after` | 10 | Steam-nedlastinger – Gjør noe når den har vært holdt tilbake i … minutter [1–1440] (3.4.6) |
| `dl_yield_max` | 120 | Steam-nedlastinger – Gjør plass i høyst … minutter [5–1440]. Deretter fortsetter idlingen, og den gjør plass igjen bare for en annen nedlasting. Hvis ingenting lastes ned selv om den gjorde plass, fortsetter den etter 15 minutter. (3.4.6) |
| `dl_yield_from` | 0 | Steam-nedlastinger – Gjør plass bare fra kl [0–23] (3.4.6) |
| `dl_yield_to` | 0 | Steam-nedlastinger – … til kl [0–23]. Samme klokkeslett to ganger betyr hele dagen. (3.4.6) |
| `dl_every` | 15 | Steam-nedlastinger – Mens noe er åpent: se etter hvert … sekund [5–600] (3.4.6) |
| `dl_calm` | 60 | Steam-nedlastinger – Ellers: se etter hvert … sekund [10–3600] (3.4.6) |
| `dl_min_mb` | 0 | Steam-nedlastinger – Si fra først fra … MB [0–1000000] (3.4.6) |
| `dl_tools` | av | Steam-nedlastinger – Tell Steams egne verktøy (Proton, redistribuerbare) (3.4.6) |
| `dl_never` | `[]` | Steam-nedlastinger – Ignorer disse spillene. AppID-er skilt med komma. Verken vist eller meldt, og idlingen gjør ikke plass for dem. (3.4.6) |
| `dl_keep` | 365 | Steam-nedlastinger – Behold listen i … dager (0 = for alltid) [0–3650] (3.4.6) |
| `dl_desktop` | på | Steam-nedlastinger – Melding på denne PC-en (3.4.6) |
| `dl_phone` | på | Steam-nedlastinger – Melding på telefonen (3.4.6) |
| `savegame_ludusavi`, `savegame_ludusavi_scope`, `_save` / `_config` / `_untagged` / `_other_os` / `_proton` / `_registry` / `_cloud`, `_max_files` / `_max_mb`, `_extra_roots`, `_url` | true, library, true/true/true/false/true/true/true, 20000/4096, [], "" | spillagringer (Ludusavi, 1.3.9) |
| `savegame_nonsteam` | true | Se også etter lagringene deres (anbefales) (2.5.5) |
| `savegame_nonsteam_shortcuts` | true | Spill du selv har lagt til i Steam (2.5.5) |
| `savegame_nonsteam_hidden` | true | Også de som er skjult i Steam (2.5.5) |
| `savegame_nonsteam_unknown` | true | List dem opp også når ikke noe lagringssted er kjent (2.5.5) |
| `savegame_nonsteam_match` | mappe | Finn i databasen (2.5.5) |
| `savegame_nonsteam_steam_places` | false | Kontroller også steder som bare er ment for Steam-versjonen (2.5.5) |
| `savegame_nonsteam_folders` | [] | Mapper med andre spill (med ; imellom) (2.5.5) |
| `savegame_own_games` | [] | Egne spill (2.5.5) |
| `savegame_registry_machine` | true | Også nøkler for alle brukere av PC-en (å gjenopprette dem krever administratorrettigheter) (2.5.5) |
| `savegame_registry_mode` | slå sammen | Ved gjenoppretting (2.5.5) |
| `savegame_registry_max_kb` | 10240 | Sikkerhetsbrems – høyst KB per spill (2.5.5) |
| `save_editor_backup` / `_backup_keep` / `_full_backup`, `_confirm`, `_keep_types`, `_check_changed`, `_decompress`, `_hex_fallback`, `_max_mb`, `_sqlite_rows`, `_case` / `_regex` / `_keys` / `_values` / `_whole`, `_hex_width`, `_endian`, `_json_indent`, `_encoding`, `_registry`, `_list_all`, `_format_map` | true / 20 / false, true, true, true, true, true, 64, 5000, false/false/true/true/false, 16, little, auto, auto, true, false, "" | redigering av spillagringer (1.4.1) |
| `savetab_show`, `_autoscan`, `_extra`, `_backups`, `_sort`, `_double` | all, true, true, true, name, edit | 💾 Spillagringer (1.4.7) |
| `cheats_prefer`, `_only_library`, `_confirm`, `_verify`, `_clamp`, `_check_running`, `_group_digits`, `_mod_updates`, `_own_file` | true, false, true, true, true, true, true, true, "" | Spillagringer i klartekst, juksemeny og modder (1.5.7) |
| `collections_rules` / `collections_prefix` | `tag`, `playtime` / `SIA · ` | rydd i samlingene |
| `collections_auto_rules` | [] | egne automatiske regler for samlinger (1.5.3) |
| `collections_min_size` | 2 | minste samling for de innebygde reglene (1.5.3) |
| `store_search_facts_limit` | 200 | spill det spørres om per klikk på «Last inn gjennomspillingstider og ProtonDB» i butikksøket (1.9.0) |
| `proton_cache_days` | 30 | dager til ProtonDB spørres igjen om et spill (1.9.0) |
| `proton_pause_ms` | 300 | pause mellom to spørsmål til ProtonDB i millisekunder (1.9.0) |
| `bundles_auto` | på | Oppdater automatisk når listen er for gammel (2.1.1) |
| `bundles_cache_hours` | 24 | For gammel etter (timer) (2.1.1) |
| `bundles_full_days` | 14 | Se gjennom alle numre på nytt etter (dager) (2.1.1) |
| `bundles_pause_ms` | 500 | Pause mellom spørsmål (ms) (2.1.1) |
| `bundles_limit` | 5000 | Rader som vises, høyst (0 = alle, anbefalt 5000) (2.1.1) |
| `bundles_double` | butikk | Dobbeltklikk (2.1.1) |
| `cart_max_items` | 50 | Høyst per klikk (2.1.1) |
| `cart_batch` | 10 | Sendes sammen (2.1.1) |
| `cart_pause_ms` | 1000 | Pause mellom to porsjoner (ms) (2.1.1) |
| `cart_confirm` | på | Vis listen med dagens priser først (2.1.1) |
| `cart_warn_total` | 50 | Spør en gang til over (€, 0 = aldri) (2.1.1) |
| `cart_unmark` | på | Fjern merkingen etterpå (2.1.1) |
| `cart_open` | nettleser | Etterpå (2.1.1) |
| `pkgs_on` | av | Hurtigbufre hele pakkekatalogen (2.1.9) |
| `pkgs_scope` | skjult | Hvor mye (2.1.9) |
| `pkgs_stream` | på | Oppdater endrede pakker fra Steams endringsliste (2.1.9) |
| `pkgs_minutes` | 5 | Se på endringslisten hvert (minutt) (2.1.9) |
| `pkgs_full_days` | 30 | Gå gjennom alt på nytt etter (dager) (2.1.9) |
| `pkgs_recent` | 100000 | Nyeste pakkenumre i den korte omgangen (2.1.9) |
| `pkgs_pause_ms` | 500 | Pause mellom spørsmål (ms) (2.1.9) |
| `pkgs_single` | av | Vis også pakker med et enkelt spill i pakkesøket (2.1.9) |
| `mkt_on` | av | Ta vare på hele Steam-markedet i hurtigbufferen (2.3.8) |
| `mkt_scope` | alle | Hva som lastes inn (2.3.8) |
| `mkt_auto` | på | Oppdater automatisk (2.3.8) |
| `mkt_days` | 7 | Oppdater hver (dager) (2.3.8) |
| `mkt_pause` | 5 | Pause mellom to spørsmål (sekunder) (2.3.8) |
| `mkt_rest_minutes` | 5 | Pause etter «for mange forespørsler» (minutter, dobles hver gang) (2.3.8) |
| `mkt_only` | "" | Bare disse spillene (AppID-er) (2.3.8) |
| `mkt_skip` | "" | Utelat disse spillene (AppID-er) (2.3.8) |
| `mkt_points` | 60 | Tidligere priser som beholdes per gjenstand (2.3.8) |
| `mkt_results` | 1000 | Flest treff et søk viser (2.3.8) |
| `mkt_convert` | på | Regn om prisene til min valuta (2.3.8) |
| `mh_on` | av | Last inn prishistorikken til hver gjenstand (2.4.4) |
| `mh_scope` | alle | Hva som lastes inn (2.4.4) |
| `mh_own_first` | på | Mine egne gjenstander før alt annet (2.4.4) |
| `mh_order` | tilbud | Hva som kommer først (2.4.4) |
| `mh_days` | 0 | Spør Steam om en historikk igjen (2.4.4) |
| `mh_keep_days` | 0 | Hvor mye historikk som beholdes (2.4.4) |
| `mh_min_offers` | 0 | Bare gjenstander med minst så mange tilbud (2.4.4) |
| `mh_min_price` | 0.0 | Bare gjenstander fra denne prisen (amerikanske dollar) (2.4.4) |
| `mh_only` | "" | Bare disse spillene (AppID-er) (2.4.4) |
| `mh_skip` | "" | Utelat disse spillene (AppID-er) (2.4.4) |
| `mh_pause` | 8 | Pause mellom to spørsmål (sekunder) (2.4.4) |
| `mh_adapt` | på | Gå saktere av seg selv etter «for mange forespørsler» (2.4.4) |
| `mh_rest_minutes` | 5 | Pause etter «for mange forespørsler» (minutter, dobles hver gang) (2.4.4) |
| `mh_cap_gb` | 10 | Denne filen kan vokse til høyst (GB) (2.4.4) |
| `mh_min_free_gb` | 5 | La alltid så mye være ledig på disken (GB) (2.4.4) |
| `swap_need` | mangler | Bytt kort – Du får (2.6.5) |
| `swap_fair` | mangler | Bytt kort – Den andre personen får (2.6.5) |
| `swap_keep` | 1 | Bytt kort – Hvor mange av hvert kort du beholder (2.6.5) |
| `swap_max` | 20 | Bytt kort – Høyst så mange bytter per tilbud (0 = alle) (2.6.5) |
| `swap_foil` | på | Bytt kort – Bytt også foliekort (folie bare mot folie) (2.6.5) |
| `swap_skip_full` | på | Bytt kort – Utelat merker som allerede er på høyeste nivå (2.6.5) |
| `swap_keep_theirs` | 1 | Bytt kort – Hvor mange av hvert kort den andre personen beholder (2.6.5) |
| `swap_max_loss` | 0.0 | Bytt kort – Kortet ditt kan være verdt høyst så mye mer (0 = uansett) (2.6.5) |
| `swap_skip_games` | – | Bytt kort – Hopp over disse spillene (AppID-er) (2.6.5) |
| `swap_remember_days` | 3 | Bytt kort – Legg kortene i et åpnet tilbud til side i så mange dager (0 = nei) (2.6.5) |
| `swap_most` | 50 | Bytt kort – Høyst så mange personer per søk (0 = alle) (2.6.5) |
| `swap_pause` | 8 | Bytt kort – Pause mellom to spørsmål (sekunder) (2.6.5) |
| `swap_login` | av | Bytt kort – Les med din egen innlogging (viser også lagre som bare er åpne for venner) (2.6.5) |
| `swap_fill` | på | Bytt kort – Nevn kortene i lenken til byttesiden (2.6.5) |
| `swap_only` | av | Bytt kort – Vis bare personer med bytter som passer (2.6.5) |
| `swap_hours` | 12 | Bytt kort – Kortene til venner regnes som ferske i så mange timer (2.6.5) |
| `swap_people` | [] | Bytt kort – Legg til person (2.6.5) |
| `swap_hidden` | [] | Bytt kort – Spør aldri denne personen (2.6.5) |
| `buy_goal` | `set` | Kjøp kort som mangler – Mål: `set` = fullfør hvert sett én gang / `level` = opp til valgt merkenivå (4.0.1) |
| `buy_level` | 5 | Kjøp kort som mangler – Samle kort opp til dette merkenivået [1–5] (3.2.7) |
| `buy_foil` | av | Kjøp kort som mangler – Også foliemerker (dyrt) (3.2.7) |
| `buy_min_have` | 1 | Kjøp kort som mangler – Bare sett med minst så mange forskjellige kort (0 = også sett du aldri har begynt på) [0–20] (3.2.7) |
| `buy_min_share` | 0 | Kjøp kort som mangler – Bare sett som er fullført til minst denne prosenten [0–100] (3.2.7) |
| `buy_min_hours` | 0 | Kjøp kort som mangler – Bare spill med minst så mange timer [0–100000] (3.2.7) |
| `buy_max_sets` | 10 | Kjøp kort som mangler – Så mange sett i én omgang (0 = alle) [0–500] (3.2.7) |
| `buy_order` | `fewest` | Kjøp kort som mangler – Hvilke sett som kommer først: `fewest` = færrest kort som mangler / `cheap` = billigste / `played` = mest spilt først / `name` = etter navn (3.2.7) |
| `buy_max_card` | 0 | Kjøp kort som mangler – Utelat sett med et kort som er dyrere enn dette (0 = ingen grense) [0–1000] (3.2.7) |
| `buy_max_set` | 0 | Kjøp kort som mangler – Utelat sett som koster mer enn dette til sammen (0 = ingen grense) [0–10000] (3.2.7) |
| `buy_budget` | 0 | Kjøp kort som mangler – Ikke gå over dette beløpet i én omgang (0 = ingen grense) [0–100000] (3.2.7) |
| `buy_skip_drops` | av | Kjøp kort som mangler – Utelat spill som fortsatt slipper kort gratis (3.2.7) |
| `buy_skip_games` | – | Kjøp kort som mangler – Hopp over disse spillene (AppID-er) (3.2.7) |
| `buy_again_days` | 1 | Kjøp kort som mangler – Ikke foreslå et sett igjen før så mange dager etter at det ble åpnet hos Steam [0–60] (3.2.7) |
| `buy_per_page` | 15 | Kjøp kort som mangler – Forskjellige kort på én Steam-side [1–100] (3.2.7) |
| `buy_open` | på | Kjøp kort som mangler – Les det som er for gammelt, når siden åpnes (3.2.7) |
| `buy_pause` | 3 | Kjøp kort som mangler – Pause mellom to spørsmål (sekunder) [1–60] (3.2.7) |
| `buy_hours` | 6 | Kjøp kort som mangler – Kort og priser regnes som ferske i så mange timer [1–720] (3.2.7) |
| `buy_all` | på | Kjøp kort som mangler – Les inn prisene på alle sett som passer i bakgrunnen, litt etter litt (3.9.8) |
| `buy_all_pause` | 8 | Kjøp kort som mangler – Pause mellom to spørsmål i bakgrunnen (sekunder) [3–120] (3.9.8) |
| `buy_all_days` | 7 | Kjøp kort som mangler – Les inn priser i bakgrunnen igjen etter så mange dager [1–90] (3.9.8) |
| `fc_by` | `total` | Sammenlign med venner – Plassene teller: `total` = alle timer / `recent` = de siste to ukene (3.1.2) |
| `fc_view` | `friends` | Sammenlign med venner – Vis først: `friends` = Venner / `together` = Én venn / `games` = Spill for spill (3.1.2) |
| `fc_open` | på | Sammenlign med venner – Les det som er for gammelt, når siden åpnes (3.1.2) |
| `fc_free` | på | Sammenlign med venner – Tell gratisspill som er spilt (3.1.2) |
| `fc_private` | på | Sammenlign med venner – Vis også venner uten synlige timer (3.1.2) |
| `fc_played` | av | Sammenlign med venner – Bare spill begge har spilt (3.1.2) |
| `fc_min_hours` | 0 | Sammenlign med venner – Spill: bare fra så mange timer (0 = alle) [0–10000] (3.1.2) |
| `fc_skip_games` | – | Sammenlign med venner – Hopp over disse spillene (AppID-er) (3.1.2) |
| `fc_most` | 0 | Sammenlign med venner – Høyst så mange venner i én omgang (0 = alle) [0–2000] (3.1.2) |
| `fc_pause` | 1 | Sammenlign med venner – Pause mellom to spørsmål (sekunder) [0–60] (3.1.2) |
| `fc_hours` | 24 | Sammenlign med venner – Venners timer regnes som ferske i så mange timer [1–720] (3.1.2) |
| `fc_hidden` | [] | Sammenlign med venner – Spør aldri denne personen (3.1.2) |
| `ng_kind` | `any` | Spillkveld – Hva det kan: `any` = Alle flerspillerspill / `online` = På nettet / `coop` = Sammen (samarbeid) / `versus` = Mot hverandre / `couch` = På én sofa / `lan` = I et lokalt nettverk (3.6.7) |
| `ng_show` | `any` | Spillkveld – Hvem som har det: `any` = Alt som virker / `all` = Alle har det / `share` = Ett eksemplar er nok / `buy` = Noen mangler det (3.6.7) |
| `ng_sort` | `played` | Spillkveld – Rekkefølge: `played` = Flest timer sammen / `fresh` = Knapt spilte først / `liked` = Beste anmeldelser først / `name` = Etter navn / `price` = Billigste først (3.6.7) |
| `ng_played` | `any` | Spillkveld – Spilt så langt: `any` = Nye og kjente / `new` = Nytt for alle / `known` = Alle kjenner det (3.6.7) |
| `ng_missing` | 1 | Spillkveld – Foreslå kjøp når høyst så mange mangler spillet (0 = aldri) [0–10] (3.6.7) |
| `ng_price` | 0 | Spillkveld – Foreslå kjøp opptil denne prisen per person (0 = alle priser) [0–500] (3.6.7) |
| `ng_reviews` | 0 | Spillkveld – Anmeldelser: minst så mange prosent positive (0 = alle) [0–100] (3.6.7) |
| `ng_share` | på | Spillkveld – Tell med spill med Remote Play Together, der ett eksemplar er nok (3.6.7) |
| `ng_free` | på | Spillkveld – Vis gratisspill som noen fortsatt må legge til (3.6.7) |
| `ng_most` | 2000 | Spillkveld – Spør butikken om høyst så mange spill [100–20000] (3.6.7) |
| `ng_open` | på | Spillkveld – Les det som mangler, så snart gruppen endres (3.6.7) |
| `ng_names` | på | Spillkveld – Skriv i den kopierte teksten hvem som mangler et spill (3.6.7) |
| `ng_skip` | – | Spillkveld – Hopp over disse spillene (AppID-er) (3.6.7) |
| `ng_hours` | 24 | Spillkveld – Det butikken svarte, gjelder i så mange timer [1–168] (3.6.7) |
| `fa_by` | `unlocked` | Sammenlign prestasjoner – Plassene teller: `unlocked` = prestasjoner låst opp / `perfect` = spill på 100 % / `average` = gjennomsnittlig fullføring (3.2.6) |
| `fa_view` | `friends` | Sammenlign prestasjoner – Vis først: `friends` = Venner / `together` = Én venn / `games` = Spill for spill (3.2.6) |
| `fa_show` | `all` | Sammenlign prestasjoner – Vis fra én venn: `all` = alle spill / `theirs` = vennen din har flere / `mine` = du har flere (3.2.6) |
| `fa_open` | på | Sammenlign prestasjoner – Les det som er for gammelt, når siden åpnes (3.2.6) |
| `fa_secret` | av | Sammenlign prestasjoner – Vis teksten til skjulte prestasjoner (3.2.6) |
| `fa_started` | av | Sammenlign prestasjoner – Bare spill begge har begynt på (3.2.6) |
| `fa_min_total` | 0 | Sammenlign prestasjoner – Spill: bare fra så mange prestasjoner (0 = alle) [0–5000] (3.2.6) |
| `fa_unplayed` | av | Sammenlign prestasjoner – Spør også om spill uten spilletid (flere spørsmål til Steam) (3.2.6) |
| `fa_most` | 0 | Sammenlign prestasjoner – Høyst så mange venner i én omgang (0 = alle) [0–2000] (3.2.6) |
| `fa_pause` | 1 | Sammenlign prestasjoner – Pause mellom to spørsmål (sekunder) [0–60] (3.2.6) |
| `fa_single` | 50 | Sammenlign prestasjoner – Hvis Steam bare svarer spill for spill: spør om høyst så mange spill per venn (0 = ingen) [0–500] (3.2.6) |
| `fa_hours` | 72 | Sammenlign prestasjoner – Venners prestasjoner regnes som ferske i så mange timer [1–720] (3.2.6) |
| `boom_timer_seconds` | 120 | Selvdestruksjonsmodus – Sikkerhetstidtaker (sekunder, minst 120) (2.6.6) |
| `boom_what` | `idle` | Selvdestruksjonsmodus – Type selvdestruksjon. «På ordentlig» betyr: Steam starter spillet som om du hadde klikket på Spill. Programmer, verktøy og spill som fortsatt trenger en oppdatering, holdes utenfor, og det gjør også alt som beskyttelsene stenger ute. Spill som kjører gjennom en annen launcher, må du kanskje lukke selv. `idle` = Hele biblioteket idler / `real` = Alle installerte spill på ordentlig / `both` = Begge: de installerte på ordentlig, resten idler (3.0.2) |
| `boom_phone` | av | Selvdestruksjonsmodus – Telefoner får starte denne modusen. Av (anbefales): ingen telefon kan starte den, ikke engang en administratortelefon. Å stoppe virker alltid. Denne bryteren kan bare endres her på PC-en. (3.0.2) |
| `boom_real_pause` | 5.0 | Selvdestruksjonsmodus – Ekte spill: pause mellom to (sekunder) (3.0.2) |
| `boom_real_max` | 0 | Selvdestruksjonsmodus – Ekte spill: høyst (0 = alle) (3.0.2) |
| `boom_real_grace` | 10 | Selvdestruksjonsmodus – Ekte spill: tid til å lukke seg selv (sekunder) (3.0.2) |
| `boom_kinds` | game, free, app, tool, extra, family | Selvdestruksjonsmodus – Hva som starter (2.6.6) |
| `boom_excluded` | av | Selvdestruksjonsmodus – Start også utelukkede spill (2.6.6) |
| `boom_wave` | 10 | Selvdestruksjonsmodus – Spill per bølge (2.6.6) |
| `boom_wave_pause` | 1.0 | Selvdestruksjonsmodus – Pause mellom to bølger (sekunder) (2.6.6) |
| `boom_minutes` | 0 | Selvdestruksjonsmodus – Avslutt etter (minutter, 0 = til jeg stopper det) (2.6.6) |
| `boom_min_free_mb` | 0 | Selvdestruksjonsmodus – Nødbrems: avslutt under (MB ledig minne, 0 = av) (2.6.6) |
| `boom_low_priority` | på | Selvdestruksjonsmodus – La Windows og loggen få prosessoren først (2.6.6) |
| `boom_resume` | på | Selvdestruksjonsmodus – Fortsett etterpå med det som kjørte før (2.6.6) |
| `boom_backup` | på | Selvdestruksjonsmodus – Sikkerhetskopier innstillinger og databaser før start (2.6.6) |
| `boom_beat_seconds` | 1.0 | Selvdestruksjonsmodus – Krasjlogg: noter tilstanden hvert (sekunder) (2.6.6) |
| `boom_keep_logs` | 10 | Selvdestruksjonsmodus – Krasjlogger som beholdes (2.6.6) |
| `mw_on` | på | Prisalarm – Kontroller prisene på følgelisten (anbefales) (2.6.1) |
| `mw_minutes` | 30 | Prisalarm – Kontroller hvert … minutt (2.6.1) |
| `mw_desktop` | på | Prisalarm – Melding på denne PC-en (2.6.1) |
| `mw_phone` | på | Prisalarm – Melding på telefonen (2.6.1) |
| `mw_quiet` | av | Prisalarm – Stilletid: ingen alarm i denne tiden (2.6.1) |
| `mw_quiet_from` | 22 | Prisalarm – Stille fra (time) (2.6.1) |
| `mw_quiet_to` | 8 | Prisalarm – Stille til (time) (2.6.1) |
| `mw_quiet_do` | senere | Prisalarm – Alarmer fra stilletiden (2.6.1) |
| `mw_new_drop` | 10 | Prisalarm – Si fra når den faller med … % (0 = nei) (2.6.1) |
| `mw_new_rise` | 0 | Prisalarm – Si fra når den stiger med … % (0 = nei) (2.6.1) |
| `mw_new_days` | 7 | Prisalarm – Endringen gjelder innenfor (2.6.1) |
| `mw_new_once` | av | Prisalarm – Meld bare én gang, slå deretter av (2.6.1) |
| `mw_source` | lavest | Prisalarm – Hvilken pris som gjelder (2.6.1) |
| `mw_confirm` | 1 | Prisalarm – Meld først etter så mange kontroller på rad (2.6.1) |
| `mw_rearm` | 3 | Prisalarm – Klar til å melde igjen når prisen har gått tilbake … % (2.6.1) |
| `mw_more` | 10 | Prisalarm – Meld igjen hvis prisen endrer seg … % til (0 = nei) (2.6.1) |
| `mw_repeat_hours` | 0 | Prisalarm – Minn meg på det hver … time så lenge det varer (0 = nei) (2.6.1) |
| `mw_min_sold` | 0 | Prisalarm – Meld bare hvis minst så mange ble solgt på 24 timer (2.6.1) |
| `mw_pause` | 8 | Prisalarm – Pause mellom to spørsmål (sekunder) (2.6.1) |
| `mw_adapt` | på | Prisalarm – Gå saktere av seg selv etter «for mange forespørsler» (2.6.1) |
| `mw_rest_minutes` | 5 | Prisalarm – Pause etter «for mange forespørsler» (minutter, dobles hver gang) (2.6.1) |
| `mw_log_most` | 200 | Prisalarm – Så mange tidligere alarmer beholdes (2.6.1) |
| `cleanup_steam_leftovers` | på | Steam-rester |

## Telefonfjernkontroll
| Nøkkel | Standard | Betydning |
|---|---|---|
| `remote_enabled` | av | på/av |
| `remote_port` | 8765 | port |
| `remote_address` (2.2.3) | – | Adresse i QR-koden; tom = den første (hjemmenettverket) |
| `remote_tls` | på | kryptering |
| `remote_cert_renew` / `remote_cert_every` / `remote_cert_unit` | `start` / 30 / `days` | fornyelse av sertifikatet |
| `remote_relay` (2.1.6) | av | Hjemme og på farten |
| `remote_relay_url` | – | Adressen til postkassen |
| `remote_relay_access` / `remote_relay_key` | – | De to nøklene til postkassen, lagret kryptert |
| `remote_relay_actions` | på | Styring også på farten (av: bare se) |
| `remote_relay_login` | på | Steam-innlogging også på farten |
| `remote_relay_log` | på | Vis loggen også på farten |
| `remote_phones` (2.5.7) | – | De sammenkoblede telefonene med nøklene og rettighetene sine, lagret kryptert |
| `remote_new_role` | `control` | Rettigheter for nylig sammenkoblede telefoner (`read`, `control`) |
| `remote_relay_admin` | på | Administratortelefoner får administrere telefoner også på farten |
| `remote_control_login` | på | Telefoner med «Styre» får også logge inn på Steam |
| `remote_control_settings` (2.9.8) | på | Telefoner med «Styre» får endre programmets innstillinger. Sider om tilgang, innlogginger og andre tjenester trenger alltid en administratortelefon. |
| `remote_sync_phones` (3.1.5) | på | Sammenkoblede telefoner som får endre innstillinger, deler innstillingene til denne PC-en |
| `remote_friends` (3.2.1) | `all` | Telefoner får se sammenligningen med venner: `all` = Alle sammenkoblede telefoner / `control` = Bare telefoner med «Styre» eller «Administrator» / `admin` = Bare administratortelefoner / `off` = Ingen telefon, bare denne PC-en. Navnene og timene til vennene dine går da fra denne PC-en til telefonen, alltid over den krypterte linjen. Telefonen lagrer ingenting av det. |
| `remote_friend_achievements` (3.2.6) | `same` | Telefoner får se sammenligningen av prestasjoner: `same` = Som for timene / `all` = Alle sammenkoblede telefoner / `control` = Bare telefoner med «Styre» eller «Administrator» / `admin` = Bare administratortelefoner / `off` = Ingen telefon, bare denne PC-en. Navnene på vennene dine og prestasjonene deres går da fra denne PC-en til telefonen, alltid over den krypterte linjen. Steam viser uansett begge deler til alle, og telefonen lagrer ingenting av det. |
| `remote_night` (3.6.7) | `same` | Telefoner får se spillkvelden: `same` = Som for timene / `all` = Alle sammenkoblede telefoner / `control` = Bare telefoner med «Styre» eller «Administrator» / `admin` = Bare administratortelefoner / `off` = Ingen telefon, bare denne PC-en. Navnene på vennene dine og hvilke spill de har, går da fra denne PC-en til telefonen, alltid over den krypterte linjen. Steam viser begge deler til alle uansett, og telefonen lagrer ingenting av det. |
| `remote_paid` (3.3.0) | `admin` | Hvilke telefoner som får se de betalte prisene: `all` = Alle sammenkoblede telefoner / `control` = Bare telefoner med «Styre» eller «Administrator» / `admin` = Bare administratortelefoner / `off` = Ingen telefon, bare denne PC-en. Hva du kjøpte og hva det kostet, går da fra denne PC-en til de telefonene, bare over den krypterte linjen. Ingen betalingsdata leses eller sendes. |
| `remote_wishes` (3.3.3) | `all` | Hvilke telefoner som får se ønskelisten: `all` = Alle sammenkoblede telefoner / `control` = Bare telefoner med «Styre» eller «Administrator» / `admin` = Bare administratortelefoner / `off` = Ingen telefon, bare denne PC-en. Listen, prisene og ønskene dine går da fra denne PC-en til de telefonene, bare over den krypterte linjen. For å endre et ønske trengs en telefon som får styre. |
| `remote_saves` (3.3.4) | `all` | Hvilke telefoner som får se kopiene av spillagringene: `all` = Alle sammenkoblede telefoner / `control` = Bare telefoner med «Styre» eller «Administrator» / `admin` = Bare administratortelefoner / `off` = Ingen telefon, bare denne PC-en. Bare navnene på spillene og dato og størrelse på sikkerhetskopiene går til de telefonene, aldri en fil. En telefon som får styre, kan også starte en sikkerhetskopiering. |
| `remote_level` (3.3.5) | `all` | Hvilke telefoner som får se Steam-nivået: `all` = Alle sammenkoblede telefoner / `control` = Bare telefoner med «Styre» eller «Administrator» / `admin` = Bare administratortelefoner / `off` = Ingen telefon, bare denne PC-en. Nivået ditt, XP-en din og merkene på den billigste veien går til de telefonene. En telefon som får styre, kan også få PC-en til å spørre Steam igjen. |
| `remote_steam_check` (3.3.7) | `all` | Telefoner får se Steam-sjekken: `all` = Alle sammenkoblede telefoner / `control` = Bare telefoner med «Styre» eller «Administrator» / `admin` = Bare administratortelefoner / `off` = Ingen telefon, bare denne PC-en. Siden viser bare hvilke svar som er som ventet, aldri hva som står i dem. |
| `remote_shots` (3.3.8) | `all` | Hvilke telefoner som får se hvor mange skjermbilder det er: `all` = Alle sammenkoblede telefoner / `control` = Bare telefoner med «Styre» eller «Administrator» / `admin` = Bare administratortelefoner / `off` = Ingen telefon, bare denne PC-en. Bare navnene på spillene, antall, datoer og størrelser går til de telefonene. En telefon som får styre, kan også få nye bilder kopiert. |
| `remote_shot_pics` (3.3.8) | `off` | Hvilke telefoner som får se små utgaver av skjermbildene: `all` = Alle sammenkoblede telefoner / `control` = Bare telefoner med «Styre» eller «Administrator» / `admin` = Bare administratortelefoner / `off` = Ingen telefon, bare denne PC-en. Av til du slår det på, fordi skjermbilder kan vise chatter eller navn. Bare Steams lille forhåndsvisning sendes, omtrent 200 piksler bred, over den krypterte linjen, og bare når du åpner et spill i appen. Telefonen lagrer den ikke. |
| `remote_room` (3.4.0) | `all` | Hvem som ser diskene og de installerte spillene: `all` = Alle sammenkoblede telefoner / `control` = Bare telefoner med «Styre» eller «Administrator» / `admin` = Bare administratortelefoner / `off` = Ingen telefon, bare denne PC-en. Telefonen får kortnavnet på hver disk, den ledige plassen på den, og navnet, størrelsen, egne timer, siste spilling og alderen på spillagringskopien for hvert spill. Ingen mapper. Ingenting kan avinstalleres fra telefonen. |
| `remote_diary` (3.4.1) | `all` | Hvem som ser spilldagboken: `all` = Alle sammenkoblede telefoner / `control` = Bare telefoner med «Styre» eller «Administrator» / `admin` = Bare administratortelefoner / `off` = Ingen telefon, bare denne PC-en. Telefonen får vite når du spilte hvilket spill og hvor lenge, og de ekte timene i biblioteket ditt. Ingenting kan endres eller slettes fra telefonen. |
| `remote_trophies` (3.4.3) | `all` | Troféskap på telefoner: `all` = Alle sammenkoblede telefoner / `control` = Bare telefoner med «Styre» eller «Administrator» / `admin` = Bare administratortelefoner / `off` = Ingen telefon, bare denne PC-en. Telefonen får navnene på de sjeldneste prestasjonene dine med spillene deres, poengene og summene. Skjulte spill holdes utenfor. |
| `remote_pile` (3.4.4) | `all` | Hvem som ser skambunken: `all` = Alle sammenkoblede telefoner / `control` = Bare telefoner med «Styre» eller «Administrator» / `admin` = Bare administratortelefoner / `off` = Ingen telefon, bare denne PC-en. Telefonen får navnene på spillene dine med tilstanden deres, dine egne timer, gjennomspillingstiden og når du sist virkelig spilte. Den kan også sette tilstanden til et spill. |
| `remote_gone` (3.4.7) | `all` | Spill som ikke lenger er til salgs, på telefoner: `all` = Alle sammenkoblede telefoner / `control` = Bare telefoner med «Styre» eller «Administrator» / `admin` = Bare administratortelefoner / `off` = Ingen telefon, bare denne PC-en. Telefonen får navnene på disse spillene, siden når de er borte, og timene dine i dem, om du vil også dem fra ønskelisten. Skjulte spill holdes utenfor. |
| `remote_addons` (3.4.9) | `all` | DLC-er til spillene dine på telefoner: `all` = Alle sammenkoblede telefoner / `control` = Bare telefoner med «Styre» eller «Administrator» / `admin` = Bare administratortelefoner / `off` = Ingen telefon, bare denne PC-en. Telefonen får navn og pris på DLC-ene som mangler, og hvor mange DLC-er du har til hvert spill. Skjulte spill holdes utenfor. |
| `remote_launch` (3.5.0) | `control` | Startalternativer på telefoner: `all` = Alle sammenkoblede telefoner / `control` = Bare telefoner med «Styre» eller «Administrator» / `admin` = Bare administratortelefoner / `off` = Ingen telefon, bare denne PC-en. Bare til å lese: startalternativer kan starte hvilket som helst program, så de endres bare på PC-en. Passord og nøkler i dem er sladdet, skjulte spill holdes utenfor. |
| `remote_players` (3.5.2) | `all` | Spillertall på telefoner: `all` = Alle sammenkoblede telefoner / `control` = Bare telefoner med «Styre» eller «Administrator» / `admin` = Bare administratortelefoner / `off` = Ingen telefon, bare denne PC-en. Telefonen får navnene på spillene dine, hvor mange som spiller dem, og dine egne timer. Skjulte spill holdes utenfor. |
| `remote_cloud` (3.5.3) | `all` | Steam Cloud på telefoner: `all` = Alle sammenkoblede telefoner / `control` = Bare telefoner med «Styre» eller «Administrator» / `admin` = Bare administratortelefoner / `off` = Ingen telefon, bare denne PC-en. Telefoner ser spillene med antall og størrelse på filene, aldri filnavn eller innhold. Kopiene går alltid til PC-en. Skjulte spill holdes utenfor. |
| `remote_jotter` (3.5.5) | `control` | Spillnotater på telefoner: `all` = Alle sammenkoblede telefoner / `control` = Bare telefoner med «Styre» eller «Administrator» / `admin` = Bare administratortelefoner / `off` = Ingen telefon, bare denne PC-en. Telefonen får alt du har skrevet, vurderingene dine, tilstandene og timene dine, alltid kryptert. Den beholder ingenting av det. Telefoner som får styre, kan også skrive. Skjulte spill holdes utenfor. |
| `remote_shops` (3.5.6) | `all` | Spill fra andre butikker på telefoner: `all` = Alle sammenkoblede telefoner / `control` = Bare telefoner med «Styre» eller «Administrator» / `admin` = Bare administratortelefoner / `off` = Ingen telefon, bare denne PC-en. Telefonen får navnene, butikkene, om et spill er installert, timene dine og treffet på Steam. Den får aldri en mappe. Skjulte spill holdes utenfor. |
| `remote_companions` (3.5.8) | `control` | Programmer til spill på telefoner: `all` = Alle sammenkoblede telefoner / `control` = Bare telefoner med «Styre» eller «Administrator» / `admin` = Bare administratortelefoner / `off` = Ingen telefon, bare denne PC-en. Telefonen ser navnene på programmene, om de er åpne, og hva som skjedde sist, aldri en fil eller mappe. Telefoner som får styre, kan slå et program på eller av. De kan verken legge til eller starte et. |
| `remote_mods` (3.5.9) | `all` | Workshop-modder på telefoner: `all` = Alle sammenkoblede telefoner / `control` = Bare telefoner med «Styre» eller «Administrator» / `admin` = Bare administratortelefoner / `off` = Ingen telefon, bare denne PC-en. Telefoner ser moddene med tilstand og størrelse, aldri en mappe på denne PC-en. Kopier havner alltid på PC-en. Skjulte spill forblir skjult. |
| `remote_downloads` (3.4.6) | `all` | Hvem som ser Steams nedlastinger: `all` = Alle sammenkoblede telefoner / `control` = Bare telefoner med «Styre» eller «Administrator» / `admin` = Bare administratortelefoner / `off` = Ingen telefon, bare denne PC-en. Telefonen får navn og størrelse på det Steam laster ned og har lastet ned, hastigheten, og om idlingen gjør plass. Ingen mapper. En telefon som får styre, kan la idlingen gjøre plass eller fortsette. |
| `remote_read_log` | på | Telefoner med «Bare se» får se loggen |
| `remote_phone_note` | på | Melding på denne PC-en når en telefon kobles til |
| `remote_away_days` | 0 | Logg av telefoner som ikke er sett på så mange dager (0 = aldri) |
| `remote_patch_show` (2.9.4) | på | Vis datoen for sikkerhetsoppdateringen til Android-telefoner |
| `remote_patch_days` | 90 | Merk sikkerhetsoppdateringer som er eldre enn så mange dager (0 = aldri) |
| `remote_relay_pair` (2.7.2) | på | Koble til nye telefoner gjennom postkassen |
| `remote_invite_minutes` | 10 | Sammenkobling fra hvor som helst: minutter til QR-koden utløper |
| `remote_invite_phones` | 1 | Sammenkobling fra hvor som helst: telefoner én QR-kode slipper inn |
| `chat_on` (2.5.8) | på | Meldingsapp mellom denne PC-en og telefonene |
| `chat_between` | på | Telefoner får skrive til hverandre |
| `chat_read_only` | på | Telefoner som bare får se, får skrive |
| `chat_road` | på | Også på farten, over Cloudflare-postkassen din |
| `chat_receipts` | på | Fortell de andre hva jeg har lest |
| `chat_sound` | på | Lyd ved nye meldinger |
| `chat_secret` | av | Dekk til nye meldinger (topphemmelig) |
| `chat_enter` | på | Enter sender, Shift + Enter lager en ny linje |
| `chat_note` | `name` | Varsel om nye meldinger (`off`, `some`, `name`, `full`) |
| `chat_burn` | 0 | Nye meldinger ødelegger seg selv etter lesing (`0`, `10`, `60`, `3600`, `86400`) |
| `chat_keep_days` | 0 | Slett meldinger på denne enheten etter (`0`, `1`, `7`, `30`, `90`, `365`) |
| `chat_days` | 14 | Meldinger som ikke er levert, venter i (`1`, `7`, `14`, `30`) |
| `chat_key_days` | 7 | Ny brevnøkkel etter (`1`, `7`, `30`) |
| `chat_sync_what` (2.9.5) | `note, receipts, secret, burn, keep, keys, groups` | Samme innstillinger på alle enheter: Delt fra meldingsappen (`note` = Varsel om nye meldinger, `receipts` = Fortell de andre hva jeg har lest, `secret` = Dekk til nye meldinger (topphemmelig), `burn` = Nye meldinger ødelegger seg selv etter lesing, `keep` = Slett meldinger på denne enheten etter, `keys` = Ny brevnøkkel etter, `groups` = Endre grupper fra alle enheter) |
| `chat_sync_more` (2.9.7) | `news_others, news_tests, net_ask, update_told, update_back` | Samme innstillinger på alle enheter: Delt fra de andre innstillingene (`news_others` = `update_log_others`, `news_tests` = `update_log_tests`, `net_ask` = `net_public_ip`, `update_told` = `update_tell_after`, `update_back` = `update_back_updates`) |
| `ping_keep` (2.3.3) | på | Ta vare på pinghistorikken |
| `ping_keep_days` | 365 | Behold ping i (dager). 0 = for alltid. Høyst de nyeste 4000 målingene beholdes. |
| `nb_way` (2.9.6) | `calm` | Når skal meldingen komme? `calm` = Samlet, så snart det ikke kommer noe nytt (anbefales), `every` = Samlet, med fast intervall, `daily` = Samlet, én gang om dagen, `each` = Med en gang, hver eneste (mange meldinger) |
| `nb_kinds` | `free, game` | Hva som samles: `free` = Nye gratispakker er lagt til, `game` = Et spill nådde målet sitt, `other` = Alt annet (Steam-arrangementer, priser, internettbrudd …) |
| `nb_quiet_minutes` / `nb_max_minutes` | 5 / 60 | Ingenting nytt på (minutter) / Men vent ikke lenger enn (minutter) |
| `nb_every_minutes` / `nb_hour` | 60 / 18 | Intervall (minutter) / Hvilket klokkeslett (0–23) |
| `nb_names` | 5 | Nevn så mange pakker eller spill (0 = bare antallet) |
| `nb_ver_way` (4.0.2) | `pace` | Nye versjoner av dette programmet: `pace` = Den første med en gang, de neste samlet (anbefales), `daily` = Samlet, én gang om dagen, `each` = Med en gang, hver eneste (mange meldinger) |
| `nb_ver_hours` / `nb_ver_hour` | 6 / 18 | Neste melding tidligst etter (timer) / Hvilket klokkeslett (0–23) |
| `push_enabled` (1.8.8) | av | Send meldinger til telefonen |
| `push_tell` | `game, finished, stopped, standby, free, notice, offline` | Hva som meldes: `game` = Et spill nådde målet sitt, `finished` = Alt er ferdig, `stopped` = Stoppet før alt var gjort, `standby` = Venter på nye spill, `free` = Nye gratispakker er lagt til, `notice` = Steam-arrangementer (salg, klistremerker, datoer), `offline` = Alarm: PC-en kan ikke lenger nås, `started` = Noe ble startet |
| `push_topic` | – | Privat kanal (hold den hemmelig som et passord) |
| `push_server` / `push_token` | `https://ntfy.sh` / – | ntfy-server / Tilgangstoken (valgfritt) |
| `push_offline_minutes` / `push_offline_running` | 30 / på | Frakoblet-alarm etter (minutter) / Frakoblet-alarm bare mens noe kjører |
| `push_names` / `push_pc_name` | på / av | Nevn navnene på spill / Nevn navnet på denne PC-en |
| `push_collect_minutes` | 5 | Samle ferdige spill i (minutter, 0 = si fra med en gang) |
| `push_priority` | 3 | Viktighet (1 = uten lyd, 5 = haster) |
| `push_quiet` / `push_quiet_from` / `push_quiet_to` | av / 22 / 8 | Stilletid: kom frem uten lyd / Stille fra (time) / Stille til (time) |
| `push_alarm_loud` | av | Frakoblet-alarmen får ringe også da |
| `push_day_max` | 100 | Meldinger per dag, høyst |
| `push_click` | på | Et trykk på en melding åpner telefonappen vår |
| `out_discord_on` / `out_telegram_on` / `out_home_on` / `out_web_on` | av | Meldinger til Discord, Telegram og flere – Send meldinger hit (2.6.0) |
| `out_discord_tell` / `out_telegram_tell` / `out_home_tell` / `out_web_tell` | `game, finished, stopped, standby, free, event, check, limit, net, morning, price, giveaway, release, news, power, paid, cards, wish, saves, level, steam, shots, room, diary, trophy, pile, download, gone, addon, players, cloud, mods, shops` | Hva som meldes: `game` = Et spill nådde målet sitt, `finished` = Alt er ferdig, `stopped` = Stoppet før alt var gjort, `standby` = Venter på nye spill, `free` = Nye gratispakker er lagt til, `event` = Steam-arrangementer (salg, klistremerker, datoer), `check` = Snubletråd: hold øye med spilletiden, `limit` = Alle Steam-plassene er opptatt, `net` = Internettbrudd, `morning` = God morgen-rapport, `price` = Prisalarm, `giveaway` = Gratisspill i andre butikker, `release` = Lanseringskalender, `news` = Nytt om spillene dine, `power` = PC-ens hvile, `started` = Noe ble startet, `paid` = Betalte priser (3.3.0), `cards` = Kortvakt (3.3.1), `wish` = Ønskeliste og tilbudsalarm (3.3.3), `saves` = Sikkerhetskopier spillagringer automatisk (3.3.4), `level` = Steam-nivå (3.3.5), `steam` = Steam-sjekk (3.3.7), `shots` = Kopier skjermbilder automatisk (3.3.8), `room` = Frigjør plass på fulle disker (3.4.0), `diary` = Spilldagbok (3.4.1), `trophy` = Troféskap (3.4.3), `pile` = Skambunken (3.4.4), `download` = Steam-nedlastinger (3.4.6), `gone` = Ikke lenger til salgs (3.4.7), `addon` = DLC-er til spillene dine (3.4.9), `players` = Spillertall (3.5.2), `cloud` = Spillagringer i Steam Cloud (3.5.3), `mods` = Workshop-modder (3.5.9), `shops` = Spill fra andre butikker (3.5.6) |
| `out_discord_names` / `out_telegram_names` / `out_home_names` / `out_web_names` | på | Nevn navnene på spill |
| `out_discord_silent` / `out_telegram_silent` / `out_home_silent` / `out_web_silent` | av | Kom alltid frem uten lyd |
| `out_discord_url` / `out_discord_card` | – / på | Discord: Webhook-adresse (hold den hemmelig) / Som et farget kort i stedet for ren tekst |
| `out_telegram_token` / `out_telegram_chat` / `out_telegram_topic` | – / – / 0 | Telegram: Tokenet til boten din / Nummeret til chatten eller @kanal / Emne i en gruppe (nummer, 0 = ingen) |
| `out_home_way` | `panel` | Home Assistant: Kommer frem som: `panel` = Merknad i Home Assistant, `notify` = Melding til en enhet (notify), `event` = Hendelse for automasjoner, `webhook` = Webhook (uten token) |
| `out_home_url` / `out_home_token` / `out_home_service` / `out_home_hook` | – | Adressen til Home Assistant / Langlivet tilgangstoken / Tjeneste, for eksempel mobile_app_min_telefon / ID-en til webhooken (hold den hemmelig) |
| `out_web_url` / `out_web_token` | – | Din egen adresse (webhook): Adresse (https://…) / Tilgangstoken (valgfritt, sendes som Bearer) |
| `out_web_form` | `json` | Format: `json` = JSON med alle detaljer, `slack` = Slack (også Mattermost, Rocket.Chat), `text` = Ren tekst |
| `out_home_alive` / `out_web_alive` | 0 | Livstegn hvert (minutt, 0 = ingen) |
| `out_quiet` / `out_quiet_from` / `out_quiet_to` | av / 22 / 8 | Stilletid: kom frem uten lyd / Stille fra (time) / Stille til (time) |
| `out_collect_minutes` / `out_pc_name` / `out_day_max` | 5 / av / 200 | Samle ferdige spill i (minutter, 0 = si fra med en gang) / Nevn navnet på denne PC-en / Meldinger per dag, høyst |
| `phone_login` (2.0.3) | på | Steam-innlogging med telefonen: Tillat innlogging med telefonen |
| `phone_login_keep` | på | Behold denne innloggingen kryptert og forny den av seg selv |
| `phone_login_notify` | på | Si fra til telefonen når en innlogging trengs |
| `phone_login_screen` | på | Vis QR-koden på skjermen til PC-en |
| `phone_login_warn` | på | Advar tidlig når innloggingen ikke lenger kan fornye seg selv |
| `phone_login_minutes` | 5 | Vent på godkjenningen (minutter) (1–30) |
| `phone_login_name` | – | Navnet Steam viser for denne PC-en (tomt = automatisk) |
| `morning_enabled` (1.9.6) | på | God morgen-rapport: Send rapporten |
| `morning_hour` / `morning_minute` | 8 / 0 | Time (0–23) / Minutt (0–59) |
| `morning_days` | [0,1,2,3,4,5,6] | På disse dagene |
| `morning_late_hours` | 6 | PC-en var av: send den likevel opptil så mange timer senere (0 = bare til riktig tid) |
| `morning_parts` | `hours, games, free, ach, errors, now, total, joke` | Hva den inneholder: `hours` = Timer spilt, `games` = Spill med flest timer, `free` = Nye gratisspill, `ach` = Nye prestasjoner, `errors` = Feil, `now` = Hva som kjører akkurat nå, `total` = Spilletid i alt, `joke` = En kommentar til slutt |
| `morning_top` | 3 | Navn per linje, høyst |
| `morning_skip_empty` | av | Ikke send noe når ingenting har skjedd |
| `morning_phone` / `morning_desktop` | på / av | Melding på telefonen / Melding på denne PC-en |
| `morning_push_names` | av | Send også spillnavn gjennom den fremmede push-serveren (ntfy) |

## KI-assistenter (MCP)
| Nøkkel | Standard | Betydning |
|---|---|---|
| `ai_enabled` | av | KI-assistenter på/av |
| `ai_control` | av | tillat styring (av = bare lesing) |
| `ai_port` | 8766 | port (bare 127.0.0.1) |
| `ai_key` | – | nøkkelen til endepunktet |
| `ai_blocked_tools` | `[]` | Hva en KI får bruke: Fjern en hake, og ingen KI-app ser det lenger. Alle avkrysset = anbefales. |
| `ai_max_page` | 200 | Høyst så mange oppføringer per svar (10–1000) |
| `ai_lock_tries` | 10 | Feil nøkler før den låser (3–100) |
| `ai_lock_seconds` | 60 | Låsetid i sekunder (10–3600) |
| `ai_plugin_link` | av | La Claude-utvidelsen/-pluginen finne adresse og nøkkel selv (en fil bare for brukerkontoen din) |

## Nettleserutvidelse (2.7.8)

Viser på Steams sider i nettleseren din hvor langt et spill er kommet her: timer, mål, prestasjoner, i gang eller ikke. Ett klikk starter eller stopper det.

| Nøkkel | Standard | Betydning |
|---|---|---|
| `browser_enabled` | av | Slipp inn nettleserutvidelsen |
| `browser_control` | på | Utvidelsen får starte og stoppe spill. Av: den bare ser. Den kan aldri låse opp prestasjoner, og spill du har utelatt, forblir utelatt. |
| `browser_port` | 8767 | port (bare 127.0.0.1) |
| `browser_key` | – | nøkkelen til endepunktet |
| `browser_lock_tries` | 10 | Feil nøkler før den låser (3–100) |
| `browser_lock_seconds` | 60 | Låsetid i sekunder (10–3600) |

## Kommandolinje og servermodus (1.5.5)
| Nøkkel | Standard | Betydning |
|---|---|---|
| `cli_enabled` | på | Dette vinduet svarer kommandolinjen (anbefales) |
| `cli_achievements` | på | Kommandoer får begynne å låse opp prestasjoner (hver gang bare med --yes) |
| `server_start` | `playtime` | Servermodusen starter `playtime` / `achievements` / `both` / `resume` / `none` |
| `server_wait_minutes` | 10 | Minutter å vente på Steam og innloggingen ved starten (0 = for alltid) |
| `server_check_seconds` | 60 | Sekunder mellom to blikk på om Steam fortsatt er der (0 = aldri) |
| `server_status_minutes` | 30 | Minutter mellom to statuslinjer i loggen (0 = aldri) |
| `server_exit_when_done` | av | Avslutt servermodusen når det ikke er mer å gjøre |
| `server_remote` | på | Servermodusen betjener også telefonfjernkontrollen (når den er slått på) |
| `server_ai` | på | Servermodusen betjener også KI-assistenter (når de er slått på) |

## Hurtigbuffere
**Alt under Innstillinger → «Hurtigbuffer og Steam-katalog»:** valgene for lager, historikk, markedspriser, spillbunter, ProtonDB, gjennomspillingstid, prestasjonsandeler, familie, ranglister, ping og bilder var spredt over andre sider og vinduer. De har flyttet hit, sortert etter tema; alle verdiene dine er som før. (2.4.3)

| Nøkkel | Standard | Betydning |
|---|---|---|
| `cache_storage` | `file` | `file` = `steam_cache.db`, `memory` = bare i minnet, bygges opp igjen etter hver start (1.3.1) |
| `catalog_memory` | `auto` | hvor mye av Steam-katalogen som ligger i RAM: `full` = alt, `part` = bare den aktive delen, `auto` = avhenger av hvor mye RAM som er innebygd (2.0.2) |
| `catalog_memory_auto_gb` | `24` | `auto`: alt i RAM fra og med så mange GB (2–1024) |
| `catalog_memory_entries` | `5000` | `part`: apper som har alle dataene sine i RAM (500–400000) |
| `cache_refresh` | `{}` | oppdateringsregel per hurtigbuffer: `auto`, `never` eller hver N `minutes`/`hours`/`days` når den er komplett; minst 60 min (katalog, profilkontroll, Gratispakker) eller 15 min (1.3.1) |
| `catalog_prices` | `false` | ta vare på den gjeldende og historisk laveste prisen på hver betalte app i katalogen, høyst én gang om dagen (1.3.1) |
| `profile_scan_scope` | `catalog` | hvilke spill kontrollen for Steam-profilen dekker: `library` = bare biblioteket ditt, `catalog` = biblioteket ditt, så resten av Steam-katalogen (anbefales); svarene holder seg ferske i minst 7 dager uansett hva `cache_refresh` sier (1.4.6) |
| `profile_page_delay` | `2.0` | sekunder mellom to butikksider i kontrollen for Steam-profilen, 1–60 (1.4.6) |

## Tidsplaner for idling
| Nøkkel | Standard | Betydning |
|---|---|---|
| `schedule_enabled` | `false` | tidsplaner på/av (1.3.8) |
| `schedule_rules` | `[]` | opptil 50 regler: `name`, `enabled`, `action` (`allow`/`block`), `days` (0 = mandag), `start`/`end` (`HH:MM`, slutt før start = over midnatt, likt = hele dagen), `modes` (`playtime`, `achievements`, `cards`, `free`), `date_from`/`date_until` (`YYYY-MM-DD[ HH:MM]`), `max_parallel` (0 = uendret) |
| `schedule_modes` | `{}` | per funksjon: `outside` (`pause`, `stop`, `ignore`) og `auto_start` |
| `schedule_log` | `true` | skriv hvert bytte i loggen |
| `schedule_apply_parallel` | `true` | regler får senke antallet spill samtidig |

## Logg
| Nøkkel | Standard | Betydning |
|---|---|---|
| `debug_log_level` | `important` | `off` / `important` / `all` |
| `log_rotate_mb` | 10 | del loggen ved denne størrelsen, 0 = aldri |
| `log_keep_files` | 3 | gamle deler som beholdes, 0 = alle |

## Redigering av statistikk og prestasjoner (1.3.7)
| Nøkkel | Standard | Betydning |
|---|---|---|
| `stats_editor_enabled` | `true` | tilby redigering av statistikk (høyreklikk → *Rediger statistikk*) |
| `stats_confirm` | `always` | spør før lagring: `always` / `warnings` / `never` |
| `stats_respect_limits` | `true` | hold deg innenfor spillets min./maks. |
| `stats_respect_increment_only` | `true` | overhold «kan bare øke» (`false` = bare advar) |
| `stats_respect_max_change` | `true` | advar om større hopp enn spillet tillater per lagring |
| `stats_edit_protected` | `false` | endre beskyttet statistikk likevel |
| `stats_show_protected` / `stats_show_avgrate` | `true` / `true` | vis beskyttet statistikk / gjennomsnitt |
| `stats_warn_percent` / `stats_warn_absolute` | 1000 / 1000000 | advar fra en endring på så mange prosent / så mye, 0 = aldri |
| `stats_backup` / `stats_backup_keep` | `true` / 20 | sikkerhetskopier før lagring / sikkerhetskopier som beholdes per spill, 0 = alle |
| `stats_reset_enabled` / `stats_reset_achievements_too` | `false` / `false` | vis *Nullstill alt* / nullstill prestasjoner også |
| `stats_save_wait_seconds` | 5 | sekunder å vente til Steam har lagret |
| `stats_float_decimals` | 2 | viste desimaler |
| `achv_confirm` / `achv_fetch_percent` | `true` / `true` | spør før opplåsing/låsing / last inn verdensandelene |
| `achv_default_filter` | `all` | filter ved åpning: `all` / `unlocked` / `locked` / `reachable` / `closed` |
| `achv_allow_protected` | `false` | endre beskyttede prestasjoner likevel |
| `achv_allow_closed` | `false` | Prøv også prestasjoner fra DLC-er som mangler, og arkiverte (2.5.9) |
