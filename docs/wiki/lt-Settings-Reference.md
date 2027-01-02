# Nustatymų žinynas

Visi nustatymai laikomi faile `config.json` duomenų aplanke. Pavadinimas, parašytas kaip `code`, yra raktas faile.

Plačiame ekrane nustatymų puslapis savo grupes rodo ne daugiau kaip trimis stulpeliais: Python nuo maždaug 2100 px lango pločio (du – nuo 1300 px). Siauresni langai lieka prie vieno stulpelio.

## Bendra
| Raktas | Numatytasis | Reikšmė |
|---|---|---|
| `api_key` | tuščia | Steam Web API raktas (nebūtinas, 32 ženklai) |
| `steam_id` | savaime | jūsų 17 skaitmenų SteamID64 |
| `language` | savaime | programos kalba: tuščia = sistemos kalba (kitaip anglų) arba viena iš `en` `de` `fr` `es` `it` `pt-BR` `nl` `pl` `ru` `uk` `tr` `ja` `zh-CN` `zh-TW` `ko` `ar` `hi` `id` `vi` `th` `bn` `ur` `es-419` `pt-PT` `ms` `cs` `hu` `ro` `sv` `el` `bg` `da` `fi` `nb` `hr` `sk` `lt` `sl` `lv` `et` `ga`; įsigalioja paleidus iš naujo (1.4.0) |
| `language_autofetch` | įjungta | Savaime parsiųsti trūkstamas kalbas. Pasirinktą kalbą, kalbą, kuri po naujinimo paseno, ir kalbą, kurios prašo telefonas. Be šito – tik kai pasakote. (3.6.0) |
| `setup_show` | `first` | Rodyti sąrankos asistentą: `first` (Tik pirmą kartą), `always` (Kaskart paleidus), `never` (Niekada). Jis žingsnis po žingsnio pereina svarbiausius nustatymus. Paleidus kartu su kompiuteriu ar po naujinimo jis pats niekada neatsidaro. (2.9.1) |
| `steam_path` | savaime | Steam aplankas |
| `steam_library` | `steamclient` | `steamclient` = pačios Steam `steamclient64.dll` (rekomenduojama); `game` = derinimas: kurio nors žaidimo `steam_api64.dll`, kitaip pačios Steam failas. Senoji reikšmė `auto` tampa `steamclient` |
| `check_updates` | įjungta | `update_mode` = `off`: Toliau ieškoti naujų versijų ir tik pranešti |
| `update_mode` | `load` | Automatiniai naujinimai: `off` = Išjungta, `load` = Tik parsiųsti ir pranešti, kai naujinimas paruoštas (rekomenduojama), `auto` = Diegti savaime, veikiantys žaidimai veikia toliau (1.7.7) |
| `update_check_start` / `update_check_plan` | true / `every` | Ieškoti naujinimų paleidus programą / Ieškoti naujinimų, kol programa veikia: `every` = Vis iš naujo po kurio laiko (rekomenduojama), `push` = Kai tik išeina versija (push) (1.7.7, 1.8.5) |
| `update_check_every` / `update_check_unit` | 6 / `hours` | Ieškoti kas (1–999) / Vienetas: `minutes` = minučių, `hours` = valandų, `days` = dienų, `weeks` = savaites, `months` = mėnesius (30 dienų) (1.7.7) |
| `update_push_rest_hours` / `update_push_spread_seconds` | 24 / 30 | Push: dėl viso pikto vis tiek ieškoti kas (valandų) / Push: gavus pranešimą palaukti atsitiktinį laiką iki (sekundžių) (1.8.5) |
| `update_install_when` / `update_quiet_minutes` | `unused` / 5 | Tinkamas metas: `unused` = Kai kurį laiką nesinaudojau šia programa (rekomenduojama), `away` = Kai prie kompiuterio nieko nėra (nei pelės, nei klaviatūros), `no_games` = Kai čia neveikia joks žaidimas, `start` = Tik iškart paleidus programą, `now` = Iškart, kai tik parsiųsta / Tiek palaukti nenaudojant (minučių) (1.7.7) |
| `update_hours_on` / `update_hours_from` / `update_hours_to` | false / 2 / 7 | Diegti tik tam tikromis dienos valandomis / Nuo (valanda, 0–23) / Iki (valanda, 0–23) (1.7.7) |
| `update_countdown_seconds` / `update_later_hours` / `update_tell_after` | 30 / 4 / true | Pranešti tiek anksčiau (sekundžių, 0 = visai ne) / „Vėliau“ reiškia: vėl klausti po (valandų) / Paskui pranešti, kas įdiegta (1.7.7) |
| `qt_update_note` | `system` | Rodyti naujinimų pranešimus: `system` = Kaip Windows pranešimą, `window` = Programos lange, `both` = Abu. Jei Windows pranešimą pasilieka sau (išjungta, susikaupimo seansas), jis pasirodo lange. (2.3.5) |
| `qt_title_update` / `qt_title_log` | true / true | Naujinimo mygtukas antraštės juostoje / Pakeitimų sąrašo mygtukas antraštės juostoje (2.3.5) |
| `qt_title_click` | `now` | Spustelėjus „Atnaujinti į v…“: `now` = Atnaujina iškart, `window` = Pirmiausia parodo, kas nauja (2.3.5) |
| `qt_update_card` | true | Maža kortelė, kol lango nėra dėl naujinimo. Praneša, kad vyksta naujinimas. Nerodoma, jei langas buvo paslėptas ar sumažintas. (2.3.5) |
| `update_min_age_hours` / `update_min_gap_hours` | 0 / 0 | Diegti tik versijas, išleistas bent prieš (valandų) / Tarp dviejų automatinių naujinimų palikti bent tiek laiko (valandų) (1.7.7) |
| `update_unfinished` | `previous` | Kai naujausia versija dar kuriama: `previous` = Imti naujausią baigtą versiją (rekomenduojama), `wait` = Laukti naujausios versijos, `early` = Imti ją, kai tik atsiranda failas šiam kompiuteriui (1.7.1) |
| `update_pending_minutes` | 15 | Kol versija kuriama, vėl žiūrėti kas (minučių) (1.7.1) |
| `update_log_language` / `update_log_others` / `update_log_tests` | "" / false / false | Pakeitimų sąrašo kalba („“ = Kaip programos) / Pakeitimų sąrašas: rodyti ir telefono programėlę / Pakeitimų sąrašas: rodyti ir eilutes apie naujus testus (1.7.1) |
| `update_back_updates` | „stay“ | Automatiniai naujinimai grįžus į senesnę versiją: `stay` = Išjungti, bet toliau pranešti apie naujas versijas / `quiet` = Išjungti ir neieškoti naujų versijų / `keep` = Palikti kaip yra (gali iškart vėl pakelti programą) (2.2.0) |
| `update_back_backup` / `update_back_keep` | true / 5 | Prieš grįžtant į senesnę versiją nukopijuoti nustatymus ir sąrašus / Palikti tiek šių kopijų, 1–50 (2.2.0) |
| `setup_live_update` / `setup_live_wait_minutes` | true / 10 | Jūsų paleista diegyklė gali atnaujinti veikiančią programą: žaidimai tęsiasi, programa pasileidžia iš naujo pati. Išjungta: diegyklė paklausia ir pirmiausia uždaro programą, kaip anksčiau. Tada žaidimai sustoja. / Kiek daugiausia laukti diegyklės (minučių), 1–60 (1.7.3) |
| `autostart` | išjungta | paleisti kartu su kompiuteriu (vienas prisijungimo įrašas kiekvienam leidimui) |
| `autostart_resume` | įjungta | paleidus iš naujo, tęsti veikusius režimus |
| `autostart_minimized` | įjungta | paleidus kartu su kompiuteriu, pradėti sumažintai |
| `autostart_delay` | 60 | kiek sekundžių laukti po prisijungimo prieš tęsiant (0–900); laukia ir Steam |
| `start_order` | `staged` | `staged` = pirma langas ir apžvalga, visa kita – po vieną, `together` = viskas iškart (2.0.4) |
| `start_wait_seconds` | `3` | `staged`: kiek sekundžių laukti, kai apžvalga jau parodyta (0–120) |
| `start_pause_seconds` | `2` | `staged`: sekundės tarp dviejų dalių (0–60) |
| `start_limit_seconds` | `90` | `staged`: po tiek sekundžių tęsti ir be apžvalgos (10–600) |
| `start_pages` | `quiet` | Puslapiai už apžvalgos: `quiet` = Sukurti juos ramią akimirką po paleidimo (rekomenduojama) · `needed` = Tik kai juos atidarau (taupo atmintį) · `together` = Visi dar prieš pasirodant langui (2.5.6) |
| `start_pages_seconds` | `1` | `quiet`: Pelė turi ilsėtis tiek prieš kitą puslapį (sekundžių) (0–30) (2.5.6) |
| `close_action` | klausti | ką daro lango mygtukas X: `ask`, `tray` (veikti toliau prie laikrodžio) arba `quit` |
| `minimize_to_tray` | išjungta | sumažinimo mygtukas langą taip pat paslepia prie laikrodžio |
| `tray_always` | įjungta | Visada rodyti piktogramą prie laikrodžio, kol programa veikia (1.8.7) |
| `tray_keep_shown` | įjungta | Palikti piktogramą įjungtą užduočių juostos nustatymuose (2.7.0) |
| `remember_window` | įjungta | vėl atidaryti tame pačiame monitoriuje, toje pačioje vietoje ir tokio pat dydžio, išskleistą ar per visą ekraną kaip paskutinį kartą |
| `stop_all_buttons` | `both` | Mygtukai lange (1.9.7): `both` = Abu (rekomenduojama) / `stop` = Tik „Sustabdyti viską“ / `quit` = Tik „Sustabdyti viską ir išeiti“ / `none` = Nė vieno (lieka meniu prie laikrodžio) |
| `stop_all_hold` | `manual` | Savaiminiai paleidimai po to: `manual` = Ilsisi, kol ką nors paleisiu (rekomenduojama) / `minutes` = Ilsisi nustatytą laiką / `none` = Leidžiami iškart (tvarkaraštis gali vėl paleisti) |
| `stop_all_hold_minutes` | 60 | Poilsio minutės |
| `stop_all_parts` | `playtime, achievements, free, cards, tools, events, pictures, scans` | Ką sustabdo „Sustabdyti viską“: `playtime` = Žaidimo laikas / `achievements` = Pasiekimai / `free` = Nemokami paketai / `cards` = Kolekcinės kortelės / `tools` = Turgus, raktai ir licencijų tvarkymas / `events` = Renginių pagalbininkas / `pictures` = Parduotuvės paveikslėlių siuntimas / `scans` = Paieškos (katalogas, nemokamų sąrašas, kainos, norų sąrašas) |
| `stop_all_ask` | `never` | Prieš sustabdant paklausti: `never` = Niekada, pakanka vieno spustelėjimo (rekomenduojama) / `running` = Tik kol kas nors veikia / `always` = Visada |
| `stop_quit_ask` | `never` | Prieš sustabdant ir išeinant paklausti: `never` = Niekada, pakanka vieno spustelėjimo (rekomenduojama) / `running` = Tik kol kas nors veikia / `always` = Visada |
| `stop_quit_wait_seconds` | 15 | Kiek sekundžių išeinant duoti žaidimams tvarkingai baigti |
| `stop_quit_resume` | įjungta | Kitas savaiminis paleidimas tęsia tai, kas veikė |
| `stop_quit_server` | įjungta | Baigti ir fone veikiantį serverio režimą |
| `ui_window` | `qt` | Python (nuo 1.5.8 iki 2.2.7): kuris langas atsidarė. Nuo 2.2.8 neveikia, liko tik Qt langas |
| `qt_design`, `qt_theme`, `qt_accent`, `qt_glow*` | `fluent`, `auto`, `#66c0f4`, `window` | Python (1.5.8): dizainas, savos spalvos ir aplink bėganti šviesa (vieta, stilius, spalvos, greitis, plotis …) |
| `rgb_sync` (2.0.9) | išjungta | Python: Derinti kompiuterio apšvietimą su programa. Bandomoji funkcija: su tikrais RGB įrenginiais dar neišbandyta. Ar jums veikia, ar ne, parašykite mums GitHub įraše. |
| `rgb_source` | `auto` | Ryšys: `auto` = Savaime: OpenRGB, kitaip Windows, `openrgb` = Tik OpenRGB, `windows` = Tik Windows Dynamic Lighting |
| `rgb_host` / `rgb_port` | `127.0.0.1` / 6742 | OpenRGB serverio adresas / OpenRGB serverio prievadas |
| `rgb_effect` | `app` | Efektas: `app` = Kaip lange, `loop`, `comet`, `pulse`, `static` |
| `rgb_colors` | `app` | Spalvos: `app` = Kaip lange, `design`, `accent`, `rainbow` |
| `rgb_spread` | `device` | Kaip paskirstoma šviesa: `device` = Kiekvienas įrenginys rodo pilną ratą, `chain` = Viena šviesa bėga per visus įrenginius, `same` = Visos lemputės tos pačios spalvos |
| `rgb_when` | `always` | Kada kompiuteris šviečia: `always` = Visada, `window` = Tik kol šis langas priekyje, `games` = Tik kol veikia žaidimai |
| `rgb_brightness` | 100 | Ryškumas (procentais), 5–100 |
| `rgb_seconds` / `rgb_fps` | 0 / 30 | Sekundės vienam ratui (0 = kaip lange) / Vaizdai per sekundę (rekomenduojama 30) |
| `rgb_reverse` / `rgb_restore` | išjungta / įjungta | Bėgti į kitą pusę / Po to grąžinti senąjį apšvietimą |
| `rgb_skip` | [] | Dalyvaujantys įrenginiai: ✗ |
| `qt_smooth_scroll`, `qt_scroll_*`, `qt_row_height`, `qt_font_scale` | true, `row`, 30, 100 | Python (1.5.8): sklandus slinkimas, sustoti ties visa eilute, eilučių vienam ratuko žingsniui, eilutės aukštis, teksto dydis |
| `qt_font` | `""` | Šriftai – Teksto šriftas (3.6.1) |
| `qt_font_title` | `""` | Šriftai – Antraščių šriftas (3.6.1) |
| `qt_font_list` | `""` | Šriftai – Sąrašų šriftas (3.6.1) |
| `qt_font_mono` | `""` | Šriftai – Kodo ir bėgančių skaitmenų šriftas (3.6.1) |
| `font_folders` | `[]` | Šriftai – Savi aplankai (3.6.1) |
| `font_web` | įjungta | Šriftai – Rodyti nemokamus šriftus, kuriuos galima įkelti (3.6.1) |
| `font_shuffle` | `false` | Šriftai – Keisti šriftą atsitiktinai (3.6.6) |
| `font_shuffle_every` | `1` | Šriftai – Keisti kas (3.6.6) |
| `font_shuffle_unit` | `"days"` | Šriftai – Vienetas (3.6.6) |
| `font_shuffle_from` | `"program"` | Šriftai – Iš kurių šriftų (3.6.6) |
| `font_shuffle_parts` | `"one"` | Šriftai – Kas keičiasi (3.6.6) |
| `font_shuffle_kinds` | `sans, serif, display, hand, mono, other` | Šriftai – Kokių rūšių (3.6.6) |
| `font_shuffle_start` | `false` | Šriftai – Ir kaskart paleidžiant programą (3.6.6) |
| `font_shuffle_fair` | `true` | Šriftai – Nė vieno du kartus, kol nebuvo visų eilė (3.6.6) |
| `font_shuffle_tell` | `true` | Šriftai – Trumpai pasakyti, koks šriftas dabar (3.6.6) |
| `font_favourites` | `[]` | Šriftai – Mėgstami (3.6.6) |
| `font_sample` | `""` | Šriftai – Jūsų bandomasis tekstas (3.6.6) |
| `font_sample_size` | `22` | Šriftai – Jūsų bandomasis tekstas (px) (3.6.6) |
| `font_sample_list` | `false` | Šriftai – Ir sąraše (3.6.6) |
| `qt_list_zoom`, `qt_ui_zoom`, `qt_nav_open` | 115, 100, true | Python (1.7.9): sąrašų ir viso lango mastelis procentais, meniu su pavadinimais |
| `qt_zoom_snap` | `true` | Mastelio žingsniai derinami prie pilnų eilučių (rekomenduojama) (3.0.5) |
| `qt_zoom_rows` | `1` | Kiek eilučių daugiau ar mažiau vienam mastelio žingsniui (rekomenduojama 1), 1–5 (3.0.5) |
| `review_top` | 8 | Metų apžvalga: Budėjimo sąrašo žaidimai (3–12) (Python, 1.9.8) |
| `review_ach_runs` | įjungta | Metų apžvalga: Skaičiuoti eigas, kurios tik atrakina pasiekimus (Python, 1.9.8) |
| `review_names` | įjungta | Metų apžvalga: Rodyti žaidimų pavadinimus (ir išsaugotuose paveikslėliuose) (Python, 1.9.8) |
| `review_humor` | įjungta | Metų apžvalga: Rekomendacinis laiškas su pamerkimu (Python, 1.9.8) |
| `review_animate` | įjungta | Metų apžvalga: Puslapiai ir antspaudas juda (Python, 1.9.8) |
| `review_remind` | įjungta | Metų apžvalga: Priminti apie ją per Naujuosius (Python, 1.9.8) |
| `review_steam` | įjungta | Metų apžvalga: Puslapis su Steam Replay skaičiais. Atidarius metų apžvalgą paklausia Steam jūsų Replay. Nieko iš to neišsaugoma. (2.6.8) |
| `review_steam_compare` | įjungta | Metų apžvalga: Šalia rodyti pačios programos skaičius (2.6.8) |
| `review_steam_months` | įjungta | Metų apžvalga: Valandos per mėnesį, Steam skaičiavimu (2.6.8) |
| `review_steam_top` | 5 | Metų apžvalga: Daugiausia žaisti žaidimai, Steam skaičiavimu (0–10) (2.6.8) |
| `review_steam_open` | `browser` | Metų apžvalga: Atidaryti pačios Steam puslapį: `browser` = naršyklėje, `steam` = programoje Steam (2.6.8) |
| `qt_scroll_style` / `qt_row_cache` | `direct` / įjungta | Python: Slydimo pojūtis: `direct` = Prasideda iškart, baigiasi švelniai (rekomenduojama), `soft` = Prasideda ir baigiasi švelniai / Nupieštas eilutes laikyti paruoštas (švelnesnis slinkimas, rekomenduojama) (1.7.2) |
| `row_numbers` | įjungta | Python: Numeruoti žaidimų sąrašų eilutes (tik orientyras slenkant, nieko nerikiuoja) (1.7.6) |
| `test_appid` | 480 | bandymo mygtuko žaidimas |
| `account_confirm` / `account_show_login` / `account_allow_unsaved` | įjungta / išjungta / išjungta | Paklausti prieš perjungiant / Rodyti prisijungimo vardus / Leisti ir paskyras be įsiminto prisijungimo (tada Steam paprašys slaptažodžio) |
| `account_after` | `none` (`same`, `last`) | Steam paskyros – Po perjungimo: `none` = Nieko nepaleisti, `same` = Tęsti tai, kas veikė prieš tai, `last` = Paleisti tai, kas toje paskyroje veikė paskutinį kartą |
| `account_parts` | `lists, free, targets, library` | Kiekvienai paskyrai atskirai: `lists` = Užbaigti žaidimai, `free` = Nemokamų paketų istorija, `targets` = Žaidimo laiko ir pasiekimų nustatymai, `library` = Išimtys ir bibliotekos filtrai |
| `account_start_steam` / `account_silent` / `account_go_online` | įjungta / įjungta / įjungta | Po to vėl paleisti Steam / Paleisti Steam sumažintą / Išjungti šios paskyros Steam neprisijungus režimą |
| `account_force_close` / `account_shutdown_seconds` / `account_login_seconds` / `account_backup_keep` | išjungta / 60 / 120 / 10 | Uždaryti Steam jėga, jei ji neužsidaro (debesies išsaugojimai gali likti nepilni) / Kiek sekundžių laukti, kol Steam užsidarys / Kiek sekundžių laukti prisijungimo / Kiek atsarginių kopijų laikyti (0 = visas) |
| `shots_show` | `all` | Ekrano kopijos: `all` = Visi paveikslėliai, `local` = Tik neįkelti, `uploaded` = Tik įkelti, `unlisted` = Tik tie, kurių trūksta Steam sąraše |
| `shots_sort` | `newest` | Ekrano kopijos – Tvarka: `newest` = Pirmiausia naujausi, `oldest` = Pirmiausia seniausi, `largest` = Pirmiausia didžiausi, `smallest` = Pirmiausia mažiausi |
| `shots_double` / `workshop_double` | `open` / `web` | Dukart spustelėjus: `open` = Atviri, `folder` = Atidaryti aplanką, `steam` = Steam ekrano kopijų tvarkyklė / `web` = Workshop puslapis, `steam` = Atidaryti programoje Steam, `folder` = Atidaryti aplanką |
| `shots_thumb_size` / `shots_autoscan` / `shots_all_accounts` | `160` / įjungta / išjungta | Peržiūros plotis pikseliais / Nuskaityti atidarius puslapį / Rodyti visas šio kompiuterio Steam paskyras |
| `shots_export_kind` / `shots_export_readable` / `shots_export_folders` | `zip` / įjungta / įjungta | Eksportuoti: `zip` = Vienas ZIP failas, `folder` = Aplankas / Failus vadinti pagal žaidimą ir datą / Po aplanką kiekvienam žaidimui |
| `shots_add_date` / `shots_add_quality` / `shots_add_max_side` | `file` / `90` / `0` | Paveikslėlių pridėjimas: `file` = Naudoti failo datą, `now` = Naudoti šiandienos datą / JPG kokybė procentais / Ilgoji kraštinė pikseliais (0 = tiek, kiek leidžia Steam) |
| `shots_backup_dir` / `shots_backup_keep` | "" / `20` | Atsarginių kopijų aplankas / Kiek atsarginių kopijų laikyti (0 = visas) |
| `workshop_show` / `workshop_titles` | `all` / įjungta | Workshop: `all` = Visi įrašai, `outdated` = Tik tie, kurių laukia naujinimas, `problems` = Tik su problema, `orphan` = Tik neįdiegti žaidimai / Klausti Steam pavadinimų ir naujausių versijų |
| `event_mode` | `remind` (`off`, `auto`) | Steam renginiai – Ką programa gali daryti: `off` = Nieko, `remind` = Tik priminti man (Steam nieko nekeičia), `auto` = Pati pereiti eilę ir paimti nemokamus daiktus |
| `event_queue_type` | `new` (`soon`, `releases`) | Steam renginiai – Kuri eilė: `new` = Jums nauja, `soon` = Netrukus, `releases` = Visos naujienos |
| `event_queue` / `event_queue_always` / `event_sticker` / `event_desktop` / `event_phone` | įjungta / išjungta / įjungta / įjungta / įjungta | Steam renginiai – Pereiti atradimų eilę, kai išpardavimas už tai ką nors duoda / Ir be išpardavimo (nieko neduoda) / Paimti nemokamą dienos lipduką, jei išpardavimas jį siūlo / Pranešimas šiame kompiuteryje / Pranešimas telefone |
| `event_check_hours` / `event_start_hour` / `event_queues_max` / `event_item_seconds` / `event_days_before` / `event_last_days` | 6 / 0 / 3 / 5 / 1 / 2 | Steam renginiai – Valandų tarp dviejų patikrinimų [1–48] / Ne anksčiau kaip šią dienos valandą (0–23) [0–23] / Daugiausia eilių per dieną [1–10] / Pauzė kiekvienam žaidimui sekundėmis [1–60] / Pranešti prieš tiek dienų (0 = tik prasidėjus) [0–14] / Įspėti prieš tiek dienų iki pabaigos (0 = niekada) [0–14] |
| `event_notify` | `sale, open, ending, awards, nextfest` | Steam renginiai – Pranešti apie: `sale` = Didelio išpardavimo pradžia, `open` = Šiandien dar likę daiktai, `ending` = Išpardavimo pabaiga, kai dar liko daiktų, `awards` = Steam Awards, `nextfest` = Next Fest su nemokamomis demonstracinėmis versijomis, `fest` = Teminiai festivaliai |
| `gw_on` / `gw_on_time` / `gw_upcoming` / `gw_desktop` / `gw_phone` | įjungta / įjungta / įjungta / įjungta / įjungta | Nemokami žaidimai kitose parduotuvėse – Ieškoti nemokamų žaidimų kitose parduotuvėse / Pažiūrėti dar kartą netrukus po to, kai prasideda paskelbtas žaidimas / Rodyti ir paskelbtus žaidimus / Pranešimas šiame kompiuteryje / Pranešimas telefone |
| `gw_stores` | `epic, gog, prime` | Nemokami žaidimai kitose parduotuvėse – Parduotuvės: `epic` = Epic Games, `gog` = GOG, `prime` = Prime Gaming |
| `gw_tell` | `new` | Nemokami žaidimai kitose parduotuvėse – Pranešti apie: `new` = naujus nemokamus žaidimus, `ending` = pasiūlymus, kurie greitai baigsis, `next` = paskelbtus žaidimus |
| `gw_hours` / `gw_end_hours` | 6 / 6 | Nemokami žaidimai kitose parduotuvėse – Žiūrėti kas (valandų) [1–168] / „Greitai baigsis“ nuo (valandų iki pabaigos) [1–72] |
| `gw_prime_days` | 34 | Nemokami žaidimai kitose parduotuvėse – Prime žaidimus laikyti sąraše (dienų) [7–120]. Amazon nurodo tik dieną, kurią žaidimas prasideda, bet niekada – pabaigos. Po tiek dienų žaidimas iš sąrašo dingsta; gali būti, kad jį dar galima gauti. |
| `gw_extras` / `gw_hide_done` | išjungta / išjungta | Nemokami žaidimai kitose parduotuvėse – Rodyti ir nemokamus priedus (DLC) / Slėpti žaidimus, kuriuos jau turiu |
| `gw_country` | – | Nemokami žaidimai kitose parduotuvėse – Parduotuvės šalis. Dvi raidės, nulemia valiutą (DE = euras). |
| `cal_on` / `cal_on_time` / `cal_desktop` / `cal_phone` | įjungta / įjungta / įjungta / įjungta | Išleidimo kalendorius – Stebėti norų sąrašo išleidimo datas / Pažiūrėti dar kartą netrukus po numatytos išleidimo valandos / Pranešimas šiame kompiuteryje / Pranešimas telefone |
| `cal_tell` | `soon, out, moved, dated` | Išleidimo kalendorius – Pranešti apie: `soon` = Netrukus pasirodys, `out` = Jau pasirodė, `moved` = Data perkelta, `dated` = Paskelbta data |
| `cal_days_before` / `cal_days_first` / `cal_from_hour` | 1 / 0 / 9 | Išleidimo kalendorius – Priminti tiek dienų prieš [1–60] / Papildomas priminimas, dienų prieš (0 = nėra) [0–180] / Priminti ne anksčiau kaip (valandą) [0–23] |
| `cal_extras` / `cal_early` / `cal_rough` / `cal_undated` | įjungta / įjungta / įjungta / įjungta | Išleidimo kalendorius – Ir DLC, garso takeliai bei programinė įranga / Ir ankstyvosios prieigos (Early Access) išleidimai / Ir žaidimai tik su mėnesiu, ketvirčiu ar metais / Ir žaidimai be jokios datos |
| `cal_hours` / `cal_past_days` | 12 / 30 | Išleidimo kalendorius – Žiūrėti kas (valandų) [1–168] / Pasirodžiusius žaidimus laikyti sąraše (dienų) [0–365] |
| `cal_view` | `month` | Išleidimo kalendorius – Kalendorius atsidaro kaip: `month` = Mėnuo, `list` = Sąrašas |
| `cal_week` | `auto` | Išleidimo kalendorius – Savaitė prasideda: `auto` = Kaip jūsų sistemoje, `monday` = Pirmadienį, `sunday` = Sekmadienį |
| `gn_on` | įjungta | Jūsų žaidimų naujienos – Rinkti mano žaidimų naujienas (3.2.4) |
| `gn_games` | `all` | Jūsų žaidimų naujienos – Žiūrėti apie: `all` = visus bibliotekos žaidimus / `played` = žaidimus, kuriuos žaidžiau / `recent` = paskutinių dviejų savaičių žaidimus (3.2.4) |
| `gn_notify` | `star` | Jūsų žaidimų naujienos – Pranešti apie naujienas: `off` = nė vieno žaidimo / `star` = žaidimų su žvaigždute / `recent` = paskutinių dviejų savaičių ir su žvaigždute / `played` = visų žaidimų, kuriuos žaidžiau / `all` = visus žaidimus (3.2.4) |
| `gn_tell` | `patch, news` | Jūsų žaidimų naujienos – Pranešti apie: `patch` = Pataisymų aprašai / `news` = Naujienos / `press` = Spauda (3.2.4) |
| `gn_hours_recent` | 6 | Jūsų žaidimų naujienos – Žaidimai su žvaigždute ir paskutinių dviejų savaičių: kas (valandų) [1–168] (3.2.4) |
| `gn_hours_played` | 24 | Jūsų žaidimų naujienos – Kiti mano žaisti žaidimai: kas (valandų) [1–720] (3.2.4) |
| `gn_hours_rest` | 168 | Jūsų žaidimų naujienos – Visa kita: kas (valandų) [6–2160] (3.2.4) |
| `gn_most_hour` | 240 | Jūsų žaidimų naujienos – Daugiausia klausimų Steam per valandą [10–1200] (3.2.4) |
| `gn_pause` | 2 | Jūsų žaidimų naujienos – Pauzė tarp dviejų klausimų (sekundėmis) [1–60] (3.2.4) |
| `gn_each` | 5 | Jūsų žaidimų naujienos – Naujausi įrašai kiekvienam žaidimui [1–20] (3.2.4) |
| `gn_keep_days` | 90 | Jūsų žaidimų naujienos – Įrašai iš sąrašo dingsta po (dienų) [7–730] (3.2.4) |
| `gn_bundle` | 60 | Jūsų žaidimų naujienos – Naujienas surinkti į vieną pranešimą (minutėmis, 0 = iškart) [0–1440] (3.2.4) |
| `gn_press` | išjungta | Jūsų žaidimų naujienos – Ir spaudos straipsniai (3.2.4) |
| `gn_guess` | įjungta | Jūsų žaidimų naujienos – Pavadinimai kaip „Update 1.2“ laikomi pataisymų aprašais ir be Steam žymos (3.2.4) |
| `gn_translate` | įjungta | Jūsų žaidimų naujienos – Kur yra, rodyti išverstą tekstą (3.2.4) |
| `gn_open_reads` | įjungta | Jūsų žaidimų naujienos – Atidarytas įrašas pažymimas kaip perskaitytas (3.2.4) |
| `gn_unread` | išjungta | Jūsų žaidimų naujienos – Pradėti tik nuo neperskaitytų įrašų (3.2.4) |
| `gn_view` | `all` | Jūsų žaidimų naujienos – Pirmiausia rodyti: `all` = Viskas / `patch` = Pataisymų aprašai / `news` = Naujienos / `press` = Spauda (3.2.4) |
| `gn_desktop` | įjungta | Jūsų žaidimų naujienos – Pranešimas šiame kompiuteryje (3.2.4) |
| `gn_phone` | įjungta | Jūsų žaidimų naujienos – Pranešimas telefone (3.2.4) |
| `tripwire` / `tripwire_stall` / `tripwire_diff` | įjungta / įjungta / įjungta | Įspėjamoji viela – Stebėti žaidimo laiką (rekomenduojama) / Pranešti, kai Steam neprideda žaidimo laiko / Pranešti, kai programa ir Steam rodo skirtingas valandas |
| `tripwire_minutes` | 120 | Įspėjamoji viela – Minučių be naujo žaidimo laiko iki pavojaus signalo (30–1440, rekomenduojama 120) |
| `tripwire_diff_hours` | 3 | Įspėjamoji viela – Leidžiamas skirtumas valandomis (0,5–100, rekomenduojama 3) |
| `tripwire_check_minutes` | 10 | Įspėjamoji viela – Klausti Steam kas … min. (5–120, rekomenduojama 10) |
| `tripwire_confirm` | 3 | Įspėjamoji viela – Patikrų iš eilės iki pavojaus signalo (1–20, rekomenduojama 3) |
| `tripwire_repeat_hours` | 24 | Įspėjamoji viela – Apie tą pačią problemą priminti po … val. (0 = niekada, rekomenduojama 24) |
| `tripwire_learn` / `tripwire_recovered` / `tripwire_desktop` / `tripwire_phone` | įjungta / įjungta / įjungta / įjungta | Įspėjamoji viela – Mokytis, kaip vėlai Steam paprastai praneša, ir prireikus laukti ilgiau (rekomenduojama) / Pranešti ir tada, kai vėl viskas gerai / Pranešimas šiame kompiuteryje / Pranešimas telefone |
| `tripwire_restart` | įjungta | Įspėjamoji viela – Baigti ir iš naujo paleisti žaidimą, kurio Steam nebeskaičiuoja (2.8.6) |
| `tripwire_catch_up` | įjungta | Įspėjamoji viela – Atidirbti laiką, kurio trūksta platformoje Steam (2.8.6) |
| `tripwire_tries` | 2 | Įspėjamoji viela – Bandymų vienam žaidimui, kol programa pasiduoda (2.8.6) |
| `tripwire_done_minutes` | 30 | Įspėjamoji viela – Užbaigti žaidimai: leidžiamas nuokrypis minutėmis (2.8.6) |
| `tripwire_ignore` | tuščia | Įspėjamoji viela – Šių žaidimų niekada netikrinti (AppID, atskirti kableliais) |
| `dice_state` | `any` | Ką šiandien žaisti? – Kurie žaidimai (2.8.0): `any` = visi, `new` = niekada tikrai nežaisti, `started` = paleista, `forgotten` = pamiršti |
| `dice_players` | `any` | Ką šiandien žaisti? – Kas žaidžia: `any` = nesvarbu, `solo` = vienas, `coop` = kartu (bendradarbiaujant), `couch` = ant vienos sofos, `multi` = keli žaidėjai |
| `dice_installed` / `dice_genres` | `any` / `[]` | Ką šiandien žaisti? – Įdiegti: `any`, `yes`, `no` / Žanras |
| `dice_time` / `dice_time_from` / `dice_reviews` | 0 / 0 / 0 | Ką šiandien žaisti? – Užbaigiama ne daugiau kaip per … valandų [0–500] / Užbaigiama ne mažiau kaip per … valandų [0–500] / Bent … % teigiamų apžvalgų [0–100]; 0 = nesvarbu |
| `dice_count` | 1 | Ką šiandien žaisti? – Žaidimų vienu metimu [1–6] |
| `dice_weight` | `equal` | Ką šiandien žaisti? – Iškrinta dažniau: `equal` = visi vienodai, `new` = mažai žaisti, `reviews` = gerai įvertinti, `short` = greitai užbaigiami, `forgotten` = seniai neliesti |
| `dice_new_hours` / `dice_rest_days` / `dice_repeat` | 1 / 180 / 20 | Ką šiandien žaisti? – „Niekada tikrai nežaista“ iki … valandų [0–100] / „Pamiršta“ po … dienų be žaidimo [1–3650] / Nekartoti paskutinių … pasiūlymų [0–500] |
| `dice_real` / `dice_free` / `dice_family` | įjungta / įjungta / įjungta | Ką šiandien žaisti? – Skaičiuoti tik tikrą žaidimą: atimti laiką, kurį idlino ši programa / Ir nemokami žaidimai / Ir Steam šeimos žaidimai |
| `dice_apps` / `dice_tools` / `dice_demos` / `dice_other` / `dice_unknown` / `dice_animate` | išjungta / išjungta / išjungta / išjungta / išjungta / įjungta | Ką šiandien žaisti? – Ir programos / Ir įrankiai / Ir demonstracinės versijos / Ir garso takeliai bei kiti priedai / Ir žaidimai, kurių smulkmenų trūksta / Leisti kauliukui riedėti |
| `chase_pace` / `chase_pace_hours` | `nonstop` / 12 | Pasivijimo skaičiuoklė – Mano valandų per dieną (3.0.8): `nonstop` = visą parą, `weeks` = kaip per pastarąsias dvi savaites, `own` = savas skaičius [1–24] |
| `chase_lead` | 1 | Pasivijimo skaičiuoklė – Kiek valandų pranašumo laikoma aplenkimu |
| `chase_still` / `chase_same` / `chase_nonstop` | įjungta / įjungta / įjungta | Pasivijimo skaičiuoklė – Rodyti šiuos atvejus: Jei sustos / Jei tęs kaip iki šiol / Jei jis veikia visą parą |
| `chase_sort` | `hours` | Pasivijimo skaičiuoklė – Tvarka: `hours` = pirmiausia daugiausia valandų, `soon` = pirmiausia greičiausiai aplenkiami |
| `chase_refresh_hours` | 12 | Pasivijimo skaičiuoklė – Viešus profilius skaityti iš naujo po … valandų (0 = tik mygtuku) |
| `chase_game` / `chase_rivals` | 0 / `{}` | Pasivijimo skaičiuoklė – Rasti žaidimą (AppID) / Žaidėjas |
| `dice_conds` / `dice_match` | `[]` / `all` | Ką šiandien žaisti? – Savos sąlygos / Žaidimas tinka, jei atitinka: `all` = visas sąlygas, `any` = bent vieną sąlygą |
| `dice_never` / `dice_last` | `[]` / `[]` | Ką šiandien žaisti? – Niekada nesiūlomi (AppID) / Nekartoti paskutinių … pasiūlymų (AppID) |
| `awake_on` | įjungta | Kompiuterio miegas – Neleisti kompiuteriui užmigti, kol kas nors veikia (2.7.9) |
| `awake_parts` | `playtime, achievements, free, cards` | Kompiuterio miegas – Neleisti užmigti dėl: `playtime` = Žaidimo laikas, `achievements` = Pasiekimai, `free` = Nemokami paketai, `cards` = Kortelių rinkimas |
| `awake_display` / `awake_paused` / `awake_standby` / `awake_battery` | išjungta / įjungta / išjungta / išjungta | Kompiuterio miegas – Neišjungti ir ekrano / Ir kol kas nors tik laukia (savas žaidimas, tvarkaraštis, internetas, Steam) / Ir kol tik laukiama naujų žaidimų / Ir veikiant iš baterijos |
| `awake_battery_min` | 30 | Kompiuterio miegas – Iš baterijos tik iki (procentų) [5–100] |
| `inv_on` | išjungta | Nematoma draugams – Slėpti mane nuo draugų, kol žaidimai idlina (3.2.9) |
| `inv_status` | `invisible` | Nematoma draugams – Būsena idlinant: `invisible` = Nematomi, pokalbiai veikia (rekomenduojama) / `offline` = Neprisijungę, be pokalbių (3.2.9) |
| `inv_after` | `before` | Nematoma draugams – Būsena po to: `before` = Kaip anksčiau (rekomenduojama) / `online` = Internetu / `away` = Pasitraukę / `busy` = Užsiėmę / `nothing` = Likti pasislėpus (3.2.9) |
| `inv_parts` | `playtime, achievements, cards` | Nematoma draugams – Slėpti mane per: `playtime` = Žaidimo laikas / `achievements` = Pasiekimai / `cards` = Kortelių rinkimas (3.2.9) |
| `inv_paused` | įjungta | Nematoma draugams – Likti pasislėpus, kol žaidimai pristabdyti (3.2.9) |
| `inv_own` | išjungta | Nematoma draugams – Rodyti mane, kai žaidžiu pats (3.2.9) |
| `inv_delay` | 60 | Nematoma draugams – Grįžti po paskutinio žaidimo (sekundžių) [0–3600] (3.2.9) |
| `inv_respect` | įjungta | Nematoma draugams – Neliesti mano būsenos, jei ją per tą laiką pakeičiau (3.2.9) |
| `inv_strict` | išjungta | Nematoma draugams – Paleisti žaidimus tik tada, kai esu paslėptas (3.2.9) |
| `inv_window` | išjungta | Nematoma draugams – Tik tam tikromis valandomis (3.2.9) |
| `inv_from` | 8 | Nematoma draugams – Nuo (valandos) [0–23] (3.2.9) |
| `inv_to` | 18 | Nematoma draugams – Iki (valandos) [0–23] (3.2.9) |
| `inv_tell` | `trouble` | Nematoma draugams – Pranešimas kompiuteryje ir telefone: `trouble` = Tik kai kas nors nepavyksta / `all` = Kiekvieną kartą / `none` = Niekada (3.2.9) |
| `after_action` | `none` | Kompiuterio miegas – Kai viskas baigta: `none` = Likti įjungtas, `sleep` = Miegoti, `hibernate` = Užmigdyti (hibernate), `shutdown` = Išsijungti |
| `after_parts` | `playtime, achievements, free, cards` | Kompiuterio miegas – Turi būti baigta |
| `after_idle_minutes` / `after_countdown` / `after_snooze` | 10 / 120 / 30 | Kompiuterio miegas – Niekas neliečia pelės ir klaviatūros jau (minučių, 0 = nežiūrėti) [0–240] / Atgalinis skaičiavimas atšaukti (sekundėmis) [30–3600] / „Vėliau“ laukia (minučių) [5–480] |
| `after_schedule` / `after_respect` / `after_repeat` | išjungta / įjungta / išjungta | Kompiuterio miegas – Tvarkaraščio valandų pabaiga laikoma pabaiga / Palaukti, kol kompiuterio neužmigdo kita programa (filmas, siuntimas) / Kaskart (kitaip tik vieną kartą, paskui vėl lieka įjungtas) |
| `after_window` / `after_from` / `after_to` | išjungta / 22 / 7 | Kompiuterio miegas – Tik tam tikromis valandomis / Nuo (valandos) / Iki (valandos) |
| `after_desktop` / `after_phone` | įjungta / įjungta | Kompiuterio miegas – Pranešimas šiame kompiuteryje / Pranešimas telefone |
| `cost_on` | įjungta | Elektros kaina – Rodyti elektros kainą (3.0.9) |
| `cost_watts` | 60 | Elektros kaina – Kompiuterio elektros sąnaudos idlinant (vatais) [1–3000] (3.0.9) |
| `cost_price` / `cost_currency` | 0.373 / `EUR` | Elektros kaina – Kaina už kWh [0–10000] / Valiuta (3.0.9) |
| `cost_anyway` | `never` | Elektros kaina – Ar kompiuteris ir taip būtų įjungtas?: `never` = Ne, jis veikia tik dėl idlinimo, `hours` = Taip, tam tikromis valandomis, `always` = Taip, visada (3.0.9) |
| `cost_from` / `cost_to` | 8 / 23 | Elektros kaina – Ir taip įjungtas nuo (valandos) / Ir taip įjungtas iki (valandos) (3.0.9) |
| `cost_days` | `0, 1, 2, 3, 4, 5, 6` | Elektros kaina – Šiomis dienomis: `0` = Pr, `1` = An, `2` = Tr, `3` = Kt, `4` = Pn, `5` = Št, `6` = Sk (3.0.9) |
| `cost_extra_watts` | 5 | Elektros kaina – Papildomos idlinimo sąnaudos, kai kompiuteris ir taip įjungtas (vatais) [0–1000] (3.0.9) |
| `cost_parts` | `playtime, achievements` | Elektros kaina – Kas skaičiuojama: `playtime` = Žaidimo laikas, `achievements` = Pasiekimai (3.0.9) |
| `cost_main` | `month` | Elektros kaina – Didysis skaičius: `today` = Šiandien, `week` = Paskutinės 7 dienos, `month` = Šį mėnesį, `year` = Šiais metais, `all` = Viskas užrašyta (3.0.9) |
| `cost_night` | išjungta | Elektros kaina – Antra kaina tam tikromis valandomis (naktinis tarifas) (3.0.9) |
| `cost_night_price` / `cost_night_from` / `cost_night_to` | 0.3 / 22 / 6 | Elektros kaina – Antra kaina už kWh [0–10000] / Antra kaina nuo (valandos) / Antra kaina iki (valandos) (3.0.9) |
| `net_watch` | įjungta | Interneto sutrikimas – Pastebėti, kai interneto nebėra (rekomenduojama) (2.5.1) |
| `net_check_minutes` | 1 | Interneto sutrikimas – Kas … minučių tikrinti, ar yra internetas (1–60, rekomenduojama 1) (2.5.1) |
| `net_compare` | įjungta | Interneto sutrikimas – Po to palyginti su Steam (rekomenduojama) (2.5.1) |
| `net_compare_minutes` | 120 | Interneto sutrikimas – Duoti Steam tiek minučių pranešti (30–720, rekomenduojama 120) (2.5.1) |
| `net_catch_up` | įjungta | Interneto sutrikimas – Pasivyti trūkstamą žaidimo laiką ir pasiekimus (rekomenduojama) (2.5.1) |
| `net_min_minutes` | 2 | Interneto sutrikimas – Pranešti tik apie sutrikimus nuo tiek minučių (0–120, rekomenduojama 2) (2.5.1) |
| `net_note_back` | įjungta | Interneto sutrikimas – Pranešti, kai internetas grįžta (rekomenduojama) (2.5.1) |
| `net_note_result` | įjungta | Interneto sutrikimas – Pranešti, ką parodė palyginimas (rekomenduojama) (2.5.1) |
| `net_board` | įjungta | Interneto sutrikimas – Rezultatą vieną kartą parodyti kaip lentą telefono programėlėje (rekomenduojama) (2.5.1) |
| `net_desktop` | įjungta | Interneto sutrikimas – Pranešimas šiame kompiuteryje (2.5.1) |
| `net_phone` | įjungta | Interneto sutrikimas – Pranešimas telefone (2.5.1) |
| `net_keep` | įjungta | Interneto sutrikimas – Laikyti interneto sutrikimų istoriją. Kiekvienas sutrikimas įrašomas į šio kompiuterio podėlio duomenų bazę su pradžia, pabaiga ir trukme bei tuo, ką parodė palyginimas su Steam. Kompiuteris ir telefonas jį rodo skiltyje „Internetas ir IP adresai“. (2.8.5) |
| `net_keep_days` | 365 | Interneto sutrikimas – Sutrikimus laikyti (dienų). 0 = visam laikui. Laikoma ne daugiau kaip 5 000 naujausių sutrikimų. (2.8.5) |
| `net_keep_short` | įjungta | Interneto sutrikimas – Užrašyti ir trumpus sutrikimus, apie kuriuos nepranešama (2.8.5) |
| `net_public_ip` | įjungta | Interneto sutrikimas – Sužinoti adresą internete. Klausia Cloudflare, iš kokio adreso ateina šis kompiuteris, ir tik kol kas nors žiūri apžvalgą kompiuteryje ar telefone. Daugiau nieko nesiunčiama. (2.8.5) |

## Biblioteka
| Raktas | Numatytasis | Reikšmė |
|---|---|---|
| `include_games` / `include_free` / `include_apps` / `include_tools` / `include_extra` | įjungta | kas laikoma biblioteka |
| `include_demos` | išjungta | Demonstracinės versijos. Išjungta: jokia demonstracinė versija negauna žaidimo laiko, kad ir kaip būtų paleista. Kas yra demonstracinė versija, sako pats Steam, o ne pavadinimas. (4.0.6) |
| `include_unclear` | išjungta | Pavadinimai, kurių Steam neatpažįsta. Steam nesako, ar tai demonstracinės versijos. Kol tai išjungta, jos negauna žaidimo laiko. (4.0.6) |
| `extra_appids` | tuščia | ranka pridėti AppID |
| `excluded` | žaidimai su apsauga nuo sukčiavimo | niekada nepaleidžiami |
| `hidden_games` | `[]` | Paslėpti žaidimai (AppID) (3.2.2) |
| `hide_places` | `library, tools, files, phone` | Slėpti čia: `library` = Žaidimo laikas ir pasiekimai, `tools` = Statistika, ataskaitos ir įrankiai, `files` = Išsaugojimai, ekrano kopijos ir Workshop, `phone` = Telefono programėlės, balsas ir DI (3.2.2) |
| `hide_running` | išjungta | Rodyti paslėptą žaidimą, kol jis veikia (3.2.2) |
| `hide_alone` | išjungta | Neidlinti paslėptų žaidimų ir neatrakinti jų pasiekimų (3.2.2) |
| `hide_sums` | įjungta | Skaičiuoti paslėptus žaidimus bendroms sumoms ir pažangai (3.2.2) |
| `hide_note` | įjungta | Po sąrašu rodyti, kiek žaidimų paslėpta (3.2.2) |
| `auto_refresh_minutes` | 3 | bibliotekos įkėlimas iš naujo veikiant, 0 = išjungta |
| `watch_for_new_games` | įjungta | budėjimas užuot baigus |
| `pic_library` / `pic_steam_lookup` / `pic_sgdb` | įjungta / įjungta / įjungta | Žaidimų paveikslėliai – Rodyti paveikslėlius bibliotekos sąraše / Naujesnių žaidimų paveikslėlio ieškoti platformoje Steam / Spragas užpildyti iš SteamGridDB (1.6.8) |
| `sgdb_key` | tuščia | SteamGridDB raktas. Nemokama: prisijunkite ten su Steam ir nukopijuokite raktą iš API puslapio. Jis saugomas užšifruotas. |
| `pic_sgdb_style` | `any` | SteamGridDB paveikslėlių stilius: `any` = Geriausiai įvertintas, bet koks stilius, `alternate` = Kita grafika, `blurred` = Neryškus fonas, `white_logo` = Baltas logotipas, `material` = Plokščias ir paprastas, `no_logo` = Be logotipo |
| `pic_sgdb_humor` / `pic_sgdb_nsfw` | išjungta / išjungta | Leisti juokingus paveikslėlius / Leisti paveikslėlius, pažymėtus suaugusiesiems |
| `pic_retry_days` | 14 | Trūkstamų paveikslėlių vėl ieškoti po (dienų), 1–365 |
| `qt_pic_preload` / `qt_pic_prefetch` / `qt_pic_memory_mb` | įjungta / įjungta / 256 | Python: Paleidus visus išsaugotus paveikslėlius nuskaityti į atmintį (rekomenduojama) / Tyliai parsiųsti iš Steam trūkstamus visos bibliotekos paveikslėlius (rekomenduojama) / Atmintis paveikslėliams (MB, rekomenduojama 256), 8–8192 (1.7.2, 1.7.4) |
| `pic_store_lists` | įjungta | Rodyti paveikslėlius ir parduotuvės paieškoje bei „Nemokamuose paketuose“ (1.7.4) |
| `spic_on` / `spic_paused` | išjungta / išjungta | Visos Steam parduotuvės paveikslai / Pristabdėte (1.7.4) |
| `spic_scope` | `store` | Kurie paveikslėliai: `store` = Visa parduotuvė (pirmiausia biblioteka ir norų sąrašas), `library` = Tik mano biblioteka, `wishlist` = Tik mano norų sąrašas (1.7.4) |
| `spic_size` | `normal` | Paveikslėlių dydis: `small` = Maži, 231 x 87 (maždaug po 12 KB), `normal` = Įprasti, 460 x 215 (maždaug po 42 KB, rekomenduojama), `large` = Dideli, 920 x 430 (maždaug po 95 KB) (1.7.4) |
| `spic_games` / `spic_dlc` / `spic_demos` / `spic_software` / `spic_other` / `spic_soon` | įjungta / įjungta / įjungta / įjungta / įjungta / įjungta | Žaidimų paveikslėliai / DLC paveikslėliai / Demonstracinių versijų paveikslėliai / Programinės įrangos paveikslėliai / Visa kita (garso takeliai, vaizdo įrašai, modifikacijos, įranga) / Ir tai, kas dar neišleista (1.7.4) |
| `spic_min_reviews` | 0 | Tik žaidimai, turintys bent tiek apžvalgų (0 = visi) (1.7.4) |
| `spic_folder` | "" | Kur laikomi šie paveikslėliai (1.7.4) |
| `spic_cap_gb` / `spic_min_free_gb` | 0 / 5 | Daugiausia vietos šiems paveikslėliams (GB, 0 = be ribos) / Diske visada palikti laisvą tiek (GB) (1.7.4) |
| `spic_parallel` / `spic_per_second` / `spic_mbit` | 6 / 20 / 0 | Paveikslėlių vienu metu (rekomenduojama 6) / Daugiausia paveikslėlių per sekundę (rekomenduojama 20, tausoja Steam serverius) / Greičio riba (Mbit/s, 0 = nėra) (1.7.4) |
| `spic_when` | `always` | Kada siųsti: `always` = Visada, fone (rekomenduojama), `idle` = Tik kai programa nieko kito nedaro, `window` = Tik tam tikromis valandomis (1.7.4) |
| `spic_from_hour` / `spic_to_hour` | 22 / 7 | Nuo (valanda, 0–23) / Iki (valanda, 0–23) (1.7.4) |
| `spic_pause_playing` / `spic_refresh_days` | įjungta / 90 | Pristabdyti, kol žaidžiu (rekomenduojama) / Pasikeitusių paveikslėlių ieškoti po (dienų, 0 = niekada) (1.7.4) |
| `family_enabled` / `include_family` / `family_show_all` / `family_owner_column` / `family_playtime` | įjungta / įjungta / įjungta / įjungta / įjungta | Steam šeima (pasiskolinti žaidimai) (1.6.9) – Skaityti Steam šeimą / Šeima (pasiskolinti) / Rodyti ir galimus pasiskolinti žaidimus, kurių niekada nežaidžiau / Bibliotekoje rodyti stulpelį „Savininkas“ / Skaityti, kas ir kada kurį žaidimą žaidė |
| `family_idle` / `family_achievements` | išjungta / išjungta | Idlinti pasiskolintus žaidimus (žaidimo laikas) / Atrakinti pasiekimus pasiskolintuose žaidimuose |
| `family_quiet_days` | 14 | Neliesti žaidimo, jei kiti jį žaidė per pastarąsias … dienų (0 = išjungta) [0–365] |
| `family_min_copies` | 1 | Tik žaidimai, kurių šeima turi bent … kopijų [1–6] |
| `family_max_parallel` | 0 | Pasiskolintų žaidimų vienu metu (0 = be papildomos ribos) [0–32] |
| `family_guard_own_days` | 0 | Neliesti ir mano bendrinamų žaidimų, jei kiti juos žaidė per pastarąsias … dienų (0 = išjungta) [0–365] |
| `family_skip_members` | tuščia | Niekada neidlinti šių žmonių žaidimų (Vardai arba SteamID64, atskirti kableliais) |
| `family_refresh_hours` | 24 | Steam vėl klausti po … valandų [1–720] |

## Žaidimo laikas
| Raktas | Numatytasis | Reikšmė |
|---|---|---|
| `skip_above_hours` | 100 | tikslinis žaidimo laikas, 0 = be tikslo |
| `hours_per_game` | 12 | vienos eigos viršutinė riba, 0 = be ribos |
| `max_parallel` | 30 | žaidimai vienu metu (1–32) |
| `slot_share` | išjungta | Laisvas pasiekimų vietas naudoti žaidimo laikui |
| `slot_share_total` | 32 | Vietos abiem režimams kartu (1–32) |
| `slot_share_pick` | `most_left` | Kuris žaidimas užleidžia vietą: `most_left` = Toliausiai nuo tikslo / `least_left` = Arčiausiai tikslo / `newest` = Paleistas paskutinis / `longest_run` = Veikiantis ilgiausiai |
| `slot_share_same_game` | įjungta | Jei laukiantis žaidimas pats idlinamas, jis naudoja savo vietą |
| `playlist_active` | `""` | Kas veikia (2.0.8): `""` = Visa biblioteka / `@paid` = Tik mokami žaidimai / `@free` = Tik nemokami žaidimai / `@free_first` = Pirmiausia nemokami žaidimai, tada mokami / `@paid_first` = Pirmiausia mokami žaidimai, tada nemokami / `@touch` = Kiekvieną žaidimą pažaisti kelias minutes (3.0.3) / `id` = Grojaraščiai |
| `playlists` | `[]` | Grojaraščiai: `name`, `games` (≤ 32), `goal` = `endless` (kol sustabdysite) / `total` (kol kiekvienas žaidimas turės X val.) / `each` (X val. žaidimui, tada sustoti) / `app` (tikslas iš nustatymų), `hours`, `parallel` (Žaidimų vienu metu (0 = savaime)), `order` = `list` (kaip šiame sąraše) / `app` (kaip pasirinkta virš bibliotekos), `excluded` (Leisti ir žaidimus iš išimčių sąrašo) |
| `playlist_paid` | `goal: app` | Tik mokami žaidimai: `goal`, `hours`, `parallel`, `unsold` (Ir žaidimai, kurių Steam nebeparduoda (kaina nežinoma)) |
| `playlist_split` | `goal: app` | Pirmiausia nemokami žaidimai, tada mokami / Pirmiausia mokami žaidimai, tada nemokami / Tik nemokami žaidimai: `goal`, `hours`, `parallel`, `fill` (Leisti apatinei lentelei naudoti vietas, kurias viršutinė palieka tuščias), `unknown` (Žaidimai be kainos), `family` (Iš šeimos pasiskolinti žaidimai) = `free` / `paid` / `skip` (3.0.3) |
| `touch_minutes` | `5` | Kiekvieną žaidimą pažaisti kelias minutes: Minutės vienam žaidimui, 1–600 (3.0.3) |
| `touch_games` | `all` | Kurie žaidimai: `all` = Visi žaidimai kartu / `free_first` / `paid_first` / `free` / `paid` (3.0.3) |
| `touch_extra_minutes` | `1` | Papildomos minutės, 0–30. Steam skaičiuoja pilnas minutes ir truputį vėluoja. Su mažu rezervu tikslas tikrai pasiekiamas. (3.0.3) |
| `touch_parallel` | `0` | Kiekvieną žaidimą pažaisti kelias minutes: Žaidimų vienu metu (0 = savaime), 0–32 (3.0.3) |
| `run_save_restart` | `all` | Kai išsaugote veikiant žaidimams: `all` = Sustabdyti visus žaidimus, tada paleisti vėl / `needed` = Iš naujo paleisti tik žaidimus, kurių laikas keičiasi. Nustatymams su mygtuku „Išsaugoti“. Laikas, kurį žaidimai veikė, skaičiuojamas abiem atvejais. (3.1.6) |
| `plan_active` | `""` | Kuris planas veikia: `id` (3.1.7) |
| `plans` | `[]` | Planas sudarytas iš blokų, kurie vykdomi vienas po kito. Kiekvienas blokas pasako, kurie žaidimai, kiek laiko ir kokia tvarka. `name`, `blocks`: `games` = `all` / `paid` / `free` / `list:id`; `goal` = `hours` / `random` / `each` / `price` / `combo` / `beat` / `touch` / `list` / `endless`; `hours`, `cap`, `low`, `high`, `share`, `minutes`, `parallel`, `order`, `wait`, `remember` (3.1.7) |
| `list_start_tab` | `all` | Pirmas rodinio sąrašas: `all` = Visi / `open` = Atviri / `done` = Baigti / `skipped` = Praleista (3.0.3) |
| `list_start_when` | `switch` | Kada parinkti: `switch` = Kaskart perjungus rodinį / `start` = Tik paleidus programą, paskui kiekvienas rodinys prisimena savo sąrašą (3.0.3) |
| `list_start_playtime` | `""` | Pirmas rodinio sąrašas – Žaidimo laikas: `""` = Kaip visuose rodiniuose (3.0.3) |
| `list_start_achievements` | `""` | Pirmas rodinio sąrašas – Pasiekimai: `""` = Kaip visuose rodiniuose / `checked` = Patikrinti (3.0.3) |
| `list_start_free` | `""` | Pirmas rodinio sąrašas – Nemokami paketai: `""` = Kaip visuose rodiniuose (3.0.3) |
| `slot_share_resume` | `first` | Pristabdyti žaidimai tęsia: `first` = pirmi, prieš visus kitus / `queue` = įprasta tvarka |
| `slot_share_batch` | 1 | Padaryti vietos, kai laukia tiek žaidimų |
| `slot_share_wait_minutes` | 60 | … arba palaukus tiek minučių (0 = niekada) |
| `slot_share_keep_minutes` | 5 | Nepristabdyti žaidimų, kurie baigs per (minučių) |
| `slot_share_min_run_minutes` | 0 | Kiekvienam žaidimui leisti veikti bent (minučių) |
| `slot_share_return_seconds` | 30 | Grąžinti vietą po (sekundžių) |
| `slot_share_slow_minutes` | 30 | Atrakinimas laikomas lėtu nuo (minučių žaidimui) |
| `slot_share_slow_max` | 0 | Lėtų atrakinimų vienu metu (0 = be papildomos ribos) |
| `playtime_order` | `least_left` | tvarka |
| `target_mode` | `hours` | `hours`, `price`, `combo`, `beat` |
| `price_source` / `price_goal` / `price_max_hours` / `price_country` / `itad_key` | `regular` / 0.00 / 0 / `DE` / tuščia | kainos už valandą tikslas |
| `paid_on` | išjungta | Sumokėtos kainos – Savaime skaityti pirkimų istoriją (3.3.0) |
| `paid_days` | 1 | Sumokėtos kainos – Skaityti iš naujo po dienų [1–30] (3.3.0) |
| `paid_else` | `regular` | Sumokėtos kainos – Žaidimai be žinomo pirkimo: `regular` = Naudoti įprastą Steam kainą / `current` = Naudoti šiandienos Steam kainą / `none` = Praleisti (3.3.0) |
| `paid_split` | `price` | Sumokėtos kainos – Keli žaidimai viename pirkime: `price` = Dalyti pagal įprastas kainas / `even` = Dalyti po lygiai (3.3.0) |
| `paid_dlc` | išjungta | Sumokėtos kainos – DLC ir garso takelius pridėti prie jų žaidimo kainos (3.3.0) |
| `paid_gifts` | įjungta | Sumokėtos kainos – Dovanas kitiems skaičiuoti kaip išlaidas (3.3.0) |
| `paid_ingame` | įjungta | Sumokėtos kainos – Pirkimus žaidimuose skaičiuoti kaip išlaidas (3.3.0) |
| `paid_guard` | įjungta | Sumokėtos kainos – Pinigų grąžinimo apsauga skaičiuoja nuo tikrosios pirkimo dienos (3.3.0) |
| `paid_tell` | `deadline, cheaper` | Sumokėtos kainos – Pranešti apie: `deadline` = Netrukus baigiasi grąžinimo terminas / `cheaper` = Atpigo žaidimas, kurį dar galiu grąžinti (3.3.0) |
| `paid_tell_days` | 2 | Sumokėtos kainos – Pranešti tiek dienų prieš terminą [1–13] (3.3.0) |
| `paid_cheaper` | 20 | Sumokėtos kainos – Pranešti, kai pigiau nuo tiek procentų [1–90] (3.3.0) |
| `paid_desktop` | įjungta | Sumokėtos kainos – Pranešimas šiame kompiuteryje (3.3.0) |
| `paid_phone` | įjungta | Sumokėtos kainos – Pranešimas telefone (3.3.0) |
| `beat_kind` / `beat_next_best` / `beat_factor` / `beat_extra_hours` / `beat_min_hours` / `beat_max_hours` / `beat_min_reports` / `beat_missing` | `main` / `true` / 100 / 0 / 0 / 0 / 1 / `skip` | perėjimo laikas kaip tikslas (1.6.4) |
| `igdb_client_id` / `igdb_client_secret` / `beat_column` / `beat_cache_days` | – / – / `true` / 30 | IGDB prieiga, bibliotekos stulpelis, po kiek dienų IGDB klausiama iš naujo (1.6.4) |
| `refund_guard` / `refund_guard_days` / `refund_guard_hours` | įjungta / 14 / 2.0 | pinigų grąžinimo apsauga |
| `licence_check` / `licence_retry_days` | įjungta / 7 | Praleisti žaidimus be licencijos / Steam vėl klausti po (dienų) [1–365] (1.7.5) |
| `dlc_check` | įjungta | Praleisti DLC, kurių paskyroje nėra, pasiekimus (2.4.5) |
| `dlc_archived` | įjungta | Praleisti ir archyvuotus pasiekimus (2.4.5) |
| `dlc_button` | įjungta | Virš sąrašo rodyti „Trūkstami DLC“ (2.4.5) |
| `dlc_prices` | įjungta | Sužinoti, kiek kainuoja trūkstami DLC (2.4.5) |
| `dlc_retry_days` | 7 | Tokius žaidimus patikrinti iš naujo po (dienų) (2.4.5) |
| `dlc_click_minutes` | 10 | Patikrinti iš naujo atidarius DLC programoje Steam (minučių) (2.4.5) |
| `dlc_price_hours` | 24 | Trūkstamų DLC kainas laikyti (valandų) (2.4.5) |
| `achs_on` | įjungta | Puslapis „Rinkiniai“ pasiekimų lange (2.5.9) |
| `achs_run` | įjungta | Automatinė eiga laikosi tikslų (2.5.9) |
| `achs_goal` | 100 | Rinkinio tikslas (%) (2.5.9) |
| `achs_goal_dlc` | 100 | DLC rinkinio tikslas (%) (2.5.9) |
| `achs_pick` | common | Kurie eina pirmi, kai tikslas mažesnis nei 100 %: `common` = Pirmiausia dažniausi (rekomenduojama), `rare` = Pirmiausia rečiausi, `order` = Žaidimo tvarka, `random` = Atsitiktinai (2.5.9) |
| `achs_sort` | steam | Rinkinių tvarka: `steam` = Kaip Steam, `name` = Pagal pavadinimą, `least` = Pirmiausia mažiausia pažanga, `most` = Pirmiausia didžiausia pažanga, `size` = Pirmiausia didžiausias rinkinys (2.5.9) |
| `achs_show` | visi | Iš pradžių rodomi rinkiniai: `all` = Visi rinkiniai, `open` = Dar liko, `done` = Pasiekę tikslą, `closed` = Nepasiekiami (2.5.9) |
| `achs_single` | įjungta | Ir žaidimams su vienu rinkiniu (2.5.9) |
| `achs_column` | įjungta | Stulpelis „Rinkinys“ pasiekimų sąraše (2.5.9) |
| `achs_english` | išjungta | Rinkinių pavadinimai anglų kalba (2.5.9) |
| `pause_when_playing` / `pause_ignore` | įjungta / tuščia | pauzė, kol žaidžiate |
| `limit_watch` | įjungta | Pranešti, kai pats paleidžiu žaidimą, o visos Steam vietos užimtos (1.9.9) |
| `limit_watch_action` | `room` | Kas tada vyksta: `tell` = Tik pranešti man / `room` = Pranešti man, o vienas idlinamas žaidimas užleidžia vietą |
| `limit_watch_pick` | `most_left` | Kuris žaidimas užleidžia vietą: `most_left` = Toliausiai nuo tikslo / `least_left` = Arčiausiai tikslo / `newest` = Paleistas paskutinis / `longest_run` = Veikiantis ilgiausiai |
| `limit_watch_total` | 32 | Laikoma pilna, kai žaidimų daugiau kaip (1–32) |
| `limit_watch_seconds` | 5 | Tikrinti kas (sekundžių) |
| `limit_watch_after_seconds` | 0 | Tik kai mano žaidimas veikia ilgiau kaip (sekundžių) |
| `limit_watch_repeat_minutes` | 0 | Priminti man kas (minučių, 0 = vieną kartą žaidimui) |
| `limit_watch_desktop` | įjungta | Pranešimas šiame kompiuteryje |
| `limit_watch_phone` | įjungta | Pranešimas telefono programėlėje |
| `limit_watch_room_default` | įjungta | Vienkartinis perjungimas į `room` (2.1.7) atliktas |
| `other_device_enabled` / `other_device_action` / `other_device_modes` | įjungta / `pause` (`notify`) / `playtime, achievements, cards` | Žaidimas kitame įrenginyje |
| `other_device_check_seconds` / `other_device_resume_minutes` / `other_device_error_minutes` | 60 / 2 / 15 | Sekundės tarp dviejų patikrinimų / Kiek minučių palaukti žaidimui pasibaigus / Tęsti po tiek minučių be atsakymo (0 = laukti toliau) |
| `other_device_devices` / `other_device_profile` / `other_device_nonsteam` / `other_device_skip_devices` | įjungta / įjungta / išjungta / tuščia | Klausti mano prisijungusių Steam įrenginių (Steam prisijungimas) / Klausti Steam profilio (Web API raktas) / Skaičiuoti ir ne Steam žaidimus (tik įrenginių sąrašas) / Įrenginiai, kurie nesiskaito |
| `rank_card` | įjungta | Rodyti reitingo medžiotoją statistikos puslapyje (1.9.5) |
| `rank_cards_first` | įjungta | Rodyti skaičių korteles virš reitingo medžiotojo (3.0.1) |
| `rank_view` | `all` | Atgalinis skaičiavimas ir tikslai: `all` = Viskas / `paid` = Tik mokami žaidimai / `known` = Steam skaičiuoja (2.4.9) |
| `rank_table` | įjungta | Rodyti lentelę „viskas / tik mokami žaidimai“ (2.4.9) |
| `rank_goal_mode` | `list` | Tikslai: `list` = iš sąrašo / `step` = kas tiek valandų |
| `rank_goals` | `10000; 20000; 50000; 100000; 250000; 500000; 1000000` | Tikslų sąrašas. Atskirti kabliataškiais, tinka ir 50k. Vardas paverčia varžovu: Draugas = 40k. Varžovai skaičiuojami abiem režimais. |
| `rank_step_hours` | 2000 | Tikslas kas … valandų |
| `rank_step_rows` | 5 | Kiek jų rodyti |
| `rank_far_goal` | 100000 | Antras tikslas šalia, valandomis (0–100000000). Tolimas tikslas su savo atgaliniu skaičiavimu, šalia artimiausio žingsnio. 0 jį išjungia; pasiektas jis dingsta. |
| `rank_stripes` | `rows` | Tonuoti vietų ir tikslų sąrašą: `rows` = kas antrą eilutę / `columns` = kas antrą stulpelį / `both` = eilutes ir stulpelius / `off` = visai ne (3.0.1) |
| `rank_clock` | `seconds` | Atgalinis skaičiavimas: `seconds` = sekundžių tikslumu / `minutes` = minučių tikslumu / `days` = dienomis |
| `rank_titles` | įjungta | Rodyti mano reitingo titulą |
| `rank_decimals` | 3 | Viso žaidimo laiko skaitmenys po kablelio (0–20). Dideliam skaičiui statistikos puslapyje ir telefono programėlėje; mažos kortelės lieka trumpos. Pati Steam skaičiuoja tik minutes, visa, kas smulkiau, programa skaičiuoja gyvai. Jos laikrodis baigiasi ties nanosekundėmis: toliau ps, fs ir as yra grynas šou. |
| `rank_split` | įjungta | Nuo 4 skaitmenų po kablelio skaidyti į valandas, minutes, sekundes, milisekundes ir t. t. |
| `rank_live_rate` | 10 | Atnaujinimų per sekundę, kai suskaidyta (1–30) |
| `rank_days` | `total` | Po visu žaidimo laiku jį perskaičiuoti dienomis: `total` = Dienos su kableliu (730,4 dienos) / `split` = Dienos, valandos, minutės ir sekundės / `off` = Išjungta |
| `rank_pace` | `auto` | Tempas: `auto` = savaime / `measured` = išmatuotas programos / `two_weeks` = paskutinės dvi Steam savaitės / `plan` = geriausias atvejis (visos vietos visą parą) |
| `rank_window_days` | 7 | Matuoti per paskutines … dienų |
| `rank_min_hours` | 12 | Pasitikėti matavimu po … valandų |
| `rank_history_days` | 0 | Išmatuotą istoriją laikyti … dienų. 0 = visam laikui. Istorija yra vienas skaičius per valandą, vėliau – vienas per dieną. |
| `rank_count_free` | įjungta | Skaičiuoti nemokamus žaidimus |
| `rank_count_apps` | įjungta | Skaičiuoti programas |
| `rank_count_tools` | įjungta | Skaičiuoti įrankius (4.0.6) |
| `rank_count_family` | išjungta | Skaičiuoti pasiskolintus šeimos žaidimus |
| `rank_paid_unsold` | išjungta | Nebeparduodamus žaidimus laikyti mokamais (2.4.9) |
| `rank_ladder` | išjungta | Klausti Steam Ladder mano vietos. Siunčia į steamladder.com jūsų Steam ID ir raktą, daugiau nieko. Viskas viršuje veikia ir be to. (2.1.2) |
| `ladder_key` | `""` | Steam Ladder raktas. Gaunamas iš jūsų paskyros svetainėje steamladder.com. Saugomas užšifruotas. |
| `rank_ladder_area` | `country` | Rodyti varžovus iš: `country` = mano šalies / `region` = mano regiono (3.0.0) / `world` = viso pasaulio |
| `rank_ladder_minutes` | 10 | Steam Ladder skaičius įkelti iš naujo kas … minučių. 0 = tik mygtuku. (3.0.0) |
| `rank_ladder_rows` | 5 | Kiek varžovų rodyti |
| `rank_ladder_patron` | išjungta | Remiu Steam Ladder per Patreon. Steam Ladder tada pats kas valandą atnaujina jūsų profilį. Programa to nebepaleidžia, ji tik įkelia skaičius. (4.0.7) |
| `rank_ladder_refresh` | įjungta | Prieš klausiant leisti Steam Ladder iš naujo perskaityti mano profilį. Be to jūsų vieta gali remtis senomis valandomis. Ne dažniau kaip kas 4 valandas. (2.9.2) |
| `rank_ladder_refresh_hours` | 4 | Leisti iš naujo perskaityti mano valandas kas … valandų. Pastoviu laiku, skaičiuojant nuo vidurnakčio. 4 = 0, 4, 8, 12, 16 ir 20 val. Jei Steam Ladder atsisako, programa bando kas minutę. (3.0.0) |
| `rank_places` | įjungta | Rodyti kitas vietas, ir gerokai žemiau geriausio šimtuko (2.9.2) |
| `rank_place_rows` | 5 | Kiek kitų vietų rodyti (2.9.2) |
| `rank_place_step` | 0 | Žingsniai tarp vietų. 1 = kiekviena vieta. 0 = savaime: apvalūs skaičiai, tinkantys jūsų vietai. (2.9.2) |
| `rank_place_since` | `day` | Mano vietą lyginti su: `day` = ankstesne diena, `week` = vieta prieš savaitę, `month` = vieta prieš mėnesį, `start` = pačiu pirmu žvilgsniu (2.9.2) |
| `party_on` | įjungta | Švęsti, kai visas žaidimo laikas pasiekia tikslą (3.0.7) |
| `party_goals` | `20000` | Tikslai, kuriuos švęsti. Atskirkite juos ; ir, jei norite, pavadinkite: 20k; Pusiaukelė = 50000 (3.0.7) |
| `party_source` | `own` | Švenčiama: `own` = tik šie tikslai / `countdown` = atgalinio skaičiavimo tikslai / `both` = abu (3.0.7) |
| `party_view` | `all` | Skaičiuojamas bendras laikas: `all` = Viskas / `paid` = Tik mokami žaidimai / `known` = Steam skaičiuoja (3.0.7) |
| `party_late_days` | 7 | Šventę atšvęsti dar ne vėliau kaip po … dienų. Tikslams, kurie pasiekti dar prieš programai išmokstant švęsti. 0 = niekada. (3.0.7) |
| `party_show` | `note` | Kompiuteryje: `note` = maža pastabėlė su mygtuku / `open` = iškart paveikslėlis, jei langas priekyje / `off` = nieko, tik eilutė statistikoje (3.0.7) |
| `party_animate` | įjungta | Leisti pabyrėti truputį konfeti (3.0.7) |
| `party_wait_play` | įjungta | Palaukti, kol žaidžiu (3.0.7) |
| `party_quiet` | įjungta | Palaukti per tyliąsias valandas (3.0.7) |
| `party_quiet_from` | 22 | Tylu nuo (valandos) (3.0.7) |
| `party_quiet_to` | 8 | Tylu iki (valandos) (3.0.7) |
| `party_phone` | įjungta | Pranešti ir telefono programėlei (3.0.7) |
| `party_humor` | įjungta | Vienas sausas sakinys po skaičiumi (3.0.7) |
| `party_pic_form` | `wide` | Formatas: `wide` = platus (1920 × 1080) / `square` = kvadratinis (1080 × 1080) / `story` = stačias (1080 × 1920) (3.0.7) |
| `party_pic_look` | `auto` | Spalvos: `auto` = kaip lango / `dark` = tamsios / `light` = šviesios (3.0.7) |
| `party_pic_name` | – | Vardas ant paveikslėlio. Palikite tuščią, jei norite paveikslėlio be vardo. (3.0.7) |
| `party_pic_date` | įjungta | Data ant paveikslėlio (3.0.7) |
| `party_pic_days` | įjungta | Dienos be pertraukos ant paveikslėlio (3.0.7) |
| `party_pic_games` | įjungta | Žaidimų skaičius ant paveikslėlio (3.0.7) |

## Pasiekimai
| Raktas | Numatytasis | Reikšmė |
|---|---|---|
| `achievements_max_parallel` | 1 | žaidimų vienu metu |
| `achievements_max` | 0 | daugiausia vienam žaidimui, 0 = visi |
| `achievements_delay_seconds` / `achievements_delay_max_seconds` | 0 / 0 | pauzė tarp pasiekimų |
| `achievements_natural` | išjungta | pirma dažniausi |
| `ach_pace_mode` | `manual` | Eiliškumas ir pauzės: `manual` = Rankiniu būdu (sava pauzė sekundėmis) / `global` = Pagal atrakinimo dažnį pasaulyje / `friend` = Kaip viešame draugo profilyje |
| `ach_pace_basis` | `game` | Laikas nurodomas kaip `game` = valandos vienam žaidimui / `achievement` = vidutinės minutės vienam pasiekimui |
| `ach_pace_hours` | 10 | Valandos visiems žaidimo pasiekimams |
| `ach_pace_minutes` | 15 | Minučių vienam pasiekimui (vidutiniškai) |
| `ach_pace_even_share` | 25 | Tolygiai paskirstyto laiko dalis (%) |
| `ach_pace_jitter` | 30 | Atsitiktinis kiekvienos pauzės svyravimas (± %) |
| `ach_pace_min_gap_seconds` | 20 | Trumpiausia pauzė (sekundėmis) |
| `ach_pace_max_gap_minutes` | 180 | Ilgiausia pauzė (minutėmis, 0 = be ribos) |
| `ach_pace_first_delay_minutes` | 5 | Palaukti iki pirmo pasiekimo (minučių) |
| `ach_pace_friend` | – | Draugas (SteamID64, profilio nuoroda arba pasirinktas vardas) |
| `ach_pace_friend_speed` | 1 | Greitis (2 = dvigubai greičiau nei draugas) |
| `ach_pace_missing` | `global` | Pasiekimai, kurių draugas neturi: `global` = atrakinti paskui pagal dažnį pasaulyje / `blend` = atrakinti tarp jų, kur tinka pasaulinis dažnis / `skip` = palikti užrakintus |
| `ach_pace_fallback` | `global` | Kai profilis apie žaidimą nieko nerodo: `global` = naudoti atrakinimo dažnį pasaulyje / `skip` = palikti žaidimą ramybėje |
| `ach_pace_more` | – | Daugiau profilių (atskirti kableliais) (2.5.4) |
| `ach_pace_pick` | `first` | Kai profilių keli: `first` = imti pirmąjį tinkamą / `most` = imti tą, kuris turi daugiausia pasiekimų (2.5.4) |
| `ach_pace_take` | `both` | Iš profilio perimti: `both` = tvarką ir pauzes / `order` = tik tvarką (2.5.4) |
| `ach_pace_stretch` | `speed` | Žaidimo trukmė: `speed` = kaip profilyje, pakeista pagal greitį / `total` = ištempti ar suspausti iki žemiau nustatyto laiko (2.5.4) |
| `ach_pace_min_cover` | 20 | Pasiekimai su atrakinimo laiku, kuriuos profilis turi turėti (%, 0 = bet kiek) (2.5.4) |
| `ach_pace_max_bulk` | 50 | Praleisti profilį, jei daugiau atėjo vieną akimirką (%, 100 = niekada) (2.5.4) |
| `ach_pace_keep_days` | 30 | Laikyti šablonus (dienų, 0 = Steam klausti kaskart) (2.5.4) |
| `ach_pace_night` | išjungta | Naktį nieko neatrakinti (2.5.4) |
| `ach_pace_night_from` | 23 | Tylu nuo (valandos) (2.5.4) |
| `ach_pace_night_to` | 7 | Tylu iki (valandos) (2.5.4) |
| `ach_pace_night_spread` | 45 | Tęsti atsitiktinai iki … minučių po nakties (2.5.4) |
| `ach_pace_games` | – | Atskiras profilis šiam žaidimui (2.5.4) |
| `ach_fast_*` | `effort`, 0, 0, 0 … | Greičiausi 100 %: tvarka (`effort`, `rarest`, `open`, `progress`, `hours`), daugiausia atvirų pasiekimų, mažiausia dalis, mažiausia pažanga, kurie žaidimai praleidžiami, retųjų svoris |
| `ach_rates_days`, `ach_scan_parallel`, `ach_scan_delay_ms` | 30, 4, 200 | Kiek laiko galioja pasaulinės dalys, kiek žaidimų skaitoma vienu metu, pauzė tarp dviejų užklausų |
| `ach_guide_*` | `steam` | Vadovų paieška: svetainė (`steam`, `google`, `duckduckgo`, `bing`, `youtube`, `custom`), savas adresas, papildomi žodžiai, tiksli frazė, tvarka Steam svetainėje |
| `ach_chart_*` | 90, `day`, `auto` | Diagrama: laikotarpis dienomis (0 = viskas), stulpelis kiekvienai `day`/`week`/`month`/`year`, šaltinis, logaritminė skalė, kaupiamoji suma |
| `ach_count_library` | įjungta | skaičiuoti kiekvieną bibliotekos pasiekimą |
| `ach_count_steam` | įjungta | skaičiuoti kaip Steam profilis (1.0.9) |
| `ach_table_on` | įjungta | Pasiekimų kortelėje rodyti lentelę „biblioteka, nemokami paketai, visa Steam“ (2.2.1) |
| `ach_table_games` | įjungta | Stulpelis su žaidimų skaičiumi (2.2.1) |
| `ach_table_have` | įjungta | Stulpelis su tuo, ką jau turite (2.2.1) |
| `ach_table_gone` | išjungta | Skaičiuoti ir žaidimus, kurie nebeparduodami (2.2.1) |
| `ach_table_only_games` | išjungta | „Visi Steam žaidimai“: tik tikri žaidimai, be demonstracinių versijų ir programinės įrangos (2.2.1) |
| `perfect_on` | `true` | Stebėti žaidimus, kurie turi 100 % (3.2.0) |
| `perfect_hours` | `12` | Žiūrėti kas (valandų) (1–168) (3.2.0) |
| `perfect_tell` | `["new", "gone"]` | Pranešti apie: `new` Pridėta naujų pasiekimų / `gone` Pasiekimai atstatyti / `back` Žaidimas vėl turi 100 % (3.2.0) |
| `perfect_min` | `1` | Pranešti nuo tiek naujų pasiekimų (1–100) (3.2.0) |
| `perfect_again` | `"run"` | Kada pasiekimų režimas atrakina naujus: `run` Kai veiks kitą kartą / `wait` Tik po kelių dienų / `hand` Tik kai pasakau (3.2.0) |
| `perfect_wait_days` | `7` | Laukti tiek dienų (1–90) (3.2.0) |
| `perfect_family` | `false` | Ir iš Steam šeimos pasiskolinti žaidimai (3.2.0) |
| `perfect_keep_days` | `365` | Žaidimus, kurie vėl turi 100 %, laikyti sąraše (dienų) (0–3650) (3.2.0) |
| `perfect_desktop` | `true` | Pranešimas šiame kompiuteryje (3.2.0) |
| `perfect_phone` | `true` | Pranešimas telefone (3.2.0) |
| `catalog_cache` | išjungta | laikyti podėlyje atsakymus apie kiekvieną Steam programą, ne tik apie jūsų biblioteką (1.1.9) |
| `cache_dir` | tuščia | savas aplankas visiems podėliams; tuščia = `<data folder>\cache` (1.1.9) |
| `log_dir` | tuščia | savas aplankas žurnalo failams; tuščia = duomenų aplankas (1.8.3) |
| `move_compare` | `content` | kaip lyginama perkelta kopija: `content` arba `size` (1.8.3) |
| `move_originals` | `delete` | originalai po perkėlimo: `delete` arba `keep` (1.8.3) |
| `connect_settings` | `old` | kieno nustatymai galioja, kai prijungiamas senas aplankas: `old` (aplanko) arba `new` (šio kompiuterio) (2.1.5) |
| `achievements_order` | `progress` | tvarka |

## Nemokami paketai
| Raktas | Numatytasis | Reikšmė |
|---|---|---|
| `free_include_games` / `_demos` / `_dlc` / `_software` / `_soundtracks` / `_mods` | įjungta/išjungta/įjungta/įjungta/išjungta/išjungta | rūšys |
| `free_only_achievements` / `free_only_trading_cards` | įjungta / išjungta | savybės |
| `free_skip_owned` / `free_owned_from_steam` / `free_precheck` / `free_skip_ignored` | įjungta | patikrinimai prieš paimant |
| `free_only_wishlist` / `free_only_promos` | išjungta | atrankos siaurinimas |
| `free_reload_search` / `free_reload_details` / `free_reload_auto_skips` / `free_reload_manual_skips` | įjungta / įjungta / įjungta / išjungta | 🔄 Įkėlimo iš naujo langas: kas ištrinama (paskutinis pasirinkimas įsimenamas) |
| `free_window_limit` / `free_window_minutes` / `free_cooldown_minutes` | 30 / 90 / 91 | Steam aktyvinimų riba |
| `free_random_checks` | 2 | atsitiktiniai paketai, sprendžiantys po atsisakymo, 0 = kol vienas pavyks |
| `free_request_delay` | 1.5 | sekundės tarp užklausų |
| `free_include_playtests` / `free_playtest_request` | išjungta / išjungta | bandomieji žaidimai (playtest) kaip tipas; prašyti prieigos prie uždarų |
| `free_min_rating` / `free_min_reviews` / `free_keep_unrated` / `free_rating_from_base` | 0 / 0 / išjungta / įjungta | mažiausias įvertinimas %, mažiausias atsiliepimų skaičius, palikti pavadinimus be atsiliepimų, naudoti pagrindinio žaidimo įvertinimą |
| `free_tags_include` / `free_tags_exclude` / `free_tags_mode` | – / – / bet kokia | norimų Steam žymų ID / nepageidaujamos; `any` arba `all` |
| `free_languages` / `free_languages_mode` / `free_language_audio` / `free_keep_unknown` | – / bet kokia / išjungta / įjungta | Steam kalbų numeriai; `any` arba `all`, tik su visu įgarsinimu, palikti pavadinimus be duomenų |
| `free_pause_when_playing` / `free_pause_resume_minutes` | įjungta / 0 | pristabdyti ėmimą, kol žaidžiate; papildomos minutės uždarius žaidimą |
| `free_watch_hours` / `free_watch_claim` | 0 / įjungta | sargas |
| `free_live` / `free_live_minutes` | įjungta / 5 | skaityti Steam pakeitimų sąrašą; minutės tarp dviejų žvilgsnių (1–1440) |
| `free_live_first` / `free_live_tell` | visi / visi | kas keliama į priekį / apie ką pranešama: `all`, `timed` (tik su pabaigos data), `off` |
| `free_live_claim` | išjungta | radinius pridėti iškart, net kai „Nemokami paketai“ neveikia |
| `free_live_unreleased` / `free_live_recheck_hours` / `free_live_keep_days` | įjungta / 6 / 30 | įsiminti dar neišleistus paketus; žiūrėti į juos iš naujo kas … valandų; pamiršti radinį po … dienų |
| `free_live_catalog` | įjungta | įrašyti pasikeitusius žaidimus į Steam katalogą (reikia `catalog_cache`) |
| `free_dlc` | įjungta | Ieškoti nemokamų DLC visiems žaidimams (2.4.6) |
| `free_dlc_own` | įjungta | Ir žaidimai, kuriuos jau turite (2.4.6) |
| `free_dlc_first` | nauja | Į eilės priekį: `new` = Ką tik pridėtų žaidimų DLC, `all` = Visi nemokami DLC, `off` = Nieko, palikti sąrašo tvarką (2.4.6) |
| `free_dlc_claim` | nauja | Pridėti be „Paleisti“: `new` = Iškart po to, kai pridėtas jų žaidimas, `all` = Visi, `off` = Niekada, tik kol veikia „Nemokami paketai“ (2.4.6) |
| `free_dlc_always` | įjungta | Net kai DLC aukščiau išjungti (2.4.6) |
| `free_dlc_steam` | išjungta | Atidaryti programoje Steam DLC, kuriuos pridėti gali tik pati Steam (2.4.6) |
| `free_dlc_tell` | įjungta | Pranešti, kai kas nors rasta (2.4.6) |
| `free_dlc_days` | 14 | Žaidimą vėl peržiūrėti po (dienų) (2.4.6) |
| `free_dlc_pause_ms` | 1000 | Pauzė tarp dviejų klausimų (ms) (2.4.6) |
| `pipeline_loop` | įjungta | nuolatinis ratas: po pauzės kiti paketai (kiti grandinės žingsniai pašalinti 1.0.5) |

## Įrankiai
| Raktas | Numatytasis | Reikšmė |
|---|---|---|
| `cards_parallel` / `cards_check_minutes` | 4 / 20 | kolekcinės kortelės |
| `cards_order` | fewest_drops | Tvarka: `fewest_drops` pirma mažiausiai likusių kortelių, `most_drops` pirma daugiausia likusių kortelių, `least_played` pirma mažiausiai žaisti, `most_played` pirma daugiausia žaisti, `name` pagal pavadinimą, `appid` pagal AppID, `random` atsitiktinai (1.6.1) |
| `cards_warmup_hours` / `cards_warmup_parallel` | 0 / 20 | Apšilimas: žaidimus, turinčius mažiau valandų nei tiek, pirma paleisti kartu (0 = išjungta) / Žaidimų vienu metu per apšilimą (1.6.1) |
| `cards_mode` | `sweep` | Kolekcinės kortelės – Kaip: `sweep` = Vienu apėjimu (rekomenduojama) / `all` = Visi vienu metu / `own` = Mano skaičiai (3.0.4) |
| `cards_sweep_hours` | 3.0 | Kolekcinės kortelės – Valandų, kurių žaidimui pirmiausia reikia (3.0.4) |
| `cards_quick_minutes` | 5 | Kolekcinės kortelės – Naujų kortelių ieškoti kas (minučių) (3.0.4) |
| `cards_skip_hours` | 6.0 | Kolekcinės kortelės – Valandų be kortelės, kol pirmiau eina kiti (3.0.4) |
| `cards_hold_others` | įjungta | Kolekcinės kortelės – Tuo metu pristabdyti žaidimo laiką ir pasiekimus (3.0.4) |
| `cards_tell` | `card` | Kolekcinės kortelės – Pranešimas į telefoną: `card` = apie kiekvieną kortelę / `game` = apie kiekvieną baigtą žaidimą / `end` = tik kai viskas baigta / `off` = niekada (3.0.4) |
| `cw_on` | išjungta | Kortelių sargas – Pačiam ieškoti likusių kolekcinių kortelių (3.3.1) |
| `cw_hours` | 12 | Kortelių sargas – Žiūrėti kas (valandų) [1–168] (3.3.1) |
| `cw_do` | `start` | Kortelių sargas – Kai yra likusių kortelių: `start` = Surinkti / `tell` = Tik pranešti man (3.3.1) |
| `cw_which` | `all` | Kortelių sargas – Kurios kortelės skaičiuojamos: `all` = Visos likusios kortelės / `new` = Tik kortelės, atsiradusios nuo paskutinio žvilgsnio (3.3.1) |
| `cw_only` | išjungta | Kortelių sargas – Rinkti tik iš žaidimų su naujomis kortelėmis (3.3.1) |
| `cw_min` | 1 | Kortelių sargas – Pradėti tik nuo tiek likusių kortelių [1–100] (3.3.1) |
| `cw_busy` | `now` | Kortelių sargas – Jei veikia žaidimo laikas ar pasiekimai: `now` = Vis tiek pradėti korteles / `wait` = Palaukti, kol jie baigs (3.3.1) |
| `cw_refund` | įjungta | Kortelių sargas – Palikti ramybėje žaidimus, už kuriuos dar galima atgauti pinigus (3.3.1) |
| `cw_desktop` | įjungta | Kortelių sargas – Pranešimas šiame kompiuteryje (3.3.1) |
| `cw_phone` | įjungta | Kortelių sargas – Pranešimas telefone (3.3.1) |
| `market_sell_enabled` | išjungta | Leisti parduoti (visada su peržiūra ir klausimu) (1.6.1) |
| `market_strategy` | mažiausia | Kainos taisyklė: `lowest` tokia pati kaip pigiausias pasiūlymas, `undercut` truputį pigiau už pigiausią pasiūlymą, `median` neseniai parduotų mediana, `higher` didesnė iš pasiūlymo ir medianos (1.6.1) |
| `market_undercut` | 1 | Pigiau per (centų) (1.6.1) |
| `market_adjust_percent` | 0 | Padidinti ar sumažinti kainą (%) (1.6.1) |
| `market_min_price` | 0.05 | Mažiausia kaina, kurią moka pirkėjas (1.6.1) |
| `market_review_above` | 2 | Virš šios kainos – tik po vieną (0 = išjungta) (1.6.1) |
| `market_keep_copies` | 1 | Kiekvieno daikto vienetai, kurie lieka (1.6.1) |
| `market_keep_foil` | įjungta | Niekada neparduoti blizgančių kortelių (1.6.1) |
| `market_kinds` | kortelė | „Siūlyti“ parenka: `card` Kortelė, `foil` Blizganti kortelė, `booster` Kortelių pakelis, `background` Fonas, `emoticon` Jaustukas, `gems` Brangakmeniai, `other` Kita (1.6.1) |
| `market_exclude` | "" | Niekada neparduoti šių žaidimų daiktų (AppID) (1.6.1) |
| `market_daily_items` | 50 | Daugiausia vienetų per dieną (0 = be ribos) (1.6.1) |
| `market_daily_value` | 0 | Didžiausia suma per dieną (0 = be ribos) (1.6.1) |
| `market_price_pause` | 4 | Pauzė tarp kainų (sekundėmis) (1.6.1) |
| `market_sell_pause` | 10 | Pauzė tarp pardavimų (sekundėmis) (1.6.1) |
| `market_sell_block` | 0 | Ilgesnė pertrauka po tiek daiktų (0 = niekada) (3.2.5) |
| `market_sell_rest` | 5 | Tos pertraukos trukmė (minutėmis) (3.2.5) |
| `market_sell_waiting` | 0 | Palaukti, kol nepatvirtinta tiek pasiūlymų (0 = netikrinti) (3.2.5) |
| `market_sell_order` | `list` | Pardavimo tvarka: `list` = kaip sąraše, `dear` = pirmiausia brangiausi, `cheap` = pirmiausia pigiausi, `game` = žaidimas po žaidimo (3.2.5) |
| `market_backoff_minutes` | 5 | Palaukti po „per daug užklausų“ (minučių) (1.6.1) |
| `market_price_hours` | 12 | Kainą naudoti (valandų) (1.6.1) |
| `market_currency` | 3 | Valiuta, kol piniginė nežinoma (1.6.1) |
| `market_destroy_enabled` | išjungta | Leisti brangakmenius, ženkliukus ir kortelių pakelius (atšaukti negalima) (1.6.1) |
| `market_orders_with_prices` | išjungta | „Gauti kainas“ klausia ir didžiausio pirkimo užsakymo (1.8.9) |
| `market_order_min_percent` | 70 | Parduoti pagal pirkimo užsakymą tik nuo šios pigiausio pasiūlymo dalies (%, 0 = visada) (1.8.9) |
| `market_order_levels` | 1 | Kiek pirkimo užsakymų kainos pakopų naudoti (1.8.9) |
| `market_reprice_raise` | įjungta | Naujos kainos gali būti ir didesnės (1.8.9) |
| `market_reprice_max_drop` | 50 | Niekada nemažinti kainos daugiau kaip (%) (1.8.9) |
| `market_reprice_min_change` | 1 | Neliesti mažesnių kainos pokyčių (centais) (1.8.9) |
| `market_reprice_min_days` | 0 | Tik pasiūlymai, kuriems bent tiek dienų (1.8.9) |
| `market_booster_keep` | 0 | Kiekvieno žaidimo kortelių pakeliai, kurie lieka neatplėšti (1.8.9) |
| `market_booster_gems_keep` | 0 | Brangakmeniai, kurie paliekami (1.8.9) |
| `market_booster_untradable` | išjungta | Naudoti ir brangakmenius, iš kurių išeina nemainytinas pakelis (1.8.9) |
| `market_booster_max` | 10 | Daugiausia kortelių pakelių vienu kartu (0 = be ribos) (1.8.9) |
| `market_trade_bot` | įjungta | Rodyti trūkstamas korteles pas mainų botą (SteamCardExchange) (1.9.1) |
| `market_trade_filter` | visi | Ženkliukų sąrašas rodo: `all` visus ženkliukus, `some` tik su kortelėmis pas mainų botą, `complete` tik jei mainų botas turi visas trūkstamas korteles (1.9.1) |
| `market_trade_max_missing` | 0 | Su šiuo filtru: daugiausia trūkstamų kortelių (0 = kiek nori) (1.9.1) |
| `market_trade_max_credits` | 0 | Su šiuo filtru: daugiausia kreditų už kortelę (0 = kiek nori) (1.9.1) |
| `market_trade_auto` | išjungta | Klausti mainų boto kaskart įkeliant ženkliukus (1.9.1) |
| `market_trade_details` | įjungta | „Trūkstamos kortelės“ perskaito ir mainų boto puslapį apie tą žaidimą (1.9.1) |
| `market_trade_hours` | 6 | Mainų boto atsargas naudoti (valandų) (1.9.1) |
| `inventory_filter` | {} | Filtras (1.9.3) |
| `inventory_protect` | [] | Apsaugoti / nebesaugoti (1.9.3) |
| `inventory_kinds` | card, foil, booster, background, emoticon, other | „Parduoti viską“ apima (1.9.3) |
| `inventory_keep_copies` | 0 | Kiekvieno daikto vienetai, kurie lieka (1.9.3) |
| `inventory_keep_foil` | išjungta | Niekada neparduoti blizgančių kortelių (1.9.3) |
| `inventory_min_price` | 0.03 | Mažiausia kaina, kurią moka pirkėjas (1.9.3) |
| `inventory_review_above` | 2.0 | Virš šios kainos – tik po vieną (0 = išjungta) (1.9.3) |
| `inventory_daily_items` | 0 | Daugiausia vienetų per dieną (0 = be ribos) (1.9.3) |
| `inventory_daily_value` | 0.0 | Didžiausia suma per dieną (0 = be ribos) (1.9.3) |
| `inventory_fresh_hours` | 6 | Prieš parduodant iš naujo klausti kainų, senesnių kaip (valandų) (1.9.3) |
| `inventory_autoload` | įjungta | Įkelti inventorių atidarius šį puslapį (1.9.3) |
| `inventory_autoprice` | išjungta | Kainas gauti iškart po įkėlimo (1.9.3) |
| `inventory_skip_games` | "" | Neįkelti šių žaidimų inventorių (AppID) (1.9.3) |
| `inventory_load_pause` | 3.0 | Pauzė tarp dviejų inventorių (sekundėmis) (1.9.3) |
| `inventory_double` | market | Dukart spustelėjus (1.9.3) |
| `inventory_columns` | name, game, kind, count, net, total, state | Stulpeliai (1.9.3) |
| `inventory_old_prices` | įjungta | Toliau rodyti senas kainas (pilkai), kol bus naujų (2.3.8) |
| `inventory_worth` | įjungta | Vieną kartą per dieną užrašyti, kiek vertas inventorius (2.3.8) |
| `inventory_history_auto` | išjungta | Kainų istoriją įkelti kartu su kainomis (dar vienas klausimas kiekvienam daiktui) (2.3.8) |
| `inventory_update_days` | 1 | Mano daiktai (turinys ir kainos) (2.4.4) |
| `inventory_history_hours` | 168 | Kainų istorijos vėl klausti po (valandų) (2.3.8) |
| `inventory_history_days` | 0 | Kiek istorijos dienų laikyti kiekvienam daiktui (0 = viską) (2.3.8) |
| `inventory_log_keep` | išjungta | Kiek laiko laikyti (2.4.0) |
| `inventory_log_own_days` | 60 | Savas dienų skaičius (senesni įrašai ištrinami) (2.4.0) |
| `inventory_log_counts` | įjungta | Užrašyti, kai pasikeičia vienetų skaičius (2.4.0) |
| `inventory_log_prices` | įjungta | Užrašyti, kai pasikeičia kaina (2.4.0) |
| `inventory_log_step` | pakeitimas | Kaip tiksliai sekti kainas (2.4.0) |
| `inventory_log_auto_hours` | 24 | Savaime skaityti inventorių kas … valandų (0 = tik spustelėjus „Įkelti“) (2.4.0) |
| `inventory_log_auto_prices` | išjungta | Tada klausti ir kainų (po vieną klausimą daiktui) (2.4.0) |
| `inventory_log_items` | {} | Laikyti šį daiktą (2.4.0) |
| `wishlist_check_hours` / `wishlist_min_discount` / `wishlist_max_price` / `wishlist_country` | 0 / 50 / 0 / auto | pasiūlymų įspėjimas |
| `wp_scope` | `all` | Norų sąrašas ir nuolaidų įspėjimas – Pranešti apie: `all` = visus norų sąrašo žaidimus / `own` = tik žaidimus su savo pageidaujama kaina (3.3.3) |
| `wp_low` | `off` | Norų sąrašas ir nuolaidų įspėjimas – Visi žaidimai: ir esant mažiausiai kainai: `off` = ne / `match` = kai ji pasiekta / `new` = tik kai pigiau už ją (3.3.3) |
| `wp_ends` | 0 | Norų sąrašas ir nuolaidų įspėjimas – Priminti likus … val. iki pasiūlymo pabaigos (0 = ne) [0–168] (3.3.3) |
| `wp_desktop` | įjungta | Norų sąrašas ir nuolaidų įspėjimas – Pranešimas šiame kompiuteryje (3.3.3) |
| `wp_phone` | įjungta | Norų sąrašas ir nuolaidų įspėjimas – Pranešimas telefone (3.3.3) |
| `savegame_dir` / `savegame_keep` | duomenų aplankas / 10 | išsaugojimai |
| `asv_on` | išjungta | Savaime daryti išsaugojimų atsargines kopijas – Daryti kopiją pažaidus (3.3.4) |
| `asv_keep` | 5 | Savaime daryti išsaugojimų atsargines kopijas – Savaiminių kopijų kiekvienam žaidimui (0 = visos) [0–999] (3.3.4) |
| `asv_scope` | `all` | Savaime daryti išsaugojimų atsargines kopijas – Kurie žaidimai: `all` = Visi, kuriuos žaidžiu / `only` = Tik esantys sąraše / `except` = Visi, išskyrus esančius sąraše (3.3.4) |
| `asv_games` | `[]` | Savaime daryti išsaugojimų atsargines kopijas – Žaidimų sąrašas (AppID) (3.3.4) |
| `asv_wait` | 20 | Savaime daryti išsaugojimų atsargines kopijas – Kiek sekundžių palaukti žaidimui pasibaigus [5–600] (3.3.4) |
| `asv_start` | išjungta | Savaime daryti išsaugojimų atsargines kopijas – Daryti kopiją ir žaidimui prasidedant (3.3.4) |
| `asv_every` | 0 | Savaime daryti išsaugojimų atsargines kopijas – Ir žaidžiant, kas … minučių (0 = ne) [0–240] (3.3.4) |
| `asv_min` | 0 | Savaime daryti išsaugojimų atsargines kopijas – Tik pažaidus bent … minučių [0–120] (3.3.4) |
| `asv_days` | 0 | Savaime daryti išsaugojimų atsargines kopijas – Savaimines kopijas trinti po … dienų (0 = niekada) [0–3650] (3.3.4) |
| `asv_max_mb` | 500 | Savaime daryti išsaugojimų atsargines kopijas – Praleisti žaidimus, kurių išsaugojimai didesni kaip … MB [1–100000] (3.3.4) |
| `asv_total_mb` | 0 | Savaime daryti išsaugojimų atsargines kopijas – Vieta visoms savaiminėms kopijoms kartu, MB (0 = be ribos) [0–10000000] (3.3.4) |
| `asv_tell` | `trouble` | Savaime daryti išsaugojimų atsargines kopijas – Pranešimai apie savaimines kopijas: `trouble` = Tik kai kas nors nepavyko / `all` = Po kiekvienos kopijos / `none` = Niekada (3.3.4) |
| `asv_desktop` | įjungta | Savaime daryti išsaugojimų atsargines kopijas – Pranešimas šiame kompiuteryje (3.3.4) |
| `asv_phone` | įjungta | Savaime daryti išsaugojimų atsargines kopijas – Pranešimas telefone (3.3.4) |
| `lv_on` | išjungta | Steam lygis – Reguliariai žiūrėti mano lygį (3.3.5) |
| `lv_hours` | 12 | Steam lygis – Žiūrėti kas (valandų) [1–168] (3.3.5) |
| `lv_goal` | `next` | Steam lygis – Tikslas: `next` = Kitas lygis / `ten` = Kita apvali dešimtis (nauja vitrina) / `own` = Mano pasirinktas lygis (3.3.5) |
| `lv_own` | 100 | Steam lygis – Mano tikslas: lygis [1–5000] (3.3.5) |
| `lv_badge` | 5 | Steam lygis – Gaminti ženkliukus iki šio lygio [1–5] (3.3.5) |
| `lv_foil` | išjungta | Steam lygis – Ir blizgantys ženkliukai (brangu) (3.3.5) |
| `lv_skip_drops` | įjungta | Steam lygis – Praleisti žaidimus, iš kurių kortelės dar krenta nemokamai (3.3.5) |
| `lv_step` | 0 | Steam lygis – Daugiausia už vieną ženkliuko lygį (0 = be ribos) [0–1000] (3.3.5) |
| `lv_budget` | 0 | Steam lygis – Daugiausia iš viso (0 = be ribos) [0–100000] (3.3.5) |
| `lv_sets` | 10 | Steam lygis – Vienu kartu suskaičiuoti tiek rinkinių [1–200] (3.3.5) |
| `lv_tell` | `up` | Steam lygis – Pranešti man: `up` = Pasiekus kiekvieną naują lygį / `goal` = Tik kai pasiektas mano tikslas / `none` = Niekada (3.3.5) |
| `lv_desktop` | įjungta | Steam lygis – Pranešimas šiame kompiuteryje (3.3.5) |
| `lv_phone` | įjungta | Steam lygis – Pranešimas telefone (3.3.5) |
| `sc_on` | išjungta | Steam patikra – Reguliariai tikrinti Steam (3.3.7) |
| `sc_tell` | `changed` | Steam patikra – Pranešti apie: `changed` = Tik kai Steam ką nors pakeitė / `all` = Ir dėl pasibaigusio prisijungimo, neteisingo rakto ar gedimo / `none` = Niekada (3.3.7) |
| `sc_hours` | 24 | Steam patikra – Žiūrėti kas (valandų) [1–336] (3.3.7) |
| `sc_sure` | 2 | Steam patikra – Pranešti tik po tiek žvilgsnių iš eilės [1–5] (3.3.7) |
| `sc_well` | įjungta | Steam patikra – Pranešti ir tada, kai vėl veikia (3.3.7) |
| `sc_pause` | 1 | Steam patikra – Pauzė tarp dviejų klausimų (sekundėmis) [0.5–30] (3.3.7) |
| `sc_slow` | 10 | Steam patikra – Atsakymas laikomas lėtu nuo (sekundžių, 0 = niekada) [0–60] (3.3.7) |
| `sc_probes` | `all` | Steam patikra – Ko klausti Steam: `price` = Parduotuvės kainos / `dlcs` = Žaidimo DLC (3.4.9) / `details` = Vieno žaidimo duomenys / `page` = Žaidimo parduotuvės puslapis / `search` = Nemokamų žaidimų paieška / `tags` = Žymų pavadinimai / `rare` = Kokie reti pasiekimai / `sets` = Pasiekimų sąrašas su jo rinkiniais / `news` = Žaidimo naujienos / `players` = Kiek žmonių žaidžia žaidimą (3.5.2) / `mods` = Workshop modifikacijų versijos (3.5.9) / `servers` = Steam serverių sąrašas / `market` = Turgaus kainos / `library` = Jūsų žaidimai ir jų valandos / `counts` = Jūsų pasiekimai pagal žaidimą / `trophies` = Kokie reti jūsų pasiekimai (3.4.3) / `level` = Jūsų lygis ir ženkliukai / `profile` = Jūsų profilis / `wishes` = Jūsų norų sąrašas / `friends` = Jūsų draugų sąrašas / `owned` = Kas priklauso jūsų paskyrai / `licences` = Jūsų licencijos / `history` = Jūsų pirkimų istorija / `cloud` = Failai Steam Cloud (3.5.3) / `badges` = Jūsų ženkliukų puslapis su krentančiomis kortelėmis / `inventory` = Jūsų inventorius / `wallet` = Jūsų piniginės valiuta ir mokesčiai / `listings` = Jūsų pasiūlymai turguje / `boosters` = Kortelių pakelių gamybos puslapis / `family` = Jūsų Steam šeima / `devices` = Prie Steam prisijungę įrenginiai (3.3.7) |
| `sc_desktop` | įjungta | Steam patikra – Pranešimas šiame kompiuteryje (3.3.7) |
| `sc_phone` | įjungta | Steam patikra – Pranešimas telefone (3.3.7) |
| `ssg_on` | išjungta | Savaime kopijuoti ekrano kopijas – Savaime kopijuoti naujas ekrano kopijas (3.3.8) |
| `ssg_dir` | `""` | Savaime kopijuoti ekrano kopijas – Kopijų aplankas. Tuščia = „Steam-Screenshots“ jūsų paveikslėliuose. Jei pasirinksite aplanką, kurį sinchronizuoja jūsų debesis, pavyzdžiui, Proton Drive ar OneDrive, paveikslėliai atsidurs ten patys. (3.3.8) |
| `ssg_layout` | `game` | Savaime kopijuoti ekrano kopijas – Kaip rikiuojamos kopijos: `game` = Po aplanką kiekvienam žaidimui / `game_year` = Žaidimas, tada metai / `year_game` = Metai, tada žaidimas / `month` = Po aplanką kiekvienam mėnesiui / `flat` = Viskas viename aplanke (3.3.8) |
| `ssg_scope` | `all` | Savaime kopijuoti ekrano kopijas – Kurie žaidimai: `all` = Visi, kuriuos žaidžiu / `only` = Tik esantys sąraše / `except` = Visi, išskyrus esančius sąraše (3.3.8) |
| `ssg_games` | `[]` | Savaime kopijuoti ekrano kopijas – Žaidimų sąrašas (AppID) (3.3.8) |
| `ssg_play` | įjungta | Savaime kopijuoti ekrano kopijas – Žiūrėti, kai baigiu žaisti (3.3.8) |
| `ssg_wait` | 10 | Savaime kopijuoti ekrano kopijas – Kiek sekundžių palaukti žaidimui pasibaigus [5–600] (3.3.8) |
| `ssg_every` | 60 | Savaime kopijuoti ekrano kopijas – Žiūrėti ir kas … minučių (0 = ne) [0–1440] (3.3.8) |
| `ssg_start` | įjungta | Savaime kopijuoti ekrano kopijas – Žiūrėti ir paleidus programą (3.3.8) |
| `ssg_past` | įjungta | Savaime kopijuoti ekrano kopijas – Kopijuoti ir senesnius paveikslėlius (3.3.8) |
| `ssg_readable` | įjungta | Savaime kopijuoti ekrano kopijas – Failus vadinti pagal žaidimą ir datą (3.3.8) |
| `ssg_hidden` | išjungta | Savaime kopijuoti ekrano kopijas – Kopijuoti ir paslėptų žaidimų paveikslėlius (3.3.8) |
| `ssg_accounts` | išjungta | Savaime kopijuoti ekrano kopijas – Visų šio kompiuterio Steam paskyrų paveikslėliai (3.3.8) |
| `ssg_free_mb` | 1000 | Savaime kopijuoti ekrano kopijas – Diske palikti laisvą bent … MB (0 = netikrinti) [0–1000000] (3.3.8) |
| `ssg_tell` | `trouble` | Savaime kopijuoti ekrano kopijas – Pranešimai apie nukopijuotas ekrano kopijas: `trouble` = Tik kai kas nors nepavyko / `all` = Kai tik kas nors nukopijuota / `none` = Niekada (3.3.8) |
| `ssg_desktop` | įjungta | Savaime kopijuoti ekrano kopijas – Pranešimas šiame kompiuteryje (3.3.8) |
| `ssg_phone` | įjungta | Savaime kopijuoti ekrano kopijas – Pranešimas telefone (3.3.8) |
| `room_on` | išjungta | Atlaisvinti vietos pilnuose diskuose – Stebėti diskus ir pranešti, kai kuris beveik pilnas (3.4.0) |
| `room_mode` | `gb` | Atlaisvinti vietos pilnuose diskuose – Diskas laikomas beveik pilnu: `gb` = žemiau tam tikro GB skaičiaus / `percent` = žemiau tam tikros disko dalies (3.4.0) |
| `room_gb` | 50 | Atlaisvinti vietos pilnuose diskuose – Pranešti, kai laisva mažiau kaip … GB [1–100000] (3.4.0) |
| `room_percent` | 10 | Atlaisvinti vietos pilnuose diskuose – Pranešti, kai laisva mažiau kaip … procentų [1–90] (3.4.0) |
| `room_goal` | 100 | Atlaisvinti vietos pilnuose diskuose – Tiek GB galiausiai turi būti laisva [1–100000]. Programa pažymi tik tiek žaidimų, kiek tam reikia. Mažuose diskuose ji prašo ne daugiau kaip 90 procentų. (3.4.0) |
| `room_order` | `mix` | Atlaisvinti vietos pilnuose diskuose – Pirmiausia siūlyti: `mix` = Didelius ir seniai nežaistus / `old` = Ilgiausiai nežaistus / `size` = Didžiausius / `hours` = Turinčius mažiausiai jūsų valandų (3.4.0) |
| `room_real` | įjungta | Atlaisvinti vietos pilnuose diskuose – Pirmiausia atimti mano idlinimą. Atimti galima tik šios programos užrašytas eigas. Be šito vakar idlintas žaidimas laikomas vakar žaistu. (3.4.0) |
| `room_rest` | 90 | Atlaisvinti vietos pilnuose diskuose – Žaidimai, iš tikrųjų žaisti per paskutines … dienų, lieka (0 = nesvarbu) [0–3650] (3.4.0) |
| `room_fresh` | 14 | Atlaisvinti vietos pilnuose diskuose – Neišbandyti žaidimai lieka … dienų po įdiegimo ar atnaujinimo [0–365] (3.4.0) |
| `room_hours` | 0 | Atlaisvinti vietos pilnuose diskuose – Žaidimai su … ar daugiau jūsų valandų lieka (0 = nesvarbu) [0–100000] (3.4.0) |
| `room_min_mb` | 1000 | Atlaisvinti vietos pilnuose diskuose – Nesiūlyti žaidimų, mažesnių kaip … MB [0–1000000] (3.4.0) |
| `room_leftovers` | įjungta | Atlaisvinti vietos pilnuose diskuose – Pirmiausia skaičiuoti, ką Steam pamiršo. Šešėliuoklių podėlis, Workshop failai ir nebeįdiegtų žaidimų atsisiuntimai. Skiltyje „Likučiai“ jie keliauja į šiukšlinę, tada tenka atsisakyti mažiau žaidimų. (3.4.0) |
| `room_never` | `[]` | Atlaisvinti vietos pilnuose diskuose – Niekada nesiūlyti šių žaidimų. AppID, atskirti kableliais. Sąrašas lange ir telefono programėlė tam turi mygtuką. (3.4.0) |
| `room_skip` | `""` | Atlaisvinti vietos pilnuose diskuose – Neliesti šių diskų. Pavyzdžiui, D: arba /media/games, keli atskiriami kabliataškiais. (3.4.0) |
| `room_every` | 60 | Atlaisvinti vietos pilnuose diskuose – Žiūrėti kas … minučių [5–1440] (3.4.0) |
| `room_again` | 7 | Atlaisvinti vietos pilnuose diskuose – Vėl priminti po … dienų (0 = tik vieną kartą) [0–365] (3.4.0) |
| `room_desktop` | įjungta | Atlaisvinti vietos pilnuose diskuose – Pranešimas šiame kompiuteryje (3.4.0) |
| `room_phone` | įjungta | Atlaisvinti vietos pilnuose diskuose – Pranešimas telefone (3.4.0) |
| `diary_on` | įjungta | Žaidimų dienoraštis – Rašyti dienoraštį (3.4.1) |
| `diary_min` | 3 | Žaidimų dienoraštis – Trumpesni seansai nesiskaito (minutėmis) [0–120] (3.4.1) |
| `diary_gap` | 10 | Žaidimų dienoraštis – Pertrauka iki … minučių dar yra tas pats seansas [0–240]. Paleidimui iš naujo ar strigčiai. Pati pertrauka žaidimu nelaikoma. (3.4.1) |
| `diary_break` | 0 | Žaidimų dienoraštis – Priminti apie pertrauką po … minučių (0 = niekada) [0–1440] (3.4.1) |
| `diary_limit` | 0 | Žaidimų dienoraštis – Pranešti, kai per vieną dieną pražaidžiu … minučių (0 = niekada) [0–1440] (3.4.1) |
| `diary_report` | `none` | Žaidimų dienoraštis – Siųsti santrauką: `none` = Niekada / `week` = Kas savaitę, pirmadienį / `month` = Kas mėnesį, pirmą dieną (3.4.1) |
| `diary_max` | 24 | Žaidimų dienoraštis – Ilgesni seansai nesiskaito (valandomis) [0–168]. Kažkas pamiršo uždaryti žaidimą. 0 = skaičiuojamas kiekvienas seansas. (3.4.1) |
| `diary_day` | 0 | Žaidimų dienoraštis – Diena prasideda … valandą [0–12]. Su 5 naktis, pražaista iki ketvirtos, priklauso ankstesniam vakarui. (3.4.1) |
| `diary_never` | `[]` | Žaidimų dienoraštis – Ne į dienoraštį. AppID, atskirti kableliais: pavyzdžiui, Steam programos, kurios veikia visą dieną. (3.4.1) |
| `diary_keep` | 0 | Žaidimų dienoraštis – Seansus pamiršti po … dienų [0–36500]. 0 = laikyti visam laikui. To, kas pamiršta, sugrąžinti negalima. (3.4.1) |
| `diary_break_again` | 30 | Žaidimų dienoraštis – … ir vėl kas … minučių (0 = tik vieną kartą) [0–1440] (3.4.1) |
| `diary_hour` | 9 | Žaidimų dienoraštis – Santrauka ne anksčiau kaip … valandą [0–23] (3.4.1) |
| `diary_desktop` | įjungta | Žaidimų dienoraštis – Pranešimas šiame kompiuteryje (3.4.1) |
| `diary_phone` | įjungta | Žaidimų dienoraštis – Pranešimas telefone (3.4.1) |
| `trophy_own` | išjungta | Trofėjų spinta – Tik žaidimai be šios programos pagalbos. Praleidžia kiekvieną žaidimą, kuriame kada nors veikė pasiekimų režimas arba kurį jis užbaigė, kiek ši programa prisimena. (3.4.3) |
| `trophy_on` | išjungta | Trofėjų spinta – Savaime ieškoti naujų (3.4.3) |
| `trophy_hours` | 24 | Trofėjų spinta – Žiūrėti kas … valandų [1–336] (3.4.3) |
| `trophy_tell` | `none` | Trofėjų spinta – Pranešti, kai atsiranda retas: `none` = Niekada / `own` = Tik žaidimai be šios programos pagalbos / `all` = Visi žaidimai (3.4.3) |
| `trophy_rare` | 5 | Trofėjų spinta – Retas pranešimui: iki … % žaidėjų [0.1–50] (3.4.3) |
| `trophy_secret` | įjungta | Trofėjų spinta – Rodyti paslėptų pasiekimų tekstą (3.4.3) |
| `trophy_zero` | įjungta | Trofėjų spinta – Įskaičiuoti 0,0 % pasiekimus. Steam rašo 0,0 % ir tada, kai pasiekimas visai naujas arba jo skaičiai sugedę. (3.4.3) |
| `trophy_per_game` | 0 | Trofėjų spinta – Daugiausia … iš kiekvieno žaidimo sąraše [0–50]. 0 = 50 rečiausių iš kiekvieno žaidimo. Sumos visada apima visus. (3.4.3) |
| `trophy_most` | 0 | Trofėjų spinta – Praleisti žaidimus, kuriuose pasiekimų daugiau nei … [0–10000]. 0 = be ribos. Kai kurie žaidimai tūkstančius išdalija už nieką. (3.4.3) |
| `trophy_skip` | `[]` | Trofėjų spinta – Praleisti šiuos žaidimus. AppID, atskirti kableliais. Jie neįskaičiuojami nei į sąrašą, nei į sumas. (3.4.3) |
| `trophy_days` | 30 | Trofėjų spinta – Procentus skaityti iš naujo po … d. [1–365]. Tuo tarpu klausiama tik apie žaidimus su naujais pasiekimais. Didelėje bibliotekoje tai sutaupo daug laukimo ir Steam, ir jums. (3.4.3) |
| `trophy_batch` | 50 | Trofėjų spinta – Žaidimų viename klausime Steam [5–100] (3.4.3) |
| `trophy_pause` | 1 | Trofėjų spinta – Pauzė tarp dviejų klausimų, sekundėmis [0.5–30] (3.4.3) |
| `trophy_desktop` | įjungta | Trofėjų spinta – Pranešimas šiame kompiuteryje (3.4.3) |
| `trophy_phone` | įjungta | Trofėjų spinta – Pranešimas telefone (3.4.3) |
| `pile_on` | įjungta | Gėdos krūva – Stebėti krūvą. Pažiūri kelis kartus per dieną ir vieną kartą per dieną užsirašo, kokio aukščio krūva – diagramai ir pranešimams. Steam dėl to nieko neklausiama. (3.4.4) |
| `pile_touch` | 15 | Gėdos krūva – Iš tikrųjų žaista trumpiau kaip … minučių = nė karto neliesta [0–600] (3.4.4) |
| `pile_rest` | 60 | Gėdos krūva – Numesta po … dienų nežaidus [1–3650] (3.4.4) |
| `pile_time` | `main` | Gėdos krūva – Kuris perėjimo laikas skaičiuojamas: `main` = Istorija (rekomenduojama) / `extra` = Istorija su priedais / `full` = Viskas (100 %). Jei jo nėra, naudojamas artimiausias kitas. Jūsų pačių laikai visada svarbesni. (3.4.4) |
| `pile_done` | 100 | Gėdos krūva – Baigta nuo … % perėjimo laiko [10–500]. Steam nesako, ar matėte titrus, todėl tenka pasikliauti valandomis. Jei su kuriuo žaidimu neteisinga, nustatykite sąraše ranka. (3.4.4) |
| `pile_full` | įjungta | Gėdos krūva – Visi pasiekimai = įveikta. Tik jei juos atrakinote patys. Žaidimai, kuriuose pasiekimus atrakino ši programa, nesiskaito, kaip ir žaidimai, kurių niekada nežaidėte. (3.4.4) |
| `pile_guess` | 0 | Gėdos krūva – Žaidimams be žinomo laiko laikyti … valandų (0 = palikti atvirą) [0–1000]. Naudojama likusiam laikui ir būsenai „baigta“. Tokie laikai pažymėti ~. (3.4.4) |
| `pile_igdb` | įjungta | Gėdos krūva – Trūkstamų laikų klausti IGDB. Tik su jūsų pačių nemokamu IGDB raktu, tuo pačiu kaip perėjimo laikams bibliotekoje. Be jo skaičiuojami tik išsaugoti ir jūsų įrašyti laikai. (3.4.4) |
| `pile_going` | įjungta | Gėdos krūva – Krūvoje yra ir žaidimai, kuriuos dabar žaidžiu (3.4.4) |
| `pile_free` | išjungta | Gėdos krūva – Skaičiuoti nemokamus žaidimus (3.4.4) |
| `pile_family` | išjungta | Gėdos krūva – Skaičiuoti iš Steam šeimos pasiskolintus žaidimus (3.4.4) |
| `pile_never` | `[]` | Gėdos krūva – Ne į krūvą. AppID, atskirti kableliais: pavyzdžiui, našumo testai ir įrankiai. (3.4.4) |
| `pile_order` | `near` | Gėdos krūva – Ką užbaigti toliau: `near` = Pirmiausia toliausiai pažengę / `short` = Pirmiausia tie, kuriems liko mažiausia / `old` = Pirmiausia ilgiausiai laukiantys / `long` = Pirmiausia tie, kuriems liko daugiausia (3.4.4) |
| `pile_next_max` | 0 | Gėdos krūva – Siūlyti tik žaidimus, kuriems liko ne daugiau kaip … valandų (0 = bet kiek) [0–10000] (3.4.4) |
| `pile_pace` | 0 | Gėdos krūva – Žaidžiu … valandų per savaitę (0 = suskaičiuoti) [0–168]. Suskaičiuota iš jūsų žaidimų dienoraščio arba, kol dienoraštis jaunas, iš paskutinių dviejų savaičių platformoje Steam. Idlinti – tai ne žaisti. (3.4.4) |
| `pile_pace_days` | 30 | Gėdos krūva – Suskaičiuoti pagal paskutines … dienų [7–365] (3.4.4) |
| `pile_cheer` | išjungta | Gėdos krūva – Pranešti, kai užbaigiu žaidimą (3.4.4) |
| `pile_report` | `none` | Gėdos krūva – Siųsti santrauką: `none` = Niekada / `week` = Kas savaitę, pirmadienį / `month` = Kas mėnesį, pirmą dieną (3.4.4) |
| `pile_hour` | 9 | Gėdos krūva – Santrauka ne anksčiau kaip … valandą [0–23] (3.4.4) |
| `pile_desktop` | įjungta | Gėdos krūva – Pranešimas šiame kompiuteryje (3.4.4) |
| `pile_phone` | įjungta | Gėdos krūva – Pranešimas telefone (3.4.4) |
| `gone_on` | įjungta | Nebeparduodami – Savaime stebėti parduotuvę. Tik tada žinoma diena, kurią žaidimas dingsta. Tam reikia vieno klausimo Steam kas 200 žaidimų, be rakto ir prisijungimo. (3.4.7) |
| `gone_tell` | `none` | Nebeparduodami – Siųsti pranešimą: `none` = Niekada / `gone` = Kai žaidimas dingsta / `both` = Kai kuris nors dingsta arba grįžta (3.4.7) |
| `gone_order` | `newest` | Nebeparduodami – Sąrašo tvarka: `newest` = Pirmiausia dingę paskutiniai / `name` = Pagal pavadinimą / `hours` = Pirmiausia daugiausia žaisti (3.4.7) |
| `gone_wishes` | išjungta | Nebeparduodami – Stebėti ir mano norų sąrašą. Kas dingsta iš ten, to Steam išvis nebenusipirksite. Tokie žaidimai sąraše pažymėti širdele. (3.4.7) |
| `gone_elsewhere` | įjungta | Nebeparduodami – Tikrinti, ar jis dar parduodamas kitoje šalyje. Apie dingusius žaidimus klausia JAV parduotuvės (o JAV – britų). Kas ten parduodama, rodoma kaip „ne jūsų šalyje“. Jūsų šalis yra ta, kuri nustatyta norų sąrašui. (3.4.7) |
| `gone_apps` / `gone_tools` | išjungta / išjungta | Nebeparduodami – Ir programos / Ir įrankiai (4.0.6) |
| `gone_demos` | išjungta | Nebeparduodami – Ir demonstracinės bei bandomosios versijos. Atskirai jos niekada nebuvo parduodamos. Kai parduotuvės puslapis dingsta, tik pavadinimas pasako, kas tai buvo, pavyzdžiui, „Playtest“ arba „Demo“. (4.0.6) |
| `gone_family` | išjungta | Nebeparduodami – Skaičiuoti iš Steam šeimos pasiskolintus žaidimus (3.4.7) |
| `gone_sure` | 12 | Nebeparduodami – Prieš užrašant pažiūrėti antrą kartą po … valandų [0–72]. Steam parduotuvė kartais turi blogą dieną. 0 = užtenka pirmo žvilgsnio. (3.4.7) |
| `gone_hours` | 24 | Nebeparduodami – Žiūrėti kas … valandų [6–336] (3.4.7) |
| `gone_batch` | 200 | Nebeparduodami – Žaidimų viename klausime Steam [20–200] (3.4.7) |
| `gone_pause` | 2 | Nebeparduodami – Pauzė tarp dviejų klausimų, sekundėmis [0.5–30] (3.4.7) |
| `gone_skip` | `[]` | Nebeparduodami – Praleisti šiuos žaidimus. AppID, atskirti kableliais. Jie neįskaičiuojami nei į sąrašą, nei į sumas. (3.4.7) |
| `gone_desktop` | įjungta | Nebeparduodami – Pranešimas šiame kompiuteryje (3.4.7) |
| `gone_phone` | įjungta | Nebeparduodami – Pranešimas telefone (3.4.7) |
| `addon_on` | įjungta | Jūsų žaidimų DLC – Kainas atnaujinti savaime. Viena užklausa į Steam kas 200 žaidimų ir kas 200 DLC, be rakto ir be prisijungimo. (3.4.9) |
| `addon_tell` | `none` | Jūsų žaidimų DLC – Siųsti pranešimą: `none` = Niekada / `sale` = Kai trūkstamam DLC taikoma nuolaida / `new` = Kai atsiranda naujas DLC / `both` = Abu (3.4.9) |
| `addon_cut` | 50 | Jūsų žaidimų DLC – Nuo šios nuolaidos, % [1–100] (3.4.9) |
| `addon_max` | 0 | Jūsų žaidimų DLC – Tik iki šios kainos (0 = nesvarbu) [0–1000]. Jūsų parduotuvės valiuta. Galioja tik pranešimams, sąrašas visada rodo viską. (3.4.9) |
| `addon_order` | `cut` | Jūsų žaidimų DLC – Sąrašo tvarka: `cut` = Pirmiausia didžiausia nuolaida / `price` = Pirmiausia pigiausi / `name` = Pagal pavadinimą / `game` = Pagal žaidimą / `newest` = Pirmiausia naujausi (3.4.9) |
| `addon_games_order` | `near` | Jūsų žaidimų DLC – Žaidimų tvarka: `near` = Pirmiausia, kur trūksta mažiausiai / `cost` = Pirmiausia pigiausia užbaigti / `name` = Pagal pavadinimą / `hours` = Pirmiausia daugiausia žaisti (3.4.9) |
| `addon_music` | įjungta | Jūsų žaidimų DLC – Skaičiuoti garso takelius (3.4.9) |
| `addon_soon` | išjungta | Jūsų žaidimų DLC – Rodyti ir paskelbtus DLC (3.4.9) |
| `addon_off` | išjungta | Jūsų žaidimų DLC – Rodyti DLC, kurių nusipirkti negalima. Jie niekada nelaikomi trūkstamais, nes taip žaidimo niekas neužbaigtų. (3.4.9) |
| `addon_family` | išjungta | Jūsų žaidimų DLC – Skaičiuoti iš Steam šeimos pasiskolintus žaidimus (3.4.9) |
| `addon_played` | 0 | Jūsų žaidimų DLC – Tik žaidimai, turintys bent … valandų [0–10000] (3.4.9) |
| `addon_hours` | 24 | Jūsų žaidimų DLC – Žiūrėti kas … valandų [6–336] (3.4.9) |
| `addon_days` | 7 | Jūsų žaidimų DLC – Naujų DLC ieškoti kas … dienų [1–90] (3.4.9) |
| `addon_batch` | 200 | Jūsų žaidimų DLC – Žaidimų viename klausime Steam [20–200] (3.4.9) |
| `addon_pause` | 2 | Jūsų žaidimų DLC – Pauzė tarp dviejų klausimų, sekundėmis [0.5–30] (3.4.9) |
| `addon_skip` | `[]` | Jūsų žaidimų DLC – Praleisti šiuos žaidimus. Žaidimų arba atskirų DLC AppID, atskirti kableliais. Jie neskaičiuojami nei sąraše, nei sumose. (3.4.9) |
| `addon_desktop` | įjungta | Jūsų žaidimų DLC – Pranešimas šiame kompiuteryje (3.4.9) |
| `addon_phone` | įjungta | Jūsų žaidimų DLC – Pranešimas telefone (3.4.9) |
| `lo_on` | įjungta | Paleidimo parametrai – Žiūrėti savaime. Skaito vieną failą šiame kompiuteryje. Steam nieko neklausiama. (3.5.0) |
| `lo_auto` | įjungta | Paleidimo parametrai – Įrašyti pakeitimus, kai tik Steam uždaroma. Išjungta: jie laukia, kol spustelėsite „Įrašyti dabar“. Steam dėl to niekada neuždaroma. (3.5.0) |
| `lo_notice` | įjungta | Paleidimo parametrai – Užrašyti, kas pakeista ne per šią programą. Be šito nebus galima sugrąžinti nieko, ką Steam pamiršo. (3.5.0) |
| `lo_order` | `name` | Paleidimo parametrai – Sąrašo tvarka: `name` = Pagal pavadinimą / `hours` = Pirmiausia daugiausia žaisti / `changed` = Pirmiausia pakeista neseniausiai (3.5.0) |
| `lo_minutes` | 60 | Paleidimo parametrai – Žiūrėti kas … minučių [5–1440] (3.5.0) |
| `lo_wait` | 10 | Paleidimo parametrai – Uždarius Steam palaukti … sekundžių [0–120] (3.5.0) |
| `lo_hints` | įjungta | Paleidimo parametrai – Pasakyti, kas atrodo kaip apsirikimas. Neuždaryta kabutė, žodis du kartus, trūksta %command%. Tik užuominos: ką žaidimas supranta, žino tik jis pats. (3.5.0) |
| `lo_tools` | išjungta | Paleidimo parametrai – Ir tai, ko nėra bibliotekoje. Grąžinti žaidimai ir įrankiai dažnai palieka savo paleidimo parametrus. Steam čia nurodo tik jų numerį. (3.5.0) |
| `lo_keep` | 365 | Paleidimo parametrai – Pakeitimus laikyti … dienų (0 = visam laikui) [0–3650] (3.5.0) |
| `lo_backups` | 10 | Paleidimo parametrai – Steam failo kopijos [1–50]. Viena padaroma prieš kiekvieną rašymą. Kai jų daugiau, seniausia dingsta. (3.5.0) |
| `lo_desktop` | įjungta | Paleidimo parametrai – Pranešimas šiame kompiuteryje (3.5.0) |
| `lo_templates` | `["-novid -nojoy", "-windowed -noborder", "gamemoderun %command%"]` | Paleidimo parametrai – Išsaugoti kaip šabloną (3.5.0) |
| `players_on` | įjungta | Žaidėjų skaičius – Žiūrėti savaime. Steam į vieną klausimą atsako apie vieną žaidimą. Todėl apie didelę biblioteką klausiama saujomis per visą dieną, be rakto ir prisijungimo. (3.5.2) |
| `players_hours` | 24 | Žaidėjų skaičius – Žiūrėti kas … valandų [3–336] (3.5.2) |
| `players_tell` | `none` | Žaidėjų skaičius – Siųsti pranešimą: `none` = Niekada / `wake` = Kai žaidimas bunda / `fall` = Kai žaidimas užmiega / `both` = Abu (3.5.2) |
| `players_order` | `most` | Žaidėjų skaičius – Sąrašo tvarka: `most` = Pirmiausia daugiausia žaidėjų / `least` = Pirmiausia mažiausiai žaidėjų / `change` = Pirmiausia didžiausias skirtumas / `name` = Pagal pavadinimą / `hours` = Pirmiausia daugiausia žaisti (3.5.2) |
| `players_tiny` | 20 | Žaidėjų skaičius – Beveik nė vieno: mažiau kaip … žaidėjų [2–1000] (3.5.2) |
| `players_big` | 10000 | Žaidėjų skaičius – Pilna žmonių: nuo … žaidėjų [100–1000000] (3.5.2) |
| `players_rise` | 200 | Žaidėjų skaičius – Bunda: bent … % daugiau nei įprasta [20–5000] (3.5.2) |
| `players_fall` | 70 | Žaidėjų skaičius – Užmiega: bent … % mažiau nei įprasta [20–95] (3.5.2) |
| `players_least` | 50 | Žaidėjų skaičius – … ir bent tiek žaidėjų [1–100000]. Kitaip nuo vieno žaidėjo iki keturių būtų 300 % antplūdis. (3.5.2) |
| `players_days` | 14 | Žaidėjų skaičius – Įprasta yra paskutinių … dienų vidurys [3–60]. Programai reikia trijų savo pačios dienų, kol ji gali pasakyti, kas žaidimui įprasta. (3.5.2) |
| `players_sure` | 3 | Žaidėjų skaičius – Skaičiuojama tik tada, jei taip yra ir po … valandų [0–72]. Ketvirtą ryto kiekvienas žaidimas tylus. 0 = galioja jau pirmas žvilgsnis. (3.5.2) |
| `players_played` | išjungta | Žaidėjų skaičius – Tik žaidimai, kuriuos žaidžiau (3.5.2) |
| `players_apps` / `players_tools` / `players_demos` | išjungta / išjungta / išjungta | Žaidėjų skaičius – Ir programos / Ir įrankiai / Ir demonstracinės versijos (4.0.6) |
| `players_family` | įjungta | Žaidėjų skaičius – Skaičiuoti iš Steam šeimos pasiskolintus žaidimus (3.5.2) |
| `players_skip` | `[]` | Žaidėjų skaičius – Praleisti šiuos žaidimus. AppID, atskirti kableliais. Jie neįskaičiuojami nei į sąrašą, nei į sumas. (3.5.2) |
| `players_batch` | 200 | Žaidėjų skaičius – Žaidimų per žvilgsnį [20–2000]. Savaiminis žvilgsnis paklausia apie tiek žaidimų, kiti seka po 15 minučių. Mygtukas paklausia apie visus. (3.5.2) |
| `players_pause` | 1.5 | Žaidėjų skaičius – Pauzė tarp dviejų klausimų, sekundėmis [0.5–30] (3.5.2) |
| `players_keep` | 60 | Žaidėjų skaičius – Kiekvienos dienos skaičius laikyti … dienų [7–365] (3.5.2) |
| `players_desktop` | įjungta | Žaidėjų skaičius – Pranešimas šiame kompiuteryje (3.5.2) |
| `players_phone` | įjungta | Žaidėjų skaičius – Pranešimas telefone (3.5.2) |
| `cl_on` | įjungta | Išsaugojimai Steam Cloud – Nuolat atnaujinti sąrašą. Reikia nemokamų paketų žiniatinklio prisijungimo ir kaskart vienos užklausos į Steam. (3.5.3) |
| `cl_days` | 3 | Išsaugojimai Steam Cloud – Žiūrėti kas … dienų [1–90] (3.5.3) |
| `cl_copy` | išjungta | Išsaugojimai Steam Cloud – Naujus ir pasikeitusius failus kopijuoti savaime. Pirmą kartą tai gali užtrukti: kiekvienas žaidimas kainuoja vieną užklausą, kiekvienas failas vieną atsisiuntimą. (3.5.3) |
| `cl_dir` | `""` | Išsaugojimai Steam Cloud – Kopijų aplankas. Tuščia = „Steam-Cloud“ jūsų dokumentuose. Kiekvienas žaidimas gauna savo aplanką. (3.5.3) |
| `cl_scope` | `all` | Išsaugojimai Steam Cloud – Kurie žaidimai: `all` = Visi, turintys failų debesyje / `only` = Tik esantys sąraše / `except` = Visi, išskyrus esančius sąraše / `absent` = Tik šiame kompiuteryje neįdiegti žaidimai (3.5.3) |
| `cl_games` | `[]` | Išsaugojimai Steam Cloud – Žaidimų sąrašas (AppID). Skaičiai su kableliais, pavyzdžiui, 620, 440. AppID yra parduotuvės puslapio adrese. (3.5.3) |
| `cl_hidden` | išjungta | Išsaugojimai Steam Cloud – Kopijuoti ir paslėptų žaidimų failus. Tada jų pavadinimas būtų ant aplanko, visiems matomas. (3.5.3) |
| `cl_keep` | 3 | Išsaugojimai Steam Cloud – Kiek senesnių kiekvieno failo versijų laikyti [0–50]. Jos guli žaidimo aplanke „_old“. 0 = nauja versija pakeičia senąją. (3.5.3) |
| `cl_recheck` | 14 | Išsaugojimai Steam Cloud – Kiekvieną žaidimą vėl peržiūrėti po … dienų [1–365]. Steam sąrašas rodo tik skaičių ir suapvalintą dydį. Taip randamas failas, kuris pasikeitė nepadidėdamas. (3.5.3) |
| `cl_file_mb` | 500 | Išsaugojimai Steam Cloud – Praleisti failus, didesnius nei … MB [1–10000] (3.5.3) |
| `cl_free_mb` | 1000 | Išsaugojimai Steam Cloud – Diske palikti laisvą bent … MB (0 = netikrinti) [0–1000000] (3.5.3) |
| `cl_pause` | 1 | Išsaugojimai Steam Cloud – Pauzė tarp dviejų klausimų, sekundėmis [0.5–30] (3.5.3) |
| `cl_order` | `size` | Išsaugojimai Steam Cloud – Sąrašo tvarka: `size` = Pirmiausia didžiausi / `name` = Pagal pavadinimą / `files` = Pirmiausia daugiausia failų / `copied` = Pirmiausia vėliausiai nukopijuoti (3.5.3) |
| `cl_tell` | `trouble` | Išsaugojimai Steam Cloud – Pranešimai apie nukopijuotus failus: `trouble` = Tik kai kas nors nepavyko / `all` = Kai tik kas nors nukopijuota / `none` = Niekada (3.5.3) |
| `cl_desktop` | įjungta | Išsaugojimai Steam Cloud – Pranešimas šiame kompiuteryje (3.5.3) |
| `cl_phone` | įjungta | Išsaugojimai Steam Cloud – Pranešimas telefone (3.5.3) |
| `jot_tell` | `none` | Žaidimų pastabos – Priminti man: `none` = Niekada / `start` = Kai žaidimas prasideda / `stop` = Kai žaidimas baigiasi / `both` = Abu. Prasidėjus žaidimui parodoma jo pastaba, o pabaigoje klausiama, kur sustojote. Žaidimai, kuriuos idlina ši programa, nesiskaito. (3.5.5) |
| `jot_scale` | `stars` | Žaidimų pastabos – Vertinti: `stars` = penkiomis žvaigždutėmis, ir pusėmis / `ten` = nuo 1 iki 10 / `hundred` = nuo 1 iki 100 (3.5.5) |
| `jot_order` | `changed` | Žaidimų pastabos – Sąrašo tvarka: `changed` = Pirmiausia pakeista neseniausiai / `name` = Pagal pavadinimą / `rating` = Pirmiausia geriausi įvertinimai / `hours` = Pirmiausia daugiausia žaisti (3.5.5) |
| `jot_pinned` | išjungta | Žaidimų pastabos – Priminti tik apie prisegtus žaidimus (3.5.5) |
| `jot_known` | išjungta | Žaidimų pastabos – Pabaigoje klausti tik tada, kai žaidimas jau turi pastabą (3.5.5) |
| `jot_after` | 10 | Žaidimų pastabos – Klausti tik po tiek žaidimo minučių [0–600] (3.5.5) |
| `jot_again` | 60 | Žaidimų pastabos – Tą pačią pastabą vėl rodyti ne anksčiau kaip po … minučių [0–1440] (3.5.5) |
| `jot_show` | 300 | Žaidimų pastabos – Pastabos ženklų pranešime [20–1000] (3.5.5) |
| `jot_never` | `[]` | Žaidimų pastabos – Niekada nepriminti apie šiuos žaidimus (AppID, atskirti kableliais) (3.5.5) |
| `jot_desktop` | įjungta | Žaidimų pastabos – Pranešimas šiame kompiuteryje (3.5.5) |
| `jot_phone` | išjungta | Žaidimų pastabos – Pranešimas telefone. Pranešime nurodomas žaidimas ir tai, kad yra pastaba. Ko parašėte, jame nėra. (3.5.5) |
| `shops_on` | išjungta | Kitų parduotuvių žaidimai – Skaityti sąrašus savaime. Reikia tik pranešimams. Be to failai skaitomi atidarius puslapį. (3.5.6) |
| `shops_hours` | 24 | Kitų parduotuvių žaidimai – Žiūrėti kas … valandų [1–336] (3.5.6) |
| `shops_tell` | `none` | Kitų parduotuvių žaidimai – Siųsti pranešimą: `none` = Niekada / `double` = Kai žaidimą turiu du kartus / `wish` = Kai norimą žaidimą jau turiu kitur / `both` = Abu (3.5.6) |
| `shops_order` | `name` | Kitų parduotuvių žaidimai – Sąrašo tvarka: `name` = Pagal pavadinimą / `shop` = Pagal parduotuvę / `hours` = Pirmiausia daugiausia žaisti (3.5.6) |
| `shops_epic` | įjungta | Kitų parduotuvių žaidimai – Epic Games Launcher. Žino įdiegtus žaidimus ir paprastai visą likusią jūsų Epic biblioteką. (3.5.6) |
| `shops_galaxy` | įjungta | Kitų parduotuvių žaidimai – GOG Galaxy (3.5.6) |
| `shops_linked` | įjungta | Kitų parduotuvių žaidimai – Ir tai, kas susieta su GOG Galaxy. Jei su Galaxy susiejote Epic, Xbox, Ubisoft ar kitus, rodomi ir jų žaidimai. Steam praleidžiama. (3.5.6) |
| `shops_heroic` | įjungta | Kitų parduotuvių žaidimai – Heroic Games Launcher. Žino Epic, GOG ir Amazon, taip pat Linux ir Mac sistemose. (3.5.6) |
| `shops_amazon` | įjungta | Kitų parduotuvių žaidimai – Amazon Games (3.5.6) |
| `shops_loose` | įjungta | Kitų parduotuvių žaidimai – Lyginant nepaisyti leidimo. „Ultimate Edition“ ar „GOTY“ po pavadinimo nesiskaito. Tokie atitikimai pažymimi „tikriausiai“. Perdirbimai (remaster) lieka atskiri žaidimai. (3.5.6) |
| `shops_family` | išjungta | Kitų parduotuvių žaidimai – Skaičiuoti iš Steam šeimos pasiskolintus žaidimus (3.5.6) |
| `shops_wishes` | įjungta | Kitų parduotuvių žaidimai – Lyginti su mano Steam norų sąrašu. Naudoja norų sąrašą, kokį ši programa perskaitė paskutinį kartą, todėl Steam dėl to neklausiama. (3.5.6) |
| `shops_apart` | `[]` | Kitų parduotuvių žaidimai – Niekada nelyginti šių žaidimų. Pavadinimai, atskirti kableliais, – žaidimams, kurių vardas sutampa tik atsitiktinai. Tą patį padaro dešinysis spustelėjimas sąraše. (3.5.6) |
| `shops_desktop` | įjungta | Kitų parduotuvių žaidimai – Pranešimas šiame kompiuteryje (3.5.6) |
| `shops_phone` | įjungta | Kitų parduotuvių žaidimai – Pranešimas telefone (3.5.6) |
| `comp_on` | įjungta | Programos jūsų žaidimams – Programas paleisti ir uždaryti savaime. Išjungta: niekas nebepasileidžia. Kas dabar atidaryta, po žaidimo vis tiek bus uždaryta. (3.5.8) |
| `comp_linger` | 15 | Programos jūsų žaidimams – Palaukti po žaidimo (sekundėmis) [0–600]. Žaidimas, kuris per šį laiką nulūžta ar pasileidžia iš naujo, programų neuždaro. (3.5.8) |
| `comp_grace` | 10 | Programos jūsų žaidimams – Laikas užsidaryti (sekundėmis) [1–120]. Po to laikoma, kad neužsidarė. Jėga tik ten, kur tai programai pasirinkote. (3.5.8) |
| `comp_keep` | 100 | Programos jūsų žaidimams – Įrašų istorijoje (0 = jokių) [0–1000] (3.5.8) |
| `comp_tell` | `trouble` | Programos jūsų žaidimams – Siųsti pranešimą: `none` = Niekada / `trouble` = Tik kai kas nors nepavyksta / `all` = Kiekviena pradžia ir pabaiga (3.5.8) |
| `comp_never` | `[]` | Programos jūsų žaidimams – Žaidimai, kurie niekada nepaleidžia programų (AppID, atskirti kableliais) (3.5.8) |
| `comp_desktop` | įjungta | Programos jūsų žaidimams – Pranešimas šiame kompiuteryje (3.5.8) |
| `comp_phone` | išjungta | Programos jūsų žaidimams – Pranešimas telefone (3.5.8) |
| `mods_on` | įjungta | Workshop modifikacijos – Stebėti mano modifikacijas. Vienas klausimas Steam 100 modifikacijų, be rakto ir be prisijungimo. (3.5.9) |
| `mods_hours` | 12 | Workshop modifikacijos – Žiūrėti kas … valandų [1–336] (3.5.9) |
| `mods_fresh` | 14 | Workshop modifikacijos – Neseniai atnaujinta laikoma … dienų [1–365] (3.5.9) |
| `mods_sure` | 6 | Workshop modifikacijos – Apie dingusią modifikaciją pranešti tik po … valandų [0–72]. Iki tol tą patį turi parodyti antras žvilgsnis. Kai kurie autoriai modifikaciją paslepia tik akimirkai, kol prie jos dirba. (3.5.9) |
| `mods_skip` | `[]` | Workshop modifikacijos – Praleisti šių žaidimų modifikacijas. Skaičiai su kableliais, pavyzdžiui, 620, 440. AppID yra parduotuvės puslapio adrese. (3.5.9) |
| `mods_copy` | išjungta | Workshop modifikacijos – Savaime kopijuoti naujas ir pakeistas modifikacijas. Reikia dar tiek pat vietos, kiek užima pačios modifikacijos. Kiek tai yra, rodo sąrašas. (3.5.9) |
| `mods_dir` | `` | Workshop modifikacijos – Kopijų aplankas. Tuščia = „Steam-Workshop“ jūsų dokumentuose. Jame aplankas kiekvienam žaidimui, o tame – kiekvienai modifikacijai. (3.5.9) |
| `mods_scope` | `all` | Workshop modifikacijos – Kurių žaidimų modifikacijas kopijuoti: `all` = Visi žaidimai su modifikacijomis / `only` = Tik esantys sąraše / `except` = Visi, išskyrus esančius sąraše (3.5.9) |
| `mods_games` | `[]` | Workshop modifikacijos – Žaidimų sąrašas (AppID). Skaičiai su kableliais, pavyzdžiui, 620, 440. AppID yra parduotuvės puslapio adrese. (3.5.9) |
| `mods_gone_only` | išjungta | Workshop modifikacijos – Kopijuoti tik dingusias modifikacijas. Sutaupo daug vietos, bet Steam gali būti greitesnė ir ištrinti failus, kol programa to nepastebėjo. (3.5.9) |
| `mods_hidden` | išjungta | Workshop modifikacijos – Kopijuoti ir paslėptų žaidimų modifikacijas. Tada jų pavadinimas būtų ant aplanko, visiems matomas. (3.5.9) |
| `mods_keep` | 1 | Workshop modifikacijos – Kiek senesnių kiekvienos modifikacijos versijų laikyti [0–20]. Jos yra žaidimo aplanke „_old“: kelias atgal, kai naujinimas sugadina jūsų išsaugojimą. 0 = nauja versija pakeičia senąją. (3.5.9) |
| `mods_item_mb` | 5000 | Workshop modifikacijos – Praleisti modifikacijas, didesnes kaip … MB [1–200000] (3.5.9) |
| `mods_free_mb` | 5000 | Workshop modifikacijos – Diske palikti laisvą bent … MB (0 = netikrinti) [0–1000000] (3.5.9) |
| `mods_order` | `state` | Workshop modifikacijos – Sąrašo tvarka: `state` = Pirmiausia tai, kam reikia dėmesio / `changed` = Pirmiausia pakeista neseniausiai / `name` = Pagal pavadinimą / `game` = Pagal žaidimą / `size` = Pirmiausia didžiausi (3.5.9) |
| `mods_tell` | `none` | Workshop modifikacijos – Pranešimai apie modifikacijas: `none` = Niekada / `gone` = Tik kai kuri dingo / `update` = Tik apie naujinimus / `both` = Apie abu (3.5.9) |
| `mods_desktop` | įjungta | Workshop modifikacijos – Pranešimas šiame kompiuteryje (3.5.9) |
| `mods_phone` | įjungta | Workshop modifikacijos – Pranešimas telefone (3.5.9) |
| `dl_on` | įjungta | Steam atsisiuntimai – Stebėti Steam atsisiuntimus. Skaito tai, ką Steam šiame kompiuteryje ir taip užrašo, ir veda baigtų dalykų sąrašą. Dėl to Steam internete nieko neklausiama. (3.4.6) |
| `dl_yield` | išjungta | Steam atsisiuntimai – Idlinimas užleidžia vietą atsisiuntimams. Tik kai Steam sulaiko atsisiuntimą, nes kažkas idlina. Žaidimo laikas, pasiekimai ir kolekcinės kortelės pristabdomi, kol viskas atsiųsta, tada tęsiasi patys. Jei programoje Steam leidžiate siųstis žaidžiant, to nereikia. (3.4.6) |
| `dl_power` | `wait` | Steam atsisiuntimai – Atsisiuntimai ir kompiuterio miegas: `off` = Neturi nieko bendra / `wait` = Kompiuteris nemiega, kol viskas atsiųsta (rekomenduojama) / `alone` = … o vien atsisiuntimai po to gali jį išjungti. Kas vyksta pabaigoje, nustatote skiltyje „Kompiuterio miegas“; kol ten nieko nepasirinkta, kompiuteris tik lieka budėti. Atsisiuntimai, kuriuos pristabdėte arba kuriuos Steam suplanavo vėlesniam laikui, nesiskaito. (3.4.6) |
| `dl_tell` | `none` | Steam atsisiuntimai – Pranešti, kai kas nors baigta: `none` = Niekada / `each` = Apie kiekvieną žaidimą / `all` = Vieną kartą, kai viskas atsiųsta (3.4.6) |
| `dl_held` | išjungta | Steam atsisiuntimai – Pranešti, kai Steam sulaiko atsisiuntimą (3.4.6) |
| `dl_unit` | `bytes` | Steam atsisiuntimai – Greitį rodyti: `bytes` = MB/s / `bits` = Mbit/s (3.4.6) |
| `dl_held_after` | 10 | Steam atsisiuntimai – Veikti, kai sulaikyta … minučių [1–1440] (3.4.6) |
| `dl_yield_max` | 120 | Steam atsisiuntimai – Užleisti vietą ne ilgiau kaip … minučių [5–1440]. Po to idlinimas tęsiamas, o vietą vėl užleidžia tik kitam atsisiuntimui. Jei užleidus vietą niekas nesiunčiama, jis tęsiamas po 15 minučių. (3.4.6) |
| `dl_yield_from` | 0 | Steam atsisiuntimai – Užleisti vietą tik nuo … valandos [0–23] (3.4.6) |
| `dl_yield_to` | 0 | Steam atsisiuntimai – … iki … valandos [0–23]. Ta pati valanda du kartus reiškia visą dieną. (3.4.6) |
| `dl_every` | 15 | Steam atsisiuntimai – Kol kas nors dar atvira: žiūrėti kas … sekundžių [5–600] (3.4.6) |
| `dl_calm` | 60 | Steam atsisiuntimai – Kitu atveju: žiūrėti kas … sekundžių [10–3600] (3.4.6) |
| `dl_min_mb` | 0 | Steam atsisiuntimai – Pranešti tik nuo … MB [0–1000000] (3.4.6) |
| `dl_tools` | išjungta | Steam atsisiuntimai – Skaičiuoti pačios Steam įrankius (Proton, bendruosius paketus) (3.4.6) |
| `dl_never` | `[]` | Steam atsisiuntimai – Nepaisyti šių žaidimų. AppID, atskirti kableliais. Jie nerodomi, apie juos nepranešama, ir idlinimas jiems vietos neužleidžia. (3.4.6) |
| `dl_keep` | 365 | Steam atsisiuntimai – Sąrašą laikyti … dienų (0 = visam laikui) [0–3650] (3.4.6) |
| `dl_desktop` | įjungta | Steam atsisiuntimai – Pranešimas šiame kompiuteryje (3.4.6) |
| `dl_phone` | įjungta | Steam atsisiuntimai – Pranešimas telefone (3.4.6) |
| `savegame_ludusavi`, `savegame_ludusavi_scope`, `_save` / `_config` / `_untagged` / `_other_os` / `_proton` / `_registry` / `_cloud`, `_max_files` / `_max_mb`, `_extra_roots`, `_url` | true, library, true/true/true/false/true/true/true, 20000/4096, [], "" | išsaugojimai (Ludusavi, 1.3.9) |
| `savegame_nonsteam` | true | Ieškoti ir jų išsaugojimų (rekomenduojama) (2.5.5) |
| `savegame_nonsteam_shortcuts` | true | Žaidimai, kuriuos patys pridėjote prie Steam (2.5.5) |
| `savegame_nonsteam_hidden` | true | Ir paslėptus programoje Steam (2.5.5) |
| `savegame_nonsteam_unknown` | true | Rodyti juos net tada, kai išsaugojimų vieta nežinoma (2.5.5) |
| `savegame_nonsteam_match` | aplankas | Duomenų bazėje ieškoti (2.5.5) |
| `savegame_nonsteam_steam_places` | false | Tikrinti ir vietas, skirtas tik Steam versijai (2.5.5) |
| `savegame_nonsteam_folders` | [] | Aplankai su kitais žaidimais (atskirti ;) (2.5.5) |
| `savegame_own_games` | [] | Savi žaidimai (2.5.5) |
| `savegame_registry_machine` | true | Ir visų kompiuterio naudotojų raktai (jiems atkurti reikia administratoriaus teisių) (2.5.5) |
| `savegame_registry_mode` | merge | Atkuriant (2.5.5) |
| `savegame_registry_max_kb` | 10240 | Saugiklis – daugiausia KB vienam žaidimui (2.5.5) |
| `save_editor_backup` / `_backup_keep` / `_full_backup`, `_confirm`, `_keep_types`, `_check_changed`, `_decompress`, `_hex_fallback`, `_max_mb`, `_sqlite_rows`, `_case` / `_regex` / `_keys` / `_values` / `_whole`, `_hex_width`, `_endian`, `_json_indent`, `_encoding`, `_registry`, `_list_all`, `_format_map` | true / 20 / false, true, true, true, true, true, 64, 5000, false/false/true/true/false, 16, little, auto, auto, true, false, "" | išsaugojimų rengyklė (1.4.1) |
| `savetab_show`, `_autoscan`, `_extra`, `_backups`, `_sort`, `_double` | all, true, true, true, name, edit | 💾 Išsaugojimai (1.4.7) |
| `cheats_prefer`, `_only_library`, `_confirm`, `_verify`, `_clamp`, `_check_running`, `_group_digits`, `_mod_updates`, `_own_file` | true, false, true, true, true, true, true, true, "" | Išsaugojimai paprasta kalba, kodų meniu ir modifikacijos (1.5.7) |
| `collections_rules` / `collections_prefix` | `tag`, `playtime` / `SIA · ` | kolekcijų tvarkymas |
| `collections_auto_rules` | [] | savos automatinės kolekcijų taisyklės (1.5.3) |
| `collections_min_size` | 2 | mažiausia įtaisytųjų taisyklių kolekcija (1.5.3) |
| `store_search_facts_limit` | 200 | kiek žaidimų įkeliama vienu „Įkelti perėjimo laikus ir ProtonDB“ spustelėjimu parduotuvės paieškoje (1.9.0) |
| `proton_cache_days` | 30 | po kiek dienų ProtonDB apie žaidimą klausiama iš naujo (1.9.0) |
| `proton_pause_ms` | 300 | pauzė tarp dviejų ProtonDB užklausų milisekundėmis (1.9.0) |
| `bundles_auto` | įjungta | Automatiškai atnaujinti, kai sąrašas per senas (2.1.1) |
| `bundles_cache_hours` | 24 | Per senas po (valandų) (2.1.1) |
| `bundles_full_days` | 14 | Visus numerius peržiūrėti iš naujo po (dienų) (2.1.1) |
| `bundles_pause_ms` | 500 | Pauzė tarp užklausų (ms) (2.1.1) |
| `bundles_limit` | 5000 | Daugiausia rodoma eilučių (0 = visos, rekomenduojama 5000) (2.1.1) |
| `bundles_double` | parduotuvė | Dukart spustelėjus (2.1.1) |
| `cart_max_items` | 50 | Daugiausia vienu spustelėjimu (2.1.1) |
| `cart_batch` | 10 | Siunčiama kartu (2.1.1) |
| `cart_pause_ms` | 1000 | Pauzė tarp dviejų siuntų (ms) (2.1.1) |
| `cart_confirm` | įjungta | Pirmiausia parodyti sąrašą su šiandienos kainomis (2.1.1) |
| `cart_warn_total` | 50 | Dar kartą paklausti, kai daugiau nei (€, 0 = niekada) (2.1.1) |
| `cart_unmark` | įjungta | Po to nuimti žymes (2.1.1) |
| `cart_open` | browser | Po to (2.1.1) |
| `pkgs_on` | išjungta | Laikyti podėlyje visą paketų katalogą (2.1.9) |
| `pkgs_scope` | paslėpti | Kiek (2.1.9) |
| `pkgs_stream` | įjungta | Atnaujinti pakeistus paketus pagal Steam pakeitimų sąrašą (2.1.9) |
| `pkgs_minutes` | 5 | Žiūrėti pakeitimų sąrašą kas (minučių) (2.1.9) |
| `pkgs_full_days` | 30 | Viską pereiti iš naujo po (dienų) (2.1.9) |
| `pkgs_recent` | 100000 | Naujausi paketų numeriai trumpajame perėjime (2.1.9) |
| `pkgs_pause_ms` | 500 | Pauzė tarp užklausų (ms) (2.1.9) |
| `pkgs_single` | išjungta | Paketų paieškoje rodyti ir paketus su vienu žaidimu (2.1.9) |
| `mkt_on` | išjungta | Laikyti podėlyje visą Steam turgų (2.3.8) |
| `mkt_scope` | visi | Ką įkelti (2.3.8) |
| `mkt_auto` | įjungta | Atnaujinti savaime (2.3.8) |
| `mkt_days` | 7 | Atnaujinti kas (dienų) (2.3.8) |
| `mkt_pause` | 5 | Pauzė tarp dviejų klausimų (sekundėmis) (2.3.8) |
| `mkt_rest_minutes` | 5 | Pertrauka po „per daug užklausų“ (minučių, kaskart dvigubai ilgiau) (2.3.8) |
| `mkt_only` | "" | Tik šie žaidimai (AppID) (2.3.8) |
| `mkt_skip` | "" | Praleisti šiuos žaidimus (AppID) (2.3.8) |
| `mkt_points` | 60 | Kiek ankstesnių kainų laikyti kiekvienam daiktui (2.3.8) |
| `mkt_results` | 1000 | Kiek daugiausia rezultatų rodo paieška (2.3.8) |
| `mkt_convert` | įjungta | Kainas perskaičiuoti į mano valiutą (2.3.8) |
| `mh_on` | išjungta | Įkelti kiekvieno daikto kainų istoriją (2.4.4) |
| `mh_scope` | visi | Ką įkelti (2.4.4) |
| `mh_own_first` | įjungta | Mano daiktai prieš visa kita (2.4.4) |
| `mh_order` | pasiūlymai | Kas pirmiausia (2.4.4) |
| `mh_days` | 0 | Istorijos Steam vėl klausti (2.4.4) |
| `mh_keep_days` | 0 | Kiek istorijos laikyti (2.4.4) |
| `mh_min_offers` | 0 | Tik daiktai, turintys bent tiek pasiūlymų (2.4.4) |
| `mh_min_price` | 0.0 | Tik daiktai nuo šios kainos (JAV doleriais) (2.4.4) |
| `mh_only` | "" | Tik šie žaidimai (AppID) (2.4.4) |
| `mh_skip` | "" | Praleisti šiuos žaidimus (AppID) (2.4.4) |
| `mh_pause` | 8 | Pauzė tarp dviejų klausimų (sekundėmis) (2.4.4) |
| `mh_adapt` | įjungta | Po „per daug užklausų“ savaime sulėtėti (2.4.4) |
| `mh_rest_minutes` | 5 | Pertrauka po „per daug užklausų“ (minučių, kaskart dvigubai ilgiau) (2.4.4) |
| `mh_cap_gb` | 10 | Šis failas gali užaugti ne daugiau kaip iki (GB) (2.4.4) |
| `mh_min_free_gb` | 5 | Diske visada palikti laisvą tiek (GB) (2.4.4) |
| `swap_need` | trūksta | Mainytis kortelėmis – Gausite (2.6.5) |
| `swap_fair` | trūksta | Mainytis kortelėmis – Kitas asmuo gauna (2.6.5) |
| `swap_keep` | 1 | Mainytis kortelėmis – Kiek kiekvienos kortelės pasiliekate (2.6.5) |
| `swap_max` | 20 | Mainytis kortelėmis – Daugiausia mainų viename pasiūlyme (0 = visi) (2.6.5) |
| `swap_foil` | įjungta | Mainytis kortelėmis – Mainyti ir blizgančias korteles (blizganti tik už blizgančią) (2.6.5) |
| `swap_skip_full` | įjungta | Mainytis kortelėmis – Praleisti ženkliukus, kurie jau aukščiausio lygio (2.6.5) |
| `swap_keep_theirs` | 1 | Mainytis kortelėmis – Kiek kiekvienos kortelės pasilieka kitas asmuo (2.6.5) |
| `swap_max_loss` | 0.0 | Mainytis kortelėmis – Jūsų kortelė gali būti verta daugiausia tiek daugiau (0 = kiek nori) (2.6.5) |
| `swap_skip_games` | – | Mainytis kortelėmis – Praleisti šiuos žaidimus (AppID) (2.6.5) |
| `swap_remember_days` | 3 | Mainytis kortelėmis – Atidaryto pasiūlymo korteles atidėti tiek dienų (0 = ne) (2.6.5) |
| `swap_most` | 50 | Mainytis kortelėmis – Daugiausia žmonių vienoje paieškoje (0 = visi) (2.6.5) |
| `swap_pause` | 8 | Mainytis kortelėmis – Pauzė tarp dviejų klausimų (sekundėmis) (2.6.5) |
| `swap_login` | išjungta | Mainytis kortelėmis – Skaityti su savo prisijungimu (rodo ir tik draugams atvirus inventorius) (2.6.5) |
| `swap_fill` | įjungta | Mainytis kortelėmis – Korteles įrašyti į mainų puslapio nuorodą (2.6.5) |
| `swap_only` | išjungta | Mainytis kortelėmis – Rodyti tik žmones su tinkamais mainais (2.6.5) |
| `swap_hours` | 12 | Mainytis kortelėmis – Draugų kortelės laikomos naujausiomis tiek valandų (2.6.5) |
| `swap_people` | [] | Mainytis kortelėmis – Pridėti asmenį (2.6.5) |
| `swap_hidden` | [] | Mainytis kortelėmis – Šio asmens niekada neklausti (2.6.5) |
| `buy_goal` | `set` | Pirkti trūkstamas korteles – Tikslas: `set` = kiekvieną rinkinį užbaigti kartą / `level` = iki pasirinkto ženkliuko lygio (4.0.1) |
| `buy_level` | 5 | Pirkti trūkstamas korteles – Korteles rinkti iki šio ženkliuko lygio [1–5] (3.2.7) |
| `buy_foil` | išjungta | Pirkti trūkstamas korteles – Ir blizgantys ženkliukai (brangu) (3.2.7) |
| `buy_min_have` | 1 | Pirkti trūkstamas korteles – Tik rinkiniai, kurių skirtingų kortelių turite bent (0 = ir nepradėti rinkiniai) [0–20] (3.2.7) |
| `buy_min_share` | 0 | Pirkti trūkstamas korteles – Tik rinkiniai, surinkti bent tiek procentų [0–100] (3.2.7) |
| `buy_min_hours` | 0 | Pirkti trūkstamas korteles – Tik žaidimai, turintys bent tiek valandų [0–100000] (3.2.7) |
| `buy_max_sets` | 10 | Pirkti trūkstamas korteles – Tiek rinkinių vienu kartu (0 = visi) [0–500] (3.2.7) |
| `buy_order` | `fewest` | Pirkti trūkstamas korteles – Kurie rinkiniai eina pirmi: `fewest` = mažiausiai trūkstamų kortelių / `cheap` = pigiausi / `played` = pirmiausia daugiausia žaisti / `name` = pagal pavadinimą (3.2.7) |
| `buy_max_card` | 0 | Pirkti trūkstamas korteles – Praleisti rinkinius su brangesne kortele nei (0 = be ribos) [0–1000] (3.2.7) |
| `buy_max_set` | 0 | Pirkti trūkstamas korteles – Praleisti rinkinius, kurie iš viso kainuoja daugiau nei (0 = be ribos) [0–10000] (3.2.7) |
| `buy_budget` | 0 | Pirkti trūkstamas korteles – Vienu kartu neviršyti šios sumos (0 = be ribos) [0–100000] (3.2.7) |
| `buy_skip_drops` | išjungta | Pirkti trūkstamas korteles – Praleisti žaidimus, iš kurių kortelės dar krenta nemokamai (3.2.7) |
| `buy_skip_games` | – | Pirkti trūkstamas korteles – Praleisti šiuos žaidimus (AppID) (3.2.7) |
| `buy_again_days` | 1 | Pirkti trūkstamas korteles – Atidaryto Steam rinkinio vėl nesiūlyti tiek dienų [0–60] (3.2.7) |
| `buy_per_page` | 15 | Pirkti trūkstamas korteles – Skirtingų kortelių viename Steam puslapyje [1–100] (3.2.7) |
| `buy_open` | įjungta | Pirkti trūkstamas korteles – Atidarius puslapį skaityti tai, kas per sena (3.2.7) |
| `buy_pause` | 3 | Pirkti trūkstamas korteles – Pauzė tarp dviejų klausimų (sekundėmis) [1–60] (3.2.7) |
| `buy_hours` | 6 | Pirkti trūkstamas korteles – Kortelės ir kainos laikomos naujomis tiek valandų [1–720] (3.2.7) |
| `buy_all` | įjungta | Pirkti trūkstamas korteles – Visų tinkamų rinkinių kainas skaityti fone, po truputį (3.9.8) |
| `buy_all_pause` | 8 | Pirkti trūkstamas korteles – Pauzė tarp dviejų klausimų fone (sekundėmis) [3–120] (3.9.8) |
| `buy_all_days` | 7 | Pirkti trūkstamas korteles – Kainas fone skaityti iš naujo po tiek dienų [1–90] (3.9.8) |
| `fc_by` | `total` | Palyginti su draugais – Vietos skaičiuojamos pagal: `total` = visas valandas / `recent` = paskutines dvi savaites (3.1.2) |
| `fc_view` | `friends` | Palyginti su draugais – Pirmiausia rodyti: `friends` = Draugai / `together` = Vienas draugas / `games` = Žaidimas po žaidimo (3.1.2) |
| `fc_open` | įjungta | Palyginti su draugais – Atidarius puslapį skaityti tai, kas per sena (3.1.2) |
| `fc_free` | įjungta | Palyginti su draugais – Skaičiuoti nemokamus žaidimus, kurie buvo žaisti (3.1.2) |
| `fc_private` | įjungta | Palyginti su draugais – Rodyti ir draugus be matomų valandų (3.1.2) |
| `fc_played` | išjungta | Palyginti su draugais – Tik žaidimai, kuriuos žaidėte abu (3.1.2) |
| `fc_min_hours` | 0 | Palyginti su draugais – Žaidimai: tik nuo tiek valandų (0 = visi) [0–10000] (3.1.2) |
| `fc_skip_games` | – | Palyginti su draugais – Praleisti šiuos žaidimus (AppID) (3.1.2) |
| `fc_most` | 0 | Palyginti su draugais – Ne daugiau kaip tiek draugų vienu kartu (0 = visi) [0–2000] (3.1.2) |
| `fc_pause` | 1 | Palyginti su draugais – Pauzė tarp dviejų klausimų (sekundėmis) [0–60] (3.1.2) |
| `fc_hours` | 24 | Palyginti su draugais – Draugų valandos laikomos naujomis tiek valandų [1–720] (3.1.2) |
| `fc_hidden` | [] | Palyginti su draugais – Šio asmens niekada neklausti (3.1.2) |
| `ng_kind` | `any` | Žaidimų vakaras – Ką moka: `any` = Visi kelių žaidėjų žaidimai / `online` = Internetu / `coop` = Kartu (bendradarbiaujant) / `versus` = Vienas prieš kitą / `couch` = Ant vienos sofos / `lan` = Vietiniame tinkle (3.6.7) |
| `ng_show` | `any` | Žaidimų vakaras – Kas jį turi: `any` = Viskas, kas įmanoma / `all` = Turi visi / `share` = Užtenka vienos kopijos / `buy` = Kažkas neturi (3.6.7) |
| `ng_sort` | `played` | Žaidimų vakaras – Tvarka: `played` = Daugiausia valandų kartu / `fresh` = Pirmiausia beveik nežaisti / `liked` = Pirmiausia geriausios apžvalgos / `name` = Pagal pavadinimą / `price` = Pirmiausia pigiausi (3.6.7) |
| `ng_played` | `any` | Žaidimų vakaras – Žaista iki šiol: `any` = Nauji ir žinomi / `new` = Visiems naujas / `known` = Visi jį žino (3.6.7) |
| `ng_missing` | 1 | Žaidimų vakaras – Siūlyti pirkti, kai žaidimo neturi ne daugiau kaip tiek žmonių (0 = niekada) [0–10] (3.6.7) |
| `ng_price` | 0 | Žaidimų vakaras – Siūlyti pirkti iki šios kainos žmogui (0 = bet kokia kaina) [0–500] (3.6.7) |
| `ng_reviews` | 0 | Žaidimų vakaras – Apžvalgos: bent tiek procentų teigiamų (0 = bet kiek) [0–100] (3.6.7) |
| `ng_share` | įjungta | Žaidimų vakaras – Skaičiuoti žaidimus su Remote Play Together, kai užtenka vienos kopijos (3.6.7) |
| `ng_free` | įjungta | Žaidimų vakaras – Rodyti nemokamus žaidimus, kuriuos kas nors dar turi prisidėti (3.6.7) |
| `ng_most` | 2000 | Žaidimų vakaras – Parduotuvės klausti ne daugiau kaip apie tiek žaidimų [100–20000] (3.6.7) |
| `ng_open` | įjungta | Žaidimų vakaras – Skaityti, ko trūksta, iškart pasikeitus grupei (3.6.7) |
| `ng_names` | įjungta | Žaidimų vakaras – Nukopijuotame tekste pasakyti, kas žaidimo neturi (3.6.7) |
| `ng_skip` | – | Žaidimų vakaras – Praleisti šiuos žaidimus (AppID) (3.6.7) |
| `ng_hours` | 24 | Žaidimų vakaras – Tai, ką pasakė parduotuvė, galioja tiek valandų [1–168] (3.6.7) |
| `fa_by` | `unlocked` | Palyginti pasiekimus – Vietos skaičiuojamos pagal: `unlocked` = atrakintus pasiekimus / `perfect` = žaidimus su 100 % / `average` = vidutinį užbaigtumą (3.2.6) |
| `fa_view` | `friends` | Palyginti pasiekimus – Pirmiausia rodyti: `friends` = Draugai / `together` = Vienas draugas / `games` = Žaidimas po žaidimo (3.2.6) |
| `fa_show` | `all` | Palyginti pasiekimus – Apie vieną draugą rodyti: `all` = visus žaidimus / `theirs` = kur daugiau turi draugas / `mine` = kur daugiau turite jūs (3.2.6) |
| `fa_open` | įjungta | Palyginti pasiekimus – Atidarius puslapį skaityti tai, kas per sena (3.2.6) |
| `fa_secret` | išjungta | Palyginti pasiekimus – Rodyti paslėptų pasiekimų tekstą (3.2.6) |
| `fa_started` | išjungta | Palyginti pasiekimus – Tik žaidimai, kuriuos pradėjote abu (3.2.6) |
| `fa_min_total` | 0 | Palyginti pasiekimus – Žaidimai: tik nuo tiek pasiekimų (0 = visi) [0–5000] (3.2.6) |
| `fa_unplayed` | išjungta | Palyginti pasiekimus – Klausti ir apie žaidimus be žaidimo laiko (daugiau klausimų Steam) (3.2.6) |
| `fa_most` | 0 | Palyginti pasiekimus – Ne daugiau kaip tiek draugų vienu kartu (0 = visi) [0–2000] (3.2.6) |
| `fa_pause` | 1 | Palyginti pasiekimus – Pauzė tarp dviejų klausimų (sekundėmis) [0–60] (3.2.6) |
| `fa_single` | 50 | Palyginti pasiekimus – Jei Steam atsako tik po vieną žaidimą: klausti daugiausia apie tiek žaidimų vienam draugui (0 = nė vieno) [0–500] (3.2.6) |
| `fa_hours` | 72 | Palyginti pasiekimus – Draugų pasiekimai laikomi naujais tiek valandų [1–720] (3.2.6) |
| `boom_timer_seconds` | 120 | Susinaikinimo režimas – Saugos laikmatis (sekundėmis, bent 120) (2.6.6) |
| `boom_what` | `idle` | Susinaikinimo režimas – Susinaikinimo rūšis. „Iš tikrųjų“ reiškia: Steam paleidžia žaidimą taip, lyg būtumėte spustelėję „Žaisti“. Programos, įrankiai ir žaidimai, kuriems dar reikia naujinimo, lieka nuošalyje, kaip ir viskas, ką sulaiko apsaugos. Žaidimus, veikiančius per kitą paleidyklę, gali tekti uždaryti patiems. `idle` = Idlina visa biblioteka / `real` = Visi įdiegti žaidimai iš tikrųjų / `both` = Abu: įdiegti iš tikrųjų, likę idlina (3.0.2) |
| `boom_phone` | išjungta | Susinaikinimo režimas – Telefonai gali paleisti šį režimą. Išjungta (rekomenduojama): joks telefonas negali jo paleisti, net administratoriaus telefonas. Sustabdyti galima visada. Šį jungiklį galima pakeisti tik čia, kompiuteryje. (3.0.2) |
| `boom_real_pause` | 5.0 | Susinaikinimo režimas – Tikri žaidimai: pauzė tarp dviejų (sekundėmis) (3.0.2) |
| `boom_real_max` | 0 | Susinaikinimo režimas – Tikri žaidimai: daugiausia (0 = visi) (3.0.2) |
| `boom_real_grace` | 10 | Susinaikinimo režimas – Tikri žaidimai: laikas užsidaryti patiems (sekundėmis) (3.0.2) |
| `boom_kinds` | game, free, app, tool, extra, family | Susinaikinimo režimas – Kas paleidžiama (2.6.6) |
| `boom_excluded` | išjungta | Susinaikinimo režimas – Paleisti ir žaidimus iš išimčių sąrašo (2.6.6) |
| `boom_wave` | 10 | Susinaikinimo režimas – Žaidimų vienoje bangoje (2.6.6) |
| `boom_wave_pause` | 1.0 | Susinaikinimo režimas – Pauzė tarp dviejų bangų (sekundėmis) (2.6.6) |
| `boom_minutes` | 0 | Susinaikinimo režimas – Baigti po (minučių, 0 = kol sustabdysiu) (2.6.6) |
| `boom_min_free_mb` | 0 | Susinaikinimo režimas – Avarinis stabdys: baigti, kai mažiau nei (MB laisvos atminties, 0 = išjungta) (2.6.6) |
| `boom_low_priority` | įjungta | Susinaikinimo režimas – Procesorių pirmiausia palikti Windows ir žurnalui (2.6.6) |
| `boom_resume` | įjungta | Susinaikinimo režimas – Po to tęsti tai, kas veikė prieš tai (2.6.6) |
| `boom_backup` | įjungta | Susinaikinimo režimas – Prieš pradžią daryti nustatymų ir duomenų bazių atsargines kopijas (2.6.6) |
| `boom_beat_seconds` | 1.0 | Susinaikinimo režimas – Strigties žurnalas: būseną užrašyti kas (sekundžių) (2.6.6) |
| `boom_keep_logs` | 10 | Susinaikinimo režimas – Kiek strigčių žurnalų laikyti (2.6.6) |
| `mw_on` | įjungta | Kainų įspėjimas – Tikrinti stebimų sąrašo kainas (rekomenduojama) (2.6.1) |
| `mw_minutes` | 30 | Kainų įspėjimas – Tikrinti kas … minučių (2.6.1) |
| `mw_desktop` | įjungta | Kainų įspėjimas – Pranešimas šiame kompiuteryje (2.6.1) |
| `mw_phone` | įjungta | Kainų įspėjimas – Pranešimas telefone (2.6.1) |
| `mw_quiet` | išjungta | Kainų įspėjimas – Ramybės valandos: tuo metu jokio įspėjimo (2.6.1) |
| `mw_quiet_from` | 22 | Kainų įspėjimas – Tylu nuo (valandos) (2.6.1) |
| `mw_quiet_to` | 8 | Kainų įspėjimas – Tylu iki (valandos) (2.6.1) |
| `mw_quiet_do` | vėliau | Kainų įspėjimas – Tyliųjų valandų įspėjimai (2.6.1) |
| `mw_new_drop` | 10 | Kainų įspėjimas – Pranešti, kai krinta … % (0 = ne) (2.6.1) |
| `mw_new_rise` | 0 | Kainų įspėjimas – Pranešti, kai kyla … % (0 = ne) (2.6.1) |
| `mw_new_days` | 7 | Kainų įspėjimas – Pokytis skaičiuojamas per (2.6.1) |
| `mw_new_once` | išjungta | Kainų įspėjimas – Pranešti tik vieną kartą, paskui išjungti (2.6.1) |
| `mw_source` | mažiausia | Kainų įspėjimas – Kuri kaina skaičiuojama (2.6.1) |
| `mw_confirm` | 1 | Kainų įspėjimas – Skambėti tik po tiek patikrinimų iš eilės (2.6.1) |
| `mw_rearm` | 3 | Kainų įspėjimas – Vėl pasiruošti pranešti, kai kaina grįžta per … % (2.6.1) |
| `mw_more` | 10 | Kainų įspėjimas – Skambėti vėl, jei kaina pasikeičia dar … % (0 = ne) (2.6.1) |
| `mw_repeat_hours` | 0 | Kainų įspėjimas – Priminti kas … valandų, kol tai trunka (0 = ne) (2.6.1) |
| `mw_min_sold` | 0 | Kainų įspėjimas – Skambėti tik jei per 24 valandas parduota bent tiek (2.6.1) |
| `mw_pause` | 8 | Kainų įspėjimas – Pauzė tarp dviejų klausimų (sekundėmis) (2.6.1) |
| `mw_adapt` | įjungta | Kainų įspėjimas – Po „per daug užklausų“ savaime sulėtėti (2.6.1) |
| `mw_rest_minutes` | 5 | Kainų įspėjimas – Pertrauka po „per daug užklausų“ (minučių, kaskart dvigubai ilgiau) (2.6.1) |
| `mw_log_most` | 200 | Kainų įspėjimas – Kiek buvusių įspėjimų laikyti (2.6.1) |
| `cleanup_steam_leftovers` | įjungta | Steam likučiai |

## Valdymas telefonu
| Raktas | Numatytasis | Reikšmė |
|---|---|---|
| `remote_enabled` | išjungta | įjungti / išjungti |
| `remote_port` | 8765 | prievadas |
| `remote_address` (2.2.3) | – | Adresas QR kode; tuščia = pirmasis (namų tinklas) |
| `remote_tls` | įjungta | šifravimas |
| `remote_cert_renew` / `remote_cert_every` / `remote_cert_unit` | `start` / 30 / `days` | sertifikato atnaujinimas |
| `remote_relay` (2.1.6) | išjungta | Namuose ir kitur |
| `remote_relay_url` | – | Pašto dėžutės adresas |
| `remote_relay_access` / `remote_relay_key` | – | Du pašto dėžutės raktai, laikomi užšifruoti |
| `remote_relay_actions` | įjungta | Valdyti ir ne namuose (išjungta: tik žiūrėti) |
| `remote_relay_login` | įjungta | Steam prisijungimas ir ne namuose |
| `remote_relay_log` | įjungta | Rodyti žurnalą ir ne namuose |
| `remote_phones` (2.5.7) | – | Susieti telefonai su savo raktais ir teisėmis, laikomi užšifruoti |
| `remote_new_role` | `control` | Naujai susietų telefonų teisės (`read`, `control`) |
| `remote_relay_admin` | įjungta | Administratorių telefonai gali tvarkyti telefonus ir būdami ne namuose |
| `remote_control_login` | įjungta | Prie Steam prisijungti gali ir telefonai su teise „Valdyti“ |
| `remote_control_settings` (2.9.8) | įjungta | Programos nustatymus gali keisti telefonai su teise „Valdyti“. Puslapiams apie prieigą, prisijungimus ir kitas paslaugas visada reikia administratoriaus telefono. |
| `remote_sync_phones` (3.1.5) | įjungta | Susieti telefonai, kuriems leista keisti nustatymus, dalijasi šio kompiuterio nustatymais |
| `remote_friends` (3.2.1) | `all` | Telefonai gali matyti palyginimą su draugais: `all` = Visi susieti telefonai / `control` = Tik telefonai su teise „Valdyti“ arba „Administratorius“ / `admin` = Tik administratorių telefonai / `off` = Joks telefonas, tik šis kompiuteris. Jūsų draugų vardai ir valandos tada keliauja iš šio kompiuterio į telefoną, visada užšifruota linija. Telefonas nieko iš to nesaugo. |
| `remote_friend_achievements` (3.2.6) | `same` | Telefonai gali matyti pasiekimų palyginimą: `same` = Taip pat kaip valandos / `all` = Visi susieti telefonai / `control` = Tik telefonai su teise „Valdyti“ arba „Administratorius“ / `admin` = Tik administratorių telefonai / `off` = Joks telefonas, tik šis kompiuteris. Jūsų draugų vardai ir pasiekimai tada keliauja iš šio kompiuterio į telefoną, visada užšifruota linija. Steam abu dalykus ir taip rodo visiems, o telefonas nieko iš to nesaugo. |
| `remote_night` (3.6.7) | `same` | Telefonai gali matyti žaidimų vakarą: `same` = Taip pat kaip valandos / `all` = Visi susieti telefonai / `control` = Tik telefonai su teise „Valdyti“ arba „Administratorius“ / `admin` = Tik administratorių telefonai / `off` = Joks telefonas, tik šis kompiuteris. Jūsų draugų vardai ir kokius žaidimus jie turi tada keliauja iš šio kompiuterio į telefoną, visada šifruotu ryšiu. Steam abu dalykus ir taip rodo visiems, o telefonas nieko iš to nesaugo. |
| `remote_paid` (3.3.0) | `admin` | Kurie telefonai gali matyti sumokėtas kainas: `all` = Visi susieti telefonai / `control` = Tik telefonai su teise „Valdyti“ arba „Administratorius“ / `admin` = Tik administratorių telefonai / `off` = Joks telefonas, tik šis kompiuteris. Ką pirkote ir kiek tai tada kainavo, iš šio kompiuterio keliauja į tuos telefonus, tik užšifruota linija. Mokėjimo duomenys neskaitomi ir nesiunčiami. |
| `remote_wishes` (3.3.3) | `all` | Kurie telefonai gali matyti norų sąrašą: `all` = Visi susieti telefonai / `control` = Tik telefonai su teise „Valdyti“ arba „Administratorius“ / `admin` = Tik administratorių telefonai / `off` = Joks telefonas, tik šis kompiuteris. Tada sąrašas, jo kainos ir jūsų pageidavimai keliauja iš šio kompiuterio į tuos telefonus, tik užšifruotu ryšiu. Pageidavimui pakeisti reikia telefono, kuriam leista valdyti. |
| `remote_saves` (3.3.4) | `all` | Kurie telefonai gali matyti išsaugojimų atsargines kopijas: `all` = Visi susieti telefonai / `control` = Tik telefonai su teise „Valdyti“ arba „Administratorius“ / `admin` = Tik administratorių telefonai / `off` = Joks telefonas, tik šis kompiuteris. Į tuos telefonus keliauja tik žaidimų pavadinimai ir kopijų data bei dydis, niekada pats failas. Telefonas, kuriam leista valdyti, gali ir pradėti kopiją. |
| `remote_level` (3.3.5) | `all` | Kurie telefonai gali matyti Steam lygį: `all` = Visi susieti telefonai / `control` = Tik telefonai su teise „Valdyti“ arba „Administratorius“ / `admin` = Tik administratorių telefonai / `off` = Joks telefonas, tik šis kompiuteris. Į tuos telefonus keliauja jūsų lygis, XP ir pigiausio kelio ženkliukai. Telefonas, kuriam leista valdyti, gali ir liepti kompiuteriui vėl paklausti Steam. |
| `remote_steam_check` (3.3.7) | `all` | Telefonai gali matyti Steam patikrą: `all` = Visi susieti telefonai / `control` = Tik telefonai su teise „Valdyti“ arba „Administratorius“ / `admin` = Tik administratorių telefonai / `off` = Joks telefonas, tik šis kompiuteris. Puslapis rodo tik tai, kurie atsakymai tokie, kokių tikimasi, ir niekada – kas juose parašyta. |
| `remote_shots` (3.3.8) | `all` | Kurie telefonai gali matyti, kiek yra ekrano kopijų: `all` = Visi susieti telefonai / `control` = Tik telefonai su teise „Valdyti“ arba „Administratorius“ / `admin` = Tik administratorių telefonai / `off` = Joks telefonas, tik šis kompiuteris. Į tuos telefonus keliauja tik žaidimų pavadinimai, skaičiai, datos ir dydžiai. Telefonas, kuriam leista valdyti, gali ir liepti nukopijuoti naujas. |
| `remote_shot_pics` (3.3.8) | `off` | Kurie telefonai gali matyti mažus ekrano kopijų paveikslėlius: `all` = Visi susieti telefonai / `control` = Tik telefonai su teise „Valdyti“ arba „Administratorius“ / `admin` = Tik administratorių telefonai / `off` = Joks telefonas, tik šis kompiuteris. Išjungta, kol neįjungiate, nes ekrano kopijose gali būti pokalbių ar vardų. Siunčiama tik maža Steam peržiūra, maždaug 200 pikselių pločio, užšifruota linija ir tik tada, kai programėlėje atidarote žaidimą. Telefonas jos nesaugo. |
| `remote_room` (3.4.0) | `all` | Kas mato diskus ir įdiegtus žaidimus: `all` = Visi susieti telefonai / `control` = Tik telefonai su teise „Valdyti“ arba „Administratorius“ / `admin` = Tik administratorių telefonai / `off` = Joks telefonas, tik šis kompiuteris. Telefonas gauna trumpą kiekvieno disko pavadinimą, laisvą vietą ir kiekvieno žaidimo pavadinimą, dydį, jūsų valandas, paskutinį žaidimą bei išsaugojimo atsarginės kopijos amžių. Jokių aplankų. Telefonu nieko pašalinti negalima. |
| `remote_diary` (3.4.1) | `all` | Kas mato žaidimų dienoraštį: `all` = Visi susieti telefonai / `control` = Tik telefonai su teise „Valdyti“ arba „Administratorius“ / `admin` = Tik administratorių telefonai / `off` = Joks telefonas, tik šis kompiuteris. Telefonas gauna, kada, kurį žaidimą ir kiek laiko žaidėte, bei tikras jūsų bibliotekos valandas. Iš telefono nieko negalima pakeisti ar ištrinti. |
| `remote_trophies` (3.4.3) | `all` | Trofėjų spinta telefonuose: `all` = Visi susieti telefonai / `control` = Tik telefonai su teise „Valdyti“ arba „Administratorius“ / `admin` = Tik administratorių telefonai / `off` = Joks telefonas, tik šis kompiuteris. Telefonas gauna jūsų rečiausių pasiekimų pavadinimus su žaidimais, taškus ir sumas. Paslėpti žaidimai nerodomi. |
| `remote_pile` (3.4.4) | `all` | Kas mato gėdos krūvą: `all` = Visi susieti telefonai / `control` = Tik telefonai su teise „Valdyti“ arba „Administratorius“ / `admin` = Tik administratorių telefonai / `off` = Joks telefonas, tik šis kompiuteris. Telefonas gauna jūsų žaidimų pavadinimus su būsena, jūsų pačių valandas, perėjimo laiką ir tai, kada paskutinį kartą iš tikrųjų žaidėte. Jis gali ir nustatyti žaidimo būseną. |
| `remote_gone` (3.4.7) | `all` | Nebeparduodami žaidimai telefonuose: `all` = Visi susieti telefonai / `control` = Tik telefonai su teise „Valdyti“ arba „Administratorius“ / `admin` = Tik administratorių telefonai / `off` = Joks telefonas, tik šis kompiuteris. Telefonas gauna šių žaidimų pavadinimus, nuo kada jų nebėra ir jūsų valandas juose, jei norite – ir norų sąrašo žaidimus. Paslėpti žaidimai neperduodami. |
| `remote_addons` (3.4.9) | `all` | Jūsų žaidimų DLC telefonuose: `all` = Visi susieti telefonai / `control` = Tik telefonai su teise „Valdyti“ arba „Administratorius“ / `admin` = Tik administratorių telefonai / `off` = Joks telefonas, tik šis kompiuteris. Telefonas gauna trūkstamų DLC pavadinimus bei kainas ir tai, kiek kiekvieno žaidimo DLC turite. Paslėpti žaidimai lieka nuošalyje. |
| `remote_launch` (3.5.0) | `control` | Paleidimo parametrai telefonuose: `all` = Visi susieti telefonai / `control` = Tik telefonai su teise „Valdyti“ arba „Administratorius“ / `admin` = Tik administratorių telefonai / `off` = Joks telefonas, tik šis kompiuteris. Tik skaityti: paleidimo parametrai gali paleisti bet kokią programą, todėl jie keičiami tik kompiuteryje. Juose esantys slaptažodžiai ir raktai užtušuojami, paslėpti žaidimai neperduodami. |
| `remote_players` (3.5.2) | `all` | Žaidėjų skaičius telefonuose: `all` = Visi susieti telefonai / `control` = Tik telefonai su teise „Valdyti“ arba „Administratorius“ / `admin` = Tik administratorių telefonai / `off` = Joks telefonas, tik šis kompiuteris. Telefonas gauna jūsų žaidimų pavadinimus, kiek žmonių juos žaidžia, ir jūsų pačių valandas. Paslėpti žaidimai neperduodami. |
| `remote_cloud` (3.5.3) | `all` | Steam Cloud telefonuose: `all` = Visi susieti telefonai / `control` = Tik telefonai su teise „Valdyti“ arba „Administratorius“ / `admin` = Tik administratorių telefonai / `off` = Joks telefonas, tik šis kompiuteris. Telefonai mato žaidimus su jų failų skaičiumi ir dydžiu, bet niekada nemato failų pavadinimų ar turinio. Kopijos visada keliauja į kompiuterį. Paslėpti žaidimai lieka nuošalyje. |
| `remote_jotter` (3.5.5) | `control` | Žaidimų pastabos telefonuose: `all` = Visi susieti telefonai / `control` = Tik telefonai su teise „Valdyti“ arba „Administratorius“ / `admin` = Tik administratorių telefonai / `off` = Joks telefonas, tik šis kompiuteris. Telefonas gauna viską, ką parašėte, įvertinimus, būsenas ir valandas, visada užšifruotai. Nieko iš to jis nesaugo. Telefonai, kuriems leista valdyti, gali ir rašyti. Paslėpti žaidimai neperduodami. |
| `remote_shops` (3.5.6) | `all` | Kitų parduotuvių žaidimai telefonuose: `all` = Visi susieti telefonai / `control` = Tik telefonai su teise „Valdyti“ arba „Administratorius“ / `admin` = Tik administratorių telefonai / `off` = Joks telefonas, tik šis kompiuteris. Telefonas gauna pavadinimus, parduotuves, ar žaidimas įdiegtas, jūsų valandas ir atitikimą su Steam. Aplanko jis niekada negauna. Paslėpti žaidimai neperduodami. |
| `remote_companions` (3.5.8) | `control` | Žaidimų programos telefonuose: `all` = Visi susieti telefonai / `control` = Tik telefonai su teise „Valdyti“ arba „Administratorius“ / `admin` = Tik administratorių telefonai / `off` = Joks telefonas, tik šis kompiuteris. Telefonas mato programų pavadinimus, ar jos atidarytos ir kas įvyko paskutinį kartą, bet niekada failo ar aplanko. Telefonai, kuriems leista valdyti, gali programą įjungti arba išjungti. Pridėti ar paleisti jos negali. |
| `remote_mods` (3.5.9) | `all` | Workshop modifikacijos telefonuose: `all` = Visi susieti telefonai / `control` = Tik telefonai su teise „Valdyti“ arba „Administratorius“ / `admin` = Tik administratorių telefonai / `off` = Joks telefonas, tik šis kompiuteris. Telefonai mato modifikacijas su būsena ir dydžiu, bet niekada šio kompiuterio aplanko. Kopijos visada atsiduria kompiuteryje. Paslėpti žaidimai lieka paslėpti. |
| `remote_downloads` (3.4.6) | `all` | Kas mato Steam atsisiuntimus: `all` = Visi susieti telefonai / `control` = Tik telefonai su teise „Valdyti“ arba „Administratorius“ / `admin` = Tik administratorių telefonai / `off` = Joks telefonas, tik šis kompiuteris. Telefonas gauna to, ką Steam siunčiasi ir atsisiuntė, pavadinimus bei dydžius, greitį ir ar idlinimas užleidžia vietą. Jokių aplankų. Telefonas, kuriam leista valdyti, gali liepti idlinimui užleisti vietą arba tęsti. |
| `remote_read_log` | įjungta | Žurnalą gali matyti telefonai su teise „Tik žiūrėti“ |
| `remote_phone_note` | įjungta | Pranešti šiame kompiuteryje, kai susiejamas telefonas |
| `remote_away_days` | 0 | Atsieti telefonus, nematytus tiek dienų (0 = niekada) |
| `remote_patch_show` (2.9.4) | įjungta | Rodyti Android telefonų saugos naujinimo datą |
| `remote_patch_days` | 90 | Pažymėti saugos naujinimus, senesnius nei tiek dienų (0 = niekada) |
| `remote_relay_pair` (2.7.2) | įjungta | Naujus telefonus susieti per pašto dėžutę |
| `remote_invite_minutes` | 10 | Susiejimas iš bet kur: po kiek minučių QR kodas nustoja galioti |
| `remote_invite_phones` | 1 | Susiejimas iš bet kur: kiek telefonų įleidžia vienas QR kodas |
| `chat_on` (2.5.8) | įjungta | Žinutės tarp šio kompiuterio ir telefonų |
| `chat_between` | įjungta | Telefonai gali rašyti vieni kitiems |
| `chat_read_only` | įjungta | Telefonai, kurie gali tik žiūrėti, gali rašyti |
| `chat_road` | įjungta | Ir išvykus, per jūsų Cloudflare pašto dėžutę |
| `chat_receipts` | įjungta | Pranešti kitiems, ką perskaičiau |
| `chat_sound` | įjungta | Garsas gavus naują žinutę |
| `chat_secret` | išjungta | Uždengti naujas žinutes (visiškai slapta) |
| `chat_enter` | įjungta | Enter siunčia, Shift + Enter pradeda naują eilutę |
| `chat_note` | `name` | Pranešimas apie naujas žinutes (`off`, `some`, `name`, `full`) |
| `chat_burn` | 0 | Perskaitytos naujos žinutės susinaikina pačios (`0`, `10`, `60`, `3600`, `86400`) |
| `chat_keep_days` | 0 | Trinti žinutes šiame įrenginyje po (`0`, `1`, `7`, `30`, `90`, `365`) |
| `chat_days` | 14 | Nepristatytos žinutės laukia (`1`, `7`, `14`, `30`) |
| `chat_key_days` | 7 | Naujas laiškų raktas po (`1`, `7`, `30`) |
| `chat_sync_what` (2.9.5) | `note, receipts, secret, burn, keep, keys, groups` | Vienodi nustatymai visuose įrenginiuose: Bendrinama iš žinučių (`note` = Pranešimas apie naujas žinutes, `receipts` = Pranešti kitiems, ką perskaičiau, `secret` = Uždengti naujas žinutes (visiškai slapta), `burn` = Perskaitytos naujos žinutės susinaikina pačios, `keep` = Trinti žinutes šiame įrenginyje po, `keys` = Naujas laiškų raktas po, `groups` = Keisti grupes iš bet kurio įrenginio) |
| `chat_sync_more` (2.9.7) | `news_others, news_tests, net_ask, update_told, update_back` | Vienodi nustatymai visuose įrenginiuose: Bendrinama iš kitų nustatymų (`news_others` = `update_log_others`, `news_tests` = `update_log_tests`, `net_ask` = `net_public_ip`, `update_told` = `update_tell_after`, `update_back` = `update_back_updates`) |
| `ping_keep` (2.3.3) | įjungta | Laikyti ping istoriją |
| `ping_keep_days` | 365 | Ping laikyti (dienų). 0 = visam laikui. Laikoma ne daugiau kaip 4 000 naujausių matavimų. |
| `nb_way` (2.9.6) | `calm` | Kada turi ateiti pranešimas? `calm` = Kartu, kai tik nebeateina nieko naujo (rekomenduojama), `every` = Kartu, pastoviu tarpu, `daily` = Kartu, vieną kartą per dieną, `each` = Iškart, kiekvieną atskirai (daug pranešimų) |
| `nb_kinds` | `free, game` | Kas sujungiama: `free` = Pridėta naujų nemokamų paketų, `game` = Žaidimas pasiekė savo tikslą, `other` = Visa kita (Steam renginiai, kainos, interneto sutrikimas …) |
| `nb_quiet_minutes` / `nb_max_minutes` | 5 / 60 | Nieko naujo jau (minučių) / Bet laukti ne ilgiau kaip (minučių) |
| `nb_every_minutes` / `nb_hour` | 60 / 18 | Tarpas (minutėmis) / Kelintą valandą (0–23) |
| `nb_names` | 5 | Išvardyti tiek paketų ar žaidimų (0 = tik skaičius) |
| `nb_ver_way` (4.0.2) | `pace` | Naujos šios programos versijos: `pace` = Pirma iškart, kitos kartu (rekomenduojama), `daily` = Kartu, vieną kartą per dieną, `each` = Iškart, kiekvieną atskirai (daug pranešimų) |
| `nb_ver_hours` / `nb_ver_hour` | 6 / 18 | Kitas pranešimas ne anksčiau kaip po (valandų) / Kelintą valandą (0–23) |
| `push_enabled` (1.8.8) | išjungta | Siųsti pranešimus į telefoną |
| `push_tell` | `game, finished, stopped, standby, free, notice, offline` | Apie ką pranešti: `game` = Žaidimas pasiekė savo tikslą, `finished` = Viskas baigta, `stopped` = Sustabdyta, nors darbo dar liko, `standby` = Laukiama naujų žaidimų, `free` = Pridėta naujų nemokamų paketų, `notice` = Steam renginiai (išpardavimai, lipdukai, datos), `offline` = Įspėjimas: kompiuteris nebepasiekiamas, `started` = Kas nors paleista |
| `push_topic` | – | Privatus kanalas (laikykite paslaptyje kaip slaptažodį) |
| `push_server` / `push_token` | `https://ntfy.sh` / – | ntfy serveris / Prieigos raktas (nebūtinas) |
| `push_offline_minutes` / `push_offline_running` | 30 / įjungta | Dingusio ryšio įspėjimas po (minučių) / Įspėti apie dingusį ryšį tik tada, kai kas nors veikia |
| `push_names` / `push_pc_name` | įjungta / išjungta | Minėti žaidimų pavadinimus / Minėti šio kompiuterio pavadinimą |
| `push_collect_minutes` | 5 | Užbaigtus žaidimus kaupti (minučių, 0 = pranešti iškart) |
| `push_priority` | 3 | Svarba (1 = be garso, 5 = skubu) |
| `push_quiet` / `push_quiet_from` / `push_quiet_to` | išjungta / 22 / 8 | Ramybės valandos: ateina be garso / Tylu nuo (valandos) / Tylu iki (valandos) |
| `push_alarm_loud` | išjungta | Dingusio ryšio įspėjimas gali skambėti net ir tada |
| `push_day_max` | 100 | Daugiausia pranešimų per dieną |
| `push_click` | įjungta | Bakstelėjus pranešimą atsidaro mūsų telefono programėlė |
| `out_discord_on` / `out_telegram_on` / `out_home_on` / `out_web_on` | išjungta | Naujienos į Discord, Telegram ir kitur – Siųsti naujienas čia (2.6.0) |
| `out_discord_tell` / `out_telegram_tell` / `out_home_tell` / `out_web_tell` | `game, finished, stopped, standby, free, event, check, limit, net, morning, price, giveaway, release, news, power, paid, cards, wish, saves, level, steam, shots, room, diary, trophy, pile, download, gone, addon, players, cloud, mods, shops` | Apie ką pranešti: `game` = Žaidimas pasiekė savo tikslą, `finished` = Viskas baigta, `stopped` = Sustabdyta, nors darbo dar liko, `standby` = Laukiama naujų žaidimų, `free` = Pridėta naujų nemokamų paketų, `event` = Steam renginiai (išpardavimai, lipdukai, datos), `check` = Įspėjamoji viela: stebėti žaidimo laiką, `limit` = Visos Steam vietos užimtos, `net` = Interneto sutrikimas, `morning` = Labo ryto ataskaita, `price` = Kainų įspėjimas, `giveaway` = Nemokami žaidimai kitose parduotuvėse, `release` = Išleidimo kalendorius, `news` = Jūsų žaidimų naujienos, `power` = Kompiuterio miegas, `started` = Kas nors paleista, `paid` = Sumokėtos kainos (3.3.0), `cards` = Kortelių sargas (3.3.1), `wish` = Norų sąrašas ir nuolaidų įspėjimas (3.3.3), `saves` = Savaime daryti išsaugojimų atsargines kopijas (3.3.4), `level` = Steam lygis (3.3.5), `steam` = Steam patikra (3.3.7), `shots` = Savaime kopijuoti ekrano kopijas (3.3.8), `room` = Atlaisvinti vietos pilnuose diskuose (3.4.0), `diary` = Žaidimų dienoraštis (3.4.1), `trophy` = Trofėjų spinta (3.4.3), `pile` = Gėdos krūva (3.4.4), `download` = Steam atsisiuntimai (3.4.6), `gone` = Nebeparduodami (3.4.7), `addon` = Jūsų žaidimų DLC (3.4.9), `players` = Žaidėjų skaičius (3.5.2), `cloud` = Išsaugojimai Steam Cloud (3.5.3), `mods` = Workshop modifikacijos (3.5.9), `shops` = Kitų parduotuvių žaidimai (3.5.6) |
| `out_discord_names` / `out_telegram_names` / `out_home_names` / `out_web_names` | įjungta | Minėti žaidimų pavadinimus |
| `out_discord_silent` / `out_telegram_silent` / `out_home_silent` / `out_web_silent` | išjungta | Visada ateina be garso |
| `out_discord_url` / `out_discord_card` | – / įjungta | Discord: Webhook URL (laikykite paslaptyje) / Kaip spalvota kortelė vietoj paprasto teksto |
| `out_telegram_token` / `out_telegram_chat` / `out_telegram_topic` | – / – / 0 | Telegram: Jūsų boto prieigos raktas / Pokalbio numeris arba @kanalas / Grupės tema (numeris, 0 = nėra) |
| `out_home_way` | `panel` | Home Assistant: Ateina kaip: `panel` = Pastaba programoje Home Assistant, `notify` = Žinutė įrenginiui (notify), `event` = Įvykis automatizacijoms, `webhook` = Webhook (be prieigos rakto) |
| `out_home_url` / `out_home_token` / `out_home_service` / `out_home_hook` | – | Home Assistant adresas / Ilgalaikis prieigos raktas / Paslauga, pvz., mobile_app_my_phone / Webhook ID (laikykite paslaptyje) |
| `out_web_url` / `out_web_token` | – | Jūsų adresas (webhook): Adresas (https://…) / Prieigos raktas (nebūtinas, siunčiamas kaip Bearer) |
| `out_web_form` | `json` | Formatas: `json` = JSON su visomis smulkmenomis, `slack` = Slack (taip pat Mattermost, Rocket.Chat), `text` = Paprastas tekstas |
| `out_home_alive` / `out_web_alive` | 0 | Gyvybės ženklas kas (minučių, 0 = nėra) |
| `out_quiet` / `out_quiet_from` / `out_quiet_to` | išjungta / 22 / 8 | Ramybės valandos: ateina be garso / Tylu nuo (valandos) / Tylu iki (valandos) |
| `out_collect_minutes` / `out_pc_name` / `out_day_max` | 5 / išjungta / 200 | Užbaigtus žaidimus kaupti (minučių, 0 = pranešti iškart) / Minėti šio kompiuterio pavadinimą / Daugiausia pranešimų per dieną |
| `phone_login` (2.0.3) | įjungta | Steam prisijungimas telefonu: Leisti prisijungti telefonu |
| `phone_login_keep` | įjungta | Šį prisijungimą laikyti užšifruotą ir savaime atnaujinti |
| `phone_login_notify` | įjungta | Pranešti telefonui, kai reikia prisijungti |
| `phone_login_screen` | įjungta | Rodyti QR kodą kompiuterio ekrane |
| `phone_login_warn` | įjungta | Iš anksto įspėti, kai prisijungimas nebegali pats atsinaujinti |
| `phone_login_minutes` | 5 | Laukti patvirtinimo (minučių) (1–30) |
| `phone_login_name` | – | Pavadinimas, kuriuo Steam rodo šį kompiuterį (tuščia = savaime) |
| `morning_enabled` (1.9.6) | įjungta | Labo ryto ataskaita: Siųsti ataskaitą |
| `morning_hour` / `morning_minute` | 8 / 0 | Valanda (0–23) / Minutė (0–59) |
| `morning_days` | [0,1,2,3,4,5,6] | Šiomis dienomis |
| `morning_late_hours` | 6 | Kompiuteris buvo išjungtas: vis tiek siųsti ne vėliau kaip po tiek valandų (0 = tik laiku) |
| `morning_parts` | `hours, games, free, ach, errors, now, total, joke` | Kas joje yra: `hours` = Žaista valandų, `games` = Žaidimai, turintys daugiausia valandų, `free` = Nauji nemokami žaidimai, `ach` = Nauji pasiekimai, `errors` = Klaidos, `now` = Kas dabar veikia, `total` = Bendras žaidimo laikas, `joke` = Baigiamasis žodis |
| `morning_top` | 3 | Daugiausia pavadinimų eilutėje |
| `morning_skip_empty` | išjungta | Nesiųsti nieko, kai nieko neįvyko |
| `morning_phone` / `morning_desktop` | įjungta / išjungta | Pranešimas telefone / Pranešimas šiame kompiuteryje |
| `morning_push_names` | išjungta | Žaidimų pavadinimus siųsti ir per svetimą pranešimų serverį (ntfy) |

## DI asistentai (MCP)
| Raktas | Numatytasis | Reikšmė |
|---|---|---|
| `ai_enabled` | išjungta | DI asistentai įjungti/išjungti |
| `ai_control` | išjungta | leisti valdyti (išjungta = tik skaityti) |
| `ai_port` | 8766 | prievadas (tik 127.0.0.1) |
| `ai_key` | – | galinio taško raktas |
| `ai_blocked_tools` | `[]` | Kuo gali naudotis DI: Nuimkite varnelę ir jokia DI programa to nebematys. Viskas pažymėta = rekomenduojama. |
| `ai_max_page` | 200 | Daugiausia įrašų atsakyme (10–1000) |
| `ai_lock_tries` | 10 | Neteisingi raktai iki užrakinimo (3–100) |
| `ai_lock_seconds` | 60 | Užrakinimo trukmė sekundėmis (10–3600) |
| `ai_plugin_link` | išjungta | Leisti Claude plėtiniui / įskiepiui pačiam rasti adresą ir raktą (failas tik jūsų naudotojo paskyrai) |

## Naršyklės plėtinys (2.7.8)

Steam puslapiuose jūsų naršyklėje rodo, kiek čia pažengęs žaidimas: valandos, tikslas, pasiekimai, veikia ar ne. Vienu spustelėjimu jį paleisite arba sustabdysite.

| Raktas | Numatytasis | Reikšmė |
|---|---|---|
| `browser_enabled` | išjungta | Įleisti naršyklės plėtinį |
| `browser_control` | įjungta | Plėtinys gali paleisti ir sustabdyti žaidimus. Išjungta: jis tik žiūri. Jis niekada negali atrakinti pasiekimų, o praleisti žaidimai lieka praleisti. |
| `browser_port` | 8767 | prievadas (tik 127.0.0.1) |
| `browser_key` | – | galinio taško raktas |
| `browser_lock_tries` | 10 | Neteisingi raktai iki užrakinimo (3–100) |
| `browser_lock_seconds` | 60 | Užrakinimo trukmė sekundėmis (10–3600) |

## Komandų eilutė ir serverio režimas (1.5.5)
| Raktas | Numatytasis | Reikšmė |
|---|---|---|
| `cli_enabled` | įjungta | Šis langas atsako komandų eilutei (rekomenduojama) |
| `cli_achievements` | įjungta | Komandos gali pradėti pasiekimų atrakinimą (kaskart tik su --yes) |
| `server_start` | `playtime` | Serverio režimas paleidžia `playtime` / `achievements` / `both` / `resume` / `none` |
| `server_wait_minutes` | 10 | Kiek minučių paleidus laukti Steam ir jos prisijungimo (0 = be galo) |
| `server_check_seconds` | 60 | Sekundės tarp dviejų žvilgsnių, ar Steam dar yra (0 = niekada) |
| `server_status_minutes` | 30 | Minutės tarp dviejų būsenos eilučių žurnale (0 = niekada) |
| `server_exit_when_done` | išjungta | Baigti serverio režimą, kai nebelieka ką daryti |
| `server_remote` | įjungta | Serverio režimas aptarnauja ir valdymą telefonu (kai jis įjungtas) |
| `server_ai` | įjungta | Serverio režimas aptarnauja ir DI asistentus (kai jie įjungti) |

## Podėliai
**Viskas skiltyje Nustatymai → „Podėlis ir Steam katalogas“:** inventoriaus, istorijos, turgaus kainų, žaidimų rinkinių, ProtonDB, perėjimo laiko, atrakinimo dažnio, šeimos, lyderių lentelių, ryšio patikrų ir paveikslėlių parinktys buvo išbarstytos po kitus puslapius ir langus. Jos persikėlė čia, surikiuotos pagal temas; visos jūsų vertės liko tokios, kokios buvo. (2.4.3)

| Raktas | Numatytasis | Reikšmė |
|---|---|---|
| `cache_storage` | `file` | `file` = `steam_cache.db`, `memory` = tik atmintyje, kaskart paleidus kuriamas iš naujo (1.3.1) |
| `catalog_memory` | `auto` | kiek Steam katalogo laikoma RAM: `full` = viską, `part` = tik aktyvioji dalis, `auto` = priklauso nuo RAM dydžio (2.0.2) |
| `catalog_memory_auto_gb` | `24` | `auto`: viskas RAM nuo tiek GB (2–1024) |
| `catalog_memory_entries` | `5000` | `part`: programos, kurių visi duomenys lieka RAM (500–400000) |
| `cache_refresh` | `{}` | kiekvieno podėlio atnaujinimo taisyklė: `auto`, `never` arba kas N `minutes`/`hours`/`days`, kai jis pilnas; apatinė riba 60 min. (katalogas, profilio patikra, nemokami paketai) arba 15 min. (1.3.1) |
| `catalog_prices` | `false` | laikyti kataloge dabartinę ir mažiausią istorinę kiekvienos mokamos programos kainą, daugiausia kartą per dieną (1.3.1) |
| `profile_scan_scope` | `catalog` | kuriuos žaidimus apima Steam profilio patikra: `library` = tik jūsų biblioteka, `catalog` = jūsų biblioteka, tada likęs Steam katalogas (rekomenduojama); jos atsakymai galioja bent 7 dienas, kad ir ką sakytų `cache_refresh` (1.4.6) |
| `profile_page_delay` | `2.0` | sekundės tarp dviejų parduotuvės puslapių tikrinant Steam profilį, 1–60 (1.4.6) |

## Idlinimo tvarkaraščiai
| Raktas | Numatytasis | Reikšmė |
|---|---|---|
| `schedule_enabled` | `false` | tvarkaraščiai įjungti/išjungti (1.3.8) |
| `schedule_rules` | `[]` | iki 50 taisyklių: `name`, `enabled`, `action` (`allow`/`block`), `days` (0 = pirmadienis), `start`/`end` (`HH:MM`, pabaiga prieš pradžią = per vidurnaktį, vienodi = visa diena), `modes` (`playtime`, `achievements`, `cards`, `free`), `date_from`/`date_until` (`YYYY-MM-DD[ HH:MM]`), `max_parallel` (0 = nekeisti) |
| `schedule_modes` | `{}` | kiekvienai funkcijai: `outside` (`pause`, `stop`, `ignore`) ir `auto_start` |
| `schedule_log` | `true` | kiekvieną perjungimą įrašyti į žurnalą |
| `schedule_apply_parallel` | `true` | taisyklės gali sumažinti žaidimų vienu metu skaičių |

## Žurnalas
| Raktas | Numatytasis | Reikšmė |
|---|---|---|
| `debug_log_level` | `important` | `off` / `important` / `all` |
| `log_rotate_mb` | 10 | skaidyti žurnalą pasiekus šį dydį, 0 = niekada |
| `log_keep_files` | 3 | kiek senų dalių laikoma, 0 = visos |

## Statistikos ir pasiekimų rengyklė (1.3.7)
| Raktas | Numatytasis | Reikšmė |
|---|---|---|
| `stats_editor_enabled` | `true` | siūlyti statistikos rengyklę (dešinysis mygtukas → *Redaguoti statistiką*) |
| `stats_confirm` | `always` | klausti prieš išsaugant: `always` / `warnings` / `never` |
| `stats_respect_limits` | `true` | laikytis žaidimo min./maks. |
| `stats_respect_increment_only` | `true` | laikytis „gali tik didėti“ (`false` = tik įspėti) |
| `stats_respect_max_change` | `true` | įspėti apie didesnius šuolius, nei žaidimas leidžia vienam įrašymui |
| `stats_edit_protected` | `false` | vis tiek keisti apsaugotą statistiką |
| `stats_show_protected` / `stats_show_avgrate` | `true` / `true` | rodyti apsaugotą statistiką / vidutinės reikšmės |
| `stats_warn_percent` / `stats_warn_absolute` | 1000 / 1000000 | įspėti, kai pokytis siekia tiek procentų / tokį dydį, 0 = niekada |
| `stats_backup` / `stats_backup_keep` | `true` / 20 | prieš įrašant padaryti atsarginę kopiją / kiek kopijų laikoma vienam žaidimui, 0 = visos |
| `stats_reset_enabled` / `stats_reset_achievements_too` | `false` / `false` | rodyti *Viską atkurti* / atstatyti ir pasiekimus |
| `stats_save_wait_seconds` | 5 | kiek sekundžių laukti, kol Steam įrašys |
| `stats_float_decimals` | 2 | rodomi skaitmenys po kablelio |
| `achv_confirm` / `achv_fetch_percent` | `true` / `true` | paklausti prieš atrakinant/užrakinant / įkelti pasaulinius procentus |
| `achv_default_filter` | `all` | filtras atidarius: `all` / `unlocked` / `locked` / `reachable` / `closed` |
| `achv_allow_protected` | `false` | vis tiek keisti apsaugotus pasiekimus |
| `achv_allow_closed` | `false` | Bandyti ir trūkstamų DLC bei archyvuotus pasiekimus (2.5.9) |
