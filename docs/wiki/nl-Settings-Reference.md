# Instellingen-overzicht

Alle instellingen staan in `config.json` in de gegevensmap. De naam in `code` is de sleutel in het bestand.

Op een breed scherm toont de instellingenpagina haar groepen in maximaal drie kolommen: Python vanaf ongeveer 2100 px vensterbreedte (twee vanaf 1300 px). Smallere vensters houden één kolom.

## Algemeen
| Sleutel | Standaard | Betekenis |
|---|---|---|
| `api_key` | leeg | Steam Web API-key (optioneel, 32 tekens) |
| `steam_id` | auto | je 17-cijferige SteamID64 |
| `language` | auto | programmataal: leeg = systeemtaal (anders Engels), of een van `en` `de` `fr` `es` `it` `pt-BR` `nl` `pl` `ru` `uk` `tr` `ja` `zh-CN` `zh-TW` `ko` `ar` `hi` `id` `vi` `th` `bn` `ur` `es-419` `pt-PT` `ms` `cs` `hu` `ro` `sv` `el` `bg` `da` `fi` `nb` `hr` `sk` `lt` `sl` `lv` `et` `ga`; geldt na een herstart (1.4.0) |
| `language_autofetch` | aan | Ontbrekende talen automatisch ophalen. De gekozen taal, een taal die na een update verouderd is en de taal van een telefoon die erom vraagt. Uit: alleen als jij het zegt. (3.6.0) |
| `setup_show` | `first` | Installatieassistent tonen: `first` (Alleen de eerste keer), `always` (Bij elke start), `never` (Nooit). Hij loopt stap voor stap door de belangrijkste instellingen. Bij het opstarten van de computer en na een update opent hij nooit vanzelf. (2.9.1) |
| `steam_path` | auto | Steam-map |
| `steam_library` | `steamclient` | `steamclient` = Steams eigen `steamclient64.dll` (aanbevolen); `game` = debug: de `steam_api64.dll` van een game, anders die van Steam. Het oude `auto` wordt `steamclient` |
| `check_updates` | aan | `update_mode` = `off`: Toch naar nieuwe versies zoeken en het alleen melden |
| `update_mode` | `load` | Automatische updates: `off` = Uit, `load` = Alleen downloaden en melden wanneer de update klaarstaat (aanbevolen), `auto` = Vanzelf installeren, draaiende games gaan door (1.7.7) |
| `update_check_start` / `update_check_plan` | true / `every` | Bij het starten naar updates zoeken / Tijdens het draaien naar updates zoeken: `every` = Steeds opnieuw met een tussenpoos (aanbevolen), `push` = Zodra er een versie uitkomt (push) (1.7.7, 1.8.5) |
| `update_check_every` / `update_check_unit` | 6 / `hours` | Zoeken elke (1–999) / Eenheid: `minutes` = minuten, `hours` = uren, `days` = dagen, `weeks` = weken, `months` = maanden (30 dagen) (1.7.7) |
| `update_push_rest_hours` / `update_push_spread_seconds` | 24 / 30 | Push: voor de zekerheid toch zoeken elke (uur) / Push: na het bericht een willekeurige tijd wachten, hooguit (seconden) (1.8.5) |
| `update_install_when` / `update_quiet_minutes` | `unused` / 5 | Goed moment: `unused` = Als ik dit programma een tijdje niet gebruik (aanbevolen), `away` = Als er niemand achter de pc zit (geen muis, geen toetsenbord), `no_games` = Als hier geen game draait, `start` = Alleen direct na het starten van het programma, `now` = Meteen, zodra de update is gedownload / Zo lang zonder gebruik wachten (minuten) (1.7.7) |
| `update_hours_on` / `update_hours_from` / `update_hours_to` | false / 2 / 7 | Alleen op bepaalde uren van de dag installeren / Van (uur, 0 tot 23) / Tot (uur, 0 tot 23) (1.7.7) |
| `update_countdown_seconds` / `update_later_hours` / `update_tell_after` | 30 / 4 / true | Zo lang van tevoren melden (seconden, 0 = niet) / “Later” betekent: opnieuw na (uren) / Achteraf melden wat er is geïnstalleerd (1.7.7) |
| `qt_update_note` | `system` | Updatemeldingen tonen: `system` = Als Windows-melding, `window` = In het programmavenster, `both` = Allebei. Houdt Windows de melding voor zich (uitgeschakeld, focussessie), dan verschijnt ze in het venster. (2.3.5) |
| `qt_title_update` / `qt_title_log` | true / true | Updateknop in de titelbalk / Changelogknop in de titelbalk (2.3.5) |
| `qt_title_click` | `now` | Klik op ‘Update naar v…’: `now` = Werkt meteen bij, `window` = Toont eerst wat er nieuw is (2.3.5) |
| `qt_update_card` | true | Kleine kaart zolang het venster weg is voor een update. Zegt dat er een update loopt. Komt niet als het venster verborgen of geminimaliseerd was. (2.3.5) |
| `update_min_age_hours` / `update_min_gap_hours` | 0 / 0 | Alleen versies installeren die minstens zo lang uit zijn (uren) / Minstens zo veel tijd tussen twee automatische updates (uren) (1.7.7) |
| `update_unfinished` | `previous` | Als de nieuwste versie nog wordt gebouwd: `previous` = Nieuwste voltooide versie nemen (aanbevolen), `wait` = Op de nieuwste versie wachten, `early` = Nemen zodra het bestand voor deze pc er is (1.7.1) |
| `update_pending_minutes` | 15 | Terwijl een versie wordt gebouwd, opnieuw kijken elke (minuten) (1.7.1) |
| `update_log_language` / `update_log_others` / `update_log_tests` | "" / false / false | Taal van de wijzigingen ("" = Zelfde als het programma) / Wijzigingen: ook de telefoon-app tonen / Wijzigingen: ook de regels over nieuwe tests tonen (1.7.1) |
| `update_back_updates` | "stay" | Automatische updates na een downgrade: `stay` = Uit, maar wel nieuwe versies melden / `quiet` = Uit, en ook niet naar nieuwe versies zoeken / `keep` = Laten zoals ze zijn (kan meteen weer de nieuwste halen) (2.2.0) |
| `update_back_backup` / `update_back_keep` | true / 5 | Instellingen en lijsten kopiëren vóór een downgrade / Zoveel van deze kopieën bewaren, 1–50 (2.2.0) |
| `setup_live_update` / `setup_live_wait_minutes` | true / 10 | Een zelf gestarte Setup mag het programma bijwerken terwijl het draait: games lopen door, het programma start vanzelf opnieuw. Uit: de Setup vraagt het en sluit het programma eerst, zoals voorheen. De games stoppen dan. / Maximaal zo lang op de Setup wachten (minuten), 1–60 (1.7.3) |
| `autostart` | uit | met de pc starten (één aanmeldvermelding per editie) |
| `autostart_resume` | aan | na een herstart de modi hervatten die liepen |
| `autostart_minimized` | aan | geminimaliseerd starten bij starten met de pc |
| `autostart_delay` | 60 | seconden wachten na aanmelden vóór het hervatten (0–900); wacht ook op Steam |
| `start_order` | `staged` | `staged` = eerst venster en overzicht, de rest één voor één, `together` = alles tegelijk (2.0.4) |
| `start_wait_seconds` | `3` | `staged`: seconden wachten zodra het overzicht er is (0–120) |
| `start_pause_seconds` | `2` | `staged`: seconden tussen twee onderdelen (0–60) |
| `start_limit_seconds` | `90` | `staged`: na zoveel seconden ook zonder overzicht doorgaan (10–600) |
| `start_pages` | `quiet` | Pagina's achter het overzicht: `quiet` = Opbouwen op een rustig moment na de start (aanbevolen) · `needed` = Pas als ik ze open (bespaart geheugen) · `together` = Allemaal voordat het venster verschijnt (2.5.6) |
| `start_pages_seconds` | `1` | `quiet`: Rust van de muis vóór de volgende pagina (seconden) (0–30) (2.5.6) |
| `close_action` | vragen | wat de X van het venster doet: `ask` (vragen), `tray` (naast de klok doorlopen) of `quit` (afsluiten) |
| `minimize_to_tray` | uit | de minimaliseerknop verbergt het venster ook naast de klok |
| `tray_always` | aan | Pictogram naast de klok altijd tonen zolang het programma draait (1.8.7) |
| `tray_keep_shown` | aan | Pictogram ingeschakeld houden in de taakbalkinstellingen (2.7.0) |
| `remember_window` | aan | op dezelfde monitor, plek en grootte openen, gemaximaliseerd/volledig scherm zoals de vorige keer |
| `stop_all_buttons` | `both` | Knoppen in het venster (1.9.7): `both` = Beide (aanbevolen) / `stop` = Alleen "Alles stoppen" / `quit` = Alleen "Alles stoppen en afsluiten" / `none` = Geen (blijven in het menu naast de klok) |
| `stop_all_hold` | `manual` | Automatische starts daarna: `manual` = Rusten tot ik zelf iets start (aanbevolen) / `minutes` = Rusten een vaste tijd / `none` = Meteen weer toegestaan (een schema kan opnieuw starten) |
| `stop_all_hold_minutes` | 60 | Minuten rust |
| `stop_all_parts` | `playtime, achievements, free, cards, tools, events, pictures, scans` | Wat "Alles stoppen" stopt: `playtime` = Speeltijd / `achievements` = Achievements / `free` = Free Packages / `cards` = Ruilkaarten / `tools` = Markt, codes en licenties opruimen / `events` = Evenementenhulp / `pictures` = Winkelafbeeldingen laden / `scans` = Zoekacties (catalogus, gratis lijst, prijzen, verlanglijst) |
| `stop_all_ask` | `never` | Vragen vóór het stoppen: `never` = Nooit, één klik is genoeg (aanbevolen) / `running` = Alleen als er iets actief is / `always` = Altijd |
| `stop_quit_ask` | `never` | Vragen vóór stoppen en afsluiten: `never` = Nooit, één klik is genoeg (aanbevolen) / `running` = Alleen als er iets actief is / `always` = Altijd |
| `stop_quit_wait_seconds` | 15 | Seconden om spellen netjes af te sluiten |
| `stop_quit_resume` | aan | De volgende automatische start gaat verder met wat actief was |
| `stop_quit_server` | aan | Ook een servermodus op de achtergrond afsluiten |
| `ui_window` | `qt` | Python (1.5.8 tot 2.2.7): welk venster opende. Zonder effect sinds 2.2.8, er is alleen het Qt-venster |
| `qt_design`, `qt_theme`, `qt_accent`, `qt_glow*` | `fluent`, `auto`, `#66c0f4`, `window` | Python (1.5.8): design, eigen kleuren en het rondlopende licht (plaats, stijl, kleuren, snelheid, breedte …) |
| `rgb_sync` (2.0.9) | uit | Python: Pc-verlichting met de app synchroniseren. Experimenteel: nog niet getest met echte RGB-apparaten. Of het bij jou werkt of niet, laat het ons weten in een GitHub-issue. |
| `rgb_source` | `auto` | Verbinding: `auto` = Automatisch: OpenRGB, anders Windows, `openrgb` = Alleen OpenRGB, `windows` = Alleen dynamische verlichting van Windows |
| `rgb_host` / `rgb_port` | `127.0.0.1` / 6742 | Adres van de OpenRGB-server / Poort van de OpenRGB-server |
| `rgb_effect` | `app` | Effect: `app` = Zoals in het venster, `loop`, `comet`, `pulse`, `static` |
| `rgb_colors` | `app` | Kleuren: `app` = Zoals in het venster, `design`, `accent`, `rainbow` |
| `rgb_spread` | `device` | Hoe het licht verdeeld wordt: `device` = Elk apparaat toont een hele ronde, `chain` = Eén licht loopt door alle apparaten, `same` = Alle lampjes in dezelfde kleur |
| `rgb_when` | `always` | Wanneer de pc oplicht: `always` = Altijd, `window` = Alleen zolang dit venster vooraan staat, `games` = Alleen zolang er games draaien |
| `rgb_brightness` | 100 | Helderheid (procent), 5–100 |
| `rgb_seconds` / `rgb_fps` | 0 / 30 | Seconden per ronde (0 = zoals in het venster) / Beelden per seconde (30 aanbevolen) |
| `rgb_reverse` / `rgb_restore` | uit / aan | Andersom lopen / Daarna de oude verlichting terugzetten |
| `rgb_skip` | [] | Apparaten die meedoen: ✗ |
| `qt_smooth_scroll`, `qt_scroll_*`, `qt_row_height`, `qt_font_scale` | true, `row`, 30, 100 | Python (1.5.8): vloeiend scrollen, stoppen op hele rijen, rijen per wielstap, rijhoogte, tekstgrootte |
| `qt_font` | `""` | Lettertypen – Lettertype van de tekst (3.6.1) |
| `qt_font_title` | `""` | Lettertypen – Lettertype van de koppen (3.6.1) |
| `qt_font_list` | `""` | Lettertypen – Lettertype van de lijsten (3.6.1) |
| `qt_font_mono` | `""` | Lettertypen – Lettertype van code en cijfers (3.6.1) |
| `font_folders` | `[]` | Lettertypen – Eigen mappen (3.6.1) |
| `font_web` | aan | Lettertypen – Vrije lettertypen tonen die je kunt laden (3.6.1) |
| `font_shuffle` | `false` | Lettertypen – Lettertype willekeurig wisselen (3.6.6) |
| `font_shuffle_every` | `1` | Lettertypen – Wisselen elke (3.6.6) |
| `font_shuffle_unit` | `"days"` | Lettertypen – Eenheid (3.6.6) |
| `font_shuffle_from` | `"program"` | Lettertypen – Uit welke lettertypen (3.6.6) |
| `font_shuffle_parts` | `"one"` | Lettertypen – Wat wisselt (3.6.6) |
| `font_shuffle_kinds` | `sans, serif, display, hand, mono, other` | Lettertypen – Welke soorten (3.6.6) |
| `font_shuffle_start` | `false` | Lettertypen – Ook bij elke start van het programma (3.6.6) |
| `font_shuffle_fair` | `true` | Lettertypen – Geen twee keer voordat alle aan de beurt waren (3.6.6) |
| `font_shuffle_tell` | `true` | Lettertypen – Kort zeggen welk lettertype het nu is (3.6.6) |
| `font_favourites` | `[]` | Lettertypen – Favorieten (3.6.6) |
| `font_sample` | `""` | Lettertypen – Jouw testtekst (3.6.6) |
| `font_sample_size` | `22` | Lettertypen – Jouw testtekst (px) (3.6.6) |
| `font_sample_list` | `false` | Lettertypen – Ook in de lijst (3.6.6) |
| `qt_list_zoom`, `qt_ui_zoom`, `qt_nav_open` | 115, 100, true | Python (1.7.9): zoom van de lijsten en van het hele venster in procent, menu met namen |
| `qt_zoom_snap` | `true` | Zoomstappen klikken vast op hele rijen (aanbevolen) (3.0.5) |
| `qt_zoom_rows` | `1` | Rijen meer of minder per zoomstap (1 aanbevolen), 1–5 (3.0.5) |
| `review_top` | 8 | Jaaroverzicht: Spellen op de takenlijst (3–12) (Python, 1.9.8) |
| `review_ach_runs` | aan | Jaaroverzicht: Sessies meetellen die alleen achievements ontgrendelen (Python, 1.9.8) |
| `review_names` | aan | Jaaroverzicht: Namen van spellen tonen (ook in opgeslagen afbeeldingen) (Python, 1.9.8) |
| `review_humor` | aan | Jaaroverzicht: Getuigschrift met een knipoog (Python, 1.9.8) |
| `review_animate` | aan | Jaaroverzicht: Bladen en stempel bewegen (Python, 1.9.8) |
| `review_remind` | aan | Jaaroverzicht: Er rond Nieuwjaar op wijzen (Python, 1.9.8) |
| `review_steam` | aan | Jaaroverzicht: Pagina met de cijfers van Steam Replay. Vraagt Steam om je Replay wanneer je het jaaroverzicht opent. Er wordt niets van opgeslagen. (2.6.8) |
| `review_steam_compare` | aan | Jaaroverzicht: Eigen cijfers van de app ernaast tonen (2.6.8) |
| `review_steam_months` | aan | Jaaroverzicht: Uren per maand, geteld door Steam (2.6.8) |
| `review_steam_top` | 5 | Jaaroverzicht: Meest gespeeld, geteld door Steam (0–10) (2.6.8) |
| `review_steam_open` | `browser` | Jaaroverzicht: Pagina van Steam openen: `browser` = in de browser, `steam` = in Steam (2.6.8) |
| `qt_scroll_style` / `qt_row_cache` | `direct` / aan | Python: Gevoel bij het glijden: `direct` = Start meteen, eindigt zacht (aanbevolen), `soft` = Start en eindigt zacht / Getekende regels klaarhouden (vloeiender scrollen, aanbevolen) (1.7.2) |
| `row_numbers` | aan | Python: Regels van de spellenlijsten nummeren (alleen houvast bij het scrollen, sorteert niets) (1.7.6) |
| `test_appid` | 480 | game voor de testknop |
| `account_confirm` / `account_show_login` / `account_allow_unsaved` | aan / uit / uit | Vragen voor het wisselen / Inlognamen tonen / Ook accounts zonder onthouden login toestaan (Steam vraagt dan om het wachtwoord) |
| `account_after` | `none` (`same`, `last`) | Steam-accounts – Na het wisselen: `none` = Niets starten, `same` = Doorgaan met wat eerder draaide, `last` = Starten wat het laatst op dat account draaide |
| `account_parts` | `lists, free, targets, library` | Apart voor elk account: `lists` = Voltooide spellen, `free` = Geschiedenis van Free Packages, `targets` = Instellingen voor speeltijd en prestaties, `library` = Uitsluitingen en bibliotheekfilters |
| `account_start_steam` / `account_silent` / `account_go_online` | aan / aan / aan | Steam daarna weer starten / Steam geminimaliseerd starten / Offlinemodus van Steam voor het account uitschakelen |
| `account_force_close` / `account_shutdown_seconds` / `account_login_seconds` / `account_backup_keep` | uit / 60 / 120 / 10 | Steam geforceerd beëindigen als het niet sluit (cloudsaves kunnen onvolledig zijn) / Seconden wachten tot Steam gesloten is / Seconden wachten op het aanmelden / Back-ups bewaren (0 = alle) |
| `shots_show` | `all` | Screenshots: `all` = Alle afbeeldingen, `local` = Alleen niet-geüploade, `uploaded` = Alleen geüploade, `unlisted` = Alleen wat in de lijst van Steam ontbreekt |
| `shots_sort` | `newest` | Screenshots – Volgorde: `newest` = Nieuwste eerst, `oldest` = Oudste eerst, `largest` = Grootste eerst, `smallest` = Kleinste eerst |
| `shots_double` / `workshop_double` | `open` / `web` | Dubbelklik: `open` = Openen, `folder` = Map openen, `steam` = Screenshotbeheer van Steam / `web` = Workshop-pagina, `steam` = Openen in Steam, `folder` = Map openen |
| `shots_thumb_size` / `shots_autoscan` / `shots_all_accounts` | `160` / aan / uit | Breedte van het voorbeeld in pixels / Inlezen bij het openen van de pagina / Alle Steam-accounts van deze pc tonen |
| `shots_export_kind` / `shots_export_readable` / `shots_export_folders` | `zip` / aan / aan | Export: `zip` = Eén ZIP-bestand, `folder` = Een map / Bestanden naar spel en datum noemen / Eén map per spel |
| `shots_add_date` / `shots_add_quality` / `shots_add_max_side` | `file` / `90` / `0` | Afbeeldingen toevoegen: `file` = Datum van het bestand gebruiken, `now` = Datum van vandaag gebruiken / JPG-kwaliteit in procent / Langste zijde in pixels (0 = zo groot als Steam toestaat) |
| `shots_backup_dir` / `shots_backup_keep` | "" / `20` | Back-upmap / Te bewaren back-ups (0 = alle) |
| `workshop_show` / `workshop_titles` | `all` / aan | Workshop: `all` = Alle items, `outdated` = Alleen met wachtende update, `problems` = Alleen met een probleem, `orphan` = Alleen niet-geïnstalleerde spellen / Namen en nieuwste versies bij Steam opvragen |
| `event_mode` | `remind` (`off`, `auto`) | Steam-evenementen – Wat de app mag doen: `off` = Niets, `remind` = Alleen herinneren (verandert niets op Steam), `auto` = Zelf de wachtrij doorlopen en gratis items ophalen |
| `event_queue_type` | `new` (`soon`, `releases`) | Steam-evenementen – Welke wachtrij: `new` = Nieuw voor jou, `soon` = Binnenkort, `releases` = Alle nieuwe uitgaven |
| `event_queue` / `event_queue_always` / `event_sticker` / `event_desktop` / `event_phone` | aan / uit / aan / aan / aan | Steam-evenementen – De ontdekkingswachtrij doorlopen als de uitverkoop er iets voor geeft / Ook zonder uitverkoop (levert niets op) / De gratis sticker van de dag ophalen, als de uitverkoop er een heeft / Melding op deze pc / Melding op de telefoon |
| `event_check_hours` / `event_start_hour` / `event_queues_max` / `event_item_seconds` / `event_days_before` / `event_last_days` | 6 / 0 / 3 / 5 / 1 / 2 | Steam-evenementen – Uren tussen twee controles [1–48] / Niet vóór dit uur van de dag (0–23) [0–23] / Hoogstens zoveel wachtrijen per dag [1–10] / Pauze per spel in seconden [1–60] / Zoveel dagen vooraf aankondigen (0 = pas bij het begin) [0–14] / Zoveel dagen voor het einde waarschuwen (0 = nooit) [0–14] |
| `event_notify` | `sale, open, ending, awards, nextfest` | Steam-evenementen – Melden bij: `sale` = Begin van een grote uitverkoop, `open` = Items die vandaag nog openstaan, `ending` = Einde van een uitverkoop met open items, `awards` = Steam Awards, `nextfest` = Next Fest met gratis demo's, `fest` = Themafestivals |
| `gw_on` / `gw_on_time` / `gw_upcoming` / `gw_desktop` / `gw_phone` | aan / aan / aan / aan / aan | Gratis games bij andere winkels – Naar gratis games bij andere winkels kijken / Kort na de start van een aangekondigde game opnieuw kijken / Ook aangekondigde games tonen / Melding op deze pc / Melding op de telefoon |
| `gw_stores` | `epic, gog, prime` | Gratis games bij andere winkels – Winkels: `epic` = Epic Games, `gog` = GOG, `prime` = Prime Gaming |
| `gw_tell` | `new` | Gratis games bij andere winkels – Melden bij: `new` = nieuwe gratis games, `ending` = aanbiedingen die bijna aflopen, `next` = aangekondigde games |
| `gw_hours` / `gw_end_hours` | 6 / 6 | Gratis games bij andere winkels – Kijken elke (uren) [1–168] / "Loopt bijna af" vanaf (uren voor het einde) [1–72] |
| `gw_prime_days` | 34 | Gratis games bij andere winkels – Prime-games in de lijst houden (dagen) [7–120]. Amazon noemt alleen de dag waarop een game begint, nooit het einde. Na zoveel dagen verdwijnt de game uit de lijst; misschien is hij dan nog te krijgen. |
| `gw_extras` / `gw_hide_done` | uit / uit | Gratis games bij andere winkels – Ook gratis uitbreidingen (DLC) tonen / Games verbergen die ik al heb |
| `gw_country` | – | Gratis games bij andere winkels – Winkelland. Twee letters, bepaalt de munteenheid (DE = euro). |
| `cal_on` / `cal_on_time` / `cal_desktop` / `cal_phone` | aan / aan / aan / aan | Releasekalender – Releasedata van de verlanglijst volgen / Kort na het geplande tijdstip opnieuw kijken / Melding op deze pc / Melding op de telefoon |
| `cal_tell` | `soon, out, moved, dated` | Releasekalender – Melden bij: `soon` = Komt binnenkort uit, `out` = Is uit, `moved` = Datum verschoven, `dated` = Datum bekendgemaakt |
| `cal_days_before` / `cal_days_first` / `cal_from_hour` | 1 / 0 / 9 | Releasekalender – Zoveel dagen vooraf herinneren [1–60] / Extra herinnering, dagen vooraf (0 = geen) [0–180] / Herinneringen niet voor (uur) [0–23] |
| `cal_extras` / `cal_early` / `cal_rough` / `cal_undated` | aan / aan / aan / aan | Releasekalender – Ook DLC's, soundtracks en software / Ook early access-releases / Ook games met alleen een maand, kwartaal of jaar / Ook games zonder datum |
| `cal_hours` / `cal_past_days` | 12 / 30 | Releasekalender – Kijken elke (uren) [1–168] / Uitgekomen games nog tonen (dagen) [0–365] |
| `cal_view` | `month` | Releasekalender – De kalender opent als: `month` = Maand, `list` = Lijst |
| `cal_week` | `auto` | Releasekalender – De week begint op: `auto` = Zoals in het systeem, `monday` = Maandag, `sunday` = Zondag |
| `gn_on` | aan | Nieuws over je games – Nieuws over mijn games verzamelen (3.2.4) |
| `gn_games` | `all` | Nieuws over je games – Kijken bij: `all` = alle games van de bibliotheek / `played` = games die ik heb gespeeld / `recent` = games van de laatste twee weken (3.2.4) |
| `gn_notify` | `star` | Nieuws over je games – Melden bij nieuws over: `off` = geen game / `star` = games met een ster / `recent` = games van de laatste twee weken en met een ster / `played` = alle games die ik heb gespeeld / `all` = alle games (3.2.4) |
| `gn_tell` | `patch, news` | Nieuws over je games – Melden bij: `patch` = Patchnotes / `news` = Nieuws / `press` = Pers (3.2.4) |
| `gn_hours_recent` | 6 | Nieuws over je games – Games met een ster en van de laatste twee weken: elke (uren) [1–168] (3.2.4) |
| `gn_hours_played` | 24 | Nieuws over je games – Andere gespeelde games: elke (uren) [1–720] (3.2.4) |
| `gn_hours_rest` | 168 | Nieuws over je games – Al het andere: elke (uren) [6–2160] (3.2.4) |
| `gn_most_hour` | 240 | Nieuws over je games – Hoogstens zoveel vragen aan Steam per uur [10–1200] (3.2.4) |
| `gn_pause` | 2 | Nieuws over je games – Pauze tussen twee vragen (seconden) [1–60] (3.2.4) |
| `gn_each` | 5 | Nieuws over je games – Nieuwste berichten per game [1–20] (3.2.4) |
| `gn_keep_days` | 90 | Nieuws over je games – Berichten verdwijnen uit de lijst na (dagen) [7–730] (3.2.4) |
| `gn_bundle` | 60 | Nieuws over je games – Nieuws voor één melding verzamelen (minuten, 0 = meteen) [0–1440] (3.2.4) |
| `gn_press` | uit | Nieuws over je games – Ook artikelen van de pers (3.2.4) |
| `gn_guess` | aan | Nieuws over je games – Titels als "Update 1.2" tellen als patchnotes, ook zonder het merkteken van Steam (3.2.4) |
| `gn_translate` | aan | Nieuws over je games – De vertaalde tekst tonen waar die er is (3.2.4) |
| `gn_open_reads` | aan | Nieuws over je games – Openen markeert een bericht als gelezen (3.2.4) |
| `gn_unread` | uit | Nieuws over je games – Beginnen met alleen ongelezen berichten (3.2.4) |
| `gn_view` | `all` | Nieuws over je games – Eerst tonen: `all` = Alles / `patch` = Patchnotes / `news` = Nieuws / `press` = Pers (3.2.4) |
| `gn_desktop` | aan | Nieuws over je games – Melding op deze pc (3.2.4) |
| `gn_phone` | aan | Nieuws over je games – Melding op de telefoon (3.2.4) |
| `tripwire` / `tripwire_stall` / `tripwire_diff` | aan / aan / aan | Struikeldraad – Speeltijd bewaken (aanbevolen) / Melden als Steam geen speeltijd bijtelt / Melden als app en Steam verschillende uren tonen |
| `tripwire_minutes` | 120 | Struikeldraad – Minuten zonder nieuwe speeltijd tot de melding (30–1440, aanbevolen 120) |
| `tripwire_diff_hours` | 3 | Struikeldraad – Toegestaan verschil in uren (0,5–100, aanbevolen 3) |
| `tripwire_check_minutes` | 10 | Struikeldraad – Steam elke … minuten vragen (5–120, aanbevolen 10) |
| `tripwire_confirm` | 3 | Struikeldraad – Controles op rij tot de melding (1–20, aanbevolen 3) |
| `tripwire_repeat_hours` | 24 | Struikeldraad – Na … uur opnieuw aan hetzelfde probleem herinneren (0 = nooit, aanbevolen 24) |
| `tripwire_learn` / `tripwire_recovered` / `tripwire_desktop` / `tripwire_phone` | aan / aan / aan / aan | Struikeldraad – Leren hoe laat Steam meestal meldt en zo nodig langer wachten (aanbevolen) / Ook melden als alles weer klopt / Melding op deze pc / Melding op de telefoon |
| `tripwire_restart` | aan | Struikeldraad – Een spel dat Steam niet meer telt sluiten en herstarten (2.8.6) |
| `tripwire_catch_up` | aan | Struikeldraad – Tijd inhalen die bij Steam ontbreekt (2.8.6) |
| `tripwire_tries` | 2 | Struikeldraad – Pogingen per spel voordat de app opgeeft (2.8.6) |
| `tripwire_done_minutes` | 30 | Struikeldraad – Afgesloten spellen: toegestaan verschil in minuten (2.8.6) |
| `tripwire_ignore` | leeg | Struikeldraad – Deze spellen nooit controleren (AppID's, met komma's) |
| `dice_state` | `any` | Wat speel ik vandaag? – Welke games (2.8.0): `any` = alle, `new` = nooit echt gespeeld, `started` = begonnen, `forgotten` = vergeten |
| `dice_players` | `any` | Wat speel ik vandaag? – Wie speelt: `any` = maakt niet uit, `solo` = alleen, `coop` = samen (co-op), `couch` = op één bank, `multi` = multiplayer |
| `dice_installed` / `dice_genres` | `any` / `[]` | Wat speel ik vandaag? – Geïnstalleerd: `any`, `yes`, `no` / Genre |
| `dice_time` / `dice_time_from` / `dice_reviews` | 0 / 0 / 0 | Wat speel ik vandaag? – Uitgespeeld in hoogstens … uur [0–500] / Uitgespeeld in minstens … uur [0–500] / Minstens … % positieve recensies [0–100]; 0 = maakt niet uit |
| `dice_count` | 1 | Wat speel ik vandaag? – Games per worp [1–6] |
| `dice_weight` | `equal` | Wat speel ik vandaag? – Valt vaker: `equal` = alles gelijk, `new` = weinig gespeeld, `reviews` = goed beoordeeld, `short` = snel uit, `forgotten` = lang niet gespeeld |
| `dice_new_hours` / `dice_rest_days` / `dice_repeat` | 1 / 180 / 20 | Wat speel ik vandaag? – “Nooit echt gespeeld” tot … uur [0–100] / “Vergeten” na … dagen niet spelen [1–3650] / De laatste … voorstellen niet herhalen [0–500] |
| `dice_real` / `dice_free` / `dice_family` | aan / aan / aan | Wat speel ik vandaag? – Alleen echt spelen tellen: de idle-tijd van deze app aftrekken / Ook gratis games / Ook games van de Steam-familie |
| `dice_apps` / `dice_tools` / `dice_demos` / `dice_other` / `dice_unknown` / `dice_animate` | uit / uit / uit / uit / uit / aan | Wat speel ik vandaag? – Ook programma's / Ook tools / Ook demo's / Ook soundtracks en andere extra's / Ook games waarvan gegevens ontbreken / Dobbelsteen laten rollen |
| `chase_pace` / `chase_pace_hours` | `nonstop` / 12 | Inhaalcalculator – Mijn uren per dag (3.0.8): `nonstop` = de klok rond, `weeks` = zoals in de laatste twee weken, `own` = eigen getal [1–24] |
| `chase_lead` | 1 | Inhaalcalculator – Zoveel uren voorsprong gelden als ingehaald |
| `chase_still` / `chase_same` / `chase_nonstop` | aan / aan / aan | Inhaalcalculator – Deze gevallen tonen: Als hij stopt / Als hij zo doorgaat / Als hij 24/7 draait |
| `chase_sort` | `hours` | Inhaalcalculator – Volgorde: `hours` = meeste uren eerst, `soon` = snelst ingehaald eerst |
| `chase_refresh_hours` | 12 | Inhaalcalculator – Openbare profielen opnieuw lezen na … uur (0 = alleen met de knop) |
| `chase_game` / `chase_rivals` | 0 / `{}` | Inhaalcalculator – Game zoeken (AppID) / Speler |
| `dice_conds` / `dice_match` | `[]` / `all` | Wat speel ik vandaag? – Eigen voorwaarden / Een game past als die voldoet aan: `all` = alle voorwaarden, `any` = minstens één voorwaarde |
| `dice_never` / `dice_last` | `[]` / `[]` | Wat speel ik vandaag? – Nooit voorstellen (AppIDs) / De laatste … voorstellen niet herhalen (AppIDs) |
| `awake_on` | aan | Slaapstand pc – Pc wakker houden zolang er iets draait (2.7.9) |
| `awake_parts` | `playtime, achievements, free, cards` | Slaapstand pc – Wakker houden voor: `playtime` = Speeltijd, `achievements` = Prestaties, `free` = Gratis pakketten, `cards` = Kaarten farmen |
| `awake_display` / `awake_paused` / `awake_standby` / `awake_battery` | uit / aan / uit / uit | Slaapstand pc – Ook het scherm aan laten / Ook als iets alleen wacht (eigen spel, schema, internet, Steam) / Ook als er alleen op nieuwe spellen wordt gewacht / Ook op de accu |
| `awake_battery_min` | 30 | Slaapstand pc – Op de accu alleen tot (procent) [5–100] |
| `inv_on` | uit | Onzichtbaar voor vrienden – Verberg me voor vrienden terwijl spellen draaien (3.2.9) |
| `inv_status` | `invisible` | Onzichtbaar voor vrienden – Status intussen: `invisible` = Onzichtbaar, chat blijft werken (aanbevolen) / `offline` = Offline, zonder chat (3.2.9) |
| `inv_after` | `before` | Onzichtbaar voor vrienden – Status daarna: `before` = Zoals eerst (aanbevolen) / `online` = Online / `away` = Afwezig / `busy` = Bezig / `nothing` = Verborgen blijven (3.2.9) |
| `inv_parts` | `playtime, achievements, cards` | Onzichtbaar voor vrienden – Verberg me tijdens: `playtime` = Speeltijd / `achievements` = Prestaties / `cards` = Kaarten farmen (3.2.9) |
| `inv_paused` | aan | Onzichtbaar voor vrienden – Ook tijdens pauzes verborgen blijven (3.2.9) |
| `inv_own` | uit | Onzichtbaar voor vrienden – Toon me als ik zelf speel (3.2.9) |
| `inv_delay` | 60 | Onzichtbaar voor vrienden – Terug na het laatste spel (seconden) [0–3600] (3.2.9) |
| `inv_respect` | aan | Onzichtbaar voor vrienden – Mijn status met rust laten als ik hem intussen heb gewijzigd (3.2.9) |
| `inv_strict` | uit | Onzichtbaar voor vrienden – Spellen pas starten als ik verborgen ben (3.2.9) |
| `inv_window` | uit | Onzichtbaar voor vrienden – Alleen op bepaalde uren (3.2.9) |
| `inv_from` | 8 | Onzichtbaar voor vrienden – Van (uur) [0–23] (3.2.9) |
| `inv_to` | 18 | Onzichtbaar voor vrienden – Tot (uur) [0–23] (3.2.9) |
| `inv_tell` | `trouble` | Onzichtbaar voor vrienden – Melding op pc en telefoon: `trouble` = Alleen als er iets misgaat / `all` = Elke keer / `none` = Nooit (3.2.9) |
| `after_action` | `none` | Slaapstand pc – Als alles klaar is: `none` = Aan blijven, `sleep` = Slaapstand, `hibernate` = Sluimerstand, `shutdown` = Afsluiten |
| `after_parts` | `playtime, achievements, free, cards` | Slaapstand pc – Dit moet klaar zijn |
| `after_idle_minutes` / `after_countdown` / `after_snooze` | 10 / 120 / 30 | Slaapstand pc – Niemand aan muis en toetsenbord sinds (minuten, 0 = negeren) [0–240] / Aftelling om te annuleren (seconden) [30–3600] / "Later" wacht (minuten) [5–480] |
| `after_schedule` / `after_respect` / `after_repeat` | uit / aan / uit | Slaapstand pc – Het einde van de schema-uren telt als klaar / Wachten zolang een ander programma de pc wakker houdt (film, download) / Elke keer (anders één keer, daarna blijft hij weer aan) |
| `after_window` / `after_from` / `after_to` | uit / 22 / 7 | Slaapstand pc – Alleen op bepaalde uren / Van (uur) / Tot (uur) |
| `after_desktop` / `after_phone` | aan / aan | Slaapstand pc – Melding op deze pc / Melding op de telefoon |
| `cost_on` | aan | Stroomkosten – Stroomkosten tonen (3.0.9) |
| `cost_watts` | 60 | Stroomkosten – Verbruik van de pc tijdens het idlen (watt) [1–3000] (3.0.9) |
| `cost_price` / `cost_currency` | 0.373 / `EUR` | Stroomkosten – Prijs per kWh [0–10000] / Valuta (3.0.9) |
| `cost_anyway` | `never` | Stroomkosten – Zou de pc toch al aan staan?: `never` = Nee, hij draait alleen voor het idlen, `hours` = Ja, op bepaalde uren, `always` = Ja, altijd (3.0.9) |
| `cost_from` / `cost_to` | 8 / 23 | Stroomkosten – Toch al aan vanaf (uur) / Toch al aan tot (uur) (3.0.9) |
| `cost_days` | `0, 1, 2, 3, 4, 5, 6` | Stroomkosten – Op deze dagen: `0` = Ma, `1` = Di, `2` = Wo, `3` = Do, `4` = Vr, `5` = Za, `6` = Zo (3.0.9) |
| `cost_extra_watts` | 5 | Stroomkosten – Extra verbruik door idlen als de pc toch al aan staat (watt) [0–1000] (3.0.9) |
| `cost_parts` | `playtime, achievements` | Stroomkosten – Wat meetelt: `playtime` = Speeltijd, `achievements` = Prestaties (3.0.9) |
| `cost_main` | `month` | Stroomkosten – Groot getal: `today` = Vandaag, `week` = Laatste 7 dagen, `month` = Deze maand, `year` = Dit jaar, `all` = Alles wat is vastgelegd (3.0.9) |
| `cost_night` | uit | Stroomkosten – Tweede prijs op bepaalde uren (nachttarief) (3.0.9) |
| `cost_night_price` / `cost_night_from` / `cost_night_to` | 0.3 / 22 / 6 | Stroomkosten – Tweede prijs per kWh [0–10000] / Tweede prijs vanaf (uur) / Tweede prijs tot (uur) (3.0.9) |
| `net_watch` | aan | Internetstoring – Merken wanneer het internet weg is (aanbevolen) (2.5.1) |
| `net_check_minutes` | 1 | Internetstoring – Elke … minuten controleren of er internet is (1–60, aanbevolen 1) (2.5.1) |
| `net_compare` | aan | Internetstoring – Daarna met Steam vergelijken (aanbevolen) (2.5.1) |
| `net_compare_minutes` | 120 | Internetstoring – Zoveel minuten krijgt Steam om te melden (30–720, aanbevolen 120) (2.5.1) |
| `net_catch_up` | aan | Internetstoring – Ontbrekende speeltijd en prestaties inhalen (aanbevolen) (2.5.1) |
| `net_min_minutes` | 2 | Internetstoring – Storingen pas melden vanaf zoveel minuten (0–120, aanbevolen 2) (2.5.1) |
| `net_note_back` | aan | Internetstoring – Melden als het internet terug is (aanbevolen) (2.5.1) |
| `net_note_result` | aan | Internetstoring – Uitkomst van de vergelijking melden (aanbevolen) (2.5.1) |
| `net_board` | aan | Internetstoring – Uitkomst eenmaal als bord in de telefoonapp tonen (aanbevolen) (2.5.1) |
| `net_desktop` | aan | Internetstoring – Melding op deze pc (2.5.1) |
| `net_phone` | aan | Internetstoring – Melding op de telefoon (2.5.1) |
| `net_keep` | aan | Internetstoring – Geschiedenis van de internetstoringen bewaren. Elke storing komt met begin, einde en duur in de cachedatabase van deze pc, samen met de uitkomst van de vergelijking met Steam. Pc en telefoon tonen het onder 'Internet en IP-adressen'. (2.8.5) |
| `net_keep_days` | 365 | Internetstoring – Storingen bewaren (dagen). 0 = altijd. Hooguit de nieuwste 5.000 storingen blijven. (2.8.5) |
| `net_keep_short` | aan | Internetstoring – Ook korte storingen zonder melding opschrijven (2.8.5) |
| `net_public_ip` | aan | Internetstoring – Adres op het internet opzoeken. Vraagt Cloudflare vanaf welk adres deze pc komt, alleen als iemand het overzicht op de pc of telefoon bekijkt. Verder wordt niets verzonden. (2.8.5) |

## Bibliotheek
| Sleutel | Standaard | Betekenis |
|---|---|---|
| `include_games` / `include_free` / `include_apps` / `include_tools` / `include_extra` | aan | wat als bibliotheek telt |
| `include_demos` | uit | Demo's. Uit: geen enkele demo krijgt speeltijd, hoe hij ook gestart zou worden. Steam zelf zegt wat een demo is, niet de naam. (4.0.6) |
| `include_unclear` | uit | Titels die Steam niet indeelt. Steam zegt niet of dit demo's zijn. Zolang dit uit staat, krijgen ze geen speeltijd. (4.0.6) |
| `extra_appids` | leeg | handmatig toegevoegde AppID's |
| `excluded` | anti-cheat-games | worden nooit gestart |
| `hidden_games` | `[]` | Verborgen games (AppIDs) (3.2.2) |
| `hide_places` | `library, tools, files, phone` | Verbergen in: `library` = Speeltijd en prestaties, `tools` = Statistieken, rapporten en hulpmiddelen, `files` = Savegames, screenshots en Workshop, `phone` = Telefoonapps, spraak en AI (3.2.2) |
| `hide_running` | off | Een verborgen game tonen zolang die draait (3.2.2) |
| `hide_alone` | off | Verborgen games niet laten draaien en geen prestaties ontgrendelen (3.2.2) |
| `hide_sums` | on | Verborgen games meetellen in totalen en voortgang (3.2.2) |
| `hide_note` | on | Onder de lijst tonen hoeveel games verborgen zijn (3.2.2) |
| `auto_refresh_minutes` | 3 | bibliotheek herladen tijdens het lopen, 0 = uit |
| `watch_for_new_games` | aan | stand-by in plaats van stoppen |
| `pic_library` / `pic_steam_lookup` / `pic_sgdb` | aan / aan / aan | Spelafbeeldingen – Afbeeldingen in de bibliotheeklijst tonen / Afbeelding van nieuwere spellen bij Steam opzoeken / Gaten vullen vanuit SteamGridDB (1.6.8) |
| `sgdb_key` | leeg | SteamGridDB-sleutel. Gratis: log daar in met Steam en kopieer de sleutel van de API-pagina. Hij wordt versleuteld opgeslagen. |
| `pic_sgdb_style` | `any` | Stijl van SteamGridDB-afbeeldingen: `any` = Best beoordeeld, elke stijl, `alternate` = Ander artwork, `blurred` = Vage achtergrond, `white_logo` = Wit logo, `material` = Vlak en eenvoudig, `no_logo` = Zonder logo |
| `pic_sgdb_humor` / `pic_sgdb_nsfw` | uit / uit | Grappige afbeeldingen toestaan / Als 18+ gemarkeerde afbeeldingen toestaan |
| `pic_retry_days` | 14 | Ontbrekende afbeeldingen opnieuw zoeken na (dagen), 1–365 |
| `qt_pic_preload` / `qt_pic_prefetch` / `qt_pic_memory_mb` | aan / aan / 256 | Python: Alle opgeslagen afbeeldingen na de start in het geheugen laden (aanbevolen) / Ontbrekende afbeeldingen van de hele bibliotheek rustig bij Steam ophalen (aanbevolen) / Geheugen voor afbeeldingen (MB, 256 aanbevolen), 8–8192 (1.7.2, 1.7.4) |
| `pic_store_lists` | aan | Ook afbeeldingen tonen in de winkelzoekfunctie en bij Free Packages (1.7.4) |
| `spic_on` / `spic_paused` | uit / uit | Afbeeldingen van de hele Steam-winkel / Door jou gepauzeerd (1.7.4) |
| `spic_scope` | `store` | Welke afbeeldingen: `store` = Hele winkel (bibliotheek en verlanglijst eerst), `library` = Alleen mijn bibliotheek, `wishlist` = Alleen mijn verlanglijst (1.7.4) |
| `spic_size` | `normal` | Grootte van de afbeeldingen: `small` = Klein, 231 x 87 (elk ongeveer 12 KB), `normal` = Normaal, 460 x 215 (elk ongeveer 42 KB, aanbevolen), `large` = Groot, 920 x 430 (elk ongeveer 95 KB) (1.7.4) |
| `spic_games` / `spic_dlc` / `spic_demos` / `spic_software` / `spic_other` / `spic_soon` | aan / aan / aan / aan / aan / aan | Afbeeldingen van spellen / Afbeeldingen van DLC / Afbeeldingen van demo's / Afbeeldingen van software / Al het andere (soundtracks, video's, mods, hardware) / Ook wat nog niet uit is (1.7.4) |
| `spic_min_reviews` | 0 | Alleen spellen met minstens zoveel recensies (0 = alle) (1.7.4) |
| `spic_folder` | "" | Waar deze afbeeldingen staan (1.7.4) |
| `spic_cap_gb` / `spic_min_free_gb` | 0 / 5 | Maximale ruimte voor deze afbeeldingen (GB, 0 = geen grens) / Altijd vrij laten op de schijf (GB) (1.7.4) |
| `spic_parallel` / `spic_per_second` / `spic_mbit` | 6 / 20 / 0 | Afbeeldingen tegelijk (6 aanbevolen) / Maximaal aantal afbeeldingen per seconde (20 aanbevolen, spaart de servers van Steam) / Snelheidslimiet (Mbit/s, 0 = geen) (1.7.4) |
| `spic_when` | `always` | Wanneer laden: `always` = Altijd, op de achtergrond (aanbevolen), `idle` = Alleen als de app niets anders doet, `window` = Alleen op bepaalde uren (1.7.4) |
| `spic_from_hour` / `spic_to_hour` | 22 / 7 | Van (uur, 0–23) / Tot (uur, 0–23) (1.7.4) |
| `spic_pause_playing` / `spic_refresh_days` | aan / 90 | Pauzeren terwijl ik speel (aanbevolen) / Gewijzigde afbeeldingen zoeken na (dagen, 0 = nooit) (1.7.4) |
| `family_enabled` / `include_family` / `family_show_all` / `family_owner_column` / `family_playtime` | aan / aan / aan / aan / aan | Steam-familie (geleende spellen) (1.6.9) – Steam-familie uitlezen / Familie (geleend) / Ook leenbare spellen tonen die ik nooit heb gespeeld / Kolom "Eigenaar" in de bibliotheek tonen / Uitlezen wie welk spel wanneer speelde |
| `family_idle` / `family_achievements` | uit / uit | Geleende spellen laten draaien (speeltijd) / Achievements in geleende spellen ontgrendelen |
| `family_quiet_days` | 14 | Spel met rust laten als anderen het de laatste … dagen speelden (0 = uit) [0–365] |
| `family_min_copies` | 1 | Alleen spellen die de familie minstens … keer bezit [1–6] |
| `family_max_parallel` | 0 | Geleende spellen tegelijk (0 = geen eigen limiet) [0–32] |
| `family_guard_own_days` | 0 | Ook mijn eigen gedeelde spellen met rust laten als anderen ze de laatste … dagen speelden (0 = uit) [0–365] |
| `family_skip_members` | leeg | Nooit spellen van deze personen laten draaien (Namen of SteamID64, gescheiden door komma's) |
| `family_refresh_hours` | 24 | Steam na … uur opnieuw vragen [1–720] |

## Speeltijd
| Sleutel | Standaard | Betekenis |
|---|---|---|
| `skip_above_hours` | 100 | doel-speeltijd, 0 = geen doel |
| `hours_per_game` | 12 | bovengrens per run, 0 = geen |
| `max_parallel` | 30 | tegelijk (1–32) |
| `slot_share` | uit | Vrije achievement-plekken voor speeltijd gebruiken |
| `slot_share_total` | 32 | Plekken voor beide modi samen (1–32) |
| `slot_share_pick` | `most_left` | Welk spel plaatsmaakt: `most_left` = Het verst van zijn doel / `least_left` = Het dichtst bij zijn doel / `newest` = Laatst gestart / `longest_run` = Draait het langst |
| `slot_share_same_game` | aan | Draait het wachtende spel zelf al, dan gebruikt het zijn eigen plek |
| `playlist_active` | `""` | Wat draait (2.0.8): `""` = Hele bibliotheek / `@paid` = Alleen betaalde games / `@free` = Alleen gratis games / `@free_first` = Eerst gratis games, daarna betaalde / `@paid_first` = Eerst betaalde games, daarna gratis / `@touch` = Elke game kort spelen (3.0.3) / `id` = Playlists |
| `playlists` | `[]` | Playlists: `name`, `games` (≤ 32), `goal` = `endless` (tot je stopt) / `total` (tot elke game X u heeft) / `each` (X u per game, dan stoppen) / `app` (doel uit de instellingen), `hours`, `parallel` (Games tegelijk (0 = automatisch)), `order` = `list` (zoals in deze lijst) / `app` (zoals boven de bibliotheek gekozen), `excluded` (Ook games van de uitsluitingslijst draaien) |
| `playlist_paid` | `goal: app` | Alleen betaalde games: `goal`, `hours`, `parallel`, `unsold` (Ook games die Steam niet meer verkoopt (prijs onbekend)) |
| `playlist_split` | `goal: app` | Eerst gratis games, daarna betaalde / Eerst betaalde games, daarna gratis / Alleen gratis games: `goal`, `hours`, `parallel`, `fill` (De onderste tabel mag plekken gebruiken die de bovenste vrijlaat), `unknown` (Games zonder prijs), `family` (Games geleend van de familie) = `free` / `paid` / `skip` (3.0.3) |
| `touch_minutes` | `5` | Elke game kort spelen: Minuten per game, 1–600 (3.0.3) |
| `touch_games` | `all` | Welke games: `all` = Alle games door elkaar / `free_first` / `paid_first` / `free` / `paid` (3.0.3) |
| `touch_extra_minutes` | `1` | Extra minuten, 0–30. Steam telt hele minuten en iets vertraagd. Met een kleine reserve wordt het doel zeker gehaald. (3.0.3) |
| `touch_parallel` | `0` | Elke game kort spelen: Games tegelijk (0 = automatisch), 0–32 (3.0.3) |
| `run_save_restart` | `all` | Als je opslaat terwijl games draaien: `all` = Alle games stoppen, dan opnieuw beginnen / `needed` = Alleen games herstarten waarvan de tijd verandert. Voor de instellingen met een knop Opslaan. De gedraaide tijd telt hoe dan ook mee. (3.1.6) |
| `plan_active` | `""` | Welk plan draait: `id` (3.1.7) |
| `plans` | `[]` | Een plan bestaat uit blokken die na elkaar draaien. Elk blok zegt welke games, hoe lang en in welke volgorde. `name`, `blocks`: `games` = `all` / `paid` / `free` / `list:id`; `goal` = `hours` / `random` / `each` / `price` / `combo` / `beat` / `touch` / `list` / `endless`; `hours`, `cap`, `low`, `high`, `share`, `minutes`, `parallel`, `order`, `wait`, `remember` (3.1.7) |
| `list_start_tab` | `all` | Eerste lijst van een weergave: `all` = Alle / `open` = Open / `done` = Klaar / `skipped` = Overgeslagen (3.0.3) |
| `list_start_when` | `switch` | Wanneer selecteren: `switch` = Elke keer dat je van weergave wisselt / `start` = Alleen bij het starten, daarna onthoudt elke weergave haar lijst (3.0.3) |
| `list_start_playtime` | `""` | Eerste lijst van een weergave – Speeltijd: `""` = Zoals voor alle weergaven (3.0.3) |
| `list_start_achievements` | `""` | Eerste lijst van een weergave – Achievements: `""` = Zoals voor alle weergaven / `checked` = Gecontroleerd (3.0.3) |
| `list_start_free` | `""` | Eerste lijst van een weergave – Gratis pakketten: `""` = Zoals voor alle weergaven (3.0.3) |
| `slot_share_resume` | `first` | Gepauzeerde spellen gaan verder: `first` = als eerste, vóór alle andere / `queue` = in de normale volgorde |
| `slot_share_batch` | 1 | Plaatsmaken zodra zoveel spellen wachten |
| `slot_share_wait_minutes` | 60 | … of na zoveel minuten wachten (0 = nooit) |
| `slot_share_keep_minutes` | 5 | Spellen niet pauzeren die klaar zijn binnen (minuten) |
| `slot_share_min_run_minutes` | 0 | Elk spel minstens laten draaien (minuten) |
| `slot_share_return_seconds` | 30 | Plek teruggeven na (seconden) |
| `slot_share_slow_minutes` | 30 | Ontgrendelen geldt als traag vanaf (minuten per spel) |
| `slot_share_slow_max` | 0 | Trage ontgrendelingen tegelijk (0 = geen eigen limiet) |
| `playtime_order` | `least_left` | volgorde |
| `target_mode` | `hours` | `hours`, `price`, `combo`, `beat` |
| `price_source` / `price_goal` / `price_max_hours` / `price_country` / `itad_key` | `regular` / 0,00 / 0 / `DE` / leeg | doel prijs per uur |
| `paid_on` | uit | Betaalde prijzen – Aankoopgeschiedenis vanzelf inlezen (3.3.0) |
| `paid_days` | 1 | Betaalde prijzen – Opnieuw inlezen na dagen [1–30] (3.3.0) |
| `paid_else` | `regular` | Betaalde prijzen – Games zonder bekende aankoop: `regular` = Normale Steam-prijs gebruiken / `current` = Steam-prijs van vandaag gebruiken / `none` = Weglaten (3.3.0) |
| `paid_split` | `price` | Betaalde prijzen – Meerdere games in één aankoop: `price` = Verdelen naar de normale prijzen / `even` = Gelijk verdelen (3.3.0) |
| `paid_dlc` | uit | Betaalde prijzen – DLC's en soundtracks bij de prijs van de game tellen (3.3.0) |
| `paid_gifts` | aan | Betaalde prijzen – Cadeaus voor anderen als uitgave tellen (3.3.0) |
| `paid_ingame` | aan | Betaalde prijzen – Aankopen in games als uitgave tellen (3.3.0) |
| `paid_guard` | aan | Betaalde prijzen – Terugbetaalbescherming telt vanaf de echte aankoopdag (3.3.0) |
| `paid_tell` | `deadline, cheaper` | Betaalde prijzen – Melden bij: `deadline` = De terugbetaaltermijn loopt bijna af / `cheaper` = Een game die ik nog kan teruggeven is goedkoper (3.3.0) |
| `paid_tell_days` | 2 | Betaalde prijzen – Dagen voor het einde melden [1–13] (3.3.0) |
| `paid_cheaper` | 20 | Betaalde prijzen – Melden vanaf zoveel procent goedkoper [1–90] (3.3.0) |
| `paid_desktop` | aan | Betaalde prijzen – Melding op deze pc (3.3.0) |
| `paid_phone` | aan | Betaalde prijzen – Melding op de telefoon (3.3.0) |
| `beat_kind` / `beat_next_best` / `beat_factor` / `beat_extra_hours` / `beat_min_hours` / `beat_max_hours` / `beat_min_reports` / `beat_missing` | `main` / `true` / 100 / 0 / 0 / 0 / 1 / `skip` | uitspeeltijd als doel (1.6.4) |
| `igdb_client_id` / `igdb_client_secret` / `beat_column` / `beat_cache_days` | – / – / `true` / 30 | toegang tot IGDB, kolom in de bibliotheek, dagen tot IGDB opnieuw wordt gevraagd (1.6.4) |
| `refund_guard` / `refund_guard_days` / `refund_guard_hours` | aan / 14 / 2,0 | terugbetalingsbescherming |
| `licence_check` / `licence_retry_days` | aan / 7 | Spellen zonder licentie overslaan / Steam opnieuw vragen na (dagen) [1–365] (1.7.5) |
| `dlc_check` | aan | Achievements overslaan van DLC's die niet op het account staan (2.4.5) |
| `dlc_archived` | aan | Ook gearchiveerde achievements overslaan (2.4.5) |
| `dlc_button` | aan | "Ontbrekende DLC's" boven de lijst tonen (2.4.5) |
| `dlc_prices` | aan | Opzoeken wat de ontbrekende DLC's kosten (2.4.5) |
| `dlc_retry_days` | 7 | Zulke spellen opnieuw controleren na (dagen) (2.4.5) |
| `dlc_click_minutes` | 10 | Opnieuw controleren nadat een DLC in Steam is geopend (minuten) (2.4.5) |
| `dlc_price_hours` | 24 | Prijzen van ontbrekende DLC's bewaren (uren) (2.4.5) |
| `achs_on` | aan | Pagina "Sets" in het achievementsvenster (2.5.9) |
| `achs_run` | aan | De automatische modus houdt zich aan de doelen (2.5.9) |
| `achs_goal` | 100 | Doel per set (%) (2.5.9) |
| `achs_goal_dlc` | 100 | Doel per DLC-set (%) (2.5.9) |
| `achs_pick` | common | Welke eerst onder 100 %: `common` = Meest voorkomende eerst (aanbevolen), `rare` = Zeldzaamste eerst, `order` = In de volgorde van het spel, `random` = Willekeurig (2.5.9) |
| `achs_sort` | steam | Volgorde van de sets: `steam` = Zoals op Steam, `name` = Op naam, `least` = Minste voortgang eerst, `most` = Meeste voortgang eerst, `size` = Grootste set eerst (2.5.9) |
| `achs_show` | all | Sets die eerst worden getoond: `all` = Alle sets, `open` = Nog te doen, `done` = Op hun doel, `closed` = Onbereikbaar (2.5.9) |
| `achs_single` | aan | Ook bij spellen met één set (2.5.9) |
| `achs_column` | aan | Kolom "Set" in de lijst met achievements (2.5.9) |
| `achs_english` | uit | Namen van de sets in het Engels (2.5.9) |
| `pause_when_playing` / `pause_ignore` | aan / leeg | pauze als je zelf speelt |
| `limit_watch` | aan | Melden als ik zelf een spel start en alle Steam-plekken bezet zijn (1.9.9) |
| `limit_watch_action` | `room` | Wat er dan gebeurt: `tell` = Alleen melden / `room` = Melden, en een idle-spel maakt plaats |
| `limit_watch_pick` | `most_left` | Welk spel plaatsmaakt: `most_left` = Het verst van zijn doel / `least_left` = Het dichtst bij zijn doel / `newest` = Laatst gestart / `longest_run` = Draait het langst |
| `limit_watch_total` | 32 | Vol boven dit aantal spellen (1–32) |
| `limit_watch_seconds` | 5 | Controleren om de (seconden) |
| `limit_watch_after_seconds` | 0 | Pas als mijn spel zo lang loopt (seconden) |
| `limit_watch_repeat_minutes` | 0 | Opnieuw herinneren om de (minuten, 0 = één keer per spel) |
| `limit_watch_desktop` | aan | Melding op deze pc |
| `limit_watch_phone` | aan | Melding in de telefoon-app |
| `limit_watch_room_default` | aan | De eenmalige overstap op `room` (2.1.7) is gedaan |
| `other_device_enabled` / `other_device_action` / `other_device_modes` | aan / `pause` (`notify`) / `playtime, achievements, cards` | Spelen op een ander apparaat |
| `other_device_check_seconds` / `other_device_resume_minutes` / `other_device_error_minutes` | 60 / 2 / 15 | Seconden tussen twee controles / Minuten wachten nadat de game stopt / Doorgaan na zoveel minuten zonder antwoord (0 = blijven wachten) |
| `other_device_devices` / `other_device_profile` / `other_device_nonsteam` / `other_device_skip_devices` | aan / aan / uit / leeg | Mijn aangemelde Steam-apparaten raadplegen (Steam-login) / Steam-profiel raadplegen (Web API-sleutel) / Ook niet-Steam-games meetellen (alleen apparatenlijst) / Apparaten die niet meetellen |
| `rank_card` | aan | De ranglijstjager op de statistiekpagina tonen (1.9.5) |
| `rank_cards_first` | aan | Cijferkaarten boven de ranglijstjager tonen (3.0.1) |
| `rank_view` | `all` | Aftellen en doelen voor: `all` = Alles / `paid` = Alleen betaalde games / `known` = Telt voor Steam (2.4.9) |
| `rank_table` | aan | Tabel “alles / alleen betaalde games” tonen (2.4.9) |
| `rank_goal_mode` | `list` | Doelen: `list` = uit een lijst / `step` = om de zoveel uur |
| `rank_goals` | `10000; 20000; 50000; 100000; 250000; 500000; 1000000` | Lijst met doelen. Gescheiden door puntkomma's, 50k mag ook. Met een naam wordt het een rivaal: Vriend = 40k. Rivalen tellen in beide standen. |
| `rank_step_hours` | 2000 | Een doel om de … uur |
| `rank_step_rows` | 5 | Hoeveel ervan tonen |
| `rank_far_goal` | 100000 | Tweede doel ernaast, in uren (0–100000000). Een ver doel met een eigen aftelling, naast die van de volgende etappe. 0 zet het uit; is het bereikt, dan verdwijnt het. |
| `rank_stripes` | `rows` | Lijst met plaatsen en doelen afwisselend kleuren: `rows` = om de andere rij / `columns` = om de andere kolom / `both` = rijen en kolommen / `off` = helemaal niet (3.0.1) |
| `rank_clock` | `seconds` | Aftellen: `seconds` = op de seconde / `minutes` = op de minuut / `days` = in dagen |
| `rank_titles` | aan | Mijn rangtitel tonen |
| `rank_decimals` | 3 | Decimalen van de totale speeltijd (0–20). Voor het grote getal op de statistiekenpagina en in de telefoon-app; kleine kaarten blijven kort. Steam telt zelf alleen minuten, alles wat fijner is telt het programma live door. De klok daarvan eindigt bij nanoseconden: ps, fs en as zijn pure show. |
| `rank_split` | aan | Vanaf 4 decimalen opsplitsen in uren, minuten, seconden, milliseconden enzovoort |
| `rank_live_rate` | 10 | Updates per seconde bij opsplitsing (1–30) |
| `rank_days` | `total` | Totale speeltijd eronder in dagen omrekenen: `total` = Dagen met een decimaal (730,4 dagen) / `split` = Dagen, uren, minuten en seconden / `off` = Uit |
| `rank_pace` | `auto` | Tempo: `auto` = automatisch / `measured` = gemeten door de app / `two_weeks` = laatste twee weken volgens Steam / `plan` = beste geval (alle plekken dag en nacht) |
| `rank_window_days` | 7 | Meten over de laatste … dagen |
| `rank_min_hours` | 12 | De meting vertrouwen na … uur |
| `rank_history_days` | 0 | Gemeten verloop … dagen bewaren. 0 = voor altijd. Het verloop is één getal per uur, later één per dag. |
| `rank_count_free` | aan | Gratis spellen meetellen |
| `rank_count_apps` | aan | Programma's meetellen |
| `rank_count_tools` | aan | Tools meetellen (4.0.6) |
| `rank_count_family` | uit | Geleende gezinsspellen meetellen |
| `rank_paid_unsold` | uit | Games die niet meer verkocht worden als betaald tellen (2.4.9) |
| `rank_ladder` | uit | Steam Ladder naar mijn plaats vragen. Stuurt je Steam-ID en je sleutel naar steamladder.com, verder niets. Alles hierboven werkt ook zonder. (2.1.2) |
| `ladder_key` | `""` | Steam Ladder-sleutel. Komt uit je account op steamladder.com. Hij wordt versleuteld opgeslagen. |
| `rank_ladder_area` | `country` | Rivalen tonen uit: `country` = mijn land / `region` = mijn regio (3.0.0) / `world` = de hele wereld |
| `rank_ladder_minutes` | 10 | Cijfers van Steam Ladder opnieuw laden elke … minuten. 0 = alleen met de knop. (3.0.0) |
| `rank_ladder_rows` | 5 | Hoeveel rivalen tonen |
| `rank_ladder_patron` | uit | Ik ben Steam Ladder-patron. Steam Ladder werkt je profiel dan elk uur vanzelf bij. De app zet dat niet meer in gang en laadt alleen nog de cijfers. (4.0.7) |
| `rank_ladder_refresh` | aan | Steam Ladder mijn profiel opnieuw laten lezen vóór het vragen. Anders kan je plaats op oude uren berusten. Hoogstens elke 4 uur. (2.9.2) |
| `rank_ladder_refresh_hours` | 4 | Mijn uren opnieuw laten lezen elke … uur. Op vaste tijden, geteld vanaf middernacht. 4 = om 0, 4, 8, 12, 16 en 20 uur. Weigert Steam Ladder, dan probeert de app het elke minuut opnieuw. (3.0.0) |
| `rank_places` | aan | De volgende plaatsen tonen, ook ver onder de top 100 (2.9.2) |
| `rank_place_rows` | 5 | Zoveel volgende plaatsen tonen (2.9.2) |
| `rank_place_step` | 0 | Stappen tussen de plaatsen. 1 = elke plaats. 0 = automatisch: ronde getallen die bij je plaats passen. (2.9.2) |
| `rank_place_since` | `day` | Mijn plaats vergelijken met: `day` = de dag ervoor, `week` = een week geleden, `month` = een maand geleden, `start` = de allereerste keer (2.9.2) |
| `party_on` | aan | Vieren wanneer de totale speeltijd een doel bereikt (3.0.7) |
| `party_goals` | `20000` | Doelen om te vieren. Scheid ze met ; en geef ze een naam als je wilt: 20k; Halverwege = 50000 (3.0.7) |
| `party_source` | `own` | Vieren: `own` = alleen deze doelen / `countdown` = de doelen van het aftellen / `both` = allebei (3.0.7) |
| `party_view` | `all` | Het totaal dat telt: `all` = Alles / `paid` = Alleen betaalde games / `known` = Telt voor Steam (3.0.7) |
| `party_late_days` | 7 | Een feestje tot … dagen later inhalen. Voor doelen die bereikt zijn voordat de app ze kon vieren. 0 = nooit. (3.0.7) |
| `party_show` | `note` | Op de pc: `note` = een kleine melding met een knop / `open` = meteen de afbeelding, als het venster vooraan staat / `off` = niets, alleen een regel in de statistieken (3.0.7) |
| `party_animate` | aan | Een beetje confetti laten vallen (3.0.7) |
| `party_wait_play` | aan | Wachten zolang ik zelf speel (3.0.7) |
| `party_quiet` | aan | Wachten tijdens de stille uren (3.0.7) |
| `party_quiet_from` | 22 | Stil vanaf (uur) (3.0.7) |
| `party_quiet_to` | 8 | Stil tot (uur) (3.0.7) |
| `party_phone` | aan | Ook de telefoon-app laten weten (3.0.7) |
| `party_humor` | aan | Eén droge zin onder het getal (3.0.7) |
| `party_pic_form` | `wide` | Formaat: `wide` = breed (1920 × 1080) / `square` = vierkant (1080 × 1080) / `story` = staand (1080 × 1920) (3.0.7) |
| `party_pic_look` | `auto` | Kleuren: `auto` = zoals het venster / `dark` = donker / `light` = licht (3.0.7) |
| `party_pic_name` | – | Naam op de afbeelding. Laat leeg voor een afbeelding zonder naam. (3.0.7) |
| `party_pic_date` | aan | Datum op de afbeelding (3.0.7) |
| `party_pic_days` | aan | Dagen aan één stuk op de afbeelding (3.0.7) |
| `party_pic_games` | aan | Aantal games op de afbeelding (3.0.7) |

## Prestaties
| Sleutel | Standaard | Betekenis |
|---|---|---|
| `achievements_max_parallel` | 1 | tegelijk |
| `achievements_max` | 0 | maximaal per game, 0 = alle |
| `achievements_delay_seconds` / `achievements_delay_max_seconds` | 0 / 0 | pauze tussen prestaties |
| `achievements_natural` | uit | veelvoorkomende eerst |
| `ach_pace_mode` | `manual` | Volgorde en pauzes: `manual` = Handmatig (eigen pauze in seconden) / `global` = Op basis van de wereldwijde ontgrendelpercentages / `friend` = Zoals het openbare profiel van een vriend |
| `ach_pace_basis` | `game` | Tijd opgeven als `game` = uren per spel / `achievement` = gemiddelde minuten per achievement |
| `ach_pace_hours` | 10 | Uren voor alle achievements van een spel |
| `ach_pace_minutes` | 15 | Minuten per achievement (gemiddeld) |
| `ach_pace_even_share` | 25 | Deel van de tijd dat gelijk wordt verdeeld (%) |
| `ach_pace_jitter` | 30 | Willekeurige afwijking per pauze (± %) |
| `ach_pace_min_gap_seconds` | 20 | Kortste pauze (seconden) |
| `ach_pace_max_gap_minutes` | 180 | Langste pauze (minuten, 0 = geen limiet) |
| `ach_pace_first_delay_minutes` | 5 | Wachttijd voor de eerste achievement (minuten) |
| `ach_pace_friend` | – | Vriend (SteamID64, profiellink of eigen naam) |
| `ach_pace_friend_speed` | 1 | Snelheid (2 = twee keer zo snel als de vriend) |
| `ach_pace_missing` | `global` | Achievements die de vriend niet heeft: `global` = daarna ontgrendelen op wereldwijd percentage / `blend` = ertussen ontgrendelen, waar het wereldwijde percentage past / `skip` = vergrendeld laten |
| `ach_pace_fallback` | `global` | Als het profiel niets toont voor een spel: `global` = de wereldwijde percentages gebruiken / `skip` = het spel met rust laten |
| `ach_pace_more` | – | Meer profielen (gescheiden door komma's) (2.5.4) |
| `ach_pace_pick` | `first` | Bij meerdere profielen: `first` = het eerste nemen dat past / `most` = het profiel met de meeste achievements nemen (2.5.4) |
| `ach_pace_take` | `both` | Uit het profiel overnemen: `both` = volgorde en pauzes / `order` = alleen de volgorde (2.5.4) |
| `ach_pace_stretch` | `speed` | Lengte van een spel: `speed` = zoals in het profiel, aangepast door de snelheid / `total` = uitrekken of inkorten tot de tijd hieronder (2.5.4) |
| `ach_pace_min_cover` | 20 | Achievements met tijdstip die het profiel moet hebben (%, 0 = maakt niet uit) (2.5.4) |
| `ach_pace_max_bulk` | 50 | Profiel overslaan als er meer tegelijk kwamen (%, 100 = nooit) (2.5.4) |
| `ach_pace_keep_days` | 30 | Sjablonen bewaren (dagen, 0 = Steam elke keer vragen) (2.5.4) |
| `ach_pace_night` | uit | 's Nachts niets ontgrendelen (2.5.4) |
| `ach_pace_night_from` | 23 | Stil vanaf (uur) (2.5.4) |
| `ach_pace_night_to` | 7 | Stil tot (uur) (2.5.4) |
| `ach_pace_night_spread` | 45 | Na de nacht willekeurig tot … minuten later doorgaan (2.5.4) |
| `ach_pace_games` | – | Eigen profiel voor dit spel (2.5.4) |
| `ach_fast_*` | `effort`, 0, 0, 0 … | Snelste 100 %: volgorde (`effort`, `rarest`, `open`, `progress`, `hours`), hoogste aantal open achievements, laagste percentage, laagste voortgang, welke games wegblijven, gewicht van zeldzame |
| `ach_rates_days`, `ach_scan_parallel`, `ach_scan_delay_ms` | 30, 4, 200 | Hoe lang wereldwijde percentages geldig blijven, tegelijk gelezen games, pauze tussen twee verzoeken |
| `ach_guide_*` | `steam` | Gidsen zoeken: site (`steam`, `google`, `duckduckgo`, `bing`, `youtube`, `custom`), eigen adres, extra woorden, exacte woordgroep, volgorde op Steam |
| `ach_chart_*` | 90, `day`, `auto` | Grafiek: periode in dagen (0 = alles), staaf per `day`/`week`/`month`/`year`, bron, logaritmische schaal, lopend totaal |
| `ach_count_library` | aan | elke prestatie van de bibliotheek tellen |
| `ach_count_steam` | aan | tellen zoals het Steam-profiel (1.0.9) |
| `ach_table_on` | aan | Tabel "bibliotheek, gratis pakketten, heel Steam" tonen op het tabblad Prestaties (2.2.1) |
| `ach_table_games` | aan | Kolom met het aantal spellen (2.2.1) |
| `ach_table_have` | aan | Kolom met wat je al hebt (2.2.1) |
| `ach_table_gone` | uit | Ook spellen meetellen die niet meer te koop zijn (2.2.1) |
| `ach_table_only_games` | uit | "Alle spellen op Steam": alleen echte spellen, geen demo's of software (2.2.1) |
| `perfect_on` | `true` | Games met 100 % in de gaten houden (3.2.0) |
| `perfect_hours` | `12` | Kijken elke (uren) (1–168) (3.2.0) |
| `perfect_tell` | `["new", "gone"]` | Melden bij: `new` Er kwamen nieuwe achievements bij / `gone` Achievements zijn gereset / `back` Een game staat weer op 100 % (3.2.0) |
| `perfect_min` | `1` | Melden vanaf zoveel nieuwe achievements (1–100) (3.2.0) |
| `perfect_again` | `"run"` | Wanneer de achievementmodus de nieuwe ontgrendelt: `run` De eerstvolgende keer dat hij loopt / `wait` Pas na een paar dagen / `hand` Alleen als ik het zeg (3.2.0) |
| `perfect_wait_days` | `7` | Zoveel dagen wachten (1–90) (3.2.0) |
| `perfect_family` | `false` | Ook geleende games uit de Steam-familie (3.2.0) |
| `perfect_keep_days` | `365` | Games die weer op 100 % staan in de lijst houden (dagen) (0–3650) (3.2.0) |
| `perfect_desktop` | `true` | Melding op deze pc (3.2.0) |
| `perfect_phone` | `true` | Melding op de telefoon (3.2.0) |
| `catalog_cache` | uit | antwoorden cachen voor elke app op Steam, niet alleen je bibliotheek (1.1.9) |
| `cache_dir` | leeg | eigen map voor alle caches; leeg = `<gegevensmap>\cache` (1.1.9) |
| `log_dir` | leeg | eigen map voor de logbestanden; leeg = gegevensmap (1.8.3) |
| `move_compare` | `content` | hoe een verplaatste kopie wordt vergeleken: `content` (inhoud) of `size` (grootte) (1.8.3) |
| `move_originals` | `delete` | originelen na het verplaatsen: `delete` (wissen) of `keep` (bewaren) (1.8.3) |
| `connect_settings` | `old` | wiens instellingen gelden bij het verbinden van een oude map: `old` (die van de map) of `new` (die van deze pc) (2.1.5) |
| `achievements_order` | `progress` | volgorde |

## Free Packages
| Sleutel | Standaard | Betekenis |
|---|---|---|
| `free_include_games` / `_demos` / `_dlc` / `_software` / `_soundtracks` / `_mods` | aan/uit/aan/aan/uit/uit | soorten |
| `free_only_achievements` / `free_only_trading_cards` | aan / uit | kenmerken |
| `free_skip_owned` / `free_owned_from_steam` / `free_precheck` / `free_skip_ignored` | aan | controles vóór het claimen |
| `free_only_wishlist` / `free_only_promos` | uit | beperken |
| `free_reload_search` / `free_reload_details` / `free_reload_auto_skips` / `free_reload_manual_skips` | aan / aan / aan / uit | Venster 🔄 Herladen: wat gewist wordt (laatste keuze wordt onthouden) |
| `free_window_limit` / `free_window_minutes` / `free_cooldown_minutes` | 30 / 90 / 91 | Steams activatielimiet |
| `free_random_checks` | 2 | willekeurige pakketten die na een weigering beslissen, 0 = tot er één lukt |
| `free_request_delay` | 1,5 | seconden tussen verzoeken |
| `free_include_playtests` / `free_playtest_request` | uit / uit | playtests als soort; toegang tot gesloten playtests aanvragen |
| `free_min_rating` / `free_min_reviews` / `free_keep_unrated` / `free_rating_from_base` | 0 / 0 / uit / aan | minimale beoordeling in %, minimaal aantal recensies, titels zonder recensies houden, beoordeling van het basisspel gebruiken |
| `free_tags_include` / `free_tags_exclude` / `free_tags_mode` | – / – / any | Steam-tag-ID's gewenst / ongewenst; `any` (één) of `all` (allemaal) |
| `free_languages` / `free_languages_mode` / `free_language_audio` / `free_keep_unknown` | – / any / uit / aan | Steam-taalnummers; `any` of `all`, alleen met volledige spraak, titels zonder gegevens houden |
| `free_pause_when_playing` / `free_pause_resume_minutes` | aan / 0 | claimen pauzeren terwijl je speelt; extra minuten na het sluiten van het spel |
| `free_watch_hours` / `free_watch_claim` | 0 / aan | wachter |
| `free_live` / `free_live_minutes` | aan / 5 | Steams lijst met wijzigingen lezen; minuten tussen twee keer kijken (1–1440) |
| `free_live_first` / `free_live_tell` | all / all | wat vooraan komt / wat wordt gemeld: `all`, `timed` (alleen met einddatum), `off` |
| `free_live_claim` | uit | vondsten meteen toevoegen, ook als Free Packages niet loopt |
| `free_live_unreleased` / `free_live_recheck_hours` / `free_live_keep_days` | aan / 6 / 30 | pakketten onthouden die nog niet uit zijn; elke … uur opnieuw bekijken; een vondst na … dagen vergeten |
| `free_live_catalog` | aan | gewijzigde games in de Steam-catalogus schrijven (vereist `catalog_cache`) |
| `free_dlc` | aan | Bij elke game naar gratis DLC's zoeken (2.4.6) |
| `free_dlc_own` | aan | Ook games die je al hebt (2.4.6) |
| `free_dlc_first` | new | Vooraan in de rij: `new` = DLC's van net toegevoegde games, `all` = Alle gratis DLC's, `off` = Geen, volgorde van de lijst houden (2.4.6) |
| `free_dlc_claim` | new | Toevoegen zonder "Start": `new` = Meteen nadat hun game is toegevoegd, `all` = Allemaal, `off` = Nooit, alleen als Free Packages loopt (2.4.6) |
| `free_dlc_always` | aan | Ook als DLC's hierboven uit staan (2.4.6) |
| `free_dlc_steam` | uit | DLC's in Steam openen die alleen Steam zelf kan toevoegen (2.4.6) |
| `free_dlc_tell` | aan | Melden als er gevonden zijn (2.4.6) |
| `free_dlc_days` | 14 | Een game opnieuw controleren na (dagen) (2.4.6) |
| `free_dlc_pause_ms` | 1000 | Pauze tussen twee verzoeken (ms) (2.4.6) |
| `pipeline_loop` | aan | doorlopende lus: volgende pakketten na de wachttijd (de andere pipelinestappen zijn in 1.0.5 verwijderd) |

## Hulpmiddelen
| Sleutel | Standaard | Betekenis |
|---|---|---|
| `cards_parallel` / `cards_check_minutes` | 4 / 20 | ruilkaarten |
| `cards_order` | fewest_drops | Volgorde: `fewest_drops` minste drops eerst, `most_drops` meeste drops eerst, `least_played` minst gespeeld eerst, `most_played` meest gespeeld eerst, `name` op naam, `appid` op AppID, `random` willekeurig (1.6.1) |
| `cards_warmup_hours` / `cards_warmup_parallel` | 0 / 20 | Opwarmen: spellen onder zoveel uur eerst samen laten draaien (0 = uit) / Spellen tegelijk tijdens het opwarmen (1.6.1) |
| `cards_mode` | `sweep` | Ruilkaarten – Hoe: `sweep` = In één keer (aanbevolen) / `all` = Allemaal tegelijk / `own` = Eigen waarden (3.0.4) |
| `cards_sweep_hours` | 3.0 | Ruilkaarten – Uren die een game eerst nodig heeft (3.0.4) |
| `cards_quick_minutes` | 5 | Ruilkaarten – Kijk naar nieuwe kaarten elke (minuten) (3.0.4) |
| `cards_skip_hours` | 6.0 | Ruilkaarten – Uren zonder kaart tot andere voorgaan (3.0.4) |
| `cards_hold_others` | aan | Ruilkaarten – Speeltijd en Prestaties zolang pauzeren (3.0.4) |
| `cards_tell` | `card` | Ruilkaarten – Melding op de telefoon: `card` = bij elke kaart / `game` = bij elke voltooide game / `end` = alleen als alles klaar is / `off` = nooit (3.0.4) |
| `cw_on` | uit | Kaartenwacht – Vanzelf naar openstaande ruilkaarten kijken (3.3.1) |
| `cw_hours` | 12 | Kaartenwacht – Kijken om de (uren) [1–168] (3.3.1) |
| `cw_do` | `start` | Kaartenwacht – Als er kaarten openstaan: `start` = Ophalen / `tell` = Alleen melden (3.3.1) |
| `cw_which` | `all` | Kaartenwacht – Welke kaarten tellen: `all` = Alle openstaande kaarten / `new` = Alleen wat er sinds de vorige keer bij kwam (3.3.1) |
| `cw_only` | uit | Kaartenwacht – Alleen de games met nieuwe kaarten doen (3.3.1) |
| `cw_min` | 1 | Kaartenwacht – Pas starten vanaf zoveel kaarten [1–100] (3.3.1) |
| `cw_busy` | `now` | Kaartenwacht – Als speeltijd of achievements lopen: `now` = Kaarten toch starten / `wait` = Wachten tot ze klaar zijn (3.3.1) |
| `cw_refund` | aan | Kaartenwacht – Games met rust laten die nog terug kunnen (3.3.1) |
| `cw_desktop` | aan | Kaartenwacht – Melding op deze pc (3.3.1) |
| `cw_phone` | aan | Kaartenwacht – Melding op de telefoon (3.3.1) |
| `market_sell_enabled` | off | Verkopen toestaan (altijd met voorbeeld en vraag) (1.6.1) |
| `market_strategy` | lowest | Prijsregel: `lowest` gelijk aan het goedkoopste aanbod, `undercut` net onder het goedkoopste aanbod, `median` mediaan van de laatste verkopen, `higher` de hoogste van aanbod en mediaan (1.6.1) |
| `market_undercut` | 1 | Onderbieden met (cent) (1.6.1) |
| `market_adjust_percent` | 0 | Prijs verhogen of verlagen (%) (1.6.1) |
| `market_min_price` | 0.05 | Laagste prijs die de koper betaalt (1.6.1) |
| `market_review_above` | 2 | Boven deze prijs alleen één voor één (0 = uit) (1.6.1) |
| `market_keep_copies` | 1 | Exemplaren van elk voorwerp die blijven (1.6.1) |
| `market_keep_foil` | on | Glimmende kaarten nooit verkopen (1.6.1) |
| `market_kinds` | card | “Voorstellen” kiest: `card` Kaart, `foil` Glimmende kaart, `booster` Boosterpack, `background` Achtergrond, `emoticon` Emoticon, `gems` Edelstenen, `other` Overig (1.6.1) |
| `market_exclude` | "" | Voorwerpen van deze spellen nooit verkopen (AppID's) (1.6.1) |
| `market_daily_items` | 50 | Hoogstens stuks per dag (0 = geen limiet) (1.6.1) |
| `market_daily_value` | 0 | Hoogstens bedrag per dag (0 = geen limiet) (1.6.1) |
| `market_price_pause` | 4 | Pauze tussen prijzen (seconden) (1.6.1) |
| `market_sell_pause` | 10 | Pauze tussen verkopen (seconden) (1.6.1) |
| `market_sell_block` | 0 | Langere pauze na zoveel items (0 = nooit) (3.2.5) |
| `market_sell_rest` | 5 | Duur van die pauze (minuten) (3.2.5) |
| `market_sell_waiting` | 0 | Wachten zolang er zoveel aanbiedingen onbevestigd zijn (0 = niet controleren) (3.2.5) |
| `market_sell_order` | `list` | Volgorde van verkopen: `list` = zoals in de lijst, `dear` = duurste eerst, `cheap` = goedkoopste eerst, `game` = game voor game (3.2.5) |
| `market_backoff_minutes` | 5 | Wachten na “te veel verzoeken” (minuten) (1.6.1) |
| `market_price_hours` | 12 | Een prijs gebruiken gedurende (uren) (1.6.1) |
| `market_currency` | 3 | Valuta zolang de portemonnee onbekend is (1.6.1) |
| `market_destroy_enabled` | off | Edelstenen, badges en boosters toestaan (onomkeerbaar) (1.6.1) |
| `market_orders_with_prices` | off | “Prijzen ophalen” vraagt ook de hoogste kooporder op (1.8.9) |
| `market_order_min_percent` | 70 | Alleen aan een kooporder verkopen vanaf dit deel van het goedkoopste aanbod (%, 0 = altijd) (1.8.9) |
| `market_order_levels` | 1 | Zoveel prijsniveaus van kooporders gebruiken (1.8.9) |
| `market_reprice_raise` | on | Nieuwe prijzen mogen ook hoger zijn (1.8.9) |
| `market_reprice_max_drop` | 50 | Een prijs nooit meer verlagen dan (%) (1.8.9) |
| `market_reprice_min_change` | 1 | Kleinere prijswijzigingen overslaan (cent) (1.8.9) |
| `market_reprice_min_days` | 0 | Alleen aanbiedingen van minstens zoveel dagen oud (1.8.9) |
| `market_booster_keep` | 0 | Boosterpakketten per spel die dicht blijven (1.8.9) |
| `market_booster_gems_keep` | 0 | Edelstenen die overblijven (1.8.9) |
| `market_booster_untradable` | off | Ook edelstenen gebruiken die een niet-ruilbaar pakket geven (1.8.9) |
| `market_booster_max` | 10 | Hoogstens zoveel boosterpakketten tegelijk maken (0 = geen limiet) (1.8.9) |
| `market_trade_bot` | on | Ontbrekende kaarten bij de ruilbot tonen (SteamCardExchange) (1.9.1) |
| `market_trade_filter` | all | De badgelijst toont: `all` alle badges, `some` alleen met kaarten bij de ruilbot, `complete` alleen als de ruilbot alle ontbrekende kaarten heeft (1.9.1) |
| `market_trade_max_missing` | 0 | Met dit filter: hoogstens ontbrekende kaarten (0 = maakt niet uit) (1.9.1) |
| `market_trade_max_credits` | 0 | Met dit filter: hoogstens tegoed per kaart (0 = maakt niet uit) (1.9.1) |
| `market_trade_auto` | off | De ruilbot vragen telkens als de badges worden geladen (1.9.1) |
| `market_trade_details` | on | “Ontbrekende kaarten” leest ook de pagina van het spel bij de ruilbot (1.9.1) |
| `market_trade_hours` | 6 | De voorraad van de ruilbot gebruiken gedurende (uren) (1.9.1) |
| `inventory_filter` | {} | Filter (1.9.3) |
| `inventory_protect` | [] | Beschermen / vrijgeven (1.9.3) |
| `inventory_kinds` | card, foil, booster, background, emoticon, other | “Alles verkopen” omvat (1.9.3) |
| `inventory_keep_copies` | 0 | Exemplaren van elk voorwerp die blijven (1.9.3) |
| `inventory_keep_foil` | off | Glimmende kaarten nooit verkopen (1.9.3) |
| `inventory_min_price` | 0.03 | Laagste prijs die de koper betaalt (1.9.3) |
| `inventory_review_above` | 2.0 | Boven deze prijs alleen één voor één (0 = uit) (1.9.3) |
| `inventory_daily_items` | 0 | Hoogstens stuks per dag (0 = geen limiet) (1.9.3) |
| `inventory_daily_value` | 0.0 | Hoogstens bedrag per dag (0 = geen limiet) (1.9.3) |
| `inventory_fresh_hours` | 6 | Vóór een verkoop prijzen opnieuw ophalen die ouder zijn dan (uren) (1.9.3) |
| `inventory_autoload` | on | Inventaris laden wanneer deze pagina wordt geopend (1.9.3) |
| `inventory_autoprice` | off | Prijzen meteen na het laden ophalen (1.9.3) |
| `inventory_skip_games` | "" | Inventarissen van deze games niet laden (AppID's) (1.9.3) |
| `inventory_load_pause` | 3.0 | Pauze tussen twee inventarissen (seconden) (1.9.3) |
| `inventory_double` | market | Dubbelklik (1.9.3) |
| `inventory_columns` | name, game, kind, count, net, total, state | Kolommen (1.9.3) |
| `inventory_old_prices` | on | Oude prijzen (grijs) blijven tonen tot er nieuwe zijn (2.3.8) |
| `inventory_worth` | on | Eén keer per dag noteren wat de inventaris waard is (2.3.8) |
| `inventory_history_auto` | off | Het prijsverloop samen met de prijzen laden (één vraag meer per voorwerp) (2.3.8) |
| `inventory_update_days` | 1 | Mijn voorwerpen (inhoud en prijzen) (2.4.4) |
| `inventory_history_hours` | 168 | Een prijsverloop opnieuw vragen na (uren) (2.3.8) |
| `inventory_history_days` | 0 | Dagen verloop per voorwerp bewaren (0 = alles) (2.3.8) |
| `inventory_log_keep` | off | Hoe lang bewaren (2.4.0) |
| `inventory_log_own_days` | 60 | Eigen aantal dagen (oudere regels worden verwijderd) (2.4.0) |
| `inventory_log_counts` | on | Noteren wanneer het aantal verandert (2.4.0) |
| `inventory_log_prices` | on | Noteren wanneer de prijs verandert (2.4.0) |
| `inventory_log_step` | change | Hoe nauwkeurig prijzen worden gevolgd (2.4.0) |
| `inventory_log_auto_hours` | 24 | Inventaris vanzelf elke … uur lezen (0 = alleen als je op Laden drukt) (2.4.0) |
| `inventory_log_auto_prices` | off | Dan ook de prijzen opvragen (één vraag per item) (2.4.0) |
| `inventory_log_items` | {} | Dit item bewaren (2.4.0) |
| `wishlist_check_hours` / `wishlist_min_discount` / `wishlist_max_price` / `wishlist_country` | 0 / 50 / 0 / auto | koopjesalarm |
| `wp_scope` | `all` | Verlanglijst en aanbiedingsalarm – Melden bij: `all` = alle games van de verlanglijst / `own` = alleen games met een eigen wensprijs (3.3.3) |
| `wp_low` | `off` | Verlanglijst en aanbiedingsalarm – Alle games: ook bij de laagste prijs: `off` = nee / `match` = als die bereikt is / `new` = alleen als er een nieuwe laagste is (3.3.3) |
| `wp_ends` | 0 | Verlanglijst en aanbiedingsalarm – … uur voor het einde van een aanbieding herinneren (0 = nee) [0–168] (3.3.3) |
| `wp_desktop` | aan | Verlanglijst en aanbiedingsalarm – Melding op deze pc (3.3.3) |
| `wp_phone` | aan | Verlanglijst en aanbiedingsalarm – Melding op de telefoon (3.3.3) |
| `savegame_dir` / `savegame_keep` | gegevensmap / 10 | savegames |
| `asv_on` | uit | Savegames automatisch back-uppen – Back-up maken na het spelen (3.3.4) |
| `asv_keep` | 5 | Savegames automatisch back-uppen – Automatische back-ups per game (0 = alle) [0–999] (3.3.4) |
| `asv_scope` | `all` | Savegames automatisch back-uppen – Welke games: `all` = Alle die ik speel / `only` = Alleen die in de lijst / `except` = Alle behalve die in de lijst (3.3.4) |
| `asv_games` | `[]` | Savegames automatisch back-uppen – Lijst met games (AppID's) (3.3.4) |
| `asv_wait` | 20 | Savegames automatisch back-uppen – Seconden wachten na het einde van de game [5–600] (3.3.4) |
| `asv_start` | uit | Savegames automatisch back-uppen – Ook een back-up maken als een game start (3.3.4) |
| `asv_every` | 0 | Savegames automatisch back-uppen – Ook tijdens het spelen, elke … minuten (0 = nee) [0–240] (3.3.4) |
| `asv_min` | 0 | Savegames automatisch back-uppen – Pas na minstens … minuten spelen [0–120] (3.3.4) |
| `asv_days` | 0 | Savegames automatisch back-uppen – Automatische back-ups verwijderen na … dagen (0 = nooit) [0–3650] (3.3.4) |
| `asv_max_mb` | 500 | Savegames automatisch back-uppen – Games met savegames boven … MB overslaan [1–100000] (3.3.4) |
| `asv_total_mb` | 0 | Savegames automatisch back-uppen – Ruimte voor alle automatische back-ups samen in MB (0 = geen limiet) [0–10000000] (3.3.4) |
| `asv_tell` | `trouble` | Savegames automatisch back-uppen – Meldingen over automatische back-ups: `trouble` = Alleen als er iets misging / `all` = Na elke back-up / `none` = Nooit (3.3.4) |
| `asv_desktop` | aan | Savegames automatisch back-uppen – Melding op deze pc (3.3.4) |
| `asv_phone` | aan | Savegames automatisch back-uppen – Melding op de telefoon (3.3.4) |
| `lv_on` | uit | Steam-level – Regelmatig naar mijn level kijken (3.3.5) |
| `lv_hours` | 12 | Steam-level – Kijken elke (uren) [1–168] (3.3.5) |
| `lv_goal` | `next` | Steam-level – Doel: `next` = Het volgende level / `ten` = Het volgende tiental (nieuwe vitrine) / `own` = Een eigen level (3.3.5) |
| `lv_own` | 100 | Steam-level – Mijn doel: level [1–5000] (3.3.5) |
| `lv_badge` | 5 | Steam-level – Badges maken tot dit level [1–5] (3.3.5) |
| `lv_foil` | uit | Steam-level – Ook glimmende badges (duur) (3.3.5) |
| `lv_skip_drops` | aan | Steam-level – Games overslaan die nog gratis kaarten geven (3.3.5) |
| `lv_step` | 0 | Steam-level – Hoogstens voor één badgelevel (0 = geen grens) [0–1000] (3.3.5) |
| `lv_budget` | 0 | Steam-level – Hoogstens in totaal (0 = geen grens) [0–100000] (3.3.5) |
| `lv_sets` | 10 | Steam-level – Zoveel sets in één keer uitrekenen [1–200] (3.3.5) |
| `lv_tell` | `up` | Steam-level – Laat het me weten: `up` = Bij elk nieuw level / `goal` = Alleen als mijn eigen doel is bereikt / `none` = Nooit (3.3.5) |
| `lv_desktop` | aan | Steam-level – Melding op deze pc (3.3.5) |
| `lv_phone` | aan | Steam-level – Melding op de telefoon (3.3.5) |
| `sc_on` | uit | Steam-check – Steam regelmatig controleren (3.3.7) |
| `sc_tell` | `changed` | Steam-check – Melden bij: `changed` = Alleen als Steam iets heeft veranderd / `all` = Ook bij verlopen aanmelding, verkeerde sleutel of storing / `none` = Nooit (3.3.7) |
| `sc_hours` | 24 | Steam-check – Kijken elke (uren) [1–336] (3.3.7) |
| `sc_sure` | 2 | Steam-check – Pas melden na zoveel controles op rij [1–5] (3.3.7) |
| `sc_well` | aan | Steam-check – Ook melden als het weer werkt (3.3.7) |
| `sc_pause` | 1 | Steam-check – Pauze tussen twee vragen (seconden) [0.5–30] (3.3.7) |
| `sc_slow` | 10 | Steam-check – Een antwoord is traag vanaf (seconden, 0 = nooit) [0–60] (3.3.7) |
| `sc_probes` | `all` | Steam-check – Wat aan Steam wordt gevraagd: `price` = Prijzen in de winkel / `dlcs` = DLC's van een game (3.4.9) / `details` = Gegevens van een spel / `page` = Winkelpagina van een spel / `search` = Zoeken naar gratis spellen / `tags` = Namen van de labels / `rare` = Hoe zeldzaam prestaties zijn / `sets` = Prestatielijst met sets / `news` = Nieuws van een spel / `players` = Hoeveel een game spelen (3.5.2) / `mods` = Versies van Workshop-mods (3.5.9) / `servers` = Lijst van Steam-servers / `market` = Prijzen op de markt / `library` = Je spellen met uren / `counts` = Je prestaties per spel / `trophies` = Hoe zeldzaam je prestaties zijn (3.4.3) / `level` = Je level en badges / `profile` = Je profiel / `wishes` = Je verlanglijst / `friends` = Je vriendenlijst / `owned` = Wat je account bezit / `licences` = Je licenties / `history` = Je aankoopgeschiedenis / `cloud` = Bestanden in de Steam Cloud (3.5.3) / `badges` = Je badgepagina met kaarten / `inventory` = Je inventaris / `wallet` = Valuta en kosten van je portemonnee / `listings` = Je aanbiedingen op de markt / `boosters` = Pagina om boosterpacks te maken / `family` = Je Steam-familie / `devices` = Apparaten die bij Steam zijn aangemeld (3.3.7) |
| `sc_desktop` | aan | Steam-check – Melding op deze pc (3.3.7) |
| `sc_phone` | aan | Steam-check – Melding op de telefoon (3.3.7) |
| `ssg_on` | uit | Screenshots automatisch kopiëren – Nieuwe screenshots vanzelf kopiëren (3.3.8) |
| `ssg_dir` | `""` | Screenshots automatisch kopiëren – Map voor de kopieën. Leeg = ‘Steam-Screenshots’ in je afbeeldingen. Kies je een map die je cloud synchroniseert, bijvoorbeeld Proton Drive of OneDrive, dan komen de afbeeldingen daar vanzelf terecht. (3.3.8) |
| `ssg_layout` | `game` | Screenshots automatisch kopiëren – Zo worden de kopieën gesorteerd: `game` = Eén map per game / `game_year` = Game, daarin jaar / `year_game` = Jaar, daarin game / `month` = Eén map per maand / `flat` = Alles in één map (3.3.8) |
| `ssg_scope` | `all` | Screenshots automatisch kopiëren – Welke games: `all` = Alle die ik speel / `only` = Alleen die in de lijst / `except` = Alle behalve die in de lijst (3.3.8) |
| `ssg_games` | `[]` | Screenshots automatisch kopiëren – Lijst met games (AppID's) (3.3.8) |
| `ssg_play` | aan | Screenshots automatisch kopiëren – Kijken als ik een game afsluit (3.3.8) |
| `ssg_wait` | 10 | Screenshots automatisch kopiëren – Seconden wachten na het einde van de game [5–600] (3.3.8) |
| `ssg_every` | 60 | Screenshots automatisch kopiëren – Ook elke … minuten kijken (0 = nee) [0–1440] (3.3.8) |
| `ssg_start` | aan | Screenshots automatisch kopiëren – Ook kijken nadat het programma is gestart (3.3.8) |
| `ssg_past` | aan | Screenshots automatisch kopiëren – Ook de oudere afbeeldingen kopiëren (3.3.8) |
| `ssg_readable` | aan | Screenshots automatisch kopiëren – Bestanden naar spel en datum noemen (3.3.8) |
| `ssg_hidden` | uit | Screenshots automatisch kopiëren – Ook afbeeldingen van verborgen games kopiëren (3.3.8) |
| `ssg_accounts` | uit | Screenshots automatisch kopiëren – De afbeeldingen van alle Steam-accounts op deze pc (3.3.8) |
| `ssg_free_mb` | 1000 | Screenshots automatisch kopiëren – Minstens … MB op de schijf vrijlaten (0 = niet controleren) [0–1000000] (3.3.8) |
| `ssg_tell` | `trouble` | Screenshots automatisch kopiëren – Meldingen over gekopieerde screenshots: `trouble` = Alleen als er iets misging / `all` = Telkens als er iets is gekopieerd / `none` = Nooit (3.3.8) |
| `ssg_desktop` | aan | Screenshots automatisch kopiëren – Melding op deze pc (3.3.8) |
| `ssg_phone` | aan | Screenshots automatisch kopiëren – Melding op de telefoon (3.3.8) |
| `room_on` | uit | Ruimte maken op volle schijven – Schijven in de gaten houden en melden als er een bijna vol is (3.4.0) |
| `room_mode` | `gb` | Ruimte maken op volle schijven – Een schijf is bijna vol: `gb` = onder een aantal GB / `percent` = onder een deel van de schijf (3.4.0) |
| `room_gb` | 50 | Ruimte maken op volle schijven – Melden onder … GB vrij [1–100000] (3.4.0) |
| `room_percent` | 10 | Ruimte maken op volle schijven – Melden onder … procent vrij [1–90] (3.4.0) |
| `room_goal` | 100 | Ruimte maken op volle schijven – Zoveel GB moet er uiteindelijk vrij zijn [1–100000]. Het programma markeert alleen zoveel games als daarvoor nodig zijn. Op kleine schijven vraagt het hooguit 90 procent. (3.4.0) |
| `room_order` | `mix` | Ruimte maken op volle schijven – Eerst voorstellen: `mix` = Groot en lang niet gespeeld / `old` = Langst niet gespeeld / `size` = De grootste / `hours` = Die met de minste eigen uren (3.4.0) |
| `room_real` | aan | Ruimte maken op volle schijven – Mijn idlen eerst eraf halen. Alleen sessies die dit programma heeft genoteerd gaan eraf. Zonder deze optie telt een gisteren geïdlede game als gisteren gespeeld. (3.4.0) |
| `room_rest` | 90 | Ruimte maken op volle schijven – Games die de laatste … dagen echt zijn gespeeld blijven (0 = maakt niet uit) [0–3650] (3.4.0) |
| `room_fresh` | 14 | Ruimte maken op volle schijven – Nooit gespeelde games blijven … dagen na installatie of update [0–365] (3.4.0) |
| `room_hours` | 0 | Ruimte maken op volle schijven – Games met … eigen uren of meer blijven (0 = maakt niet uit) [0–100000] (3.4.0) |
| `room_min_mb` | 1000 | Ruimte maken op volle schijven – Games onder … MB niet voorstellen [0–1000000] (3.4.0) |
| `room_leftovers` | aan | Ruimte maken op volle schijven – Eerst meetellen wat Steam is vergeten. Shadercache, Workshop-bestanden en downloads van games die niet meer geïnstalleerd zijn. Op het tabblad met restanten gaan ze naar de prullenbak, dan hoeven er minder games weg. (3.4.0) |
| `room_never` | `[]` | Ruimte maken op volle schijven – Deze games nooit voorstellen. AppID's, gescheiden door komma's. De lijst in het venster en de telefoon-app hebben er een knop voor. (3.4.0) |
| `room_skip` | `""` | Ruimte maken op volle schijven – Deze schijven met rust laten. Bijvoorbeeld D: of /media/games, meerdere gescheiden door puntkomma's. (3.4.0) |
| `room_every` | 60 | Ruimte maken op volle schijven – Elke … minuten kijken [5–1440] (3.4.0) |
| `room_again` | 7 | Ruimte maken op volle schijven – Na … dagen opnieuw herinneren (0 = maar één keer) [0–365] (3.4.0) |
| `room_desktop` | aan | Ruimte maken op volle schijven – Melding op deze pc (3.4.0) |
| `room_phone` | aan | Ruimte maken op volle schijven – Melding op de telefoon (3.4.0) |
| `diary_on` | aan | Speeldagboek – Dagboek bijhouden (3.4.1) |
| `diary_min` | 3 | Speeldagboek – Kortere sessies tellen niet (minuten) [0–120] (3.4.1) |
| `diary_gap` | 10 | Speeldagboek – Een pauze tot … minuten is nog dezelfde sessie [0–240]. Voor een herstart of crash. De pauze zelf telt niet mee. (3.4.1) |
| `diary_break` | 0 | Speeldagboek – Na … minuten aan een pauze herinneren (0 = nooit) [0–1440] (3.4.1) |
| `diary_limit` | 0 | Speeldagboek – Melden als ik op één dag … minuten heb gespeeld (0 = nooit) [0–1440] (3.4.1) |
| `diary_report` | `none` | Speeldagboek – Samenvatting sturen: `none` = Nooit / `week` = Elke week, op maandag / `month` = Elke maand, op de eerste (3.4.1) |
| `diary_max` | 24 | Speeldagboek – Langere sessies tellen niet (uren) [0–168]. Iemand is vergeten de game te sluiten. 0 = elke sessie telt. (3.4.1) |
| `diary_day` | 0 | Speeldagboek – Een dag begint om … uur [0–12]. Met 5 hoort een nacht spelen tot vier uur bij de avond ervoor. (3.4.1) |
| `diary_never` | `[]` | Speeldagboek – Niet in het dagboek. AppID's, gescheiden door komma's: bijvoorbeeld programma's van Steam die de hele dag draaien. (3.4.1) |
| `diary_keep` | 0 | Speeldagboek – Sessies na … dagen vergeten [0–36500]. 0 = voor altijd bewaren. Wat vergeten is, komt niet terug. (3.4.1) |
| `diary_break_again` | 30 | Speeldagboek – … en opnieuw elke … minuten (0 = maar één keer) [0–1440] (3.4.1) |
| `diary_hour` | 9 | Speeldagboek – Samenvatting niet vóór … uur [0–23] (3.4.1) |
| `diary_desktop` | aan | Speeldagboek – Melding op deze pc (3.4.1) |
| `diary_phone` | aan | Speeldagboek – Melding op de telefoon (3.4.1) |
| `trophy_own` | uit | Prijzenkast – Alleen games zonder hulp van dit programma. Laat elke game weg waarin de prestatiemodus ooit liep of die hij heeft afgerond, voor zover het programma dat weet. (3.4.3) |
| `trophy_on` | uit | Prijzenkast – Zelf naar nieuwe kijken (3.4.3) |
| `trophy_hours` | 24 | Prijzenkast – Elke … uur kijken [1–336] (3.4.3) |
| `trophy_tell` | `none` | Prijzenkast – Melden als er een zeldzame bij komt: `none` = Nooit / `own` = Alleen games zonder hulp van dit programma / `all` = Alle games (3.4.3) |
| `trophy_rare` | 5 | Prijzenkast – Zeldzaam voor een melding: tot … % van de spelers [0.1–50] (3.4.3) |
| `trophy_secret` | aan | Prijzenkast – Tekst van verborgen prestaties tonen (3.4.3) |
| `trophy_zero` | aan | Prijzenkast – Prestaties met 0,0 % meetellen. Steam schrijft ook 0,0 % als een prestatie gloednieuw is of de cijfers niet kloppen. (3.4.3) |
| `trophy_per_game` | 0 | Prijzenkast – Hoogstens … per game in de lijst [0–50]. 0 = de 50 zeldzaamste van elke game. De totalen tellen ze altijd allemaal. (3.4.3) |
| `trophy_most` | 0 | Prijzenkast – Games met meer dan … prestaties weglaten [0–10000]. 0 = geen grens. Sommige games strooien er met duizenden mee. (3.4.3) |
| `trophy_skip` | `[]` | Prijzenkast – Deze games weglaten. AppID's met komma's ertussen. Ze tellen niet mee in de lijst en de totalen. (3.4.3) |
| `trophy_days` | 30 | Prijzenkast – Percentages na … dagen opnieuw lezen [1–365]. Ondertussen wordt alleen naar games met nieuwe prestaties gevraagd. Dat scheelt bij een grote bibliotheek veel wachten. (3.4.3) |
| `trophy_batch` | 50 | Prijzenkast – Games per vraag aan Steam [5–100] (3.4.3) |
| `trophy_pause` | 1 | Prijzenkast – Pauze tussen twee vragen, seconden [0.5–30] (3.4.3) |
| `trophy_desktop` | aan | Prijzenkast – Melding op deze pc (3.4.3) |
| `trophy_phone` | aan | Prijzenkast – Melding op de telefoon (3.4.3) |
| `pile_on` | aan | Stapel der schaamte – De stapel in de gaten houden. Kijkt een paar keer per dag en noteert één keer per dag hoe hoog de stapel is, voor de grafiek en de meldingen. Steam wordt hiervoor niets gevraagd. (3.4.4) |
| `pile_touch` | 15 | Stapel der schaamte – Minder dan … minuten echt gespeeld = nooit aangeraakt [0–600] (3.4.4) |
| `pile_rest` | 60 | Stapel der schaamte – Blijven liggen na … dagen zonder spelen [1–3650] (3.4.4) |
| `pile_time` | `main` | Stapel der schaamte – Welke speelduur telt: `main` = Verhaal (aanbevolen) / `extra` = Verhaal met extra's / `full` = Alles (100 %). Ontbreekt die, dan geldt de dichtstbijzijnde andere. Je eigen tijden winnen altijd. (3.4.4) |
| `pile_done` | 100 | Stapel der schaamte – Uitgespeeld vanaf … % van de speelduur [10–500]. Steam zegt niet of je de aftiteling hebt gezien, dus moeten de uren volstaan. Klopt een game niet, stel hem dan met de hand in de lijst in. (3.4.4) |
| `pile_full` | aan | Stapel der schaamte – Alle achievements = volledig beheerst. Alleen als je ze zelf hebt ontgrendeld. Games waarin dit programma achievements ontgrendelde tellen niet, en nooit gespeelde games ook niet. (3.4.4) |
| `pile_guess` | 0 | Stapel der schaamte – Games zonder bekende tijd: neem … uur aan (0 = open laten) [0–1000]. Geldt voor de resterende tijd en voor 'uitgespeeld'. Zulke tijden krijgen een ~. (3.4.4) |
| `pile_igdb` | aan | Stapel der schaamte – IGDB naar ontbrekende tijden vragen. Alleen met je eigen gratis IGDB-sleutel, dezelfde als voor de speelduur in de bibliotheek. Zonder die sleutel tellen alleen opgeslagen en eigen tijden. (3.4.4) |
| `pile_going` | aan | Stapel der schaamte – Wat ik nu speel, ligt ook op de stapel (3.4.4) |
| `pile_free` | uit | Stapel der schaamte – Gratis games meetellen (3.4.4) |
| `pile_family` | uit | Stapel der schaamte – Games geleend uit de Steam-familie meetellen (3.4.4) |
| `pile_never` | `[]` | Stapel der schaamte – Niet op de stapel. AppID's, gescheiden door komma's: bijvoorbeeld benchmarks en hulpprogramma's. (3.4.4) |
| `pile_order` | `near` | Stapel der schaamte – Wat nu uitspelen: `near` = Het verst gespeeld eerst / `short` = Het snelst klaar eerst / `old` = Het langst wachtend eerst / `long` = De langste eerst (3.4.4) |
| `pile_next_max` | 0 | Stapel der schaamte – Alleen games met hoogstens … uur over voorstellen (0 = alle) [0–10000] (3.4.4) |
| `pile_pace` | 0 | Stapel der schaamte – Ik speel … uur per week (0 = uitrekenen) [0–168]. Komt uit je speeldagboek, of uit de laatste twee weken bij Steam zolang het dagboek nog jong is. Idlen is geen spelen. (3.4.4) |
| `pile_pace_days` | 30 | Stapel der schaamte – Uitrekenen uit de laatste … dagen [7–365] (3.4.4) |
| `pile_cheer` | uit | Stapel der schaamte – Melden als ik een game heb uitgespeeld (3.4.4) |
| `pile_report` | `none` | Stapel der schaamte – Samenvatting sturen: `none` = Nooit / `week` = Elke week, op maandag / `month` = Elke maand, op de eerste (3.4.4) |
| `pile_hour` | 9 | Stapel der schaamte – Samenvatting niet vóór … uur [0–23] (3.4.4) |
| `pile_desktop` | aan | Stapel der schaamte – Melding op deze pc (3.4.4) |
| `pile_phone` | aan | Stapel der schaamte – Melding op de telefoon (3.4.4) |
| `gone_on` | aan | Niet meer te koop – De winkel vanzelf in de gaten houden. Alleen zo is de dag bekend waarop een game verdwijnt. Het kost één vraag aan Steam per 200 games, zonder sleutel of login. (3.4.7) |
| `gone_tell` | `none` | Niet meer te koop – Melding sturen: `none` = Nooit / `gone` = Als een game verdwijnt / `both` = Als er een verdwijnt of terugkomt (3.4.7) |
| `gone_order` | `newest` | Niet meer te koop – Volgorde van de lijst: `newest` = Laatst verdwenen eerst / `name` = Op naam / `hours` = Meest gespeeld eerst (3.4.7) |
| `gone_wishes` | uit | Niet meer te koop – Ook mijn verlanglijst in de gaten houden. Wat daar verdwijnt, kun je bij Steam helemaal niet meer kopen. Zulke games hebben in de lijst een hartje. (3.4.7) |
| `gone_elsewhere` | aan | Niet meer te koop – Nagaan of hij in een ander land nog te koop is. Vraagt de winkel van de VS (in de VS de Britse) naar de ontbrekende games. Wat daar te koop is, staat in de lijst als "niet in jouw land". Jouw land is dat wat bij de verlanglijst is ingesteld. (3.4.7) |
| `gone_apps` / `gone_tools` | uit / uit | Niet meer te koop – Ook programma's / Ook tools (4.0.6) |
| `gone_demos` | uit | Niet meer te koop – Ook demo's en testversies. Die waren nooit los te koop. Is de winkelpagina weg, dan zegt alleen de naam nog wat het was, bijvoorbeeld "Playtest" of "Demo". (4.0.6) |
| `gone_family` | uit | Niet meer te koop – Games geleend uit de Steam-familie meetellen (3.4.7) |
| `gone_sure` | 12 | Niet meer te koop – Pas tellen als hij na … uur nog steeds ontbreekt [0–72]. De winkel van Steam heeft af en toe een slechte dag. 0 = de eerste keer telt al. (3.4.7) |
| `gone_hours` | 24 | Niet meer te koop – Elke … uur kijken [6–336] (3.4.7) |
| `gone_batch` | 200 | Niet meer te koop – Games per vraag aan Steam [20–200] (3.4.7) |
| `gone_pause` | 2 | Niet meer te koop – Pauze tussen twee vragen, seconden [0.5–30] (3.4.7) |
| `gone_skip` | `[]` | Niet meer te koop – Deze games weglaten. AppID's met komma's ertussen. Ze tellen niet mee in de lijst en de totalen. (3.4.7) |
| `gone_desktop` | aan | Niet meer te koop – Melding op deze pc (3.4.7) |
| `gone_phone` | aan | Niet meer te koop – Melding op de telefoon (3.4.7) |
| `addon_on` | aan | DLC's van je games – Prijzen vanzelf actueel houden. Eén vraag aan Steam per 200 games en per 200 DLC's, zonder sleutel of login. (3.4.9) |
| `addon_tell` | `none` | DLC's van je games – Melding sturen: `none` = Nooit / `sale` = Als een ontbrekende DLC in de aanbieding is / `new` = Als er een nieuwe DLC is / `both` = Beide (3.4.9) |
| `addon_cut` | 50 | DLC's van je games – Vanaf deze korting in % [1–100] (3.4.9) |
| `addon_max` | 0 | DLC's van je games – Alleen tot deze prijs (0 = maakt niet uit) [0–1000]. In de valuta van je winkel. Geldt alleen voor meldingen, de lijst toont altijd alles. (3.4.9) |
| `addon_order` | `cut` | DLC's van je games – Volgorde van de lijst: `cut` = Grootste korting eerst / `price` = Goedkoopste eerst / `name` = Op naam / `game` = Op game / `newest` = Nieuwste eerst (3.4.9) |
| `addon_games_order` | `near` | DLC's van je games – Volgorde van de games: `near` = Waar het minst ontbreekt eerst / `cost` = Goedkoopst compleet eerst / `name` = Op naam / `hours` = Meest gespeeld eerst (3.4.9) |
| `addon_music` | aan | DLC's van je games – Soundtracks meetellen (3.4.9) |
| `addon_soon` | uit | DLC's van je games – Ook aangekondigde DLC's tonen (3.4.9) |
| `addon_off` | uit | DLC's van je games – Ook DLC's tonen die niet te koop zijn. Ze tellen nooit als ontbrekend, want zo kan niemand een game compleet krijgen. (3.4.9) |
| `addon_family` | uit | DLC's van je games – Games geleend uit de Steam-familie meetellen (3.4.9) |
| `addon_played` | 0 | DLC's van je games – Alleen games met minstens … uur [0–10000] (3.4.9) |
| `addon_hours` | 24 | DLC's van je games – Elke … uur kijken [6–336] (3.4.9) |
| `addon_days` | 7 | DLC's van je games – Elke … dagen naar nieuwe DLC's zoeken [1–90] (3.4.9) |
| `addon_batch` | 200 | DLC's van je games – Games per vraag aan Steam [20–200] (3.4.9) |
| `addon_pause` | 2 | DLC's van je games – Pauze tussen twee vragen, seconden [0.5–30] (3.4.9) |
| `addon_skip` | `[]` | DLC's van je games – Deze games weglaten. AppID's van games of losse DLC's, met komma's ertussen. Ze tellen niet mee in de lijst en ook niet in de totalen. (3.4.9) |
| `addon_desktop` | aan | DLC's van je games – Melding op deze pc (3.4.9) |
| `addon_phone` | aan | DLC's van je games – Melding op de telefoon (3.4.9) |
| `lo_on` | aan | Opstartopties – Vanzelf kijken. Leest dat ene bestand op deze pc. Er wordt niets aan Steam gevraagd. (3.5.0) |
| `lo_auto` | aan | Opstartopties – Wijzigingen schrijven zodra Steam dicht is. Uit: ze wachten tot je op ‘Nu schrijven’ drukt. Steam wordt hiervoor nooit afgesloten. (3.5.0) |
| `lo_notice` | aan | Opstartopties – Noteren wat buiten dit programma wordt gewijzigd. Zonder dit kan niets worden teruggehaald wat Steam is vergeten. (3.5.0) |
| `lo_order` | `name` | Opstartopties – Volgorde van de lijst: `name` = Op naam / `hours` = Meest gespeeld eerst / `changed` = Laatst gewijzigd eerst (3.5.0) |
| `lo_minutes` | 60 | Opstartopties – Elke … minuten kijken [5–1440] (3.5.0) |
| `lo_wait` | 10 | Opstartopties – … seconden wachten nadat Steam is afgesloten [0–120] (3.5.0) |
| `lo_hints` | aan | Opstartopties – Melden wat op een vergissing lijkt. Een open aanhalingsteken, een woord dubbel, %command% ontbreekt. Alleen aanwijzingen: wat een game begrijpt, weet alleen de game. (3.5.0) |
| `lo_tools` | uit | Opstartopties – Ook wat niet in je bibliotheek staat. Teruggegeven games en tools laten hun opstartopties vaak achter. Steam noemt hier alleen hun nummer. (3.5.0) |
| `lo_keep` | 365 | Opstartopties – Wijzigingen … dagen bewaren (0 = voor altijd) [0–3650] (3.5.0) |
| `lo_backups` | 10 | Opstartopties – Kopieën van Steams bestand [1–50]. Voor elke keer schrijven wordt er een gemaakt. Zijn er meer, dan verdwijnt de oudste. (3.5.0) |
| `lo_desktop` | aan | Opstartopties – Melding op deze pc (3.5.0) |
| `lo_templates` | `["-novid -nojoy", "-windowed -noborder", "gamemoderun %command%"]` | Opstartopties – Als sjabloon bewaren (3.5.0) |
| `players_on` | aan | Spelersaantallen – Vanzelf kijken. Steam antwoordt per vraag voor één game. Een grote bibliotheek wordt daarom in kleine porties over de dag verdeeld opgevraagd, zonder sleutel of aanmelding. (3.5.2) |
| `players_hours` | 24 | Spelersaantallen – Elke … uur kijken [3–336] (3.5.2) |
| `players_tell` | `none` | Spelersaantallen – Melding sturen: `none` = Nooit / `wake` = Als een game wakker wordt / `fall` = Als een game in slaap valt / `both` = Allebei (3.5.2) |
| `players_order` | `most` | Spelersaantallen – Volgorde van de lijst: `most` = Meeste spelers eerst / `least` = Minste spelers eerst / `change` = Grootste verschil eerst / `name` = Op naam / `hours` = Meest gespeeld eerst (3.5.2) |
| `players_tiny` | 20 | Spelersaantallen – Bijna niemand: minder dan … spelers [2–1000] (3.5.2) |
| `players_big` | 10000 | Spelersaantallen – Druk: vanaf … spelers [100–1000000] (3.5.2) |
| `players_rise` | 200 | Spelersaantallen – Wordt wakker: minstens … % meer dan gebruikelijk [20–5000] (3.5.2) |
| `players_fall` | 70 | Spelersaantallen – Valt in slaap: minstens … % minder dan gebruikelijk [20–95] (3.5.2) |
| `players_least` | 50 | Spelersaantallen – … en met minstens zoveel spelers [1–100000]. Van één speler naar vier zou anders een stormloop van 300 % zijn. (3.5.2) |
| `players_days` | 14 | Spelersaantallen – Gebruikelijk is het midden van de laatste … dagen [3–60]. Het programma heeft drie eigen dagen nodig voordat het kan zeggen wat voor een game gebruikelijk is. (3.5.2) |
| `players_sure` | 3 | Spelersaantallen – Telt pas als het na … uur nog zo is [0–72]. Om vier uur 's nachts is elke game stil. 0 = de eerste blik telt. (3.5.2) |
| `players_played` | uit | Spelersaantallen – Alleen games die ik heb gespeeld (3.5.2) |
| `players_apps` / `players_tools` / `players_demos` | uit / uit / uit | Spelersaantallen – Ook programma's / Ook tools / Ook demo's (4.0.6) |
| `players_family` | aan | Spelersaantallen – Games geleend uit de Steam-familie meetellen (3.5.2) |
| `players_skip` | `[]` | Spelersaantallen – Deze games weglaten. AppID's met komma's ertussen. Ze tellen niet mee in de lijst en de totalen. (3.5.2) |
| `players_batch` | 200 | Spelersaantallen – Games per ronde [20–2000]. Een automatische ronde vraagt zoveel games op, de volgende komen 15 minuten later. De knop vraagt ze allemaal op. (3.5.2) |
| `players_pause` | 1.5 | Spelersaantallen – Pauze tussen twee vragen, seconden [0.5–30] (3.5.2) |
| `players_keep` | 60 | Spelersaantallen – Dagcijfers … dagen bewaren [7–365] (3.5.2) |
| `players_desktop` | aan | Spelersaantallen – Melding op deze pc (3.5.2) |
| `players_phone` | aan | Spelersaantallen – Melding op de telefoon (3.5.2) |
| `cl_on` | aan | Savegames in de Steam Cloud – Lijst actueel houden. Heeft de weblogin van de gratis pakketten nodig en telkens één vraag aan Steam. (3.5.3) |
| `cl_days` | 3 | Savegames in de Steam Cloud – Om de … dagen kijken [1–90] (3.5.3) |
| `cl_copy` | uit | Savegames in de Steam Cloud – Nieuwe en gewijzigde bestanden vanzelf kopiëren. De eerste keer kan dit even duren: elke game kost één vraag, elk bestand één download. (3.5.3) |
| `cl_dir` | `""` | Savegames in de Steam Cloud – Map voor de kopieën. Leeg = “Steam-Cloud” in je documenten. Elke game krijgt een eigen map. (3.5.3) |
| `cl_scope` | `all` | Savegames in de Steam Cloud – Welke games: `all` = Alle met bestanden in de cloud / `only` = Alleen die in de lijst / `except` = Alle behalve die in de lijst / `absent` = Alleen games die hier niet geïnstalleerd zijn (3.5.3) |
| `cl_games` | `[]` | Savegames in de Steam Cloud – Lijst met games (AppID's). Getallen met komma's, bijvoorbeeld 620, 440. De AppID staat in het adres van de winkelpagina. (3.5.3) |
| `cl_hidden` | uit | Savegames in de Steam Cloud – Ook bestanden van verborgen games kopiëren. Hun naam staat dan voor iedereen zichtbaar op een map. (3.5.3) |
| `cl_keep` | 3 | Savegames in de Steam Cloud – Oudere versies per bestand bewaren [0–50]. Ze staan in de map “_old” van de game. 0 = de nieuwe versie vervangt de oude. (3.5.3) |
| `cl_recheck` | 14 | Savegames in de Steam Cloud – Elke game na … dagen opnieuw bekijken [1–365]. Steams lijst toont alleen het aantal en de afgeronde grootte. Zo wordt ook een bestand gevonden dat veranderde zonder te groeien. (3.5.3) |
| `cl_file_mb` | 500 | Savegames in de Steam Cloud – Bestanden groter dan … MB overslaan [1–10000] (3.5.3) |
| `cl_free_mb` | 1000 | Savegames in de Steam Cloud – Minstens … MB op de schijf vrijlaten (0 = niet controleren) [0–1000000] (3.5.3) |
| `cl_pause` | 1 | Savegames in de Steam Cloud – Pauze tussen twee vragen, seconden [0.5–30] (3.5.3) |
| `cl_order` | `size` | Savegames in de Steam Cloud – Volgorde van de lijst: `size` = Grootste eerst / `name` = Op naam / `files` = Meeste bestanden eerst / `copied` = Laatst gekopieerde eerst (3.5.3) |
| `cl_tell` | `trouble` | Savegames in de Steam Cloud – Meldingen over gekopieerde bestanden: `trouble` = Alleen als er iets misging / `all` = Telkens als er iets is gekopieerd / `none` = Nooit (3.5.3) |
| `cl_desktop` | aan | Savegames in de Steam Cloud – Melding op deze pc (3.5.3) |
| `cl_phone` | aan | Savegames in de Steam Cloud – Melding op de telefoon (3.5.3) |
| `jot_tell` | `none` | Gamenotities – Herinneren: `none` = Nooit / `start` = Als een game start / `stop` = Als een game stopt / `both` = Allebei. Bij de start van een game verschijnt de notitie, aan het einde wordt gevraagd waar je gestopt bent. Games die dit programma laat draaien tellen niet mee. (3.5.5) |
| `jot_scale` | `stars` | Gamenotities – Cijfers als: `stars` = Vijf sterren, ook halve / `ten` = 1 tot 10 / `hundred` = 1 tot 100 (3.5.5) |
| `jot_order` | `changed` | Gamenotities – Volgorde van de lijst: `changed` = Laatst gewijzigd eerst / `name` = Op naam / `rating` = Beste cijfer eerst / `hours` = Meest gespeeld eerst (3.5.5) |
| `jot_pinned` | uit | Gamenotities – Alleen aan vastgezette games herinneren (3.5.5) |
| `jot_known` | uit | Gamenotities – Aan het einde alleen vragen als de game al een notitie heeft (3.5.5) |
| `jot_after` | 10 | Gamenotities – Pas vragen na zoveel minuten spelen [0–600] (3.5.5) |
| `jot_again` | 60 | Gamenotities – Dezelfde notitie op zijn vroegst na … minuten opnieuw tonen [0–1440] (3.5.5) |
| `jot_show` | 300 | Gamenotities – Tekens van de notitie in een melding [20–1000] (3.5.5) |
| `jot_never` | `[]` | Gamenotities – Nooit aan deze games herinneren (AppID's met komma's ertussen) (3.5.5) |
| `jot_desktop` | aan | Gamenotities – Melding op deze pc (3.5.5) |
| `jot_phone` | uit | Gamenotities – Melding op de telefoon. De melding noemt de game en zegt dat er een notitie is. Wat je geschreven hebt, staat er niet in. (3.5.5) |
| `shops_on` | uit | Games uit andere winkels – De lijsten vanzelf lezen. Alleen nodig voor meldingen. Zonder dit worden de bestanden gelezen als je de pagina opent. (3.5.6) |
| `shops_hours` | 24 | Games uit andere winkels – Elke … uur kijken [1–336] (3.5.6) |
| `shops_tell` | `none` | Games uit andere winkels – Melding sturen: `none` = Nooit / `double` = Als ik een game dubbel heb / `wish` = Als ik een wens elders al heb / `both` = Allebei (3.5.6) |
| `shops_order` | `name` | Games uit andere winkels – Volgorde van de lijst: `name` = Op naam / `shop` = Op winkel / `hours` = Meest gespeeld eerst (3.5.6) |
| `shops_epic` | aan | Games uit andere winkels – Epic Games Launcher. Kent je geïnstalleerde games en meestal ook de rest van je Epic-bibliotheek. (3.5.6) |
| `shops_galaxy` | aan | Games uit andere winkels – GOG Galaxy (3.5.6) |
| `shops_linked` | aan | Games uit andere winkels – Ook wat aan GOG Galaxy gekoppeld is. Heb je in Galaxy Epic, Xbox, Ubisoft of andere gekoppeld, dan staan hun games ook in de lijst. Steam blijft erbuiten. (3.5.6) |
| `shops_heroic` | aan | Games uit andere winkels – Heroic Games Launcher. Kent Epic, GOG en Amazon, ook op Linux en Mac. (3.5.6) |
| `shops_amazon` | aan | Games uit andere winkels – Amazon Games (3.5.6) |
| `shops_loose` | aan | Games uit andere winkels – De editie negeren bij het vergelijken. "Ultimate Edition" of "GOTY" achter de naam telt niet. Zulke treffers krijgen "waarschijnlijk". Remasters blijven aparte games. (3.5.6) |
| `shops_family` | uit | Games uit andere winkels – Games geleend uit de Steam-familie meetellen (3.5.6) |
| `shops_wishes` | aan | Games uit andere winkels – Met mijn Steam-verlanglijst vergelijken. Gebruikt de verlanglijst zoals dit programma die het laatst las. Steam wordt hiervoor niet gevraagd. (3.5.6) |
| `shops_apart` | `[]` | Games uit andere winkels – Deze games nooit vergelijken. Namen met komma's ertussen, voor games die toevallig hetzelfde heten. Rechtsklikken in de lijst doet hetzelfde. (3.5.6) |
| `shops_desktop` | aan | Games uit andere winkels – Melding op deze pc (3.5.6) |
| `shops_phone` | aan | Games uit andere winkels – Melding op de telefoon (3.5.6) |
| `comp_on` | aan | Programma's bij je games – Programma's vanzelf starten en sluiten. Uit: er start niets meer. Wat nu open is, wordt na de game nog gesloten. (3.5.8) |
| `comp_linger` | 15 | Programma's bij je games – Wachten na de game (seconden) [0–600]. Als een game crasht of binnen deze tijd opnieuw start, blijven de programma's open. (3.5.8) |
| `comp_grace` | 10 | Programma's bij je games – Tijd om te sluiten (seconden) [1–120]. Daarna geldt het als niet gesloten. Geforceerd alleen waar je dat bij het programma koos. (3.5.8) |
| `comp_keep` | 100 | Programma's bij je games – Regels in de geschiedenis (0 = geen) [0–1000] (3.5.8) |
| `comp_tell` | `trouble` | Programma's bij je games – Melding sturen: `none` = Nooit / `trouble` = Alleen als er iets misgaat / `all` = Bij elke start en elk einde (3.5.8) |
| `comp_never` | `[]` | Programma's bij je games – Games die nooit een programma starten (AppID's met komma's ertussen) (3.5.8) |
| `comp_desktop` | aan | Programma's bij je games – Melding op deze pc (3.5.8) |
| `comp_phone` | uit | Programma's bij je games – Melding op de telefoon (3.5.8) |
| `mods_on` | aan | Workshop-mods – Mijn mods in de gaten houden. Eén vraag aan Steam per 100 mods, zonder sleutel en zonder login. (3.5.9) |
| `mods_hours` | 12 | Workshop-mods – Elke … uur kijken [1–336] (3.5.9) |
| `mods_fresh` | 14 | Workshop-mods – Geldt … dagen als pas bijgewerkt [1–365] (3.5.9) |
| `mods_sure` | 6 | Workshop-mods – Verdwenen mod pas na … uur melden [0–72]. Tegen die tijd moet een tweede blik hetzelfde zeggen. Sommige makers verbergen een mod maar even terwijl ze eraan werken. (3.5.9) |
| `mods_skip` | `[]` | Workshop-mods – Mods van deze games weglaten. Getallen met komma's, bijvoorbeeld 620, 440. De AppID staat in het adres van de winkelpagina. (3.5.9) |
| `mods_copy` | uit | Workshop-mods – Nieuwe en gewijzigde mods vanzelf kopiëren. Heeft nog eens zoveel ruimte nodig als de mods zelf. De lijst toont hoeveel dat is. (3.5.9) |
| `mods_dir` | `` | Workshop-mods – Map voor de kopieën. Leeg = “Steam-Workshop” in je documenten. Daarin een map per game, en daarin een per mod. (3.5.9) |
| `mods_scope` | `all` | Workshop-mods – Mods van welke games kopiëren: `all` = Alle games met mods / `only` = Alleen die in de lijst / `except` = Alle behalve die in de lijst (3.5.9) |
| `mods_games` | `[]` | Workshop-mods – Lijst met games (AppID's). Getallen met komma's, bijvoorbeeld 620, 440. De AppID staat in het adres van de winkelpagina. (3.5.9) |
| `mods_gone_only` | uit | Workshop-mods – Alleen verdwenen mods kopiëren. Bespaart veel ruimte, maar Steam kan sneller zijn en de bestanden verwijderen voordat het programma het merkt. (3.5.9) |
| `mods_hidden` | uit | Workshop-mods – Ook mods van verborgen games kopiëren. Hun naam staat dan voor iedereen zichtbaar op een map. (3.5.9) |
| `mods_keep` | 1 | Workshop-mods – Oudere versies per mod bewaren [0–20]. Ze staan in de map “_old” van de game: de weg terug als een update je savegame sloopt. 0 = de nieuwe versie vervangt de oude. (3.5.9) |
| `mods_item_mb` | 5000 | Workshop-mods – Mods groter dan … MB weglaten [1–200000] (3.5.9) |
| `mods_free_mb` | 5000 | Workshop-mods – Minstens … MB op de schijf vrijlaten (0 = niet controleren) [0–1000000] (3.5.9) |
| `mods_order` | `state` | Workshop-mods – Volgorde van de lijst: `state` = Eerst wat aandacht nodig heeft / `changed` = Laatst gewijzigde eerst / `name` = Op naam / `game` = Op game / `size` = Grootste eerst (3.5.9) |
| `mods_tell` | `none` | Workshop-mods – Meldingen over mods: `none` = Nooit / `gone` = Alleen als er een verdwenen is / `update` = Alleen bij updates / `both` = Bij allebei (3.5.9) |
| `mods_desktop` | aan | Workshop-mods – Melding op deze pc (3.5.9) |
| `mods_phone` | aan | Workshop-mods – Melding op de telefoon (3.5.9) |
| `dl_on` | aan | Steam-downloads – De downloads van Steam in de gaten houden. Leest wat Steam toch al op deze pc opschrijft en houdt een lijst bij van wat klaar is. Er wordt Steam online niets gevraagd. (3.4.6) |
| `dl_yield` | uit | Steam-downloads – Idlen maakt plaats voor downloads. Alleen als Steam een download tegenhoudt omdat er geïdled wordt. Speeltijd, achievements en ruilkaarten pauzeren tot alles binnen is en gaan dan vanzelf verder. Sta je in Steam downloads tijdens het spelen toe, dan is dit niet nodig. (3.4.6) |
| `dl_power` | `wait` | Steam-downloads – Downloads en slaapstand van de pc: `off` = Hebben niets met elkaar te maken / `wait` = De pc blijft wakker tot alles binnen is (aanbevolen) / `alone` = … en ook downloads alleen mogen hem daarna uitzetten. Wat er aan het eind gebeurt, bepaal je onder ‘Slaapstand pc’; zolang daar niets gekozen is, blijft de pc alleen wakker. Downloads die je hebt gepauzeerd of die Steam voor later heeft gepland, tellen niet. (3.4.6) |
| `dl_tell` | `none` | Steam-downloads – Melden wanneer iets klaar is: `none` = Nooit / `each` = Elke game / `all` = Eén keer, als alles er is (3.4.6) |
| `dl_held` | uit | Steam-downloads – Melden wanneer Steam een download tegenhoudt (3.4.6) |
| `dl_unit` | `bytes` | Steam-downloads – Snelheid tonen in: `bytes` = MB/s / `bits` = Mbit/s (3.4.6) |
| `dl_held_after` | 10 | Steam-downloads – Reageren na … minuten tegenhouden [1–1440] (3.4.6) |
| `dl_yield_max` | 120 | Steam-downloads – Hoogstens … minuten plaatsmaken [5–1440]. Daarna gaat het idlen verder en maakt het pas weer plaats voor een andere download. Komt er toch niets binnen, dan gaat het na 15 minuten verder. (3.4.6) |
| `dl_yield_from` | 0 | Steam-downloads – Alleen plaatsmaken vanaf … uur [0–23] (3.4.6) |
| `dl_yield_to` | 0 | Steam-downloads – … tot … uur [0–23]. Twee keer hetzelfde uur betekent de hele dag. (3.4.6) |
| `dl_every` | 15 | Steam-downloads – Zolang er iets openstaat: elke … seconden kijken [5–600] (3.4.6) |
| `dl_calm` | 60 | Steam-downloads – Anders: elke … seconden kijken [10–3600] (3.4.6) |
| `dl_min_mb` | 0 | Steam-downloads – Pas melden vanaf … MB [0–1000000] (3.4.6) |
| `dl_tools` | uit | Steam-downloads – Steams eigen hulpmiddelen meetellen (Proton, redistributables) (3.4.6) |
| `dl_never` | `[]` | Steam-downloads – Deze games negeren. AppID's, gescheiden door komma's. Worden niet getoond of gemeld, en het idlen maakt er geen plaats voor. (3.4.6) |
| `dl_keep` | 365 | Steam-downloads – Lijst … dagen bewaren (0 = altijd) [0–3650] (3.4.6) |
| `dl_desktop` | aan | Steam-downloads – Melding op deze pc (3.4.6) |
| `dl_phone` | aan | Steam-downloads – Melding op de telefoon (3.4.6) |
| `savegame_ludusavi`, `savegame_ludusavi_scope`, `_save` / `_config` / `_untagged` / `_other_os` / `_proton` / `_registry` / `_cloud`, `_max_files` / `_max_mb`, `_extra_roots`, `_url` | true, library, true/true/true/false/true/true/true, 20000/4096, [], "" | opgeslagen spellen (Ludusavi, 1.3.9) |
| `savegame_nonsteam` | true | Ook hun savegames zoeken (aanbevolen) (2.5.5) |
| `savegame_nonsteam_shortcuts` | true | Spellen die je zelf aan Steam hebt toegevoegd (2.5.5) |
| `savegame_nonsteam_hidden` | true | Ook de in Steam verborgen spellen (2.5.5) |
| `savegame_nonsteam_unknown` | true | Ook tonen als er geen opslagplek bekend is (2.5.5) |
| `savegame_nonsteam_match` | folder | Vinden in de database (2.5.5) |
| `savegame_nonsteam_steam_places` | false | Ook plekken controleren die alleen voor de Steam-versie gelden (2.5.5) |
| `savegame_nonsteam_folders` | [] | Mappen met andere spellen (gescheiden door ;) (2.5.5) |
| `savegame_own_games` | [] | Eigen spellen (2.5.5) |
| `savegame_registry_machine` | true | Ook sleutels voor alle gebruikers van de pc (terugzetten vereist beheerdersrechten) (2.5.5) |
| `savegame_registry_mode` | merge | Bij het terugzetten (2.5.5) |
| `savegame_registry_max_kb` | 10240 | Veiligheidsrem – hooguit KB per spel (2.5.5) |
| `save_editor_backup` / `_backup_keep` / `_full_backup`, `_confirm`, `_keep_types`, `_check_changed`, `_decompress`, `_hex_fallback`, `_max_mb`, `_sqlite_rows`, `_case` / `_regex` / `_keys` / `_values` / `_whole`, `_hex_width`, `_endian`, `_json_indent`, `_encoding`, `_registry`, `_list_all`, `_format_map` | true / 20 / false, true, true, true, true, true, 64, 5000, false/false/true/true/false, 16, little, auto, auto, true, false, "" | savegame-editor (1.4.1) |
| `savetab_show`, `_autoscan`, `_extra`, `_backups`, `_sort`, `_double` | all, true, true, true, name, edit | 💾 Savegames (1.4.7) |
| `cheats_prefer`, `_only_library`, `_confirm`, `_verify`, `_clamp`, `_check_running`, `_group_digits`, `_mod_updates`, `_own_file` | true, false, true, true, true, true, true, true, "" | Savegames in gewone taal, cheatmenu en mods (1.5.7) |
| `collections_rules` / `collections_prefix` | `tag`, `playtime` / `SIA · ` | collecties opruimen |
| `collections_auto_rules` | [] | eigen automatische regels voor collecties (1.5.3) |
| `collections_min_size` | 2 | kleinste collectie van de ingebouwde regels (1.5.3) |
| `store_search_facts_limit` | 200 | spellen die één klik op “Uitspeeltijden en ProtonDB laden” in de winkelzoekfunctie opvraagt (1.9.0) |
| `proton_cache_days` | 30 | dagen voordat ProtonDB opnieuw naar een spel wordt gevraagd (1.9.0) |
| `proton_pause_ms` | 300 | pauze tussen twee vragen aan ProtonDB in milliseconden (1.9.0) |
| `bundles_auto` | aan | Automatisch bijwerken als de lijst te oud is (2.1.1) |
| `bundles_cache_hours` | 24 | Te oud na (uren) (2.1.1) |
| `bundles_full_days` | 14 | Alle nummers opnieuw doorlopen na (dagen) (2.1.1) |
| `bundles_pause_ms` | 500 | Pauze tussen twee vragen (ms) (2.1.1) |
| `bundles_limit` | 5000 | Hoogstens zoveel rijen (0 = alle, aanbevolen 5000) (2.1.1) |
| `bundles_double` | store | Dubbelklik (2.1.1) |
| `cart_max_items` | 50 | Hoogstens per klik (2.1.1) |
| `cart_batch` | 10 | Samen verstuurd (2.1.1) |
| `cart_pause_ms` | 1000 | Pauze tussen twee porties (ms) (2.1.1) |
| `cart_confirm` | aan | Eerst de lijst met de prijzen van vandaag tonen (2.1.1) |
| `cart_warn_total` | 50 | Nog eens vragen boven (€, 0 = nooit) (2.1.1) |
| `cart_unmark` | aan | Daarna de markeringen verwijderen (2.1.1) |
| `cart_open` | browser | Daarna (2.1.1) |
| `pkgs_on` | off | De hele pakkettencatalogus cachen (2.1.9) |
| `pkgs_scope` | hidden | Omvang (2.1.9) |
| `pkgs_stream` | aan | Gewijzigde pakketten verversen uit Steams lijst met wijzigingen (2.1.9) |
| `pkgs_minutes` | 5 | Naar de lijst met wijzigingen kijken om de (minuten) (2.1.9) |
| `pkgs_full_days` | 30 | Alles opnieuw doorlopen na (dagen) (2.1.9) |
| `pkgs_recent` | 100000 | Nieuwste pakketnummers in de korte ronde (2.1.9) |
| `pkgs_pause_ms` | 500 | Pauze tussen twee vragen (ms) (2.1.9) |
| `pkgs_single` | off | Ook pakketten met maar één game tonen bij het zoeken naar pakketten (2.1.9) |
| `mkt_on` | off | De hele Steam-markt in de cache houden (2.3.8) |
| `mkt_scope` | all | Wat laden (2.3.8) |
| `mkt_auto` | on | Automatisch bijwerken (2.3.8) |
| `mkt_days` | 7 | Bijwerken om de (dagen) (2.3.8) |
| `mkt_pause` | 5 | Pauze tussen twee vragen (seconden) (2.3.8) |
| `mkt_rest_minutes` | 5 | Pauze na "te veel verzoeken" (minuten, verdubbelt telkens) (2.3.8) |
| `mkt_only` | "" | Alleen deze spellen (AppID's) (2.3.8) |
| `mkt_skip` | "" | Deze spellen overslaan (AppID's) (2.3.8) |
| `mkt_points` | 60 | Eerdere prijzen per voorwerp bewaren (2.3.8) |
| `mkt_results` | 1000 | Hoogstens zoveel treffers tonen (2.3.8) |
| `mkt_convert` | on | Prijzen omrekenen naar mijn valuta (2.3.8) |
| `mh_on` | off | Prijsverloop van alle voorwerpen laden (2.4.4) |
| `mh_scope` | all | Wat laden (2.4.4) |
| `mh_own_first` | on | Mijn eigen voorwerpen vóór al het andere (2.4.4) |
| `mh_order` | offers | Wat eerst komt (2.4.4) |
| `mh_days` | 0 | Steam opnieuw om een verloop vragen (2.4.4) |
| `mh_keep_days` | 0 | Hoeveel verloop bewaren (2.4.4) |
| `mh_min_offers` | 0 | Alleen voorwerpen met minstens zoveel aanbiedingen (2.4.4) |
| `mh_min_price` | 0.0 | Alleen voorwerpen vanaf deze prijs (US-dollar) (2.4.4) |
| `mh_only` | "" | Alleen deze spellen (AppID's) (2.4.4) |
| `mh_skip` | "" | Deze spellen overslaan (AppID's) (2.4.4) |
| `mh_pause` | 8 | Pauze tussen twee vragen (seconden) (2.4.4) |
| `mh_adapt` | on | Na ‘te veel verzoeken’ vanzelf langzamer vragen (2.4.4) |
| `mh_rest_minutes` | 5 | Pauze na "te veel verzoeken" (minuten, verdubbelt telkens) (2.4.4) |
| `mh_cap_gb` | 10 | Dit bestand mag hoogstens zo groot worden (GB) (2.4.4) |
| `mh_min_free_gb` | 5 | Altijd vrij laten op de schijf (GB) (2.4.4) |
| `swap_need` | missing | Kaarten ruilen – Jij krijgt (2.6.5) |
| `swap_fair` | missing | Kaarten ruilen – De ander krijgt (2.6.5) |
| `swap_keep` | 1 | Kaarten ruilen – Hoeveel van elke kaart je houdt (2.6.5) |
| `swap_max` | 20 | Kaarten ruilen – Hoogstens zoveel ruilen per aanbod (0 = alle) (2.6.5) |
| `swap_foil` | on | Kaarten ruilen – Ook glanskaarten ruilen (alleen glans tegen glans) (2.6.5) |
| `swap_skip_full` | on | Kaarten ruilen – Badges overslaan die al op het hoogste niveau zijn (2.6.5) |
| `swap_keep_theirs` | 1 | Kaarten ruilen – Hoeveel van elke kaart de ander houdt (2.6.5) |
| `swap_max_loss` | 0.0 | Kaarten ruilen – Jouw kaart mag hoogstens zoveel meer waard zijn (0 = maakt niet uit) (2.6.5) |
| `swap_skip_games` | – | Kaarten ruilen – Deze spellen overslaan (AppID's) (2.6.5) |
| `swap_remember_days` | 3 | Kaarten ruilen – Kaarten van een geopend aanbod zoveel dagen vrijhouden (0 = nee) (2.6.5) |
| `swap_most` | 50 | Kaarten ruilen – Hoogstens zoveel mensen per zoekactie (0 = iedereen) (2.6.5) |
| `swap_pause` | 8 | Kaarten ruilen – Pauze tussen twee vragen (seconden) (2.6.5) |
| `swap_login` | off | Kaarten ruilen – Lezen met je eigen login (toont ook inventarissen alleen voor vrienden) (2.6.5) |
| `swap_fill` | on | Kaarten ruilen – Kaarten noemen in de link naar de ruilpagina (2.6.5) |
| `swap_only` | off | Kaarten ruilen – Alleen mensen met passende ruilen tonen (2.6.5) |
| `swap_hours` | 12 | Kaarten ruilen – Kaarten van vrienden gelden zoveel uur als actueel (2.6.5) |
| `swap_people` | [] | Kaarten ruilen – Persoon toevoegen (2.6.5) |
| `swap_hidden` | [] | Kaarten ruilen – Deze persoon nooit vragen (2.6.5) |
| `buy_goal` | `set` | Ontbrekende kaarten kopen – Doel: `set` = elke set één keer afmaken / `level` = tot het gekozen badge-level (4.0.1) |
| `buy_level` | 5 | Ontbrekende kaarten kopen – Kaarten verzamelen tot dit badge-level [1–5] (3.2.7) |
| `buy_foil` | uit | Ontbrekende kaarten kopen – Ook glimmende badges (duur) (3.2.7) |
| `buy_min_have` | 1 | Ontbrekende kaarten kopen – Alleen sets met minstens zoveel verschillende kaarten (0 = ook nooit begonnen sets) [0–20] (3.2.7) |
| `buy_min_share` | 0 | Ontbrekende kaarten kopen – Alleen sets die voor minstens dit percentage compleet zijn [0–100] (3.2.7) |
| `buy_min_hours` | 0 | Ontbrekende kaarten kopen – Alleen games met minstens zoveel uren [0–100000] (3.2.7) |
| `buy_max_sets` | 10 | Ontbrekende kaarten kopen – Zoveel sets in één keer (0 = alle) [0–500] (3.2.7) |
| `buy_order` | `fewest` | Ontbrekende kaarten kopen – Welke sets eerst: `fewest` = minste ontbrekende kaarten / `cheap` = goedkoopste / `played` = meest gespeeld eerst / `name` = op naam (3.2.7) |
| `buy_max_card` | 0 | Ontbrekende kaarten kopen – Sets overslaan met een kaart die duurder is dan (0 = geen limiet) [0–1000] (3.2.7) |
| `buy_max_set` | 0 | Ontbrekende kaarten kopen – Sets overslaan die in totaal meer kosten dan (0 = geen limiet) [0–10000] (3.2.7) |
| `buy_budget` | 0 | Ontbrekende kaarten kopen – In één keer niet boven dit bedrag gaan (0 = geen limiet) [0–100000] (3.2.7) |
| `buy_skip_drops` | uit | Ontbrekende kaarten kopen – Games overslaan die nog gratis kaarten geven (3.2.7) |
| `buy_skip_games` | – | Ontbrekende kaarten kopen – Deze spellen overslaan (AppID's) (3.2.7) |
| `buy_again_days` | 1 | Ontbrekende kaarten kopen – Een bij Steam geopende set zoveel dagen niet opnieuw voorstellen [0–60] (3.2.7) |
| `buy_per_page` | 15 | Ontbrekende kaarten kopen – Verschillende kaarten op één Steam-pagina [1–100] (3.2.7) |
| `buy_open` | aan | Ontbrekende kaarten kopen – Bij het openen van de pagina lezen wat te oud is (3.2.7) |
| `buy_pause` | 3 | Ontbrekende kaarten kopen – Pauze tussen twee vragen (seconden) [1–60] (3.2.7) |
| `buy_hours` | 6 | Ontbrekende kaarten kopen – Kaarten en prijzen gelden zoveel uren als actueel [1–720] (3.2.7) |
| `buy_all` | aan | Ontbrekende kaarten kopen – Prijzen van alle passende sets beetje bij beetje op de achtergrond inlezen (3.9.8) |
| `buy_all_pause` | 8 | Ontbrekende kaarten kopen – Pauze tussen twee vragen op de achtergrond (seconden) [3–120] (3.9.8) |
| `buy_all_days` | 7 | Ontbrekende kaarten kopen – Prijzen op de achtergrond opnieuw inlezen na zoveel dagen [1–90] (3.9.8) |
| `fc_by` | `total` | Vergelijken met vrienden – De plaatsen tellen: `total` = alle uren / `recent` = de laatste twee weken (3.1.2) |
| `fc_view` | `friends` | Vergelijken met vrienden – Eerst tonen: `friends` = Vrienden / `together` = Eén vriend / `games` = Spel voor spel (3.1.2) |
| `fc_open` | aan | Vergelijken met vrienden – Bij het openen van de pagina lezen wat te oud is (3.1.2) |
| `fc_free` | aan | Vergelijken met vrienden – Gespeelde gratis spellen meetellen (3.1.2) |
| `fc_private` | aan | Vergelijken met vrienden – Ook vrienden zonder zichtbare uren tonen (3.1.2) |
| `fc_played` | uit | Vergelijken met vrienden – Alleen spellen die beiden hebben gespeeld (3.1.2) |
| `fc_min_hours` | 0 | Vergelijken met vrienden – Spellen: pas vanaf zoveel uren (0 = alle) [0–10000] (3.1.2) |
| `fc_skip_games` | – | Vergelijken met vrienden – Deze spellen overslaan (AppID's) (3.1.2) |
| `fc_most` | 0 | Vergelijken met vrienden – Hoogstens zoveel vrienden per keer (0 = alle) [0–2000] (3.1.2) |
| `fc_pause` | 1 | Vergelijken met vrienden – Pauze tussen twee vragen (seconden) [0–60] (3.1.2) |
| `fc_hours` | 24 | Vergelijken met vrienden – Uren van vrienden gelden zoveel uur als actueel [1–720] (3.1.2) |
| `fc_hidden` | [] | Vergelijken met vrienden – Deze persoon nooit vragen (3.1.2) |
| `ng_kind` | `any` | Spelavond – Wat het kan: `any` = Alle multiplayerspellen / `online` = Online / `coop` = Samen (co-op) / `versus` = Tegen elkaar / `couch` = Op één bank / `lan` = In een lokaal netwerk (3.6.7) |
| `ng_show` | `any` | Spelavond – Wie het heeft: `any` = Alles wat kan / `all` = Iedereen heeft het / `share` = Eén exemplaar is genoeg / `buy` = Iemand mist het (3.6.7) |
| `ng_sort` | `played` | Spelavond – Volgorde: `played` = Meeste uren samen / `fresh` = Nauwelijks gespeeld eerst / `liked` = Beste recensies eerst / `name` = Op naam / `price` = Goedkoopste eerst (3.6.7) |
| `ng_played` | `any` | Spelavond – Tot nu toe gespeeld: `any` = Nieuw en bekend / `new` = Nieuw voor iedereen / `known` = Iedereen kent het (3.6.7) |
| `ng_missing` | 1 | Spelavond – Kopen voorstellen als hooguit zoveel mensen het spel missen (0 = nooit) [0–10] (3.6.7) |
| `ng_price` | 0 | Spelavond – Kopen voorstellen tot deze prijs per persoon (0 = maakt niet uit) [0–500] (3.6.7) |
| `ng_reviews` | 0 | Spelavond – Recensies: minstens zoveel procent positief (0 = maakt niet uit) [0–100] (3.6.7) |
| `ng_share` | aan | Spelavond – Spellen met Remote Play Together meetellen, waarbij één exemplaar genoeg is (3.6.7) |
| `ng_free` | aan | Spelavond – Gratis spellen tonen die iemand nog moet toevoegen (3.6.7) |
| `ng_most` | 2000 | Spelavond – De winkel naar hooguit zoveel spellen vragen [100–20000] (3.6.7) |
| `ng_open` | aan | Spelavond – Lezen wat ontbreekt zodra de groep verandert (3.6.7) |
| `ng_names` | aan | Spelavond – In de gekopieerde tekst zeggen wie een spel mist (3.6.7) |
| `ng_skip` | – | Spelavond – Deze spellen overslaan (AppID's) (3.6.7) |
| `ng_hours` | 24 | Spelavond – Gegevens uit de winkel gelden zoveel uur [1–168] (3.6.7) |
| `fa_by` | `unlocked` | Achievements vergelijken – De plaatsen tellen: `unlocked` = ontgrendelde achievements / `perfect` = spellen op 100 % / `average` = gemiddelde voortgang (3.2.6) |
| `fa_view` | `friends` | Achievements vergelijken – Eerst tonen: `friends` = Vrienden / `together` = Eén vriend / `games` = Spel voor spel (3.2.6) |
| `fa_show` | `all` | Achievements vergelijken – Van één vriend tonen: `all` = alle spellen / `theirs` = je vriend heeft er meer / `mine` = jij hebt er meer (3.2.6) |
| `fa_open` | aan | Achievements vergelijken – Bij het openen van de pagina lezen wat te oud is (3.2.6) |
| `fa_secret` | uit | Achievements vergelijken – Tekst van verborgen achievements tonen (3.2.6) |
| `fa_started` | uit | Achievements vergelijken – Alleen spellen die jullie allebei zijn begonnen (3.2.6) |
| `fa_min_total` | 0 | Achievements vergelijken – Spellen: pas vanaf zoveel achievements (0 = alle) [0–5000] (3.2.6) |
| `fa_unplayed` | uit | Achievements vergelijken – Ook vragen naar spellen zonder speeltijd (meer vragen aan Steam) (3.2.6) |
| `fa_most` | 0 | Achievements vergelijken – Hoogstens zoveel vrienden per keer (0 = alle) [0–2000] (3.2.6) |
| `fa_pause` | 1 | Achievements vergelijken – Pauze tussen twee vragen (seconden) [0–60] (3.2.6) |
| `fa_single` | 50 | Achievements vergelijken – Als Steam alleen spel voor spel antwoordt: hoogstens zoveel spellen per vriend (0 = geen) [0–500] (3.2.6) |
| `fa_hours` | 72 | Achievements vergelijken – Achievements van vrienden gelden zoveel uur als actueel [1–720] (3.2.6) |
| `boom_timer_seconds` | 120 | Zelfvernietigingsmodus – Veiligheidstimer (seconden, minstens 120) (2.6.6) |
| `boom_what` | `idle` | Zelfvernietigingsmodus – Soort zelfvernietiging. "Echt" betekent: Steam start de game alsof je op Spelen klikte. Programma's, tools, games die nog een update nodig hebben en alles wat de beveiligingen weren, doen niet mee. Games via een andere launcher moet je misschien zelf sluiten. `idle` = De hele bibliotheek in idle / `real` = Alle geïnstalleerde games, echt / `both` = Allebei: geïnstalleerde echt, de rest in idle (3.0.2) |
| `boom_phone` | off | Zelfvernietigingsmodus – Telefoons mogen deze modus starten. Uit (aanbevolen): geen enkele telefoon kan hem starten, ook geen beheerderstelefoon. Stoppen werkt altijd. Alleen hier op de pc te wijzigen. (3.0.2) |
| `boom_real_pause` | 5.0 | Zelfvernietigingsmodus – Echte games: pauze ertussen (seconden) (3.0.2) |
| `boom_real_max` | 0 | Zelfvernietigingsmodus – Echte games: hoogstens (0 = alle) (3.0.2) |
| `boom_real_grace` | 10 | Zelfvernietigingsmodus – Echte games: tijd om zelf te sluiten (seconden) (3.0.2) |
| `boom_kinds` | game, free, app, tool, extra, family | Zelfvernietigingsmodus – Wat start (2.6.6) |
| `boom_excluded` | off | Zelfvernietigingsmodus – Ook uitgesloten games starten (2.6.6) |
| `boom_wave` | 10 | Zelfvernietigingsmodus – Games per golf (2.6.6) |
| `boom_wave_pause` | 1.0 | Zelfvernietigingsmodus – Pauze tussen twee golven (seconden) (2.6.6) |
| `boom_minutes` | 0 | Zelfvernietigingsmodus – Stoppen na (minuten, 0 = tot ik stop) (2.6.6) |
| `boom_min_free_mb` | 0 | Zelfvernietigingsmodus – Noodrem: stoppen onder (MB vrij geheugen, 0 = uit) (2.6.6) |
| `boom_low_priority` | on | Zelfvernietigingsmodus – Processor eerst aan Windows en het log laten (2.6.6) |
| `boom_resume` | on | Zelfvernietigingsmodus – Daarna verdergaan met wat eerst draaide (2.6.6) |
| `boom_backup` | on | Zelfvernietigingsmodus – Instellingen en databases vooraf veiligstellen (2.6.6) |
| `boom_beat_seconds` | 1.0 | Zelfvernietigingsmodus – Crashlog: toestand noteren elke (seconden) (2.6.6) |
| `boom_keep_logs` | 10 | Zelfvernietigingsmodus – Crashlogs bewaren (2.6.6) |
| `mw_on` | on | Prijsalarm – Prijzen van de volglijst controleren (aanbevolen) (2.6.1) |
| `mw_minutes` | 30 | Prijsalarm – Controleren elke … minuten (2.6.1) |
| `mw_desktop` | on | Prijsalarm – Melding op deze pc (2.6.1) |
| `mw_phone` | on | Prijsalarm – Melding op de telefoon (2.6.1) |
| `mw_quiet` | off | Prijsalarm – Stille uren: in deze tijd geen alarm (2.6.1) |
| `mw_quiet_from` | 22 | Prijsalarm – Stil vanaf (uur) (2.6.1) |
| `mw_quiet_to` | 8 | Prijsalarm – Stil tot (uur) (2.6.1) |
| `mw_quiet_do` | later | Prijsalarm – Alarmen uit de stille uren (2.6.1) |
| `mw_new_drop` | 10 | Prijsalarm – Melden als het … % daalt (0 = nee) (2.6.1) |
| `mw_new_rise` | 0 | Prijsalarm – Melden als het … % stijgt (0 = nee) (2.6.1) |
| `mw_new_days` | 7 | Prijsalarm – De verandering telt binnen (2.6.1) |
| `mw_new_once` | off | Prijsalarm – Maar één keer melden, dan uitschakelen (2.6.1) |
| `mw_source` | lowest | Prijsalarm – Welke prijs telt (2.6.1) |
| `mw_confirm` | 1 | Prijsalarm – Pas melden na zoveel controles achter elkaar (2.6.1) |
| `mw_rearm` | 3 | Prijsalarm – Weer klaar zodra de prijs … % is teruggegaan (2.6.1) |
| `mw_more` | 10 | Prijsalarm – Opnieuw melden als de prijs nog eens … % verandert (0 = nee) (2.6.1) |
| `mw_repeat_hours` | 0 | Prijsalarm – Elke … uur herinneren zolang het duurt (0 = nee) (2.6.1) |
| `mw_min_sold` | 0 | Prijsalarm – Alleen melden als er in 24 uur minstens zoveel zijn verkocht (2.6.1) |
| `mw_pause` | 8 | Prijsalarm – Pauze tussen twee vragen (seconden) (2.6.1) |
| `mw_adapt` | on | Prijsalarm – Na ‘te veel verzoeken’ vanzelf langzamer vragen (2.6.1) |
| `mw_rest_minutes` | 5 | Prijsalarm – Pauze na "te veel verzoeken" (minuten, verdubbelt telkens) (2.6.1) |
| `mw_log_most` | 200 | Prijsalarm – Zoveel eerdere alarmen bewaren (2.6.1) |
| `cleanup_steam_leftovers` | aan | Steam-restanten |

## Telefoonbediening
| Sleutel | Standaard | Betekenis |
|---|---|---|
| `remote_enabled` | uit | aan/uit |
| `remote_port` | 8765 | poort |
| `remote_address` (2.2.3) | – | Adres in de QR-code; leeg = het eerste (thuisnetwerk) |
| `remote_tls` | aan | versleuteling |
| `remote_cert_renew` / `remote_cert_every` / `remote_cert_unit` | `start` / 30 / `days` | certificaat vernieuwen |
| `remote_relay` (2.1.6) | off | Thuis en onderweg |
| `remote_relay_url` | – | Adres van de postbus |
| `remote_relay_access` / `remote_relay_key` | – | De twee sleutels van de postbus, versleuteld opgeslagen |
| `remote_relay_actions` | on | Ook onderweg bedienen (uit: alleen kijken) |
| `remote_relay_login` | on | Aanmelden bij Steam ook onderweg |
| `remote_relay_log` | on | Logboek ook onderweg tonen |
| `remote_phones` (2.5.7) | – | De gekoppelde telefoons met sleutels en rechten, versleuteld opgeslagen |
| `remote_new_role` | `control` | Rechten van nieuw gekoppelde telefoons (`read`, `control`) |
| `remote_relay_admin` | aan | Beheerders mogen ook onderweg telefoons beheren |
| `remote_control_login` | aan | Telefoons met "Bedienen" mogen ook bij Steam inloggen |
| `remote_control_settings` (2.9.8) | aan | Telefoons met "Bedienen" mogen de instellingen van het programma wijzigen. Pagina's over toegang, aanmeldingen en andere diensten vereisen altijd een beheerderstelefoon. |
| `remote_sync_phones` (3.1.5) | aan | Gekoppelde telefoons die instellingen mogen wijzigen, delen de instellingen van deze pc |
| `remote_friends` (3.2.1) | `all` | Telefoons mogen de vergelijking met vrienden zien: `all` = Alle gekoppelde telefoons / `control` = Alleen telefoons met "Bedienen" of "Beheerder" / `admin` = Alleen beheerderstelefoons / `off` = Geen telefoon, alleen deze pc. Namen en uren van je vrienden gaan dan van deze pc naar de telefoon, altijd via de versleutelde lijn. De telefoon bewaart er niets van. |
| `remote_friend_achievements` (3.2.6) | `same` | Telefoons mogen de vergelijking van achievements zien: `same` = Zelfde als bij de uren / `all` = Alle gekoppelde telefoons / `control` = Alleen telefoons met "Bedienen" of "Beheerder" / `admin` = Alleen beheerderstelefoons / `off` = Geen telefoon, alleen deze pc. Namen van je vrienden en hun achievements gaan dan van deze pc naar de telefoon, altijd via de versleutelde lijn. Steam toont beide toch al aan iedereen, en de telefoon bewaart er niets van. |
| `remote_night` (3.6.7) | `same` | Telefoons mogen de spelavond zien: `same` = Zelfde als bij de uren / `all` = Alle gekoppelde telefoons / `control` = Alleen telefoons met "Bedienen" of "Beheerder" / `admin` = Alleen beheerderstelefoons / `off` = Geen telefoon, alleen deze pc. Namen van je vrienden en welke spellen ze hebben gaan dan van deze pc naar de telefoon, altijd over de versleutelde lijn. Steam toont beide toch al aan iedereen, en de telefoon slaat er niets van op. |
| `remote_paid` (3.3.0) | `admin` | Welke telefoons de betaalde prijzen mogen zien: `all` = Alle gekoppelde telefoons / `control` = Alleen telefoons met "Bedienen" of "Beheerder" / `admin` = Alleen beheerderstelefoons / `off` = Geen telefoon, alleen deze pc. Wat je kocht en wat het kostte gaat dan van deze pc naar die telefoons, alleen via de versleutelde lijn. Betaalgegevens worden niet gelezen of verstuurd. |
| `remote_wishes` (3.3.3) | `all` | Welke telefoons de verlanglijst mogen zien: `all` = Alle gekoppelde telefoons / `control` = Alleen telefoons met "Bedienen" of "Beheerder" / `admin` = Alleen beheerderstelefoons / `off` = Geen telefoon, alleen deze pc. De lijst, de prijzen en je wensen gaan dan van deze pc naar die telefoons, alleen via de versleutelde lijn. Een wens wijzigen kan alleen een telefoon die mag bedienen. |
| `remote_saves` (3.3.4) | `all` | Welke telefoons de back-ups van savegames mogen zien: `all` = Alle gekoppelde telefoons / `control` = Alleen telefoons met "Bedienen" of "Beheerder" / `admin` = Alleen beheerderstelefoons / `off` = Geen telefoon, alleen deze pc. Alleen de namen van de games en de datum en grootte van de back-ups gaan naar die telefoons, nooit een bestand. Een telefoon die mag bedienen kan ook een back-up starten. |
| `remote_level` (3.3.5) | `all` | Welke telefoons het Steam-level mogen zien: `all` = Alle gekoppelde telefoons / `control` = Alleen telefoons met "Bedienen" of "Beheerder" / `admin` = Alleen beheerderstelefoons / `off` = Geen telefoon, alleen deze pc. Je level, je XP en de badges van de goedkoopste weg gaan naar die telefoons. Een telefoon die mag bedienen kan de pc ook opnieuw bij Steam laten kijken. |
| `remote_steam_check` (3.3.7) | `all` | Telefoons mogen de Steam-check zien: `all` = Alle gekoppelde telefoons / `control` = Alleen telefoons met "Bedienen" of "Beheerder" / `admin` = Alleen beheerderstelefoons / `off` = Geen telefoon, alleen deze pc. De pagina toont alleen welke antwoorden zoals verwacht zijn, nooit wat erin staat. |
| `remote_shots` (3.3.8) | `all` | Welke telefoons mogen zien hoeveel screenshots er zijn: `all` = Alle gekoppelde telefoons / `control` = Alleen telefoons met "Bedienen" of "Beheerder" / `admin` = Alleen beheerderstelefoons / `off` = Geen telefoon, alleen deze pc. Alleen de namen van de games, aantallen, datums en groottes gaan naar die telefoons. Een telefoon die mag bedienen kan nieuwe afbeeldingen ook laten kopiëren. |
| `remote_shot_pics` (3.3.8) | `off` | Welke telefoons kleine voorbeelden van de screenshots mogen zien: `all` = Alle gekoppelde telefoons / `control` = Alleen telefoons met "Bedienen" of "Beheerder" / `admin` = Alleen beheerderstelefoons / `off` = Geen telefoon, alleen deze pc. Uit tot je het aanzet, want op screenshots kunnen chats of namen te zien zijn. Alleen het kleine voorbeeld van Steam wordt verstuurd, ongeveer 200 pixels breed, via de versleutelde verbinding en pas als je in de app een game opent. De telefoon slaat het niet op. |
| `remote_room` (3.4.0) | `all` | Wie de schijven en geïnstalleerde games ziet: `all` = Alle gekoppelde telefoons / `control` = Alleen telefoons met "Bedienen" of "Beheerder" / `admin` = Alleen beheerderstelefoons / `off` = Geen telefoon, alleen deze pc. De telefoon krijgt de korte naam van elke schijf, de vrije ruimte en per game naam, grootte, eigen uren, laatste keer spelen en leeftijd van de savegame-back-up. Geen mappen. Vanaf de telefoon kan niets worden verwijderd. |
| `remote_diary` (3.4.1) | `all` | Wie het speeldagboek ziet: `all` = Alle gekoppelde telefoons / `control` = Alleen telefoons met "Bedienen" of "Beheerder" / `admin` = Alleen beheerderstelefoons / `off` = Geen telefoon, alleen deze pc. De telefoon krijgt wanneer je welke game hoelang hebt gespeeld, en de echte uren van je bibliotheek. Vanaf de telefoon kan niets worden veranderd of verwijderd. |
| `remote_trophies` (3.4.3) | `all` | Prijzenkast op telefoons: `all` = Alle gekoppelde telefoons / `control` = Alleen telefoons met "Bedienen" of "Beheerder" / `admin` = Alleen beheerderstelefoons / `off` = Geen telefoon, alleen deze pc. De telefoon krijgt de namen van je zeldzaamste prestaties met hun game, de punten en de totalen. Verborgen games blijven erbuiten. |
| `remote_pile` (3.4.4) | `all` | Wie de stapel der schaamte ziet: `all` = Alle gekoppelde telefoons / `control` = Alleen telefoons met "Bedienen" of "Beheerder" / `admin` = Alleen beheerderstelefoons / `off` = Geen telefoon, alleen deze pc. De telefoon krijgt de namen van je games met hun status, je eigen uren, de speelduur en wanneer je voor het laatst echt speelde. Hij kan ook de status van een game instellen. |
| `remote_gone` (3.4.7) | `all` | Niet meer verkochte games op telefoons: `all` = Alle gekoppelde telefoons / `control` = Alleen telefoons met "Bedienen" of "Beheerder" / `admin` = Alleen beheerderstelefoons / `off` = Geen telefoon, alleen deze pc. De telefoon krijgt de namen van deze games, sinds wanneer ze weg zijn en jouw uren erin, desgewenst ook die van je verlanglijst. Verborgen games blijven buiten beeld. |
| `remote_addons` (3.4.9) | `all` | DLC's van je games op telefoons: `all` = Alle gekoppelde telefoons / `control` = Alleen telefoons met "Bedienen" of "Beheerder" / `admin` = Alleen beheerderstelefoons / `off` = Geen telefoon, alleen deze pc. De telefoon krijgt de namen en prijzen van de ontbrekende DLC's en hoeveel DLC's je per game hebt. Verborgen games blijven buiten beeld. |
| `remote_launch` (3.5.0) | `control` | Opstartopties op telefoons: `all` = Alle gekoppelde telefoons / `control` = Alleen telefoons met "Bedienen" of "Beheerder" / `admin` = Alleen beheerderstelefoons / `off` = Geen telefoon, alleen deze pc. Alleen lezen: een opstartoptie kan elk programma starten, dus wijzigen kan alleen op de pc. Wachtwoorden en sleutels zijn zwartgemaakt, verborgen games blijven buiten beeld. |
| `remote_players` (3.5.2) | `all` | Spelersaantallen op telefoons: `all` = Alle gekoppelde telefoons / `control` = Alleen telefoons met "Bedienen" of "Beheerder" / `admin` = Alleen beheerderstelefoons / `off` = Geen telefoon, alleen deze pc. De telefoon krijgt de namen van je games, hoeveel mensen ze spelen en je eigen uren. Verborgen games blijven erbuiten. |
| `remote_cloud` (3.5.3) | `all` | Steam Cloud op telefoons: `all` = Alle gekoppelde telefoons / `control` = Alleen telefoons met "Bedienen" of "Beheerder" / `admin` = Alleen beheerderstelefoons / `off` = Geen telefoon, alleen deze pc. Telefoons zien de games met aantal en grootte van de bestanden, nooit bestandsnamen of inhoud. De kopieën komen altijd op de pc. Verborgen games blijven buiten beeld. |
| `remote_jotter` (3.5.5) | `control` | Gamenotities op telefoons: `all` = Alle gekoppelde telefoons / `control` = Alleen telefoons met "Bedienen" of "Beheerder" / `admin` = Alleen beheerderstelefoons / `off` = Geen telefoon, alleen deze pc. De telefoon krijgt alles wat je geschreven hebt, je cijfers, de standen en je uren, altijd versleuteld. Hij bewaart er niets van. Telefoons die mogen bedienen, kunnen ook schrijven. Verborgen games blijven erbuiten. |
| `remote_shops` (3.5.6) | `all` | Games uit andere winkels op telefoons: `all` = Alle gekoppelde telefoons / `control` = Alleen telefoons met "Bedienen" of "Beheerder" / `admin` = Alleen beheerderstelefoons / `off` = Geen telefoon, alleen deze pc. De telefoon krijgt de namen, de winkels, of een game geïnstalleerd is, je uren en de overeenkomst met Steam. Nooit een map. Verborgen games blijven erbuiten. |
| `remote_companions` (3.5.8) | `control` | Programma's bij games op telefoons: `all` = Alle gekoppelde telefoons / `control` = Alleen telefoons met "Bedienen" of "Beheerder" / `admin` = Alleen beheerderstelefoons / `off` = Geen telefoon, alleen deze pc. De telefoon ziet de namen van de programma's, of ze open zijn en wat er laatst gebeurde, nooit een bestand of map. Telefoons die mogen bedienen kunnen een programma aan- of uitzetten, maar niets toevoegen of starten. |
| `remote_mods` (3.5.9) | `all` | Workshop-mods op telefoons: `all` = Alle gekoppelde telefoons / `control` = Alleen telefoons met "Bedienen" of "Beheerder" / `admin` = Alleen beheerderstelefoons / `off` = Geen telefoon, alleen deze pc. Telefoons zien de mods met hun stand en grootte, nooit een map van deze pc. Kopieën komen altijd op de pc terecht. Verborgen games blijven verborgen. |
| `remote_downloads` (3.4.6) | `all` | Wie de downloads van Steam ziet: `all` = Alle gekoppelde telefoons / `control` = Alleen telefoons met "Bedienen" of "Beheerder" / `admin` = Alleen beheerderstelefoons / `off` = Geen telefoon, alleen deze pc. De telefoon krijgt de naam en grootte van wat Steam downloadt en heeft gedownload, de snelheid en of het idlen plaatsmaakt. Geen mappen. Een telefoon die mag besturen, kan het idlen laten plaatsmaken of verdergaan. |
| `remote_read_log` | aan | Telefoons met "Alleen kijken" mogen het logboek zien |
| `remote_phone_note` | aan | Melding op deze pc als een telefoon wordt gekoppeld |
| `remote_away_days` | 0 | Telefoons afmelden die zoveel dagen weg waren (0 = nooit) |
| `remote_patch_show` (2.9.4) | aan | Bij Android-telefoons de datum van de beveiligingsupdate tonen |
| `remote_patch_days` | 90 | Beveiligingsupdates markeren die ouder zijn dan zoveel dagen (0 = nooit) |
| `remote_relay_pair` (2.7.2) | aan | Nieuwe telefoons via de postbus koppelen |
| `remote_invite_minutes` | 10 | Vanaf elke plek koppelen: minuten tot de QR-code verloopt |
| `remote_invite_phones` | 1 | Vanaf elke plek koppelen: telefoons per QR-code |
| `chat_on` (2.5.8) | aan | Messenger tussen deze pc en de telefoons |
| `chat_between` | aan | Telefoons mogen elkaar schrijven |
| `chat_read_only` | aan | Telefoons die alleen mogen kijken, mogen schrijven |
| `chat_road` | aan | Ook onderweg, via je Cloudflare-postvak |
| `chat_receipts` | aan | Anderen tonen wat ik heb gelezen |
| `chat_sound` | aan | Geluid bij nieuwe berichten |
| `chat_secret` | uit | Nieuwe berichten afdekken (topgeheim) |
| `chat_enter` | aan | Enter verstuurt, Shift + Enter geeft een nieuwe regel |
| `chat_note` | `name` | Melding bij nieuwe berichten (`off`, `some`, `name`, `full`) |
| `chat_burn` | 0 | Nieuwe berichten vernietigen zichzelf na het lezen (`0`, `10`, `60`, `3600`, `86400`) |
| `chat_keep_days` | 0 | Berichten op dit apparaat verwijderen na (`0`, `1`, `7`, `30`, `90`, `365`) |
| `chat_days` | 14 | Niet-bezorgde berichten wachten (`1`, `7`, `14`, `30`) |
| `chat_key_days` | 7 | Nieuwe briefsleutel na (`1`, `7`, `30`) |
| `chat_sync_what` (2.9.5) | `note, receipts, secret, burn, keep, keys, groups` | Dezelfde instellingen op alle apparaten: Gedeeld uit de messenger (`note` = Melding bij nieuwe berichten, `receipts` = Anderen tonen wat ik heb gelezen, `secret` = Nieuwe berichten afdekken (topgeheim), `burn` = Nieuwe berichten vernietigen zichzelf na het lezen, `keep` = Berichten op dit apparaat verwijderen na, `keys` = Nieuwe briefsleutel na, `groups` = Groepen vanaf elk apparaat wijzigen) |
| `chat_sync_more` (2.9.7) | `news_others, news_tests, net_ask, update_told, update_back` | Dezelfde instellingen op alle apparaten: Gedeeld uit de overige instellingen (`news_others` = `update_log_others`, `news_tests` = `update_log_tests`, `net_ask` = `net_public_ip`, `update_told` = `update_tell_after`, `update_back` = `update_back_updates`) |
| `ping_keep` (2.3.3) | on | Geschiedenis van de pings bewaren |
| `ping_keep_days` | 365 | Pings bewaren (dagen). 0 = voor altijd. Hoogstens de nieuwste 4.000 metingen worden bewaard. |
| `nb_way` (2.9.6) | `calm` | Wanneer moet de melding komen? `calm` = Gebundeld, zodra er niets nieuws meer bijkomt (aanbevolen), `every` = Gebundeld, met een vaste tussentijd, `daily` = Gebundeld, eén keer per dag, `each` = Meteen, elk apart (veel meldingen) |
| `nb_kinds` | `free, game` | Wat wordt gebundeld: `free` = Nieuwe gratis pakketten toegevoegd, `game` = Een spel heeft zijn doel bereikt, `other` = Al het andere (Steam-evenementen, prijzen, internetstoring …) |
| `nb_quiet_minutes` / `nb_max_minutes` | 5 / 60 | Niets nieuws sinds (minuten) / Maar hooguit wachten (minuten) |
| `nb_every_minutes` / `nb_hour` | 60 / 18 | Tussentijd (minuten) / Om hoe laat (0–23) |
| `nb_names` | 5 | Zoveel pakketten of spellen bij naam noemen (0 = alleen het aantal) |
| `nb_ver_way` (4.0.2) | `pace` | Nieuwe versies van dit programma: `pace` = De eerste meteen, de volgende samen (aanbevolen), `daily` = Gebundeld, eén keer per dag, `each` = Meteen, elk apart (veel meldingen) |
| `nb_ver_hours` / `nb_ver_hour` | 6 / 18 | Volgende melding op zijn vroegst na (uren) / Om hoe laat (0–23) |
| `push_enabled` (1.8.8) | uit | Berichten naar de telefoon sturen |
| `push_tell` | `game, finished, stopped, standby, free, notice, offline` | Wat er gemeld wordt: `game` = Een spel heeft zijn doel bereikt, `finished` = Alles klaar, `stopped` = Gestopt terwijl er nog werk is, `standby` = Wacht op nieuwe spellen, `free` = Nieuwe gratis pakketten toegevoegd, `notice` = Steam-evenementen (uitverkoop, stickers, data), `offline` = Alarm: de pc is niet meer bereikbaar, `started` = Er is iets gestart |
| `push_topic` | – | Privékanaal (houd het geheim, net als een wachtwoord) |
| `push_server` / `push_token` | `https://ntfy.sh` / – | ntfy-server / Toegangstoken (optioneel) |
| `push_offline_minutes` / `push_offline_running` | 30 / aan | Offline-alarm na (minuten) / Offline-alarm alleen als er iets loopt |
| `push_names` / `push_pc_name` | aan / uit | Namen van spellen noemen / Naam van deze pc noemen |
| `push_collect_minutes` | 5 | Voltooide spellen verzamelen (minuten, 0 = meteen melden) |
| `push_priority` | 3 | Belang (1 = zonder geluid, 5 = dringend) |
| `push_quiet` / `push_quiet_from` / `push_quiet_to` | uit / 22 / 8 | Stille uren: komen zonder geluid aan / Stil vanaf (uur) / Stil tot (uur) |
| `push_alarm_loud` | uit | Het offline-alarm mag dan toch klinken |
| `push_day_max` | 100 | Hoogstens zoveel berichten per dag |
| `push_click` | aan | Tikken op een bericht opent onze telefoonapp |
| `out_discord_on` / `out_telegram_on` / `out_home_on` / `out_web_on` | uit | Berichten naar Discord, Telegram en meer – Berichten hierheen sturen (2.6.0) |
| `out_discord_tell` / `out_telegram_tell` / `out_home_tell` / `out_web_tell` | `game, finished, stopped, standby, free, event, check, limit, net, morning, price, giveaway, release, news, power, paid, cards, wish, saves, level, steam, shots, room, diary, trophy, pile, download, gone, addon, players, cloud, mods, shops` | Wat er gemeld wordt: `game` = Een spel heeft zijn doel bereikt, `finished` = Alles klaar, `stopped` = Gestopt terwijl er nog werk is, `standby` = Wacht op nieuwe spellen, `free` = Nieuwe gratis pakketten toegevoegd, `event` = Steam-evenementen (uitverkoop, stickers, data), `check` = Struikeldraad: speeltijd bewaken, `limit` = Alle Steam-plekken zijn bezet, `net` = Internetstoring, `morning` = Goedemorgenrapport, `price` = Prijsalarm, `giveaway` = Gratis games bij andere winkels, `release` = Releasekalender, `news` = Nieuws over je games, `power` = Slaapstand pc, `started` = Er is iets gestart, `paid` = Betaalde prijzen (3.3.0), `cards` = Kaartenwacht (3.3.1), `wish` = Verlanglijst en aanbiedingsalarm (3.3.3), `saves` = Savegames automatisch back-uppen (3.3.4), `level` = Steam-level (3.3.5), `steam` = Steam-check (3.3.7), `shots` = Screenshots automatisch kopiëren (3.3.8), `room` = Ruimte maken op volle schijven (3.4.0), `diary` = Speeldagboek (3.4.1), `trophy` = Prijzenkast (3.4.3), `pile` = Stapel der schaamte (3.4.4), `download` = Steam-downloads (3.4.6), `gone` = Niet meer te koop (3.4.7), `addon` = DLC's van je games (3.4.9), `players` = Spelersaantallen (3.5.2), `cloud` = Savegames in de Steam Cloud (3.5.3), `mods` = Workshop-mods (3.5.9), `shops` = Games uit andere winkels (3.5.6) |
| `out_discord_names` / `out_telegram_names` / `out_home_names` / `out_web_names` | aan | Namen van spellen noemen |
| `out_discord_silent` / `out_telegram_silent` / `out_home_silent` / `out_web_silent` | uit | Altijd zonder geluid aankomen |
| `out_discord_url` / `out_discord_card` | – / aan | Discord: Webhook-URL (geheim houden) / Als gekleurde kaart in plaats van gewone tekst |
| `out_telegram_token` / `out_telegram_chat` / `out_telegram_topic` | – / – / 0 | Telegram: Token van je bot / Nummer van de chat of @kanaal / Onderwerp van een groep (nummer, 0 = geen) |
| `out_home_way` | `panel` | Home Assistant: Komt aan als: `panel` = Melding in Home Assistant, `notify` = Bericht naar een apparaat (notify), `event` = Gebeurtenis voor automatiseringen, `webhook` = Webhook (zonder token) |
| `out_home_url` / `out_home_token` / `out_home_service` / `out_home_hook` | – | Adres van Home Assistant / Langdurig toegangstoken / Dienst, bijvoorbeeld mobile_app_mijn_telefoon / ID van de webhook (geheim houden) |
| `out_web_url` / `out_web_token` | – | Eigen adres (webhook): Adres (https://…) / Toegangstoken (optioneel, gaat mee als Bearer) |
| `out_web_form` | `json` | Formaat: `json` = JSON met alle details, `slack` = Slack (ook Mattermost, Rocket.Chat), `text` = Gewone tekst |
| `out_home_alive` / `out_web_alive` | 0 | Levensteken elke (minuten, 0 = geen) |
| `out_quiet` / `out_quiet_from` / `out_quiet_to` | uit / 22 / 8 | Stille uren: komen zonder geluid aan / Stil vanaf (uur) / Stil tot (uur) |
| `out_collect_minutes` / `out_pc_name` / `out_day_max` | 5 / uit / 200 | Voltooide spellen verzamelen (minuten, 0 = meteen melden) / Naam van deze pc noemen / Hoogstens zoveel berichten per dag |
| `phone_login` (2.0.3) | aan | Bij Steam aanmelden met de telefoon: Aanmelden met de telefoon toestaan |
| `phone_login_keep` | aan | Deze aanmelding versleuteld bewaren en zelf vernieuwen |
| `phone_login_notify` | aan | De telefoon laten weten wanneer aanmelden nodig is |
| `phone_login_screen` | aan | De QR-code op het scherm van de pc tonen |
| `phone_login_warn` | aan | Vroeg waarschuwen als de aanmelding zichzelf niet meer kan vernieuwen |
| `phone_login_minutes` | 5 | Op de bevestiging wachten (minuten) (1–30) |
| `phone_login_name` | – | Naam die Steam voor deze pc toont (leeg = automatisch) |
| `morning_enabled` (1.9.6) | aan | Goedemorgenrapport: Rapport versturen |
| `morning_hour` / `morning_minute` | 8 / 0 | Uur (0–23) / Minuut (0–59) |
| `morning_days` | [0,1,2,3,4,5,6] | Op deze dagen |
| `morning_late_hours` | 6 | Pc was uit: nog tot zoveel uur later versturen (0 = alleen op tijd) |
| `morning_parts` | `hours, games, free, ach, errors, now, total, joke` | Wat erin staat: `hours` = Gespeelde uren, `games` = Games met de meeste uren, `free` = Nieuwe gratis games, `ach` = Nieuwe prestaties, `errors` = Fouten, `now` = Wat er nu draait, `total` = Totale speeltijd, `joke` = Een uitsmijter |
| `morning_top` | 3 | Maximaal aantal namen per regel |
| `morning_skip_empty` | uit | Niets versturen als er niets is gebeurd |
| `morning_phone` / `morning_desktop` | aan / uit | Bericht op de telefoon / Bericht op deze pc |
| `morning_push_names` | uit | Ook namen van games via de vreemde pushserver (ntfy) sturen |

## AI-assistenten (MCP)
| Sleutel | Standaard | Betekenis |
|---|---|---|
| `ai_enabled` | uit | AI-assistenten aan/uit |
| `ai_control` | uit | besturen toestaan (uit = alleen lezen) |
| `ai_port` | 8766 | poort (alleen 127.0.0.1) |
| `ai_key` | – | sleutel van de koppeling |
| `ai_blocked_tools` | `[]` | Wat een AI mag gebruiken: Haal een vinkje weg en geen enkele AI-app ziet het nog. Alles aan = aanbevolen. |
| `ai_max_page` | 200 | Hoogstens items per antwoord (10–1000) |
| `ai_lock_tries` | 10 | Foute sleutels tot vergrendeling (3–100) |
| `ai_lock_seconds` | 60 | Vergrendeltijd in seconden (10–3600) |
| `ai_plugin_link` | uit | Claude-extensie/-plugin vindt adres en sleutel zelf (een bestand alleen voor jouw gebruikersaccount) |

## Browserextensie (2.7.8)

Toont op de Steam-pagina's in je browser hoe ver een game hier is: uren, doel, prestaties, actief of niet. Eén klik start of stopt hem.

| Sleutel | Standaard | Betekenis |
|---|---|---|
| `browser_enabled` | uit | De browserextensie toelaten |
| `browser_control` | aan | De extensie mag games starten en stoppen. Uit: hij kijkt alleen. Prestaties ontgrendelen kan hij nooit, en uitgesloten games blijven uitgesloten. |
| `browser_port` | 8767 | poort (alleen 127.0.0.1) |
| `browser_key` | – | sleutel van de koppeling |
| `browser_lock_tries` | 10 | Foute sleutels tot vergrendeling (3–100) |
| `browser_lock_seconds` | 60 | Vergrendeltijd in seconden (10–3600) |

## Opdrachtregel en servermodus (1.5.5)
| Sleutel | Standaard | Betekenis |
|---|---|---|
| `cli_enabled` | aan | Dit venster antwoordt op de opdrachtregel (aanbevolen) |
| `cli_achievements` | aan | Opdrachten mogen het ontgrendelen van prestaties starten (telkens alleen met --yes) |
| `server_start` | `playtime` | De servermodus start `playtime` / `achievements` / `both` / `resume` / `none` |
| `server_wait_minutes` | 10 | Minuten wachten op Steam en de login bij de start (0 = eindeloos) |
| `server_check_seconds` | 60 | Seconden tussen twee controles of Steam er nog is (0 = nooit) |
| `server_status_minutes` | 30 | Minuten tussen twee statusregels in het logboek (0 = nooit) |
| `server_exit_when_done` | uit | Servermodus beëindigen als er niets meer te doen is |
| `server_remote` | aan | De servermodus bedient ook de telefoonbediening (als die aan staat) |
| `server_ai` | aan | De servermodus bedient ook AI-assistenten (als die aan staan) |

## Caches
**Alles onder Instellingen → “Cache & Steam-catalogus”:** de opties voor inventaris, verloop, marktprijzen, gamebundels, ProtonDB, speelduur, prestatiepercentages, familie, ranglijsten, pings en afbeeldingen stonden verspreid over andere pagina's en vensters. Ze staan nu hier, gesorteerd op onderwerp; al je waarden blijven zoals ze waren. (2.4.3)

| Sleutel | Standaard | Betekenis |
|---|---|---|
| `cache_storage` | `file` | `file` = `steam_cache.db`, `memory` = alleen geheugen, na elke start opnieuw opgebouwd (1.3.1) |
| `catalog_memory` | `auto` | hoeveel van de Steam-catalogus in het RAM staat: `full` = alles, `part` = alleen het actieve deel, `auto` = afhankelijk van het RAM (2.0.2) |
| `catalog_memory_auto_gb` | `24` | `auto`: alles in het RAM vanaf dit aantal GB (2–1024) |
| `catalog_memory_entries` | `5000` | `part`: apps waarvan alle gegevens in het RAM blijven (500–400000) |
| `cache_refresh` | `{}` | vernieuwingsregel per cache: `auto`, `never` of elke N `minutes`/`hours`/`days` zodra compleet; ondergrens 60 min (catalogus, profielcontrole, Free Packages) of 15 min (1.3.1) |
| `catalog_prices` | `false` | de huidige en historisch laagste prijs van elke betaalde app in de catalogus bewaren, hoogstens één keer per dag (1.3.1) |
| `profile_scan_scope` | `catalog` | welke games de Steam-profielcontrole dekt: `library` = alleen je bibliotheek, `catalog` = eerst je bibliotheek, dan de rest van de Steam-catalogus (aanbevolen); de antwoorden blijven minstens 7 dagen vers, wat `cache_refresh` ook zegt (1.4.6) |
| `profile_page_delay` | `2.0` | seconden tussen twee winkelpagina's van de Steam-profielcontrole, 1–60 (1.4.6) |

## Idle-schema's
| Sleutel | Standaard | Betekenis |
|---|---|---|
| `schedule_enabled` | `false` | schema's aan/uit (1.3.8) |
| `schedule_rules` | `[]` | tot 50 regels: `name`, `enabled`, `action` (`allow`/`block`), `days` (0 = maandag), `start`/`end` (`HH:MM`, einde vóór begin = over middernacht, gelijk = hele dag), `modes` (`playtime`, `achievements`, `cards`, `free`), `date_from`/`date_until` (`JJJJ-MM-DD[ HH:MM]`), `max_parallel` (0 = ongewijzigd) |
| `schedule_modes` | `{}` | per functie: `outside` (`pause`, `stop`, `ignore`) en `auto_start` |
| `schedule_log` | `true` | elke wissel in het logboek schrijven |
| `schedule_apply_parallel` | `true` | regels mogen het aantal spellen tegelijk verlagen |

## Logboek
| Sleutel | Standaard | Betekenis |
|---|---|---|
| `debug_log_level` | `important` | `off` / `important` / `all` |
| `log_rotate_mb` | 10 | log splitsen bij deze grootte, 0 = nooit |
| `log_keep_files` | 3 | oude delen bewaren, 0 = alle |

## Statistieken- & prestatie-editor (1.3.7)
| Sleutel | Standaard | Betekenis |
|---|---|---|
| `stats_editor_enabled` | `true` | statistieken-editor aanbieden (rechtsklik → *Statistieken bewerken*) |
| `stats_confirm` | `always` | vragen voor opslaan: `always` / `warnings` / `never` |
| `stats_respect_limits` | `true` | min./max. van de game respecteren |
| `stats_respect_increment_only` | `true` | „mag alleen stijgen” respecteren (`false` = alleen waarschuwen) |
| `stats_respect_max_change` | `true` | waarschuwen bij grotere sprongen dan de game per opslag toestaat |
| `stats_edit_protected` | `false` | beschermde statistieken toch wijzigen |
| `stats_show_protected` / `stats_show_avgrate` | `true` / `true` | beschermde statistieken / gemiddelden tonen |
| `stats_warn_percent` / `stats_warn_absolute` | 1000 / 1000000 | waarschuwen vanaf een wijziging van zoveel procent / dit bedrag, 0 = nooit |
| `stats_backup` / `stats_backup_keep` | `true` / 20 | back-up voor opslaan / back-ups per game bewaard, 0 = alle |
| `stats_reset_enabled` / `stats_reset_achievements_too` | `false` / `false` | *Alles resetten* tonen / ook prestaties resetten |
| `stats_save_wait_seconds` | 5 | seconden wachten tot Steam heeft opgeslagen |
| `stats_float_decimals` | 2 | getoonde decimalen |
| `achv_confirm` / `achv_fetch_percent` | `true` / `true` | vragen voor ontgrendelen/vergrendelen / globale percentages laden |
| `achv_default_filter` | `all` | filter bij openen: `all` / `unlocked` / `locked` / `reachable` / `closed` |
| `achv_allow_protected` | `false` | beschermde prestaties toch wijzigen |
| `achv_allow_closed` | `false` | Ook achievements van ontbrekende DLC's en gearchiveerde proberen (2.5.9) |
