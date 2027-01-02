# Sätete ülevaade

Kõik sätted hoitakse andmekausta failis `config.json`. Nimi kujul `code` on võti selles failis.

Laial ekraanil näitab sätete leht oma rühmi kuni kolmes veerus: Python alates umbes 2100 px akna laiusest (kaks alates 1300 px). Kitsamates akendes jääb üks veerg.

## Üldine
| Võti | Vaikimisi | Tähendus |
|---|---|---|
| `api_key` | tühi | Steam Web API võti (valikuline, 32 märki) |
| `steam_id` | automaatne | teie 17-kohaline SteamID64 |
| `language` | automaatne | programmi keel: tühi = süsteemi keel (muidu inglise) või üks järgmistest: `en` `de` `fr` `es` `it` `pt-BR` `nl` `pl` `ru` `uk` `tr` `ja` `zh-CN` `zh-TW` `ko` `ar` `hi` `id` `vi` `th` `bn` `ur` `es-419` `pt-PT` `ms` `cs` `hu` `ro` `sv` `el` `bg` `da` `fi` `nb` `hr` `sk` `lt` `sl` `lv` `et` `ga`; kehtib pärast taaskäivitust (1.4.0) |
| `language_autofetch` | sees | Too puuduvad keeled ise. Valitud keel, pärast värskendust aegunud keel ja küsiva telefoni keel. Ilma selleta ainult siis, kui teie ütlete. (3.6.0) |
| `setup_show` | `first` | Näita seadistusabilist: `first` (Ainult esimesel korral), `always` (Igal käivitamisel), `never` (Mitte kunagi). See käib olulisimad sätted samm-sammult läbi. Koos arvutiga käivitudes või pärast värskendust ei avane see kunagi ise. (2.9.1) |
| `steam_path` | automaatne | Steami kaust |
| `steam_library` | `steamclient` | `steamclient` = Steami enda `steamclient64.dll` (soovitatav); `game` = silumine: mängu `steam_api64.dll`, muidu Steami enda oma. Vanast väärtusest `auto` saab `steamclient` |
| `check_updates` | sees | `update_mode` = `off`: Otsi uusi versioone ikka, aga ainult teata |
| `update_mode` | `load` | Automaatsed värskendused: `off` = Väljas, `load` = Ainult laadi ja ütle mulle, kui värskendus on valmis (soovitatav), `auto` = Installi ise, käivad mängud käivad edasi (1.7.7) |
| `update_check_start` / `update_check_plan` | true / `every` | Otsi värskendusi programmi käivitumisel / Töötamise ajal otsi värskendusi: `every` = Ikka ja jälle teatud aja järel (soovitatav), `push` = Kohe, kui versioon ilmub (tõuketeade) (1.7.7, 1.8.5) |
| `update_check_every` / `update_check_unit` | 6 / `hours` | Vaata iga (1–999) / Ühik: `minutes` = minuti, `hours` = tunni, `days` = päeva, `weeks` = nädala, `months` = kuud (30 päeva) (1.7.7) |
| `update_push_rest_hours` / `update_push_spread_seconds` | 24 / 30 | Tõuketeade: kindluse mõttes vaata ikka iga (tunni järel) / Tõuketeade: oota pärast teadet juhuslik aeg kuni (sekundites) (1.8.5) |
| `update_install_when` / `update_quiet_minutes` | `unused` / 5 | Sobiv hetk: `unused` = Kui ma pole seda programmi mõnda aega kasutanud (soovitatav), `away` = Kui kedagi pole arvuti taga (ei hiirt ega klaviatuuri), `no_games` = Kui siin ei käi ühtegi mängu, `start` = Ainult kohe pärast programmi käivitamist, `now` = Kohe, kui see on laaditud / Oota nii kaua ilma kasutuseta (minutites) (1.7.7) |
| `update_hours_on` / `update_hours_from` / `update_hours_to` | false / 2 / 7 | Installi ainult teatud kellaaegadel / Alates (tund, 0 kuni 23) / Kuni (tund, 0 kuni 23) (1.7.7) |
| `update_countdown_seconds` / `update_later_hours` / `update_tell_after` | 30 / 4 / true | Teata nii palju varem (sekundites, 0 = üldse mitte) / „Hiljem“ tähendab: küsi uuesti (tunni pärast) / Ütle mulle pärast, mis installiti (1.7.7) |
| `qt_update_note` | `system` | Näita värskendusteateid: `system` = Windowsi teavitusena, `window` = Programmi aknas, `both` = Mõlemad. Kui Windows jätab teavituse endale (välja lülitatud, keskendumisseanss), ilmub see aknas. (2.3.5) |
| `qt_title_update` / `qt_title_log` | true / true | Värskendusnupp tiitliribal / Muudatuste logi nupp tiitliribal (2.3.5) |
| `qt_title_click` | `now` | Klõps nupul „Värskenda versioonile v…“: `now` = Värskendab kohe, `window` = Näitab enne, mis on uut (2.3.5) |
| `qt_update_card` | true | Väike kaart, kui aken on värskenduse ajal ära. Ütleb, et värskendus käib. Ei kuvata, kui aken oli peidetud või minimeeritud. (2.3.5) |
| `update_min_age_hours` / `update_min_gap_hours` | 0 / 0 | Installi ainult versioone, mis on väljas olnud vähemalt (tundides) / Jäta kahe automaatse värskenduse vahele vähemalt nii palju aega (tundides) (1.7.7) |
| `update_unfinished` | `previous` | Kui uusimat versiooni alles ehitatakse: `previous` = Võta uusim valmis versioon (soovitatav), `wait` = Oota uusimat versiooni, `early` = Võta see kohe, kui selle arvuti fail on olemas (1.7.1) |
| `update_pending_minutes` | 15 | Kui versiooni alles ehitatakse, vaata uuesti iga (minuti järel) (1.7.1) |
| `update_log_language` / `update_log_others` / `update_log_tests` | "" / false / false | Muudatuste logi keel („“ = Sama mis programmil) / Muudatuste logi: näita ka telefonirakendust / Muudatuste logi: näita ka ridu uute testide kohta (1.7.1) |
| `update_back_updates` | „stay“ | Automaatsed värskendused pärast vanemale versioonile minekut: `stay` = Väljas, aga uutest versioonidest teata ikka / `quiet` = Väljas, ja ära otsi uusi versioone / `keep` = Jäta nii, nagu on (võib programmi kohe jälle uuemale tõsta) (2.2.0) |
| `update_back_backup` / `update_back_keep` | true / 5 | Kopeeri sätted ja loendid enne vanemale versioonile minekut / Hoia neid koopiaid alles nii palju, 1–50 (2.2.0) |
| `setup_live_update` / `setup_live_wait_minutes` | true / 10 | Teie enda käivitatud installiprogramm tohib programmi värskendada selle töötamise ajal: mängud käivad edasi, programm käivitub ise uuesti. Väljas: installiprogramm küsib ja sulgeb programmi enne, nagu varem. Mängud siis peatuvad. / Oota installiprogrammi kõige rohkem nii kaua (minutites), 1–60 (1.7.3) |
| `autostart` | väljas | käivita koos arvutiga (üks sisselogimiskirje väljaande kohta) |
| `autostart_resume` | sees | pärast taaskäivitust jätka režiime, mis käisid |
| `autostart_minimized` | sees | arvutiga koos käivitudes alusta minimeeritult |
| `autostart_delay` | 60 | sekundeid oodata pärast sisselogimist enne jätkamist (0–900); ootab ka Steami |
| `start_order` | `staged` | `staged` = enne aken ja ülevaade, ülejäänu ükshaaval, `together` = kõik korraga (2.0.4) |
| `start_wait_seconds` | `3` | `staged`: sekundeid oodata, kui ülevaade on kohal (0–120) |
| `start_pause_seconds` | `2` | `staged`: sekundeid kahe osa vahel (0–60) |
| `start_limit_seconds` | `90` | `staged`: jätka ülevaateta pärast nii mitut sekundit (10–600) |
| `start_pages` | `quiet` | Lehed ülevaate taga: `quiet` = Loo need pärast käivitumist vaiksel hetkel (soovitatav) · `needed` = Ainult siis, kui need avan (säästab mälu) · `together` = Kõik enne akna ilmumist (2.5.6) |
| `start_pages_seconds` | `1` | `quiet`: Hiir peab enne järgmist lehte nii kaua paigal olema (sekundites) (0–30) (2.5.6) |
| `close_action` | küsi | mida akna X teeb: `ask`, `tray` (jää kella kõrvale käima) või `quit` |
| `minimize_to_tray` | väljas | ka minimeerimisnupp peidab akna kella kõrvale |
| `tray_always` | sees | Näita ikooni kella kõrval alati, kui programm töötab (1.8.7) |
| `tray_keep_shown` | sees | Hoia ikoon tegumiriba sätetes sisse lülitatuna (2.7.0) |
| `remember_window` | sees | ava uuesti samal monitoril, samas kohas ja suuruses, maksimeeritult/täisekraanil nagu eelmine kord |
| `stop_all_buttons` | `both` | Nupud aknas (1.9.7): `both` = Mõlemad (soovitatav) / `stop` = Ainult „Peata kõik“ / `quit` = Ainult „Peata kõik ja välju“ / `none` = Mitte ükski (kella kõrval menüüs ikka olemas) |
| `stop_all_hold` | `manual` | Automaatsed käivitused pärast seda: `manual` = Puhka, kuni ma midagi käivitan (soovitatav) / `minutes` = Puhka kindel aeg / `none` = Kohe lubatud (ajakava võib uuesti käivitada) |
| `stop_all_hold_minutes` | 60 | Puhkeminuteid |
| `stop_all_parts` | `playtime, achievements, free, cards, tools, events, pictures, scans` | Mida „Peata kõik“ peatab: `playtime` = Mänguaeg / `achievements` = Saavutused / `free` = Tasuta paketid / `cards` = Kogumiskaardid / `tools` = Turg, tootekoodid ja litsentside koristus / `events` = Sündmuste abiline / `pictures` = Poepiltide laadimine / `scans` = Otsingud (kataloog, tasuta loend, hinnad, soovinimekiri) |
| `stop_all_ask` | `never` | Küsi enne peatamist: `never` = Mitte kunagi, piisab ühest klõpsust (soovitatav) / `running` = Ainult siis, kui midagi käib / `always` = Alati |
| `stop_quit_ask` | `never` | Küsi enne peatamist ja väljumist: `never` = Mitte kunagi, piisab ühest klõpsust (soovitatav) / `running` = Ainult siis, kui midagi käib / `always` = Alati |
| `stop_quit_wait_seconds` | 15 | Sekundeid, mis mängudel on väljumisel korralikuks lõpetamiseks |
| `stop_quit_resume` | sees | Järgmine automaatne käivitus jätkab seda, mis käis |
| `stop_quit_server` | sees | Lõpeta ka taustal töötav serverirežiim |
| `ui_window` | `qt` | Python (1.5.8 kuni 2.2.7): milline aken avanes. Alates 2.2.8 ilma mõjuta, on ainult Qt aken |
| `qt_design`, `qt_theme`, `qt_accent`, `qt_glow*` | `fluent`, `auto`, `#66c0f4`, `window` | Python (1.5.8): kujundus, oma värvid ja jooksev valgus (koht, stiil, värvid, kiirus, laius …) |
| `rgb_sync` (2.0.9) | väljas | Python: Sünkrooni arvuti valgustus rakendusega. Katseline: päris RGB-seadmetega pole veel katsetatud. Kas see teil töötab või mitte, palun andke meile sellest teada GitHubi probleemiteates (issue). |
| `rgb_source` | `auto` | Ühendus: `auto` = Automaatne: OpenRGB, muidu Windows, `openrgb` = Ainult OpenRGB, `windows` = Ainult Windowsi dünaamiline valgustus |
| `rgb_host` / `rgb_port` | `127.0.0.1` / 6742 | OpenRGB serveri aadress / OpenRGB serveri port |
| `rgb_effect` | `app` | Efekt: `app` = Nagu aknas, `loop`, `comet`, `pulse`, `static` |
| `rgb_colors` | `app` | Värvid: `app` = Nagu aknas, `design`, `accent`, `rainbow` |
| `rgb_spread` | `device` | Kuidas valgus jaguneb: `device` = Iga seade näitab tervet ringi, `chain` = Üks valgus jookseb läbi kõigi seadmete, `same` = Kõik lambid ühte värvi |
| `rgb_when` | `always` | Millal arvuti valgustub: `always` = Alati, `window` = Ainult siis, kui see aken on esiplaanil, `games` = Ainult siis, kui mängud käivad |
| `rgb_brightness` | 100 | Heledus (protsentides), 5–100 |
| `rgb_seconds` / `rgb_fps` | 0 / 30 | Sekundeid ringi kohta (0 = nagu aknas) / Pilte sekundis (soovitatav 30) |
| `rgb_reverse` / `rgb_restore` | väljas / sees | Jookse teistpidi / Pane pärast vana valgustus tagasi |
| `rgb_skip` | [] | Osalevad seadmed: ✗ |
| `qt_smooth_scroll`, `qt_scroll_*`, `qt_row_height`, `qt_font_scale` | true, `row`, 30, 100 | Python (1.5.8): sujuv kerimine, peatumine tervetel ridadel, ridu ratta sammu kohta, rea kõrgus, teksti suurus |
| `qt_font` | `""` | Fondid – Teksti font (3.6.1) |
| `qt_font_title` | `""` | Fondid – Pealkirjade font (3.6.1) |
| `qt_font_list` | `""` | Fondid – Loendite font (3.6.1) |
| `qt_font_mono` | `""` | Fondid – Koodi ja jooksvate numbrite font (3.6.1) |
| `font_folders` | `[]` | Fondid – Oma kaustad (3.6.1) |
| `font_web` | sees | Fondid – Näita tasuta fonte, mida saab laadida (3.6.1) |
| `font_shuffle` | `false` | Fondid – Vaheta fonti juhuslikult (3.6.6) |
| `font_shuffle_every` | `1` | Fondid – Vaheta iga (3.6.6) |
| `font_shuffle_unit` | `"days"` | Fondid – Ühik (3.6.6) |
| `font_shuffle_from` | `"program"` | Fondid – Milliste fontide seast (3.6.6) |
| `font_shuffle_parts` | `"one"` | Fondid – Mis vahetub (3.6.6) |
| `font_shuffle_kinds` | `sans, serif, display, hand, mono, other` | Fondid – Millised liigid (3.6.6) |
| `font_shuffle_start` | `false` | Fondid – Ka iga programmi käivituse ajal (3.6.6) |
| `font_shuffle_fair` | `true` | Fondid – Mitte ühtki kaks korda, enne kui kõik on käinud (3.6.6) |
| `font_shuffle_tell` | `true` | Fondid – Ütle lühidalt, mis font nüüd on (3.6.6) |
| `font_favourites` | `[]` | Fondid – Lemmikud (3.6.6) |
| `font_sample` | `""` | Fondid – Teie proovitekst (3.6.6) |
| `font_sample_size` | `22` | Fondid – Teie proovitekst (px) (3.6.6) |
| `font_sample_list` | `false` | Fondid – Ka loendis (3.6.6) |
| `qt_list_zoom`, `qt_ui_zoom`, `qt_nav_open` | 115, 100, true | Python (1.7.9): loendite ja kogu akna suum protsentides, menüü koos nende nimedega |
| `qt_zoom_snap` | `true` | Suumisammud klõpsuvad tervetele ridadele (soovitatav) (3.0.5) |
| `qt_zoom_rows` | `1` | Ridu rohkem või vähem suumisammu kohta (soovitatav 1), 1–5 (3.0.5) |
| `review_top` | 8 | Aasta ülevaade: Mängud valvegraafikus (3–12) (Python, 1.9.8) |
| `review_ach_runs` | sees | Aasta ülevaade: Arvesta käitusi, mis ainult avavad saavutusi (Python, 1.9.8) |
| `review_names` | sees | Aasta ülevaade: Näita mängude nimesid (ka salvestatud piltidel) (Python, 1.9.8) |
| `review_humor` | sees | Aasta ülevaade: Soovituskiri silmapilgutusega (Python, 1.9.8) |
| `review_animate` | sees | Aasta ülevaade: Lehed ja tempel liiguvad (Python, 1.9.8) |
| `review_remind` | sees | Aasta ülevaade: Juhi sellele aastavahetuse paiku tähelepanu (Python, 1.9.8) |
| `review_steam` | sees | Aasta ülevaade: Leht Steam Replay arvudega. Küsib Steamilt teie Replayd, kui avate aasta ülevaate. Sellest ei salvestata midagi. (2.6.8) |
| `review_steam_compare` | sees | Aasta ülevaade: Näita kõrval rakenduse enda arve (2.6.8) |
| `review_steam_months` | sees | Aasta ülevaade: Tunnid kuude kaupa, Steami loendatud (2.6.8) |
| `review_steam_top` | 5 | Aasta ülevaade: Enim mängitud mängud, Steami loendatud (0–10) (2.6.8) |
| `review_steam_open` | `browser` | Aasta ülevaade: Ava Steami enda leht: `browser` = brauseris, `steam` = steamis (2.6.8) |
| `qt_scroll_style` / `qt_row_cache` | `direct` / sees | Python: Libisemise tunne: `direct` = Algab kohe, lõpeb pehmelt (soovitatav), `soft` = Algab ja lõpeb pehmelt / Hoia joonistatud read valmis (sujuvam kerimine, soovitatav) (1.7.2) |
| `row_numbers` | sees | Python: Nummerda mänguloendite read (ainult orientiiriks kerimisel, ei järjesta midagi) (1.7.6) |
| `test_appid` | 480 | mäng testinupu jaoks |
| `account_confirm` / `account_show_login` / `account_allow_unsaved` | sees / väljas / väljas | Küsi enne vahetamist / Näita kasutajanimesid / Luba ka kontod, mille sisselogimist ei mäletata (Steam küsib siis parooli) |
| `account_after` | `none` (`same`, `last`) | Steami kontod – Pärast vahetust: `none` = Ära käivita midagi, `same` = Jätka seda, mis enne käis, `last` = Käivita, mis sellel kontol viimati käis |
| `account_parts` | `lists, free, targets, library` | Igal kontol eraldi: `lists` = Lõpetatud mängud, `free` = Tasuta pakettide ajalugu, `targets` = Mänguaja ja saavutuste sätted, `library` = Välistused ja teegi filtrid |
| `account_start_steam` / `account_silent` / `account_go_online` | sees / sees / sees | Käivita Steam pärast uuesti / Käivita Steam minimeeritult / Lülita konto jaoks välja Steami võrguühenduseta režiim |
| `account_force_close` / `account_shutdown_seconds` / `account_login_seconds` / `account_backup_keep` | väljas / 60 / 120 / 10 | Lõpeta Steam jõuga, kui see ei sulgu (pilvesalvestused võivad jääda poolikuks) / Mitu sekundit oodata, kuni Steam on suletud / Sisselogimise ooteaeg sekundites / Alles hoitavad varukoopiad (0 = kõik) |
| `shots_show` | `all` | Ekraanipildid: `all` = Kõik pildid, `local` = Ainult üles laadimata, `uploaded` = Ainult üles laaditud, `unlisted` = Ainult need, mis Steami loendist puuduvad |
| `shots_sort` | `newest` | Ekraanipildid – Järjekord: `newest` = Uusimad enne, `oldest` = Vanimad enne, `largest` = Suurimad enne, `smallest` = Väiksemad enne |
| `shots_double` / `workshop_double` | `open` / `web` | Topeltklõps: `open` = Avamata, `folder` = Ava kaust, `steam` = Steami ekraanipiltide haldur / `web` = Töökoja leht, `steam` = Ava Steamis, `folder` = Ava kaust |
| `shots_thumb_size` / `shots_autoscan` / `shots_all_accounts` | `160` / sees / väljas | Eelvaate laius pikslites / Loe sisse, kui leht avatakse / Näita selle arvuti kõiki Steami kontosid |
| `shots_export_kind` / `shots_export_readable` / `shots_export_folders` | `zip` / sees / sees | Ekspordi: `zip` = Üks ZIP-fail, `folder` = Üks kaust / Nimeta failid mängu ja kuupäeva järgi / Iga mängu jaoks oma kaust |
| `shots_add_date` / `shots_add_quality` / `shots_add_max_side` | `file` / `90` / `0` | Piltide lisamine: `file` = Kasuta faili kuupäeva, `now` = Kasuta tänast kuupäeva / JPG kvaliteet protsentides / Pikim külg pikslites (0 = nii suur, kui Steam lubab) |
| `shots_backup_dir` / `shots_backup_keep` | "" / `20` | Varukoopiate kaust / Alles hoitavad varukoopiad (0 = kõik) |
| `workshop_show` / `workshop_titles` | `all` / sees | Töökoda: `all` = Kõik üksused, `outdated` = Ainult ootava värskendusega, `problems` = Ainult probleemiga, `orphan` = Ainult installimata mängud / Küsi Steamilt nimesid ja uusimaid versioone |
| `event_mode` | `remind` (`off`, `auto`) | Steami sündmused – Mida rakendus tohib: `off` = Mitte midagi, `remind` = Ainult tuleta meelde (ei muuda Steamis midagi), `auto` = Käi järjekord läbi ja võta tasuta esemed ise |
| `event_queue_type` | `new` (`soon`, `releases`) | Steami sündmused – Milline järjekord: `new` = Teile uus, `soon` = Tulekul, `releases` = Kõik uued väljalasked |
| `event_queue` / `event_queue_always` / `event_sticker` / `event_desktop` / `event_phone` | sees / väljas / sees / sees / sees | Steami sündmused – Käi avastusjärjekord läbi, kui soodusmüük selle eest midagi annab / Ka ilma soodusmüügita (ei anna midagi) / Võta päeva tasuta kleebis, kui soodusmüügil see on / Teade selles arvutis / Teade telefonis |
| `event_check_hours` / `event_start_hour` / `event_queues_max` / `event_item_seconds` / `event_days_before` / `event_last_days` | 6 / 0 / 3 / 5 / 1 / 2 | Steami sündmused – Tunde kahe kontrolli vahel [1–48] / Mitte enne seda kellaaega (0–23) [0–23] / Järjekordi päevas kõige rohkem [1–10] / Paus iga mängu kohta sekundites [1–60] / Teata nii mitu päeva ette (0 = ainult alguses) [0–14] / Hoiata nii mitu päeva enne lõppu (0 = mitte kunagi) [0–14] |
| `event_notify` | `sale, open, ending, awards, nextfest` | Steami sündmused – Anna teada: `sale` = Suure soodusmüügi algus, `open` = Täna veel võtmata esemed, `ending` = Soodusmüügi lõpp, kui esemeid on veel võtmata, `awards` = Steam Awards, `nextfest` = Next Fest tasuta demodega, `fest` = Teemafestivalid |
| `gw_on` / `gw_on_time` / `gw_upcoming` / `gw_desktop` / `gw_phone` | sees / sees / sees / sees / sees | Teiste poodide tasuta mängud – Otsi teiste poodide tasuta mänge / Vaata uuesti varsti pärast väljakuulutatud mängu algust / Näita ka väljakuulutatud mänge / Teade selles arvutis / Teade telefonis |
| `gw_stores` | `epic, gog, prime` | Teiste poodide tasuta mängud – Poed: `epic` = Epic Games, `gog` = GOG, `prime` = Prime Gaming |
| `gw_tell` | `new` | Teiste poodide tasuta mängud – Anna teada: `new` = uutest tasuta mängudest, `ending` = varsti lõppevatest pakkumistest, `next` = väljakuulutatud mängudest |
| `gw_hours` / `gw_end_hours` | 6 / 6 | Teiste poodide tasuta mängud – Vaata iga (tunni tagant) [1–168] / „Lõpeb varsti“ alates (tunde enne lõppu) [1–72] |
| `gw_prime_days` | 34 | Teiste poodide tasuta mängud – Hoia Prime'i mänge loendis (päevades) [7–120]. Amazon ütleb ainult päeva, mil mäng algab, mitte kunagi lõppu. Pärast nii mitut päeva lahkub mäng loendist; see võib siiski veel saadaval olla. |
| `gw_extras` / `gw_hide_done` | väljas / väljas | Teiste poodide tasuta mängud – Näita ka tasuta lisasid (DLC) / Peida mängud, mis mul juba on |
| `gw_country` | – | Teiste poodide tasuta mängud – Poe riik. Kaks tähte, määrab valuuta (DE = euro). |
| `cal_on` / `cal_on_time` / `cal_desktop` / `cal_phone` | sees / sees / sees / sees | Ilmumiskalender – Jälgi soovinimekirja ilmumiskuupäevi / Vaata uuesti varsti pärast ilmumise kavandatud tundi / Teade selles arvutis / Teade telefonis |
| `cal_tell` | `soon, out, moved, dated` | Ilmumiskalender – Anna teada: `soon` = Ilmumine on lähedal, `out` = On nüüd ilmunud, `moved` = Kuupäev muutus, `dated` = Kuupäev kuulutati välja |
| `cal_days_before` / `cal_days_first` / `cal_from_hour` | 1 / 0 / 9 | Ilmumiskalender – Meenuta nii mitu päeva varem [1–60] / Lisameeldetuletus, päevi varem (0 = pole) [0–180] / Meeldetuletused mitte enne (tund) [0–23] |
| `cal_extras` / `cal_early` / `cal_rough` / `cal_undated` | sees / sees / sees / sees | Ilmumiskalender – Ka DLC-d, heliribad ja tarkvara / Ka varajase juurdepääsu algused / Ka mängud, millel on ainult kuu, kvartal või aasta / Ka ilma kuupäevata mängud |
| `cal_hours` / `cal_past_days` | 12 / 30 | Ilmumiskalender – Vaata iga (tunni tagant) [1–168] / Hoia ilmunud mänge loendis (päevades) [0–365] |
| `cal_view` | `month` | Ilmumiskalender – Kalender avaneb kujul: `month` = Kuu, `list` = Loend |
| `cal_week` | `auto` | Ilmumiskalender – Nädal algab: `auto` = Nagu süsteemis, `monday` = Esmaspäev, `sunday` = Pühapäev |
| `gn_on` | sees | Teie mängude uudised – Kogu minu mängude uudiseid (3.2.4) |
| `gn_games` | `all` | Teie mängude uudised – Vaata: `all` = kõiki teegi mänge / `played` = mänge, mida olen mänginud / `recent` = viimase kahe nädala mänge (3.2.4) |
| `gn_notify` | `star` | Teie mängude uudised – Anna teada uudistest, mille aluseks on: `off` = mitte ükski mäng / `star` = tärniga mängud / `recent` = viimase kahe nädala ja tärniga mängud / `played` = kõik mängud, mida olen mänginud / `all` = kõik mängud (3.2.4) |
| `gn_tell` | `patch, news` | Teie mängude uudised – Anna teada: `patch` = Paigamärkmed / `news` = Uudised / `press` = Ajakirjandus (3.2.4) |
| `gn_hours_recent` | 6 | Teie mängude uudised – Tärniga ja viimase kahe nädala mängud: iga (tunni tagant) [1–168] (3.2.4) |
| `gn_hours_played` | 24 | Teie mängude uudised – Muud mängud, mida olen mänginud: iga (tunni tagant) [1–720] (3.2.4) |
| `gn_hours_rest` | 168 | Teie mängude uudised – Kõik ülejäänu: iga (tunni järel) [6–2160] (3.2.4) |
| `gn_most_hour` | 240 | Teie mängude uudised – Päringuid Steamile tunnis kõige rohkem [10–1200] (3.2.4) |
| `gn_pause` | 2 | Teie mängude uudised – Paus kahe päringu vahel (sekundites) [1–60] (3.2.4) |
| `gn_each` | 5 | Teie mängude uudised – Uusimaid postitusi mängu kohta [1–20] (3.2.4) |
| `gn_keep_days` | 90 | Teie mängude uudised – Postitused lahkuvad loendist pärast (päevades) [7–730] (3.2.4) |
| `gn_bundle` | 60 | Teie mängude uudised – Kogu uudiseid üheks teateks (minutites, 0 = kohe) [0–1440] (3.2.4) |
| `gn_press` | väljas | Teie mängude uudised – Ka ajakirjanduse artiklid (3.2.4) |
| `gn_guess` | sees | Teie mängude uudised – Pealkirjad nagu „Update 1.2“ loevad paigamärkmeteks ka ilma Steami märgita (3.2.4) |
| `gn_translate` | sees | Teie mängude uudised – Näita tõlgitud teksti seal, kus see on olemas (3.2.4) |
| `gn_open_reads` | sees | Teie mängude uudised – Postituse avamine märgib selle loetuks (3.2.4) |
| `gn_unread` | väljas | Teie mängude uudised – Alusta ainult lugemata postitustega (3.2.4) |
| `gn_view` | `all` | Teie mängude uudised – Näita enne: `all` = Kõik / `patch` = Paigamärkmed / `news` = Uudised / `press` = Ajakirjandus (3.2.4) |
| `gn_desktop` | sees | Teie mängude uudised – Teade selles arvutis (3.2.4) |
| `gn_phone` | sees | Teie mängude uudised – Teade telefonis (3.2.4) |
| `tripwire` / `tripwire_stall` / `tripwire_diff` | sees / sees / sees | Komistustraat – Valva mänguaega (soovitatav) / Ütle mulle, kui Steam mänguaega ei lisa / Ütle mulle, kui rakendus ja Steam näitavad erinevaid tunde |
| `tripwire_minutes` | 120 | Komistustraat – Minuteid ilma uue mänguajata enne alarmi (30–1440, soovitatav 120) |
| `tripwire_diff_hours` | 3 | Komistustraat – Lubatud erinevus tundides (0,5–100, soovitatav 3) |
| `tripwire_check_minutes` | 10 | Komistustraat – Küsi Steamilt iga … minuti järel (5–120, soovitatav 10) |
| `tripwire_confirm` | 3 | Komistustraat – Kontrolle järjest enne alarmi (1–20, soovitatav 3) |
| `tripwire_repeat_hours` | 24 | Komistustraat – Tuleta sama probleemi meelde … tunni pärast (0 = mitte kunagi, soovitatav 24) |
| `tripwire_learn` / `tripwire_recovered` / `tripwire_desktop` / `tripwire_phone` | sees / sees / sees / sees | Komistustraat – Õpi, kui hilja Steam tavaliselt teatab, ja oota vajadusel kauem (soovitatav) / Ütle ka siis, kui kõik on jälle korras / Teade selles arvutis / Teade telefonis |
| `tripwire_restart` | sees | Komistustraat – Lõpeta ja käivita uuesti mäng, mida Steam enam ei arvesta (2.8.6) |
| `tripwire_catch_up` | sees | Komistustraat – Tee Steamis puuduv aeg tasa (2.8.6) |
| `tripwire_tries` | 2 | Komistustraat – Katseid mängu kohta, enne kui rakendus loobub (2.8.6) |
| `tripwire_done_minutes` | 30 | Komistustraat – Lõpetatud mängud: lubatud nihe minutites (2.8.6) |
| `tripwire_ignore` | tühi | Komistustraat – Ära kontrolli kunagi neid mänge (AppID-d, komadega eraldatud) |
| `dice_state` | `any` | Mida ma täna mängin? – Millised mängud (2.8.0): `any` = kõik, `new` = pole päriselt mängitud, `started` = käivitatud, `forgotten` = unustatud |
| `dice_players` | `any` | Mida ma täna mängin? – Kes mängib: `any` = pole oluline, `solo` = üksi, `coop` = koos (koostöömäng), `couch` = ühel diivanil, `multi` = mitmikmäng |
| `dice_installed` / `dice_genres` | `any` / `[]` | Mida ma täna mängin? – Installitud: `any`, `yes`, `no` / Žanr |
| `dice_time` / `dice_time_from` / `dice_reviews` | 0 / 0 / 0 | Mida ma täna mängin? – Läbi kõige rohkem … tunniga [0–500] / Läbi vähemalt … tunniga [0–500] / Vähemalt …% positiivseid arvustusi [0–100]; 0 = pole tähtis |
| `dice_count` | 1 | Mida ma täna mängin? – Mänge ühe viske kohta [1–6] |
| `dice_weight` | `equal` | Mida ma täna mängin? – Tuleb sagedamini: `equal` = kõik võrdselt, `new` = vähe mängitud, `reviews` = heade arvustustega, `short` = kiiresti läbi, `forgotten` = kaua puutumata |
| `dice_new_hours` / `dice_rest_days` / `dice_repeat` | 1 / 180 / 20 | Mida ma täna mängin? – „Pole päriselt mängitud“ kuni … tundi [0–100] / „Unustatud“ pärast … mänguta päeva [1–3650] / Ära korda viimast … soovitust [0–500] |
| `dice_real` / `dice_free` / `dice_family` | sees / sees / sees | Mida ma täna mängin? – Loe ainult päris mängimist: võta maha aeg, mida see rakendus idles / Ka tasuta mängud / Ka Steami pere mängud |
| `dice_apps` / `dice_tools` / `dice_demos` / `dice_other` / `dice_unknown` / `dice_animate` | väljas / väljas / väljas / väljas / väljas / sees | Mida ma täna mängin? – Ka programmid / Ka tööriistad / Ka demod / Ka heliribad ja muud lisad / Ka mängud, mille andmed puuduvad / Lase täringul veereda |
| `chase_pace` / `chase_pace_hours` | `nonstop` / 12 | Järelejõudmise kalkulaator – Minu tunde päevas (3.0.8): `nonstop` = ööpäev läbi, `weeks` = nagu viimasel kahel nädalal, `own` = oma arv [1–24] |
| `chase_lead` | 1 | Järelejõudmise kalkulaator – Nii mitu tundi edumaad loeb möödumiseks |
| `chase_still` / `chase_same` / `chase_nonstop` | sees / sees / sees | Järelejõudmise kalkulaator – Näita neid juhtumeid: Kui teine mängija lõpetab / Kui jätkub nagu seni / Kui see käib 24/7 |
| `chase_sort` | `hours` | Järelejõudmise kalkulaator – Järjekord: `hours` = kõige rohkem tunde enne, `soon` = kiiremini möödutavad enne |
| `chase_refresh_hours` | 12 | Järelejõudmise kalkulaator – Loe avalikud profiilid uuesti … tunni pärast (0 = ainult nupuga) |
| `chase_game` / `chase_rivals` | 0 / `{}` | Järelejõudmise kalkulaator – Otsi mängu (AppID) / Mängija |
| `dice_conds` / `dice_match` | `[]` / `all` | Mida ma täna mängin? – Oma tingimused / Mäng sobib, kui see vastab: `all` = kõigile tingimustele, `any` = vähemalt ühele tingimusele |
| `dice_never` / `dice_last` | `[]` / `[]` | Mida ma täna mängin? – Mida mitte kunagi soovitada (AppID-d) / Ära korda viimast … soovitust (AppID-d) |
| `awake_on` | sees | Arvuti uni – Hoia arvuti ärkvel, kuni midagi käib (2.7.9) |
| `awake_parts` | `playtime, achievements, free, cards` | Arvuti uni – Hoia ärkvel, kui käib: `playtime` = Mänguaeg, `achievements` = Saavutused, `free` = Tasuta paketid, `cards` = Kaartide kogumine |
| `awake_display` / `awake_paused` / `awake_standby` / `awake_battery` | väljas / sees / väljas / väljas | Arvuti uni – Hoia ka ekraan sees / Ka siis, kui miski ainult ootab (oma mäng, ajakava, internet, Steam) / Ka siis, kui see ainult ootab uusi mänge / Ka akutoitel |
| `awake_battery_min` | 30 | Arvuti uni – Akutoitel ainult kuni (protsenti) [5–100] |
| `inv_on` | väljas | Sõpradele nähtamatu – Peida mind mängude idlemise ajal sõprade eest (3.2.9) |
| `inv_status` | `invisible` | Sõpradele nähtamatu – Olek idlemise ajal: `invisible` = Nähtamatu, vestlus töötab edasi (soovitatav) / `offline` = Võrgust väljas, ilma vestluseta (3.2.9) |
| `inv_after` | `before` | Sõpradele nähtamatu – Olek pärast seda: `before` = Nagu enne (soovitatav) / `online` = Veebis / `away` = Eemal / `busy` = Hõivatud / `nothing` = Jää peitu (3.2.9) |
| `inv_parts` | `playtime, achievements, cards` | Sõpradele nähtamatu – Peida mind, kui käib: `playtime` = Mänguaeg / `achievements` = Saavutused / `cards` = Kaartide kogumine (3.2.9) |
| `inv_paused` | sees | Sõpradele nähtamatu – Jää peitu ka siis, kui mängud on pausil (3.2.9) |
| `inv_own` | väljas | Sõpradele nähtamatu – Näita mind, kui ma ise mängin (3.2.9) |
| `inv_delay` | 60 | Sõpradele nähtamatu – Tule tagasi pärast viimast mängu (sekundites) [0–3600] (3.2.9) |
| `inv_respect` | sees | Sõpradele nähtamatu – Ära puutu minu olekut, kui ma seda vahepeal muutsin (3.2.9) |
| `inv_strict` | väljas | Sõpradele nähtamatu – Käivita mängud alles siis, kui olen peidetud (3.2.9) |
| `inv_window` | väljas | Sõpradele nähtamatu – Ainult teatud tundidel (3.2.9) |
| `inv_from` | 8 | Sõpradele nähtamatu – Alates (tund) [0–23] (3.2.9) |
| `inv_to` | 18 | Sõpradele nähtamatu – Kuni (tund) [0–23] (3.2.9) |
| `inv_tell` | `trouble` | Sõpradele nähtamatu – Teade arvutis ja telefonis: `trouble` = Ainult kui midagi läheb valesti / `all` = Iga kord / `none` = Mitte kunagi (3.2.9) |
| `after_action` | `none` | Arvuti uni – Kui kõik on valmis: `none` = Sisse jääma, `sleep` = Unerežiimi, `hibernate` = Talveunne, `shutdown` = Välja lülituma |
| `after_parts` | `playtime, achievements, free, cards` | Arvuti uni – Need peavad olema valmis |
| `after_idle_minutes` / `after_countdown` / `after_snooze` | 10 / 120 / 30 | Arvuti uni – Kedagi pole hiire ja klaviatuuri taga olnud (minutites, 0 = ära vaata) [0–240] / Tühistamise pöördloendus (sekundites) [30–3600] / „Hiljem“ ootab (minutites) [5–480] |
| `after_schedule` / `after_respect` / `after_repeat` | väljas / sees / väljas | Arvuti uni – Ajakava tundide lõpp loeb valmis olevaks / Oota, kuni teine programm hoiab arvutit ärkvel (film, allalaadimine) / Iga kord (muidu ainult üks kord, siis jääb see jälle sisse) |
| `after_window` / `after_from` / `after_to` | väljas / 22 / 7 | Arvuti uni – Ainult teatud tundidel / Alates (tund) / Kuni (tund) |
| `after_desktop` / `after_phone` | sees / sees | Arvuti uni – Teade selles arvutis / Teade telefonis |
| `cost_on` | sees | Elektrikulud – Näita elektrikulusid (3.0.9) |
| `cost_watts` | 60 | Elektrikulud – Arvuti võimsus idlemise ajal (vattides) [1–3000] (3.0.9) |
| `cost_price` / `cost_currency` | 0.373 / `EUR` | Elektrikulud – Hind kWh kohta [0–10000] / Valuuta (3.0.9) |
| `cost_anyway` | `never` | Elektrikulud – Kas arvuti oleks niikuinii sees?: `never` = Ei, see töötab ainult idlemiseks, `hours` = Jah, teatud tundidel, `always` = Jah, alati (3.0.9) |
| `cost_from` / `cost_to` | 8 / 23 | Elektrikulud – Niikuinii sees alates (tund) / Niikuinii sees kuni (tund) (3.0.9) |
| `cost_days` | `0, 1, 2, 3, 4, 5, 6` | Elektrikulud – Nendel päevadel: `0` = E, `1` = T, `2` = K, `3` = N, `4` = R, `5` = L, `6` = P (3.0.9) |
| `cost_extra_watts` | 5 | Elektrikulud – Idlemise lisavõimsus, kui arvuti on niikuinii sees (vattides) [0–1000] (3.0.9) |
| `cost_parts` | `playtime, achievements` | Elektrikulud – Mis loeb: `playtime` = Mänguaeg, `achievements` = Saavutused (3.0.9) |
| `cost_main` | `month` | Elektrikulud – Suur arv: `today` = Täna, `week` = Viimased 7 päeva, `month` = See kuu, `year` = See aasta, `all` = Kõik kirjas olev (3.0.9) |
| `cost_night` | väljas | Elektrikulud – Teine hind teatud tundidel (ööhind) (3.0.9) |
| `cost_night_price` / `cost_night_from` / `cost_night_to` | 0.3 / 22 / 6 | Elektrikulud – Teine hind kWh kohta [0–10000] / Teine hind alates (tund) / Teine hind kuni (tund) (3.0.9) |
| `net_watch` | sees | Internetikatkestus – Märka, kui internet on kadunud (soovitatav) (2.5.1) |
| `net_check_minutes` | 1 | Internetikatkestus – Kontrolli iga … minuti järel, kas internet on olemas (1–60, soovitatav 1) (2.5.1) |
| `net_compare` | sees | Internetikatkestus – Võrdle pärast Steamiga (soovitatav) (2.5.1) |
| `net_compare_minutes` | 120 | Internetikatkestus – Anna Steamile teatamiseks nii mitu minutit (30–720, soovitatav 120) (2.5.1) |
| `net_catch_up` | sees | Internetikatkestus – Tee puuduv mänguaeg ja saavutused tagantjärele tasa (soovitatav) (2.5.1) |
| `net_min_minutes` | 2 | Internetikatkestus – Teata katkestustest alles alates nii mitmest minutist (0–120, soovitatav 2) (2.5.1) |
| `net_note_back` | sees | Internetikatkestus – Anna teada, kui internet on tagasi (soovitatav) (2.5.1) |
| `net_note_result` | sees | Internetikatkestus – Anna teada, mida võrdlus leidis (soovitatav) (2.5.1) |
| `net_board` | sees | Internetikatkestus – Näita tulemust telefonirakenduses üks kord tahvlina (soovitatav) (2.5.1) |
| `net_desktop` | sees | Internetikatkestus – Teade selles arvutis (2.5.1) |
| `net_phone` | sees | Internetikatkestus – Teade telefonis (2.5.1) |
| `net_keep` | sees | Internetikatkestus – Hoia internetikatkestuste ajalugu. Iga katkestus kirjutatakse selle arvuti vahemälu andmebaasi koos alguse, lõpu ja kestusega ning sellega, mida võrdlus Steamiga leidis. Arvuti ja telefon näitavad seda jaotises „Internet ja IP-aadressid“. (2.8.5) |
| `net_keep_days` | 365 | Internetikatkestus – Hoia katkestusi alles (päevades). 0 = igavesti. Alles hoitakse kõige rohkem 5000 uusimat katkestust. (2.8.5) |
| `net_keep_short` | sees | Internetikatkestus – Pane kirja ka lühikesed katkestused, millest ei teatata (2.8.5) |
| `net_public_ip` | sees | Internetikatkestus – Küsi internetis nähtavat aadressi. Küsib Cloudflare'ilt, milliselt aadressilt see arvuti tuleb, ja ainult siis, kui keegi vaatab arvutis või telefonis ülevaadet. Muud ei saadeta. (2.8.5) |

## Teek
| Võti | Vaikimisi | Tähendus |
|---|---|---|
| `include_games` / `include_free` / `include_apps` / `include_tools` / `include_extra` | sees | mis loeb teegiks |
| `include_demos` | väljas | Demod. Väljas: ükski demo ei saa mänguaega, ükskõik kuidas see käivitataks. Mis on demo, ütleb Steam ise, mitte nimi. (4.0.6) |
| `include_unclear` | väljas | Nimed, mida Steam ei tuvasta. Steam ei ütle, kas need on demod. Kuni see on väljas, ei saa need mänguaega. (4.0.6) |
| `extra_appids` | tühi | käsitsi lisatud AppID-d |
| `excluded` | pettusevastase kaitsega mängud | mitte kunagi käivitatud |
| `hidden_games` | `[]` | Peidetud mängud (AppID-d) (3.2.2) |
| `hide_places` | `library, tools, files, phone` | Peida siin: `library` = Mänguaeg ja saavutused, `tools` = Statistika, aruanded ja tööriistad, `files` = Salvestused, ekraanipildid ja Töökoda, `phone` = Telefonirakendused, hääl ja AI (3.2.2) |
| `hide_running` | väljas | Näita peidetud mängu, kuni see käib (3.2.2) |
| `hide_alone` | väljas | Ära idle peidetud mänge ega ava nende saavutusi (3.2.2) |
| `hide_sums` | sees | Arvesta peidetud mänge summades ja edenemises (3.2.2) |
| `hide_note` | sees | Näita loendi all, mitu mängu on peidetud (3.2.2) |
| `auto_refresh_minutes` | 3 | laadi teek käituse ajal uuesti, 0 = väljas |
| `watch_for_new_games` | sees | lõpetamise asemel ooterežiim |
| `pic_library` / `pic_steam_lookup` / `pic_sgdb` | sees / sees / sees | Mängude pildid – Näita teegi loendis pilte / Küsi uuemate mängude pilti Steamilt / Täida lüngad SteamGridDB-st (1.6.8) |
| `sgdb_key` | tühi | SteamGridDB võti. Tasuta: logige seal Steamiga sisse ja kopeerige võti API lehelt. See salvestatakse krüptitult. |
| `pic_sgdb_style` | `any` | SteamGridDB piltide stiil: `any` = Parima hindega, mis tahes stiil, `alternate` = Muu kujundus, `blurred` = Hägune taust, `white_logo` = Valge logo, `material` = Lame ja lihtne, `no_logo` = Ilma logota |
| `pic_sgdb_humor` / `pic_sgdb_nsfw` | väljas / väljas | Luba naljapildid / Luba täiskasvanutele mõeldud pildid |
| `pic_retry_days` | 14 | Otsi puuduvaid pilte uuesti pärast (päevades), 1–365 |
| `qt_pic_preload` / `qt_pic_prefetch` / `qt_pic_memory_mb` | sees / sees / 256 | Python: Loe kõik salvestatud pildid pärast käivitamist mällu (soovitatav) / Too kogu teegi puuduvad pildid vaikselt Steamist (soovitatav) / Piltide mälu (MB, soovitatav 256), 8–8192 (1.7.2, 1.7.4) |
| `pic_store_lists` | sees | Näita pilte ka poeotsingus ja tasuta pakettides (1.7.4) |
| `spic_on` / `spic_paused` | väljas / väljas | Kogu Steami poe pildid / Teie pandud pausile (1.7.4) |
| `spic_scope` | `store` | Millised pildid: `store` = Kogu pood (enne teek ja soovinimekiri), `library` = Ainult minu teek, `wishlist` = Ainult minu soovinimekiri (1.7.4) |
| `spic_size` | `normal` | Pildi suurus: `small` = Väike, 231 x 87 (igaüks umbes 12 KB), `normal` = Tavaline, 460 x 215 (igaüks umbes 42 KB, soovitatav), `large` = Suur, 920 x 430 (igaüks umbes 95 KB) (1.7.4) |
| `spic_games` / `spic_dlc` / `spic_demos` / `spic_software` / `spic_other` / `spic_soon` | sees / sees / sees / sees / sees / sees | Mängude pildid / DLC-de pildid / Demode pildid / Tarkvara pildid / Kõik muu (heliribad, videod, modid, riistvara) / Ka see, mis pole veel ilmunud (1.7.4) |
| `spic_min_reviews` | 0 | Ainult mängud, millel on vähemalt nii palju arvustusi (0 = kõik) (1.7.4) |
| `spic_folder` | "" | Kus neid pilte hoitakse (1.7.4) |
| `spic_cap_gb` / `spic_min_free_gb` | 0 / 5 | Ruumi nende piltide jaoks kõige rohkem (GB, 0 = piiranguta) / Jäta kettale alati nii palju vaba ruumi (GB) (1.7.4) |
| `spic_parallel` / `spic_per_second` / `spic_mbit` | 6 / 20 / 0 | Pilte korraga (soovitatav 6) / Pilte sekundis kõige rohkem (soovitatav 20, säästab Steami servereid) / Kiirusepiirang (Mbit/s, 0 = pole) (1.7.4) |
| `spic_when` | `always` | Millal laadida: `always` = Alati, taustal (soovitatav), `idle` = Ainult siis, kui rakendus midagi muud ei tee, `window` = Ainult teatud tundidel (1.7.4) |
| `spic_from_hour` / `spic_to_hour` | 22 / 7 | Alates (tund, 0–23) / Kuni (tund, 0–23) (1.7.4) |
| `spic_pause_playing` / `spic_refresh_days` | sees / 90 | Paus, kui ma mängin (soovitatav) / Otsi muutunud pilte pärast (päevades, 0 = mitte kunagi) (1.7.4) |
| `family_enabled` / `include_family` / `family_show_all` / `family_owner_column` / `family_playtime` | sees / sees / sees / sees / sees | Steami pere (laenatud mängud) (1.6.9) – Loe Steami pere / Pere (laenatud) / Näita ka laenatavaid mänge, mida ma pole kunagi mänginud / Näita teegis veergu „Omanik“ / Loe, kes millist mängu millal mängis |
| `family_idle` / `family_achievements` | väljas / väljas | Idle laenatud mänge (mänguaeg) / Ava saavutusi laenatud mängudes |
| `family_quiet_days` | 14 | Jäta mäng rahule, kui teised on seda viimase … päeva jooksul mänginud (0 = väljas) [0–365] |
| `family_min_copies` | 1 | Ainult mängud, mida perel on vähemalt … korda [1–6] |
| `family_max_parallel` | 0 | Laenatud mänge korraga (0 = eraldi piirita) [0–32] |
| `family_guard_own_days` | 0 | Jäta rahule ka minu enda jagatud mängud, kui teised on neid viimase … päeva jooksul mänginud (0 = väljas) [0–365] |
| `family_skip_members` | tühi | Ära idle kunagi nende inimeste mänge (Nimed või SteamID64, komadega eraldatud) |
| `family_refresh_hours` | 24 | Küsi Steamilt uuesti … tunni pärast [1–720] |

## Mänguaeg
| Võti | Vaikimisi | Tähendus |
|---|---|---|
| `skip_above_hours` | 100 | sihtmänguaeg, 0 = sihti pole |
| `hours_per_game` | 12 | ühe käituse ülempiir, 0 = pole |
| `max_parallel` | 30 | mänge korraga (1–32) |
| `slot_share` | väljas | Kasuta saavutuste vabu kohti mänguajaks |
| `slot_share_total` | 32 | Kohad mõlemale režiimile kokku (1–32) |
| `slot_share_pick` | `most_left` | Milline mäng ruumi teeb: `most_left` = Sihist kõige kaugemal / `least_left` = Sihile kõige lähemal / `newest` = Viimasena käivitatud / `longest_run` = Kõige kauem käinud |
| `slot_share_same_game` | sees | Kui ootav mäng ise idleb, kasutab see oma kohta |
| `playlist_active` | `""` | Mis käib (2.0.8): `""` = Kogu teek / `@paid` = Ainult tasulised mängud / `@free` = Ainult tasuta mängud / `@free_first` = Enne tasuta mängud, siis tasulised / `@paid_first` = Enne tasulised mängud, siis tasuta / `@touch` = Käita iga mängu mõni minut (3.0.3) / `id` = Esitusloendid |
| `playlists` | `[]` | Esitusloendid: `name`, `games` (≤ 32), `goal` = `endless` (kuni te peatate) / `total` (kuni igal mängul on X h) / `each` (X h mängu kohta, siis peatub) / `app` (siht sätetest), `hours`, `parallel` (Mänge korraga (0 = automaatne)), `order` = `list` (nagu selles loendis) / `app` (nagu teegi kohal valitud), `excluded` (Käita ka välistusloendi mänge) |
| `playlist_paid` | `goal: app` | Ainult tasulised mängud: `goal`, `hours`, `parallel`, `unsold` (Ka mängud, mida Steam enam ei müü (hind teadmata)) |
| `playlist_split` | `goal: app` | Enne tasuta mängud, siis tasulised / Enne tasulised mängud, siis tasuta / Ainult tasuta mängud: `goal`, `hours`, `parallel`, `fill` (Luba alumisel tabelil kasutada kohti, mille ülemine tühjaks jätab), `unknown` (Mängud ilma hinnata), `family` (Perest laenatud mängud) = `free` / `paid` / `skip` (3.0.3) |
| `touch_minutes` | `5` | Käita iga mängu mõni minut: Minuteid mängu kohta, 1–600 (3.0.3) |
| `touch_games` | `all` | Millised mängud: `all` = Kõik mängud koos / `free_first` / `paid_first` / `free` / `paid` (3.0.3) |
| `touch_extra_minutes` | `1` | Lisaminuteid, 0–30. Steam arvestab täisminuteid ja veidi hilinemisega. Väikese varuga on eesmärk kindlalt käes. (3.0.3) |
| `touch_parallel` | `0` | Käita iga mängu mõni minut: Mänge korraga (0 = automaatne), 0–32 (3.0.3) |
| `run_save_restart` | `all` | Kui salvestate mängude käimise ajal: `all` = Peata kõik mängud, siis käivita uuesti / `needed` = Taaskäivita ainult mängud, mille aeg muutub. Salvestamisnupuga sätete jaoks. Aeg, mil mängud käisid, läheb igal juhul arvesse. (3.1.6) |
| `plan_active` | `""` | Milline plaan käib: `id` (3.1.7) |
| `plans` | `[]` | Plaan koosneb plokkidest, mis käivad üksteise järel. Iga plokk ütleb, millised mängud, kui kaua ja mis järjekorras. `name`, `blocks`: `games` = `all` / `paid` / `free` / `list:id`; `goal` = `hours` / `random` / `each` / `price` / `combo` / `beat` / `touch` / `list` / `endless`; `hours`, `cap`, `low`, `high`, `share`, `minutes`, `parallel`, `order`, `wait`, `remember` (3.1.7) |
| `list_start_tab` | `all` | Vaate esimene loend: `all` = Kõik / `open` = Avamata / `done` = Valmis / `skipped` = Vahele jäetud (3.0.3) |
| `list_start_when` | `switch` | Millal see valitakse: `switch` = Iga kord, kui lähete vaatesse / `start` = Ainult programmi käivitamisel, seejärel jätab iga vaade oma loendi meelde (3.0.3) |
| `list_start_playtime` | `""` | Vaate esimene loend – Mänguaeg: `""` = Sama mis kõigil vaadetel (3.0.3) |
| `list_start_achievements` | `""` | Vaate esimene loend – Saavutused: `""` = Sama mis kõigil vaadetel / `checked` = Kontrollitud (3.0.3) |
| `list_start_free` | `""` | Vaate esimene loend – Tasuta paketid: `""` = Sama mis kõigil vaadetel (3.0.3) |
| `slot_share_resume` | `first` | Pausil mängud jätkavad: `first` = esimesena, enne kõiki teisi / `queue` = tavalises järjekorras |
| `slot_share_batch` | 1 | Tee ruumi, kui ootel on nii mitu mängu |
| `slot_share_wait_minutes` | 60 | … või pärast nii mitut ooteminutit (0 = mitte kunagi) |
| `slot_share_keep_minutes` | 5 | Ära pane pausile mänge, mis lõpetavad (minuti jooksul) |
| `slot_share_min_run_minutes` | 0 | Lase igal mängul käia vähemalt (minutites) |
| `slot_share_return_seconds` | 30 | Anna koht tagasi pärast (sekundites) |
| `slot_share_slow_minutes` | 30 | Avamine loeb aeglaseks alates (minutit mängu kohta) |
| `slot_share_slow_max` | 0 | Aeglasi avamisi korraga (0 = lisapiiranguta) |
| `playtime_order` | `least_left` | järjekord |
| `target_mode` | `hours` | `hours`, `price`, `combo`, `beat` |
| `price_source` / `price_goal` / `price_max_hours` / `price_country` / `itad_key` | `regular` / 0.00 / 0 / `DE` / tühi | tunnihinna siht |
| `paid_on` | väljas | Makstud hinnad – Loe ostuajalugu ise (3.3.0) |
| `paid_days` | 1 | Makstud hinnad – Loe uuesti päevade järel [1–30] (3.3.0) |
| `paid_else` | `regular` | Makstud hinnad – Mängud, mille ostu pole teada: `regular` = Kasuta Steami tavahinda / `current` = Kasuta tänast Steami hinda / `none` = Jäta välja (3.3.0) |
| `paid_split` | `price` | Makstud hinnad – Mitu mängu ühes ostus: `price` = Jaga tavahindade järgi / `even` = Jaga võrdselt (3.3.0) |
| `paid_dlc` | väljas | Makstud hinnad – Lisa DLC-d ja heliribad nende mängu hinnale (3.3.0) |
| `paid_gifts` | sees | Makstud hinnad – Arvesta kingitused teistele kulutusena (3.3.0) |
| `paid_ingame` | sees | Makstud hinnad – Arvesta mängusisesed ostud kulutusena (3.3.0) |
| `paid_guard` | sees | Makstud hinnad – Tagastuskaitse arvestab tegelikust ostupäevast (3.3.0) |
| `paid_tell` | `deadline, cheaper` | Makstud hinnad – Anna teada: `deadline` = Tagastustähtaeg lõpeb varsti / `cheaper` = Mäng, mida saan veel tagastada, läks odavamaks (3.3.0) |
| `paid_tell_days` | 2 | Makstud hinnad – Anna teada päevi enne tähtaega [1–13] (3.3.0) |
| `paid_cheaper` | 20 | Makstud hinnad – Anna teada, kui odavam vähemalt nii mitu protsenti [1–90] (3.3.0) |
| `paid_desktop` | sees | Makstud hinnad – Teade selles arvutis (3.3.0) |
| `paid_phone` | sees | Makstud hinnad – Teade telefonis (3.3.0) |
| `beat_kind` / `beat_next_best` / `beat_factor` / `beat_extra_hours` / `beat_min_hours` / `beat_max_hours` / `beat_min_reports` / `beat_missing` | `main` / `true` / 100 / 0 / 0 / 0 / 1 / `skip` | läbimisaeg sihina (1.6.4) |
| `igdb_client_id` / `igdb_client_secret` / `beat_column` / `beat_cache_days` | – / – / `true` / 30 | juurdepääs IGDB-le, teegi veerg, mitme päeva pärast IGDB-lt uuesti küsitakse (1.6.4) |
| `refund_guard` / `refund_guard_days` / `refund_guard_hours` | sees / 14 / 2.0 | tagastuskaitse |
| `licence_check` / `licence_retry_days` | sees / 7 | Jäta litsentsita mängud välja / Küsi Steamilt uuesti pärast (päevades) [1–365] (1.7.5) |
| `dlc_check` | sees | Jäta välja nende DLC-de saavutused, mida kontol pole (2.4.5) |
| `dlc_archived` | sees | Jäta välja ka arhiivitud saavutused (2.4.5) |
| `dlc_button` | sees | Näita loendi kohal „Puuduvad DLC-d“ (2.4.5) |
| `dlc_prices` | sees | Vaata järele, mida puuduvad DLC-d maksavad (2.4.5) |
| `dlc_retry_days` | 7 | Kontrolli selliseid mänge uuesti pärast (päevades) (2.4.5) |
| `dlc_click_minutes` | 10 | Kontrolli uuesti pärast DLC avamist Steamis (minutites) (2.4.5) |
| `dlc_price_hours` | 24 | Hoia puuduvate DLC-de hindu alles (tundides) (2.4.5) |
| `achs_on` | sees | Leht „Rühmad“ saavutuste aknas (2.5.9) |
| `achs_run` | sees | Automaatkäitus peab eesmärkidest kinni (2.5.9) |
| `achs_goal` | 100 | Eesmärk rühma kohta (%) (2.5.9) |
| `achs_goal_dlc` | 100 | Eesmärk DLC-rühma kohta (%) (2.5.9) |
| `achs_pick` | common | Millised alla 100% puhul enne tulevad: `common` = Levinuimad enne (soovitatav), `rare` = Haruldaseimad enne, `order` = Mängu enda järjekorras, `random` = Juhuslikult (2.5.9) |
| `achs_sort` | steam | Rühmade järjekord: `steam` = Nagu Steamis, `name` = Nime järgi, `least` = Väikseim edenemine enne, `most` = Suurim edenemine enne, `size` = Suurim rühm enne (2.5.9) |
| `achs_show` | kõik | Alguses näidatavad rühmad: `all` = Kõik rühmad, `open` = Veel teha, `done` = Eesmärgil, `closed` = Kättesaamatu (2.5.9) |
| `achs_single` | sees | Ka mängudele, millel on ainult üks rühm (2.5.9) |
| `achs_column` | sees | Veerg „Rühm“ saavutuste loendis (2.5.9) |
| `achs_english` | väljas | Rühmade nimed inglise keeles (2.5.9) |
| `pause_when_playing` / `pause_ignore` | sees / tühi | paus, kui te mängite |
| `limit_watch` | sees | Anna teada, kui käivitan mängu ise ja kõik Steami kohad on täis (1.9.9) |
| `limit_watch_action` | `room` | Mis siis juhtub: `tell` = Anna ainult teada / `room` = Anna teada ja üks idlev mäng teeb ruumi |
| `limit_watch_pick` | `most_left` | Milline mäng ruumi teeb: `most_left` = Sihist kõige kaugemal / `least_left` = Sihile kõige lähemal / `newest` = Viimasena käivitatud / `longest_run` = Kõige kauem käinud |
| `limit_watch_total` | 32 | Loeb täis olevaks, kui mänge on rohkem kui (1–32) |
| `limit_watch_seconds` | 5 | Kontrolli iga (sekundi järel) |
| `limit_watch_after_seconds` | 0 | Alles siis, kui minu mäng on käinud (sekundites) |
| `limit_watch_repeat_minutes` | 0 | Meenuta iga (minuti järel, 0 = üks kord mängu kohta) |
| `limit_watch_desktop` | sees | Teavitus selles arvutis |
| `limit_watch_phone` | sees | Teade telefonirakenduses |
| `limit_watch_room_default` | sees | Ühekordne üleminek väärtusele `room` (2.1.7) on tehtud |
| `other_device_enabled` / `other_device_action` / `other_device_modes` | sees / `pause` (`notify`) / `playtime, achievements, cards` | Mängimine teises seadmes |
| `other_device_check_seconds` / `other_device_resume_minutes` / `other_device_error_minutes` | 60 / 2 / 15 | Sekundeid kahe kontrolli vahel / Minuteid ooteaega pärast mängu lõppu / Jätka pärast nii mitut vastuseta minutit (0 = oota edasi) |
| `other_device_devices` / `other_device_profile` / `other_device_nonsteam` / `other_device_skip_devices` | sees / sees / väljas / tühi | Küsi minu sisselogitud Steami seadmeid (Steami sisselogimine) / Küsi Steami profiililt (Web API võti) / Arvesta ka Steami-väliseid mänge (ainult seadmete loend) / Seadmed, mis ei loe |
| `rank_card` | sees | Näita statistikalehel kohaküti jaotist (1.9.5) |
| `rank_cards_first` | sees | Näita kohaküti kohal arvukaarte (3.0.1) |
| `rank_view` | `all` | Pöördloendus ja eesmärgid: `all` = Kõik / `paid` = Ainult tasulised mängud / `known` = Steam arvestab (2.4.9) |
| `rank_table` | sees | Näita tabelit „kõik / ainult tasulised mängud“ (2.4.9) |
| `rank_goal_mode` | `list` | Eesmärgid: `list` = loendist / `step` = iga nii mitme tunni järel |
| `rank_goals` | `10000; 20000; 50000; 100000; 250000; 500000; 1000000` | Eesmärkide loend. Semikoolonitega eraldatult, sobib ka 50k. Nimi teeb sellest rivaali: Friend = 40k. Rivaalid kehtivad mõlemas režiimis. |
| `rank_step_hours` | 2000 | Eesmärk iga … tunni järel |
| `rank_step_rows` | 5 | Mitu neist näidata |
| `rank_far_goal` | 100000 | Teine eesmärk selle kõrval, tundides (0–100000000). Kauge eesmärk oma pöördloendusega, järgmise sammu oma kõrval. 0 lülitab selle välja; kui see on täis, siis see kaob. |
| `rank_stripes` | `rows` | Varjuta kohtade ja eesmärkide loend: `rows` = iga teine rida / `columns` = iga teine veerg / `both` = read ja veerud / `off` = üldse mitte (3.0.1) |
| `rank_clock` | `seconds` | Pöördloendus: `seconds` = sekundi täpsusega / `minutes` = minuti täpsusega / `days` = päevades |
| `rank_titles` | sees | Näita minu astme tiitlit |
| `rank_decimals` | 3 | Kogu mänguaja kümnendkohad (0–20). Suure arvu jaoks statistikalehel ja telefonirakenduses; väikesed kaardid jäävad lühikeseks. Steam ise arvestab ainult minuteid, programm arvestab kõike otse täpsemalt. Selle kell lõpeb nanosekunditega: ps, fs ja kõik allpool on puhas ilu. |
| `rank_split` | sees | Alates 4 kümnendkohast jagatuna tundideks, minutiteks, sekunditeks, millisekunditeks ja nii edasi |
| `rank_live_rate` | 10 | Uuendusi sekundis, kui aeg on osadeks jagatud (1–30) |
| `rank_days` | `total` | Arvuta kogu mänguaeg selle all päevadeks: `total` = Päevad kümnendkohaga (730,4 päeva) / `split` = Päevad, tunnid, minutid ja sekundid / `off` = Väljas |
| `rank_pace` | `auto` | Tempo: `auto` = automaatne / `measured` = rakenduse mõõdetud / `two_weeks` = Steami viimased kaks nädalat / `plan` = parim juhtum (kõik kohad ööpäev läbi) |
| `rank_window_days` | 7 | Mõõda viimase … päeva põhjal |
| `rank_min_hours` | 12 | Usalda mõõtmist pärast … tundi |
| `rank_history_days` | 0 | Hoia mõõdetud ajalugu … päeva. 0 = igavesti. Ajalugu on üks arv tunnis, hiljem üks päevas. |
| `rank_count_free` | sees | Arvesta tasuta mänge |
| `rank_count_apps` | sees | Arvesta programme |
| `rank_count_tools` | sees | Arvesta tööriistu (4.0.6) |
| `rank_count_family` | väljas | Arvesta perest laenatud mänge |
| `rank_paid_unsold` | väljas | Arvesta enam mitte müüdavad mängud tasulisteks (2.4.9) |
| `rank_ladder` | väljas | Küsi Steam Ladderilt minu kohta. Saadab saidile steamladder.com teie Steam ID ja võtme, muud mitte. Kõik ülalolev töötab ka ilma selleta. (2.1.2) |
| `ladder_key` | `""` | Steam Ladderi võti. Pärineb teie kontolt saidil steamladder.com. See salvestatakse krüptitult. |
| `rank_ladder_area` | `country` | Näita rivaale piirkonnast: `country` = minu riik / `region` = minu piirkond (3.0.0) / `world` = kogu maailm |
| `rank_ladder_minutes` | 10 | Laadi Steam Ladderi arvud uuesti iga … minuti järel. 0 = ainult nupuga. (3.0.0) |
| `rank_ladder_rows` | 5 | Mitu rivaali näidata |
| `rank_ladder_patron` | väljas | Toetan Steam Ladderit Patreonis. Steam Ladder uuendab siis teie profiili iga tund ise. Rakendus seda enam ei käivita, see laadib ainult arvud. (4.0.7) |
| `rank_ladder_refresh` | sees | Lase Steam Ladderil enne küsimist minu profiil uuesti lugeda. Ilma selleta võib teie koht põhineda vanadel tundidel. Kõige rohkem iga 4 tunni järel. (2.9.2) |
| `rank_ladder_refresh_hours` | 4 | Lase minu tunnid uuesti lugeda iga … tunni järel. Kindlatel aegadel, südaööst loetuna. 4 = kell 0, 4, 8, 12, 16 ja 20. Kui Steam Ladder keeldub, proovib rakendus iga minuti järel uuesti. (3.0.0) |
| `rank_places` | sees | Näita järgmisi kohti, ka kaugel esisajast allpool (2.9.2) |
| `rank_place_rows` | 5 | Mitu järgmist kohta näidata (2.9.2) |
| `rank_place_step` | 0 | Sammud kohtade vahel. 1 = iga koht eraldi. 0 = automaatne: ümmargused arvud, mis teie kohaga sobivad. (2.9.2) |
| `rank_place_since` | `day` | Võrdle minu kohta: `day` = eelmise päevaga, `week` = nädala taguse ajaga, `month` = kuu taguse ajaga, `start` = kõige esimese vaatamisega (2.9.2) |
| `party_on` | sees | Tähista, kui kogu mänguaeg jõuab eesmärgini (3.0.7) |
| `party_goals` | `20000` | Tähistatavad eesmärgid. Eraldage need märgiga ; ja andke soovi korral nimi: 20k; Halfway = 50000 (3.0.7) |
| `party_source` | `own` | Tähista: `own` = ainult need eesmärgid / `countdown` = pöördloenduse eesmärgid / `both` = mõlemad (3.0.7) |
| `party_view` | `all` | Kogusumma, mis loeb: `all` = Kõik / `paid` = Ainult tasulised mängud / `known` = Steam arvestab (3.0.7) |
| `party_late_days` | 7 | Tee pidu tagantjärele kuni … päeva hiljem. Eesmärkidele, mis ületati enne, kui rakendus jõudis neid tähistada. 0 = mitte kunagi. (3.0.7) |
| `party_show` | `note` | Arvutis: `note` = väike märge nupuga / `open` = pilt kohe, kui aken on esiplaanil / `off` = mitte midagi, ainult rida statistikas (3.0.7) |
| `party_animate` | sees | Lase veidi konfetit langeda (3.0.7) |
| `party_wait_play` | sees | Oota, kuni ma ise mängin (3.0.7) |
| `party_quiet` | sees | Oota vaiksel ajal (3.0.7) |
| `party_quiet_from` | 22 | Vaikne alates (tund) (3.0.7) |
| `party_quiet_to` | 8 | Vaikne kuni (tund) (3.0.7) |
| `party_phone` | sees | Anna teada ka telefonirakendusele (3.0.7) |
| `party_humor` | sees | Üks kuiv lause arvu all (3.0.7) |
| `party_pic_form` | `wide` | Vorming: `wide` = lai (1920 × 1080) / `square` = ruut (1080 × 1080) / `story` = püsti (1080 × 1920) (3.0.7) |
| `party_pic_look` | `auto` | Värvid: `auto` = nagu aken / `dark` = tume / `light` = hele (3.0.7) |
| `party_pic_name` | – | Nimi pildil. Jätke tühjaks, kui tahate nimeta pilti. (3.0.7) |
| `party_pic_date` | sees | Kuupäev pildil (3.0.7) |
| `party_pic_days` | sees | Katkestuseta päevad pildil (3.0.7) |
| `party_pic_games` | sees | Mängude arv pildil (3.0.7) |

## Saavutused
| Võti | Vaikimisi | Tähendus |
|---|---|---|
| `achievements_max_parallel` | 1 | mänge korraga |
| `achievements_max` | 0 | kõige rohkem mängu kohta, 0 = kõik |
| `achievements_delay_seconds` / `achievements_delay_max_seconds` | 0 / 0 | paus saavutuste vahel |
| `achievements_natural` | väljas | levinud enne |
| `ach_pace_mode` | `manual` | Järjekord ja pausid: `manual` = Käsitsi (oma paus sekundites) / `global` = Ülemaailmsete avamismäärade järgi / `friend` = Nagu sõbra avalikus profiilis |
| `ach_pace_basis` | `game` | Aeg määratakse kujul `game` = tunde mängu kohta / `achievement` = keskmiselt minuteid saavutuse kohta |
| `ach_pace_hours` | 10 | Tunde mängu kõigi saavutuste jaoks |
| `ach_pace_minutes` | 15 | Minuteid saavutuse kohta (keskmiselt) |
| `ach_pace_even_share` | 25 | Ühtlaselt jaotatud aja osa (%) |
| `ach_pace_jitter` | 30 | Iga pausi juhuslik kõikumine (± %) |
| `ach_pace_min_gap_seconds` | 20 | Lühim paus (sekundites) |
| `ach_pace_max_gap_minutes` | 180 | Pikim paus (minutites, 0 = piiranguta) |
| `ach_pace_first_delay_minutes` | 5 | Oota enne esimest saavutust (minutites) |
| `ach_pace_friend` | – | Sõber (SteamID64, profiili link või kohandatud nimi) |
| `ach_pace_friend_speed` | 1 | Kiirus (2 = sõbrast kaks korda kiirem) |
| `ach_pace_missing` | `global` | Saavutused, mida sõbral pole: `global` = ava pärast ülemaailmse määra järgi / `blend` = ava vahepeal, kuhu need ülemaailmse määra järgi sobivad / `skip` = jäta lukku |
| `ach_pace_fallback` | `global` | Kui profiil mängu kohta midagi ei näita: `global` = kasuta ülemaailmseid avamismäärasid / `skip` = jäta mäng rahule |
| `ach_pace_more` | – | Veel profiile (komadega eraldatult) (2.5.4) |
| `ach_pace_pick` | `first` | Mitme profiili korral: `first` = võta esimene sobiv / `most` = võta see, millel on enim saavutusi (2.5.4) |
| `ach_pace_take` | `both` | Võta profiilist: `both` = järjekord ja pausid / `order` = ainult järjekord (2.5.4) |
| `ach_pace_stretch` | `speed` | Ühe mängu kestus: `speed` = nagu profiilis, kiirusega muudetud / `total` = venita või lühenda allpool määratud ajale (2.5.4) |
| `ach_pace_min_cover` | 20 | Saavutusi, millel peab profiilis avamisaeg olema (%, 0 = pole oluline) (2.5.4) |
| `ach_pace_max_bulk` | 50 | Jäta profiil vahele, kui ühel hetkel tuli rohkem kui (%, 100 = mitte kunagi) (2.5.4) |
| `ach_pace_keep_days` | 30 | Hoia malle (päevades, 0 = küsi iga kord Steamilt) (2.5.4) |
| `ach_pace_night` | väljas | Ära ava öösel midagi (2.5.4) |
| `ach_pace_night_from` | 23 | Vaikne alates (tund) (2.5.4) |
| `ach_pace_night_to` | 7 | Vaikne kuni (tund) (2.5.4) |
| `ach_pace_night_spread` | 45 | Jätka juhuslikult kuni … minutit pärast ööd (2.5.4) |
| `ach_pace_games` | – | Oma profiil selle mängu jaoks (2.5.4) |
| `ach_fast_*` | `effort`, 0, 0, 0 … | Kiireimad 100%: järjekord (`effort`, `rarest`, `open`, `progress`, `hours`), enim avamata saavutusi, madalaim määr, väikseim edenemine, millised mängud jäetakse välja, haruldaste kaal |
| `ach_rates_days`, `ach_scan_parallel`, `ach_scan_delay_ms` | 30, 4, 200 | Kui kaua ülemaailmsed määrad värsked püsivad, mitut mängu korraga loetakse, paus kahe päringu vahel |
| `ach_guide_*` | `steam` | Juhendite otsing: sait (`steam`, `google`, `duckduckgo`, `bing`, `youtube`, `custom`), oma aadress, lisasõnad, täpne fraas, järjestus Steamis |
| `ach_chart_*` | 90, `day`, `auto` | Diagramm: ajavahemik päevades (0 = kõik), tulp ühiku `day`/`week`/`month`/`year` kohta, allikas, logaritmiline skaala, jooksev summa |
| `ach_count_library` | sees | loe iga teegi saavutust |
| `ach_count_steam` | sees | loe nagu Steami profiil (1.0.9) |
| `ach_table_on` | sees | Näita vahekaardil Saavutused tabelit „teek, tasuta paketid, kogu Steam“ (2.2.1) |
| `ach_table_games` | sees | Veerg mängude arvuga (2.2.1) |
| `ach_table_have` | sees | Veerg sellega, mis teil juba on (2.2.1) |
| `ach_table_gone` | väljas | Arvesta ka mänge, mida enam ei müüda (2.2.1) |
| `ach_table_only_games` | väljas | „Iga mäng Steamis“: ainult päris mängud, ilma demode ja tarkvarata (2.2.1) |
| `perfect_on` | `true` | Jälgi mänge, mis on 100% (3.2.0) |
| `perfect_hours` | `12` | Vaata iga (tunni järel) (1–168) (3.2.0) |
| `perfect_tell` | `["new", "gone"]` | Anna teada: `new` Lisati uusi saavutusi / `gone` Saavutused lähtestati / `back` Mäng on jälle 100% (3.2.0) |
| `perfect_min` | `1` | Teata alates nii mitmest uuest saavutusest (1–100) (3.2.0) |
| `perfect_again` | `"run"` | Millal saavutuste režiim uued avab: `run` Järgmine kord, kui see käib / `wait` Alles mõne päeva pärast / `hand` Ainult kui mina ütlen (3.2.0) |
| `perfect_wait_days` | `7` | Oota nii mitu päeva (1–90) (3.2.0) |
| `perfect_family` | `false` | Ka Steami perest laenatud mängud (3.2.0) |
| `perfect_keep_days` | `365` | Hoia loendis mänge, mis on jälle 100% (päevades) (0–3650) (3.2.0) |
| `perfect_desktop` | `true` | Teade selles arvutis (3.2.0) |
| `perfect_phone` | `true` | Teade telefonis (3.2.0) |
| `catalog_cache` | väljas | hoia vahemälus vastuseid iga Steami rakenduse kohta, mitte ainult teie teegi kohta (1.1.9) |
| `cache_dir` | tühi | oma kaust kõigile vahemäludele; tühi = `<data folder>\cache` (1.1.9) |
| `log_dir` | tühi | oma kaust logifailidele; tühi = andmekaust (1.8.3) |
| `move_compare` | `content` | kuidas teisaldatud koopiat võrreldakse: `content` või `size` (1.8.3) |
| `move_originals` | `delete` | originaalid pärast teisaldamist: `delete` või `keep` (1.8.3) |
| `connect_settings` | `old` | kelle sätted kehtivad vana kausta ühendamisel: `old` (kausta omad) või `new` (selle arvuti omad) (2.1.5) |
| `achievements_order` | `progress` | järjekord |

## Tasuta paketid
| Võti | Vaikimisi | Tähendus |
|---|---|---|
| `free_include_games` / `_demos` / `_dlc` / `_software` / `_soundtracks` / `_mods` | sees/väljas/sees/sees/väljas/väljas | liigid |
| `free_only_achievements` / `free_only_trading_cards` | sees / väljas | omadused |
| `free_skip_owned` / `free_owned_from_steam` / `free_precheck` / `free_skip_ignored` | sees | kontrollid enne lunastamist |
| `free_only_wishlist` / `free_only_promos` | väljas | kitsenda valikut |
| `free_reload_search` / `free_reload_details` / `free_reload_auto_skips` / `free_reload_manual_skips` | sees / sees / sees / väljas | 🔄 uuesti laadimise dialoog: mis tühjendatakse (viimane valik jäetakse meelde) |
| `free_window_limit` / `free_window_minutes` / `free_cooldown_minutes` | 30 / 90 / 91 | Steami aktiveerimiste piirang |
| `free_random_checks` | 2 | juhuslikud paketid, mis pärast keeldumist otsustavad, 0 = kuni üks õnnestub |
| `free_request_delay` | 1.5 | sekundeid päringute vahel |
| `free_include_playtests` / `free_playtest_request` | väljas / väljas | mängutestid liigina; küsi juurdepääsu suletutele |
| `free_min_rating` / `free_min_reviews` / `free_keep_unrated` / `free_rating_from_base` | 0 / 0 / väljas / sees | väikseim hinnang %, väikseim arvustuste arv, hoia arvustusteta mängud alles, kasuta põhimängu hinnangut |
| `free_tags_include` / `free_tags_exclude` / `free_tags_mode` | – / – / mis tahes | soovitud Steami siltide ID-d / soovimatud; `any` või `all` neist |
| `free_languages` / `free_languages_mode` / `free_language_audio` / `free_keep_unknown` | – / mis tahes / väljas / sees | Steami keelte numbrid; `any` või `all`, ainult täisheliga, hoia andmeteta mängud alles |
| `free_pause_when_playing` / `free_pause_resume_minutes` | sees / 0 | lunastamine pausile, kui te mängite; lisaminuteid pärast mängu sulgemist |
| `free_watch_hours` / `free_watch_claim` | 0 / sees | valvur |
| `free_live` / `free_live_minutes` | sees / 5 | loe Steami muudatuste loendit; minuteid kahe vaatamise vahel (1–1440) |
| `free_live_first` / `free_live_tell` | kõik / kõik | mis läheb ettepoole / millest teatatakse: `all`, `timed` (ainult lõppkuupäevaga), `off` |
| `free_live_claim` | väljas | lisa leiud kohe, ka siis, kui tasuta paketid ei käi |
| `free_live_unreleased` / `free_live_recheck_hours` / `free_live_keep_days` | sees / 6 / 30 | jäta meelde paketid, mis pole veel väljas; vaata neid uuesti iga … tunni järel; unusta leid … päeva pärast |
| `free_live_catalog` | sees | kirjuta muutunud mängud Steami kataloogi (vajab `catalog_cache`) |
| `free_dlc` | sees | Otsi iga mängu tasuta DLC-sid (2.4.6) |
| `free_dlc_own` | sees | Ka mängud, mis teil juba on (2.4.6) |
| `free_dlc_first` | uus | Järjekorra ette: `new` = Äsja lisatud mängude DLC-d, `all` = Kõik tasuta DLC-d, `off` = Mitte ühtegi, hoia loendi järjekorda (2.4.6) |
| `free_dlc_claim` | uus | Lisa ilma „Käivitamiseta“: `new` = Kohe pärast nende mängu lisamist, `all` = Kõik, `off` = Mitte kunagi, ainult tasuta pakettide käimise ajal (2.4.6) |
| `free_dlc_always` | sees | Ka siis, kui DLC-d on ülal välja lülitatud (2.4.6) |
| `free_dlc_steam` | väljas | Ava Steamis DLC-d, mida saab lisada ainult Steam ise (2.4.6) |
| `free_dlc_tell` | sees | Anna teada, kui mõni leiti (2.4.6) |
| `free_dlc_days` | 14 | Vaata mängu uuesti pärast (päevades) (2.4.6) |
| `free_dlc_pause_ms` | 1000 | Paus kahe päringu vahel (ms) (2.4.6) |
| `pipeline_loop` | sees | lõputu kordus: järgmised paketid pärast puhkeaega (muud töövoo sammud eemaldati versioonis 1.0.5) |

## Tööriistad
| Võti | Vaikimisi | Tähendus |
|---|---|---|
| `cards_parallel` / `cards_check_minutes` | 4 / 20 | kogumiskaardid |
| `cards_order` | fewest_drops | Järjekord: `fewest_drops` vähim kaardilangusi enne, `most_drops` enim kaardilangusi enne, `least_played` vähim mängitud enne, `most_played` enim mängitud enne, `name` nime järgi, `appid` AppID järgi, `random` juhuslik (1.6.1) |
| `cards_warmup_hours` / `cards_warmup_parallel` | 0 / 20 | Soojendus: käita enne koos mänge, millel on vähem tunde kui see (0 = väljas) / Korraga mänge soojenduse ajal (1.6.1) |
| `cards_mode` | `sweep` | Kogumiskaardid – Kuidas: `sweep` = Ühe hooga (soovitatav) / `all` = Kõik korraga / `own` = Minu enda arvud (3.0.4) |
| `cards_sweep_hours` | 3.0 | Kogumiskaardid – Mitu tundi mäng enne vajab (3.0.4) |
| `cards_quick_minutes` | 5 | Kogumiskaardid – Otsi uusi kaarte iga (minuti tagant) (3.0.4) |
| `cards_skip_hours` | 6.0 | Kogumiskaardid – Mitu tundi ilma kaardita, enne kui teised ette lähevad (3.0.4) |
| `cards_hold_others` | sees | Kogumiskaardid – Peata seniks Mänguaeg ja Saavutused (3.0.4) |
| `cards_tell` | `card` | Kogumiskaardid – Teade telefonile: `card` = iga kaardi kohta / `game` = iga lõpetatud mängu kohta / `end` = ainult siis, kui kõik on valmis / `off` = mitte kunagi (3.0.4) |
| `cw_on` | väljas | Kaardivalvur – Otsi avatud kogumiskaarte ise (3.3.1) |
| `cw_hours` | 12 | Kaardivalvur – Vaata iga (tunni tagant) [1–168] (3.3.1) |
| `cw_do` | `start` | Kaardivalvur – Kui kaarte on avatud: `start` = Kogu need / `tell` = Anna ainult teada (3.3.1) |
| `cw_which` | `all` | Kaardivalvur – Millised kaardid loevad: `all` = Kõik avatud kaardid / `new` = Ainult pärast viimast vaatamist lisandunud kaardid (3.3.1) |
| `cw_only` | väljas | Kaardivalvur – Kogu ainult uute kaartidega mängudest (3.3.1) |
| `cw_min` | 1 | Kaardivalvur – Alusta alles nii mitmest avatud kaardist [1–100] (3.3.1) |
| `cw_busy` | `now` | Kaardivalvur – Kui mänguaeg või saavutused käivad: `now` = Käivita kaardid sellegipoolest / `wait` = Oota, kuni need on lõpetanud (3.3.1) |
| `cw_refund` | sees | Kaardivalvur – Jäta rahule mängud, mida saab veel tagastada (3.3.1) |
| `cw_desktop` | sees | Kaardivalvur – Teade selles arvutis (3.3.1) |
| `cw_phone` | sees | Kaardivalvur – Teade telefonis (3.3.1) |
| `market_sell_enabled` | väljas | Luba müümine (alati eelvaate ja küsimusega) (1.6.1) |
| `market_strategy` | madalaim | Hinnareegel: `lowest` sama mis odavaim pakkumine, `undercut` natuke alla odavaima pakkumise, `median` viimaste müükide mediaan, `higher` suurem väärtus pakkumisest ja mediaanist (1.6.1) |
| `market_undercut` | 1 | Paku alla (sentides) (1.6.1) |
| `market_adjust_percent` | 0 | Tõsta või langeta hinda (%) (1.6.1) |
| `market_min_price` | 0.05 | Madalaim hind, mida ostja maksab (1.6.1) |
| `market_review_above` | 2 | Üle selle hinna ainult üks korraga (0 = väljas) (1.6.1) |
| `market_keep_copies` | 1 | Igast esemest alles jäävad eksemplarid (1.6.1) |
| `market_keep_foil` | sees | Ära müü kunagi läikivaid kaarte (1.6.1) |
| `market_kinds` | kaart | „Paku ise“ valib: `card` Kaart, `foil` Läikiv kaart, `booster` Kaardipakk, `background` Taust, `emoticon` Emotikon, `gems` Kalliskivid, `other` Muu (1.6.1) |
| `market_exclude` | "" | Ära müü kunagi nende mängude esemeid (AppID-d) (1.6.1) |
| `market_daily_items` | 50 | Tükke päevas kõige rohkem (0 = piiranguta) (1.6.1) |
| `market_daily_value` | 0 | Summa päevas kõige rohkem (0 = piiranguta) (1.6.1) |
| `market_price_pause` | 4 | Paus hindade vahel (sekundites) (1.6.1) |
| `market_sell_pause` | 10 | Paus müükide vahel (sekundites) (1.6.1) |
| `market_sell_block` | 0 | Pikem paus pärast nii mitut eset (0 = mitte kunagi) (3.2.5) |
| `market_sell_rest` | 5 | Selle pausi pikkus (minutites) (3.2.5) |
| `market_sell_waiting` | 0 | Oota, kui nii mitu pakkumist on kinnitamata (0 = ära kontrolli) (3.2.5) |
| `market_sell_order` | `list` | Müügi järjekord: `list` = nagu loendis, `dear` = kalleimad enne, `cheap` = odavaimad enne, `game` = mäng mängu haaval (3.2.5) |
| `market_backoff_minutes` | 5 | Oota pärast „liiga palju päringuid“ (minutites) (1.6.1) |
| `market_price_hours` | 12 | Kasuta hinda (tundides) (1.6.1) |
| `market_currency` | 3 | Valuuta, kuni rahakott pole teada (1.6.1) |
| `market_destroy_enabled` | väljas | Luba kalliskivid, märgid ja kaardipakid (ei saa tagasi võtta) (1.6.1) |
| `market_orders_with_prices` | väljas | „Too hinnad“ küsib ka kõrgeimat ostupakkumist (1.8.9) |
| `market_order_min_percent` | 70 | Müü ostupakkumisele ainult alates sellest osast odavaimast pakkumisest (%, 0 = alati) (1.8.9) |
| `market_order_levels` | 1 | Mitut ostupakkumiste hinnaastet kasutada (1.8.9) |
| `market_reprice_raise` | sees | Uued hinnad võivad olla ka kõrgemad (1.8.9) |
| `market_reprice_max_drop` | 50 | Ära langeta hinda kunagi rohkem kui (%) (1.8.9) |
| `market_reprice_min_change` | 1 | Jäta väiksemad hinnamuutused rahule (sentides) (1.8.9) |
| `market_reprice_min_days` | 0 | Ainult pakkumised, mis on vähemalt nii mitu päeva vanad (1.8.9) |
| `market_booster_keep` | 0 | Iga mängu kaardipakid, mis jäävad avamata (1.8.9) |
| `market_booster_gems_keep` | 0 | Kalliskivid, mis jäävad alles (1.8.9) |
| `market_booster_untradable` | väljas | Kasuta ka kalliskive, millest tuleb mittevahetatav pakk (1.8.9) |
| `market_booster_max` | 10 | Korraga valmistatavaid kaardipakke kõige rohkem (0 = piiranguta) (1.8.9) |
| `market_trade_bot` | sees | Näita vahetusboti juures olevaid puuduvaid kaarte (SteamCardExchange) (1.9.1) |
| `market_trade_filter` | kõik | Märkide loend näitab: `all` kõik märgid, `some` ainult need, mille kaarte vahetusbotil on, `complete` ainult siis, kui vahetusbotil on kõik puuduvad kaardid (1.9.1) |
| `market_trade_max_missing` | 0 | Selle filtriga: puuduvaid kaarte kõige rohkem (0 = mis tahes) (1.9.1) |
| `market_trade_max_credits` | 0 | Selle filtriga: kaardi kohta krediite kõige rohkem (0 = mis tahes) (1.9.1) |
| `market_trade_auto` | väljas | Küsi vahetusbotilt iga kord, kui märgid laaditakse (1.9.1) |
| `market_trade_details` | sees | „Puuduvad kaardid“ loeb ka vahetusboti lehte selle mängu kohta (1.9.1) |
| `market_trade_hours` | 6 | Kasuta vahetusboti laoseisu (tundides) (1.9.1) |
| `inventory_filter` | {} | Filter (1.9.3) |
| `inventory_protect` | [] | Kaitse / vabasta (1.9.3) |
| `inventory_kinds` | card, foil, booster, background, emoticon, other | „Müü kõik“ hõlmab (1.9.3) |
| `inventory_keep_copies` | 0 | Igast esemest alles jäävad eksemplarid (1.9.3) |
| `inventory_keep_foil` | väljas | Ära müü kunagi läikivaid kaarte (1.9.3) |
| `inventory_min_price` | 0.03 | Madalaim hind, mida ostja maksab (1.9.3) |
| `inventory_review_above` | 2.0 | Üle selle hinna ainult üks korraga (0 = väljas) (1.9.3) |
| `inventory_daily_items` | 0 | Tükke päevas kõige rohkem (0 = piiranguta) (1.9.3) |
| `inventory_daily_value` | 0.0 | Summa päevas kõige rohkem (0 = piiranguta) (1.9.3) |
| `inventory_fresh_hours` | 6 | Küsi enne müüki uuesti hindu, mis on vanemad kui (tundides) (1.9.3) |
| `inventory_autoload` | sees | Laadi inventar, kui see leht avatakse (1.9.3) |
| `inventory_autoprice` | väljas | Too hinnad kohe pärast laadimist (1.9.3) |
| `inventory_skip_games` | "" | Ära laadi nende mängude inventare (AppID-d) (1.9.3) |
| `inventory_load_pause` | 3.0 | Paus kahe inventari vahel (sekundites) (1.9.3) |
| `inventory_double` | market | Topeltklõps (1.9.3) |
| `inventory_columns` | name, game, kind, count, net, total, state | Veerud (1.9.3) |
| `inventory_old_prices` | sees | Näita vanu hindu (hallilt) edasi, kuni uued on olemas (2.3.8) |
| `inventory_worth` | sees | Pane kord päevas kirja, mida inventar väärt on (2.3.8) |
| `inventory_history_auto` | väljas | Laadi hinnaajalugu koos hindadega (veel üks päring eseme kohta) (2.3.8) |
| `inventory_update_days` | 1 | Minu esemed (sisu ja hinnad) (2.4.4) |
| `inventory_history_hours` | 168 | Küsi hinnaajalugu uuesti pärast (tundides) (2.3.8) |
| `inventory_history_days` | 0 | Ajaloo päevi eseme kohta alles hoida (0 = kõik) (2.3.8) |
| `inventory_log_keep` | väljas | Kui kaua seda hoida (2.4.0) |
| `inventory_log_own_days` | 60 | Oma päevade arv (vanemad kirjed kustutatakse) (2.4.0) |
| `inventory_log_counts` | sees | Pane kirja, kui tükkide arv muutub (2.4.0) |
| `inventory_log_prices` | sees | Pane kirja, kui hind muutub (2.4.0) |
| `inventory_log_step` | muuda | Kui täpselt hindu jälgida (2.4.0) |
| `inventory_log_auto_hours` | 24 | Loe inventari ise iga … tunni tagant (0 = ainult siis, kui vajutate „Laadi“) (2.4.0) |
| `inventory_log_auto_prices` | väljas | Küsi siis ka hindu (üks päring eseme kohta) (2.4.0) |
| `inventory_log_items` | {} | Hoia seda eset (2.4.0) |
| `wishlist_check_hours` / `wishlist_min_discount` / `wishlist_max_price` / `wishlist_country` | 0 / 50 / 0 / auto | pakkumiste alarm |
| `wp_scope` | `all` | Soovinimekiri ja pakkumiste alarm – Anna teada: `all` = soovinimekirja kõigist mängudest / `own` = ainult oma soovihinnaga mängudest (3.3.3) |
| `wp_low` | `off` | Soovinimekiri ja pakkumiste alarm – Kõik mängud: ka madalaima hinna juures: `off` = ei / `match` = kui see on käes / `new` = ainult siis, kui see lüüakse alla (3.3.3) |
| `wp_ends` | 0 | Soovinimekiri ja pakkumiste alarm – Tuleta meelde … tundi enne pakkumise lõppu (0 = ei) [0–168] (3.3.3) |
| `wp_desktop` | sees | Soovinimekiri ja pakkumiste alarm – Teade selles arvutis (3.3.3) |
| `wp_phone` | sees | Soovinimekiri ja pakkumiste alarm – Teade telefonis (3.3.3) |
| `savegame_dir` / `savegame_keep` | andmekaust / 10 | salvestused |
| `asv_on` | väljas | Varunda salvestused automaatselt – Varunda pärast mängimist (3.3.4) |
| `asv_keep` | 5 | Varunda salvestused automaatselt – Automaatseid varukoopiaid mängu kohta (0 = kõik) [0–999] (3.3.4) |
| `asv_scope` | `all` | Varunda salvestused automaatselt – Millised mängud: `all` = Kõik, mida mängin / `only` = Ainult loendis olevad / `except` = Kõik peale loendis olevate (3.3.4) |
| `asv_games` | `[]` | Varunda salvestused automaatselt – Mängude loend (AppID-d) (3.3.4) |
| `asv_wait` | 20 | Varunda salvestused automaatselt – Ooteaeg sekundites pärast mängu lõppu [5–600] (3.3.4) |
| `asv_start` | väljas | Varunda salvestused automaatselt – Varunda ka mängu alguses (3.3.4) |
| `asv_every` | 0 | Varunda salvestused automaatselt – Ka mängimise ajal iga … minuti järel (0 = ei) [0–240] (3.3.4) |
| `asv_min` | 0 | Varunda salvestused automaatselt – Alles pärast vähemalt … mänguminutit [0–120] (3.3.4) |
| `asv_days` | 0 | Varunda salvestused automaatselt – Kustuta automaatsed varukoopiad … päeva pärast (0 = mitte kunagi) [0–3650] (3.3.4) |
| `asv_max_mb` | 500 | Varunda salvestused automaatselt – Jäta välja mängud, mille salvestused on üle … MB [1–100000] (3.3.4) |
| `asv_total_mb` | 0 | Varunda salvestused automaatselt – Kõigi automaatsete varukoopiate ruum kokku MB-des (0 = piiranguta) [0–10000000] (3.3.4) |
| `asv_tell` | `trouble` | Varunda salvestused automaatselt – Teated automaatsete varukoopiate kohta: `trouble` = Ainult kui midagi läks valesti / `all` = Pärast iga varundamist / `none` = Mitte kunagi (3.3.4) |
| `asv_desktop` | sees | Varunda salvestused automaatselt – Teade selles arvutis (3.3.4) |
| `asv_phone` | sees | Varunda salvestused automaatselt – Teade telefonis (3.3.4) |
| `lv_on` | väljas | Steami tase – Vaata minu taset regulaarselt (3.3.5) |
| `lv_hours` | 12 | Steami tase – Vaata iga (tunni tagant) [1–168] (3.3.5) |
| `lv_goal` | `next` | Steami tase – Eesmärk: `next` = Järgmine tase / `ten` = Järgmine täiskümme (uus vitriin) / `own` = Minu enda valitud tase (3.3.5) |
| `lv_own` | 100 | Steami tase – Minu eesmärk: tase [1–5000] (3.3.5) |
| `lv_badge` | 5 | Steami tase – Valmista märke kuni selle tasemeni [1–5] (3.3.5) |
| `lv_foil` | väljas | Steami tase – Ka läikivad märgid (kallis) (3.3.5) |
| `lv_skip_drops` | sees | Steami tase – Jäta välja mängud, kust kaarte veel tasuta tuleb (3.3.5) |
| `lv_step` | 0 | Steami tase – Kõige rohkem ühe märgitaseme eest (0 = piiranguta) [0–1000] (3.3.5) |
| `lv_budget` | 0 | Steami tase – Kokku kõige rohkem (0 = piiranguta) [0–100000] (3.3.5) |
| `lv_sets` | 10 | Steami tase – Arvuta korraga välja nii mitu komplekti [1–200] (3.3.5) |
| `lv_tell` | `up` | Steami tase – Anna teada: `up` = Igal uuel tasemel / `goal` = Ainult kui minu enda eesmärk on käes / `none` = Mitte kunagi (3.3.5) |
| `lv_desktop` | sees | Steami tase – Teade selles arvutis (3.3.5) |
| `lv_phone` | sees | Steami tase – Teade telefonis (3.3.5) |
| `sc_on` | väljas | Steami kontroll – Kontrolli Steami regulaarselt (3.3.7) |
| `sc_tell` | `changed` | Steami kontroll – Anna teada: `changed` = Ainult kui Steam on midagi muutnud / `all` = Ka aegunud sisselogimise, vale võtme või rikke korral / `none` = Mitte kunagi (3.3.7) |
| `sc_hours` | 24 | Steami kontroll – Vaata iga (tunni tagant) [1–336] (3.3.7) |
| `sc_sure` | 2 | Steami kontroll – Teata alles pärast nii mitut vaatamist järjest [1–5] (3.3.7) |
| `sc_well` | sees | Steami kontroll – Ütle ka siis, kui see jälle töötab (3.3.7) |
| `sc_pause` | 1 | Steami kontroll – Paus kahe küsimuse vahel (sekundites) [0.5–30] (3.3.7) |
| `sc_slow` | 10 | Steami kontroll – Vastus loeb aeglaseks alates (sekundit, 0 = mitte kunagi) [0–60] (3.3.7) |
| `sc_probes` | `all` | Steami kontroll – Mida Steamilt küsida: `price` = Hinnad poes / `dlcs` = Mängu DLC-d (3.4.9) / `details` = Ühe mängu üksikasjad / `page` = Mängu poeleht / `search` = Tasuta mängude otsing / `tags` = Siltide nimed / `rare` = Kui haruldased on saavutused / `sets` = Saavutuste loend koos rühmadega / `news` = Mängu uudised / `players` = Kui paljud mängu mängivad (3.5.2) / `mods` = Töökoja modide versioonid (3.5.9) / `servers` = Steami serverite loend / `market` = Hinnad turul / `library` = Teie mängud ja nende tunnid / `counts` = Teie saavutused mängude kaupa / `trophies` = Kui haruldased on teie saavutused (3.4.3) / `level` = Teie tase ja märgid / `profile` = Teie profiil / `wishes` = Teie soovinimekiri / `friends` = Teie sõprade loend / `owned` = Mis teie kontole kuulub / `licences` = Teie litsentsid / `history` = Teie ostuajalugu / `cloud` = Failid Steami pilves (3.5.3) / `badges` = Teie märkide leht kaardilangustega / `inventory` = Teie inventar / `wallet` = Teie rahakoti valuuta ja tasud / `listings` = Teie pakkumised turul / `boosters` = Kaardipakkide valmistamise leht / `family` = Teie Steami pere / `devices` = Steami sisse logitud seadmed (3.3.7) |
| `sc_desktop` | sees | Steami kontroll – Teade selles arvutis (3.3.7) |
| `sc_phone` | sees | Steami kontroll – Teade telefonis (3.3.7) |
| `ssg_on` | väljas | Kopeeri ekraanipildid automaatselt – Kopeeri uued ekraanipildid ise (3.3.8) |
| `ssg_dir` | `""` | Kopeeri ekraanipildid automaatselt – Koopiate kaust. Tühi = „Steam-Screenshots“ teie piltide kaustas. Kui valite kausta, mida teie pilv sünkroonib, näiteks Proton Drive või OneDrive, jõuavad pildid sinna ise. (3.3.8) |
| `ssg_layout` | `game` | Kopeeri ekraanipildid automaatselt – Kuidas koopiad on järjestatud: `game` = Iga mängu jaoks oma kaust / `game_year` = Mäng, selles aasta / `year_game` = Aasta, selles mäng / `month` = Iga kuu jaoks oma kaust / `flat` = Kõik ühes kaustas (3.3.8) |
| `ssg_scope` | `all` | Kopeeri ekraanipildid automaatselt – Millised mängud: `all` = Kõik, mida mängin / `only` = Ainult loendis olevad / `except` = Kõik peale loendis olevate (3.3.8) |
| `ssg_games` | `[]` | Kopeeri ekraanipildid automaatselt – Mängude loend (AppID-d) (3.3.8) |
| `ssg_play` | sees | Kopeeri ekraanipildid automaatselt – Vaata, kui lõpetan mängimise (3.3.8) |
| `ssg_wait` | 10 | Kopeeri ekraanipildid automaatselt – Ooteaeg sekundites pärast mängu lõppu [5–600] (3.3.8) |
| `ssg_every` | 60 | Kopeeri ekraanipildid automaatselt – Vaata ka iga … minuti järel (0 = ei) [0–1440] (3.3.8) |
| `ssg_start` | sees | Kopeeri ekraanipildid automaatselt – Vaata ka pärast programmi käivitumist (3.3.8) |
| `ssg_past` | sees | Kopeeri ekraanipildid automaatselt – Kopeeri ka vanemad pildid (3.3.8) |
| `ssg_readable` | sees | Kopeeri ekraanipildid automaatselt – Nimeta failid mängu ja kuupäeva järgi (3.3.8) |
| `ssg_hidden` | väljas | Kopeeri ekraanipildid automaatselt – Kopeeri ka peidetud mängude pildid (3.3.8) |
| `ssg_accounts` | väljas | Kopeeri ekraanipildid automaatselt – Selle arvuti kõigi Steami kontode pildid (3.3.8) |
| `ssg_free_mb` | 1000 | Kopeeri ekraanipildid automaatselt – Jäta kettale vähemalt … MB vaba ruumi (0 = ära kontrolli) [0–1000000] (3.3.8) |
| `ssg_tell` | `trouble` | Kopeeri ekraanipildid automaatselt – Teated kopeeritud ekraanipiltide kohta: `trouble` = Ainult kui midagi läks valesti / `all` = Iga kord, kui midagi kopeeriti / `none` = Mitte kunagi (3.3.8) |
| `ssg_desktop` | sees | Kopeeri ekraanipildid automaatselt – Teade selles arvutis (3.3.8) |
| `ssg_phone` | sees | Kopeeri ekraanipildid automaatselt – Teade telefonis (3.3.8) |
| `room_on` | väljas | Ruumi tegemine täis ketastel – Jälgi kettaid ja anna teada, kui mõni on peaaegu täis (3.4.0) |
| `room_mode` | `gb` | Ruumi tegemine täis ketastel – Ketas loeb peaaegu täis olevaks: `gb` = alla kindla arvu GB / `percent` = alla kindla osa kettast (3.4.0) |
| `room_gb` | 50 | Ruumi tegemine täis ketastel – Anna teada, kui vaba on alla … GB [1–100000] (3.4.0) |
| `room_percent` | 10 | Ruumi tegemine täis ketastel – Anna teada, kui vaba on alla … protsendi [1–90] (3.4.0) |
| `room_goal` | 100 | Ruumi tegemine täis ketastel – Nii palju GB peaks lõpuks vaba olema [1–100000]. Programm märgib ainult nii palju mänge, kui selleks vaja on. Väikestel ketastel küsib see kõige rohkem 90 protsenti. (3.4.0) |
| `room_order` | `mix` | Ruumi tegemine täis ketastel – Paku enne: `mix` = Suured ja ammu mängimata / `old` = Kõige kauem mängimata / `size` = Suurimad / `hours` = Need, millel on vähim oma tunde (3.4.0) |
| `room_real` | sees | Ruumi tegemine täis ketastel – Arva enne minu idlemine maha. Maha saab arvata ainult käitusi, mille see programm on kirja pannud. Ilma selleta loeb eile idletud mäng eile mängituks. (3.4.0) |
| `room_rest` | 90 | Ruumi tegemine täis ketastel – Viimase … päeva jooksul päriselt mängitud mängud jäävad (0 = pole oluline) [0–3650] (3.4.0) |
| `room_fresh` | 14 | Ruumi tegemine täis ketastel – Proovimata mängud jäävad pärast installimist või värskendamist … päevaks [0–365] (3.4.0) |
| `room_hours` | 0 | Ruumi tegemine täis ketastel – Mängud, millel on … või rohkem oma tundi, jäävad (0 = pole oluline) [0–100000] (3.4.0) |
| `room_min_mb` | 1000 | Ruumi tegemine täis ketastel – Ära paku mänge, mis on alla … MB [0–1000000] (3.4.0) |
| `room_leftovers` | sees | Ruumi tegemine täis ketastel – Loe enne kokku, mille Steam unustas. Enam installimata mängude varjutajate vahemälu, Töökoja failid ja allalaadimised. Need lähevad jaotises „Jäägid“ prügikasti, siis peab vähem mänge minema. (3.4.0) |
| `room_never` | `[]` | Ruumi tegemine täis ketastel – Ära paku kunagi neid mänge. AppID-d, komadega eraldatult. Akna loendis ja telefonirakenduses on selleks nupp. (3.4.0) |
| `room_skip` | `""` | Ruumi tegemine täis ketastel – Jäta need kettad rahule. Näiteks D: või /media/games, mitu semikoolonitega eraldatult. (3.4.0) |
| `room_every` | 60 | Ruumi tegemine täis ketastel – Vaata iga … minuti järel [5–1440] (3.4.0) |
| `room_again` | 7 | Ruumi tegemine täis ketastel – Meenuta uuesti … päeva pärast (0 = ainult üks kord) [0–365] (3.4.0) |
| `room_desktop` | sees | Ruumi tegemine täis ketastel – Teade selles arvutis (3.4.0) |
| `room_phone` | sees | Ruumi tegemine täis ketastel – Teade telefonis (3.4.0) |
| `diary_on` | sees | Mängupäevik – Pea päevikut (3.4.1) |
| `diary_min` | 3 | Mängupäevik – Lühemad seansid ei loe (minutites) [0–120] (3.4.1) |
| `diary_gap` | 10 | Mängupäevik – Kuni … minuti pikkune paus on ikka sama seanss [0–240]. Taaskäivituse või krahhi jaoks. Pausi ennast mängimiseks ei loeta. (3.4.1) |
| `diary_break` | 0 | Mängupäevik – Tuleta pausi meelde … minuti pärast (0 = mitte kunagi) [0–1440] (3.4.1) |
| `diary_limit` | 0 | Mängupäevik – Anna teada, kui olen ühel päeval mänginud … minutit (0 = mitte kunagi) [0–1440] (3.4.1) |
| `diary_report` | `none` | Mängupäevik – Saada kokkuvõte: `none` = Mitte kunagi / `week` = Iga nädala esmaspäeval / `month` = Iga kuu esimesel päeval (3.4.1) |
| `diary_max` | 24 | Mängupäevik – Pikemad seansid ei loe (tundides) [0–168]. Keegi unustas mängu sulgeda. 0 = iga seanss loeb. (3.4.1) |
| `diary_day` | 0 | Mängupäevik – Päev algab kell … [0–12]. Arvuga 5 kuulub kella neljani mängitud öö eelmise õhtu juurde. (3.4.1) |
| `diary_never` | `[]` | Mängupäevik – Päevikust välja. AppID-d, komadega eraldatud: näiteks Steami programmid, mis käivad terve päeva. (3.4.1) |
| `diary_keep` | 0 | Mängupäevik – Unusta seansid … päeva pärast [0–36500]. 0 = hoia alatiseks alles. Mis on unustatud, seda tagasi ei saa. (3.4.1) |
| `diary_break_again` | 30 | Mängupäevik – … ja uuesti iga … minuti tagant (0 = ainult üks kord) [0–1440] (3.4.1) |
| `diary_hour` | 9 | Mängupäevik – Kokkuvõte mitte enne kella [0–23] (3.4.1) |
| `diary_desktop` | sees | Mängupäevik – Teade selles arvutis (3.4.1) |
| `diary_phone` | sees | Mängupäevik – Teade telefonis (3.4.1) |
| `trophy_own` | väljas | Trofeekapp – Ainult mängud ilma selle programmi abita. Jätab välja iga mängu, milles saavutuste režiim on kunagi käinud või mille see on lõpetanud, niipalju kui programm mäletab. (3.4.3) |
| `trophy_on` | väljas | Trofeekapp – Otsi uusi ise (3.4.3) |
| `trophy_hours` | 24 | Trofeekapp – Vaata iga … tunni järel [1–336] (3.4.3) |
| `trophy_tell` | `none` | Trofeekapp – Ütle, kui mõni haruldane on lisandunud: `none` = Mitte kunagi / `own` = Ainult mängud ilma selle programmi abita / `all` = Kõik mängud (3.4.3) |
| `trophy_rare` | 5 | Trofeekapp – Teate jaoks haruldane: kuni … % mängijatest [0.1–50] (3.4.3) |
| `trophy_secret` | sees | Trofeekapp – Näita peidetud saavutuste teksti (3.4.3) |
| `trophy_zero` | sees | Trofeekapp – Arvesta ka saavutusi, mille määr on 0,0%. Steam kirjutab 0,0% ka siis, kui saavutus on täiesti uus või selle arvud on katki. (3.4.3) |
| `trophy_per_game` | 0 | Trofeekapp – Loendis igast mängust kõige rohkem … [0–50]. 0 = iga mängu 50 haruldaseimat. Summad arvestavad alati kõiki. (3.4.3) |
| `trophy_most` | 0 | Trofeekapp – Jäta välja mängud, millel on üle … saavutuse [0–10000]. 0 = piiranguta. Mõni mäng jagab neid tuhandete kaupa niisama. (3.4.3) |
| `trophy_skip` | `[]` | Trofeekapp – Jäta need mängud välja. AppID-d, vahel koma. Need ei loe ei loendis ega summades. (3.4.3) |
| `trophy_days` | 30 | Trofeekapp – Loe protsendid uuesti … päeva pärast [1–365]. Vahepeal küsitakse ainult uute saavutustega mängude kohta. See säästab suures teegis nii Steami kui ka teid pikast ootamisest. (3.4.3) |
| `trophy_batch` | 50 | Trofeekapp – Mänge ühe Steami küsimuse kohta [5–100] (3.4.3) |
| `trophy_pause` | 1 | Trofeekapp – Paus kahe küsimuse vahel, sekundites [0.5–30] (3.4.3) |
| `trophy_desktop` | sees | Trofeekapp – Teade selles arvutis (3.4.3) |
| `trophy_phone` | sees | Trofeekapp – Teade telefonis (3.4.3) |
| `pile_on` | sees | Häbihunnik – Hoia hunnikul silm peal. Vaatab mõne korra päevas ja paneb korra päevas kirja, kui kõrge hunnik on, diagrammi ja teadete jaoks. Steamilt ei küsita selleks midagi. (3.4.4) |
| `pile_touch` | 15 | Häbihunnik – Päriselt mängitud vähem kui … minutit = kunagi puudutamata [0–600] (3.4.4) |
| `pile_rest` | 60 | Häbihunnik – Vedelema jäetud pärast … mängimata päeva [1–3650] (3.4.4) |
| `pile_time` | `main` | Häbihunnik – Milline läbimisaeg loeb: `main` = Lugu (soovitatav) / `extra` = Lugu koos lisadega / `full` = Kõik (100%). Kui see puudub, kasutatakse lähimat teist. Teie enda ajad on alati ülimuslikud. (3.4.4) |
| `pile_done` | 100 | Häbihunnik – Lõpetatud alates … % läbimisajast [10–500]. Steam ei ütle, kas nägite lõputiitreid, seega tuleb leppida tundidega. Kui mõni mäng on valesti, määrake see loendis käsitsi. (3.4.4) |
| `pile_full` | sees | Häbihunnik – Kõik saavutused = meisterdatud. Ainult siis, kui avasite need ise. Mängud, milles see programm saavutusi avas, ei loe, nagu ka mängud, mida te kunagi ei mänginud. (3.4.4) |
| `pile_guess` | 0 | Häbihunnik – Teadmata ajaga mängud: eelda … tundi (0 = jäta lahtiseks) [0–1000]. Kasutatakse jäänud aja ja seisu „lõpetatud“ jaoks. Sellised ajad on märgitud märgiga ~. (3.4.4) |
| `pile_igdb` | sees | Häbihunnik – Küsi puuduvaid aegu IGDB-lt. Ainult teie enda tasuta IGDB võtmega, sama mis teegi läbimisaegade jaoks. Ilma selleta loevad ainult salvestatud ja oma ajad. (3.4.4) |
| `pile_going` | sees | Häbihunnik – Ka mängud, mida praegu mängin, on hunnikus (3.4.4) |
| `pile_free` | väljas | Häbihunnik – Arvesta tasuta mänge (3.4.4) |
| `pile_family` | väljas | Häbihunnik – Arvesta Steami perest laenatud mänge (3.4.4) |
| `pile_never` | `[]` | Häbihunnik – Mitte hunnikusse. AppID-d, komadega eraldatult: näiteks jõudlustestid ja tööriistad. (3.4.4) |
| `pile_order` | `near` | Häbihunnik – Mida järgmisena lõpetada: `near` = Kõige kaugemale jõudnud enne / `short` = Vähim aega jäänud enne / `old` = Kõige kauem oodanud enne / `long` = Enim aega jäänud enne (3.4.4) |
| `pile_next_max` | 0 | Häbihunnik – Paku ainult mänge, millel on jäänud kõige rohkem … tundi (0 = kõik) [0–10000] (3.4.4) |
| `pile_pace` | 0 | Häbihunnik – Mängin … tundi nädalas (0 = arvuta ise) [0–168]. Arvutatud teie mängupäeviku järgi või kuni päevik on noor, Steami viimase kahe nädala järgi. Idlemine pole mängimine. (3.4.4) |
| `pile_pace_days` | 30 | Häbihunnik – Arvuta viimase … päeva järgi [7–365] (3.4.4) |
| `pile_cheer` | väljas | Häbihunnik – Anna teada, kui olen mängu lõpetanud (3.4.4) |
| `pile_report` | `none` | Häbihunnik – Saada kokkuvõte: `none` = Mitte kunagi / `week` = Iga nädala esmaspäeval / `month` = Iga kuu esimesel päeval (3.4.4) |
| `pile_hour` | 9 | Häbihunnik – Kokkuvõte mitte enne kella [0–23] (3.4.4) |
| `pile_desktop` | sees | Häbihunnik – Teade selles arvutis (3.4.4) |
| `pile_phone` | sees | Häbihunnik – Teade telefonis (3.4.4) |
| `gone_on` | sees | Enam mitte müügil – Jälgi poodi ise. Ainult nii on teada päev, mil mäng kaob. Iga 200 mängu kohta kulub üks päring Steamile, ilma võtme ja sisselogimiseta. (3.4.7) |
| `gone_tell` | `none` | Enam mitte müügil – Saada teade: `none` = Mitte kunagi / `gone` = Kui mäng kaob / `both` = Kui mõni kaob või tuleb tagasi (3.4.7) |
| `gone_order` | `newest` | Enam mitte müügil – Loendi järjestus: `newest` = Viimati kadunud on esimesed / `name` = Nime järgi / `hours` = Enim mängitud enne (3.4.7) |
| `gone_wishes` | väljas | Enam mitte müügil – Jälgi ka minu soovinimekirja. Mis seal kaob, seda ei saa te Steamist enam üldse osta. Sellised mängud on loendis märgitud südamega. (3.4.7) |
| `gone_elsewhere` | sees | Enam mitte müügil – Kontrolli, kas seda müüakse veel mõnes teises riigis. Küsib puuduvate mängude kohta USA poest (USA-s Briti poest). Mida seal müüakse, märgitakse kui „pole teie riigis“. Teie enda riik on see, mis on määratud soovinimekirja jaoks. (3.4.7) |
| `gone_apps` / `gone_tools` | väljas / väljas | Enam mitte müügil – Ka programmid / Ka tööriistad (4.0.6) |
| `gone_demos` | väljas | Enam mitte müügil – Ka demod ja testversioonid. Eraldi pole neid kunagi müüdud. Kui poeleht on kadunud, ütleb ainult nimi, mis see oli, näiteks „Playtest“ või „Demo“. (4.0.6) |
| `gone_family` | väljas | Enam mitte müügil – Arvesta Steami perest laenatud mänge (3.4.7) |
| `gone_sure` | 12 | Enam mitte müügil – Vaata teist korda … tunni pärast, enne kui see loeb [0–72]. Steami poel on aeg-ajalt halb päev. 0 = loeb juba esimene vaatamine. (3.4.7) |
| `gone_hours` | 24 | Enam mitte müügil – Vaata iga … tunni järel [6–336] (3.4.7) |
| `gone_batch` | 200 | Enam mitte müügil – Mänge ühe Steami küsimuse kohta [20–200] (3.4.7) |
| `gone_pause` | 2 | Enam mitte müügil – Paus kahe küsimuse vahel, sekundites [0.5–30] (3.4.7) |
| `gone_skip` | `[]` | Enam mitte müügil – Jäta need mängud välja. AppID-d, vahel koma. Need ei loe ei loendis ega summades. (3.4.7) |
| `gone_desktop` | sees | Enam mitte müügil – Teade selles arvutis (3.4.7) |
| `gone_phone` | sees | Enam mitte müügil – Teade telefonis (3.4.7) |
| `addon_on` | sees | Teie mängude DLC-d – Hoia hinnad ise ajakohasena. Üks päring Steamile iga 200 mängu ja iga 200 DLC kohta, ilma võtme ja sisselogimiseta. (3.4.9) |
| `addon_tell` | `none` | Teie mängude DLC-d – Saada teade: `none` = Mitte kunagi / `sale` = Kui puuduv DLC on soodusmüügis / `new` = Kui ilmub uus DLC / `both` = Mõlemad (3.4.9) |
| `addon_cut` | 50 | Teie mängude DLC-d – Alates sellest allahindlusest (%) [1–100] (3.4.9) |
| `addon_max` | 0 | Teie mängude DLC-d – Ainult kuni selle hinnani (0 = pole oluline) [0–1000]. Teie poe valuutas. Loeb ainult teadete puhul, loend näitab alati kõike. (3.4.9) |
| `addon_order` | `cut` | Teie mängude DLC-d – Loendi järjestus: `cut` = Suurim allahindlus enne / `price` = Odavaim enne / `name` = Nime järgi / `game` = Mängu järgi / `newest` = Uusim väljalase enne (3.4.9) |
| `addon_games_order` | `near` | Teie mängude DLC-d – Mängude järjekord: `near` = Kus kõige vähem puudub, enne / `cost` = Kõige odavamalt täidetavad enne / `name` = Nime järgi / `hours` = Enim mängitud enne (3.4.9) |
| `addon_music` | sees | Teie mängude DLC-d – Arvesta heliribasid (3.4.9) |
| `addon_soon` | väljas | Teie mängude DLC-d – Näita ka välja kuulutatud DLC-sid (3.4.9) |
| `addon_off` | väljas | Teie mängude DLC-d – Näita DLC-sid, mida ei saa osta. Need ei lähe kunagi puuduvate alla, sest niiviisi ei saaks keegi mängu täis. (3.4.9) |
| `addon_family` | väljas | Teie mängude DLC-d – Arvesta Steami perest laenatud mänge (3.4.9) |
| `addon_played` | 0 | Teie mängude DLC-d – Ainult mängud, kus on vähemalt … tundi [0–10000] (3.4.9) |
| `addon_hours` | 24 | Teie mängude DLC-d – Vaata iga … tunni järel [6–336] (3.4.9) |
| `addon_days` | 7 | Teie mängude DLC-d – Otsi uusi DLC-sid iga … päeva tagant [1–90] (3.4.9) |
| `addon_batch` | 200 | Teie mängude DLC-d – Mänge ühe Steami küsimuse kohta [20–200] (3.4.9) |
| `addon_pause` | 2 | Teie mängude DLC-d – Paus kahe küsimuse vahel, sekundites [0.5–30] (3.4.9) |
| `addon_skip` | `[]` | Teie mängude DLC-d – Jäta need mängud välja. Mängude või üksikute DLC-de AppID-d, komadega eraldatud. Need ei loe ei loendis ega summades. (3.4.9) |
| `addon_desktop` | sees | Teie mängude DLC-d – Teade selles arvutis (3.4.9) |
| `addon_phone` | sees | Teie mängude DLC-d – Teade telefonis (3.4.9) |
| `lo_on` | sees | Käivitussuvandid – Vaata ise. Loeb seda üht faili selles arvutis. Steamilt ei küsita midagi. (3.5.0) |
| `lo_auto` | sees | Käivitussuvandid – Kirjuta muudatused kohe, kui Steam on suletud. Väljas: need ootavad, kuni vajutate „Kirjuta kohe“. Steami ei suleta selleks kunagi. (3.5.0) |
| `lo_notice` | sees | Käivitussuvandid – Pane kirja, mis muutub väljaspool seda programmi. Ilma selleta ei saa tagasi tuua midagi, mille Steam on unustanud. (3.5.0) |
| `lo_order` | `name` | Käivitussuvandid – Loendi järjestus: `name` = Nime järgi / `hours` = Enim mängitud enne / `changed` = Viimati muudetud on esimesed (3.5.0) |
| `lo_minutes` | 60 | Käivitussuvandid – Vaata iga … minuti järel [5–1440] (3.5.0) |
| `lo_wait` | 10 | Käivitussuvandid – Oota pärast Steami sulgemist … sekundit [0–120] (3.5.0) |
| `lo_hints` | sees | Käivitussuvandid – Ütle, mis näib eksimusena. Sulgemata jutumärk, sõna kaks korda, %command% puudub. Ainult vihjed: mida mäng mõistab, teab ainult mäng ise. (3.5.0) |
| `lo_tools` | väljas | Käivitussuvandid – Ka see, mida teie teegis pole. Tagastatud mängudest ja tööriistadest jäävad käivitussuvandid sageli maha. Steam ütleb siin ainult nende numbri. (3.5.0) |
| `lo_keep` | 365 | Käivitussuvandid – Hoia muudatusi … päeva (0 = igavesti) [0–3650] (3.5.0) |
| `lo_backups` | 10 | Käivitussuvandid – Steami faili koopiad [1–50]. Enne iga kirjutamist tehakse üks. Kui neid on rohkem, läheb vanim ära. (3.5.0) |
| `lo_desktop` | sees | Käivitussuvandid – Teade selles arvutis (3.5.0) |
| `lo_templates` | `["-novid -nojoy", "-windowed -noborder", "gamemoderun %command%"]` | Käivitussuvandid – Salvesta mallina (3.5.0) |
| `players_on` | sees | Mängijate arvud – Vaata ise. Steam vastab ühe päringuga ühe mängu kohta. Seepärast küsitakse suurt teeki väikeste portsjonitena päeva peale jagatult, ilma võtme ja sisselogimiseta. (3.5.2) |
| `players_hours` | 24 | Mängijate arvud – Vaata iga … tunni järel [3–336] (3.5.2) |
| `players_tell` | `none` | Mängijate arvud – Saada teade: `none` = Mitte kunagi / `wake` = Kui mäng ärkab / `fall` = Kui mäng jääb magama / `both` = Mõlemad (3.5.2) |
| `players_order` | `most` | Mängijate arvud – Loendi järjestus: `most` = Enim mängijaid enne / `least` = Vähim mängijaid enne / `change` = Suurim erinevus enne / `name` = Nime järgi / `hours` = Enim mängitud enne (3.5.2) |
| `players_tiny` | 20 | Mängijate arvud – Peaaegu mitte keegi: alla … mängija [2–1000] (3.5.2) |
| `players_big` | 10000 | Mängijate arvud – Rahvarohke: alates … mängijast [100–1000000] (3.5.2) |
| `players_rise` | 200 | Mängijate arvud – Ärkab: tavalisest vähemalt … % rohkem [20–5000] (3.5.2) |
| `players_fall` | 70 | Mängijate arvud – Jääb magama: tavalisest vähemalt … % vähem [20–95] (3.5.2) |
| `players_least` | 50 | Mängijate arvud – … ja vähemalt nii mitme mängija võrra [1–100000]. Ühelt mängijalt neljale oleks muidu 300% tormijooks. (3.5.2) |
| `players_days` | 14 | Mängijate arvud – Tavaline on viimase … päeva mediaan [3–60]. Programm vajab kolme oma päeva, enne kui saab öelda, mis on mängu puhul tavaline. (3.5.2) |
| `players_sure` | 3 | Mängijate arvud – Loeb alles siis, kui see on … tunni pärast ikka nii [0–72]. Kell neli hommikul on iga mäng vaikne. 0 = loeb juba esimene vaatamine. (3.5.2) |
| `players_played` | väljas | Mängijate arvud – Ainult mängud, mida olen mänginud (3.5.2) |
| `players_apps` / `players_tools` / `players_demos` | väljas / väljas / väljas | Mängijate arvud – Ka programmid / Ka tööriistad / Ka demod (4.0.6) |
| `players_family` | sees | Mängijate arvud – Arvesta Steami perest laenatud mänge (3.5.2) |
| `players_skip` | `[]` | Mängijate arvud – Jäta need mängud välja. AppID-d, vahel koma. Need ei loe ei loendis ega summades. (3.5.2) |
| `players_batch` | 200 | Mängijate arvud – Mänge ühe vaatamise kohta [20–2000]. Iseseisev vaatamine küsib nii mitme mängu kohta, järgmised järgnevad 15 minuti pärast. Nupp küsib kõigi kohta. (3.5.2) |
| `players_pause` | 1.5 | Mängijate arvud – Paus kahe küsimuse vahel, sekundites [0.5–30] (3.5.2) |
| `players_keep` | 60 | Mängijate arvud – Hoia iga päeva arve … päeva [7–365] (3.5.2) |
| `players_desktop` | sees | Mängijate arvud – Teade selles arvutis (3.5.2) |
| `players_phone` | sees | Mängijate arvud – Teade telefonis (3.5.2) |
| `cl_on` | sees | Salvestused Steami pilves – Hoia loend ajakohasena. Vajab tasuta pakettide veebi sisselogimist ja iga kord ühte päringut Steamile. (3.5.3) |
| `cl_days` | 3 | Salvestused Steami pilves – Vaata iga … päeva tagant [1–90] (3.5.3) |
| `cl_copy` | väljas | Salvestused Steami pilves – Kopeeri uued ja muutunud failid ise. Esimesel korral võib see aega võtta: iga mäng maksab ühe päringu, iga fail ühe allalaadimise. (3.5.3) |
| `cl_dir` | `""` | Salvestused Steami pilves – Koopiate kaust. Tühi = „Steam-Cloud“ teie dokumentides. Igale mängule tuleb oma kaust. (3.5.3) |
| `cl_scope` | `all` | Salvestused Steami pilves – Millised mängud: `all` = Kõik, millel on pilves faile / `only` = Ainult loendis olevad / `except` = Kõik peale loendis olevate / `absent` = Ainult mängud, mida selles arvutis pole installitud (3.5.3) |
| `cl_games` | `[]` | Salvestused Steami pilves – Mängude loend (AppID-d). Arvud komadega, näiteks 620, 440. AppID on poelehe aadressis. (3.5.3) |
| `cl_hidden` | väljas | Salvestused Steami pilves – Kopeeri ka peidetud mängude failid. Nende nimi oleks siis kausta nimena kõigile näha. (3.5.3) |
| `cl_keep` | 3 | Salvestused Steami pilves – Iga faili vanemaid versioone alles hoida [0–50]. Need on mängu kaustas „_old“. 0 = uus versioon asendab vana. (3.5.3) |
| `cl_recheck` | 14 | Salvestused Steami pilves – Vaata iga mäng uuesti läbi … päeva pärast [1–365]. Steami loend näitab ainult arvu ja ümardatud suurust. Nii leitakse ka fail, mis muutus, aga ei kasvanud. (3.5.3) |
| `cl_file_mb` | 500 | Salvestused Steami pilves – Jäta välja failid, mis on suuremad kui … MB [1–10000] (3.5.3) |
| `cl_free_mb` | 1000 | Salvestused Steami pilves – Jäta kettale vähemalt … MB vaba ruumi (0 = ära kontrolli) [0–1000000] (3.5.3) |
| `cl_pause` | 1 | Salvestused Steami pilves – Paus kahe küsimuse vahel, sekundites [0.5–30] (3.5.3) |
| `cl_order` | `size` | Salvestused Steami pilves – Loendi järjestus: `size` = Suurimad enne / `name` = Nime järgi / `files` = Kõige rohkem faile enne / `copied` = Viimati kopeeritud enne (3.5.3) |
| `cl_tell` | `trouble` | Salvestused Steami pilves – Teated kopeeritud failide kohta: `trouble` = Ainult kui midagi läks valesti / `all` = Iga kord, kui midagi kopeeriti / `none` = Mitte kunagi (3.5.3) |
| `cl_desktop` | sees | Salvestused Steami pilves – Teade selles arvutis (3.5.3) |
| `cl_phone` | sees | Salvestused Steami pilves – Teade telefonis (3.5.3) |
| `jot_tell` | `none` | Mängumärkmed – Tuleta mulle meelde: `none` = Mitte kunagi / `start` = Kui mäng algab / `stop` = Kui mäng lõpeb / `both` = Mõlemad. Mängu alguses ilmub selle märge, lõpus küsitakse, kus pooleli jäite. Mängud, mida see programm idleb, ei loe. (3.5.5) |
| `jot_scale` | `stars` | Mängumärkmed – Hinded kujul: `stars` = Viis tärni, ka pooled / `ten` = 1 kuni 10 / `hundred` = 1 kuni 100 (3.5.5) |
| `jot_order` | `changed` | Mängumärkmed – Loendi järjestus: `changed` = Viimati muudetud enne / `name` = Nime järgi / `rating` = Parim hinne enne / `hours` = Enim mängitud enne (3.5.5) |
| `jot_pinned` | väljas | Mängumärkmed – Meenuta ainult kinnitatud mängude puhul (3.5.5) |
| `jot_known` | väljas | Mängumärkmed – Lõpus küsi ainult siis, kui mängul on juba märge (3.5.5) |
| `jot_after` | 10 | Mängumärkmed – Küsi alles pärast nii mitut mänguminutit [0–600] (3.5.5) |
| `jot_again` | 60 | Mängumärkmed – Näita sama märget uuesti kõige varem … minuti pärast [0–1440] (3.5.5) |
| `jot_show` | 300 | Mängumärkmed – Märkme pikkus teates (märkides) [20–1000] (3.5.5) |
| `jot_never` | `[]` | Mängumärkmed – Ära meenuta kunagi nende mängude puhul (AppID-d, vahel koma) (3.5.5) |
| `jot_desktop` | sees | Mängumärkmed – Teade selles arvutis (3.5.5) |
| `jot_phone` | väljas | Mängumärkmed – Teade telefonis. Teates on mängu nimi ja see, et märge on olemas. Seda, mida kirjutasite, selles pole. (3.5.5) |
| `shops_on` | väljas | Teiste poodide mängud – Loe loendeid ise. Vajalik ainult teadete jaoks. Ilma selleta loetakse failid siis, kui lehe avate. (3.5.6) |
| `shops_hours` | 24 | Teiste poodide mängud – Vaata iga … tunni järel [1–336] (3.5.6) |
| `shops_tell` | `none` | Teiste poodide mängud – Saada teade: `none` = Mitte kunagi / `double` = Kui mul on mäng kaks korda / `wish` = Kui soovitud mäng on mul juba mujal / `both` = Mõlemad (3.5.6) |
| `shops_order` | `name` | Teiste poodide mängud – Loendi järjestus: `name` = Nime järgi / `shop` = Poe järgi / `hours` = Enim mängitud enne (3.5.6) |
| `shops_epic` | sees | Teiste poodide mängud – Epic Games Launcher. Teab teie installitud mänge ja enamasti ka ülejäänud Epicu teeki. (3.5.6) |
| `shops_galaxy` | sees | Teiste poodide mängud – GOG Galaxy (3.5.6) |
| `shops_linked` | sees | Teiste poodide mängud – Ka see, mis on GOG Galaxyga seotud. Kui olete Galaxys sidunud Epicu, Xboxi, Ubisofti või muid, loetletakse ka nende mängud. Steam jäetakse välja. (3.5.6) |
| `shops_heroic` | sees | Teiste poodide mängud – Heroic Games Launcher. Tunneb Epicut, GOG-i ja Amazoni, ka Linuxis ja Macis. (3.5.6) |
| `shops_amazon` | sees | Teiste poodide mängud – Amazon Games (3.5.6) |
| `shops_loose` | sees | Teiste poodide mängud – Eira võrdlemisel väljaannet. „Ultimate Edition“ või „GOTY“ nime lõpus ei loe. Sellised vasted on märgitud sõnaga „tõenäoliselt“. Uusversioonid jäävad omaette mängudeks. (3.5.6) |
| `shops_family` | väljas | Teiste poodide mängud – Arvesta Steami perest laenatud mänge (3.5.6) |
| `shops_wishes` | sees | Teiste poodide mängud – Võrdle minu Steami soovinimekirjaga. Kasutab soovinimekirja nii, nagu see programm seda viimati luges, seega Steamilt selleks ei küsita. (3.5.6) |
| `shops_apart` | `[]` | Teiste poodide mängud – Ära võrdle kunagi neid mänge. Nimed, vahel koma, mängude jaoks, millel on lihtsalt juhtumisi sama nimi. Sama teeb paremklõps loendis. (3.5.6) |
| `shops_desktop` | sees | Teiste poodide mängud – Teade selles arvutis (3.5.6) |
| `shops_phone` | sees | Teiste poodide mängud – Teade telefonis (3.5.6) |
| `comp_on` | sees | Programmid teie mängude juurde – Käivita ja sulge programmid ise. Väljas: midagi enam ei käivitu. Mis praegu avatud on, suletakse pärast mängu siiski. (3.5.8) |
| `comp_linger` | 15 | Programmid teie mängude juurde – Oota pärast mängu (sekundites) [0–600]. Mäng, mis selle aja sees kokku jookseb või uuesti käivitub, ei sulge programme. (3.5.8) |
| `comp_grace` | 10 | Programmid teie mängude juurde – Aeg sulgemiseks (sekundites) [1–120]. Pärast seda loeb see sulgemata jäänuks. Jõuga ainult seal, kus te selle programmi jaoks valisite. (3.5.8) |
| `comp_keep` | 100 | Programmid teie mängude juurde – Kirjeid ajaloos (0 = mitte ühtegi) [0–1000] (3.5.8) |
| `comp_tell` | `trouble` | Programmid teie mängude juurde – Saada teade: `none` = Mitte kunagi / `trouble` = Ainult siis, kui midagi läheb valesti / `all` = Iga käivitus ja iga lõpp (3.5.8) |
| `comp_never` | `[]` | Programmid teie mängude juurde – Mängud, mis ei käivita kunagi programmi (AppID-d, komadega eraldatud) (3.5.8) |
| `comp_desktop` | sees | Programmid teie mängude juurde – Teade selles arvutis (3.5.8) |
| `comp_phone` | väljas | Programmid teie mängude juurde – Teade telefonis (3.5.8) |
| `mods_on` | sees | Töökoja modid – Jälgi minu mode. Üks päring Steamile 100 modi kohta, ilma võtme ja sisselogimiseta. (3.5.9) |
| `mods_hours` | 12 | Töökoja modid – Vaata iga … tunni järel [1–336] (3.5.9) |
| `mods_fresh` | 14 | Töökoja modid – Loetakse äsja värskendatuks … päeva [1–365] (3.5.9) |
| `mods_sure` | 6 | Töökoja modid – Teata kadunud modist alles … tunni pärast [0–72]. Selleks ajaks peab teine vaatamine sama ütlema. Mõni autor peidab modi ainult hetkeks, kuni selle kallal töötab. (3.5.9) |
| `mods_skip` | `[]` | Töökoja modid – Jäta nende mängude modid välja. Arvud komadega, näiteks 620, 440. AppID on poelehe aadressis. (3.5.9) |
| `mods_copy` | väljas | Töökoja modid – Kopeeri uued ja muutunud modid ise. Vajab veel sama palju ruumi kui modid ise. Loend näitab, kui palju see on. (3.5.9) |
| `mods_dir` | `` | Töökoja modid – Koopiate kaust. Tühi = „Steam-Workshop“ teie dokumentides. Selles on iga mängu jaoks kaust ja selles omakorda iga modi jaoks. (3.5.9) |
| `mods_scope` | `all` | Töökoja modid – Milliste mängude modid kopeerida: `all` = Kõik modidega mängud / `only` = Ainult loendis olevad / `except` = Kõik peale loendis olevate (3.5.9) |
| `mods_games` | `[]` | Töökoja modid – Mängude loend (AppID-d). Arvud komadega, näiteks 620, 440. AppID on poelehe aadressis. (3.5.9) |
| `mods_gone_only` | väljas | Töökoja modid – Kopeeri ainult kadunud modid. Säästab palju ruumi, aga Steam võib olla kiirem ja failid kustutada, enne kui programm seda märkab. (3.5.9) |
| `mods_hidden` | väljas | Töökoja modid – Kopeeri ka peidetud mängude modid. Nende nimi oleks siis kausta nimena kõigile näha. (3.5.9) |
| `mods_keep` | 1 | Töökoja modid – Iga modi vanemaid versioone alles hoida [0–20]. Need on mängu kaustas „_old“: tagasitee, kui värskendus teie salvestuse katki teeb. 0 = uus versioon asendab vana. (3.5.9) |
| `mods_item_mb` | 5000 | Töökoja modid – Jäta välja modid, mis on suuremad kui … MB [1–200000] (3.5.9) |
| `mods_free_mb` | 5000 | Töökoja modid – Jäta kettale vähemalt … MB vaba ruumi (0 = ära kontrolli) [0–1000000] (3.5.9) |
| `mods_order` | `state` | Töökoja modid – Loendi järjestus: `state` = Tähelepanu vajav enne / `changed` = Viimati muudetud enne / `name` = Nime järgi / `game` = Mängu järgi / `size` = Suurimad enne (3.5.9) |
| `mods_tell` | `none` | Töökoja modid – Teated modide kohta: `none` = Mitte kunagi / `gone` = Ainult kui mõni on kadunud / `update` = Ainult värskendustest / `both` = Mõlemast (3.5.9) |
| `mods_desktop` | sees | Töökoja modid – Teade selles arvutis (3.5.9) |
| `mods_phone` | sees | Töökoja modid – Teade telefonis (3.5.9) |
| `dl_on` | sees | Steami allalaadimised – Hoia Steami allalaadimistel silma peal. Loeb seda, mida Steam selles arvutis niikuinii kirja paneb, ja peab loendit sellest, mis valmis sai. Steami veebist ei küsita selleks midagi. (3.4.6) |
| `dl_yield` | väljas | Steami allalaadimised – Idlemine teeb allalaadimistele ruumi. Ainult siis, kui Steam hoiab allalaadimist kinni, sest midagi idletakse. Mänguaeg, saavutused ja kogumiskaardid teevad pausi, kuni kõik on laaditud, ja jätkavad siis ise. Kui lubate Steamis mängimise ajal laadida, pole seda vaja. (3.4.6) |
| `dl_power` | `wait` | Steami allalaadimised – Allalaadimised ja arvuti uni: `off` = Pole omavahel seotud / `wait` = Arvuti jääb ärkvele, kuni kõik on laaditud (soovitatav) / `alone` = … ja allalaadimised üksi võivad selle pärast välja lülitada. Mis lõpus juhtub, otsustate jaotises „Arvuti uni“; kuni seal pole midagi valitud, jääb arvuti ainult ärkvele. Allalaadimised, mille te peatasite või mille Steam on hilisemaks jätnud, ei loe. (3.4.6) |
| `dl_tell` | `none` | Steami allalaadimised – Anna teada, kui midagi saab valmis: `none` = Mitte kunagi / `each` = Iga mängu puhul / `all` = Üks kord, kui kõik on kohal (3.4.6) |
| `dl_held` | väljas | Steami allalaadimised – Anna teada, kui Steam hoiab allalaadimist kinni (3.4.6) |
| `dl_unit` | `bytes` | Steami allalaadimised – Näita kiirust ühikus: `bytes` = MB/s / `bits` = Mbit/s (3.4.6) |
| `dl_held_after` | 10 | Steami allalaadimised – Tegutse, kui see on kinni olnud … minutit [1–1440] (3.4.6) |
| `dl_yield_max` | 120 | Steami allalaadimised – Tee ruumi kõige rohkem … minutit [5–1440]. Pärast seda idlemine jätkub ja teeb uuesti ruumi alles järgmise allalaadimise jaoks. Kui midagi ei laadita, kuigi ruumi tehti, jätkub see 15 minuti pärast. (3.4.6) |
| `dl_yield_from` | 0 | Steami allalaadimised – Tee ruumi alles alates kella [0–23] (3.4.6) |
| `dl_yield_to` | 0 | Steami allalaadimised – … kuni kella [0–23]. Kaks korda sama tund tähendab terve päeva. (3.4.6) |
| `dl_every` | 15 | Steami allalaadimised – Kuni midagi on pooleli: vaata iga … sekundi tagant [5–600] (3.4.6) |
| `dl_calm` | 60 | Steami allalaadimised – Muidu: vaata iga … sekundi tagant [10–3600] (3.4.6) |
| `dl_min_mb` | 0 | Steami allalaadimised – Anna teada alles alates … MB [0–1000000] (3.4.6) |
| `dl_tools` | väljas | Steami allalaadimised – Arvesta ka Steami enda tööriistu (Proton, levitatavad paketid) (3.4.6) |
| `dl_never` | `[]` | Steami allalaadimised – Eira neid mänge. AppID-d, komadega eraldatud. Neid ei näidata ega teatata ning idlemine ei tee neile ruumi. (3.4.6) |
| `dl_keep` | 365 | Steami allalaadimised – Hoia loendit alles … päeva (0 = igavesti) [0–3650] (3.4.6) |
| `dl_desktop` | sees | Steami allalaadimised – Teade selles arvutis (3.4.6) |
| `dl_phone` | sees | Steami allalaadimised – Teade telefonis (3.4.6) |
| `savegame_ludusavi`, `savegame_ludusavi_scope`, `_save` / `_config` / `_untagged` / `_other_os` / `_proton` / `_registry` / `_cloud`, `_max_files` / `_max_mb`, `_extra_roots`, `_url` | true, library, true/true/true/false/true/true/true, 20000/4096, [], "" | salvestused (Ludusavi, 1.3.9) |
| `savegame_nonsteam` | true | Otsi ka nende salvestusi (soovitatav) (2.5.5) |
| `savegame_nonsteam_shortcuts` | true | Mängud, mille ise Steami lisasite (2.5.5) |
| `savegame_nonsteam_hidden` | true | Ka Steamis peidetud (2.5.5) |
| `savegame_nonsteam_unknown` | true | Loetle need ka siis, kui salvestuskohta pole teada (2.5.5) |
| `savegame_nonsteam_match` | kaust | Leia andmebaasist (2.5.5) |
| `savegame_nonsteam_steam_places` | false | Kontrolli ka kohti, mis on mõeldud ainult Steami versioonile (2.5.5) |
| `savegame_nonsteam_folders` | [] | Kaustad teiste mängudega (eraldaja ;) (2.5.5) |
| `savegame_own_games` | [] | Oma mängud (2.5.5) |
| `savegame_registry_machine` | true | Ka arvuti kõigi kasutajate võtmed (nende taastamine vajab administraatori õigusi) (2.5.5) |
| `savegame_registry_mode` | merge | Taastamisel (2.5.5) |
| `savegame_registry_max_kb` | 10240 | Turvapidur – kõige rohkem KB mängu kohta (2.5.5) |
| `save_editor_backup` / `_backup_keep` / `_full_backup`, `_confirm`, `_keep_types`, `_check_changed`, `_decompress`, `_hex_fallback`, `_max_mb`, `_sqlite_rows`, `_case` / `_regex` / `_keys` / `_values` / `_whole`, `_hex_width`, `_endian`, `_json_indent`, `_encoding`, `_registry`, `_list_all`, `_format_map` | true / 20 / false, true, true, true, true, true, 64, 5000, false/false/true/true/false, 16, little, auto, auto, true, false, "" | salvestuste redaktor (1.4.1) |
| `savetab_show`, `_autoscan`, `_extra`, `_backups`, `_sort`, `_double` | all, true, true, true, name, edit | 💾 Salvestused (1.4.7) |
| `cheats_prefer`, `_only_library`, `_confirm`, `_verify`, `_clamp`, `_check_running`, `_group_digits`, `_mod_updates`, `_own_file` | true, false, true, true, true, true, true, true, "" | Salvestused selges keeles, petukoodide menüü ja modid (1.5.7) |
| `collections_rules` / `collections_prefix` | `tag`, `playtime` / `SIA · ` | kollektsioonide korrastamine |
| `collections_auto_rules` | [] | oma automaatreeglid kollektsioonidele (1.5.3) |
| `collections_min_size` | 2 | sisseehitatud reeglite väikseim kollektsioon (1.5.3) |
| `store_search_facts_limit` | 200 | mitme mängu kohta küsitakse ühe klõpsuga nupul „Laadi läbimisajad ja ProtonDB“ poeotsingus (1.9.0) |
| `proton_cache_days` | 30 | mitme päeva pärast küsitakse ProtonDB-lt mängu kohta uuesti (1.9.0) |
| `proton_pause_ms` | 300 | paus kahe ProtonDB-le esitatud küsimuse vahel millisekundites (1.9.0) |
| `bundles_auto` | sees | Värskenda ise, kui loend on liiga vana (2.1.1) |
| `bundles_cache_hours` | 24 | Liiga vana pärast (tundides) (2.1.1) |
| `bundles_full_days` | 14 | Vaata kõik numbrid uuesti läbi pärast (päevades) (2.1.1) |
| `bundles_pause_ms` | 500 | Paus päringute vahel (ms) (2.1.1) |
| `bundles_limit` | 5000 | Näidatavaid ridu kõige rohkem (0 = kõik, soovitatav 5000) (2.1.1) |
| `bundles_double` | pood | Topeltklõps (2.1.1) |
| `cart_max_items` | 50 | Ühe klõpsuga kõige rohkem (2.1.1) |
| `cart_batch` | 10 | Korraga saadetakse (2.1.1) |
| `cart_pause_ms` | 1000 | Paus kahe saadetise vahel (ms) (2.1.1) |
| `cart_confirm` | sees | Näita enne loendit tänaste hindadega (2.1.1) |
| `cart_warn_total` | 50 | Küsi veel kord, kui summa on üle (€, 0 = mitte kunagi) (2.1.1) |
| `cart_unmark` | sees | Eemalda pärast märgid (2.1.1) |
| `cart_open` | browser | Pärast seda (2.1.1) |
| `pkgs_on` | väljas | Hoia kogu paketikataloog vahemälus (2.1.9) |
| `pkgs_scope` | peidetud | Kui palju (2.1.9) |
| `pkgs_stream` | sees | Uuenda muutunud pakette Steami muudatuste loendist (2.1.9) |
| `pkgs_minutes` | 5 | Vaata muudatuste loendit iga (minuti järel) (2.1.9) |
| `pkgs_full_days` | 30 | Käi kõik uuesti läbi pärast (päevades) (2.1.9) |
| `pkgs_recent` | 100000 | Lühikese läbikäigu uusimaid paketinumbreid (2.1.9) |
| `pkgs_pause_ms` | 500 | Paus päringute vahel (ms) (2.1.9) |
| `pkgs_single` | väljas | Näita paketiotsingus ka ühe mänguga pakette (2.1.9) |
| `mkt_on` | väljas | Hoia kogu Steami turg vahemälus (2.3.8) |
| `mkt_scope` | kõik | Mida laadida (2.3.8) |
| `mkt_auto` | sees | Värskenda automaatselt (2.3.8) |
| `mkt_days` | 7 | Värskenda iga (päeva järel) (2.3.8) |
| `mkt_pause` | 5 | Paus kahe küsimuse vahel (sekundites) (2.3.8) |
| `mkt_rest_minutes` | 5 | Paus pärast „liiga palju päringuid“ (minutites, kahekordistub iga kord) (2.3.8) |
| `mkt_only` | "" | Ainult need mängud (AppID-d) (2.3.8) |
| `mkt_skip` | "" | Jäta need mängud välja (AppID-d) (2.3.8) |
| `mkt_points` | 60 | Varasemaid hindu eseme kohta alles hoida (2.3.8) |
| `mkt_results` | 1000 | Otsing näitab kõige rohkem vasteid (2.3.8) |
| `mkt_convert` | sees | Arvuta hinnad minu valuutasse (2.3.8) |
| `mh_on` | väljas | Laadi iga eseme hinnaajalugu (2.4.4) |
| `mh_scope` | kõik | Mida laadida (2.4.4) |
| `mh_own_first` | sees | Minu enda esemed enne kõike muud (2.4.4) |
| `mh_order` | pakkumised | Mis tuleb enne (2.4.4) |
| `mh_days` | 0 | Küsi Steamilt ajalugu uuesti (2.4.4) |
| `mh_keep_days` | 0 | Kui palju ajalugu hoida (2.4.4) |
| `mh_min_offers` | 0 | Ainult esemed, millel on vähemalt nii palju pakkumisi (2.4.4) |
| `mh_min_price` | 0.0 | Ainult esemed alates sellest hinnast (USA dollarites) (2.4.4) |
| `mh_only` | "" | Ainult need mängud (AppID-d) (2.4.4) |
| `mh_skip` | "" | Jäta need mängud välja (AppID-d) (2.4.4) |
| `mh_pause` | 8 | Paus kahe küsimuse vahel (sekundites) (2.4.4) |
| `mh_adapt` | sees | Pärast „liiga palju päringuid“ mine ise aeglasemaks (2.4.4) |
| `mh_rest_minutes` | 5 | Paus pärast „liiga palju päringuid“ (minutites, kahekordistub iga kord) (2.4.4) |
| `mh_cap_gb` | 10 | See fail tohib kasvada kõige rohkem (GB) (2.4.4) |
| `mh_min_free_gb` | 5 | Jäta kettale alati nii palju vaba ruumi (GB) (2.4.4) |
| `swap_need` | puudub | Vaheta kaarte – Teie saate (2.6.5) |
| `swap_fair` | puudub | Vaheta kaarte – Teine inimene saab (2.6.5) |
| `swap_keep` | 1 | Vaheta kaarte – Mitu tükki igast kaardist teie alles jätate (2.6.5) |
| `swap_max` | 20 | Vaheta kaarte – Vahetusi pakkumise kohta kõige rohkem (0 = kõik) (2.6.5) |
| `swap_foil` | sees | Vaheta kaarte – Vaheta ka läikivaid kaarte (läikiv ainult läikiva vastu) (2.6.5) |
| `swap_skip_full` | sees | Vaheta kaarte – Jäta välja märgid, mis on juba kõrgeimal tasemel (2.6.5) |
| `swap_keep_theirs` | 1 | Vaheta kaarte – Mitu tükki igast kaardist teine inimene alles jätab (2.6.5) |
| `swap_max_loss` | 0.0 | Vaheta kaarte – Kui palju võib teie kaart kõige rohkem kallim olla (0 = piiranguta) (2.6.5) |
| `swap_skip_games` | – | Vaheta kaarte – Jäta need mängud vahele (AppID-d) (2.6.5) |
| `swap_remember_days` | 3 | Vaheta kaarte – Mitmeks päevaks panna avatud pakkumise kaardid kõrvale (0 = ei) (2.6.5) |
| `swap_most` | 50 | Vaheta kaarte – Inimesi otsingu kohta kõige rohkem (0 = kõik) (2.6.5) |
| `swap_pause` | 8 | Vaheta kaarte – Paus kahe päringu vahel (sekundites) (2.6.5) |
| `swap_login` | väljas | Vaheta kaarte – Loe oma sisselogimisega (näitab ka ainult sõpradele avatud inventare) (2.6.5) |
| `swap_fill` | sees | Vaheta kaarte – Nimeta kaardid vahetuslehe lingis (2.6.5) |
| `swap_only` | väljas | Vaheta kaarte – Loetle ainult sobivate vahetustega inimesed (2.6.5) |
| `swap_hours` | 12 | Vaheta kaarte – Mitu tundi loevad sõprade kaardid ajakohaseks (2.6.5) |
| `swap_people` | [] | Vaheta kaarte – Lisa inimene (2.6.5) |
| `swap_hidden` | [] | Vaheta kaarte – Ära küsi kunagi sellelt inimeselt (2.6.5) |
| `buy_goal` | `set` | Osta puuduvad kaardid – Eesmärk: `set` = täida iga komplekt üks kord / `level` = kuni valitud märgi tasemeni (4.0.1) |
| `buy_level` | 5 | Osta puuduvad kaardid – Kogu kaarte kuni selle märgitasemeni [1–5] (3.2.7) |
| `buy_foil` | väljas | Osta puuduvad kaardid – Ka läikivad märgid (kallis) (3.2.7) |
| `buy_min_have` | 1 | Osta puuduvad kaardid – Ainult komplektid, kus on vähemalt nii mitu erinevat kaarti (0 = ka alustamata komplektid) [0–20] (3.2.7) |
| `buy_min_share` | 0 | Osta puuduvad kaardid – Ainult komplektid, mis on valmis vähemalt selle protsendini [0–100] (3.2.7) |
| `buy_min_hours` | 0 | Osta puuduvad kaardid – Ainult mängud, kus on vähemalt nii mitu tundi [0–100000] (3.2.7) |
| `buy_max_sets` | 10 | Osta puuduvad kaardid – Nii mitu komplekti korraga (0 = kõik) [0–500] (3.2.7) |
| `buy_order` | `fewest` | Osta puuduvad kaardid – Millised komplektid tulevad enne: `fewest` = kõige vähem puuduvaid kaarte / `cheap` = odavaimad / `played` = enim mängitud enne / `name` = nime järgi (3.2.7) |
| `buy_max_card` | 0 | Osta puuduvad kaardid – Jäta välja komplektid, kus mõni kaart on kallim kui (0 = piiranguta) [0–1000] (3.2.7) |
| `buy_max_set` | 0 | Osta puuduvad kaardid – Jäta välja komplektid, mis maksavad kokku rohkem kui (0 = piiranguta) [0–10000] (3.2.7) |
| `buy_budget` | 0 | Osta puuduvad kaardid – Ära mine ühe korraga üle selle summa (0 = piiranguta) [0–100000] (3.2.7) |
| `buy_skip_drops` | väljas | Osta puuduvad kaardid – Jäta välja mängud, kust kaarte veel tasuta tuleb (3.2.7) |
| `buy_skip_games` | – | Osta puuduvad kaardid – Jäta need mängud vahele (AppID-d) (3.2.7) |
| `buy_again_days` | 1 | Osta puuduvad kaardid – Ära paku komplekti nii mitu päeva pärast selle Steamis avamist uuesti [0–60] (3.2.7) |
| `buy_per_page` | 15 | Osta puuduvad kaardid – Erinevaid kaarte ühel Steami lehel [1–100] (3.2.7) |
| `buy_open` | sees | Osta puuduvad kaardid – Loe lehe avamisel see, mis on liiga vana (3.2.7) |
| `buy_pause` | 3 | Osta puuduvad kaardid – Paus kahe päringu vahel (sekundites) [1–60] (3.2.7) |
| `buy_hours` | 6 | Osta puuduvad kaardid – Kaardid ja hinnad loevad ajakohasena nii mitu tundi [1–720] (3.2.7) |
| `buy_all` | sees | Osta puuduvad kaardid – Loe kõigi sobivate komplektide hindu taustal, vähehaaval (3.9.8) |
| `buy_all_pause` | 8 | Osta puuduvad kaardid – Paus kahe küsimuse vahel taustal (sekundites) [3–120] (3.9.8) |
| `buy_all_days` | 7 | Osta puuduvad kaardid – Loe hinnad taustal uuesti pärast nii mitut päeva [1–90] (3.9.8) |
| `fc_by` | `total` | Võrdle sõpradega – Kohtade alus: `total` = kõik tunnid / `recent` = viimased kaks nädalat (3.1.2) |
| `fc_view` | `friends` | Võrdle sõpradega – Näita enne: `friends` = Sõbrad / `together` = Üks sõber / `games` = Mängude kaupa (3.1.2) |
| `fc_open` | sees | Võrdle sõpradega – Loe lehe avamisel see, mis on liiga vana (3.1.2) |
| `fc_free` | sees | Võrdle sõpradega – Arvesta mängitud tasuta mänge (3.1.2) |
| `fc_private` | sees | Võrdle sõpradega – Näita ka nähtavate tundideta sõpru (3.1.2) |
| `fc_played` | väljas | Võrdle sõpradega – Ainult mängud, mida mõlemad on mänginud (3.1.2) |
| `fc_min_hours` | 0 | Võrdle sõpradega – Mängud: ainult alates nii mitmest tunnist (0 = kõik) [0–10000] (3.1.2) |
| `fc_skip_games` | – | Võrdle sõpradega – Jäta need mängud vahele (AppID-d) (3.1.2) |
| `fc_most` | 0 | Võrdle sõpradega – Korraga kõige rohkem nii mitu sõpra (0 = kõik) [0–2000] (3.1.2) |
| `fc_pause` | 1 | Võrdle sõpradega – Paus kahe päringu vahel (sekundites) [0–60] (3.1.2) |
| `fc_hours` | 24 | Võrdle sõpradega – Sõprade tunnid loevad ajakohasena nii mitu tundi [1–720] (3.1.2) |
| `fc_hidden` | [] | Võrdle sõpradega – Ära küsi kunagi sellelt inimeselt (3.1.2) |
| `ng_kind` | `any` | Mänguõhtu – Mida see oskab: `any` = Kõik mitmikmängud / `online` = Veebis / `coop` = Koos (koostöömäng) / `versus` = Üksteise vastu / `couch` = Ühel diivanil / `lan` = Kohalikus võrgus (3.6.7) |
| `ng_show` | `any` | Mänguõhtu – Kellel see on: `any` = Kõik, mis töötab / `all` = Kõigil on see / `share` = Piisab ühest eksemplarist / `buy` = Kellelgi pole seda (3.6.7) |
| `ng_sort` | `played` | Mänguõhtu – Järjekord: `played` = Enim ühiseid tunde / `fresh` = Vähe mängitud enne / `liked` = Parimad arvustused enne / `name` = Nime järgi / `price` = Odavaim enne (3.6.7) |
| `ng_played` | `any` | Mänguõhtu – Seni mängitud: `any` = Uued ja tuttavad / `new` = Kõigile uus / `known` = Kõik tunnevad seda (3.6.7) |
| `ng_missing` | 1 | Mänguõhtu – Soovita osta, kui mäng puudub kõige rohkem nii mitmel (0 = mitte kunagi) [0–10] (3.6.7) |
| `ng_price` | 0 | Mänguõhtu – Soovita osta kuni selle hinnani inimese kohta (0 = mis tahes hind) [0–500] (3.6.7) |
| `ng_reviews` | 0 | Mänguõhtu – Arvustused: vähemalt nii mitu protsenti positiivseid (0 = ükskõik) [0–100] (3.6.7) |
| `ng_share` | sees | Mänguõhtu – Arvesta Remote Play Togetheriga mänge, kus piisab ühest eksemplarist (3.6.7) |
| `ng_free` | sees | Mänguõhtu – Näita tasuta mänge, mille keegi peab veel lisama (3.6.7) |
| `ng_most` | 2000 | Mänguõhtu – Küsi poelt kõige rohkem nii mitme mängu kohta [100–20000] (3.6.7) |
| `ng_open` | sees | Mänguõhtu – Loe puuduolev kohe, kui rühm muutub (3.6.7) |
| `ng_names` | sees | Mänguõhtu – Ütle kopeeritud tekstis, kellel mängu pole (3.6.7) |
| `ng_skip` | – | Mänguõhtu – Jäta need mängud vahele (AppID-d) (3.6.7) |
| `ng_hours` | 24 | Mänguõhtu – Poe öeldu kehtib nii mitu tundi [1–168] (3.6.7) |
| `fa_by` | `unlocked` | Võrdle saavutusi – Kohtade alus: `unlocked` = avatud saavutused / `perfect` = mänge 100% juures / `average` = keskmine edenemine (3.2.6) |
| `fa_view` | `friends` | Võrdle saavutusi – Näita enne: `friends` = Sõbrad / `together` = Üks sõber / `games` = Mängude kaupa (3.2.6) |
| `fa_show` | `all` | Võrdle saavutusi – Näita ühe sõbra juures: `all` = kõik mängud / `theirs` = teie sõbral on rohkem / `mine` = teil on rohkem (3.2.6) |
| `fa_open` | sees | Võrdle saavutusi – Loe lehe avamisel see, mis on liiga vana (3.2.6) |
| `fa_secret` | väljas | Võrdle saavutusi – Näita peidetud saavutuste teksti (3.2.6) |
| `fa_started` | väljas | Võrdle saavutusi – Ainult mängud, mida mõlemad on alustanud (3.2.6) |
| `fa_min_total` | 0 | Võrdle saavutusi – Mängud: ainult alates nii mitmest saavutusest (0 = kõik) [0–5000] (3.2.6) |
| `fa_unplayed` | väljas | Võrdle saavutusi – Küsi ka mänguajata mängude kohta (rohkem päringuid Steamile) (3.2.6) |
| `fa_most` | 0 | Võrdle saavutusi – Korraga kõige rohkem nii mitu sõpra (0 = kõik) [0–2000] (3.2.6) |
| `fa_pause` | 1 | Võrdle saavutusi – Paus kahe päringu vahel (sekundites) [0–60] (3.2.6) |
| `fa_single` | 50 | Võrdle saavutusi – Kui Steam vastab ainult mängukaupa: küsi kõige rohkem nii mitme mängu kohta sõbra kohta (0 = mitte ühegi) [0–500] (3.2.6) |
| `fa_hours` | 72 | Võrdle saavutusi – Sõprade saavutused loevad ajakohasena nii mitu tundi [1–720] (3.2.6) |
| `boom_timer_seconds` | 120 | Enesehävitusrežiim – Ohutustaimer (sekundites, vähemalt 120) (2.6.6) |
| `boom_what` | `idle` | Enesehävitusrežiim – Enesehävituse liik. „Päriselt“ tähendab: Steam käivitab mängu nii, nagu oleksite klõpsanud Mängi. Programmid, tööriistad ja värskendust ootavad mängud jäävad välja, samuti kõik, mida kaitsed kinni hoiavad. Teise käivitaja kaudu käivad mängud peate võib-olla ise sulgema. `idle` = Kogu teek idleb / `real` = Kõik installitud mängud päriselt / `both` = Mõlemad: installitud päriselt, ülejäänud idlevad (3.0.2) |
| `boom_phone` | väljas | Enesehävitusrežiim – Telefonid tohivad selle režiimi käivitada. Väljas (soovitatav): ükski telefon ei saa seda käivitada, isegi mitte administraatori telefon. Peatada saab alati. Seda lülitit saab muuta ainult siin arvutis. (3.0.2) |
| `boom_real_pause` | 5.0 | Enesehävitusrežiim – Päris mängud: paus kahe vahel (sekundites) (3.0.2) |
| `boom_real_max` | 0 | Enesehävitusrežiim – Päris mängud: kõige rohkem (0 = kõik) (3.0.2) |
| `boom_real_grace` | 10 | Enesehävitusrežiim – Päris mängud: aeg ise sulgumiseks (sekundites) (3.0.2) |
| `boom_kinds` | game, free, app, tool, extra, family | Enesehävitusrežiim – Mis käivitub (2.6.6) |
| `boom_excluded` | väljas | Enesehävitusrežiim – Käivita ka välistatud mängud (2.6.6) |
| `boom_wave` | 10 | Enesehävitusrežiim – Mänge laine kohta (2.6.6) |
| `boom_wave_pause` | 1.0 | Enesehävitusrežiim – Paus kahe laine vahel (sekundites) (2.6.6) |
| `boom_minutes` | 0 | Enesehävitusrežiim – Lõpeta pärast (minutites, 0 = kuni ma selle peatan) (2.6.6) |
| `boom_min_free_mb` | 0 | Enesehävitusrežiim – Hädapidur: lõpeta, kui jääb alla (MB vaba mälu, 0 = väljas) (2.6.6) |
| `boom_low_priority` | sees | Enesehävitusrežiim – Jäta protsessor esmalt Windowsile ja logile (2.6.6) |
| `boom_resume` | sees | Enesehävitusrežiim – Jätka pärast sellega, mis enne käis (2.6.6) |
| `boom_backup` | sees | Enesehävitusrežiim – Varunda sätted ja andmebaasid enne käivitamist (2.6.6) |
| `boom_beat_seconds` | 1.0 | Enesehävitusrežiim – Krahhilogi: pane olek kirja iga (sekundi tagant) (2.6.6) |
| `boom_keep_logs` | 10 | Enesehävitusrežiim – Alles hoitavad krahhilogid (2.6.6) |
| `mw_on` | sees | Hinnaalarm – Kontrolli jälgimisloendi hindu (soovitatav) (2.6.1) |
| `mw_minutes` | 30 | Hinnaalarm – Kontrolli iga … minuti järel (2.6.1) |
| `mw_desktop` | sees | Hinnaalarm – Teade selles arvutis (2.6.1) |
| `mw_phone` | sees | Hinnaalarm – Teade telefonis (2.6.1) |
| `mw_quiet` | väljas | Hinnaalarm – Vaikne aeg: sel ajal alarme pole (2.6.1) |
| `mw_quiet_from` | 22 | Hinnaalarm – Vaikne alates (tund) (2.6.1) |
| `mw_quiet_to` | 8 | Hinnaalarm – Vaikne kuni (tund) (2.6.1) |
| `mw_quiet_do` | hiljem | Hinnaalarm – Vaikse aja alarmid (2.6.1) |
| `mw_new_drop` | 10 | Hinnaalarm – Anna teada, kui see langeb … % (0 = ei) (2.6.1) |
| `mw_new_rise` | 0 | Hinnaalarm – Anna teada, kui see tõuseb … % (0 = ei) (2.6.1) |
| `mw_new_days` | 7 | Hinnaalarm – Muutus loeb aja jooksul (2.6.1) |
| `mw_new_once` | väljas | Hinnaalarm – Helise ainult üks kord, siis lülita välja (2.6.1) |
| `mw_source` | madalaim | Hinnaalarm – Milline hind loeb (2.6.1) |
| `mw_confirm` | 1 | Hinnaalarm – Helise alles pärast nii mitut kontrolli järjest (2.6.1) |
| `mw_rearm` | 3 | Hinnaalarm – Valmis uuesti helisema, kui hind on tagasi läinud … % (2.6.1) |
| `mw_more` | 10 | Hinnaalarm – Helise uuesti, kui hind liigub veel … % (0 = ei) (2.6.1) |
| `mw_repeat_hours` | 0 | Hinnaalarm – Meenuta iga … tunni järel, kuni see kestab (0 = ei) (2.6.1) |
| `mw_min_sold` | 0 | Hinnaalarm – Helise ainult siis, kui 24 tunni jooksul müüdi vähemalt (2.6.1) |
| `mw_pause` | 8 | Hinnaalarm – Paus kahe päringu vahel (sekundites) (2.6.1) |
| `mw_adapt` | sees | Hinnaalarm – Pärast „liiga palju päringuid“ mine ise aeglasemaks (2.6.1) |
| `mw_rest_minutes` | 5 | Hinnaalarm – Paus pärast „liiga palju päringuid“ (minutites, kahekordistub iga kord) (2.6.1) |
| `mw_log_most` | 200 | Hinnaalarm – Mitu senist alarmi alles hoida (2.6.1) |
| `cleanup_steam_leftovers` | sees | Steami jäägid |

## Kaugjuhtimine telefonist
| Võti | Vaikimisi | Tähendus |
|---|---|---|
| `remote_enabled` | väljas | sees/väljas |
| `remote_port` | 8765 | port |
| `remote_address` (2.2.3) | – | Aadress QR-koodis; tühi = esimene (koduvõrk) |
| `remote_tls` | sees | krüptimine |
| `remote_cert_renew` / `remote_cert_every` / `remote_cert_unit` | `start` / 30 / `days` | sertifikaadi uuendamine |
| `remote_relay` (2.1.6) | väljas | Kodus ja teel olles |
| `remote_relay_url` | – | Postkasti aadress |
| `remote_relay_access` / `remote_relay_key` | – | Postkasti kaks võtit, hoitakse krüptitult |
| `remote_relay_actions` | sees | Juhtimine ka teel olles (väljas: ainult vaatamine) |
| `remote_relay_login` | sees | Steami sisselogimine ka teel olles |
| `remote_relay_log` | sees | Näita logi ka teel olles |
| `remote_phones` (2.5.7) | – | Seotud telefonid koos võtmete ja õigustega, hoitakse krüptitult |
| `remote_new_role` | `control` | Äsja seotud telefonide õigused (`read`, `control`) |
| `remote_relay_admin` | sees | Administraatori telefonid tohivad telefone hallata ka teel olles |
| `remote_control_login` | sees | Juhtimisõigusega telefonid tohivad ka Steami sisse logida |
| `remote_control_settings` (2.9.8) | sees | Juhtimisõigusega telefonid tohivad programmi sätteid muuta. Juurdepääsu, sisselogimiste ja teiste teenuste lehed vajavad alati administraatori telefoni. |
| `remote_sync_phones` (3.1.5) | sees | Seotud telefonidel, mis tohivad sätteid muuta, on selle arvutiga ühised sätted |
| `remote_friends` (3.2.1) | `all` | Telefonid tohivad sõpradega võrdlust näha: `all` = Kõik seotud telefonid / `control` = Ainult juhtimis- või administraatoriõigusega telefonid / `admin` = Ainult administraatori telefonid / `off` = Mitte ükski telefon, ainult see arvuti. Teie sõprade nimed ja tunnid lähevad siis sellest arvutist telefoni, alati krüptitud ühenduse kaudu. Telefon ei salvesta sellest midagi. |
| `remote_friend_achievements` (3.2.6) | `same` | Telefonid tohivad saavutuste võrdlust näha: `same` = Sama mis tundide puhul / `all` = Kõik seotud telefonid / `control` = Ainult juhtimis- või administraatoriõigusega telefonid / `admin` = Ainult administraatori telefonid / `off` = Mitte ükski telefon, ainult see arvuti. Teie sõprade nimed ja nende saavutused lähevad siis sellest arvutist telefoni, alati krüptitud ühenduse kaudu. Steam näitab mõlemat niikuinii kõigile ja telefon ei salvesta sellest midagi. |
| `remote_night` (3.6.7) | `same` | Telefonid tohivad mänguõhtut näha: `same` = Sama mis tundide puhul / `all` = Kõik seotud telefonid / `control` = Ainult juhtimis- või administraatoriõigusega telefonid / `admin` = Ainult administraatori telefonid / `off` = Mitte ükski telefon, ainult see arvuti. Siis lähevad sellest arvutist telefoni teie sõprade nimed ja see, millised mängud neil on, alati krüptitud ühenduse kaudu. Steam näitab mõlemat niikuinii kõigile ja telefon ei salvesta sellest midagi. |
| `remote_paid` (3.3.0) | `admin` | Millised telefonid tohivad makstud hindu näha: `all` = Kõik seotud telefonid / `control` = Ainult juhtimis- või administraatoriõigusega telefonid / `admin` = Ainult administraatori telefonid / `off` = Mitte ükski telefon, ainult see arvuti. Mida ostsite ja mis see siis maksis, läheb sellest arvutist neisse telefonidesse, ainult krüptitud ühenduse kaudu. Makseandmeid ei loeta ega saadeta. |
| `remote_wishes` (3.3.3) | `all` | Millised telefonid tohivad soovinimekirja näha: `all` = Kõik seotud telefonid / `control` = Ainult juhtimis- või administraatoriõigusega telefonid / `admin` = Ainult administraatori telefonid / `off` = Mitte ükski telefon, ainult see arvuti. Loend, selle hinnad ja teie soovid lähevad siis sellest arvutist neisse telefonidesse, ainult krüptitud ühenduse kaudu. Soovi muutmiseks on vaja juhtimisõigusega telefoni. |
| `remote_saves` (3.3.4) | `all` | Millised telefonid tohivad salvestuste varukoopiaid näha: `all` = Kõik seotud telefonid / `control` = Ainult juhtimis- või administraatoriõigusega telefonid / `admin` = Ainult administraatori telefonid / `off` = Mitte ükski telefon, ainult see arvuti. Neisse telefonidesse lähevad ainult mängude nimed ning varukoopiate kuupäev ja suurus, mitte kunagi fail. Juhtimisõigusega telefon saab varundamist ka alustada. |
| `remote_level` (3.3.5) | `all` | Millised telefonid tohivad Steami taset näha: `all` = Kõik seotud telefonid / `control` = Ainult juhtimis- või administraatoriõigusega telefonid / `admin` = Ainult administraatori telefonid / `off` = Mitte ükski telefon, ainult see arvuti. Neisse telefonidesse lähevad teie tase, XP ja odavaima tee märgid. Juhtimisõigusega telefon saab lasta arvutil ka Steamilt uuesti küsida. |
| `remote_steam_check` (3.3.7) | `all` | Telefonid tohivad Steami kontrolli näha: `all` = Kõik seotud telefonid / `control` = Ainult juhtimis- või administraatoriõigusega telefonid / `admin` = Ainult administraatori telefonid / `off` = Mitte ükski telefon, ainult see arvuti. Leht näitab ainult, millised vastused on ootuspärased, mitte kunagi seda, mis neis kirjas on. |
| `remote_shots` (3.3.8) | `all` | Millised telefonid tohivad näha, kui palju ekraanipilte on: `all` = Kõik seotud telefonid / `control` = Ainult juhtimis- või administraatoriõigusega telefonid / `admin` = Ainult administraatori telefonid / `off` = Mitte ükski telefon, ainult see arvuti. Neisse telefonidesse lähevad ainult mängude nimed, arvud, kuupäevad ja suurused. Juhtimisõigusega telefon saab lasta ka uusi pilte kopeerida. |
| `remote_shot_pics` (3.3.8) | `off` | Millised telefonid tohivad ekraanipiltide väikesi pilte näha: `all` = Kõik seotud telefonid / `control` = Ainult juhtimis- või administraatoriõigusega telefonid / `admin` = Ainult administraatori telefonid / `off` = Mitte ükski telefon, ainult see arvuti. Väljas, kuni selle sisse lülitate, sest ekraanipiltidel võib näha olla vestlusi või nimesid. Saadetakse ainult Steami väike eelvaade, umbes 200 pikslit lai, krüptitud ühenduse kaudu ja ainult siis, kui avate rakenduses mängu. Telefon seda ei salvesta. |
| `remote_room` (3.4.0) | `all` | Kes näeb kettaid ja installitud mänge: `all` = Kõik seotud telefonid / `control` = Ainult juhtimis- või administraatoriõigusega telefonid / `admin` = Ainult administraatori telefonid / `off` = Mitte ükski telefon, ainult see arvuti. Telefon saab iga ketta lühinime, selle vaba ruumi ning iga mängu nime, suuruse, oma tunnid, viimase mängimise ja salvestuste varukoopia vanuse. Kaustu mitte. Telefonist ei saa midagi desinstallida. |
| `remote_diary` (3.4.1) | `all` | Kes näeb mängupäevikut: `all` = Kõik seotud telefonid / `control` = Ainult juhtimis- või administraatoriõigusega telefonid / `admin` = Ainult administraatori telefonid / `off` = Mitte ükski telefon, ainult see arvuti. Telefon saab teada, millal te millist mängu ja kui kaua mängisite, ning teie teegi tegelikud tunnid. Telefonist ei saa midagi muuta ega kustutada. |
| `remote_trophies` (3.4.3) | `all` | Trofeekapp telefonides: `all` = Kõik seotud telefonid / `control` = Ainult juhtimis- või administraatoriõigusega telefonid / `admin` = Ainult administraatori telefonid / `off` = Mitte ükski telefon, ainult see arvuti. Telefon saab teie haruldaseimate saavutuste nimed koos mängudega, punktid ja summad. Peidetud mängud jäävad välja. |
| `remote_pile` (3.4.4) | `all` | Kes näeb häbihunnikut: `all` = Kõik seotud telefonid / `control` = Ainult juhtimis- või administraatoriõigusega telefonid / `admin` = Ainult administraatori telefonid / `off` = Mitte ükski telefon, ainult see arvuti. Telefon saab teie mängude nimed koos seisuga, teie enda tunnid, läbimisaja ja selle, millal viimati päriselt mängisite. See saab mängu seisu ka määrata. |
| `remote_gone` (3.4.7) | `all` | Enam mitte müügil olevad mängud telefonides: `all` = Kõik seotud telefonid / `control` = Ainult juhtimis- või administraatoriõigusega telefonid / `admin` = Ainult administraatori telefonid / `off` = Mitte ükski telefon, ainult see arvuti. Telefon saab nende mängude nimed, mis ajast need kadunud on ja teie tunnid neis, soovi korral ka soovinimekirja omad. Peidetud mängud jäävad välja. |
| `remote_addons` (3.4.9) | `all` | Teie mängude DLC-d telefonides: `all` = Kõik seotud telefonid / `control` = Ainult juhtimis- või administraatoriõigusega telefonid / `admin` = Ainult administraatori telefonid / `off` = Mitte ükski telefon, ainult see arvuti. Telefon saab puuduvate DLC-de nimed ja hinnad ning selle, mitu DLC-d teil iga mängu juures on. Peidetud mängud jäävad välja. |
| `remote_launch` (3.5.0) | `control` | Käivitussuvandid telefonides: `all` = Kõik seotud telefonid / `control` = Ainult juhtimis- või administraatoriõigusega telefonid / `admin` = Ainult administraatori telefonid / `off` = Mitte ükski telefon, ainult see arvuti. Ainult lugemiseks: käivitussuvandid võivad käivitada mis tahes programmi, seega saab neid muuta ainult arvutis. Neis olevad paroolid ja võtmed mustatakse, peidetud mängud jäävad välja. |
| `remote_players` (3.5.2) | `all` | Mängijate arvud telefonides: `all` = Kõik seotud telefonid / `control` = Ainult juhtimis- või administraatoriõigusega telefonid / `admin` = Ainult administraatori telefonid / `off` = Mitte ükski telefon, ainult see arvuti. Telefon saab teie mängude nimed, kui palju inimesi neid mängib, ja teie enda tunnid. Peidetud mängud jäävad välja. |
| `remote_cloud` (3.5.3) | `all` | Steami pilv telefonides: `all` = Kõik seotud telefonid / `control` = Ainult juhtimis- või administraatoriõigusega telefonid / `admin` = Ainult administraatori telefonid / `off` = Mitte ükski telefon, ainult see arvuti. Telefonid näevad mänge ning nende failide arvu ja suurust, mitte kunagi failinimesid ega sisu. Koopiad lähevad alati arvutisse. Peidetud mängud jäävad välja. |
| `remote_jotter` (3.5.5) | `control` | Mängumärkmed telefonides: `all` = Kõik seotud telefonid / `control` = Ainult juhtimis- või administraatoriõigusega telefonid / `admin` = Ainult administraatori telefonid / `off` = Mitte ükski telefon, ainult see arvuti. Telefon saab kõik, mida kirjutasite, teie hinded, seisud ja tunnid, alati krüptitult. Sellest ei jäta ta endale midagi. Telefonid, mis tohivad juhtida, saavad ka kirjutada. Peidetud mängud jäävad välja. |
| `remote_shops` (3.5.6) | `all` | Teiste poodide mängud telefonides: `all` = Kõik seotud telefonid / `control` = Ainult juhtimis- või administraatoriõigusega telefonid / `admin` = Ainult administraatori telefonid / `off` = Mitte ükski telefon, ainult see arvuti. Telefon saab nimed, poed, kas mäng on installitud, teie tunnid ja vaste Steamis. Kausta ei saa see kunagi. Peidetud mängud jäävad välja. |
| `remote_companions` (3.5.8) | `control` | Mängude programmid telefonides: `all` = Kõik seotud telefonid / `control` = Ainult juhtimis- või administraatoriõigusega telefonid / `admin` = Ainult administraatori telefonid / `off` = Mitte ükski telefon, ainult see arvuti. Telefon näeb programmide nimesid, kas need on avatud ja mis viimati juhtus, mitte kunagi faili ega kausta. Telefonid, mis tohivad juhtida, saavad programmi sisse või välja lülitada. Lisada ega käivitada nad seda ei saa. |
| `remote_mods` (3.5.9) | `all` | Töökoja modid telefonides: `all` = Kõik seotud telefonid / `control` = Ainult juhtimis- või administraatoriõigusega telefonid / `admin` = Ainult administraatori telefonid / `off` = Mitte ükski telefon, ainult see arvuti. Telefonid näevad mode koos seisu ja suurusega, mitte kunagi selle arvuti kausta. Koopiad tulevad alati arvutisse. Peidetud mängud jäävad peitu. |
| `remote_downloads` (3.4.6) | `all` | Kes näeb Steami allalaadimisi: `all` = Kõik seotud telefonid / `control` = Ainult juhtimis- või administraatoriõigusega telefonid / `admin` = Ainult administraatori telefonid / `off` = Mitte ükski telefon, ainult see arvuti. Telefon saab selle nimed ja suurused, mida Steam laadib ja on laadinud, kiiruse ning selle, kas idlemine teeb ruumi. Kaustu mitte. Telefon, mis tohib juhtida, saab lasta idlemisel ruumi teha või jätkata. |
| `remote_read_log` | sees | Ainult vaatamisõigusega telefonid tohivad logi näha |
| `remote_phone_note` | sees | Teade selles arvutis, kui telefon seotakse |
| `remote_away_days` | 0 | Logi välja telefonid, mida pole nähtud nii mitu päeva (0 = mitte kunagi) |
| `remote_patch_show` (2.9.4) | sees | Näita Androidi telefonide turvavärskenduse kuupäeva |
| `remote_patch_days` | 90 | Märgi turvavärskendused, mis on vanemad kui nii mitu päeva (0 = mitte kunagi) |
| `remote_relay_pair` (2.7.2) | sees | Seo uusi telefone postkasti kaudu |
| `remote_invite_minutes` | 10 | Sidumine kõikjalt: QR-koodi kehtivus minutites |
| `remote_invite_phones` | 1 | Sidumine kõikjalt: telefone, mida üks QR-kood sisse laseb |
| `chat_on` (2.5.8) | sees | Sõnumside selle arvuti ja telefonide vahel |
| `chat_between` | sees | Telefonid tohivad omavahel kirjutada |
| `chat_read_only` | sees | Telefonid, mis tohivad ainult vaadata, võivad kirjutada |
| `chat_road` | sees | Ka teel olles, teie Cloudflare'i postkasti kaudu |
| `chat_receipts` | sees | Anna teistele teada, mida olen lugenud |
| `chat_sound` | sees | Heli uute sõnumite puhul |
| `chat_secret` | väljas | Kata uued sõnumid (täiesti salajane) |
| `chat_enter` | sees | Enter saadab, Shift + Enter teeb uue rea |
| `chat_note` | `name` | Teavitus uute sõnumite kohta (`off`, `some`, `name`, `full`) |
| `chat_burn` | 0 | Uued sõnumid hävitavad end pärast lugemist (`0`, `10`, `60`, `3600`, `86400`) |
| `chat_keep_days` | 0 | Kustuta sõnumid sellest seadmest pärast (`0`, `1`, `7`, `30`, `90`, `365`) |
| `chat_days` | 14 | Kohale toimetamata sõnumid ootavad (`1`, `7`, `14`, `30`) |
| `chat_key_days` | 7 | Uus kirjavõti pärast (`1`, `7`, `30`) |
| `chat_sync_what` (2.9.5) | `note, receipts, secret, burn, keep, keys, groups` | Samad sätted kõigis seadmetes: Jagatakse sõnumsidest (`note` = Teavitus uute sõnumite kohta, `receipts` = Anna teistele teada, mida olen lugenud, `secret` = Kata uued sõnumid (täiesti salajane), `burn` = Uued sõnumid hävitavad end pärast lugemist, `keep` = Kustuta sõnumid sellest seadmest pärast, `keys` = Uus kirjavõti pärast, `groups` = Muuda rühmi igast seadmest) |
| `chat_sync_more` (2.9.7) | `news_others, news_tests, net_ask, update_told, update_back` | Samad sätted kõigis seadmetes: Jagatakse muudest sätetest (`news_others` = `update_log_others`, `news_tests` = `update_log_tests`, `net_ask` = `net_public_ip`, `update_told` = `update_tell_after`, `update_back` = `update_back_updates`) |
| `ping_keep` (2.3.3) | sees | Hoia pingide ajalugu |
| `ping_keep_days` | 365 | Hoia pinge alles (päevades). 0 = igavesti. Alles hoitakse kõige rohkem 4000 uusimat mõõtmist. |
| `nb_way` (2.9.6) | `calm` | Millal peaks teade tulema? `calm` = Koondatult, kohe kui midagi uut enam ei tule (soovitatav), `every` = Koondatult, kindla intervalliga, `daily` = Koondatult, üks kord päevas, `each` = Kohe, igaüks eraldi (palju teateid) |
| `nb_kinds` | `free, game` | Mida koondada: `free` = Lisati uusi tasuta pakette, `game` = Mäng jõudis eesmärgini, `other` = Kõik muu (Steami sündmused, hinnad, internetikatkestus …) |
| `nb_quiet_minutes` / `nb_max_minutes` | 5 / 60 | Midagi uut pole tulnud (minutites) / Aga ära oota kauem kui (minutites) |
| `nb_every_minutes` / `nb_hour` | 60 / 18 | Intervall (minutites) / Mis tunnil (0–23) |
| `nb_names` | 5 | Nimeta nii mitu paketti või mängu (0 = ainult arv) |
| `nb_ver_way` (4.0.2) | `pace` | Selle programmi uued versioonid: `pace` = Esimene kohe, järgmised koos (soovitatav), `daily` = Koondatult, üks kord päevas, `each` = Kohe, igaüks eraldi (palju teateid) |
| `nb_ver_hours` / `nb_ver_hour` | 6 / 18 | Järgmine teade kõige varem pärast (tundi) / Mis tunnil (0–23) |
| `push_enabled` (1.8.8) | väljas | Saada teated telefoni |
| `push_tell` | `game, finished, stopped, standby, free, notice, offline` | Millest teatada: `game` = Mäng jõudis eesmärgini, `finished` = Kõik on valmis, `stopped` = Peatatud, kuigi tööd on veel jäänud, `standby` = Uute mängude ootel, `free` = Lisati uusi tasuta pakette, `notice` = Steami sündmused (soodusmüügid, kleebised, kuupäevad), `offline` = Alarm: arvutiga pole enam ühendust, `started` = Midagi käivitati |
| `push_topic` | – | Privaatne kanal (hoidke saladuses nagu parooli) |
| `push_server` / `push_token` | `https://ntfy.sh` / – | ntfy server / Juurdepääsutoken (valikuline) |
| `push_offline_minutes` / `push_offline_running` | 30 / sees | Võrguühenduseta alarm pärast (minutites) / Võrguühenduseta alarm ainult siis, kui midagi käib |
| `push_names` / `push_pc_name` | sees / väljas | Maini mängude nimesid / Maini selle arvuti nime |
| `push_collect_minutes` | 5 | Kogu lõpetatud mänge (minutites, 0 = teata kohe) |
| `push_priority` | 3 | Tähtsus (1 = ilma helita, 5 = kiire) |
| `push_quiet` / `push_quiet_from` / `push_quiet_to` | väljas / 22 / 8 | Vaikne aeg: saabub ilma helita / Vaikne alates (tund) / Vaikne kuni (tund) |
| `push_alarm_loud` | väljas | Võrguühenduseta alarm võib heliseda ka siis |
| `push_day_max` | 100 | Teateid päevas kõige rohkem |
| `push_click` | sees | Teate puudutamine avab meie telefonirakenduse |
| `out_discord_on` / `out_telegram_on` / `out_home_on` / `out_web_on` | väljas | Uudised Discordi, Telegrami ja mujale – Saada uudised siia (2.6.0) |
| `out_discord_tell` / `out_telegram_tell` / `out_home_tell` / `out_web_tell` | `game, finished, stopped, standby, free, event, check, limit, net, morning, price, giveaway, release, news, power, paid, cards, wish, saves, level, steam, shots, room, diary, trophy, pile, download, gone, addon, players, cloud, mods, shops` | Millest teatada: `game` = Mäng jõudis eesmärgini, `finished` = Kõik on valmis, `stopped` = Peatatud, kuigi tööd on veel jäänud, `standby` = Uute mängude ootel, `free` = Lisati uusi tasuta pakette, `event` = Steami sündmused (soodusmüügid, kleebised, kuupäevad), `check` = Komistustraat: jälgi mänguaega, `limit` = Kõik Steami kohad on täis, `net` = Internetikatkestus, `morning` = Hommikuaruanne, `price` = Hinnaalarm, `giveaway` = Teiste poodide tasuta mängud, `release` = Ilmumiskalender, `news` = Teie mängude uudised, `power` = Arvuti uni, `started` = Midagi käivitati, `paid` = Makstud hinnad (3.3.0), `cards` = Kaardivalvur (3.3.1), `wish` = Soovinimekiri ja pakkumiste alarm (3.3.3), `saves` = Varunda salvestused automaatselt (3.3.4), `level` = Steami tase (3.3.5), `steam` = Steami kontroll (3.3.7), `shots` = Kopeeri ekraanipildid automaatselt (3.3.8), `room` = Ruumi tegemine täis ketastel (3.4.0), `diary` = Mängupäevik (3.4.1), `trophy` = Trofeekapp (3.4.3), `pile` = Häbihunnik (3.4.4), `download` = Steami allalaadimised (3.4.6), `gone` = Enam mitte müügil (3.4.7), `addon` = Teie mängude DLC-d (3.4.9), `players` = Mängijate arvud (3.5.2), `cloud` = Salvestused Steami pilves (3.5.3), `mods` = Töökoja modid (3.5.9), `shops` = Teiste poodide mängud (3.5.6) |
| `out_discord_names` / `out_telegram_names` / `out_home_names` / `out_web_names` | sees | Maini mängude nimesid |
| `out_discord_silent` / `out_telegram_silent` / `out_home_silent` / `out_web_silent` | väljas | Saabugu alati ilma helita |
| `out_discord_url` / `out_discord_card` | – / sees | Discord: Veebihaagi URL (hoidke saladuses) / Värvilise kaardina lihtteksti asemel |
| `out_telegram_token` / `out_telegram_chat` / `out_telegram_topic` | – / – / 0 | Telegram: Teie boti token / Vestluse number või @kanal / Grupi teema (number, 0 = pole) |
| `out_home_way` | `panel` | Home Assistant: Saabub kujul: `panel` = Märge Home Assistantis, `notify` = Teade seadmele (notify), `event` = Sündmus automaatikatele, `webhook` = Veebihaak (ilma tokenita) |
| `out_home_url` / `out_home_token` / `out_home_service` / `out_home_hook` | – | Home Assistanti aadress / Pikaealine juurdepääsutoken / Teenus, näiteks mobile_app_my_phone / Veebihaagi ID (hoidke saladuses) |
| `out_web_url` / `out_web_token` | – | Teie enda aadress (veebihaak): Aadress (https://…) / Juurdepääsutoken (valikuline, saadetakse Bearerina) |
| `out_web_form` | `json` | Vorming: `json` = JSON kõigi üksikasjadega, `slack` = Slack (ka Mattermost, Rocket.Chat), `text` = Lihttekst |
| `out_home_alive` / `out_web_alive` | 0 | Elumärk iga (minuti järel, 0 = pole) |
| `out_quiet` / `out_quiet_from` / `out_quiet_to` | väljas / 22 / 8 | Vaikne aeg: saabub ilma helita / Vaikne alates (tund) / Vaikne kuni (tund) |
| `out_collect_minutes` / `out_pc_name` / `out_day_max` | 5 / väljas / 200 | Kogu lõpetatud mänge (minutites, 0 = teata kohe) / Maini selle arvuti nime / Teateid päevas kõige rohkem |
| `phone_login` (2.0.3) | sees | Steami sisselogimine telefoniga: Luba sisselogimine telefoniga |
| `phone_login_keep` | sees | Hoia seda sisselogimist krüptitult ja uuenda ise |
| `phone_login_notify` | sees | Anna telefonile teada, kui sisselogimist on vaja |
| `phone_login_screen` | sees | Näita QR-koodi arvuti ekraanil |
| `phone_login_warn` | sees | Hoiata varakult, kui sisselogimine ei saa end enam uuendada |
| `phone_login_minutes` | 5 | Oota kinnitust (minutites) (1–30) |
| `phone_login_name` | – | Nimi, mida Steam selle arvuti kohta näitab (tühi = automaatne) |
| `morning_enabled` (1.9.6) | sees | Hommikuaruanne: Saada aruanne |
| `morning_hour` / `morning_minute` | 8 / 0 | Tund (0–23) / Minut (0–59) |
| `morning_days` | [0,1,2,3,4,5,6] | Nendel päevadel |
| `morning_late_hours` | 6 | Arvuti oli väljas: saada see ikka kuni nii mitu tundi hiljem (0 = ainult õigel ajal) |
| `morning_parts` | `hours, games, free, ach, errors, now, total, joke` | Mida see sisaldab: `hours` = Mängitud tunde, `games` = Enim tundidega mängud, `free` = Uued tasuta mängud, `ach` = Uued saavutused, `errors` = Vead, `now` = Mis praegu käib, `total` = Mänguaeg kokku, `joke` = Lõpulause |
| `morning_top` | 3 | Nimesid reas kõige rohkem |
| `morning_skip_empty` | väljas | Ära saada midagi, kui midagi pole juhtunud |
| `morning_phone` / `morning_desktop` | sees / väljas | Teade telefonis / Teade selles arvutis |
| `morning_push_names` | väljas | Saada mängude nimed ka võõra tõuketeenuse serveri (ntfy) kaudu |

## AI-abilised (MCP)
| Võti | Vaikimisi | Tähendus |
|---|---|---|
| `ai_enabled` | väljas | AI-abilised sees/väljas |
| `ai_control` | väljas | luba juhtimine (väljas = ainult lugemine) |
| `ai_port` | 8766 | port (ainult 127.0.0.1) |
| `ai_key` | – | lõpp-punkti võti |
| `ai_blocked_tools` | `[]` | Mida AI kasutada tohib: Kui eemaldate linnukese, ei näe ükski AI-rakendus seda enam. Soovitatav: kõik märgitud. |
| `ai_max_page` | 200 | Kõige rohkem kirjeid vastuse kohta (10–1000) |
| `ai_lock_tries` | 10 | Valesid võtmeid enne lukustumist (3–100) |
| `ai_lock_seconds` | 60 | Lukustusaeg sekundites (10–3600) |
| `ai_plugin_link` | väljas | Las Claude'i laiendus/plugin leiab aadressi ja võtme ise (fail ainult teie kasutajakontole) |

## Brauserilaiendus (2.7.8)

Näitab brauseris Steami lehtedel, kui kaugel mäng siin on: tunnid, eesmärk, saavutused, kas käib või mitte. Üks klõps käivitab või peatab selle.

| Võti | Vaikimisi | Tähendus |
|---|---|---|
| `browser_enabled` | väljas | Lase brauserilaiendus sisse |
| `browser_control` | sees | Laiendus tohib mänge käivitada ja peatada. Väljas: see ainult vaatab. Saavutusi ei saa see kunagi avada ja mängud, mille olete välja jätnud, jäävad välja. |
| `browser_port` | 8767 | port (ainult 127.0.0.1) |
| `browser_key` | – | lõpp-punkti võti |
| `browser_lock_tries` | 10 | Valesid võtmeid enne lukustumist (3–100) |
| `browser_lock_seconds` | 60 | Lukustusaeg sekundites (10–3600) |

## Käsurida ja serverirežiim (1.5.5)
| Võti | Vaikimisi | Tähendus |
|---|---|---|
| `cli_enabled` | sees | See aken vastab käsureale (soovitatav) |
| `cli_achievements` | sees | Käsud tohivad alustada saavutuste avamist (iga kord ainult koos parameetriga --yes) |
| `server_start` | `playtime` | Serverirežiim käivitab `playtime` / `achievements` / `both` / `resume` / `none` |
| `server_wait_minutes` | 10 | Minuteid, kui kaua alguses Steami ja selle sisselogimist oodata (0 = igavesti) |
| `server_check_seconds` | 60 | Sekundeid kahe vaatamise vahel, kas Steam on veel olemas (0 = mitte kunagi) |
| `server_status_minutes` | 30 | Minuteid kahe olekurea vahel logis (0 = mitte kunagi) |
| `server_exit_when_done` | väljas | Lõpeta serverirežiim, kui midagi pole enam teha |
| `server_remote` | sees | Serverirežiim teenindab ka kaugjuhtimist telefonist (kui see on sisse lülitatud) |
| `server_ai` | sees | Serverirežiim teenindab ka AI-abilisi (kui need on sisse lülitatud) |

## Vahemälud
**Kõik jaotises Sätted → „Vahemälu ja Steami kataloog“:** inventari, ajaloo, turuhindade, mängukomplektide, ProtonDB, läbimisaja, saavutuste määrade, pere, edetabelite, pingide ja piltide valikud olid laiali teistel lehtedel ja akendes. Nüüd on need siin, teemade kaupa; kõik teie väärtused jäid samaks. (2.4.3)

| Võti | Vaikimisi | Tähendus |
|---|---|---|
| `cache_storage` | `file` | `file` = `steam_cache.db`, `memory` = ainult mälus, ehitatakse pärast iga käivitamist uuesti (1.3.1) |
| `catalog_memory` | `auto` | kui palju Steami kataloogist on muutmälus: `full` = kõik, `part` = ainult aktiivne osa, `auto` = sõltub paigaldatud muutmälust (2.0.2) |
| `catalog_memory_auto_gb` | `24` | `auto`: kõik muutmällu alates nii mitmest GB-st (2–1024) |
| `catalog_memory_entries` | `5000` | `part`: rakendused, mille täielikud andmed jäävad muutmällu (500–400000) |
| `cache_refresh` | `{}` | värskendamise reegel vahemälu kohta: `auto`, `never` või iga N `minutes`/`hours`/`days` järel, kui see on täis; vähemalt 60 min (kataloog, profiili kontroll, tasuta paketid) või 15 min (1.3.1) |
| `catalog_prices` | `false` | hoia kataloogi iga tasulise rakenduse praegust ja seni madalaimat hinda, kõige rohkem kord päevas (1.3.1) |
| `profile_scan_scope` | `catalog` | milliseid mänge Steami profiili kontroll katab: `library` = ainult teie teek, `catalog` = teie teek, siis ülejäänud Steami kataloog (soovitatav); selle vastused püsivad värsked vähemalt 7 päeva, mida iganes `cache_refresh` ütleb (1.4.6) |
| `profile_page_delay` | `2.0` | sekundeid kahe poelehe vahel Steami profiili kontrollis, 1–60 (1.4.6) |

## Idlemise ajakavad
| Võti | Vaikimisi | Tähendus |
|---|---|---|
| `schedule_enabled` | `false` | ajakavad sees/väljas (1.3.8) |
| `schedule_rules` | `[]` | kuni 50 reeglit: `name`, `enabled`, `action` (`allow`/`block`), `days` (0 = esmaspäev), `start`/`end` (`HH:MM`, lõpp enne algust = üle kesköö, võrdsed = terve päev), `modes` (`playtime`, `achievements`, `cards`, `free`), `date_from`/`date_until` (`YYYY-MM-DD[ HH:MM]`), `max_parallel` (0 = muutmata) |
| `schedule_modes` | `{}` | funktsioonide kaupa: `outside` (`pause`, `stop`, `ignore`) ja `auto_start` |
| `schedule_log` | `true` | kirjuta iga lülitus logisse |
| `schedule_apply_parallel` | `true` | reeglid võivad korraga käivate mängude arvu vähendada |

## Logi
| Võti | Vaikimisi | Tähendus |
|---|---|---|
| `debug_log_level` | `important` | `off` / `important` / `all` |
| `log_rotate_mb` | 10 | jaga logi sellest suurusest, 0 = mitte kunagi |
| `log_keep_files` | 3 | mitu vana osa alles hoitakse, 0 = kõik |

## Statistika ja saavutuste redaktor (1.3.7)
| Võti | Vaikimisi | Tähendus |
|---|---|---|
| `stats_editor_enabled` | `true` | paku statistika redaktorit (paremklõps → *Muuda statistikat*) |
| `stats_confirm` | `always` | küsi enne salvestamist: `always` / `warnings` / `never` |
| `stats_respect_limits` | `true` | järgi mängu min./max |
| `stats_respect_increment_only` | `true` | järgi reeglit „tohib ainult kasvada“ (`false` = ainult hoiata) |
| `stats_respect_max_change` | `true` | hoiata hüpetest, mis on suuremad, kui mäng ühe salvestusega lubab |
| `stats_edit_protected` | `false` | muuda kaitstud statistikat ikkagi |
| `stats_show_protected` / `stats_show_avgrate` | `true` / `true` | näita kaitstud statistikat / keskmisi määrasid |
| `stats_warn_percent` / `stats_warn_absolute` | 1000 / 1000000 | hoiata nii mitme protsendi suurusest muutusest / selle koguse võrra, 0 = mitte kunagi |
| `stats_backup` / `stats_backup_keep` | `true` / 20 | varunda enne salvestamist / mitu varukoopiat mängu kohta alles hoitakse, 0 = kõik |
| `stats_reset_enabled` / `stats_reset_achievements_too` | `false` / `false` | näita *Lähtesta kõik* / lähtesta ka saavutused |
| `stats_save_wait_seconds` | 5 | sekundeid oodata, kuni Steam on salvestanud |
| `stats_float_decimals` | 2 | näidatavaid kümnendkohti |
| `achv_confirm` / `achv_fetch_percent` | `true` / `true` | küsi enne avamist/lukustamist / laadi ülemaailmsed protsendid |
| `achv_default_filter` | `all` | filter avamisel: `all` / `unlocked` / `locked` / `reachable` / `closed` |
| `achv_allow_protected` | `false` | muuda kaitstud saavutusi ikkagi |
| `achv_allow_closed` | `false` | Proovi ka puuduvate DLC-de ja arhiivitud saavutusi (2.5.9) |
