# Referința setărilor

Toate setările sunt păstrate în `config.json` din folderul de date. Numele scris ca `code` este cheia din fișier.

Pe un ecran lat, pagina Setări își arată grupurile pe până la trei coloane: Python de la aproximativ 2100 px lățimea ferestrei (două de la 1300 px). Ferestrele mai înguste păstrează o coloană.

## General
| Cheie | Implicit | Înțeles |
|---|---|---|
| `api_key` | gol | Cheie Steam Web API (opțional, 32 de caractere) |
| `steam_id` | auto | SteamID64-ul tău de 17 cifre |
| `language` | auto | limba programului: gol = limba sistemului (altfel engleza) sau una dintre `en` `de` `fr` `es` `it` `pt-BR` `nl` `pl` `ru` `uk` `tr` `ja` `zh-CN` `zh-TW` `ko` `ar` `hi` `id` `vi` `th` `bn` `ur` `es-419` `pt-PT` `ms` `cs` `hu` `ro` `sv` `el` `bg` `da` `fi` `nb` `hr` `sk` `lt` `sl` `lv` `et` `ga`; se aplică după o repornire (1.4.0) |
| `language_autofetch` | pornit | Adu automat limbile lipsă. Limba aleasă, una rămasă în urmă după o actualizare și limba unui telefon care o cere. Fără asta, doar când spui tu. (3.6.0) |
| `setup_show` | `first` | Arată asistentul de configurare: `first` (Doar prima dată), `always` (La fiecare pornire), `never` (Niciodată). Trece pas cu pas prin cele mai importante setări. După o pornire odată cu computerul sau după o actualizare nu se deschide niciodată singur. (2.9.1) |
| `steam_path` | auto | Folderul Steam |
| `steam_library` | `steamclient` | `steamclient` = propriul `steamclient64.dll` al lui Steam (recomandat); `game` = depanare: `steam_api64.dll` al unui joc, altfel cel al lui Steam. Vechiul `auto` devine `steamclient` |
| `check_updates` | pornit | `update_mode` = `off`: Caută în continuare versiuni noi și doar spune-mi |
| `update_mode` | `load` | Actualizări automate: `off` = Oprit, `load` = Doar încarcă și spune-mi când actualizarea este gata (recomandat), `auto` = Instalează singur, jocurile pornite continuă (1.7.7) |
| `update_check_start` / `update_check_plan` | true / `every` | Caută actualizări când pornește programul / Cât timp rulează, caută actualizări: `every` = Din când în când (recomandat), `push` = Imediat ce apare o versiune (push) (1.7.7, 1.8.5) |
| `update_check_every` / `update_check_unit` | 6 / `hours` | Verifică la fiecare (1–999) / Unitate: `minutes` = minute, `hours` = ore, `days` = zile, `weeks` = săptămâni, `months` = luni (30 de zile) (1.7.7) |
| `update_push_rest_hours` / `update_push_spread_seconds` | 24 / 30 | Push: pentru siguranță, verifică totuși la fiecare (ore) / Push: după mesaj, așteaptă un timp aleatoriu de până la (secunde) (1.8.5) |
| `update_install_when` / `update_quiet_minutes` | `unused` / 5 | Moment potrivit: `unused` = Când nu am folosit de o vreme acest program (recomandat), `away` = Când nu este nimeni la PC (fără mouse, fără tastatură), `no_games` = Când nu rulează aici niciun joc, `start` = Doar imediat după pornirea programului, `now` = Imediat ce este încărcată / Așteaptă atât fără folosire (minute) (1.7.7) |
| `update_hours_on` / `update_hours_from` / `update_hours_to` | false / 2 / 7 | Instalează doar la anumite ore din zi / De la (ora, 0–23) / Până la (ora, 0–23) (1.7.7) |
| `update_countdown_seconds` / `update_later_hours` / `update_tell_after` | 30 / 4 / true | Anunță cu atât timp înainte (secunde, 0 = deloc) / „Mai târziu” înseamnă: întreabă din nou după (ore) / Spune-mi după aceea ce s-a instalat (1.7.7) |
| `qt_update_note` | `system` | Arată mesajele despre actualizări: `system` = Ca notificare Windows, `window` = În fereastra programului, `both` = Ambele. Dacă Windows ține notificarea pentru el (oprită, sesiune de concentrare), apare în fereastră. (2.3.5) |
| `qt_title_update` / `qt_title_log` | true / true | Buton de actualizare în bara de titlu / Buton pentru jurnalul modificărilor în bara de titlu (2.3.5) |
| `qt_title_click` | `now` | Un clic pe „Actualizează la v…”: `now` = Actualizează imediat, `window` = Arată întâi ce este nou (2.3.5) |
| `qt_update_card` | true | Card mic cât timp fereastra lipsește din cauza unei actualizări. Spune că rulează o actualizare. Nu apare dacă fereastra era ascunsă sau minimizată. (2.3.5) |
| `update_min_age_hours` / `update_min_gap_hours` | 0 / 0 | Instalează doar versiuni apărute de cel puțin (ore) / Lasă cel puțin atât timp între două actualizări automate (ore) (1.7.7) |
| `update_unfinished` | `previous` | Când cea mai nouă versiune încă se construiește: `previous` = Ia cea mai nouă versiune gata (recomandat), `wait` = Așteaptă cea mai nouă versiune, `early` = Ia-o imediat ce există fișierul pentru acest PC (1.7.1) |
| `update_pending_minutes` | 15 | Cât timp se construiește o versiune, verifică din nou la fiecare (minute) (1.7.1) |
| `update_log_language` / `update_log_others` / `update_log_tests` | "" / false / false | Limba jurnalului modificărilor ("" = La fel ca programul) / Jurnalul modificărilor: arată și aplicația de telefon / Jurnalul modificărilor: arată și rândurile despre teste noi (1.7.1) |
| `update_back_updates` | "stay" | Actualizări automate după revenirea la o versiune mai veche: `stay` = Oprite, dar spune-mi în continuare despre versiuni noi / `quiet` = Oprite, și nu căuta versiuni noi / `keep` = Lasă-le cum sunt (pot aduce programul imediat înapoi la versiunea nouă) (2.2.0) |
| `update_back_backup` / `update_back_keep` | true / 5 | Copiază setările și listele înainte de o revenire la o versiune mai veche / Păstrează atâtea dintre aceste copii, 1–50 (2.2.0) |
| `setup_live_update` / `setup_live_wait_minutes` | true / 10 | Un Setup pornit de tine poate actualiza programul în timp ce rulează: jocurile continuă, programul repornește singur. Oprit: Setup întreabă și închide întâi programul, ca înainte. Atunci jocurile se opresc. / Așteaptă Setup-ul cel mult atât (minute), 1–60 (1.7.3) |
| `autostart` | oprit | pornește odată cu PC-ul (câte o intrare de conectare pe ediție) |
| `autostart_resume` | pornit | după o repornire continuă modurile care rulau |
| `autostart_minimized` | pornit | pornește minimizat când pornește odată cu PC-ul |
| `autostart_delay` | 60 | secunde de așteptat după conectare înainte de a continua (0–900); îl așteaptă și pe Steam |
| `start_order` | `staged` | `staged` = întâi fereastra și prezentarea generală, restul pe rând, `together` = totul deodată (2.0.4) |
| `start_wait_seconds` | `3` | `staged`: secunde de așteptat după ce prezentarea generală este gata (0–120) |
| `start_pause_seconds` | `2` | `staged`: secunde între două părți (0–60) |
| `start_limit_seconds` | `90` | `staged`: mergi mai departe fără prezentarea generală după atâtea secunde (10–600) |
| `start_pages` | `quiet` | Paginile din spatele prezentării generale: `quiet` = Construiește-le într-un moment liniștit după pornire (recomandat) · `needed` = Doar când le deschid (economisește memorie) · `together` = Toate înainte să apară fereastra (2.5.6) |
| `start_pages_seconds` | `1` | `quiet`: Mouse-ul trebuie să stea atât înainte de pagina următoare (secunde) (0–30) (2.5.6) |
| `close_action` | întreabă | ce face X-ul ferestrei: `ask`, `tray` (rulează în continuare lângă ceas) sau `quit` |
| `minimize_to_tray` | oprit | și butonul de minimizare ascunde fereastra lângă ceas |
| `tray_always` | pornit | Arată mereu pictograma de lângă ceas cât timp rulează programul (1.8.7) |
| `tray_keep_shown` | pornit | Ține pictograma pornită în setările barei de activități (2.7.0) |
| `remember_window` | pornit | redeschide pe același monitor, în același loc și la aceeași mărime, maximizat/ecran complet ca data trecută |
| `stop_all_buttons` | `both` | Butoane în fereastră (1.9.7): `both` = Ambele (recomandat) / `stop` = Doar „Oprește totul” / `quit` = Doar „Oprește totul și ieși” / `none` = Niciunul (rămân în meniul de lângă ceas) |
| `stop_all_hold` | `manual` | Pornirile automate după aceea: `manual` = Se odihnesc până pornesc eu ceva (recomandat) / `minutes` = Se odihnesc un timp stabilit / `none` = Permise imediat (un program orar poate porni din nou) |
| `stop_all_hold_minutes` | 60 | Minute de odihnă |
| `stop_all_parts` | `playtime, achievements, free, cards, tools, events, pictures, scans` | Ce oprește „Oprește totul”: `playtime` = Timp de joc / `achievements` = Realizări / `free` = Free Packages / `cards` = Cartonașe de schimb / `tools` = Piață, chei și curățarea licențelor / `events` = Ajutor pentru evenimente / `pictures` = Încărcarea imaginilor din magazin / `scans` = Căutări (catalog, lista gratuită, prețuri, lista de dorințe) |
| `stop_all_ask` | `never` | Întreabă înainte de oprire: `never` = Niciodată, un clic este destul (recomandat) / `running` = Doar cât timp rulează ceva / `always` = Mereu |
| `stop_quit_ask` | `never` | Întreabă înainte de oprire și ieșire: `never` = Niciodată, un clic este destul (recomandat) / `running` = Doar cât timp rulează ceva / `always` = Mereu |
| `stop_quit_wait_seconds` | 15 | Secunde pentru încheierea curată a jocurilor la ieșire |
| `stop_quit_resume` | pornit | Următoarea pornire automată continuă ce rula |
| `stop_quit_server` | pornit | Încheie și un mod server care rulează în fundal |
| `ui_window` | `qt` | Python (1.5.8 până la 2.2.7): ce fereastră se deschidea. Fără efect din 2.2.8, există doar fereastra Qt |
| `qt_design`, `qt_theme`, `qt_accent`, `qt_glow*` | `fluent`, `auto`, `#66c0f4`, `window` | Python (1.5.8): aspect, culori proprii și lumina care aleargă de jur împrejur (loc, stil, culori, viteză, lățime …) |
| `rgb_sync` (2.0.9) | oprit | Python: Sincronizează iluminarea PC-ului cu aplicația. Experimental: încă netestat cu dispozitive RGB reale. Fie că merge la tine sau nu, te rog spune-ne într-un issue pe GitHub. |
| `rgb_source` | `auto` | Conexiune: `auto` = Automate: OpenRGB, altfel Windows, `openrgb` = Doar OpenRGB, `windows` = Doar iluminarea dinamică Windows |
| `rgb_host` / `rgb_port` | `127.0.0.1` / 6742 | Adresa serverului OpenRGB / Portul serverului OpenRGB |
| `rgb_effect` | `app` | Efect: `app` = Ca în fereastră, `loop`, `comet`, `pulse`, `static` |
| `rgb_colors` | `app` | Culori: `app` = Ca în fereastră, `design`, `accent`, `rainbow` |
| `rgb_spread` | `device` | Cum se împarte lumina: `device` = Fiecare dispozitiv arată o tură completă, `chain` = O lumină trece prin toate dispozitivele, `same` = Toate lămpile în aceeași culoare |
| `rgb_when` | `always` | Când luminează PC-ul: `always` = Mereu, `window` = Doar cât timp această fereastră este în față, `games` = Doar cât timp rulează jocuri |
| `rgb_brightness` | 100 | Luminozitate (procente), 5–100 |
| `rgb_seconds` / `rgb_fps` | 0 / 30 | Secunde pe tură (0 = ca în fereastră) / Imagini pe secundă (30 recomandat) |
| `rgb_reverse` / `rgb_restore` | oprit / pornit | Rulează în sens invers / Pune la loc iluminarea veche după aceea |
| `rgb_skip` | [] | Dispozitive care participă: ✗ |
| `qt_smooth_scroll`, `qt_scroll_*`, `qt_row_height`, `qt_font_scale` | true, `row`, 30, 100 | Python (1.5.8): derulare fină, oprire pe rânduri întregi, rânduri pe treaptă a rotiței, înălțimea rândului, mărimea textului |
| `qt_font` | `""` | Fonturi – Fontul textului (3.6.1) |
| `qt_font_title` | `""` | Fonturi – Fontul titlurilor (3.6.1) |
| `qt_font_list` | `""` | Fonturi – Fontul listelor (3.6.1) |
| `qt_font_mono` | `""` | Fonturi – Fontul pentru cod și cifre în mișcare (3.6.1) |
| `font_folders` | `[]` | Fonturi – Foldere proprii (3.6.1) |
| `font_web` | pornit | Fonturi – Arată fonturile gratuite care pot fi încărcate (3.6.1) |
| `font_shuffle` | `false` | Fonturi – Schimbă fontul la întâmplare (3.6.6) |
| `font_shuffle_every` | `1` | Fonturi – Schimbă la fiecare (3.6.6) |
| `font_shuffle_unit` | `"days"` | Fonturi – Unitate (3.6.6) |
| `font_shuffle_from` | `"program"` | Fonturi – Din ce fonturi (3.6.6) |
| `font_shuffle_parts` | `"one"` | Fonturi – Ce se schimbă (3.6.6) |
| `font_shuffle_kinds` | `sans, serif, display, hand, mono, other` | Fonturi – Ce feluri (3.6.6) |
| `font_shuffle_start` | `false` | Fonturi – Și la fiecare pornire a programului (3.6.6) |
| `font_shuffle_fair` | `true` | Fonturi – Niciunul de două ori până nu le vine rândul tuturor (3.6.6) |
| `font_shuffle_tell` | `true` | Fonturi – Spune pe scurt ce font este acum (3.6.6) |
| `font_favourites` | `[]` | Fonturi – Favorite (3.6.6) |
| `font_sample` | `""` | Fonturi – Textul tău de probă (3.6.6) |
| `font_sample_size` | `22` | Fonturi – Textul tău de probă (px) (3.6.6) |
| `font_sample_list` | `false` | Fonturi – Și în listă (3.6.6) |
| `qt_list_zoom`, `qt_ui_zoom`, `qt_nav_open` | 115, 100, true | Python (1.7.9): mărirea listelor și a întregii ferestre în procente, meniu cu numele ei |
| `qt_zoom_snap` | `true` | Treptele de zoom se fixează la rânduri întregi (recomandat) (3.0.5) |
| `qt_zoom_rows` | `1` | Rânduri în plus sau în minus pe treaptă de zoom (1 recomandat), 1–5 (3.0.5) |
| `review_top` | 8 | Retrospectiva anului: Jocuri pe lista de serviciu (3–12) (Python, 1.9.8) |
| `review_ach_runs` | pornit | Retrospectiva anului: Numără și rulările care doar deblochează realizări (Python, 1.9.8) |
| `review_names` | pornit | Retrospectiva anului: Arată numele jocurilor (și în imaginile salvate) (Python, 1.9.8) |
| `review_humor` | pornit | Retrospectiva anului: Scrisoare de recomandare cu tâlc (Python, 1.9.8) |
| `review_animate` | pornit | Retrospectiva anului: Paginile și ștampila se mișcă (Python, 1.9.8) |
| `review_remind` | pornit | Retrospectiva anului: Atrage atenția asupra ei în preajma Anului Nou (Python, 1.9.8) |
| `review_steam` | pornit | Retrospectiva anului: Pagină cu cifrele din Steam Replay. Întreabă Steam de Replay-ul tău când deschizi retrospectiva anului. Nu se salvează nimic din el. (2.6.8) |
| `review_steam_compare` | pornit | Retrospectiva anului: Arată alături și cifrele proprii ale aplicației (2.6.8) |
| `review_steam_months` | pornit | Retrospectiva anului: Ore pe lună, numărate de Steam (2.6.8) |
| `review_steam_top` | 5 | Retrospectiva anului: Cele mai jucate jocuri, numărate de Steam (0–10) (2.6.8) |
| `review_steam_open` | `browser` | Retrospectiva anului: Deschide pagina proprie a Steam: `browser` = în browser, `steam` = în Steam (2.6.8) |
| `qt_scroll_style` / `qt_row_cache` | `direct` / pornit | Python: Senzația alunecării: `direct` = Pornește imediat, se termină blând (recomandat), `soft` = Pornește și se termină blând / Ține pregătite rândurile desenate (derulare mai lină, recomandat) (1.7.2) |
| `row_numbers` | pornit | Python: Numerotează rândurile listelor de jocuri (doar ca reper la derulare, nu sortează nimic) (1.7.6) |
| `test_appid` | 480 | jocul pentru butonul de test |
| `account_confirm` / `account_show_login` / `account_allow_unsaved` | pornit / oprit / oprit | Întreabă înainte de schimbare / Arată numele de autentificare / Permite și conturi fără autentificare memorată (Steam cere atunci parola) |
| `account_after` | `none` (`same`, `last`) | Conturi Steam – După schimbare: `none` = Nu porni nimic, `same` = Continuă ce rula înainte, `last` = Pornește ce a rulat ultima dată pe contul acela |
| `account_parts` | `lists, free, targets, library` | Separat pentru fiecare cont: `lists` = Jocuri încheiate, `free` = Istoricul Free Packages, `targets` = Setări pentru timp de joc și realizări, `library` = Excluderi și filtre de bibliotecă |
| `account_start_steam` / `account_silent` / `account_go_online` | pornit / pornit / pornit | Pornește apoi Steam din nou / Pornește Steam minimizat / Dezactivează modul offline al Steam pentru cont |
| `account_force_close` / `account_shutdown_seconds` / `account_login_seconds` / `account_backup_keep` | oprit / 60 / 120 / 10 | Închide Steam forțat dacă nu se închide singur (salvările din cloud pot fi incomplete) / Secunde de așteptat până se închide Steam / Secunde de așteptat până la autentificare / Copii de siguranță păstrate (0 = toate) |
| `shots_show` | `all` | Capturi de ecran: `all` = Toate imaginile, `local` = Doar cele neîncărcate, `uploaded` = Doar cele încărcate, `unlisted` = Doar cele care lipsesc din lista Steam |
| `shots_sort` | `newest` | Capturi de ecran – Ordine: `newest` = Întâi cele mai noi, `oldest` = Întâi cele mai vechi, `largest` = Întâi cele mai mari, `smallest` = Întâi cele mai mici |
| `shots_double` / `workshop_double` | `open` / `web` | Dublu clic: `open` = Rămase, `folder` = Deschide folderul, `steam` = Managerul Steam de capturi de ecran / `web` = Pagina din Atelier, `steam` = Deschide în Steam, `folder` = Deschide folderul |
| `shots_thumb_size` / `shots_autoscan` / `shots_all_accounts` | `160` / pornit / oprit | Lățimea previzualizării în pixeli / Citește la deschiderea paginii / Arată toate conturile Steam de pe acest PC |
| `shots_export_kind` / `shots_export_readable` / `shots_export_folders` | `zip` / pornit / pornit | Exportă: `zip` = Un fișier ZIP, `folder` = Un folder / Denumește fișierele după joc și dată / Un folder pentru fiecare joc |
| `shots_add_date` / `shots_add_quality` / `shots_add_max_side` | `file` / `90` / `0` | Adăugarea imaginilor: `file` = Folosește data fișierului, `now` = Folosește data de azi / Calitate JPG în procente / Latura cea mai lungă în pixeli (0 = cât permite Steam) |
| `shots_backup_dir` / `shots_backup_keep` | "" / `20` | Folderul copiilor de siguranță / Copii de siguranță păstrate (0 = toate) |
| `workshop_show` / `workshop_titles` | `all` / pornit | Atelier: `all` = Toate elementele, `outdated` = Doar cu actualizare în așteptare, `problems` = Doar cu probleme, `orphan` = Doar jocuri care nu sunt instalate / Întreabă Steam de nume și cele mai noi versiuni |
| `event_mode` | `remind` (`off`, `auto`) | Evenimente Steam – Ce are voie să facă aplicația: `off` = Nimic, `remind` = Doar amintește-mi (nu schimbă nimic pe Steam), `auto` = Parcurge singură lista și ia obiectele gratuite |
| `event_queue_type` | `new` (`soon`, `releases`) | Evenimente Steam – Ce listă: `new` = Noi pentru tine, `soon` = În curând, `releases` = Toate lansările noi |
| `event_queue` / `event_queue_always` / `event_sticker` / `event_desktop` / `event_phone` | pornit / oprit / pornit / pornit / pornit | Evenimente Steam – Parcurge lista de descoperiri când reducerea dă ceva pentru asta / Și fără reducere (nu dă nimic) / Ia abțibildul gratuit al zilei, dacă reducerea are unul / Mesaj pe acest PC / Mesaj pe telefon |
| `event_check_hours` / `event_start_hour` / `event_queues_max` / `event_item_seconds` / `event_days_before` / `event_last_days` | 6 / 0 / 3 / 5 / 1 / 2 | Evenimente Steam – Ore între două verificări [1–48] / Nu înainte de această oră a zilei (0–23) [0–23] / Cel mult atâtea liste pe zi [1–10] / Pauză pe joc în secunde [1–60] / Anunță cu atâtea zile înainte (0 = doar la început) [0–14] / Avertizează cu atâtea zile înainte de sfârșit (0 = niciodată) [0–14] |
| `event_notify` | `sale, open, ending, awards, nextfest` | Evenimente Steam – Anunță-mă despre: `sale` = Începutul unei reduceri mari, `open` = Obiecte încă de luat azi, `ending` = Sfârșitul unei reduceri cu obiecte neluate, `awards` = Premiile Steam, `nextfest` = Next Fest cu demo-uri gratuite, `fest` = Festivaluri tematice |
| `gw_on` / `gw_on_time` / `gw_upcoming` / `gw_desktop` / `gw_phone` | pornit / pornit / pornit / pornit / pornit | Jocuri gratuite în alte magazine – Caută jocuri gratuite în alte magazine / Verifică din nou la scurt timp după ce începe un joc anunțat / Arată și jocurile anunțate / Mesaj pe acest PC / Mesaj pe telefon |
| `gw_stores` | `epic, gog, prime` | Jocuri gratuite în alte magazine – Magazine: `epic` = Epic Games, `gog` = GOG, `prime` = Prime Gaming |
| `gw_tell` | `new` | Jocuri gratuite în alte magazine – Anunță-mă despre: `new` = jocuri gratuite noi, `ending` = oferte care se termină curând, `next` = jocuri anunțate |
| `gw_hours` / `gw_end_hours` | 6 / 6 | Jocuri gratuite în alte magazine – Verifică la fiecare (ore) [1–168] / „Se termină curând” de la (ore înainte de sfârșit) [1–72] |
| `gw_prime_days` | 34 | Jocuri gratuite în alte magazine – Păstrează jocurile Prime în listă timp de (zile) [7–120]. Amazon spune doar ziua în care începe un joc, niciodată sfârșitul. După atâtea zile jocul iese din listă; poate fi totuși încă disponibil. |
| `gw_extras` / `gw_hide_done` | oprit / oprit | Jocuri gratuite în alte magazine – Arată și suplimentele gratuite (DLC) / Ascunde jocurile pe care le am deja |
| `gw_country` | – | Jocuri gratuite în alte magazine – Țara magazinului. Două litere, hotărăște moneda (DE = euro). |
| `cal_on` / `cal_on_time` / `cal_desktop` / `cal_phone` | pornit / pornit / pornit / pornit | Calendarul lansărilor – Urmărește datele de lansare din lista de dorințe / Verifică din nou la scurt timp după ora planificată a unei lansări / Mesaj pe acest PC / Mesaj pe telefon |
| `cal_tell` | `soon, out, moved, dated` | Calendarul lansărilor – Anunță-mă despre: `soon` = Lansarea este aproape, `out` = A apărut acum, `moved` = Data a fost mutată, `dated` = Data a fost anunțată |
| `cal_days_before` / `cal_days_first` / `cal_from_hour` | 1 / 0 / 9 | Calendarul lansărilor – Amintește-mi cu atâtea zile înainte [1–60] / Memento suplimentar, zile înainte (0 = niciunul) [0–180] / Mementouri nu mai devreme de (ora) [0–23] |
| `cal_extras` / `cal_early` / `cal_rough` / `cal_undated` | pornit / pornit / pornit / pornit | Calendarul lansărilor – Și DLC-uri, coloane sonore și software / Și lansările în acces timpuriu / Și jocuri doar cu lună, trimestru sau an / Și jocuri fără nicio dată |
| `cal_hours` / `cal_past_days` | 12 / 30 | Calendarul lansărilor – Verifică la fiecare (ore) [1–168] / Ține în listă jocurile apărute (zile) [0–365] |
| `cal_view` | `month` | Calendarul lansărilor – Calendarul se deschide ca: `month` = Lună, `list` = Listă |
| `cal_week` | `auto` | Calendarul lansărilor – Săptămâna începe: `auto` = Ca în sistemul tău, `monday` = Luni, `sunday` = Duminică |
| `gn_on` | pornit | Știri despre jocurile tale – Adună știrile jocurilor mele (3.2.4) |
| `gn_games` | `all` | Știri despre jocurile tale – Verifică la: `all` = toate jocurile din bibliotecă / `played` = jocurile pe care le-am jucat / `recent` = jocurile din ultimele două săptămâni (3.2.4) |
| `gn_notify` | `star` | Știri despre jocurile tale – Anunță-mă de știri despre: `off` = niciun joc / `star` = jocurile cu stea / `recent` = jocurile din ultimele două săptămâni și cele cu stea / `played` = toate jocurile pe care le-am jucat / `all` = toate jocurile (3.2.4) |
| `gn_tell` | `patch, news` | Știri despre jocurile tale – Anunță-mă despre: `patch` = Note de actualizare / `news` = Știri / `press` = Presă (3.2.4) |
| `gn_hours_recent` | 6 | Știri despre jocurile tale – Jocuri cu stea și din ultimele două săptămâni: la fiecare (ore) [1–168] (3.2.4) |
| `gn_hours_played` | 24 | Știri despre jocurile tale – Alte jocuri pe care le-am jucat: la fiecare (ore) [1–720] (3.2.4) |
| `gn_hours_rest` | 168 | Știri despre jocurile tale – Tot restul: la fiecare (ore) [6–2160] (3.2.4) |
| `gn_most_hour` | 240 | Știri despre jocurile tale – Cel mult atâtea interogări către Steam pe oră [10–1200] (3.2.4) |
| `gn_pause` | 2 | Știri despre jocurile tale – Pauză între două întrebări (secunde) [1–60] (3.2.4) |
| `gn_each` | 5 | Știri despre jocurile tale – Cele mai noi postări pe joc [1–20] (3.2.4) |
| `gn_keep_days` | 90 | Știri despre jocurile tale – Postările ies din listă după (zile) [7–730] (3.2.4) |
| `gn_bundle` | 60 | Știri despre jocurile tale – Adună știrile într-un singur mesaj (minute, 0 = imediat) [0–1440] (3.2.4) |
| `gn_press` | oprit | Știri despre jocurile tale – Și articole din presă (3.2.4) |
| `gn_guess` | pornit | Știri despre jocurile tale – Titluri ca „Update 1.2” contează ca note de actualizare, și fără marcajul Steam (3.2.4) |
| `gn_translate` | pornit | Știri despre jocurile tale – Arată textul tradus acolo unde există (3.2.4) |
| `gn_open_reads` | pornit | Știri despre jocurile tale – Deschiderea unei postări o marchează ca citită (3.2.4) |
| `gn_unread` | oprit | Știri despre jocurile tale – Începe doar cu postările necitite (3.2.4) |
| `gn_view` | `all` | Știri despre jocurile tale – Arată întâi: `all` = Tot / `patch` = Note de actualizare / `news` = Știri / `press` = Presă (3.2.4) |
| `gn_desktop` | pornit | Știri despre jocurile tale – Mesaj pe acest PC (3.2.4) |
| `gn_phone` | pornit | Știri despre jocurile tale – Mesaj pe telefon (3.2.4) |
| `tripwire` / `tripwire_stall` / `tripwire_diff` | pornit / pornit / pornit | Fir de alarmă – Supraveghează timpul de joc (recomandat) / Spune-mi când Steam nu adaugă timp de joc / Spune-mi când aplicația și Steam arată ore diferite |
| `tripwire_minutes` | 120 | Fir de alarmă – Minute fără timp de joc nou înainte de alarmă (30–1440, recomandat 120) |
| `tripwire_diff_hours` | 3 | Fir de alarmă – Diferență permisă în ore (0,5–100, recomandat 3) |
| `tripwire_check_minutes` | 10 | Fir de alarmă – Întreabă Steam la fiecare … minute (5–120, recomandat 10) |
| `tripwire_confirm` | 3 | Fir de alarmă – Verificări la rând înainte de alarmă (1–20, recomandat 3) |
| `tripwire_repeat_hours` | 24 | Fir de alarmă – Amintește-mi de aceeași problemă după … ore (0 = niciodată, recomandat 24) |
| `tripwire_learn` / `tripwire_recovered` / `tripwire_desktop` / `tripwire_phone` | pornit / pornit / pornit / pornit | Fir de alarmă – Învață cât de târziu raportează Steam de obicei și așteaptă mai mult dacă trebuie (recomandat) / Spune-mi și când este din nou în regulă / Mesaj pe acest PC / Mesaj pe telefon |
| `tripwire_restart` | pornit | Fir de alarmă – Încheie și repornește un joc pe care Steam nu îl mai numără (2.8.6) |
| `tripwire_catch_up` | pornit | Fir de alarmă – Recuperează timpul care lipsește la Steam (2.8.6) |
| `tripwire_tries` | 2 | Fir de alarmă – Încercări pe joc înainte ca aplicația să renunțe (2.8.6) |
| `tripwire_done_minutes` | 30 | Fir de alarmă – Jocuri încheiate: abatere permisă în minute (2.8.6) |
| `tripwire_ignore` | gol | Fir de alarmă – Nu verifica niciodată aceste jocuri (AppID-uri separate prin virgulă) |
| `dice_state` | `any` | Ce joc astăzi? – Ce jocuri (2.8.0): `any` = toate, `new` = niciodată jucate cu adevărat, `started` = pornit, `forgotten` = uitate |
| `dice_players` | `any` | Ce joc astăzi? – Cine joacă: `any` = nu contează, `solo` = singur, `coop` = împreună (co-op), `couch` = pe aceeași canapea, `multi` = multiplayer |
| `dice_installed` / `dice_genres` | `any` / `[]` | Ce joc astăzi? – Instalate: `any`, `yes`, `no` / Gen |
| `dice_time` / `dice_time_from` / `dice_reviews` | 0 / 0 / 0 | Ce joc astăzi? – Terminat în cel mult … ore [0–500] / Terminat în cel puțin … ore [0–500] / Cel puțin … % recenzii pozitive [0–100]; 0 = nu contează |
| `dice_count` | 1 | Ce joc astăzi? – Jocuri pe aruncare [1–6] |
| `dice_weight` | `equal` | Ce joc astăzi? – Ies mai des: `equal` = toate la fel, `new` = puțin jucate, `reviews` = cu recenzii bune, `short` = terminate repede, `forgotten` = de mult neatinse |
| `dice_new_hours` / `dice_rest_days` / `dice_repeat` | 1 / 180 / 20 | Ce joc astăzi? – „Niciodată jucat cu adevărat” până la … ore [0–100] / „Uitat” după … zile fără joc [1–3650] / Nu repeta ultimele … sugestii [0–500] |
| `dice_real` / `dice_free` / `dice_family` | pornit / pornit / pornit | Ce joc astăzi? – Socotește doar jocul adevărat: scade timpul în care această aplicație a ținut jocul în idle / Și jocuri gratuite / Și jocuri din familia Steam |
| `dice_apps` / `dice_tools` / `dice_demos` / `dice_other` / `dice_unknown` / `dice_animate` | oprit / oprit / oprit / oprit / oprit / pornit | Ce joc astăzi? – Și programe / Și instrumente / Și demo-uri / Și coloane sonore și alte extra / Și jocuri ale căror detalii lipsesc / Lasă zarul să se rostogolească |
| `chase_pace` / `chase_pace_hours` | `nonstop` / 12 | Calculator de recuperare – Orele mele pe zi (3.0.8): `nonstop` = non-stop, `weeks` = ca în ultimele două săptămâni, `own` = valoare proprie [1–24] |
| `chase_lead` | 1 | Calculator de recuperare – Câte ore în față înseamnă depășit |
| `chase_still` / `chase_same` / `chase_nonstop` | pornit / pornit / pornit | Calculator de recuperare – Arată aceste cazuri: Dacă se oprește / Dacă o ține tot așa / Dacă îl rulează 24/7 |
| `chase_sort` | `hours` | Calculator de recuperare – Ordine: `hours` = întâi cele mai multe ore, `soon` = întâi cei depășiți cel mai repede |
| `chase_refresh_hours` | 12 | Calculator de recuperare – Recitește profilurile publice după … ore (0 = doar cu butonul) |
| `chase_game` / `chase_rivals` | 0 / `{}` | Calculator de recuperare – Găsește un joc (AppID) / Jucător |
| `dice_conds` / `dice_match` | `[]` / `all` | Ce joc astăzi? – Condiții proprii / Un joc se potrivește dacă îndeplinește: `all` = toate condițiile, `any` = cel puțin o condiție |
| `dice_never` / `dice_last` | `[]` / `[]` | Ce joc astăzi? – Nesugerate niciodată (AppID-uri) / Nu repeta ultimele … sugestii (AppID-uri) |
| `awake_on` | pornit | Repausul PC-ului – Ține PC-ul treaz cât timp rulează ceva (2.7.9) |
| `awake_parts` | `playtime, achievements, free, cards` | Repausul PC-ului – Ține treaz pentru: `playtime` = Timp de joc, `achievements` = Realizări, `free` = Free Packages, `cards` = Adunarea cartonașelor |
| `awake_display` / `awake_paused` / `awake_standby` / `awake_battery` | oprit / pornit / oprit / oprit | Repausul PC-ului – Ține și ecranul pornit / Și cât timp ceva doar așteaptă (joc propriu, program orar, internet, Steam) / Și cât timp doar așteaptă jocuri noi / Și pe baterie |
| `awake_battery_min` | 30 | Repausul PC-ului – Pe baterie doar până la (procente) [5–100] |
| `inv_on` | oprit | Invizibil pentru prieteni – Ascunde-mă de prieteni cât timp jocurile sunt în idle (3.2.9) |
| `inv_status` | `invisible` | Invizibil pentru prieteni – Starea în timpul idle-ului: `invisible` = Invizibil, chatul funcționează în continuare (recomandat) / `offline` = Offline, fără chat (3.2.9) |
| `inv_after` | `before` | Invizibil pentru prieteni – Starea de după: `before` = Ca înainte (recomandat) / `online` = Online / `away` = Plecat / `busy` = Ocupat / `nothing` = Rămâi ascuns (3.2.9) |
| `inv_parts` | `playtime, achievements, cards` | Invizibil pentru prieteni – Ascunde-mă la: `playtime` = Timp de joc / `achievements` = Realizări / `cards` = Adunarea cartonașelor (3.2.9) |
| `inv_paused` | pornit | Invizibil pentru prieteni – Rămâi ascuns cât timp jocurile sunt pe pauză (3.2.9) |
| `inv_own` | oprit | Invizibil pentru prieteni – Arată-mă cât timp joc eu însumi un joc (3.2.9) |
| `inv_delay` | 60 | Invizibil pentru prieteni – Revino după ultimul joc (secunde) [0–3600] (3.2.9) |
| `inv_respect` | pornit | Invizibil pentru prieteni – Lasă-mi starea în pace dacă am schimbat-o între timp (3.2.9) |
| `inv_strict` | oprit | Invizibil pentru prieteni – Pornește jocurile abia după ce sunt ascuns (3.2.9) |
| `inv_window` | oprit | Invizibil pentru prieteni – Doar la anumite ore (3.2.9) |
| `inv_from` | 8 | Invizibil pentru prieteni – De la (ora) [0–23] (3.2.9) |
| `inv_to` | 18 | Invizibil pentru prieteni – Până la (ora) [0–23] (3.2.9) |
| `inv_tell` | `trouble` | Invizibil pentru prieteni – Mesaj pe PC și pe telefon: `trouble` = Doar dacă ceva nu merge bine / `all` = De fiecare dată / `none` = Niciodată (3.2.9) |
| `after_action` | `none` | Repausul PC-ului – Când totul este gata: `none` = Rămâne pornit, `sleep` = Repaus, `hibernate` = Hibernare, `shutdown` = Oprire |
| `after_parts` | `playtime, achievements, free, cards` | Repausul PC-ului – Acestea trebuie să fie gata |
| `after_idle_minutes` / `after_countdown` / `after_snooze` | 10 / 120 / 30 | Repausul PC-ului – Nimeni la mouse și tastatură de (minute, 0 = nu verifica) [0–240] / Numărătoare inversă pentru anulare (secunde) [30–3600] / „Mai târziu” așteaptă (minute) [5–480] |
| `after_schedule` / `after_respect` / `after_repeat` | oprit / pornit / oprit | Repausul PC-ului – Sfârșitul orelor unui program orar contează ca gata / Așteaptă cât timp alt program ține PC-ul treaz (film, descărcare) / De fiecare dată (altfel doar o dată, apoi rămâne din nou pornit) |
| `after_window` / `after_from` / `after_to` | oprit / 22 / 7 | Repausul PC-ului – Doar la anumite ore / De la (ora) / Până la (ora) |
| `after_desktop` / `after_phone` | pornit / pornit | Repausul PC-ului – Mesaj pe acest PC / Mesaj pe telefon |
| `cost_on` | pornit | Costuri cu curentul electric – Arată costurile cu curentul electric (3.0.9) |
| `cost_watts` | 60 | Costuri cu curentul electric – Consumul PC-ului în timpul idle-ului (wați) [1–3000] (3.0.9) |
| `cost_price` / `cost_currency` | 0.373 / `EUR` | Costuri cu curentul electric – Preț pe kWh [0–10000] / Monedă (3.0.9) |
| `cost_anyway` | `never` | Costuri cu curentul electric – PC-ul ar fi oricum pornit?: `never` = Nu, merge doar pentru idle, `hours` = Da, la anumite ore, `always` = Da, mereu (3.0.9) |
| `cost_from` / `cost_to` | 8 / 23 | Costuri cu curentul electric – Oricum pornit de la (ora) / Oricum pornit până la (ora) (3.0.9) |
| `cost_days` | `0, 1, 2, 3, 4, 5, 6` | Costuri cu curentul electric – În aceste zile: `0` = Lu, `1` = Ma, `2` = Mi, `3` = Jo, `4` = Vi, `5` = Sâ, `6` = Du (3.0.9) |
| `cost_extra_watts` | 5 | Costuri cu curentul electric – Consumul în plus al idle-ului cât PC-ul este oricum pornit (wați) [0–1000] (3.0.9) |
| `cost_parts` | `playtime, achievements` | Costuri cu curentul electric – Ce contează: `playtime` = Timp de joc, `achievements` = Realizări (3.0.9) |
| `cost_main` | `month` | Costuri cu curentul electric – Număr mare: `today` = Azi, `week` = Ultimele 7 zile, `month` = Luna aceasta, `year` = Anul acesta, `all` = Tot ce s-a înregistrat (3.0.9) |
| `cost_night` | oprit | Costuri cu curentul electric – Al doilea preț la anumite ore (tarif de noapte) (3.0.9) |
| `cost_night_price` / `cost_night_from` / `cost_night_to` | 0.3 / 22 / 6 | Costuri cu curentul electric – Al doilea preț pe kWh [0–10000] / Al doilea preț de la (ora) / Al doilea preț până la (ora) (3.0.9) |
| `net_watch` | pornit | Întrerupere de internet – Observă când dispare internetul (recomandat) (2.5.1) |
| `net_check_minutes` | 1 | Întrerupere de internet – Verifică la fiecare … minute dacă există internet (1–60, recomandat 1) (2.5.1) |
| `net_compare` | pornit | Întrerupere de internet – Compară apoi cu Steam (recomandat) (2.5.1) |
| `net_compare_minutes` | 120 | Întrerupere de internet – Lasă-i lui Steam atâtea minute să raporteze (30–720, recomandat 120) (2.5.1) |
| `net_catch_up` | pornit | Întrerupere de internet – Recuperează timpul de joc și realizările lipsă (recomandat) (2.5.1) |
| `net_min_minutes` | 2 | Întrerupere de internet – Anunță doar întreruperile de la atâtea minute (0–120, recomandat 2) (2.5.1) |
| `net_note_back` | pornit | Întrerupere de internet – Spune-mi când revine internetul (recomandat) (2.5.1) |
| `net_note_result` | pornit | Întrerupere de internet – Spune-mi ce a găsit comparația (recomandat) (2.5.1) |
| `net_board` | pornit | Întrerupere de internet – Arată rezultatul o dată ca panou în aplicația de telefon (recomandat) (2.5.1) |
| `net_desktop` | pornit | Întrerupere de internet – Mesaj pe acest PC (2.5.1) |
| `net_phone` | pornit | Întrerupere de internet – Mesaj pe telefon (2.5.1) |
| `net_keep` | pornit | Întrerupere de internet – Ține un istoric al întreruperilor de internet. Fiecare întrerupere este scrisă în baza de date cache a acestui PC cu început, sfârșit și durată și cu ce a găsit comparația cu Steam. PC-ul și telefonul o arată la „Internet și adrese IP”. (2.8.5) |
| `net_keep_days` | 365 | Întrerupere de internet – Păstrează întreruperile (zile). 0 = pentru totdeauna. Se păstrează cel mult cele mai noi 5.000 de întreruperi. (2.8.5) |
| `net_keep_short` | pornit | Întrerupere de internet – Notează și întreruperile scurte, fără mesaj (2.8.5) |
| `net_public_ip` | pornit | Întrerupere de internet – Caută adresa pe internet. Întreabă Cloudflare de la ce adresă vine acest PC, și doar cât timp cineva se uită la prezentare pe PC sau pe telefon. Altceva nu se trimite. (2.8.5) |

## Bibliotecă
| Cheie | Implicit | Înțeles |
|---|---|---|
| `include_games` / `include_free` / `include_apps` / `include_tools` / `include_extra` | pornit | ce trece drept bibliotecă |
| `include_demos` | oprit | Demo-uri. Oprit: niciun demo nu primește timp de joc, oricum ar fi pornit. Steam spune ce este un demo, nu numele. (4.0.6) |
| `include_unclear` | oprit | Titluri pe care Steam nu le încadrează. Steam nu spune dacă sunt demo-uri. Cât timp este oprit, nu primesc timp de joc. (4.0.6) |
| `extra_appids` | gol | AppID-uri adăugate de mână |
| `excluded` | jocuri cu antitrișare | nu sunt pornite niciodată |
| `hidden_games` | `[]` | Jocuri ascunse (AppID-uri) (3.2.2) |
| `hide_places` | `library, tools, files, phone` | Ascunde în: `library` = Timp de joc și realizări, `tools` = Statistici, rapoarte și instrumente, `files` = Salvări, capturi de ecran și Atelier, `phone` = Aplicații de telefon, voce și AI (3.2.2) |
| `hide_running` | oprit | Arată un joc ascuns cât timp rulează (3.2.2) |
| `hide_alone` | oprit | Nu ține în idle jocurile ascunse și nu le debloca realizările (3.2.2) |
| `hide_sums` | pornit | Numără jocurile ascunse la totaluri și progres (3.2.2) |
| `hide_note` | pornit | Arată sub listă câte jocuri sunt ascunse (3.2.2) |
| `auto_refresh_minutes` | 3 | reîncarcă biblioteca în timpul rulării, 0 = oprit |
| `watch_for_new_games` | pornit | în așteptare în loc de încheiere |
| `pic_library` / `pic_steam_lookup` / `pic_sgdb` | pornit / pornit / pornit | Imaginile jocurilor – Arată imagini în lista bibliotecii / Caută la Steam imaginea jocurilor mai noi / Umple golurile din SteamGridDB (1.6.8) |
| `sgdb_key` | gol | Cheie SteamGridDB. Gratuit: autentifică-te acolo cu Steam și copiază cheia de pe pagina API. Este stocată criptat. |
| `pic_sgdb_style` | `any` | Stilul imaginilor SteamGridDB: `any` = Cel mai bine notat, orice stil, `alternate` = Altă grafică, `blurred` = Fundal neclar, `white_logo` = Siglă albă, `material` = Plat și simplu, `no_logo` = Fără siglă |
| `pic_sgdb_humor` / `pic_sgdb_nsfw` | oprit / oprit | Permite imagini glumețe / Permite imagini marcate ca pentru adulți |
| `pic_retry_days` | 14 | Caută din nou imaginile lipsă după (zile), 1–365 |
| `qt_pic_preload` / `qt_pic_prefetch` / `qt_pic_memory_mb` | pornit / pornit / 256 | Python: Citește în memorie după pornire toate imaginile salvate (recomandat) / Adu pe tăcute de la Steam imaginile lipsă ale întregii biblioteci (recomandat) / Memorie pentru imagini (MB, 256 recomandat), 8–8192 (1.7.2, 1.7.4) |
| `pic_store_lists` | pornit | Arată imagini și în căutarea din magazin și la Pachete gratuite (1.7.4) |
| `spic_on` / `spic_paused` | oprit / oprit | Imaginile întregului magazin Steam / Pus pe pauză de tine (1.7.4) |
| `spic_scope` | `store` | Ce imagini: `store` = Tot magazinul (întâi biblioteca și lista de dorințe), `library` = Doar biblioteca mea, `wishlist` = Doar lista mea de dorințe (1.7.4) |
| `spic_size` | `normal` | Mărimea imaginilor: `small` = Mică, 231 x 87 (circa 12 KB fiecare), `normal` = Normală, 460 x 215 (circa 42 KB fiecare, recomandat), `large` = Mare, 920 x 430 (circa 95 KB fiecare) (1.7.4) |
| `spic_games` / `spic_dlc` / `spic_demos` / `spic_software` / `spic_other` / `spic_soon` | pornit / pornit / pornit / pornit / pornit / pornit | Imagini pentru jocuri / Imagini pentru DLC / Imagini pentru demo-uri / Imagini pentru software / Tot restul (coloane sonore, videoclipuri, moduri, hardware) / Și ce nu a apărut încă (1.7.4) |
| `spic_min_reviews` | 0 | Doar jocuri cu cel puțin atâtea recenzii (0 = toate) (1.7.4) |
| `spic_folder` | "" | Unde se păstrează aceste imagini (1.7.4) |
| `spic_cap_gb` / `spic_min_free_gb` | 0 / 5 | Loc pentru aceste imagini, cel mult (GB, 0 = fără limită) / Lasă mereu liber atât pe unitate (GB) (1.7.4) |
| `spic_parallel` / `spic_per_second` / `spic_mbit` | 6 / 20 / 0 | Imagini în același timp (6 recomandat) / Imagini pe secundă, cel mult (20 recomandat, cruță serverele Steam) / Limită de viteză (Mbit/s, 0 = fără) (1.7.4) |
| `spic_when` | `always` | Când se încarcă: `always` = Mereu, în fundal (recomandat), `idle` = Doar când aplicația nu face altceva, `window` = Doar la anumite ore (1.7.4) |
| `spic_from_hour` / `spic_to_hour` | 22 / 7 | De la (ora, 0–23) / Până la (ora, 0–23) (1.7.4) |
| `spic_pause_playing` / `spic_refresh_days` | pornit / 90 | Pauză cât timp joc (recomandat) / Caută imagini schimbate după (zile, 0 = niciodată) (1.7.4) |
| `family_enabled` / `include_family` / `family_show_all` / `family_owner_column` / `family_playtime` | pornit / pornit / pornit / pornit / pornit | Familia Steam (jocuri împrumutate) (1.6.9) – Citește familia Steam / Familie (împrumutat) / Afișează și jocurile de împrumutat pe care nu le-am jucat niciodată / Arată coloana „Proprietar” în bibliotecă / Citește cine a jucat ce joc și când |
| `family_idle` / `family_achievements` | oprit / oprit | Ține jocurile împrumutate în idle (timp de joc) / Deblochează realizări în jocurile împrumutate |
| `family_quiet_days` | 14 | Lasă un joc în pace dacă alții l-au jucat în ultimele … zile (0 = oprit) [0–365] |
| `family_min_copies` | 1 | Doar jocuri pe care familia le deține de cel puțin … ori [1–6] |
| `family_max_parallel` | 0 | Jocuri împrumutate simultan (0 = fără limită suplimentară) [0–32] |
| `family_guard_own_days` | 0 | Lasă în pace și propriile mele jocuri partajate dacă alții le-au jucat în ultimele … zile (0 = oprit) [0–365] |
| `family_skip_members` | gol | Nu ține niciodată în idle jocurile acestor persoane (Nume sau SteamID64, separate prin virgule) |
| `family_refresh_hours` | 24 | Întreabă din nou Steam după … ore [1–720] |

## Timp de joc
| Cheie | Implicit | Înțeles |
|---|---|---|
| `skip_above_hours` | 100 | timp de joc țintă, 0 = fără țintă |
| `hours_per_game` | 12 | limita de sus pe rulare, 0 = fără |
| `max_parallel` | 30 | jocuri deodată (1–32) |
| `slot_share` | oprit | Folosește locurile libere pentru realizări la timpul de joc |
| `slot_share_total` | 32 | Locuri pentru ambele moduri la un loc (1–32) |
| `slot_share_pick` | `most_left` | Ce joc face loc: `most_left` = Cel mai departe de ținta lui / `least_left` = Cel mai aproape de ținta lui / `newest` = Cel pornit ultimul / `longest_run` = Cel care rulează de cel mai mult timp |
| `slot_share_same_game` | pornit | Dacă jocul care așteaptă este el însuși în idle, își folosește propriul loc |
| `playlist_active` | `""` | Ce rulează (2.0.8): `""` = Toată biblioteca / `@paid` = Doar jocuri plătite / `@free` = Doar jocuri gratuite / `@free_first` = Întâi jocurile gratuite, apoi cele plătite / `@paid_first` = Întâi jocurile plătite, apoi cele gratuite / `@touch` = Rulează fiecare joc câteva minute (3.0.3) / `id` = Liste de redare |
| `playlists` | `[]` | Liste de redare: `name`, `games` (≤ 32), `goal` = `endless` (până îl oprești) / `total` (până când fiecare joc are X h) / `each` (X h pe joc, apoi oprire) / `app` (ținta din setări), `hours`, `parallel` (Jocuri simultane (0 = automat)), `order` = `list` (ca în această listă) / `app` (cum s-a ales deasupra bibliotecii), `excluded` (Rulează și jocuri din lista de excluderi) |
| `playlist_paid` | `goal: app` | Doar jocuri plătite: `goal`, `hours`, `parallel`, `unsold` (Și jocuri pe care Steam nu le mai vinde (preț necunoscut)) |
| `playlist_split` | `goal: app` | Întâi jocurile gratuite, apoi cele plătite / Întâi jocurile plătite, apoi cele gratuite / Doar jocuri gratuite: `goal`, `hours`, `parallel`, `fill` (Lasă tabelul de jos să folosească locurile lăsate libere de cel de sus), `unknown` (Jocuri fără preț), `family` (Jocuri împrumutate din familie) = `free` / `paid` / `skip` (3.0.3) |
| `touch_minutes` | `5` | Rulează fiecare joc câteva minute: Minute pe joc, 1–600 (3.0.3) |
| `touch_games` | `all` | Ce jocuri: `all` = Toate jocurile împreună / `free_first` / `paid_first` / `free` / `paid` (3.0.3) |
| `touch_extra_minutes` | `1` | Minute în plus, 0–30. Steam numără minute întregi și cu puțină întârziere. Cu o mică rezervă ținta se atinge sigur. (3.0.3) |
| `touch_parallel` | `0` | Rulează fiecare joc câteva minute: Jocuri simultane (0 = automat), 0–32 (3.0.3) |
| `run_save_restart` | `all` | Când salvezi în timp ce rulează jocuri,: `all` = Oprește toate jocurile, apoi pornește din nou / `needed` = Repornește doar jocurile al căror timp se schimbă. Pentru setările cu buton Salvează. Timpul cât au rulat jocurile contează oricum. (3.1.6) |
| `plan_active` | `""` | Ce plan rulează: `id` (3.1.7) |
| `plans` | `[]` | Un plan este făcut din blocuri care rulează unul după altul. Fiecare bloc spune ce jocuri, cât timp și în ce ordine. `name`, `blocks`: `games` = `all` / `paid` / `free` / `list:id`; `goal` = `hours` / `random` / `each` / `price` / `combo` / `beat` / `touch` / `list` / `endless`; `hours`, `cap`, `low`, `high`, `share`, `minutes`, `parallel`, `order`, `wait`, `remember` (3.1.7) |
| `list_start_tab` | `all` | Prima listă a unei vederi: `all` = Toate / `open` = Rămase / `done` = Gata / `skipped` = Sărite (3.0.3) |
| `list_start_when` | `switch` | Când să fie ales: `switch` = De fiecare dată când treci la o vedere / `start` = Doar la pornirea programului, apoi fiecare vedere își ține minte lista (3.0.3) |
| `list_start_playtime` | `""` | Prima listă a unei vederi – Timp de joc: `""` = La fel ca pentru toate vederile (3.0.3) |
| `list_start_achievements` | `""` | Prima listă a unei vederi – Realizări: `""` = La fel ca pentru toate vederile / `checked` = Verificate (3.0.3) |
| `list_start_free` | `""` | Prima listă a unei vederi – Free Packages: `""` = La fel ca pentru toate vederile (3.0.3) |
| `slot_share_resume` | `first` | Jocurile puse pe pauză continuă: `first` = primele, înaintea tuturor celorlalte / `queue` = în ordinea obișnuită |
| `slot_share_batch` | 1 | Fă loc când așteaptă atâtea jocuri |
| `slot_share_wait_minutes` | 60 | … sau după atâtea minute de așteptare (0 = niciodată) |
| `slot_share_keep_minutes` | 5 | Nu pune pe pauză jocurile care termină în (minute) |
| `slot_share_min_run_minutes` | 0 | Lasă fiecare joc să ruleze cel puțin (minute) |
| `slot_share_return_seconds` | 30 | Dă locul înapoi după (secunde) |
| `slot_share_slow_minutes` | 30 | Deblocarea contează ca lentă de la (minute pe joc) |
| `slot_share_slow_max` | 0 | Deblocări lente în același timp (0 = fără limită în plus) |
| `playtime_order` | `least_left` | ordine |
| `target_mode` | `hours` | `hours`, `price`, `combo`, `beat` |
| `price_source` / `price_goal` / `price_max_hours` / `price_country` / `itad_key` | `regular` / 0.00 / 0 / `DE` / gol | ținta de preț pe oră |
| `paid_on` | oprit | Prețuri plătite – Citește singur istoricul cumpărărilor (3.3.0) |
| `paid_days` | 1 | Prețuri plătite – Citește din nou după zile [1–30] (3.3.0) |
| `paid_else` | `regular` | Prețuri plătite – Jocuri fără o cumpărare cunoscută: `regular` = Folosește prețul Steam normal / `current` = Folosește prețul Steam de azi / `none` = Lasă-le deoparte (3.3.0) |
| `paid_split` | `price` | Prețuri plătite – Mai multe jocuri într-o cumpărare: `price` = Împarte după prețurile normale / `even` = Împarte egal (3.3.0) |
| `paid_dlc` | oprit | Prețuri plătite – Adaugă DLC-urile și coloanele sonore la prețul jocului lor (3.3.0) |
| `paid_gifts` | pornit | Prețuri plătite – Socotește cadourile pentru alții ca bani cheltuiți (3.3.0) |
| `paid_ingame` | pornit | Prețuri plătite – Socotește cumpărările din jocuri ca bani cheltuiți (3.3.0) |
| `paid_guard` | pornit | Prețuri plătite – Protecția rambursării numără de la ziua reală a cumpărării (3.3.0) |
| `paid_tell` | `deadline, cheaper` | Prețuri plătite – Anunță-mă despre: `deadline` = Perioada de rambursare se termină curând / `cheaper` = Un joc pe care îl mai pot returna s-a ieftinit (3.3.0) |
| `paid_tell_days` | 2 | Prețuri plătite – Spune-mi cu atâtea zile înainte de termen [1–13] (3.3.0) |
| `paid_cheaper` | 20 | Prețuri plătite – Spune-mi de la atâtea procente mai ieftin [1–90] (3.3.0) |
| `paid_desktop` | pornit | Prețuri plătite – Mesaj pe acest PC (3.3.0) |
| `paid_phone` | pornit | Prețuri plătite – Mesaj pe telefon (3.3.0) |
| `beat_kind` / `beat_next_best` / `beat_factor` / `beat_extra_hours` / `beat_min_hours` / `beat_max_hours` / `beat_min_reports` / `beat_missing` | `main` / `true` / 100 / 0 / 0 / 0 / 1 / `skip` | timpul de parcurgere ca țintă (1.6.4) |
| `igdb_client_id` / `igdb_client_secret` / `beat_column` / `beat_cache_days` | – / – / `true` / 30 | acces IGDB, coloană în bibliotecă, zile până când este întrebat din nou IGDB (1.6.4) |
| `refund_guard` / `refund_guard_days` / `refund_guard_hours` | pornit / 14 / 2.0 | protecția rambursării |
| `licence_check` / `licence_retry_days` | pornit / 7 | Lasă deoparte jocurile fără licență / Întreabă din nou Steam după (zile) [1–365] (1.7.5) |
| `dlc_check` | pornit | Lasă deoparte realizările DLC-urilor care nu sunt pe cont (2.4.5) |
| `dlc_archived` | pornit | Lasă deoparte și realizările arhivate (2.4.5) |
| `dlc_button` | pornit | Arată „DLC-uri lipsă” deasupra listei (2.4.5) |
| `dlc_prices` | pornit | Caută cât costă DLC-urile lipsă (2.4.5) |
| `dlc_retry_days` | 7 | Verifică din nou astfel de jocuri după (zile) (2.4.5) |
| `dlc_click_minutes` | 10 | Verifică din nou după ce un DLC a fost deschis în Steam (minute) (2.4.5) |
| `dlc_price_hours` | 24 | Păstrează prețurile DLC-urilor lipsă (ore) (2.4.5) |
| `achs_on` | pornit | Pagina „Seturi” în fereastra realizărilor (2.5.9) |
| `achs_run` | pornit | Rularea automată respectă obiectivele (2.5.9) |
| `achs_goal` | 100 | Obiectiv pe set (%) (2.5.9) |
| `achs_goal_dlc` | 100 | Obiectiv pe set DLC (%) (2.5.9) |
| `achs_pick` | common | Care vin primele sub 100 %: `common` = Întâi cele mai frecvente (recomandat), `rare` = Întâi cele mai rare, `order` = În ordinea jocului, `random` = Aleatoriu (2.5.9) |
| `achs_sort` | steam | Ordinea seturilor: `steam` = Ca pe Steam, `name` = După nume, `least` = Întâi cel mai mic progres, `most` = Întâi cel mai mare progres, `size` = Întâi cel mai mare set (2.5.9) |
| `achs_show` | toate | Seturi afișate la început: `all` = Toate seturile, `open` = De făcut, `done` = La obiectiv, `closed` = Imposibil de obținut (2.5.9) |
| `achs_single` | pornit | Și pentru jocurile cu un singur set (2.5.9) |
| `achs_column` | pornit | Coloana „Set” în lista de realizări (2.5.9) |
| `achs_english` | oprit | Numele seturilor în engleză (2.5.9) |
| `pause_when_playing` / `pause_ignore` | pornit / gol | pauză cât timp joci |
| `limit_watch` | pornit | Spune-mi când pornesc eu un joc și toate locurile Steam sunt ocupate (1.9.9) |
| `limit_watch_action` | `room` | Ce se întâmplă atunci: `tell` = Doar anunță-mă / `room` = Spune-mi, iar un joc în idle face loc |
| `limit_watch_pick` | `most_left` | Ce joc face loc: `most_left` = Cel mai departe de ținta lui / `least_left` = Cel mai aproape de ținta lui / `newest` = Cel pornit ultimul / `longest_run` = Cel care rulează de cel mai mult timp |
| `limit_watch_total` | 32 | Contează ca plin peste atâtea jocuri (1–32) |
| `limit_watch_seconds` | 5 | Verifică la fiecare (secunde) |
| `limit_watch_after_seconds` | 0 | Abia după ce jocul meu a rulat (secunde) |
| `limit_watch_repeat_minutes` | 0 | Amintește-mi la fiecare (minute, 0 = o dată pe joc) |
| `limit_watch_desktop` | pornit | Notificare pe acest PC |
| `limit_watch_phone` | pornit | Mesaj în aplicația de telefon |
| `limit_watch_room_default` | pornit | Trecerea unică la `room` (2.1.7) este făcută |
| `other_device_enabled` / `other_device_action` / `other_device_modes` | pornit / `pause` (`notify`) / `playtime, achievements, cards` | Joc pe alt dispozitiv |
| `other_device_check_seconds` / `other_device_resume_minutes` / `other_device_error_minutes` | 60 / 2 / 15 | Secunde între două verificări / Minute de așteptare după ce se termină jocul / Continuă după atâtea minute fără răspuns (0 = așteaptă mai departe) |
| `other_device_devices` / `other_device_profile` / `other_device_nonsteam` / `other_device_skip_devices` | pornit / pornit / oprit / gol | Întreabă dispozitivele mele Steam autentificate (autentificare Steam) / Întreabă profilul Steam (cheie Web API) / Numără și jocurile non-Steam (doar lista de dispozitive) / Dispozitive care nu contează |
| `rank_card` | pornit | Arată vânătorul de ranguri pe pagina de statistici (1.9.5) |
| `rank_cards_first` | pornit | Arată cardurile cu cifre deasupra vânătorului de ranguri (3.0.1) |
| `rank_view` | `all` | Numărătoare inversă și obiective pentru: `all` = Tot / `paid` = Doar jocuri plătite / `known` = Steam numără (2.4.9) |
| `rank_table` | pornit | Arată tabelul „tot / doar jocuri plătite” (2.4.9) |
| `rank_goal_mode` | `list` | Obiective: `list` = dintr-o listă / `step` = la fiecare atâtea ore |
| `rank_goals` | `10000; 20000; 50000; 100000; 250000; 500000; 1000000` | Lista obiectivelor. Separate prin punct și virgulă, merge și 50k. Un nume îl face rival: Prieten = 40k. Rivalii contează în ambele moduri. |
| `rank_step_hours` | 2000 | Un obiectiv la fiecare … ore |
| `rank_step_rows` | 5 | Câte dintre ele se arată |
| `rank_far_goal` | 100000 | Al doilea obiectiv alături, în ore (0–100000000). Un obiectiv îndepărtat cu numărătoare proprie, lângă cea a pasului următor. 0 îl oprește; odată atins, dispare. |
| `rank_stripes` | `rows` | Umbrește lista locurilor și obiectivelor: `rows` = din două în două rânduri / `columns` = din două în două coloane / `both` = rânduri și coloane / `off` = deloc (3.0.1) |
| `rank_clock` | `seconds` | Numărătoare inversă: `seconds` = la secundă / `minutes` = la minut / `days` = în zile |
| `rank_titles` | pornit | Arată titlul meu de rang |
| `rank_decimals` | 3 | Zecimalele timpului total de joc (0–20). Pentru numărul mare de pe pagina de statistici și din aplicația de telefon; cardurile mici rămân scurte. Steam însuși numără doar minute, programul numără live tot ce este mai fin. Ceasul lui se oprește la nanosecunde: ps, fs și as de mai jos sunt pur spectacol. |
| `rank_split` | pornit | De la 4 zecimale, împărțit în ore, minute, secunde, milisecunde și așa mai departe |
| `rank_live_rate` | 10 | Actualizări pe secundă când este împărțit (1–30) |
| `rank_days` | `total` | Convertește timpul total de joc în zile, dedesubt: `total` = Zile cu zecimală (730,4 zile) / `split` = Zile, ore, minute și secunde / `off` = Oprit |
| `rank_pace` | `auto` | Ritm: `auto` = automat / `measured` = măsurat de aplicație / `two_weeks` = ultimele două săptămâni de la Steam / `plan` = cazul ideal (toate locurile non-stop) |
| `rank_window_days` | 7 | Măsoară pe ultimele … zile |
| `rank_min_hours` | 12 | Ai încredere în măsurătoare după … ore |
| `rank_history_days` | 0 | Păstrează istoricul măsurat … zile. 0 = pentru totdeauna. Istoricul este un număr pe oră, mai târziu unul pe zi. |
| `rank_count_free` | pornit | Numără și jocurile gratuite |
| `rank_count_apps` | pornit | Numără și programele |
| `rank_count_tools` | pornit | Numără și instrumentele (4.0.6) |
| `rank_count_family` | oprit | Numără jocurile împrumutate din familie |
| `rank_paid_unsold` | oprit | Numără ca plătite jocurile care nu se mai vând (2.4.9) |
| `rank_ladder` | oprit | Întreabă Steam Ladder de locul meu. Trimite la steamladder.com ID-ul tău Steam și cheia ta, altceva nimic. Tot ce este mai sus merge și fără. (2.1.2) |
| `ladder_key` | `""` | Cheie Steam Ladder. Vine din contul tău de pe steamladder.com. Este stocată criptat. |
| `rank_ladder_area` | `country` | Arată rivali din: `country` = țara mea / `region` = regiunea mea (3.0.0) / `world` = toată lumea |
| `rank_ladder_minutes` | 10 | Încarcă din nou cifrele de la Steam Ladder la fiecare … minute. 0 = doar cu butonul. (3.0.0) |
| `rank_ladder_rows` | 5 | Câți rivali se arată |
| `rank_ladder_patron` | oprit | Susțin Steam Ladder pe Patreon. Steam Ladder îți actualizează atunci singur profilul în fiecare oră. Aplicația nu mai declanșează asta, ci doar încarcă cifrele. (4.0.7) |
| `rank_ladder_refresh` | pornit | Pune Steam Ladder să îmi citească din nou profilul înainte de întrebare. Fără asta, locul tău se poate baza pe ore vechi. Cel mult o dată la 4 ore. (2.9.2) |
| `rank_ladder_refresh_hours` | 4 | Pune-i să îmi citească orele din nou la fiecare … ore. La ore fixe, numărate de la miezul nopții. 4 = la orele 0, 4, 8, 12, 16 și 20. Dacă Steam Ladder refuză, aplicația încearcă din nou în fiecare minut. (3.0.0) |
| `rank_places` | pornit | Arată locurile următoare, și mult sub primii 100 (2.9.2) |
| `rank_place_rows` | 5 | Câte locuri următoare se arată (2.9.2) |
| `rank_place_step` | 0 | Pași între locuri. 1 = fiecare loc în parte. 0 = automat: numere rotunde potrivite locului tău. (2.9.2) |
| `rank_place_since` | `day` | Compară locul meu cu: `day` = ziua dinainte, `week` = acum o săptămână, `month` = acum o lună, `start` = prima verificare din toate (2.9.2) |
| `party_on` | pornit | Sărbătorește când timpul total de joc atinge un obiectiv (3.0.7) |
| `party_goals` | `20000` | Obiective de sărbătorit. Separă-le cu ; și dă-le un nume dacă vrei: 20k; La jumătate = 50000 (3.0.7) |
| `party_source` | `own` | Sărbătorește: `own` = doar aceste obiective / `countdown` = obiectivele numărătorii inverse / `both` = ambele (3.0.7) |
| `party_view` | `all` | Totalul care contează: `all` = Tot / `paid` = Doar jocuri plătite / `known` = Steam numără (3.0.7) |
| `party_late_days` | 7 | Recuperează o petrecere până la … zile mai târziu. Pentru obiective trecute înainte ca aplicația să le poată sărbători. 0 = niciodată. (3.0.7) |
| `party_show` | `note` | Pe PC: `note` = o notă mică cu un buton / `open` = imaginea imediat, dacă fereastra este în față / `off` = nimic, doar un rând în statistici (3.0.7) |
| `party_animate` | pornit | Lasă să cadă puține confetti (3.0.7) |
| `party_wait_play` | pornit | Așteaptă cât timp joc (3.0.7) |
| `party_quiet` | pornit | Așteaptă în orele de liniște (3.0.7) |
| `party_quiet_from` | 22 | Liniște de la (ora) (3.0.7) |
| `party_quiet_to` | 8 | Liniște până la (ora) (3.0.7) |
| `party_phone` | pornit | Spune-i și aplicației de telefon (3.0.7) |
| `party_humor` | pornit | O propoziție seacă sub număr (3.0.7) |
| `party_pic_form` | `wide` | Format: `wide` = lat (1920 × 1080) / `square` = pătrat (1080 × 1080) / `story` = vertical (1080 × 1920) (3.0.7) |
| `party_pic_look` | `auto` | Culori: `auto` = ca fereastra / `dark` = închise / `light` = deschise (3.0.7) |
| `party_pic_name` | – | Nume pe imagine. Lasă gol pentru o imagine fără nume. (3.0.7) |
| `party_pic_date` | pornit | Data pe imagine (3.0.7) |
| `party_pic_days` | pornit | Zile fără pauză pe imagine (3.0.7) |
| `party_pic_games` | pornit | Numărul de jocuri pe imagine (3.0.7) |

## Realizări
| Cheie | Implicit | Înțeles |
|---|---|---|
| `achievements_max_parallel` | 1 | jocuri deodată |
| `achievements_max` | 0 | maximum pe joc, 0 = toate |
| `achievements_delay_seconds` / `achievements_delay_max_seconds` | 0 / 0 | pauză între realizări |
| `achievements_natural` | oprit | întâi cele răspândite |
| `ach_pace_mode` | `manual` | Ordine și pauze: `manual` = Manual (pauză proprie în secunde) / `global` = Din ratele mondiale de deblocare / `friend` = Ca profilul public al unui prieten |
| `ach_pace_basis` | `game` | Timpul se setează ca `game` = ore pe joc / `achievement` = minute medii pe realizare |
| `ach_pace_hours` | 10 | Ore pentru toate realizările unui joc |
| `ach_pace_minutes` | 15 | Minute pe realizare (în medie) |
| `ach_pace_even_share` | 25 | Partea din timp împărțită egal (%) |
| `ach_pace_jitter` | 30 | Variație aleatorie a fiecărei pauze (± %) |
| `ach_pace_min_gap_seconds` | 20 | Cea mai scurtă pauză (secunde) |
| `ach_pace_max_gap_minutes` | 180 | Cea mai lungă pauză (minute, 0 = fără limită) |
| `ach_pace_first_delay_minutes` | 5 | Așteptare înainte de prima realizare (minute) |
| `ach_pace_friend` | – | Prieten (SteamID64, link de profil sau nume ales) |
| `ach_pace_friend_speed` | 1 | Viteză (2 = de două ori mai repede decât prietenul) |
| `ach_pace_missing` | `global` | Realizările pe care prietenul nu le are: `global` = deblochează-le apoi după rata mondială / `blend` = deblochează printre ele, unde se potrivește rata mondială / `skip` = lasă-le blocate |
| `ach_pace_fallback` | `global` | Când profilul nu arată nimic pentru un joc: `global` = folosește ratele mondiale de deblocare / `skip` = lasă jocul în pace |
| `ach_pace_more` | – | Alte profiluri (separate prin virgulă) (2.5.4) |
| `ach_pace_pick` | `first` | Cu mai multe profiluri: `first` = ia primul care se potrivește / `most` = ia-l pe cel cu cele mai multe realizări (2.5.4) |
| `ach_pace_take` | `both` | Ia din profil: `both` = ordinea și pauzele / `order` = doar ordinea (2.5.4) |
| `ach_pace_stretch` | `speed` | Durata unui joc: `speed` = ca în profil, modificată de viteză / `total` = lungește sau scurtează la timpul setat mai jos (2.5.4) |
| `ach_pace_min_cover` | 20 | Realizări cu moment de deblocare pe care trebuie să le aibă profilul (%, 0 = oricâte) (2.5.4) |
| `ach_pace_max_bulk` | 50 | Sari peste un profil dacă într-o clipă au venit mai multe (%, 100 = niciodată) (2.5.4) |
| `ach_pace_keep_days` | 30 | Păstrează șabloanele (zile, 0 = întreabă Steam de fiecare dată) (2.5.4) |
| `ach_pace_night` | oprit | Nu debloca nimic noaptea (2.5.4) |
| `ach_pace_night_from` | 23 | Liniște de la (ora) (2.5.4) |
| `ach_pace_night_to` | 7 | Liniște până la (ora) (2.5.4) |
| `ach_pace_night_spread` | 45 | Continuă la întâmplare până la … minute după noapte (2.5.4) |
| `ach_pace_games` | – | Profil propriu pentru acest joc (2.5.4) |
| `ach_fast_*` | `effort`, 0, 0, 0 … | Cel mai rapid 100 %: ordine (`effort`, `rarest`, `open`, `progress`, `hours`), cele mai multe realizări rămase, cea mai mică rată, cel mai mic progres, ce jocuri sunt lăsate deoparte, ponderea celor rare |
| `ach_rates_days`, `ach_scan_parallel`, `ach_scan_delay_ms` | 30, 4, 200 | Cât rămân proaspete ratele mondiale, jocuri citite deodată, pauză între două cereri |
| `ach_guide_*` | `steam` | Căutare de ghiduri: site (`steam`, `google`, `duckduckgo`, `bing`, `youtube`, `custom`), adresă proprie, cuvinte în plus, expresie exactă, ordinea pe Steam |
| `ach_chart_*` | 90, `day`, `auto` | Grafic: perioada în zile (0 = tot), câte o bară pe `day`/`week`/`month`/`year`, sursă, scară logaritmică, total cumulat |
| `ach_count_library` | pornit | numără fiecare realizare din bibliotecă |
| `ach_count_steam` | pornit | numără ca profilul Steam (1.0.9) |
| `ach_table_on` | pornit | Arată tabelul „bibliotecă, pachete gratuite, tot Steam” în fila Realizări (2.2.1) |
| `ach_table_games` | pornit | Coloană cu numărul de jocuri (2.2.1) |
| `ach_table_have` | pornit | Coloană cu ce ai deja (2.2.1) |
| `ach_table_gone` | oprit | Numără și jocurile care nu se mai vând (2.2.1) |
| `ach_table_only_games` | oprit | „Toate jocurile de pe Steam”: doar jocuri adevărate, fără demo-uri sau software (2.2.1) |
| `perfect_on` | `true` | Urmărește jocurile care sunt la 100 % (3.2.0) |
| `perfect_hours` | `12` | Verifică la fiecare (ore) (1–168) (3.2.0) |
| `perfect_tell` | `["new", "gone"]` | Anunță-mă despre: `new` S-au adăugat realizări noi / `gone` Realizările au fost resetate / `back` Un joc este din nou la 100 % (3.2.0) |
| `perfect_min` | `1` | Anunță de la atâtea realizări noi (1–100) (3.2.0) |
| `perfect_again` | `"run"` | Când le deblochează modul realizări pe cele noi: `run` La următoarea rulare / `wait` Abia după câteva zile / `hand` Doar când spun eu (3.2.0) |
| `perfect_wait_days` | `7` | Așteaptă atâtea zile (1–90) (3.2.0) |
| `perfect_family` | `false` | Și jocuri împrumutate din familia Steam (3.2.0) |
| `perfect_keep_days` | `365` | Ține în listă jocurile revenite la 100 % (zile) (0–3650) (3.2.0) |
| `perfect_desktop` | `true` | Mesaj pe acest PC (3.2.0) |
| `perfect_phone` | `true` | Mesaj pe telefon (3.2.0) |
| `catalog_cache` | oprit | ține în cache răspunsuri pentru fiecare aplicație de pe Steam, nu doar pentru biblioteca ta (1.1.9) |
| `cache_dir` | gol | folder propriu pentru toate cache-urile; gol = `<data folder>\cache` (1.1.9) |
| `log_dir` | gol | folder propriu pentru fișierele jurnal; gol = folderul de date (1.8.3) |
| `move_compare` | `content` | cum este comparată o copie mutată: `content` sau `size` (1.8.3) |
| `move_originals` | `delete` | originalele după o mutare: `delete` sau `keep` (1.8.3) |
| `connect_settings` | `old` | ale cui setări contează când este conectat un folder vechi: `old` (ale folderului) sau `new` (ale acestui PC) (2.1.5) |
| `achievements_order` | `progress` | ordine |

## Free Packages
| Cheie | Implicit | Înțeles |
|---|---|---|
| `free_include_games` / `_demos` / `_dlc` / `_software` / `_soundtracks` / `_mods` | pornit/oprit/pornit/pornit/oprit/oprit | tipuri |
| `free_only_achievements` / `free_only_trading_cards` | pornit / oprit | funcții |
| `free_skip_owned` / `free_owned_from_steam` / `free_precheck` / `free_skip_ignored` | pornit | verificări înainte de revendicare |
| `free_only_wishlist` / `free_only_promos` | oprit | restrânge |
| `free_reload_search` / `free_reload_details` / `free_reload_auto_skips` / `free_reload_manual_skips` | pornit / pornit / pornit / oprit | 🔄 Fereastra de reîncărcare: ce este șters (ultima alegere este ținută minte) |
| `free_window_limit` / `free_window_minutes` / `free_cooldown_minutes` | 30 / 90 / 91 | limita de activări Steam |
| `free_random_checks` | 2 | pachete aleatorii care hotărăsc după un refuz, 0 = până merge unul |
| `free_request_delay` | 1.5 | secunde între cereri |
| `free_include_playtests` / `free_playtest_request` | oprit / oprit | teste de joc ca tip; cere acces la cele închise |
| `free_min_rating` / `free_min_reviews` / `free_keep_unrated` / `free_rating_from_base` | 0 / 0 / oprit / pornit | evaluare minimă în %, număr minim de recenzii, păstrează titlurile fără recenzii, folosește evaluarea jocului de bază |
| `free_tags_include` / `free_tags_exclude` / `free_tags_mode` | – / – / oricare | ID-uri de etichete Steam dorite / nedorite; `any` sau `all` dintre ele |
| `free_languages` / `free_languages_mode` / `free_language_audio` / `free_keep_unknown` | – / oricare / oprit / pornit | numere de limbi Steam; `any` sau `all`, doar cu audio complet, păstrează titlurile fără detalii |
| `free_pause_when_playing` / `free_pause_resume_minutes` | pornit / 0 | oprește revendicarea cât timp joci; minute în plus după ce jocul a fost închis |
| `free_watch_hours` / `free_watch_claim` | 0 / pornit | paznic |
| `free_live` / `free_live_minutes` | pornit / 5 | citește lista de schimbări a lui Steam; minute între două verificări (1–1440) |
| `free_live_first` / `free_live_tell` | toate / toate | ce trece în față / ce este anunțat: `all`, `timed` (doar cu dată de sfârșit), `off` |
| `free_live_claim` | oprit | adaugă imediat ce se găsește, chiar și când Free Packages nu rulează |
| `free_live_unreleased` / `free_live_recheck_hours` / `free_live_keep_days` | pornit / 6 / 30 | ține minte pachetele care încă nu au apărut; verifică-le din nou la fiecare … ore; uită o descoperire după … zile |
| `free_live_catalog` | pornit | scrie jocurile schimbate în catalogul Steam (are nevoie de `catalog_cache`) |
| `free_dlc` | pornit | Caută DLC-uri gratuite pentru fiecare joc (2.4.6) |
| `free_dlc_own` | pornit | Și jocuri pe care le ai deja (2.4.6) |
| `free_dlc_first` | nouă | În fața cozii: `new` = DLC-urile jocurilor tocmai adăugate, `all` = Toate DLC-urile gratuite, `off` = Niciunul, păstrează ordinea listei (2.4.6) |
| `free_dlc_claim` | nouă | Adaugă fără „Pornește”: `new` = Imediat după ce jocul lor a fost adăugat, `all` = Toate, `off` = Niciodată, doar cât rulează Free Packages (2.4.6) |
| `free_dlc_always` | pornit | Chiar și când DLC-urile sunt dezactivate mai sus (2.4.6) |
| `free_dlc_steam` | oprit | Deschide în Steam DLC-urile pe care doar Steam însuși le poate adăuga (2.4.6) |
| `free_dlc_tell` | pornit | Anunță-mă când s-au găsit unele (2.4.6) |
| `free_dlc_days` | 14 | Uită-te din nou la un joc după (zile) (2.4.6) |
| `free_dlc_pause_ms` | 1000 | Pauză între două interogări (ms) (2.4.6) |
| `pipeline_loop` | pornit | buclă nesfârșită: pachetele următoare după pauză (ceilalți pași ai lanțului au fost scoși în 1.0.5) |

## Instrumente
| Cheie | Implicit | Înțeles |
|---|---|---|
| `cards_parallel` / `cards_check_minutes` | 4 / 20 | cartonașe de schimb |
| `cards_order` | fewest_drops | Ordine: `fewest_drops` întâi cele mai puține cartonașe, `most_drops` întâi cele mai multe cartonașe, `least_played` întâi cele mai puțin jucate, `most_played` întâi cele mai jucate, `name` după nume, `appid` după AppID, `random` aleatoriu (1.6.1) |
| `cards_warmup_hours` / `cards_warmup_parallel` | 0 / 20 | Încălzire: rulează întâi împreună jocurile sub atâtea ore (0 = oprit) / Jocuri simultane în timpul încălzirii (1.6.1) |
| `cards_mode` | `sweep` | Cartonașe de schimb – Cum: `sweep` = Dintr-un singur tur (recomandat) / `all` = Toate simultan / `own` = Propriile mele valori (3.0.4) |
| `cards_sweep_hours` | 3.0 | Cartonașe de schimb – Ore de care are nevoie un joc înainte (3.0.4) |
| `cards_quick_minutes` | 5 | Cartonașe de schimb – Caută cartonașe noi la fiecare (minute) (3.0.4) |
| `cards_skip_hours` | 6.0 | Cartonașe de schimb – Ore fără cartonaș până trec celelalte în față (3.0.4) |
| `cards_hold_others` | pornit | Cartonașe de schimb – Pune între timp pe pauză Timpul de joc și Realizările (3.0.4) |
| `cards_tell` | `card` | Cartonașe de schimb – Mesaj pe telefon: `card` = la fiecare cartonaș / `game` = la fiecare joc terminat / `end` = doar când totul e gata / `off` = niciodată (3.0.4) |
| `cw_on` | oprit | Paznicul cartonașelor – Caută singur cartonașe de schimb disponibile (3.3.1) |
| `cw_hours` | 12 | Paznicul cartonașelor – Verifică la fiecare (ore) [1–168] (3.3.1) |
| `cw_do` | `start` | Paznicul cartonașelor – Când sunt cartonașe disponibile: `start` = Adună-le / `tell` = Doar anunță-mă (3.3.1) |
| `cw_which` | `all` | Paznicul cartonașelor – Ce cartonașe contează: `all` = Toate cartonașele disponibile / `new` = Doar cartonașele apărute de la ultima verificare (3.3.1) |
| `cw_only` | oprit | Paznicul cartonașelor – Adună doar din jocurile cu cartonașe noi (3.3.1) |
| `cw_min` | 1 | Paznicul cartonașelor – Pornește doar de la atâtea cartonașe disponibile [1–100] (3.3.1) |
| `cw_busy` | `now` | Paznicul cartonașelor – Dacă rulează timpul de joc sau realizările: `now` = Pornește totuși cartonașele / `wait` = Așteaptă până termină (3.3.1) |
| `cw_refund` | pornit | Paznicul cartonașelor – Lasă în pace jocurile care mai pot fi rambursate (3.3.1) |
| `cw_desktop` | pornit | Paznicul cartonașelor – Mesaj pe acest PC (3.3.1) |
| `cw_phone` | pornit | Paznicul cartonașelor – Mesaj pe telefon (3.3.1) |
| `market_sell_enabled` | oprit | Permite vânzarea (mereu cu previzualizare și întrebare) (1.6.1) |
| `market_strategy` | cel mai mic | Regulă de preț: `lowest` la fel ca cea mai ieftină ofertă, `undercut` puțin sub cea mai ieftină ofertă, `median` mediana vânzărilor recente, `higher` cea mai mare dintre ofertă și mediană (1.6.1) |
| `market_undercut` | 1 | Mai ieftin cu (cenți) (1.6.1) |
| `market_adjust_percent` | 0 | Mărește sau micșorează prețul (%) (1.6.1) |
| `market_min_price` | 0.05 | Cel mai mic preț plătit de cumpărător (1.6.1) |
| `market_review_above` | 2 | Peste acest preț doar câte una (0 = oprit) (1.6.1) |
| `market_keep_copies` | 1 | Bucăți din fiecare obiect care rămân (1.6.1) |
| `market_keep_foil` | pornit | Nu vinde niciodată cartonașe înfoliate (1.6.1) |
| `market_kinds` | cartonaș | „Propune” alege: `card` Cartonaș, `foil` Cartonaș înfoliat, `booster` Pachet cu cartonașe, `background` Fundal, `emoticon` Emoticon, `gems` Geme, `other` Altele (1.6.1) |
| `market_exclude` | "" | Nu vinde niciodată obiecte din aceste jocuri (AppID-uri) (1.6.1) |
| `market_daily_items` | 50 | Cel mult atâtea bucăți pe zi (0 = fără limită) (1.6.1) |
| `market_daily_value` | 0 | Cel mult această sumă pe zi (0 = fără limită) (1.6.1) |
| `market_price_pause` | 4 | Pauză între prețuri (secunde) (1.6.1) |
| `market_sell_pause` | 10 | Pauză între vânzări (secunde) (1.6.1) |
| `market_sell_block` | 0 | Pauză mai lungă după atâtea obiecte (0 = niciodată) (3.2.5) |
| `market_sell_rest` | 5 | Durata acestei pauze (minute) (3.2.5) |
| `market_sell_waiting` | 0 | Așteaptă cât timp atâtea oferte sunt neconfirmate (0 = nu verifica) (3.2.5) |
| `market_sell_order` | `list` | Ordinea vânzării: `list` = ca în listă, `dear` = întâi cele mai scumpe, `cheap` = întâi cele mai ieftine, `game` = joc după joc (3.2.5) |
| `market_backoff_minutes` | 5 | Așteptare după „prea multe cereri” (minute) (1.6.1) |
| `market_price_hours` | 12 | Folosește un preț timp de (ore) (1.6.1) |
| `market_currency` | 3 | Moneda cât timp portofelul este necunoscut (1.6.1) |
| `market_destroy_enabled` | oprit | Permite geme, insigne și pachete cu cartonașe (nu se poate anula) (1.6.1) |
| `market_orders_with_prices` | oprit | „Ia prețurile” întreabă și cel mai mare ordin de cumpărare (1.8.9) |
| `market_order_min_percent` | 70 | Vinde către un ordin de cumpărare doar de la această parte din cea mai ieftină ofertă (%, 0 = mereu) (1.8.9) |
| `market_order_levels` | 1 | Câte trepte de preț ale ordinelor de cumpărare se folosesc (1.8.9) |
| `market_reprice_raise` | pornit | Prețurile noi pot fi și mai mari (1.8.9) |
| `market_reprice_max_drop` | 50 | Nu scădea niciodată un preț cu mai mult de (%) (1.8.9) |
| `market_reprice_min_change` | 1 | Lasă în pace schimbările mai mici de preț (cenți) (1.8.9) |
| `market_reprice_min_days` | 0 | Doar oferte vechi de cel puțin atâtea zile (1.8.9) |
| `market_booster_keep` | 0 | Pachete din fiecare joc care rămân închise (1.8.9) |
| `market_booster_gems_keep` | 0 | Geme care se păstrează (1.8.9) |
| `market_booster_untradable` | oprit | Folosește și geme care dau un pachet neschimbabil (1.8.9) |
| `market_booster_max` | 10 | Cel mult atâtea pachete făcute dintr-o dată (0 = fără limită) (1.8.9) |
| `market_trade_bot` | pornit | Arată cartonașele lipsă la botul de schimb (SteamCardExchange) (1.9.1) |
| `market_trade_filter` | toate | Lista de insigne arată: `all` toate insignele, `some` doar cele cu cartonașe la botul de schimb, `complete` doar dacă botul de schimb are toate cartonașele lipsă (1.9.1) |
| `market_trade_max_missing` | 0 | Cu acest filtru: cartonașe lipsă, cel mult (0 = oricâte) (1.9.1) |
| `market_trade_max_credits` | 0 | Cu acest filtru: credite pe cartonaș, cel mult (0 = oricât) (1.9.1) |
| `market_trade_auto` | oprit | Întreabă botul de schimb de fiecare dată când se încarcă insignele (1.9.1) |
| `market_trade_details` | pornit | „Cartonașe lipsă” citește și pagina acelui joc la botul de schimb (1.9.1) |
| `market_trade_hours` | 6 | Folosește stocul botului de schimb timp de (ore) (1.9.1) |
| `inventory_filter` | {} | Filtru (1.9.3) |
| `inventory_protect` | [] | Protejează / anulează protecția (1.9.3) |
| `inventory_kinds` | card, foil, booster, background, emoticon, other | „Vinde tot” include (1.9.3) |
| `inventory_keep_copies` | 0 | Bucăți din fiecare obiect care rămân (1.9.3) |
| `inventory_keep_foil` | oprit | Nu vinde niciodată cartonașe înfoliate (1.9.3) |
| `inventory_min_price` | 0.03 | Cel mai mic preț plătit de cumpărător (1.9.3) |
| `inventory_review_above` | 2.0 | Peste acest preț doar câte una (0 = oprit) (1.9.3) |
| `inventory_daily_items` | 0 | Cel mult atâtea bucăți pe zi (0 = fără limită) (1.9.3) |
| `inventory_daily_value` | 0.0 | Cel mult această sumă pe zi (0 = fără limită) (1.9.3) |
| `inventory_fresh_hours` | 6 | Înainte de vânzare, întreabă din nou prețurile mai vechi de (ore) (1.9.3) |
| `inventory_autoload` | pornit | Încarcă inventarul când se deschide această pagină (1.9.3) |
| `inventory_autoprice` | oprit | Ia prețurile imediat după încărcare (1.9.3) |
| `inventory_skip_games` | "" | Nu încărca inventarele acestor jocuri (AppID-uri) (1.9.3) |
| `inventory_load_pause` | 3.0 | Pauză între două inventare (secunde) (1.9.3) |
| `inventory_double` | market | Dublu clic (1.9.3) |
| `inventory_columns` | name, game, kind, count, net, total, state | Coloane (1.9.3) |
| `inventory_old_prices` | pornit | Arată în continuare prețurile vechi (gri) până sunt altele noi (2.3.8) |
| `inventory_worth` | pornit | Notează o dată pe zi cât valorează inventarul (2.3.8) |
| `inventory_history_auto` | oprit | Încarcă istoricul de preț împreună cu prețurile (încă o întrebare pe obiect) (2.3.8) |
| `inventory_update_days` | 1 | Obiectele mele (conținut și prețuri) (2.4.4) |
| `inventory_history_hours` | 168 | Cere din nou un istoric de preț după (ore) (2.3.8) |
| `inventory_history_days` | 0 | Zile de istoric păstrate pe obiect (0 = tot) (2.3.8) |
| `inventory_log_keep` | oprit | Cât timp se păstrează (2.4.0) |
| `inventory_log_own_days` | 60 | Număr propriu de zile (înregistrările mai vechi se șterg) (2.4.0) |
| `inventory_log_counts` | pornit | Notează când se schimbă numărul de bucăți (2.4.0) |
| `inventory_log_prices` | pornit | Notează când se schimbă prețul (2.4.0) |
| `inventory_log_step` | modificare | Cât de atent se urmăresc prețurile (2.4.0) |
| `inventory_log_auto_hours` | 24 | Citește singur inventarul la fiecare … ore (0 = doar când apeși Încarcă) (2.4.0) |
| `inventory_log_auto_prices` | oprit | Întreabă atunci și prețurile (o întrebare pe obiect) (2.4.0) |
| `inventory_log_items` | {} | Păstrează acest obiect (2.4.0) |
| `wishlist_check_hours` / `wishlist_min_discount` / `wishlist_max_price` / `wishlist_country` | 0 / 50 / 0 / auto | alarmă de oferte |
| `wp_scope` | `all` | Listă de dorințe și alarmă de oferte – Anunță-mă despre: `all` = toate jocurile de pe lista de dorințe / `own` = doar jocurile cu preț dorit propriu (3.3.3) |
| `wp_low` | `off` | Listă de dorințe și alarmă de oferte – Toate jocurile: și la cel mai mic preț: `off` = nu / `match` = când este atins / `new` = doar când este depășit în jos (3.3.3) |
| `wp_ends` | 0 | Listă de dorințe și alarmă de oferte – Amintește-mi cu … ore înainte să se termine o ofertă (0 = nu) [0–168] (3.3.3) |
| `wp_desktop` | pornit | Listă de dorințe și alarmă de oferte – Mesaj pe acest PC (3.3.3) |
| `wp_phone` | pornit | Listă de dorințe și alarmă de oferte – Mesaj pe telefon (3.3.3) |
| `savegame_dir` / `savegame_keep` | folder de date / 10 | salvări |
| `asv_on` | oprit | Copiază automat salvările – Fă o copie după joc (3.3.4) |
| `asv_keep` | 5 | Copiază automat salvările – Copii automate pe joc (0 = toate) [0–999] (3.3.4) |
| `asv_scope` | `all` | Copiază automat salvările – Ce jocuri: `all` = Tot ce joc / `only` = Doar cele din listă / `except` = Toate, în afară de cele din listă (3.3.4) |
| `asv_games` | `[]` | Copiază automat salvările – Lista jocurilor (AppID-uri) (3.3.4) |
| `asv_wait` | 20 | Copiază automat salvările – Secunde de așteptare după ce s-a închis jocul [5–600] (3.3.4) |
| `asv_start` | oprit | Copiază automat salvările – Fă o copie și când pornește un joc (3.3.4) |
| `asv_every` | 0 | Copiază automat salvările – Și în timpul jocului, la fiecare … minute (0 = nu) [0–240] (3.3.4) |
| `asv_min` | 0 | Copiază automat salvările – Abia după cel puțin … minute de joc [0–120] (3.3.4) |
| `asv_days` | 0 | Copiază automat salvările – Șterge copiile automate după … zile (0 = niciodată) [0–3650] (3.3.4) |
| `asv_max_mb` | 500 | Copiază automat salvările – Lasă deoparte jocurile cu salvări peste … MB [1–100000] (3.3.4) |
| `asv_total_mb` | 0 | Copiază automat salvările – Loc pentru toate copiile automate la un loc, în MB (0 = fără limită) [0–10000000] (3.3.4) |
| `asv_tell` | `trouble` | Copiază automat salvările – Mesaje despre copiile automate: `trouble` = Doar când ceva nu a mers bine / `all` = După fiecare copie / `none` = Niciodată (3.3.4) |
| `asv_desktop` | pornit | Copiază automat salvările – Mesaj pe acest PC (3.3.4) |
| `asv_phone` | pornit | Copiază automat salvările – Mesaj pe telefon (3.3.4) |
| `lv_on` | oprit | Nivel Steam – Verifică regulat nivelul meu (3.3.5) |
| `lv_hours` | 12 | Nivel Steam – Verifică la fiecare (ore) [1–168] (3.3.5) |
| `lv_goal` | `next` | Nivel Steam – Obiectiv: `next` = Următorul nivel / `ten` = Următoarea zece rotundă (vitrină nouă) / `own` = Un nivel ales de mine (3.3.5) |
| `lv_own` | 100 | Nivel Steam – Obiectivul meu: nivel [1–5000] (3.3.5) |
| `lv_badge` | 5 | Nivel Steam – Fă insigne până la acest nivel [1–5] (3.3.5) |
| `lv_foil` | oprit | Nivel Steam – Și insigne înfoliate (scumpe) (3.3.5) |
| `lv_skip_drops` | pornit | Nivel Steam – Lasă deoparte jocurile din care mai cad cartonașe gratuite (3.3.5) |
| `lv_step` | 0 | Nivel Steam – Cel mult pentru un nivel de insignă (0 = fără limită) [0–1000] (3.3.5) |
| `lv_budget` | 0 | Nivel Steam – Cel mult în total (0 = fără limită) [0–100000] (3.3.5) |
| `lv_sets` | 10 | Nivel Steam – Calculează atâtea seturi dintr-o dată [1–200] (3.3.5) |
| `lv_tell` | `up` | Nivel Steam – Spune-mi: `up` = La fiecare nivel nou / `goal` = Doar când obiectivul meu este atins / `none` = Niciodată (3.3.5) |
| `lv_desktop` | pornit | Nivel Steam – Mesaj pe acest PC (3.3.5) |
| `lv_phone` | pornit | Nivel Steam – Mesaj pe telefon (3.3.5) |
| `sc_on` | oprit | Verificare Steam – Verifică Steam regulat (3.3.7) |
| `sc_tell` | `changed` | Verificare Steam – Anunță-mă despre: `changed` = Doar când Steam a schimbat ceva / `all` = Și pentru o autentificare expirată, o cheie greșită sau o defecțiune / `none` = Niciodată (3.3.7) |
| `sc_hours` | 24 | Verificare Steam – Verifică la fiecare (ore) [1–336] (3.3.7) |
| `sc_sure` | 2 | Verificare Steam – Anunță abia după atâtea verificări la rând [1–5] (3.3.7) |
| `sc_well` | pornit | Verificare Steam – Spune și când funcționează din nou (3.3.7) |
| `sc_pause` | 1 | Verificare Steam – Pauză între două întrebări (secunde) [0.5–30] (3.3.7) |
| `sc_slow` | 10 | Verificare Steam – Un răspuns contează ca lent de la (secunde, 0 = niciodată) [0–60] (3.3.7) |
| `sc_probes` | `all` | Verificare Steam – Ce să fie întrebat la Steam: `price` = Prețuri din magazin / `dlcs` = DLC-urile unui joc (3.4.9) / `details` = Detaliile unui joc / `page` = Pagina din magazin a unui joc / `search` = Căutarea jocurilor gratuite / `tags` = Numele etichetelor / `rare` = Cât de rare sunt realizările / `sets` = Lista de realizări cu seturile ei / `news` = Noutățile unui joc / `players` = Câți joacă un joc (3.5.2) / `mods` = Versiuni ale modurilor din Atelier (3.5.9) / `servers` = Lista serverelor Steam / `market` = Prețuri de pe piață / `library` = Jocurile tale și orele lor / `counts` = Realizările tale pe joc / `trophies` = Cât de rare sunt realizările tale (3.4.3) / `level` = Nivelul și insignele tale / `profile` = Profilul tău / `wishes` = Lista ta de dorințe / `friends` = Lista ta de prieteni / `owned` = Ce are contul tău / `licences` = Licențele tale / `history` = Istoricul tău de cumpărături / `cloud` = Fișiere în Steam Cloud (3.5.3) / `badges` = Pagina ta de insigne cu cartonașele care mai cad / `inventory` = Inventarul tău / `wallet` = Moneda și taxele portofelului tău / `listings` = Ofertele tale de pe piață / `boosters` = Pagina pentru crearea pachetelor cu cartonașe / `family` = Familia ta Steam / `devices` = Dispozitive autentificate la Steam (3.3.7) |
| `sc_desktop` | pornit | Verificare Steam – Mesaj pe acest PC (3.3.7) |
| `sc_phone` | pornit | Verificare Steam – Mesaj pe telefon (3.3.7) |
| `ssg_on` | oprit | Copiază automat capturile de ecran – Copiază automat capturile noi (3.3.8) |
| `ssg_dir` | `""` | Copiază automat capturile de ecran – Folderul pentru copii. Gol = „Steam-Screenshots” în imaginile tale. Dacă alegi un folder pe care cloudul tău îl sincronizează, de exemplu Proton Drive sau OneDrive, imaginile ajung singure acolo. (3.3.8) |
| `ssg_layout` | `game` | Copiază automat capturile de ecran – Cum se sortează copiile: `game` = Un folder pentru fiecare joc / `game_year` = Joc, apoi an / `year_game` = An, apoi joc / `month` = Un folder pe lună / `flat` = Toate într-un folder (3.3.8) |
| `ssg_scope` | `all` | Copiază automat capturile de ecran – Ce jocuri: `all` = Tot ce joc / `only` = Doar cele din listă / `except` = Toate, în afară de cele din listă (3.3.8) |
| `ssg_games` | `[]` | Copiază automat capturile de ecran – Lista jocurilor (AppID-uri) (3.3.8) |
| `ssg_play` | pornit | Copiază automat capturile de ecran – Verifică atunci când termin de jucat (3.3.8) |
| `ssg_wait` | 10 | Copiază automat capturile de ecran – Secunde de așteptare după ce s-a închis jocul [5–600] (3.3.8) |
| `ssg_every` | 60 | Copiază automat capturile de ecran – Verifică și la fiecare … minute (0 = nu) [0–1440] (3.3.8) |
| `ssg_start` | pornit | Copiază automat capturile de ecran – Verifică și după pornirea programului (3.3.8) |
| `ssg_past` | pornit | Copiază automat capturile de ecran – Copiază și imaginile mai vechi (3.3.8) |
| `ssg_readable` | pornit | Copiază automat capturile de ecran – Denumește fișierele după joc și dată (3.3.8) |
| `ssg_hidden` | oprit | Copiază automat capturile de ecran – Copiază și imaginile jocurilor ascunse (3.3.8) |
| `ssg_accounts` | oprit | Copiază automat capturile de ecran – Imaginile tuturor conturilor Steam de pe acest PC (3.3.8) |
| `ssg_free_mb` | 1000 | Copiază automat capturile de ecran – Lasă liberi cel puțin … MB pe unitate (0 = nu verifica) [0–1000000] (3.3.8) |
| `ssg_tell` | `trouble` | Copiază automat capturile de ecran – Mesaje despre capturile copiate: `trouble` = Doar când ceva nu a mers bine / `all` = De fiecare dată când s-a copiat ceva / `none` = Niciodată (3.3.8) |
| `ssg_desktop` | pornit | Copiază automat capturile de ecran – Mesaj pe acest PC (3.3.8) |
| `ssg_phone` | pornit | Copiază automat capturile de ecran – Mesaj pe telefon (3.3.8) |
| `room_on` | oprit | Fă loc pe unitățile pline – Urmărește unitățile și spune-mi când una este aproape plină (3.4.0) |
| `room_mode` | `gb` | Fă loc pe unitățile pline – O unitate contează ca aproape plină: `gb` = sub un număr de GB / `percent` = sub o parte din unitate (3.4.0) |
| `room_gb` | 50 | Fă loc pe unitățile pline – Spune-mi sub … GB liberi [1–100000] (3.4.0) |
| `room_percent` | 10 | Fă loc pe unitățile pline – Spune-mi sub … la sută liber [1–90] (3.4.0) |
| `room_goal` | 100 | Fă loc pe unitățile pline – La final ar trebui să fie liberi atâția GB [1–100000]. Programul marchează doar atâtea jocuri câte sunt necesare. Pe unitățile mici cere cel mult 90 la sută. (3.4.0) |
| `room_order` | `mix` | Fă loc pe unitățile pline – Propune întâi: `mix` = Mari și nejucate de mult / `old` = Nejucate de cel mai mult timp / `size` = Cele mai mari / `hours` = Cele cu cele mai puține ore proprii (3.4.0) |
| `room_real` | pornit | Fă loc pe unitățile pline – Scade întâi idle-ul meu. Se pot scădea doar rulările notate de acest program. Fără asta, un joc ținut ieri în idle contează ca jucat ieri. (3.4.0) |
| `room_rest` | 90 | Fă loc pe unitățile pline – Jocurile jucate cu adevărat în ultimele … zile rămân (0 = nu contează) [0–3650] (3.4.0) |
| `room_fresh` | 14 | Fă loc pe unitățile pline – Jocurile neîncercate rămân … zile după instalare sau actualizare [0–365] (3.4.0) |
| `room_hours` | 0 | Fă loc pe unitățile pline – Jocurile cu … ore proprii sau mai mult rămân (0 = nu contează) [0–100000] (3.4.0) |
| `room_min_mb` | 1000 | Fă loc pe unitățile pline – Nu propune jocuri sub … MB [0–1000000] (3.4.0) |
| `room_leftovers` | pornit | Fă loc pe unitățile pline – Numără întâi ce a uitat Steam. Cache de shadere, fișiere din Atelier și descărcări ale jocurilor care nu mai sunt instalate. Ajung în coșul de reciclare prin „Resturi”, apoi trebuie să plece mai puține jocuri. (3.4.0) |
| `room_never` | `[]` | Fă loc pe unitățile pline – Nu propune niciodată aceste jocuri. AppID-uri separate prin virgulă. Lista din fereastră și aplicația de telefon au un buton pentru asta. (3.4.0) |
| `room_skip` | `""` | Fă loc pe unitățile pline – Lasă în pace aceste unități. De exemplu D: sau /media/games, mai multe separate prin punct și virgulă. (3.4.0) |
| `room_every` | 60 | Fă loc pe unitățile pline – Verifică la fiecare … minute [5–1440] (3.4.0) |
| `room_again` | 7 | Fă loc pe unitățile pline – Amintește-mi din nou după … zile (0 = doar o dată) [0–365] (3.4.0) |
| `room_desktop` | pornit | Fă loc pe unitățile pline – Mesaj pe acest PC (3.4.0) |
| `room_phone` | pornit | Fă loc pe unitățile pline – Mesaj pe telefon (3.4.0) |
| `diary_on` | pornit | Jurnal de joc – Ține jurnalul (3.4.1) |
| `diary_min` | 3 | Jurnal de joc – Sesiunile mai scurte nu contează (minute) [0–120] (3.4.1) |
| `diary_gap` | 10 | Jurnal de joc – O pauză de până la … minute ține de aceeași sesiune [0–240]. Pentru o repornire sau o cădere. Pauza însăși nu este socotită ca joc. (3.4.1) |
| `diary_break` | 0 | Jurnal de joc – Amintește-mi de o pauză după … minute (0 = niciodată) [0–1440] (3.4.1) |
| `diary_limit` | 0 | Jurnal de joc – Anunță-mă când am jucat … minute într-o zi (0 = niciodată) [0–1440] (3.4.1) |
| `diary_report` | `none` | Jurnal de joc – Trimite un rezumat: `none` = Niciodată / `week` = În fiecare săptămână, luni / `month` = În fiecare lună, pe întâi (3.4.1) |
| `diary_max` | 24 | Jurnal de joc – Sesiunile mai lungi nu contează (ore) [0–168]. Cineva a uitat să închidă jocul. 0 = contează orice sesiune. (3.4.1) |
| `diary_day` | 0 | Jurnal de joc – O zi începe la ora … [0–12]. Cu 5, o noapte de joc până la patru ține de seara dinainte. (3.4.1) |
| `diary_never` | `[]` | Jurnal de joc – Nu în jurnal. AppID-uri separate prin virgule: de exemplu programe din Steam care rulează toată ziua. (3.4.1) |
| `diary_keep` | 0 | Jurnal de joc – Uită sesiunile după … zile [0–36500]. 0 = păstrează-le pentru totdeauna. Ce este uitat nu mai poate fi adus înapoi. (3.4.1) |
| `diary_break_again` | 30 | Jurnal de joc – … și din nou la fiecare … minute (0 = doar o dată) [0–1440] (3.4.1) |
| `diary_hour` | 9 | Jurnal de joc – Rezumatul nu mai devreme de ora [0–23] (3.4.1) |
| `diary_desktop` | pornit | Jurnal de joc – Mesaj pe acest PC (3.4.1) |
| `diary_phone` | pornit | Jurnal de joc – Mesaj pe telefon (3.4.1) |
| `trophy_own` | oprit | Vitrină cu trofee – Doar jocuri fără ajutorul acestui program. Lasă deoparte orice joc în care a rulat vreodată modul realizări sau pe care l-a terminat, atât cât își amintește acest program. (3.4.3) |
| `trophy_on` | oprit | Vitrină cu trofee – Caută singur altele noi (3.4.3) |
| `trophy_hours` | 24 | Vitrină cu trofee – Verifică la fiecare … ore [1–336] (3.4.3) |
| `trophy_tell` | `none` | Vitrină cu trofee – Spune-mi când a venit una rară: `none` = Niciodată / `own` = Doar jocuri fără ajutorul acestui program / `all` = Toate jocurile (3.4.3) |
| `trophy_rare` | 5 | Vitrină cu trofee – Rară pentru un mesaj: până la … % din jucători [0.1–50] (3.4.3) |
| `trophy_secret` | pornit | Vitrină cu trofee – Arată textul realizărilor ascunse (3.4.3) |
| `trophy_zero` | pornit | Vitrină cu trofee – Numără realizările la 0,0 %. Steam scrie 0,0 % și când o realizare este nou-nouță sau numerele ei sunt stricate. (3.4.3) |
| `trophy_per_game` | 0 | Vitrină cu trofee – Cel mult … din fiecare joc în listă [0–50]. 0 = cele mai rare 50 din fiecare joc. Totalurile le numără mereu pe toate. (3.4.3) |
| `trophy_most` | 0 | Vitrină cu trofee – Lasă deoparte jocurile cu peste … realizări [0–10000]. 0 = fără limită. Unele jocuri dau mii de realizări pentru nimic. (3.4.3) |
| `trophy_skip` | `[]` | Vitrină cu trofee – Lasă deoparte aceste jocuri. AppID-uri separate prin virgulă. Nu contează nici în listă, nici în totaluri. (3.4.3) |
| `trophy_days` | 30 | Vitrină cu trofee – Citește din nou procentele după … zile [1–365]. Între timp se întreabă doar despre jocurile cu realizări noi. Asta îi scutește pe Steam și pe tine de multă așteptare într-o bibliotecă mare. (3.4.3) |
| `trophy_batch` | 50 | Vitrină cu trofee – Jocuri pe întrebare către Steam [5–100] (3.4.3) |
| `trophy_pause` | 1 | Vitrină cu trofee – Pauză între două întrebări, secunde [0.5–30] (3.4.3) |
| `trophy_desktop` | pornit | Vitrină cu trofee – Mesaj pe acest PC (3.4.3) |
| `trophy_phone` | pornit | Vitrină cu trofee – Mesaj pe telefon (3.4.3) |
| `pile_on` | pornit | Mormanul rușinii – Ține mormanul sub observație. Verifică de câteva ori pe zi și notează o dată pe zi cât de mare este mormanul, pentru grafic și mesaje. La Steam nu se întreabă nimic pentru asta. (3.4.4) |
| `pile_touch` | 15 | Mormanul rușinii – Jucat cu adevărat mai puțin de … minute = niciodată atins [0–600] (3.4.4) |
| `pile_rest` | 60 | Mormanul rușinii – Lăsat baltă după … zile fără joc [1–3650] (3.4.4) |
| `pile_time` | `main` | Mormanul rușinii – Ce timp de parcurgere contează: `main` = Povestea (recomandat) / `extra` = Povestea cu extra / `full` = Tot (100 %). Dacă lipsește, este folosit cel mai apropiat. Timpii tăi au mereu întâietate. (3.4.4) |
| `pile_done` | 100 | Mormanul rușinii – Terminat de la … % din timpul de parcurgere [10–500]. Steam nu spune dacă ai văzut genericul de final, așa că ne descurcăm cu orele. Dacă un joc este greșit, setează-l manual în listă. (3.4.4) |
| `pile_full` | pornit | Mormanul rușinii – Toate realizările = stăpânit. Doar dacă le-ai deblocat tu. Jocurile în care acest program a deblocat realizări nu contează, nici cele pe care nu le-ai jucat niciodată. (3.4.4) |
| `pile_guess` | 0 | Mormanul rușinii – Jocuri fără timp cunoscut: presupune … ore (0 = lasă deschis) [0–1000]. Se folosește pentru timpul rămas și pentru „terminat”. Astfel de timpi sunt marcați cu ~. (3.4.4) |
| `pile_igdb` | pornit | Mormanul rușinii – Întreabă IGDB de timpii lipsă. Doar cu propria ta cheie IGDB gratuită, aceeași ca pentru timpii de parcurgere din bibliotecă. Fără ea contează doar timpii salvați și cei proprii. (3.4.4) |
| `pile_going` | pornit | Mormanul rușinii – Jocurile pe care le joc acum sunt și ele în morman (3.4.4) |
| `pile_free` | oprit | Mormanul rușinii – Numără și jocurile gratuite (3.4.4) |
| `pile_family` | oprit | Mormanul rușinii – Numără și jocurile împrumutate din familia Steam (3.4.4) |
| `pile_never` | `[]` | Mormanul rușinii – Nu în morman. AppID-uri separate prin virgulă: de exemplu benchmarkuri și instrumente. (3.4.4) |
| `pile_order` | `near` | Mormanul rușinii – Ce să termini în continuare: `near` = Întâi cele mai avansate / `short` = Întâi cel mai puțin timp rămas / `old` = Întâi cele care așteaptă de cel mai mult timp / `long` = Întâi cel mai mult timp rămas (3.4.4) |
| `pile_next_max` | 0 | Mormanul rușinii – Propune doar jocuri cu cel mult … ore rămase (0 = oricâte) [0–10000] (3.4.4) |
| `pile_pace` | 0 | Mormanul rușinii – Joc … ore pe săptămână (0 = calculează) [0–168]. Calculat din jurnalul tău de joc sau, cât jurnalul este încă tânăr, din ultimele două săptămâni de la Steam. Idle nu înseamnă joc. (3.4.4) |
| `pile_pace_days` | 30 | Mormanul rușinii – Calculează din ultimele … zile [7–365] (3.4.4) |
| `pile_cheer` | oprit | Mormanul rușinii – Spune-mi când am terminat un joc (3.4.4) |
| `pile_report` | `none` | Mormanul rușinii – Trimite un rezumat: `none` = Niciodată / `week` = În fiecare săptămână, luni / `month` = În fiecare lună, pe întâi (3.4.4) |
| `pile_hour` | 9 | Mormanul rușinii – Rezumatul nu mai devreme de ora [0–23] (3.4.4) |
| `pile_desktop` | pornit | Mormanul rușinii – Mesaj pe acest PC (3.4.4) |
| `pile_phone` | pornit | Mormanul rușinii – Mesaj pe telefon (3.4.4) |
| `gone_on` | pornit | Nu mai sunt de vânzare – Urmărește singur magazinul. Doar așa se știe ziua în care dispare un joc. Costă o întrebare către Steam la fiecare 200 de jocuri, fără cheie și fără autentificare. (3.4.7) |
| `gone_tell` | `none` | Nu mai sunt de vânzare – Trimite un mesaj: `none` = Niciodată / `gone` = Când dispare un joc / `both` = Când dispare sau revine unul (3.4.7) |
| `gone_order` | `newest` | Nu mai sunt de vânzare – Ordinea listei: `newest` = Întâi cele dispărute ultimele / `name` = După nume / `hours` = Întâi cele mai jucate (3.4.7) |
| `gone_wishes` | oprit | Nu mai sunt de vânzare – Urmărește și lista mea de dorințe. Ce dispare de acolo nu mai poți cumpăra deloc de la Steam. Astfel de jocuri sunt marcate în listă cu o inimă. (3.4.7) |
| `gone_elsewhere` | pornit | Nu mai sunt de vânzare – Verifică dacă se mai vinde în altă țară. Întreabă magazinul din SUA despre jocurile lipsă (în SUA, pe cel britanic). Ce se vinde acolo apare ca „nu în țara ta”. Țara ta este cea setată pentru lista de dorințe. (3.4.7) |
| `gone_apps` / `gone_tools` | oprit / oprit | Nu mai sunt de vânzare – Și programe / Și instrumente (4.0.6) |
| `gone_demos` | oprit | Nu mai sunt de vânzare – Și demo-uri și versiuni de test. Ele nu au fost niciodată de vânzare separat. Când pagina din magazin a dispărut, doar numele spune ce era, de exemplu „Playtest” sau „Demo”. (4.0.6) |
| `gone_family` | oprit | Nu mai sunt de vânzare – Numără și jocurile împrumutate din familia Steam (3.4.7) |
| `gone_sure` | 12 | Nu mai sunt de vânzare – Verifică a doua oară după … ore înainte să conteze [0–72]. Magazinul Steam mai are câte o zi proastă. 0 = prima verificare contează. (3.4.7) |
| `gone_hours` | 24 | Nu mai sunt de vânzare – Verifică la fiecare … ore [6–336] (3.4.7) |
| `gone_batch` | 200 | Nu mai sunt de vânzare – Jocuri pe întrebare către Steam [20–200] (3.4.7) |
| `gone_pause` | 2 | Nu mai sunt de vânzare – Pauză între două întrebări, secunde [0.5–30] (3.4.7) |
| `gone_skip` | `[]` | Nu mai sunt de vânzare – Lasă deoparte aceste jocuri. AppID-uri separate prin virgulă. Nu contează nici în listă, nici în totaluri. (3.4.7) |
| `gone_desktop` | pornit | Nu mai sunt de vânzare – Mesaj pe acest PC (3.4.7) |
| `gone_phone` | pornit | Nu mai sunt de vânzare – Mesaj pe telefon (3.4.7) |
| `addon_on` | pornit | DLC-urile jocurilor tale – Ține singur prețurile la zi. O interogare către Steam la fiecare 200 de jocuri și la fiecare 200 de DLC-uri, fără cheie sau autentificare. (3.4.9) |
| `addon_tell` | `none` | DLC-urile jocurilor tale – Trimite un mesaj: `none` = Niciodată / `sale` = Când un DLC lipsă e la ofertă / `new` = Când apare un DLC nou / `both` = Ambele (3.4.9) |
| `addon_cut` | 50 | DLC-urile jocurilor tale – De la această reducere în % [1–100] (3.4.9) |
| `addon_max` | 0 | DLC-urile jocurilor tale – Doar până la acest preț (0 = oricât) [0–1000]. În moneda magazinului tău. Contează doar pentru mesaje, lista arată mereu totul. (3.4.9) |
| `addon_order` | `cut` | DLC-urile jocurilor tale – Ordinea listei: `cut` = Întâi cea mai mare reducere / `price` = Întâi cele mai ieftine / `name` = După nume / `game` = După joc / `newest` = Întâi cele mai noi (3.4.9) |
| `addon_games_order` | `near` | DLC-urile jocurilor tale – Ordinea jocurilor: `near` = Întâi unde lipsește cel mai puțin / `cost` = Întâi cel mai ieftin de completat / `name` = După nume / `hours` = Întâi cele mai jucate (3.4.9) |
| `addon_music` | pornit | DLC-urile jocurilor tale – Numără și coloanele sonore (3.4.9) |
| `addon_soon` | oprit | DLC-urile jocurilor tale – Arată și DLC-urile anunțate (3.4.9) |
| `addon_off` | oprit | DLC-urile jocurilor tale – Arată DLC-urile care nu pot fi cumpărate. Nu sunt considerate niciodată lipsă, pentru că nimeni nu ar putea completa un joc așa. (3.4.9) |
| `addon_family` | oprit | DLC-urile jocurilor tale – Numără și jocurile împrumutate din familia Steam (3.4.9) |
| `addon_played` | 0 | DLC-urile jocurilor tale – Doar jocuri cu cel puțin … ore [0–10000] (3.4.9) |
| `addon_hours` | 24 | DLC-urile jocurilor tale – Verifică la fiecare … ore [6–336] (3.4.9) |
| `addon_days` | 7 | DLC-urile jocurilor tale – Caută DLC-uri noi la fiecare … zile [1–90] (3.4.9) |
| `addon_batch` | 200 | DLC-urile jocurilor tale – Jocuri pe întrebare către Steam [20–200] (3.4.9) |
| `addon_pause` | 2 | DLC-urile jocurilor tale – Pauză între două întrebări, secunde [0.5–30] (3.4.9) |
| `addon_skip` | `[]` | DLC-urile jocurilor tale – Lasă deoparte aceste jocuri. AppID-uri de jocuri sau DLC-uri separate, cu virgule între ele. Nu contează nici în listă, nici în sume. (3.4.9) |
| `addon_desktop` | pornit | DLC-urile jocurilor tale – Mesaj pe acest PC (3.4.9) |
| `addon_phone` | pornit | DLC-urile jocurilor tale – Mesaj pe telefon (3.4.9) |
| `lo_on` | pornit | Opțiuni de lansare – Verifică singur. Citește doar acel fișier de pe acest PC. La Steam nu se întreabă nimic. (3.5.0) |
| `lo_auto` | pornit | Opțiuni de lansare – Scrie modificările de îndată ce Steam este închis. Oprit: așteaptă până apeși „Scrie acum”. Steam nu este închis niciodată pentru asta. (3.5.0) |
| `lo_notice` | pornit | Opțiuni de lansare – Notează ce se schimbă în afara acestui program. Fără asta nu se poate aduce înapoi nimic din ce a uitat Steam. (3.5.0) |
| `lo_order` | `name` | Opțiuni de lansare – Ordinea listei: `name` = După nume / `hours` = Întâi cele mai jucate / `changed` = Întâi cele modificate ultimele (3.5.0) |
| `lo_minutes` | 60 | Opțiuni de lansare – Verifică la fiecare … minute [5–1440] (3.5.0) |
| `lo_wait` | 10 | Opțiuni de lansare – Așteaptă … secunde după ce s-a închis Steam [0–120] (3.5.0) |
| `lo_hints` | pornit | Opțiuni de lansare – Spune ce pare o scăpare. O ghilimea deschisă, un cuvânt dublat, %command% lipsă. Sunt doar indicii: ce înțelege un joc știe doar el. (3.5.0) |
| `lo_tools` | oprit | Opțiuni de lansare – Și ce nu este în biblioteca ta. Jocurile rambursate și instrumentele își lasă adesea în urmă opțiunile de lansare. Steam le spune aici doar numărul. (3.5.0) |
| `lo_keep` | 365 | Opțiuni de lansare – Păstrează modificările … zile (0 = pentru totdeauna) [0–3650] (3.5.0) |
| `lo_backups` | 10 | Opțiuni de lansare – Copii ale fișierului Steam [1–50]. Se face una înainte de fiecare scriere. Cea mai veche dispare când sunt mai multe. (3.5.0) |
| `lo_desktop` | pornit | Opțiuni de lansare – Mesaj pe acest PC (3.5.0) |
| `lo_templates` | `["-novid -nojoy", "-windowed -noborder", "gamemoderun %command%"]` | Opțiuni de lansare – Salvează ca șablon (3.5.0) |
| `players_on` | pornit | Număr de jucători – Verifică singur. Steam răspunde pentru un joc la fiecare întrebare. De aceea o bibliotecă mare este întrebată în porții, de-a lungul zilei, fără cheie și fără autentificare. (3.5.2) |
| `players_hours` | 24 | Număr de jucători – Verifică la fiecare … ore [3–336] (3.5.2) |
| `players_tell` | `none` | Număr de jucători – Trimite un mesaj: `none` = Niciodată / `wake` = Când se trezește un joc / `fall` = Când adoarme un joc / `both` = Ambele (3.5.2) |
| `players_order` | `most` | Număr de jucători – Ordinea listei: `most` = Întâi cei mai mulți jucători / `least` = Întâi cei mai puțini jucători / `change` = Întâi cea mai mare diferență / `name` = După nume / `hours` = Întâi cele mai jucate (3.5.2) |
| `players_tiny` | 20 | Număr de jucători – Aproape nimeni: mai puțin de … jucători [2–1000] (3.5.2) |
| `players_big` | 10000 | Număr de jucători – Aglomerat: de la … jucători [100–1000000] (3.5.2) |
| `players_rise` | 200 | Număr de jucători – Se trezește: cu cel puțin … % mai mulți decât de obicei [20–5000] (3.5.2) |
| `players_fall` | 70 | Număr de jucători – Adoarme: cu cel puțin … % mai puțini decât de obicei [20–95] (3.5.2) |
| `players_least` | 50 | Număr de jucători – … și cu cel puțin atâția jucători [1–100000]. Altfel, de la un jucător la patru ar fi o năvală de 300 %. (3.5.2) |
| `players_days` | 14 | Număr de jucători – Obișnuit este mijlocul ultimelor … zile [3–60]. Programul are nevoie de trei zile proprii înainte să poată spune ce este obișnuit pentru un joc. (3.5.2) |
| `players_sure` | 3 | Număr de jucători – Contează doar dacă este la fel și după … ore [0–72]. La patru dimineața orice joc este liniștit. 0 = prima verificare contează. (3.5.2) |
| `players_played` | oprit | Număr de jucători – Doar jocuri pe care le-am jucat (3.5.2) |
| `players_apps` / `players_tools` / `players_demos` | oprit / oprit / oprit | Număr de jucători – Și programe / Și instrumente / Și demo-uri (4.0.6) |
| `players_family` | pornit | Număr de jucători – Numără și jocurile împrumutate din familia Steam (3.5.2) |
| `players_skip` | `[]` | Număr de jucători – Lasă deoparte aceste jocuri. AppID-uri separate prin virgulă. Nu contează nici în listă, nici în totaluri. (3.5.2) |
| `players_batch` | 200 | Număr de jucători – Jocuri pe verificare [20–2000]. O verificare automată întreabă de atâtea jocuri, următoarele urmează după 15 minute. Butonul întreabă de toate. (3.5.2) |
| `players_pause` | 1.5 | Număr de jucători – Pauză între două întrebări, secunde [0.5–30] (3.5.2) |
| `players_keep` | 60 | Număr de jucători – Păstrează cifrele fiecărei zile … zile [7–365] (3.5.2) |
| `players_desktop` | pornit | Număr de jucători – Mesaj pe acest PC (3.5.2) |
| `players_phone` | pornit | Număr de jucători – Mesaj pe telefon (3.5.2) |
| `cl_on` | pornit | Salvări în Steam Cloud – Ține lista la zi. Necesită autentificarea web de la pachetele gratuite și câte o interogare către Steam de fiecare dată. (3.5.3) |
| `cl_days` | 3 | Salvări în Steam Cloud – Verifică la fiecare … zile [1–90] (3.5.3) |
| `cl_copy` | oprit | Salvări în Steam Cloud – Copiază singur fișierele noi și schimbate. Prima dată poate dura: fiecare joc costă o interogare, fiecare fișier o descărcare. (3.5.3) |
| `cl_dir` | `""` | Salvări în Steam Cloud – Folderul pentru copii. Gol = „Steam-Cloud” în documentele tale. Fiecare joc primește un folder al lui. (3.5.3) |
| `cl_scope` | `all` | Salvări în Steam Cloud – Ce jocuri: `all` = Toate cu fișiere în cloud / `only` = Doar cele din listă / `except` = Toate, în afară de cele din listă / `absent` = Doar jocuri neinstalate pe acest PC (3.5.3) |
| `cl_games` | `[]` | Salvări în Steam Cloud – Lista jocurilor (AppID-uri). Numere separate prin virgulă, de exemplu 620, 440. AppID-ul este în adresa paginii din magazin. (3.5.3) |
| `cl_hidden` | oprit | Salvări în Steam Cloud – Copiază și fișierele jocurilor ascunse. Numele lor ar sta atunci pe un folder, la vederea tuturor. (3.5.3) |
| `cl_keep` | 3 | Salvări în Steam Cloud – Versiuni mai vechi păstrate pentru fiecare fișier [0–50]. Stau în folderul „_old” al jocului. 0 = versiunea nouă o înlocuiește pe cea veche. (3.5.3) |
| `cl_recheck` | 14 | Salvări în Steam Cloud – Uită-te din nou în fiecare joc după … zile [1–365]. Lista Steam arată doar numărul și dimensiunea rotunjită. Așa se găsește un fișier care s-a schimbat fără să crească. (3.5.3) |
| `cl_file_mb` | 500 | Salvări în Steam Cloud – Lasă deoparte fișierele mai mari de … MB [1–10000] (3.5.3) |
| `cl_free_mb` | 1000 | Salvări în Steam Cloud – Lasă liberi cel puțin … MB pe unitate (0 = nu verifica) [0–1000000] (3.5.3) |
| `cl_pause` | 1 | Salvări în Steam Cloud – Pauză între două întrebări, secunde [0.5–30] (3.5.3) |
| `cl_order` | `size` | Salvări în Steam Cloud – Ordinea listei: `size` = Întâi cele mai mari / `name` = După nume / `files` = Întâi cele mai multe fișiere / `copied` = Întâi cele copiate ultima dată (3.5.3) |
| `cl_tell` | `trouble` | Salvări în Steam Cloud – Mesaje despre fișierele copiate: `trouble` = Doar când ceva nu a mers bine / `all` = De fiecare dată când s-a copiat ceva / `none` = Niciodată (3.5.3) |
| `cl_desktop` | pornit | Salvări în Steam Cloud – Mesaj pe acest PC (3.5.3) |
| `cl_phone` | pornit | Salvări în Steam Cloud – Mesaj pe telefon (3.5.3) |
| `jot_tell` | `none` | Notițe despre jocuri – Amintește-mi: `none` = Niciodată / `start` = Când pornește un joc / `stop` = Când se termină un joc / `both` = Ambele. La pornirea unui joc apare notița lui, la final ești întrebat unde te-ai oprit. Jocurile ținute în idle de acest program nu contează. (3.5.5) |
| `jot_scale` | `stars` | Notițe despre jocuri – Note ca: `stars` = Cinci stele, cu jumătăți / `ten` = 1 până la 10 / `hundred` = 1 până la 100 (3.5.5) |
| `jot_order` | `changed` | Notițe despre jocuri – Ordinea listei: `changed` = Întâi cele modificate ultimele / `name` = După nume / `rating` = Întâi cele mai bune note / `hours` = Întâi cele mai jucate (3.5.5) |
| `jot_pinned` | oprit | Notițe despre jocuri – Amintește doar de jocurile fixate (3.5.5) |
| `jot_known` | oprit | Notițe despre jocuri – La final întreabă doar dacă jocul are deja o notiță (3.5.5) |
| `jot_after` | 10 | Notițe despre jocuri – Întreabă abia după atâtea minute de joc [0–600] (3.5.5) |
| `jot_again` | 60 | Notițe despre jocuri – Arată din nou aceeași notiță cel mai devreme după … minute [0–1440] (3.5.5) |
| `jot_show` | 300 | Notițe despre jocuri – Caractere din notiță într-un mesaj [20–1000] (3.5.5) |
| `jot_never` | `[]` | Notițe despre jocuri – Nu aminti niciodată de aceste jocuri (AppID-uri separate prin virgulă) (3.5.5) |
| `jot_desktop` | pornit | Notițe despre jocuri – Mesaj pe acest PC (3.5.5) |
| `jot_phone` | oprit | Notițe despre jocuri – Mesaj pe telefon. Mesajul numește jocul și spune că există o notiță. Ce ai scris nu apare în el. (3.5.5) |
| `shops_on` | oprit | Jocuri din alte magazine – Citește listele automat. Necesar doar pentru mesaje. Fără asta, fișierele se citesc când deschizi pagina. (3.5.6) |
| `shops_hours` | 24 | Jocuri din alte magazine – Verifică la fiecare … ore [1–336] (3.5.6) |
| `shops_tell` | `none` | Jocuri din alte magazine – Trimite un mesaj: `none` = Niciodată / `double` = Când am un joc de două ori / `wish` = Când am deja în altă parte ceva de pe lista de dorințe / `both` = Ambele (3.5.6) |
| `shops_order` | `name` | Jocuri din alte magazine – Ordinea listei: `name` = După nume / `shop` = După magazin / `hours` = Întâi cele mai jucate (3.5.6) |
| `shops_epic` | pornit | Jocuri din alte magazine – Epic Games Launcher. Știe jocurile tale instalate și, de obicei, și restul bibliotecii tale Epic. (3.5.6) |
| `shops_galaxy` | pornit | Jocuri din alte magazine – GOG Galaxy (3.5.6) |
| `shops_linked` | pornit | Jocuri din alte magazine – Și ce este legat la GOG Galaxy. Dacă ai legat Epic, Xbox, Ubisoft sau altele în Galaxy, apar și jocurile lor. Steam este lăsat deoparte. (3.5.6) |
| `shops_heroic` | pornit | Jocuri din alte magazine – Heroic Games Launcher. Știe Epic, GOG și Amazon, și pe Linux și Mac. (3.5.6) |
| `shops_amazon` | pornit | Jocuri din alte magazine – Amazon Games (3.5.6) |
| `shops_loose` | pornit | Jocuri din alte magazine – Ignoră ediția la comparare. „Ultimate Edition” sau „GOTY” după un nume nu contează. Astfel de potriviri sunt marcate cu „probabil”. Remasterizările rămân jocuri separate. (3.5.6) |
| `shops_family` | oprit | Jocuri din alte magazine – Numără și jocurile împrumutate din familia Steam (3.5.6) |
| `shops_wishes` | pornit | Jocuri din alte magazine – Compară cu lista mea de dorințe Steam. Folosește lista de dorințe așa cum a citit-o programul ultima dată, deci Steam nu este întrebat pentru asta. (3.5.6) |
| `shops_apart` | `[]` | Jocuri din alte magazine – Nu compara niciodată aceste jocuri. Nume separate prin virgulă, pentru jocuri care au doar din întâmplare același nume. Un clic dreapta în listă face același lucru. (3.5.6) |
| `shops_desktop` | pornit | Jocuri din alte magazine – Mesaj pe acest PC (3.5.6) |
| `shops_phone` | pornit | Jocuri din alte magazine – Mesaj pe telefon (3.5.6) |
| `comp_on` | pornit | Programe pentru jocurile tale – Pornește și închide singur programele. Dezactivat: nu mai pornește nimic. Ce e deschis acum se închide totuși după joc. (3.5.8) |
| `comp_linger` | 15 | Programe pentru jocurile tale – Așteaptă după joc (secunde) [0–600]. Un joc care cade sau pornește din nou în acest timp nu închide programele. (3.5.8) |
| `comp_grace` | 10 | Programe pentru jocurile tale – Timp pentru închidere (secunde) [1–120]. După aceea este considerat neînchis. Forțat doar unde ai ales asta pentru program. (3.5.8) |
| `comp_keep` | 100 | Programe pentru jocurile tale – Intrări în istoric (0 = niciuna) [0–1000] (3.5.8) |
| `comp_tell` | `trouble` | Programe pentru jocurile tale – Trimite un mesaj: `none` = Niciodată / `trouble` = Doar când ceva nu merge / `all` = La fiecare pornire și închidere (3.5.8) |
| `comp_never` | `[]` | Programe pentru jocurile tale – Jocuri care nu pornesc niciodată un program (AppID-uri cu virgule între ele) (3.5.8) |
| `comp_desktop` | pornit | Programe pentru jocurile tale – Mesaj pe acest PC (3.5.8) |
| `comp_phone` | oprit | Programe pentru jocurile tale – Mesaj pe telefon (3.5.8) |
| `mods_on` | pornit | Moduri din Atelier – Urmărește-mi modurile. O întrebare către Steam la 100 de moduri, fără cheie și fără autentificare. (3.5.9) |
| `mods_hours` | 12 | Moduri din Atelier – Verifică la fiecare … ore [1–336] (3.5.9) |
| `mods_fresh` | 14 | Moduri din Atelier – Contează ca actualizat recent timp de … zile [1–365] (3.5.9) |
| `mods_sure` | 6 | Moduri din Atelier – Anunță un mod dispărut abia după … ore [0–72]. Până atunci a doua verificare trebuie să spună la fel. Unii autori ascund un mod doar o clipă, cât lucrează la el. (3.5.9) |
| `mods_skip` | `[]` | Moduri din Atelier – Lasă deoparte modurile acestor jocuri. Numere separate prin virgulă, de exemplu 620, 440. AppID-ul este în adresa paginii din magazin. (3.5.9) |
| `mods_copy` | oprit | Moduri din Atelier – Copiază singur modurile noi și schimbate. Are nevoie de încă o dată atât loc cât modurile însele. Lista arată cât înseamnă. (3.5.9) |
| `mods_dir` | `` | Moduri din Atelier – Folderul pentru copii. Gol = „Steam-Workshop” în documentele tale. Acolo, un folder pentru fiecare joc, iar în el câte unul pentru fiecare mod. (3.5.9) |
| `mods_scope` | `all` | Moduri din Atelier – Ale căror jocuri moduri se copiază: `all` = Toate jocurile cu moduri / `only` = Doar cele din listă / `except` = Toate, în afară de cele din listă (3.5.9) |
| `mods_games` | `[]` | Moduri din Atelier – Lista jocurilor (AppID-uri). Numere separate prin virgulă, de exemplu 620, 440. AppID-ul este în adresa paginii din magazin. (3.5.9) |
| `mods_gone_only` | oprit | Moduri din Atelier – Copiază doar modurile dispărute. Economisește mult loc, dar Steam poate fi mai rapid și poate șterge fișierele înainte să observe programul. (3.5.9) |
| `mods_hidden` | oprit | Moduri din Atelier – Copiază și modurile jocurilor ascunse. Numele lor ar sta atunci pe un folder, la vederea tuturor. (3.5.9) |
| `mods_keep` | 1 | Moduri din Atelier – Câte versiuni vechi din fiecare mod se păstrează [0–20]. Stau în folderul „_old” al jocului: drumul înapoi când o actualizare îți strică salvarea. 0 = versiunea nouă o înlocuiește pe cea veche. (3.5.9) |
| `mods_item_mb` | 5000 | Moduri din Atelier – Lasă deoparte modurile mai mari de … MB [1–200000] (3.5.9) |
| `mods_free_mb` | 5000 | Moduri din Atelier – Lasă liberi cel puțin … MB pe unitate (0 = nu verifica) [0–1000000] (3.5.9) |
| `mods_order` | `state` | Moduri din Atelier – Ordinea listei: `state` = Întâi ce are nevoie de atenție / `changed` = Întâi cele modificate ultimele / `name` = După nume / `game` = După joc / `size` = Întâi cele mai mari (3.5.9) |
| `mods_tell` | `none` | Moduri din Atelier – Mesaje despre moduri: `none` = Niciodată / `gone` = Doar când a dispărut unul / `update` = Doar despre actualizări / `both` = Despre ambele (3.5.9) |
| `mods_desktop` | pornit | Moduri din Atelier – Mesaj pe acest PC (3.5.9) |
| `mods_phone` | pornit | Moduri din Atelier – Mesaj pe telefon (3.5.9) |
| `dl_on` | pornit | Descărcări Steam – Fii cu ochii pe descărcările Steam. Citește ce scrie Steam oricum pe acest PC și ține o listă cu ce s-a terminat. Pentru asta nu se întreabă nimic online la Steam. (3.4.6) |
| `dl_yield` | oprit | Descărcări Steam – Idle-ul face loc descărcărilor. Doar când Steam reține o descărcare pentru că ceva e în idle. Timpul de joc, realizările și cartonașele de schimb stau pe pauză până se descarcă tot, apoi continuă singure. Dacă în Steam permiți descărcările în timpul jocului, nu ai nevoie de asta. (3.4.6) |
| `dl_power` | `wait` | Descărcări Steam – Descărcările și somnul PC-ului: `off` = Nu au nimic de-a face una cu alta / `wait` = PC-ul rămâne treaz până se descarcă tot (recomandat) / `alone` = … iar descărcările singure îl pot opri apoi. Ce se întâmplă la final hotărăști la „Somnul PC-ului”; cât timp acolo nu e ales nimic, PC-ul doar rămâne treaz. Descărcările puse de tine pe pauză sau planificate de Steam pentru mai târziu nu contează. (3.4.6) |
| `dl_tell` | `none` | Descărcări Steam – Anunță-mă când ceva e gata: `none` = Niciodată / `each` = La fiecare joc / `all` = O dată, când a venit totul (3.4.6) |
| `dl_held` | oprit | Descărcări Steam – Anunță-mă când Steam reține o descărcare (3.4.6) |
| `dl_unit` | `bytes` | Descărcări Steam – Arată viteza în: `bytes` = MB/s / `bits` = Mbit/s (3.4.6) |
| `dl_held_after` | 10 | Descărcări Steam – Reacționează când e reținută de … minute [1–1440] (3.4.6) |
| `dl_yield_max` | 120 | Descărcări Steam – Fă loc cel mult … minute [5–1440]. Apoi idle-ul continuă și face din nou loc doar pentru o altă descărcare. Dacă nu se descarcă nimic deși a făcut loc, continuă după 15 minute. (3.4.6) |
| `dl_yield_from` | 0 | Descărcări Steam – Fă loc doar de la ora [0–23] (3.4.6) |
| `dl_yield_to` | 0 | Descărcări Steam – … până la ora [0–23]. Aceeași oră de două ori înseamnă toată ziua. (3.4.6) |
| `dl_every` | 15 | Descărcări Steam – Cât timp e ceva în curs: verifică la fiecare … secunde [5–600] (3.4.6) |
| `dl_calm` | 60 | Descărcări Steam – Altfel: verifică la fiecare … secunde [10–3600] (3.4.6) |
| `dl_min_mb` | 0 | Descărcări Steam – Anunță-mă doar de la … MB [0–1000000] (3.4.6) |
| `dl_tools` | oprit | Descărcări Steam – Numără și instrumentele proprii ale Steam (Proton, pachete redistribuibile) (3.4.6) |
| `dl_never` | `[]` | Descărcări Steam – Ignoră aceste jocuri. AppID-uri, separate prin virgule. Nu sunt nici afișate, nici anunțate, iar idle-ul nu le face loc. (3.4.6) |
| `dl_keep` | 365 | Descărcări Steam – Păstrează lista … zile (0 = pentru totdeauna) [0–3650] (3.4.6) |
| `dl_desktop` | pornit | Descărcări Steam – Mesaj pe acest PC (3.4.6) |
| `dl_phone` | pornit | Descărcări Steam – Mesaj pe telefon (3.4.6) |
| `savegame_ludusavi`, `savegame_ludusavi_scope`, `_save` / `_config` / `_untagged` / `_other_os` / `_proton` / `_registry` / `_cloud`, `_max_files` / `_max_mb`, `_extra_roots`, `_url` | true, library, true/true/true/false/true/true/true, 20000/4096, [], "" | salvări (Ludusavi, 1.3.9) |
| `savegame_nonsteam` | true | Caută și salvările lor (recomandat) (2.5.5) |
| `savegame_nonsteam_shortcuts` | true | Jocuri adăugate de tine în Steam (2.5.5) |
| `savegame_nonsteam_hidden` | true | Și cele ascunse în Steam (2.5.5) |
| `savegame_nonsteam_unknown` | true | Afișează-le chiar dacă nu se cunoaște niciun loc de salvare (2.5.5) |
| `savegame_nonsteam_match` | folder | Găsește în baza de date (2.5.5) |
| `savegame_nonsteam_steam_places` | false | Verifică și locurile destinate doar versiunii Steam (2.5.5) |
| `savegame_nonsteam_folders` | [] | Foldere cu alte jocuri (separate prin ;) (2.5.5) |
| `savegame_own_games` | [] | Jocuri proprii (2.5.5) |
| `savegame_registry_machine` | true | Și cheile pentru toți utilizatorii PC-ului (restaurarea lor cere drepturi de administrator) (2.5.5) |
| `savegame_registry_mode` | merge | La restaurare (2.5.5) |
| `savegame_registry_max_kb` | 10240 | Frână de siguranță – cel mult KB pe joc (2.5.5) |
| `save_editor_backup` / `_backup_keep` / `_full_backup`, `_confirm`, `_keep_types`, `_check_changed`, `_decompress`, `_hex_fallback`, `_max_mb`, `_sqlite_rows`, `_case` / `_regex` / `_keys` / `_values` / `_whole`, `_hex_width`, `_endian`, `_json_indent`, `_encoding`, `_registry`, `_list_all`, `_format_map` | true / 20 / false, true, true, true, true, true, 64, 5000, false/false/true/true/false, 16, little, auto, auto, true, false, "" | editor de salvări (1.4.1) |
| `savetab_show`, `_autoscan`, `_extra`, `_backups`, `_sort`, `_double` | all, true, true, true, name, edit | 💾 Salvări (1.4.7) |
| `cheats_prefer`, `_only_library`, `_confirm`, `_verify`, `_clamp`, `_check_running`, `_group_digits`, `_mod_updates`, `_own_file` | true, false, true, true, true, true, true, true, "" | Salvări în cuvinte simple, meniu de cheat-uri și moduri (1.5.7) |
| `collections_rules` / `collections_prefix` | `tag`, `playtime` / `SIA · ` | colecții ordonate |
| `collections_auto_rules` | [] | reguli automate proprii pentru colecții (1.5.3) |
| `collections_min_size` | 2 | cea mai mică colecție a regulilor incluse (1.5.3) |
| `store_search_facts_limit` | 200 | jocuri întrebate la un clic pe „Încarcă timpii de parcurgere și ProtonDB” în căutarea din magazin (1.9.0) |
| `proton_cache_days` | 30 | zile până când ProtonDB este întrebat din nou despre un joc (1.9.0) |
| `proton_pause_ms` | 300 | pauză între două întrebări către ProtonDB, în milisecunde (1.9.0) |
| `bundles_auto` | pornit | Actualizează automat când lista e prea veche (2.1.1) |
| `bundles_cache_hours` | 24 | Prea veche după (ore) (2.1.1) |
| `bundles_full_days` | 14 | Parcurge din nou toate numerele după (zile) (2.1.1) |
| `bundles_pause_ms` | 500 | Pauză între interogări (ms) (2.1.1) |
| `bundles_limit` | 5000 | Rânduri afișate cel mult (0 = toate, recomandat 5000) (2.1.1) |
| `bundles_double` | magazin | Dublu clic (2.1.1) |
| `cart_max_items` | 50 | Cel mult pe clic (2.1.1) |
| `cart_batch` | 10 | Trimise împreună (2.1.1) |
| `cart_pause_ms` | 1000 | Pauză între două porții (ms) (2.1.1) |
| `cart_confirm` | pornit | Arată întâi lista cu prețurile de azi (2.1.1) |
| `cart_warn_total` | 50 | Mai întreabă o dată peste (€, 0 = niciodată) (2.1.1) |
| `cart_unmark` | pornit | Scoate apoi marcajele (2.1.1) |
| `cart_open` | browser | Apoi (2.1.1) |
| `pkgs_on` | oprit | Pune în cache tot catalogul de pachete (2.1.9) |
| `pkgs_scope` | ascuns | Cât de mult (2.1.9) |
| `pkgs_stream` | pornit | Reînnoiește pachetele modificate din lista de modificări a Steam (2.1.9) |
| `pkgs_minutes` | 5 | Verifică lista de modificări la fiecare (minute) (2.1.9) |
| `pkgs_full_days` | 30 | Parcurge totul din nou după (zile) (2.1.9) |
| `pkgs_recent` | 100000 | Cele mai noi numere de pachet la rularea scurtă (2.1.9) |
| `pkgs_pause_ms` | 500 | Pauză între interogări (ms) (2.1.9) |
| `pkgs_single` | oprit | Arată în căutarea de pachete și pachetele cu un singur joc (2.1.9) |
| `mkt_on` | oprit | Ține în cache toată piața Steam (2.3.8) |
| `mkt_scope` | toate | Ce se încarcă (2.3.8) |
| `mkt_auto` | pornit | Actualizează automat (2.3.8) |
| `mkt_days` | 7 | Actualizează la fiecare (zile) (2.3.8) |
| `mkt_pause` | 5 | Pauză între două întrebări (secunde) (2.3.8) |
| `mkt_rest_minutes` | 5 | Pauză după „prea multe cereri” (minute, se dublează de fiecare dată) (2.3.8) |
| `mkt_only` | "" | Doar aceste jocuri (AppID-uri) (2.3.8) |
| `mkt_skip` | "" | Lasă deoparte aceste jocuri (AppID-uri) (2.3.8) |
| `mkt_points` | 60 | Prețuri anterioare păstrate pe obiect (2.3.8) |
| `mkt_results` | 1000 | Cel mult atâtea potriviri arată o căutare (2.3.8) |
| `mkt_convert` | pornit | Convertește prețurile în moneda mea (2.3.8) |
| `mh_on` | oprit | Încarcă istoricul de preț al fiecărui obiect (2.4.4) |
| `mh_scope` | toate | Ce se încarcă (2.4.4) |
| `mh_own_first` | pornit | Obiectele mele înaintea tuturor celorlalte (2.4.4) |
| `mh_order` | oferte | Ce vine primul (2.4.4) |
| `mh_days` | 0 | Cere din nou Steam un istoric (2.4.4) |
| `mh_keep_days` | 0 | Cât istoric se păstrează (2.4.4) |
| `mh_min_offers` | 0 | Doar obiecte cu cel puțin atâtea oferte (2.4.4) |
| `mh_min_price` | 0.0 | Doar obiecte de la acest preț (dolari americani) (2.4.4) |
| `mh_only` | "" | Doar aceste jocuri (AppID-uri) (2.4.4) |
| `mh_skip` | "" | Lasă deoparte aceste jocuri (AppID-uri) (2.4.4) |
| `mh_pause` | 8 | Pauză între două întrebări (secunde) (2.4.4) |
| `mh_adapt` | pornit | Încetinește singur după „prea multe cereri” (2.4.4) |
| `mh_rest_minutes` | 5 | Pauză după „prea multe cereri” (minute, se dublează de fiecare dată) (2.4.4) |
| `mh_cap_gb` | 10 | Acest fișier poate crește cel mult până la (GB) (2.4.4) |
| `mh_min_free_gb` | 5 | Lasă mereu liber atât pe unitate (GB) (2.4.4) |
| `swap_need` | lipsesc | Schimbă cartonașe – Primești (2.6.5) |
| `swap_fair` | lipsesc | Schimbă cartonașe – Cealaltă persoană primește (2.6.5) |
| `swap_keep` | 1 | Schimbă cartonașe – Câte bucăți păstrezi din fiecare cartonaș (2.6.5) |
| `swap_max` | 20 | Schimbă cartonașe – Cel mult atâtea schimburi pe ofertă (0 = toate) (2.6.5) |
| `swap_foil` | pornit | Schimbă cartonașe – Schimbă și cartonașe înfoliate (doar înfoliat pe înfoliat) (2.6.5) |
| `swap_skip_full` | pornit | Schimbă cartonașe – Lasă deoparte insignele aflate deja la cel mai înalt nivel (2.6.5) |
| `swap_keep_theirs` | 1 | Schimbă cartonașe – Câte bucăți păstrează cealaltă persoană din fiecare cartonaș (2.6.5) |
| `swap_max_loss` | 0.0 | Schimbă cartonașe – Cartonașul tău poate valora cel mult atât în plus (0 = oricât) (2.6.5) |
| `swap_skip_games` | – | Schimbă cartonașe – Sari peste aceste jocuri (AppID-uri) (2.6.5) |
| `swap_remember_days` | 3 | Schimbă cartonașe – Pune deoparte cartonașele unei oferte deschise atâtea zile (0 = nu) (2.6.5) |
| `swap_most` | 50 | Schimbă cartonașe – Cel mult atâția oameni pe căutare (0 = toți) (2.6.5) |
| `swap_pause` | 8 | Schimbă cartonașe – Pauză între două întrebări (secunde) (2.6.5) |
| `swap_login` | oprit | Schimbă cartonașe – Citește cu autentificarea ta (arată și inventarele deschise doar prietenilor) (2.6.5) |
| `swap_fill` | pornit | Schimbă cartonașe – Numește cartonașele în linkul spre pagina de schimb (2.6.5) |
| `swap_only` | oprit | Schimbă cartonașe – Arată doar persoanele cu schimburi potrivite (2.6.5) |
| `swap_hours` | 12 | Schimbă cartonașe – Cartonașele prietenilor contează ca actuale atâtea ore (2.6.5) |
| `swap_people` | [] | Schimbă cartonașe – Adaugă persoană (2.6.5) |
| `swap_hidden` | [] | Schimbă cartonașe – Nu întreba niciodată această persoană (2.6.5) |
| `buy_goal` | `set` | Cumpără cartonașele lipsă – Țintă: `set` = termină fiecare set o dată / `level` = până la nivelul de insignă ales (4.0.1) |
| `buy_level` | 5 | Cumpără cartonașele lipsă – Strânge cartonașe până la acest nivel de insignă [1–5] (3.2.7) |
| `buy_foil` | oprit | Cumpără cartonașele lipsă – Și insigne înfoliate (scumpe) (3.2.7) |
| `buy_min_have` | 1 | Cumpără cartonașele lipsă – Doar seturi cu cel puțin atâtea cartonașe diferite (0 = și seturi neîncepute) [0–20] (3.2.7) |
| `buy_min_share` | 0 | Cumpără cartonașele lipsă – Doar seturi complete cel puțin în acest procent [0–100] (3.2.7) |
| `buy_min_hours` | 0 | Cumpără cartonașele lipsă – Doar jocuri cu cel puțin atâtea ore [0–100000] (3.2.7) |
| `buy_max_sets` | 10 | Cumpără cartonașele lipsă – Atâtea seturi dintr-o dată (0 = toate) [0–500] (3.2.7) |
| `buy_order` | `fewest` | Cumpără cartonașele lipsă – Ce seturi vin primele: `fewest` = cele mai puține cartonașe lipsă / `cheap` = cele mai ieftine / `played` = întâi cele mai jucate / `name` = după nume (3.2.7) |
| `buy_max_card` | 0 | Cumpără cartonașele lipsă – Lasă deoparte seturile cu un cartonaș mai scump de atât (0 = fără limită) [0–1000] (3.2.7) |
| `buy_max_set` | 0 | Cumpără cartonașele lipsă – Lasă deoparte seturile care costă în total mai mult de atât (0 = fără limită) [0–10000] (3.2.7) |
| `buy_budget` | 0 | Cumpără cartonașele lipsă – Nu depăși această sumă dintr-o dată (0 = fără limită) [0–100000] (3.2.7) |
| `buy_skip_drops` | oprit | Cumpără cartonașele lipsă – Lasă deoparte jocurile din care mai cad cartonașe gratuite (3.2.7) |
| `buy_skip_games` | – | Cumpără cartonașele lipsă – Sari peste aceste jocuri (AppID-uri) (3.2.7) |
| `buy_again_days` | 1 | Cumpără cartonașele lipsă – Nu mai propune un set atâtea zile după ce a fost deschis pe Steam [0–60] (3.2.7) |
| `buy_per_page` | 15 | Cumpără cartonașele lipsă – Cartonașe diferite pe o pagină Steam [1–100] (3.2.7) |
| `buy_open` | pornit | Cumpără cartonașele lipsă – Citește ce e prea vechi când se deschide pagina (3.2.7) |
| `buy_pause` | 3 | Cumpără cartonașele lipsă – Pauză între două întrebări (secunde) [1–60] (3.2.7) |
| `buy_hours` | 6 | Cumpără cartonașele lipsă – Cartonașele și prețurile sunt considerate actuale atâtea ore [1–720] (3.2.7) |
| `buy_all` | pornit | Cumpără cartonașele lipsă – Citește treptat, în fundal, prețurile tuturor seturilor potrivite (3.9.8) |
| `buy_all_pause` | 8 | Cumpără cartonașele lipsă – Pauză între două întrebări în fundal (secunde) [3–120] (3.9.8) |
| `buy_all_days` | 7 | Cumpără cartonașele lipsă – Citește din nou prețurile în fundal după atâtea zile [1–90] (3.9.8) |
| `fc_by` | `total` | Compară cu prietenii – Locurile se socotesc după: `total` = toate orele / `recent` = ultimele două săptămâni (3.1.2) |
| `fc_view` | `friends` | Compară cu prietenii – Arată întâi: `friends` = Prieteni / `together` = Un prieten / `games` = Joc cu joc (3.1.2) |
| `fc_open` | pornit | Compară cu prietenii – Citește ce e prea vechi când se deschide pagina (3.1.2) |
| `fc_free` | pornit | Compară cu prietenii – Numără jocurile gratuite care au fost jucate (3.1.2) |
| `fc_private` | pornit | Compară cu prietenii – Afișează și prietenii fără ore vizibile (3.1.2) |
| `fc_played` | oprit | Compară cu prietenii – Doar jocuri jucate de amândoi (3.1.2) |
| `fc_min_hours` | 0 | Compară cu prietenii – Jocuri: doar de la atâtea ore (0 = toate) [0–10000] (3.1.2) |
| `fc_skip_games` | – | Compară cu prietenii – Sari peste aceste jocuri (AppID-uri) (3.1.2) |
| `fc_most` | 0 | Compară cu prietenii – Cel mult atâția prieteni dintr-o dată (0 = toți) [0–2000] (3.1.2) |
| `fc_pause` | 1 | Compară cu prietenii – Pauză între două întrebări (secunde) [0–60] (3.1.2) |
| `fc_hours` | 24 | Compară cu prietenii – Orele prietenilor sunt considerate actuale atâtea ore [1–720] (3.1.2) |
| `fc_hidden` | [] | Compară cu prietenii – Nu întreba niciodată această persoană (3.1.2) |
| `ng_kind` | `any` | Seară de jocuri – Ce poate: `any` = Toate jocurile multiplayer / `online` = Online / `coop` = Împreună (co-op) / `versus` = Unul împotriva altuia / `couch` = Pe aceeași canapea / `lan` = În rețeaua locală (3.6.7) |
| `ng_show` | `any` | Seară de jocuri – Cine îl are: `any` = Tot ce merge / `all` = Îl au toți / `share` = Ajunge o singură copie / `buy` = Cuiva îi lipsește (3.6.7) |
| `ng_sort` | `played` | Seară de jocuri – Ordine: `played` = Cele mai multe ore împreună / `fresh` = Întâi cele puțin jucate / `liked` = Întâi cele mai bune recenzii / `name` = După nume / `price` = Întâi cele mai ieftine (3.6.7) |
| `ng_played` | `any` | Seară de jocuri – Jucat până acum: `any` = Noi și cunoscute / `new` = Nou pentru toți / `known` = Îl știu toți (3.6.7) |
| `ng_missing` | 1 | Seară de jocuri – Propune cumpărarea când cel mult atâtor oameni le lipsește jocul (0 = niciodată) [0–10] (3.6.7) |
| `ng_price` | 0 | Seară de jocuri – Propune cumpărarea până la acest preț de persoană (0 = orice preț) [0–500] (3.6.7) |
| `ng_reviews` | 0 | Seară de jocuri – Recenzii: cel puțin atâtea procente pozitive (0 = oricât) [0–100] (3.6.7) |
| `ng_share` | pornit | Seară de jocuri – Numără jocurile cu Remote Play Together, unde ajunge o singură copie (3.6.7) |
| `ng_free` | pornit | Seară de jocuri – Arată jocurile gratuite pe care cineva mai trebuie să le adauge (3.6.7) |
| `ng_most` | 2000 | Seară de jocuri – Întreabă magazinul despre cel mult atâtea jocuri [100–20000] (3.6.7) |
| `ng_open` | pornit | Seară de jocuri – Citește ce lipsește de îndată ce se schimbă grupul (3.6.7) |
| `ng_names` | pornit | Seară de jocuri – Spune în textul copiat cui îi lipsește un joc (3.6.7) |
| `ng_skip` | – | Seară de jocuri – Sari peste aceste jocuri (AppID-uri) (3.6.7) |
| `ng_hours` | 24 | Seară de jocuri – Ce a spus magazinul este valabil atâtea ore [1–168] (3.6.7) |
| `fa_by` | `unlocked` | Compară realizările – Locurile se socotesc după: `unlocked` = realizări deblocate / `perfect` = jocuri la 100 % / `average` = progres mediu (3.2.6) |
| `fa_view` | `friends` | Compară realizările – Arată întâi: `friends` = Prieteni / `together` = Un prieten / `games` = Joc cu joc (3.2.6) |
| `fa_show` | `all` | Compară realizările – Arată de la un prieten: `all` = toate jocurile / `theirs` = prietenul tău are mai multe / `mine` = ai mai multe (3.2.6) |
| `fa_open` | pornit | Compară realizările – Citește ce e prea vechi când se deschide pagina (3.2.6) |
| `fa_secret` | oprit | Compară realizările – Arată textul realizărilor ascunse (3.2.6) |
| `fa_started` | oprit | Compară realizările – Doar jocuri începute de amândoi (3.2.6) |
| `fa_min_total` | 0 | Compară realizările – Jocuri: doar de la atâtea realizări (0 = toate) [0–5000] (3.2.6) |
| `fa_unplayed` | oprit | Compară realizările – Întreabă și despre jocuri fără timp de joc (mai multe interogări către Steam) (3.2.6) |
| `fa_most` | 0 | Compară realizările – Cel mult atâția prieteni dintr-o dată (0 = toți) [0–2000] (3.2.6) |
| `fa_pause` | 1 | Compară realizările – Pauză între două întrebări (secunde) [0–60] (3.2.6) |
| `fa_single` | 50 | Compară realizările – Dacă Steam răspunde doar joc cu joc: întreabă despre cel mult atâtea jocuri pe prieten (0 = niciunul) [0–500] (3.2.6) |
| `fa_hours` | 72 | Compară realizările – Realizările prietenilor sunt considerate actuale atâtea ore [1–720] (3.2.6) |
| `boom_timer_seconds` | 120 | Mod de autodistrugere – Cronometru de siguranță (secunde, cel puțin 120) (2.6.6) |
| `boom_what` | `idle` | Mod de autodistrugere – Felul autodistrugerii. „Pe bune” înseamnă: Steam pornește jocul ca și cum ai fi apăsat Joacă. Programele, instrumentele și jocurile care mai au nevoie de o actualizare rămân afară, la fel și tot ce țin afară protecțiile. Jocurile care rulează prin alt launcher s-ar putea să trebuiască să le închizi tu. `idle` = Toată biblioteca în idle / `real` = Toate jocurile instalate, pe bune / `both` = Ambele: cele instalate pe bune, restul în idle (3.0.2) |
| `boom_phone` | oprit | Mod de autodistrugere – Telefoanele pot porni acest mod. Dezactivat (recomandat): niciun telefon nu îl poate porni, nici măcar unul de administrator. Oprirea merge mereu. Acest comutator poate fi schimbat doar aici, la PC. (3.0.2) |
| `boom_real_pause` | 5.0 | Mod de autodistrugere – Jocuri adevărate: pauză între două (secunde) (3.0.2) |
| `boom_real_max` | 0 | Mod de autodistrugere – Jocuri adevărate: cel mult (0 = toate) (3.0.2) |
| `boom_real_grace` | 10 | Mod de autodistrugere – Jocuri adevărate: timp să se închidă singure (secunde) (3.0.2) |
| `boom_kinds` | game, free, app, tool, extra, family | Mod de autodistrugere – Ce pornește (2.6.6) |
| `boom_excluded` | oprit | Mod de autodistrugere – Pornește și jocurile excluse (2.6.6) |
| `boom_wave` | 10 | Mod de autodistrugere – Jocuri pe val (2.6.6) |
| `boom_wave_pause` | 1.0 | Mod de autodistrugere – Pauză între două valuri (secunde) (2.6.6) |
| `boom_minutes` | 0 | Mod de autodistrugere – Încheie după (minute, 0 = până îl opresc eu) (2.6.6) |
| `boom_min_free_mb` | 0 | Mod de autodistrugere – Frână de urgență: încheie sub (MB de memorie liberă, 0 = oprit) (2.6.6) |
| `boom_low_priority` | pornit | Mod de autodistrugere – Lasă procesorul întâi pentru Windows și jurnal (2.6.6) |
| `boom_resume` | pornit | Mod de autodistrugere – Apoi continuă cu ce rula înainte (2.6.6) |
| `boom_backup` | pornit | Mod de autodistrugere – Salvează setările și bazele de date înainte de pornire (2.6.6) |
| `boom_beat_seconds` | 1.0 | Mod de autodistrugere – Jurnal de cădere: notează starea la fiecare (secunde) (2.6.6) |
| `boom_keep_logs` | 10 | Mod de autodistrugere – Jurnale de cădere păstrate (2.6.6) |
| `mw_on` | pornit | Alarmă de preț – Verifică prețurile de pe lista de urmărire (recomandat) (2.6.1) |
| `mw_minutes` | 30 | Alarmă de preț – Verifică la fiecare … minute (2.6.1) |
| `mw_desktop` | pornit | Alarmă de preț – Mesaj pe acest PC (2.6.1) |
| `mw_phone` | pornit | Alarmă de preț – Mesaj pe telefon (2.6.1) |
| `mw_quiet` | oprit | Alarmă de preț – Ore de liniște: fără alarmă în acest timp (2.6.1) |
| `mw_quiet_from` | 22 | Alarmă de preț – Liniște de la (ora) (2.6.1) |
| `mw_quiet_to` | 8 | Alarmă de preț – Liniște până la (ora) (2.6.1) |
| `mw_quiet_do` | mai târziu | Alarmă de preț – Alarmele din orele de liniște (2.6.1) |
| `mw_new_drop` | 10 | Alarmă de preț – Spune-mi când scade cu … % (0 = nu) (2.6.1) |
| `mw_new_rise` | 0 | Alarmă de preț – Spune-mi când crește cu … % (0 = nu) (2.6.1) |
| `mw_new_days` | 7 | Alarmă de preț – Schimbarea contează în interval de (2.6.1) |
| `mw_new_once` | oprit | Alarmă de preț – Sună o singură dată, apoi se oprește (2.6.1) |
| `mw_source` | cel mai mic | Alarmă de preț – Ce preț contează (2.6.1) |
| `mw_confirm` | 1 | Alarmă de preț – Sună abia după atâtea verificări la rând (2.6.1) |
| `mw_rearm` | 3 | Alarmă de preț – Gata să sune din nou după ce prețul s-a întors cu … % (2.6.1) |
| `mw_more` | 10 | Alarmă de preț – Sună din nou dacă prețul se mai mișcă cu … % (0 = nu) (2.6.1) |
| `mw_repeat_hours` | 0 | Alarmă de preț – Amintește-mi la fiecare … ore cât durează (0 = nu) (2.6.1) |
| `mw_min_sold` | 0 | Alarmă de preț – Sună doar dacă s-au vândut cel puțin atâtea în 24 de ore (2.6.1) |
| `mw_pause` | 8 | Alarmă de preț – Pauză între două întrebări (secunde) (2.6.1) |
| `mw_adapt` | pornit | Alarmă de preț – Încetinește singur după „prea multe cereri” (2.6.1) |
| `mw_rest_minutes` | 5 | Alarmă de preț – Pauză după „prea multe cereri” (minute, se dublează de fiecare dată) (2.6.1) |
| `mw_log_most` | 200 | Alarmă de preț – Câte alarme trecute se păstrează (2.6.1) |
| `cleanup_steam_leftovers` | pornit | Resturi Steam |

## Telecomanda de pe telefon
| Cheie | Implicit | Înțeles |
|---|---|---|
| `remote_enabled` | oprit | pornit/Oprit |
| `remote_port` | 8765 | port |
| `remote_address` (2.2.3) | – | Adresa din codul QR; gol = prima (rețeaua de acasă) |
| `remote_tls` | pornit | criptare |
| `remote_cert_renew` / `remote_cert_every` / `remote_cert_unit` | `start` / 30 / `days` | reînnoirea certificatului |
| `remote_relay` (2.1.6) | oprit | Acasă și pe drum |
| `remote_relay_url` | – | Adresa cutiei poștale |
| `remote_relay_access` / `remote_relay_key` | – | Cele două chei ale cutiei poștale, păstrate criptat |
| `remote_relay_actions` | pornit | Control și de pe drum (oprit: doar privește) |
| `remote_relay_login` | pornit | Autentificare Steam și de pe drum |
| `remote_relay_log` | pornit | Arată jurnalul și de pe drum |
| `remote_phones` (2.5.7) | – | Telefoanele asociate cu cheile și drepturile lor, păstrate criptat |
| `remote_new_role` | `control` | Drepturile telefoanelor abia asociate (`read`, `control`) |
| `remote_relay_admin` | pornit | Telefoanele de administrator au voie să gestioneze telefoane și de pe drum |
| `remote_control_login` | pornit | Și telefoanele cu „Control” au voie să se autentifice la Steam |
| `remote_control_settings` (2.9.8) | pornit | Telefoanele cu „Control” au voie să schimbe setările programului. Paginile despre acces, autentificări și alte servicii au mereu nevoie de un telefon de administrator. |
| `remote_sync_phones` (3.1.5) | pornit | Telefoanele asociate care au voie să schimbe setări împart setările acestui PC |
| `remote_friends` (3.2.1) | `all` | Telefoanele au voie să vadă comparația cu prietenii,: `all` = Toate telefoanele asociate / `control` = Doar telefoanele cu „Control” sau „Administrator” / `admin` = Doar telefoanele de administrator / `off` = Niciun telefon, doar acest PC. Numele și orele prietenilor tăi ajung atunci de pe acest PC la telefon, mereu prin conexiunea criptată. Telefonul nu păstrează nimic. |
| `remote_friend_achievements` (3.2.6) | `same` | Telefoanele au voie să vadă comparația realizărilor,: `same` = La fel ca pentru ore / `all` = Toate telefoanele asociate / `control` = Doar telefoanele cu „Control” sau „Administrator” / `admin` = Doar telefoanele de administrator / `off` = Niciun telefon, doar acest PC. Numele prietenilor tăi și realizările lor ajung atunci de pe acest PC la telefon, mereu prin conexiunea criptată. Steam le arată oricum tuturor pe amândouă, iar telefonul nu păstrează nimic. |
| `remote_night` (3.6.7) | `same` | Telefoanele au voie să vadă seara de jocuri,: `same` = La fel ca pentru ore / `all` = Toate telefoanele asociate / `control` = Doar telefoanele cu „Control” sau „Administrator” / `admin` = Doar telefoanele de administrator / `off` = Niciun telefon, doar acest PC. Numele prietenilor tăi și jocurile pe care le au merg atunci de pe acest PC pe telefon, mereu pe linia criptată. Steam le arată oricum tuturor, iar telefonul nu stochează nimic din ele. |
| `remote_paid` (3.3.0) | `admin` | Ce telefoane au voie să vadă prețurile plătite,: `all` = Toate telefoanele asociate / `control` = Doar telefoanele cu „Control” sau „Administrator” / `admin` = Doar telefoanele de administrator / `off` = Niciun telefon, doar acest PC. Ce ai cumpărat și cât a costat ajunge atunci de pe acest PC la acele telefoane, doar prin conexiunea criptată. Nu se citesc și nu se trimit date de plată. |
| `remote_wishes` (3.3.3) | `all` | Ce telefoane au voie să vadă lista de dorințe,: `all` = Toate telefoanele asociate / `control` = Doar telefoanele cu „Control” sau „Administrator” / `admin` = Doar telefoanele de administrator / `off` = Niciun telefon, doar acest PC. Lista, prețurile ei și dorințele tale merg atunci de la acest PC la acele telefoane, doar prin conexiunea criptată. Ca să schimbi o dorință este nevoie de un telefon care are voie să controleze. |
| `remote_saves` (3.3.4) | `all` | Ce telefoane au voie să vadă copiile salvărilor,: `all` = Toate telefoanele asociate / `control` = Doar telefoanele cu „Control” sau „Administrator” / `admin` = Doar telefoanele de administrator / `off` = Niciun telefon, doar acest PC. La acele telefoane ajung doar numele jocurilor și data și mărimea copiilor, niciodată un fișier. Un telefon care are voie să controleze poate și porni o copie. |
| `remote_level` (3.3.5) | `all` | Ce telefoane au voie să vadă nivelul Steam,: `all` = Toate telefoanele asociate / `control` = Doar telefoanele cu „Control” sau „Administrator” / `admin` = Doar telefoanele de administrator / `off` = Niciun telefon, doar acest PC. La acele telefoane ajung nivelul tău, XP-ul tău și insignele de pe drumul cel mai ieftin. Un telefon care are voie să controleze poate și pune PC-ul să întrebe din nou Steam. |
| `remote_steam_check` (3.3.7) | `all` | Telefoanele au voie să vadă verificarea Steam: `all` = Toate telefoanele asociate / `control` = Doar telefoanele cu „Control” sau „Administrator” / `admin` = Doar telefoanele de administrator / `off` = Niciun telefon, doar acest PC. Pagina arată doar ce răspunsuri sunt cum trebuie, niciodată ce scrie în ele. |
| `remote_shots` (3.3.8) | `all` | Ce telefoane au voie să vadă câte capturi de ecran există,: `all` = Toate telefoanele asociate / `control` = Doar telefoanele cu „Control” sau „Administrator” / `admin` = Doar telefoanele de administrator / `off` = Niciun telefon, doar acest PC. La acele telefoane ajung doar numele jocurilor, numerele, datele și mărimile. Un telefon care are voie să controleze poate și porni copierea imaginilor noi. |
| `remote_shot_pics` (3.3.8) | `off` | Ce telefoane au voie să vadă imagini mici ale capturilor de ecran,: `all` = Toate telefoanele asociate / `control` = Doar telefoanele cu „Control” sau „Administrator” / `admin` = Doar telefoanele de administrator / `off` = Niciun telefon, doar acest PC. Oprit până îl pornești tu, pentru că în capturi se pot vedea conversații sau nume. Se trimite doar previzualizarea mică de la Steam, lată de circa 200 de pixeli, prin conexiunea criptată și doar când deschizi un joc în aplicație. Telefonul nu o păstrează. |
| `remote_room` (3.4.0) | `all` | Cine vede unitățile și jocurile instalate,: `all` = Toate telefoanele asociate / `control` = Doar telefoanele cu „Control” sau „Administrator” / `admin` = Doar telefoanele de administrator / `off` = Niciun telefon, doar acest PC. Telefonul primește numele scurt al fiecărei unități, spațiul ei liber și numele, mărimea, orele proprii, ultimul joc și vechimea copiei de siguranță a salvării pentru fiecare joc. Fără foldere. De pe telefon nu se poate dezinstala nimic. |
| `remote_diary` (3.4.1) | `all` | Cine vede jurnalul de joc: `all` = Toate telefoanele asociate / `control` = Doar telefoanele cu „Control” sau „Administrator” / `admin` = Doar telefoanele de administrator / `off` = Niciun telefon, doar acest PC. Telefonul primește când ai jucat ce joc și cât timp, plus orele reale ale bibliotecii. De pe telefon nu se poate schimba sau șterge nimic. |
| `remote_trophies` (3.4.3) | `all` | Vitrina cu trofee pe telefoane: `all` = Toate telefoanele asociate / `control` = Doar telefoanele cu „Control” sau „Administrator” / `admin` = Doar telefoanele de administrator / `off` = Niciun telefon, doar acest PC. Telefonul primește numele celor mai rare realizări ale tale cu jocurile lor, punctele și totalurile. Jocurile ascunse rămân pe dinafară. |
| `remote_pile` (3.4.4) | `all` | Cine vede mormanul rușinii: `all` = Toate telefoanele asociate / `control` = Doar telefoanele cu „Control” sau „Administrator” / `admin` = Doar telefoanele de administrator / `off` = Niciun telefon, doar acest PC. Telefonul primește numele jocurilor tale cu starea lor, orele tale proprii, timpul de parcurgere și când ai jucat ultima dată cu adevărat. Poate și să seteze starea unui joc. |
| `remote_gone` (3.4.7) | `all` | Jocuri care nu mai sunt de vânzare, pe telefoane,: `all` = Toate telefoanele asociate / `control` = Doar telefoanele cu „Control” sau „Administrator” / `admin` = Doar telefoanele de administrator / `off` = Niciun telefon, doar acest PC. Telefonul primește numele acestor jocuri, de când au dispărut și orele tale în ele, la cerere și pe cele din lista ta de dorințe. Jocurile ascunse rămân pe dinafară. |
| `remote_addons` (3.4.9) | `all` | DLC-urile jocurilor tale pe telefoane,: `all` = Toate telefoanele asociate / `control` = Doar telefoanele cu „Control” sau „Administrator” / `admin` = Doar telefoanele de administrator / `off` = Niciun telefon, doar acest PC. Telefonul primește numele și prețurile DLC-urilor lipsă și câte DLC-uri ai la fiecare joc. Jocurile ascunse rămân afară. |
| `remote_launch` (3.5.0) | `control` | Opțiuni de lansare pe telefoane: `all` = Toate telefoanele asociate / `control` = Doar telefoanele cu „Control” sau „Administrator” / `admin` = Doar telefoanele de administrator / `off` = Niciun telefon, doar acest PC. Doar de citit: opțiunile de lansare pot porni orice program, așa că se schimbă numai pe PC. Parolele și cheile din ele sunt acoperite cu negru, jocurile ascunse rămân pe dinafară. |
| `remote_players` (3.5.2) | `all` | Număr de jucători pe telefoane: `all` = Toate telefoanele asociate / `control` = Doar telefoanele cu „Control” sau „Administrator” / `admin` = Doar telefoanele de administrator / `off` = Niciun telefon, doar acest PC. Telefonul primește numele jocurilor tale, câți oameni le joacă și orele tale. Jocurile ascunse rămân pe dinafară. |
| `remote_cloud` (3.5.3) | `all` | Steam Cloud pe telefoane: `all` = Toate telefoanele asociate / `control` = Doar telefoanele cu „Control” sau „Administrator” / `admin` = Doar telefoanele de administrator / `off` = Niciun telefon, doar acest PC. Telefoanele văd jocurile cu numărul și dimensiunea fișierelor, niciodată numele sau conținutul lor. Copiile merg mereu pe PC. Jocurile ascunse rămân afară. |
| `remote_jotter` (3.5.5) | `control` | Notițe despre jocuri pe telefoane: `all` = Toate telefoanele asociate / `control` = Doar telefoanele cu „Control” sau „Administrator” / `admin` = Doar telefoanele de administrator / `off` = Niciun telefon, doar acest PC. Telefonul primește tot ce ai scris, notele tale, stările și orele, mereu criptat. Nu păstrează nimic din ele. Telefoanele care au voie să controleze pot și scrie. Jocurile ascunse rămân pe dinafară. |
| `remote_shops` (3.5.6) | `all` | Jocuri din alte magazine pe telefoane,: `all` = Toate telefoanele asociate / `control` = Doar telefoanele cu „Control” sau „Administrator” / `admin` = Doar telefoanele de administrator / `off` = Niciun telefon, doar acest PC. Telefonul primește numele, magazinele, dacă un joc este instalat, orele tale și potrivirea cu Steam. Nu primește niciodată un folder. Jocurile ascunse rămân pe dinafară. |
| `remote_companions` (3.5.8) | `control` | Programe pentru jocuri pe telefoane,: `all` = Toate telefoanele asociate / `control` = Doar telefoanele cu „Control” sau „Administrator” / `admin` = Doar telefoanele de administrator / `off` = Niciun telefon, doar acest PC. Telefonul vede numele programelor, dacă sunt deschise și ce s-a întâmplat ultima dată, niciodată un fișier sau folder. Telefoanele cu drept de control pot activa sau dezactiva un program. Nu pot nici să adauge, nici să pornească unul. |
| `remote_mods` (3.5.9) | `all` | Moduri din Atelier pe telefoane: `all` = Toate telefoanele asociate / `control` = Doar telefoanele cu „Control” sau „Administrator” / `admin` = Doar telefoanele de administrator / `off` = Niciun telefon, doar acest PC. Telefoanele văd modurile cu starea și mărimea lor, niciodată un folder de pe acest PC. Copiile ajung mereu pe PC. Jocurile ascunse rămân ascunse. |
| `remote_downloads` (3.4.6) | `all` | Cine vede descărcările Steam: `all` = Toate telefoanele asociate / `control` = Doar telefoanele cu „Control” sau „Administrator” / `admin` = Doar telefoanele de administrator / `off` = Niciun telefon, doar acest PC. Telefonul primește numele și dimensiunile a ceea ce descarcă și a descărcat Steam, viteza și dacă idle-ul face loc. Niciun folder. Un telefon cu drept de control poate pune idle-ul să facă loc sau să continue. |
| `remote_read_log` | pornit | Telefoanele cu „Doar privește” au voie să vadă jurnalul |
| `remote_phone_note` | pornit | Mesaj pe acest PC când se asociază un telefon |
| `remote_away_days` | 0 | Deconectează telefoanele nevăzute de atâtea zile (0 = niciodată) |
| `remote_patch_show` (2.9.4) | pornit | Arată data actualizării de securitate la telefoanele Android |
| `remote_patch_days` | 90 | Marchează actualizările de securitate mai vechi de atâtea zile (0 = niciodată) |
| `remote_relay_pair` (2.7.2) | pornit | Asociază telefoane noi prin cutia poștală |
| `remote_invite_minutes` | 10 | Asociere de oriunde: minute până expiră codul QR |
| `remote_invite_phones` | 1 | Asociere de oriunde: câte telefoane lasă înăuntru un cod QR |
| `chat_on` (2.5.8) | pornit | Mesagerie între acest PC și telefoane |
| `chat_between` | pornit | Telefoanele își pot scrie între ele |
| `chat_read_only` | pornit | Telefoanele care au voie doar să se uite pot scrie |
| `chat_road` | pornit | Și pe drum, prin cutia ta poștală Cloudflare |
| `chat_receipts` | pornit | Spune-le celorlalți ce am citit |
| `chat_sound` | pornit | Sunet la mesaje noi |
| `chat_secret` | oprit | Acoperă mesajele noi (strict secret) |
| `chat_enter` | pornit | Enter trimite, Shift + Enter face un rând nou |
| `chat_note` | `name` | Notificare la mesaje noi (`off`, `some`, `name`, `full`) |
| `chat_burn` | 0 | Mesajele noi se autodistrug după citire (`0`, `10`, `60`, `3600`, `86400`) |
| `chat_keep_days` | 0 | Șterge mesajele de pe acest dispozitiv după (`0`, `1`, `7`, `30`, `90`, `365`) |
| `chat_days` | 14 | Mesajele nelivrate așteaptă (`1`, `7`, `14`, `30`) |
| `chat_key_days` | 7 | Cheie nouă pentru scrisori după (`1`, `7`, `30`) |
| `chat_sync_what` (2.9.5) | `note, receipts, secret, burn, keep, keys, groups` | Aceleași setări pe toate dispozitivele: Partajate din mesagerie (`note` = Notificare la mesaje noi, `receipts` = Spune-le celorlalți ce am citit, `secret` = Acoperă mesajele noi (strict secret), `burn` = Mesajele noi se autodistrug după citire, `keep` = Șterge mesajele de pe acest dispozitiv după, `keys` = Cheie nouă pentru scrisori după, `groups` = Schimbă grupurile de pe orice dispozitiv) |
| `chat_sync_more` (2.9.7) | `news_others, news_tests, net_ask, update_told, update_back` | Aceleași setări pe toate dispozitivele: Partajate din celelalte setări (`news_others` = `update_log_others`, `news_tests` = `update_log_tests`, `net_ask` = `net_public_ip`, `update_told` = `update_tell_after`, `update_back` = `update_back_updates`) |
| `ping_keep` (2.3.3) | pornit | Ține un istoric al pingurilor |
| `ping_keep_days` | 365 | Păstrează pingurile (zile). 0 = pentru totdeauna. Se păstrează cel mult cele mai noi 4.000 de măsurători. |
| `nb_way` (2.9.6) | `calm` | Când să vină mesajul? `calm` = Adunate, de îndată ce nu mai vine nimic nou (recomandat), `every` = Adunate, la un interval fix, `daily` = Adunate, o dată pe zi, `each` = Imediat, fiecare separat (multe mesaje) |
| `nb_kinds` | `free, game` | Ce se adună: `free` = Pachete gratuite noi adăugate, `game` = Un joc și-a atins ținta, `other` = Tot restul (evenimente Steam, prețuri, întrerupere de internet …) |
| `nb_quiet_minutes` / `nb_max_minutes` | 5 / 60 | Nimic nou timp de (minute) / Dar nu aștepta mai mult de (minute) |
| `nb_every_minutes` / `nb_hour` | 60 / 18 | Interval (minute) / La această oră (0–23) |
| `nb_names` | 5 | Numește atâtea pachete sau jocuri (0 = doar numărul) |
| `nb_ver_way` (4.0.2) | `pace` | Versiuni noi ale acestui program: `pace` = Prima imediat, următoarele împreună (recomandat), `daily` = Adunate, o dată pe zi, `each` = Imediat, fiecare separat (multe mesaje) |
| `nb_ver_hours` / `nb_ver_hour` | 6 / 18 | Următorul mesaj cel mai devreme după (ore) / La această oră (0–23) |
| `push_enabled` (1.8.8) | oprit | Trimite mesaje pe telefon |
| `push_tell` | `game, finished, stopped, standby, free, notice, offline` | Ce se anunță: `game` = Un joc și-a atins ținta, `finished` = Totul gata, `stopped` = Oprit, a rămas ceva de făcut, `standby` = Se așteaptă jocuri noi, `free` = Pachete gratuite noi adăugate, `notice` = Evenimente Steam (oferte, stickere, date), `offline` = Alarmă: PC-ul nu mai poate fi contactat, `started` = A pornit ceva |
| `push_topic` | – | Canal privat (ține-l secret ca pe o parolă) |
| `push_server` / `push_token` | `https://ntfy.sh` / – | server ntfy / Token de acces (opțional) |
| `push_offline_minutes` / `push_offline_running` | 30 / pornit | Alarmă de offline după (minute) / Alarmă de offline doar cât timp rulează ceva |
| `push_names` / `push_pc_name` | pornit / oprit | Menționează numele jocurilor / Menționează numele acestui PC |
| `push_collect_minutes` | 5 | Adună jocurile gata timp de (minute, 0 = spune imediat) |
| `push_priority` | 3 | Importanță (1 = fără sunet, 5 = urgent) |
| `push_quiet` / `push_quiet_from` / `push_quiet_to` | oprit / 22 / 8 | Ore de liniște: ajung fără sunet / Liniște de la (ora) / Liniște până la (ora) |
| `push_alarm_loud` | oprit | Alarma de offline are voie să sune și atunci |
| `push_day_max` | 100 | Cel mult atâtea mesaje pe zi |
| `push_click` | pornit | Atingerea unui mesaj deschide aplicația noastră de telefon |
| `out_discord_on` / `out_telegram_on` / `out_home_on` / `out_web_on` | oprit | Noutăți pe Discord, Telegram și altele – Trimite noutățile aici (2.6.0) |
| `out_discord_tell` / `out_telegram_tell` / `out_home_tell` / `out_web_tell` | `game, finished, stopped, standby, free, event, check, limit, net, morning, price, giveaway, release, news, power, paid, cards, wish, saves, level, steam, shots, room, diary, trophy, pile, download, gone, addon, players, cloud, mods, shops` | Ce se anunță: `game` = Un joc și-a atins ținta, `finished` = Totul gata, `stopped` = Oprit, a rămas ceva de făcut, `standby` = Se așteaptă jocuri noi, `free` = Pachete gratuite noi adăugate, `event` = Evenimente Steam (oferte, stickere, date), `check` = Fir de alarmă: supraveghează timpul de joc, `limit` = Toate locurile Steam sunt ocupate, `net` = Întrerupere de internet, `morning` = Raportul de dimineață, `price` = Alarmă de preț, `giveaway` = Jocuri gratuite în alte magazine, `release` = Calendarul lansărilor, `news` = Știri despre jocurile tale, `power` = Repausul PC-ului, `started` = A pornit ceva, `paid` = Prețuri plătite (3.3.0), `cards` = Paznicul cartonașelor (3.3.1), `wish` = Listă de dorințe și alarmă de oferte (3.3.3), `saves` = Copiază automat salvările (3.3.4), `level` = Nivel Steam (3.3.5), `steam` = Verificare Steam (3.3.7), `shots` = Copiază automat capturile de ecran (3.3.8), `room` = Fă loc pe unitățile pline (3.4.0), `diary` = Jurnal de joc (3.4.1), `trophy` = Vitrină cu trofee (3.4.3), `pile` = Mormanul rușinii (3.4.4), `download` = Descărcări Steam (3.4.6), `gone` = Nu mai sunt de vânzare (3.4.7), `addon` = DLC-urile jocurilor tale (3.4.9), `players` = Număr de jucători (3.5.2), `cloud` = Salvări în Steam Cloud (3.5.3), `mods` = Moduri din Atelier (3.5.9), `shops` = Jocuri din alte magazine (3.5.6) |
| `out_discord_names` / `out_telegram_names` / `out_home_names` / `out_web_names` | pornit | Menționează numele jocurilor |
| `out_discord_silent` / `out_telegram_silent` / `out_home_silent` / `out_web_silent` | oprit | Ajung mereu fără sunet |
| `out_discord_url` / `out_discord_card` | – / pornit | Discord: URL webhook (ține-l secret) / Ca un card colorat în loc de text simplu |
| `out_telegram_token` / `out_telegram_chat` / `out_telegram_topic` | – / – / 0 | Telegram: Tokenul botului tău / Numărul chatului sau @canal / Subiectul unui grup (număr, 0 = niciunul) |
| `out_home_way` | `panel` | Home Assistant: Ajunge ca: `panel` = Notă în Home Assistant, `notify` = Mesaj către un dispozitiv (notify), `event` = Eveniment pentru automatizări, `webhook` = Webhook (fără token) |
| `out_home_url` / `out_home_token` / `out_home_service` / `out_home_hook` | – | Adresa Home Assistant / Token de acces de lungă durată / Serviciu, de exemplu mobile_app_my_phone / ID-ul webhook-ului (ține-l secret) |
| `out_web_url` / `out_web_token` | – | Adresa ta proprie (webhook): Adresă (https://…) / Token de acces (opțional, trimis ca Bearer) |
| `out_web_form` | `json` | Format: `json` = JSON cu toate detaliile, `slack` = Slack (și Mattermost, Rocket.Chat), `text` = Text simplu |
| `out_home_alive` / `out_web_alive` | 0 | Semn de viață la fiecare (minute, 0 = niciunul) |
| `out_quiet` / `out_quiet_from` / `out_quiet_to` | oprit / 22 / 8 | Ore de liniște: ajung fără sunet / Liniște de la (ora) / Liniște până la (ora) |
| `out_collect_minutes` / `out_pc_name` / `out_day_max` | 5 / oprit / 200 | Adună jocurile gata timp de (minute, 0 = spune imediat) / Menționează numele acestui PC / Cel mult atâtea mesaje pe zi |
| `phone_login` (2.0.3) | pornit | Autentificare Steam cu telefonul: Permite autentificarea cu telefonul |
| `phone_login_keep` | pornit | Păstrează această autentificare criptată și reînnoiește-o singur |
| `phone_login_notify` | pornit | Spune-i telefonului când este nevoie de autentificare |
| `phone_login_screen` | pornit | Arată codul QR pe ecranul PC-ului |
| `phone_login_warn` | pornit | Avertizează din timp când autentificarea nu se mai poate reînnoi singură |
| `phone_login_minutes` | 5 | Așteaptă aprobarea (minute) (1–30) |
| `phone_login_name` | – | Numele pe care îl arată Steam pentru acest PC (gol = automat) |
| `morning_enabled` (1.9.6) | pornit | Raportul de dimineață: Trimite raportul |
| `morning_hour` / `morning_minute` | 8 / 0 | Ora (0–23) / Minutul (0–59) |
| `morning_days` | [0,1,2,3,4,5,6] | În aceste zile |
| `morning_late_hours` | 6 | PC-ul era oprit: trimite totuși până la atâtea ore mai târziu (0 = doar la timp) |
| `morning_parts` | `hours, games, free, ach, errors, now, total, joke` | Ce conține: `hours` = Ore jucate, `games` = Jocurile cu cele mai multe ore, `free` = Jocuri gratuite noi, `ach` = Realizări noi, `errors` = Erori, `now` = Ce rulează chiar acum, `total` = Timp total de joc, `joke` = O replică de încheiere |
| `morning_top` | 3 | Cel mult atâtea nume pe rând |
| `morning_skip_empty` | oprit | Nu trimite nimic când nu s-a întâmplat nimic |
| `morning_phone` / `morning_desktop` | pornit / oprit | Mesaj pe telefon / Mesaj pe acest PC |
| `morning_push_names` | oprit | Trimite și numele jocurilor prin serverul push străin (ntfy) |

## Asistenți AI (MCP)
| Cheie | Implicit | Înțeles |
|---|---|---|
| `ai_enabled` | oprit | asistenți AI pornit/oprit |
| `ai_control` | oprit | permite controlul (oprit = doar citire) |
| `ai_port` | 8766 | port (doar 127.0.0.1) |
| `ai_key` | – | cheia punctului de acces |
| `ai_blocked_tools` | `[]` | Ce are voie să folosească un AI: Debifează ceva și nicio aplicație AI nu îl mai vede. Totul bifat = recomandat. |
| `ai_max_page` | 200 | Cele mai multe intrări pe răspuns (10–1000) |
| `ai_lock_tries` | 10 | Chei greșite până la blocare (3–100) |
| `ai_lock_seconds` | 60 | Durata blocării în secunde (10–3600) |
| `ai_plugin_link` | oprit | Lasă extensia/pluginul Claude să găsească singur adresa și cheia (un fișier doar pentru contul tău de utilizator) |

## Extensie de browser (2.7.8)

Arată pe paginile Steam din browserul tău cât de departe e un joc aici: ore, țintă, realizări, dacă rulează sau nu. Un clic îl pornește sau îl oprește.

| Cheie | Implicit | Înțeles |
|---|---|---|
| `browser_enabled` | oprit | Lasă extensia de browser să intre |
| `browser_control` | pornit | Extensia poate porni și opri jocuri. Dezactivat: doar se uită. Nu poate debloca niciodată realizări, iar jocurile pe care le-ai lăsat deoparte rămân deoparte. |
| `browser_port` | 8767 | port (doar 127.0.0.1) |
| `browser_key` | – | cheia punctului de acces |
| `browser_lock_tries` | 10 | Chei greșite până la blocare (3–100) |
| `browser_lock_seconds` | 60 | Durata blocării în secunde (10–3600) |

## Linie de comandă și mod server (1.5.5)
| Cheie | Implicit | Înțeles |
|---|---|---|
| `cli_enabled` | pornit | Această fereastră răspunde liniei de comandă (recomandat) |
| `cli_achievements` | pornit | Comenzile au voie să pornească deblocarea realizărilor (de fiecare dată doar cu --yes) |
| `server_start` | `playtime` | Modul server pornește `playtime` / `achievements` / `both` / `resume` / `none` |
| `server_wait_minutes` | 10 | Minute de așteptare după Steam și autentificarea lui la pornire (0 = nelimitat) |
| `server_check_seconds` | 60 | Secunde între două verificări dacă Steam mai este acolo (0 = niciodată) |
| `server_status_minutes` | 30 | Minute între două rânduri de stare în jurnal (0 = niciodată) |
| `server_exit_when_done` | oprit | Încheie modul server când nu mai este nimic de făcut |
| `server_remote` | pornit | Modul server deservește și telecomanda de pe telefon (când este pornită) |
| `server_ai` | pornit | Modul server deservește și asistenții AI (când sunt porniți) |

## Cache-uri
**Totul la Setări → „Cache și catalogul Steam”:** Opțiunile pentru inventar, istoric, prețuri de piață, pachete de jocuri, ProtonDB, timp de parcurgere, rate de realizări, familie, clasamente, ping-uri și imagini erau împrăștiate pe alte pagini și ferestre. S-au mutat aici, sortate pe teme; toate valorile tale au rămas cum erau. (2.4.3)

| Cheie | Implicit | Înțeles |
|---|---|---|
| `cache_storage` | `file` | `file` = `steam_cache.db`, `memory` = doar memorie, refăcut după fiecare pornire (1.3.1) |
| `catalog_memory` | `auto` | cât din catalogul Steam stă în RAM: `full` = tot, `part` = doar partea activă, `auto` = depinde de memoria RAM instalată (2.0.2) |
| `catalog_memory_auto_gb` | `24` | `auto`: totul în RAM de la atâția GB în sus (2–1024) |
| `catalog_memory_entries` | `5000` | `part`: aplicații ale căror date complete rămân în RAM (500–400000) |
| `cache_refresh` | `{}` | regulă de actualizare pe cache: `auto`, `never` sau la fiecare N `minutes`/`hours`/`days` după ce este complet; minimum 60 min (catalog, verificarea profilului, Pachete gratuite) sau 15 min (1.3.1) |
| `catalog_prices` | `false` | ține prețul actual și cel mai mic preț istoric al fiecărei aplicații plătite din catalog, cel mult o dată pe zi (1.3.1) |
| `profile_scan_scope` | `catalog` | ce jocuri acoperă verificarea profilului Steam: `library` = doar biblioteca ta, `catalog` = biblioteca ta, apoi restul catalogului Steam (recomandat); răspunsurile ei rămân proaspete cel puțin 7 zile, orice ar spune `cache_refresh` (1.4.6) |
| `profile_page_delay` | `2.0` | secunde între două pagini din magazin la verificarea profilului Steam, 1–60 (1.4.6) |

## Programe orare pentru idle
| Cheie | Implicit | Înțeles |
|---|---|---|
| `schedule_enabled` | `false` | programe orare pornit/oprit (1.3.8) |
| `schedule_rules` | `[]` | până la 50 de reguli: `name`, `enabled`, `action` (`allow`/`block`), `days` (0 = luni), `start`/`end` (`HH:MM`, sfârșit înainte de început = peste miezul nopții, egale = toată ziua), `modes` (`playtime`, `achievements`, `cards`, `free`), `date_from`/`date_until` (`YYYY-MM-DD[ HH:MM]`), `max_parallel` (0 = neschimbat) |
| `schedule_modes` | `{}` | pe funcție: `outside` (`pause`, `stop`, `ignore`) și `auto_start` |
| `schedule_log` | `true` | scrie fiecare comutare în jurnal |
| `schedule_apply_parallel` | `true` | regulile pot micșora numărul de jocuri simultane |

## Jurnal
| Cheie | Implicit | Înțeles |
|---|---|---|
| `debug_log_level` | `important` | `off` / `important` / `all` |
| `log_rotate_mb` | 10 | împarte jurnalul la această mărime, 0 = niciodată |
| `log_keep_files` | 3 | părți vechi păstrate, 0 = toate |

## Editor de statistici și realizări (1.3.7)
| Cheie | Implicit | Înțeles |
|---|---|---|
| `stats_editor_enabled` | `true` | oferă editorul de statistici (clic dreapta → *Editează statisticile*) |
| `stats_confirm` | `always` | întreabă înainte de salvare: `always` / `warnings` / `never` |
| `stats_respect_limits` | `true` | păstrează min./max. jocului |
| `stats_respect_increment_only` | `true` | păstrează „poate doar să crească” (`false` = doar avertizează) |
| `stats_respect_max_change` | `true` | avertizează la salturi mai mari decât permite jocul pe salvare |
| `stats_edit_protected` | `false` | schimbă totuși statisticile protejate |
| `stats_show_protected` / `stats_show_avgrate` | `true` / `true` | arată statisticile protejate / rate medii |
| `stats_warn_percent` / `stats_warn_absolute` | 1000 / 1000000 | avertizează de la o schimbare de atâtea procente / această cantitate, 0 = niciodată |
| `stats_backup` / `stats_backup_keep` | `true` / 20 | copiază înainte de salvare / copii păstrate pe joc, 0 = toate |
| `stats_reset_enabled` / `stats_reset_achievements_too` | `false` / `false` | arată *Resetează tot* / resetează și realizările |
| `stats_save_wait_seconds` | 5 | secunde de așteptat până când Steam a salvat |
| `stats_float_decimals` | 2 | zecimale afișate |
| `achv_confirm` / `achv_fetch_percent` | `true` / `true` | întreabă înainte de deblocare/blocare / încarcă procentele mondiale |
| `achv_default_filter` | `all` | filtru la deschidere: `all` / `unlocked` / `locked` / `reachable` / `closed` |
| `achv_allow_protected` | `false` | schimbă totuși realizările protejate |
| `achv_allow_closed` | `false` | Încearcă și realizările din DLC-urile lipsă și pe cele arhivate (2.5.9) |
