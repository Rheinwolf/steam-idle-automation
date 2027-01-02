# Beállítások leírása

Minden beállítás az adatmappa `config.json` fájljában van. A `code` írással szedett név a kulcs a fájlban.

Széles képernyőn a Beállítások oldal legfeljebb három oszlopban mutatja a csoportjait: Python: körülbelül 2100 px ablakszélességtől (kettő 1300 px-től). Keskenyebb ablakokban egy oszlop marad.

## Általános
| Kulcs | Alapértelmezett | Jelentés |
|---|---|---|
| `api_key` | üres | Steam webes API-kulcs (nem kötelező, 32 karakter) |
| `steam_id` | auto | a 17 számjegyű SteamID64-ed |
| `language` | auto | a program nyelve: üres = a rendszer nyelve (különben angol), vagy ezek egyike: `en` `de` `fr` `es` `it` `pt-BR` `nl` `pl` `ru` `uk` `tr` `ja` `zh-CN` `zh-TW` `ko` `ar` `hi` `id` `vi` `th` `bn` `ur` `es-419` `pt-PT` `ms` `cs` `hu` `ro` `sv` `el` `bg` `da` `fi` `nb` `hr` `sk` `lt` `sl` `lv` `et` `ga`; újraindítás után érvényes (1.4.0) |
| `language_autofetch` | be | A hiányzó nyelvek automatikus letöltése. A kiválasztott nyelv, a frissítés után elavult nyelv, és egy kérdező telefon nyelve. E nélkül csak akkor, ha te mondod. (3.6.0) |
| `setup_show` | `first` | A beállítási segéd megjelenítése: `first` (Csak az első alkalommal), `always` (Minden indításkor), `never` (Soha). Lépésről lépésre végigmegy a legfontosabb beállításokon. Ha a program a számítógéppel együtt vagy frissítés után indul, soha nem nyílik meg magától. (2.9.1) |
| `steam_path` | auto | Steam-mappa |
| `steam_library` | `steamclient` | `steamclient` = a Steam saját `steamclient64.dll` fájlja (ajánlott); `game` = hibakeresés: egy játék `steam_api64.dll` fájlja, különben a Steamé. A régi `auto` értékből `steamclient` lesz |
| `check_updates` | be | `update_mode` = `off`: Az új verziókat továbbra is keresse, de csak szóljon |
| `update_mode` | `load` | Automatikus frissítések: `off` = Ki, `load` = Csak töltse le, és szóljon, ha a frissítés készen áll (ajánlott), `auto` = Telepítés magától, a futó játékok mennek tovább (1.7.7) |
| `update_check_start` / `update_check_plan` | true / `every` | Keressen frissítéseket a program indulásakor / Futás közben keressen frissítéseket: `every` = Időről időre újra (ajánlott), `push` = Amint megjelenik egy verzió (push) (1.7.7, 1.8.5) |
| `update_check_every` / `update_check_unit` | 6 / `hours` | Keresés ennyinként (1–999) / Egység: `minutes` = perc, `hours` = óra, `days` = nap, `weeks` = hét, `months` = hónap (30 nap) (1.7.7) |
| `update_push_rest_hours` / `update_push_spread_seconds` | 24 / 30 | Push: a biztonság kedvéért így is nézze meg ennyi óránként / Push: az üzenet után várjon véletlen ideig, legfeljebb ennyi másodpercig (1.8.5) |
| `update_install_when` / `update_quiet_minutes` | `unused` / 5 | Jó pillanat: `unused` = Ha egy ideje nem használtam ezt a programot (ajánlott), `away` = Ha senki sincs a PC-nél (nincs egér, nincs billentyűzet), `no_games` = Ha itt nem fut játék, `start` = Csak közvetlenül a program indítása után, `now` = Azonnal, amint letöltődött / Ennyi ideig várjon használat nélkül (perc) (1.7.7) |
| `update_hours_on` / `update_hours_from` / `update_hours_to` | false / 2 / 7 | Csak a nap bizonyos óráiban telepítsen / Ettől (óra, 0–23) / Eddig (óra, 0–23) (1.7.7) |
| `update_countdown_seconds` / `update_later_hours` / `update_tell_after` | 30 / 4 / true | Ennyivel előtte jelezze (másodperc, 0 = egyáltalán ne) / A „Később” azt jelenti: kérdezzen újra ennyi óra múlva / Utólag szóljon, mi települt (1.7.7) |
| `qt_update_note` | `system` | Frissítési értesítések megjelenítése: `system` = Windows-értesítésként, `window` = A program ablakában, `both` = Mindkettő. Ha a Windows megtartja magának az értesítést (kikapcsolva, fókusz munkamenet), akkor az ablakban jelenik meg. (2.3.5) |
| `qt_title_update` / `qt_title_log` | true / true | Frissítés gomb a címsorban / Változásnapló gomb a címsorban (2.3.5) |
| `qt_title_click` | `now` | Kattintás a „Frissítés erre: v…” gombra: `now` = Azonnal frissít, `window` = Előbb megmutatja, mi az új (2.3.5) |
| `qt_update_card` | true | Kis kártya, amíg az ablak egy frissítés miatt nincs itt. Jelzi, hogy frissítés fut. Nem látszik, ha az ablak rejtve volt vagy kis méretben. (2.3.5) |
| `update_min_age_hours` / `update_min_gap_hours` | 0 / 0 | Csak a legalább ennyi órája megjelent verziókat telepítse / Legalább ennyi idő teljen el két automatikus frissítés között (óra) (1.7.7) |
| `update_unfinished` | `previous` | Ha a legújabb verzió még készül: `previous` = Vegye a legújabb kész verziót (ajánlott), `wait` = Várjon a legújabb verzióra, `early` = Vegye át, amint megvan az ehhez a PC-hez való fájl (1.7.1) |
| `update_pending_minutes` | 15 | Amíg egy verzió készül, nézze meg újra ennyi percenként (1.7.1) |
| `update_log_language` / `update_log_others` / `update_log_tests` | "" / false / false | A változásnapló nyelve ("" = Ugyanaz, mint a programé) / Változásnapló: a telefonos alkalmazás is látszódjon / Változásnapló: az új tesztekről szóló sorok is látszódjanak (1.7.1) |
| `update_back_updates` | "stay" | Automatikus frissítések visszaváltás után: `stay` = Ki, de az új verziókról továbbra is szóljon / `quiet` = Ki, és új verziókat se keressen / `keep` = Maradjanak, ahogy vannak (rögtön újra felhozhatják a programot) (2.2.0) |
| `update_back_backup` / `update_back_keep` | true / 5 | A beállítások és listák másolása visszaváltás előtt / Ennyi ilyen másolat maradjon meg, 1–50 (2.2.0) |
| `setup_live_update` / `setup_live_wait_minutes` | true / 10 | Az általad elindított telepítő futás közben is frissítheti a programot: a játékok mennek tovább, a program magától újraindul. Ki: a telepítő kérdez, és előbb bezárja a programot, mint eddig. A játékok ilyenkor leállnak. / Legfeljebb ennyit várjon a telepítőre (perc), 1–60 (1.7.3) |
| `autostart` | ki | indulás a PC-vel (kiadásonként egy bejegyzés a bejelentkezéshez) |
| `autostart_resume` | be | újraindítás után az addig futó módok folytatása |
| `autostart_minimized` | be | kis méretben induljon, ha a PC-vel indul |
| `autostart_delay` | 60 | ennyi másodperc várakozás bejelentkezés után a folytatás előtt (0–900); a Steamre is vár |
| `start_order` | `staged` | `staged` = előbb az ablak és az áttekintés, a többi egyenként, `together` = minden egyszerre (2.0.4) |
| `start_wait_seconds` | `3` | `staged`: ennyi másodperc várakozás, miután az áttekintés megvan (0–120) |
| `start_pause_seconds` | `2` | `staged`: ennyi másodperc két rész között (0–60) |
| `start_limit_seconds` | `90` | `staged`: folytatás az áttekintés nélkül ennyi másodperc után (10–600) |
| `start_pages` | `quiet` | Az áttekintés mögötti oldalak: `quiet` = Az indulás után, egy nyugodt pillanatban (ajánlott) · `needed` = Csak amikor megnyitom őket (memóriát takarít meg) · `together` = Mind, mielőtt az ablak megjelenik (2.5.6) |
| `start_pages_seconds` | `1` | `quiet`: Ennyi ideig nyugodjon az egér a következő oldal előtt (másodperc) (0–30) (2.5.6) |
| `close_action` | megkérdezés | mit tegyen az ablak X gombja: `ask`, `tray` (fusson tovább az óra mellett) vagy `quit` |
| `minimize_to_tray` | ki | a kis méret gombja is az óra mellé rejtse az ablakot |
| `tray_always` | be | Mindig látszódjon az ikon az óra mellett, amíg a program fut (1.8.7) |
| `tray_keep_shown` | be | Az ikon maradjon bekapcsolva a tálcabeállításokban (2.7.0) |
| `remember_window` | be | megnyitás ugyanazon a monitoron, helyen és méretben, teljes méretben/teljes képernyőn, mint legutóbb |
| `stop_all_buttons` | `both` | Gombok az ablakban (1.9.7): `both` = Mindkettő (ajánlott) / `stop` = Csak a „Minden leállítása” / `quit` = Csak a „Minden leállítása és kilépés” / `none` = Egyik sem (az óra melletti menüben megmarad) |
| `stop_all_hold` | `manual` | Az automatikus indítások utána: `manual` = Pihenjenek, amíg el nem indítok valamit (ajánlott) / `minutes` = Pihenjenek egy megadott ideig / `none` = Azonnal engedélyezve (egy időzítés újra elindulhat) |
| `stop_all_hold_minutes` | 60 | Pihenő percben |
| `stop_all_parts` | `playtime, achievements, free, cards, tools, events, pictures, scans` | Mit állít le a „Minden leállítása”: `playtime` = Játékidő / `achievements` = Teljesítmények / `free` = Free Packages / `cards` = Játékkártyák / `tools` = Piac, kulcsok és licenctakarítás / `events` = Eseménysegéd / `pictures` = Áruházi képek letöltése / `scans` = Keresések (katalógus, ingyenes lista, árak, kívánságlista) |
| `stop_all_ask` | `never` | Kérdezzen rá a leállítás előtt: `never` = Soha, egy kattintás elég (ajánlott) / `running` = Csak amíg fut valami / `always` = Mindig |
| `stop_quit_ask` | `never` | Kérdezzen rá leállítás és kilépés előtt: `never` = Soha, egy kattintás elég (ajánlott) / `running` = Csak amíg fut valami / `always` = Mindig |
| `stop_quit_wait_seconds` | 15 | Ennyi másodpercet kapnak a játékok a rendes befejezésre kilépéskor |
| `stop_quit_resume` | be | A következő automatikus indítás folytassa, ami futott |
| `stop_quit_server` | be | A háttérben futó kiszolgálómódot is állítsa le |
| `ui_window` | `qt` | Python (1.5.8–2.2.7): melyik ablak nyíljon meg. A 2.2.8 óta hatástalan, már csak a Qt-ablak van |
| `qt_design`, `qt_theme`, `qt_accent`, `qt_glow*` | `fluent`, `auto`, `#66c0f4`, `window` | Python (1.5.8): dizájn, saját színek és a körbefutó fény (hely, stílus, színek, sebesség, szélesség …) |
| `rgb_sync` (2.0.9) | ki | Python: A PC világításának összehangolása a programmal. Kísérleti: valódi RGB-eszközökkel még nincs kipróbálva. Akár működik nálad, akár nem, jelezd nekünk egy GitHub-bejegyzésben. |
| `rgb_source` | `auto` | Kapcsolat: `auto` = Automatikus: OpenRGB, különben Windows, `openrgb` = Csak OpenRGB, `windows` = Csak Windows Dynamic Lighting |
| `rgb_host` / `rgb_port` | `127.0.0.1` / 6742 | Az OpenRGB-kiszolgáló címe / Az OpenRGB-kiszolgáló portja |
| `rgb_effect` | `app` | Effekt: `app` = Mint az ablakban, `loop`, `comet`, `pulse`, `static` |
| `rgb_colors` | `app` | Színek: `app` = Mint az ablakban, `design`, `accent`, `rainbow` |
| `rgb_spread` | `device` | Hogyan oszlik el a fény: `device` = Minden eszköz egy teljes kört mutat, `chain` = Egy fény fut végig minden eszközön, `same` = Minden lámpa azonos színű |
| `rgb_when` | `always` | Mikor világítson a PC: `always` = Mindig, `window` = Csak amíg ez az ablak elöl van, `games` = Csak amíg játékok futnak |
| `rgb_brightness` | 100 | Fényerő (százalék), 5–100 |
| `rgb_seconds` / `rgb_fps` | 0 / 30 | Másodperc körönként (0 = mint az ablakban) / Kép másodpercenként (ajánlott 30) |
| `rgb_reverse` / `rgb_restore` | ki / be | Fusson a másik irányba / Utána a régi világítás visszaállítása |
| `rgb_skip` | [] | Résztvevő eszközök: ✗ |
| `qt_smooth_scroll`, `qt_scroll_*`, `qt_row_height`, `qt_font_scale` | true, `row`, 30, 100 | Python (1.5.8): sima görgetés, megállás egész soroknál, sorok a görgő egy kattanására, sormagasság, szövegméret |
| `qt_font` | `""` | Betűtípusok – A szöveg betűtípusa (3.6.1) |
| `qt_font_title` | `""` | Betűtípusok – A címsorok betűtípusa (3.6.1) |
| `qt_font_list` | `""` | Betűtípusok – A listák betűtípusa (3.6.1) |
| `qt_font_mono` | `""` | Betűtípusok – A kód és a futó számjegyek betűtípusa (3.6.1) |
| `font_folders` | `[]` | Betűtípusok – Saját mappák (3.6.1) |
| `font_web` | be | Betűtípusok – Letölthető ingyenes betűtípusok megjelenítése (3.6.1) |
| `font_shuffle` | `false` | Betűtípusok – Betűtípus véletlenszerű váltása (3.6.6) |
| `font_shuffle_every` | `1` | Betűtípusok – Váltás ennyi időnként (3.6.6) |
| `font_shuffle_unit` | `"days"` | Betűtípusok – Egység (3.6.6) |
| `font_shuffle_from` | `"program"` | Betűtípusok – Mely betűtípusokból (3.6.6) |
| `font_shuffle_parts` | `"one"` | Betűtípusok – Mi változik (3.6.6) |
| `font_shuffle_kinds` | `sans, serif, display, hand, mono, other` | Betűtípusok – Mely fajták (3.6.6) |
| `font_shuffle_start` | `false` | Betűtípusok – A program minden indulásakor is (3.6.6) |
| `font_shuffle_fair` | `true` | Betűtípusok – Egyik se jöjjön kétszer, amíg mind sorra nem került (3.6.6) |
| `font_shuffle_tell` | `true` | Betűtípusok – Röviden írja ki, melyik betűtípus van most (3.6.6) |
| `font_favourites` | `[]` | Betűtípusok – Kedvencek (3.6.6) |
| `font_sample` | `""` | Betűtípusok – A saját próbaszöveged (3.6.6) |
| `font_sample_size` | `22` | Betűtípusok – A te próbaszöveged (px) (3.6.6) |
| `font_sample_list` | `false` | Betűtípusok – A listában is (3.6.6) |
| `qt_list_zoom`, `qt_ui_zoom`, `qt_nav_open` | 115, 100, true | Python (1.7.9): a listák és az egész ablak nagyítása százalékban, menü a nevükkel |
| `qt_zoom_snap` | `true` | A nagyítási lépések egész sorokhoz igazodnak (ajánlott) (3.0.5) |
| `qt_zoom_rows` | `1` | Ennyi sorral több vagy kevesebb nagyítási lépésenként (ajánlott 1), 1–5 (3.0.5) |
| `review_top` | 8 | Évvisszatekintő: Játékok a szolgálati listán (3–12) (Python, 1.9.8) |
| `review_ach_runs` | be | Évvisszatekintő: A csak teljesítményt feloldó futások is számítsanak (Python, 1.9.8) |
| `review_names` | be | Évvisszatekintő: A játékok nevének megjelenítése (a mentett képeken is) (Python, 1.9.8) |
| `review_humor` | be | Évvisszatekintő: Ajánlólevél kacsintással (Python, 1.9.8) |
| `review_animate` | be | Évvisszatekintő: Mozgó oldalak és pecsét (Python, 1.9.8) |
| `review_remind` | be | Évvisszatekintő: Szóljon róla szilveszter táján (Python, 1.9.8) |
| `review_steam` | be | Évvisszatekintő: Oldal a Steam Visszajátszás számaival. Az évvisszatekintő megnyitásakor lekérdezi a Steamtől a Visszajátszásodat. Semmit sem ment el belőle. (2.6.8) |
| `review_steam_compare` | be | Évvisszatekintő: A program saját számainak megjelenítése mellette (2.6.8) |
| `review_steam_months` | be | Évvisszatekintő: Órák havonta, a Steam számolása szerint (2.6.8) |
| `review_steam_top` | 5 | Évvisszatekintő: Legtöbbet játszott játékok, a Steam számolása szerint (0–10) (2.6.8) |
| `review_steam_open` | `browser` | Évvisszatekintő: A Steam saját oldalának megnyitása: `browser` = a böngészőben, `steam` = a Steamben (2.6.8) |
| `qt_scroll_style` / `qt_row_cache` | `direct` / be | Python: A siklás érzete: `direct` = Azonnal indul, lágyan áll meg (ajánlott), `soft` = Lágyan indul és lágyan áll meg / A kirajzolt sorok készenlétben tartása (simább görgetés, ajánlott) (1.7.2) |
| `row_numbers` | be | Python: A játéklisták sorainak számozása (csak tájékozódás görgetés közben, semmit sem rendez) (1.7.6) |
| `test_appid` | 480 | a próbagomb játéka |
| `account_confirm` / `account_show_login` / `account_allow_unsaved` | be / ki / ki | Kérdezzen rá váltás előtt / Bejelentkezési nevek megjelenítése / Megjegyzett bejelentkezés nélküli fiókok is (ilyenkor a Steam kéri a jelszót) |
| `account_after` | `none` (`same`, `last`) | Steam-fiókok – A váltás után: `none` = Semmit sem indítani, `same` = Folytatni, ami előtte futott, `last` = Elindítani, ami azon a fiókon utoljára futott |
| `account_parts` | `lists, free, targets, library` | Fiókonként külön: `lists` = Kész játékok, `free` = A Free Packages előzményei, `targets` = A játékidő és a teljesítmények beállításai, `library` = Kizárások és könyvtárszűrők |
| `account_start_steam` / `account_silent` / `account_go_online` | be / be / be | Utána a Steam újraindítása / A Steam indítása kis méretben / A Steam offline módjának kikapcsolása a fióknál |
| `account_force_close` / `account_shutdown_seconds` / `account_login_seconds` / `account_backup_keep` | ki / 60 / 120 / 10 | A Steam kényszerített leállítása, ha nem zárul be (a felhőmentések hiányosak lehetnek) / Ennyi másodpercet vár, amíg a Steam bezárul / Ennyi másodpercet vár a bejelentkezésre / Megtartott biztonsági mentések (0 = mind) |
| `shots_show` | `all` | Képernyőképek: `all` = Minden kép, `local` = Csak a fel nem töltöttek, `uploaded` = Csak a feltöltöttek, `unlisted` = Csak a Steam listájából hiányzók |
| `shots_sort` | `newest` | Képernyőképek – Sorrend: `newest` = A legújabbak elöl, `oldest` = A legrégebbi elöl, `largest` = A legnagyobb elöl, `smallest` = A legkisebb elöl |
| `shots_double` / `workshop_double` | `open` / `web` | Dupla kattintás: `open` = Nyitott, `folder` = Mappa megnyitása, `steam` = A Steam képernyőkép-kezelője / `web` = Műhely-oldal, `steam` = Megnyitás a Steamben, `folder` = Mappa megnyitása |
| `shots_thumb_size` / `shots_autoscan` / `shots_all_accounts` | `160` / be / ki | Az előnézet szélessége képpontban / Beolvasás az oldal megnyitásakor / A PC összes Steam-fiókjának megjelenítése |
| `shots_export_kind` / `shots_export_readable` / `shots_export_folders` | `zip` / be / be | Exportálás: `zip` = Egy ZIP-fájl, `folder` = Egy mappa / A fájlok neve a játék és a dátum legyen / Játékonként egy mappa |
| `shots_add_date` / `shots_add_quality` / `shots_add_max_side` | `file` / `90` / `0` | Képek hozzáadása: `file` = A fájl dátumának használata, `now` = A mai dátum használata / JPG-minőség százalékban / A leghosszabb oldal képpontban (0 = amekkorát a Steam enged) |
| `shots_backup_dir` / `shots_backup_keep` | "" / `20` | Biztonsági mentések mappája / Megtartott biztonsági mentések (0 = mind) |
| `workshop_show` / `workshop_titles` | `all` / be | Műhely: `all` = Minden elem, `outdated` = Csak a frissítésre várók, `problems` = Csak a hibásak, `orphan` = Csak a nem telepített játékok / Nevek és legújabb verziók lekérdezése a Steamtől |
| `event_mode` | `remind` (`off`, `auto`) | Steam-események – Mit tehet a program: `off` = Semmit, `remind` = Csak emlékeztessen (a Steamen semmit sem módosít), `auto` = Végigmehet a listán, és magától elhozhatja az ingyenes tárgyakat |
| `event_queue_type` | `new` (`soon`, `releases`) | Steam-események – Melyik lista: `new` = Neked új, `soon` = Hamarosan, `releases` = Minden új megjelenés |
| `event_queue` / `event_queue_always` / `event_sticker` / `event_desktop` / `event_phone` | be / ki / be / be / be | Steam-események – Menjen végig a felfedezési listán, ha a leárazás ad érte valamit / Leárazás nélkül is (semmit sem ad) / A nap ingyenes matricájának elhozása, ha van a leárazásban / Üzenet ezen a PC-n / Üzenet a telefonra |
| `event_check_hours` / `event_start_hour` / `event_queues_max` / `event_item_seconds` / `event_days_before` / `event_last_days` | 6 / 0 / 3 / 5 / 1 / 2 | Steam-események – Órák két ellenőrzés között [1–48] / Nem a nap ezen órája előtt (0–23) [0–23] / Naponta legfeljebb ennyi lista [1–10] / Szünet játékonként másodpercben [1–60] / Szóljon ennyi nappal előre (0 = csak a kezdéskor) [0–14] / Figyelmeztessen ennyi nappal a vége előtt (0 = soha) [0–14] |
| `event_notify` | `sale, open, ending, awards, nextfest` | Steam-események – Szóljon erről: `sale` = Nagy leárazás kezdete, `open` = Ma még nyitott tárgyak, `ending` = Leárazás vége nyitott tárgyakkal, `awards` = Steam-díjak, `nextfest` = Next Fest ingyenes demókkal, `fest` = Tematikus fesztiválok |
| `gw_on` / `gw_on_time` / `gw_upcoming` / `gw_desktop` / `gw_phone` | be / be / be / be / be | Ingyenes játékok más áruházakban – Ingyenes játékok keresése más áruházakban / Nézze meg újra, röviddel egy bejelentett játék kezdete után / A bejelentett játékokat is mutassa / Üzenet ezen a PC-n / Üzenet a telefonra |
| `gw_stores` | `epic, gog, prime` | Ingyenes játékok más áruházakban – Áruházak: `epic` = Epic Games, `gog` = GOG, `prime` = Prime Gaming |
| `gw_tell` | `new` | Ingyenes játékok más áruházakban – Szóljon erről: `new` = új ingyenes játékok, `ending` = hamarosan lejáró ajánlatok, `next` = bejelentett játékok |
| `gw_hours` / `gw_end_hours` | 6 / 6 | Ingyenes játékok más áruházakban – Ránéz ennyi óránként [1–168] / „Hamarosan véget ér” ettől (óra a vége előtt) [1–72] |
| `gw_prime_days` | 34 | Ingyenes játékok más áruházakban – A Prime-játékok ennyi napig maradjanak a listán [7–120]. Az Amazon csak azt a napot nevezi meg, amikor egy játék kezdődik, a végét soha. Ennyi nap után a játék lekerül a listáról; lehet, hogy még elérhető. |
| `gw_extras` / `gw_hide_done` | ki / ki | Ingyenes játékok más áruházakban – Az ingyenes kiegészítőket (DLC) is mutassa / A már meglévő játékaim elrejtése |
| `gw_country` | – | Ingyenes játékok más áruházakban – Áruház országa. Két betű, ez dönti el a pénznemet (DE = euró). |
| `cal_on` / `cal_on_time` / `cal_desktop` / `cal_phone` | be / be / be / be | Megjelenési naptár – A kívánságlista megjelenési dátumainak figyelése / Nézze meg újra, röviddel egy megjelenés tervezett órája után / Üzenet ezen a PC-n / Üzenet a telefonra |
| `cal_tell` | `soon, out, moved, dated` | Megjelenési naptár – Szóljon erről: `soon` = Közel a megjelenés, `out` = Megjelent, `moved` = Módosult a dátum, `dated` = Bejelentették a dátumot |
| `cal_days_before` / `cal_days_first` / `cal_from_hour` | 1 / 0 / 9 | Megjelenési naptár – Emlékeztessen ennyi nappal előtte [1–60] / További emlékeztető, nappal előtte (0 = nincs) [0–180] / Emlékeztetők legkorábban (óra) [0–23] |
| `cal_extras` / `cal_early` / `cal_rough` / `cal_undated` | be / be / be / be | Megjelenési naptár – DLC-k, zenei albumok és szoftverek is / A korai hozzáférésű megjelenések is / A csak hónappal, negyedévvel vagy évvel jelölt játékok is / A dátum nélküli játékok is |
| `cal_hours` / `cal_past_days` | 12 / 30 | Megjelenési naptár – Ránéz ennyi óránként [1–168] / A megjelent játékok ennyi napig maradjanak a listán [0–365] |
| `cal_view` | `month` | Megjelenési naptár – A naptár így nyílik meg: `month` = Hónap, `list` = Lista |
| `cal_week` | `auto` | Megjelenési naptár – A hét kezdőnapja: `auto` = Mint a rendszerben, `monday` = Hétfő, `sunday` = Vasárnap |
| `gn_on` | be | A játékaid hírei – A játékaim híreinek gyűjtése (3.2.4) |
| `gn_games` | `all` | A játékaid hírei – Mit nézzen: `all` = a könyvtár összes játékát / `played` = azokat, amelyekkel játszottam / `recent` = az elmúlt két hét játékait (3.2.4) |
| `gn_notify` | `star` | A játékaid hírei – Szóljon ezek híreinél: `off` = egyik játék sem / `star` = a csillagos játékok / `recent` = az elmúlt két hét játékai és a csillagosak / `played` = minden játék, amellyel játszottam / `all` = minden játék (3.2.4) |
| `gn_tell` | `patch, news` | A játékaid hírei – Szóljon erről: `patch` = Javításjegyzékek / `news` = Hírek / `press` = Sajtó (3.2.4) |
| `gn_hours_recent` | 6 | A játékaid hírei – Csillagos játékok és az elmúlt két hét játékai: ennyi óránként [1–168] (3.2.4) |
| `gn_hours_played` | 24 | A játékaid hírei – További játékok, amelyekkel játszottam: ennyi óránként [1–720] (3.2.4) |
| `gn_hours_rest` | 168 | A játékaid hírei – Minden más: ennyi óránként [6–2160] (3.2.4) |
| `gn_most_hour` | 240 | A játékaid hírei – Kérdések a Steamhez óránként, legfeljebb [10–1200] (3.2.4) |
| `gn_pause` | 2 | A játékaid hírei – Szünet két kérdés között (másodperc) [1–60] (3.2.4) |
| `gn_each` | 5 | A játékaid hírei – Legújabb bejegyzések játékonként [1–20] (3.2.4) |
| `gn_keep_days` | 90 | A játékaid hírei – A bejegyzések ennyi nap után kerülnek le a listáról [7–730] (3.2.4) |
| `gn_bundle` | 60 | A játékaid hírei – Hírek gyűjtése egy üzenetbe (perc, 0 = azonnal) [0–1440] (3.2.4) |
| `gn_press` | ki | A játékaid hírei – A sajtó cikkei is (3.2.4) |
| `gn_guess` | be | A játékaid hírei – Az „Update 1.2”-féle címek javításjegyzéknek számítanak, a Steam jelölése nélkül is (3.2.4) |
| `gn_translate` | be | A játékaid hírei – A lefordított szöveg megjelenítése, ahol van (3.2.4) |
| `gn_open_reads` | be | A játékaid hírei – A megnyitás olvasottnak jelöli a bejegyzést (3.2.4) |
| `gn_unread` | ki | A játékaid hírei – Csak az olvasatlan bejegyzésekkel induljon (3.2.4) |
| `gn_view` | `all` | A játékaid hírei – Ez látszódjon először: `all` = Minden / `patch` = Javításjegyzékek / `news` = Hírek / `press` = Sajtó (3.2.4) |
| `gn_desktop` | be | A játékaid hírei – Üzenet ezen a PC-n (3.2.4) |
| `gn_phone` | be | A játékaid hírei – Üzenet a telefonra (3.2.4) |
| `tripwire` / `tripwire_stall` / `tripwire_diff` | be / be / be | Botlódrót – A játékidő figyelése (ajánlott) / Szóljon, ha a Steam nem ad hozzá játékidőt / Szóljon, ha az alkalmazás és a Steam eltérő órákat mutat |
| `tripwire_minutes` | 120 | Botlódrót – Ennyi perc új játékidő nélkül, mielőtt riaszt (30–1440, ajánlott: 120) |
| `tripwire_diff_hours` | 3 | Botlódrót – Megengedett eltérés órában (0,5–100, ajánlott: 3) |
| `tripwire_check_minutes` | 10 | Botlódrót – A Steam megkérdezése ennyi percenként (5–120, ajánlott: 10) |
| `tripwire_confirm` | 3 | Botlódrót – Egymást követő ellenőrzések a riasztás előtt (1–20, ajánlott: 3) |
| `tripwire_repeat_hours` | 24 | Botlódrót – Emlékeztessen ugyanarra a gondra ennyi óra múlva (0 = soha, ajánlott: 24) |
| `tripwire_learn` / `tripwire_recovered` / `tripwire_desktop` / `tripwire_phone` | be / be / be / be | Botlódrót – Megtanulja, mennyit szokott késni a Steam, és ha kell, tovább vár (ajánlott) / Akkor is szóljon, ha megint rendben van / Üzenet ezen a PC-n / Üzenet a telefonra |
| `tripwire_restart` | be | Botlódrót – A Steam által már nem számolt játék befejezése és újraindítása (2.8.6) |
| `tripwire_catch_up` | be | Botlódrót – A Steamnél hiányzó idő pótlása (2.8.6) |
| `tripwire_tries` | 2 | Botlódrót – Próbálkozások játékonként, mielőtt az alkalmazás feladja (2.8.6) |
| `tripwire_done_minutes` | 30 | Botlódrót – Kész játékok: megengedett eltérés percben (2.8.6) |
| `tripwire_ignore` | üres | Botlódrót – Ezeket a játékokat soha ne ellenőrizze (AppID-k, vesszővel elválasztva) |
| `dice_state` | `any` | Mivel játsszak ma? – Mely játékok (2.8.0): `any` = mind, `new` = soha nem igazán játszott, `started` = elindítva, `forgotten` = elfeledett |
| `dice_players` | `any` | Mivel játsszak ma? – Ki játszik: `any` = mindegy, `solo` = egyedül, `coop` = együtt (kooperatív), `couch` = egy kanapén, `multi` = többjátékos |
| `dice_installed` / `dice_genres` | `any` / `[]` | Mivel játsszak ma? – Telepítve: `any`, `yes`, `no` / Műfaj |
| `dice_time` / `dice_time_from` / `dice_reviews` | 0 / 0 / 0 | Mivel játsszak ma? – Végigjátszható legfeljebb … óra alatt [0–500] / Végigjátszáshoz legalább … óra kell [0–500] / Legalább … % pozitív értékelés [0–100]; 0 = mindegy |
| `dice_count` | 1 | Mivel játsszak ma? – Játékok dobásonként [1–6] |
| `dice_weight` | `equal` | Mivel játsszak ma? – Gyakrabban jön ki: `equal` = mind egyformán, `new` = alig játszott, `reviews` = jól értékelt, `short` = hamar végigjátszható, `forgotten` = rég nem játszott |
| `dice_new_hours` / `dice_rest_days` / `dice_repeat` | 1 / 180 / 20 | Mivel játsszak ma? – „Soha nem játszott” … óráig [0–100] / „Elfeledett” … nap játék nélkül töltött idő után [1–3650] / Ne ismételje az utolsó … javaslatot [0–500] |
| `dice_real` / `dice_free` / `dice_family` | be / be / be | Mivel játsszak ma? – Csak a valódi játék számítson: a program által pörgetett idő levonva / Ingyenes játékok is / A Steam-család játékai is |
| `dice_apps` / `dice_tools` / `dice_demos` / `dice_other` / `dice_unknown` / `dice_animate` | ki / ki / ki / ki / ki / be | Mivel játsszak ma? – Programok is / Eszközök is / Demók is / Zenei albumok és egyéb extrák is / Azok a játékok is, amelyeknek hiányoznak az adatai / Guruljon a kocka |
| `chase_pace` / `chase_pace_hours` | `nonstop` / 12 | Felzárkózási kalkulátor – Napi óráim (3.0.8): `nonstop` = éjjel-nappal, `weeks` = mint az elmúlt két hétben, `own` = saját szám [1–24] |
| `chase_lead` | 1 | Felzárkózási kalkulátor – Ennyi óra előny számít megelőzésnek |
| `chase_still` / `chase_same` / `chase_nonstop` | be / be / be | Felzárkózási kalkulátor – Ezeknek az eseteknek a megjelenítése: Ha abbahagyja / Ha ugyanígy folytatja / Ha a nap 24 órájában futtatja |
| `chase_sort` | `hours` | Felzárkózási kalkulátor – Sorrend: `hours` = a legtöbb óra elöl, `soon` = a leghamarabb megelőzhető elöl |
| `chase_refresh_hours` | 12 | Felzárkózási kalkulátor – A nyilvános profilok újraolvasása ennyi óra után: … (0 = csak a gombbal) |
| `chase_game` / `chase_rivals` | 0 / `{}` | Felzárkózási kalkulátor – Játék keresése (AppID) / Játékos |
| `dice_conds` / `dice_match` | `[]` / `all` | Mivel játsszak ma? – Saját feltételek / Egy játék akkor felel meg, ha teljesül rá: `all` = minden feltétel, `any` = legalább egy feltétel |
| `dice_never` / `dice_last` | `[]` / `[]` | Mivel játsszak ma? – Soha ne javasolja (AppID-k) / Ne ismételje az utolsó … javaslatot (AppID-k) |
| `awake_on` | be | PC alvása – A PC ébren tartása, amíg valami fut (2.7.9) |
| `awake_parts` | `playtime, achievements, free, cards` | PC alvása – Ébren tartás ezekhez: `playtime` = Játékidő, `achievements` = Teljesítmények, `free` = Free Packages, `cards` = Kártyagyűjtés |
| `awake_display` / `awake_paused` / `awake_standby` / `awake_battery` | ki / be / ki / ki | PC alvása – A képernyő is maradjon bekapcsolva / Akkor is, ha valami csak vár (saját játék, időzítés, internet, Steam) / Akkor is, ha csak új játékokra vár / Akkumulátorról is |
| `awake_battery_min` | 30 | PC alvása – Akkumulátorról csak eddig (százalék) [5–100] |
| `inv_on` | ki | Láthatatlan a barátoknak – Elrejtés a barátok elől, amíg a játékok pörögnek (3.2.9) |
| `inv_status` | `invisible` | Láthatatlan a barátoknak – Állapot pörgetés közben: `invisible` = Láthatatlan, a csevegés tovább működik (ajánlott) / `offline` = Offline, csevegés nélkül (3.2.9) |
| `inv_after` | `before` | Láthatatlan a barátoknak – Állapot utána: `before` = Mint előtte (ajánlott) / `online` = Online / `away` = Távol / `busy` = Elfoglalt / `nothing` = Rejtve maradás (3.2.9) |
| `inv_parts` | `playtime, achievements, cards` | Láthatatlan a barátoknak – Elrejtés ezek alatt: `playtime` = Játékidő / `achievements` = Teljesítmények / `cards` = Kártyagyűjtés (3.2.9) |
| `inv_paused` | be | Láthatatlan a barátoknak – Rejtve maradás, amíg a játékok szünetelnek (3.2.9) |
| `inv_own` | ki | Láthatatlan a barátoknak – Mutasson, amíg én magam játszom (3.2.9) |
| `inv_delay` | 60 | Láthatatlan a barátoknak – Visszatérés az utolsó játék után (másodperc) [0–3600] (3.2.9) |
| `inv_respect` | be | Láthatatlan a barátoknak – Hagyja békén az állapotomat, ha közben módosítottam (3.2.9) |
| `inv_strict` | ki | Láthatatlan a barátoknak – A játékok csak akkor induljanak, ha már rejtve vagyok (3.2.9) |
| `inv_window` | ki | Láthatatlan a barátoknak – Csak bizonyos órákban (3.2.9) |
| `inv_from` | 8 | Láthatatlan a barátoknak – Ettől (óra) [0–23] (3.2.9) |
| `inv_to` | 18 | Láthatatlan a barátoknak – Eddig (óra) [0–23] (3.2.9) |
| `inv_tell` | `trouble` | Láthatatlan a barátoknak – Üzenet a PC-n és a telefonon: `trouble` = Csak ha valami nem sikerül / `all` = Minden alkalommal / `none` = Soha (3.2.9) |
| `after_action` | `none` | PC alvása – Ha minden befejeződött: `none` = Maradjon bekapcsolva, `sleep` = Alvó állapot, `hibernate` = Hibernálás, `shutdown` = Leállítás |
| `after_parts` | `playtime, achievements, free, cards` | PC alvása – Ezeknek kell befejeződniük |
| `after_idle_minutes` / `after_countdown` / `after_snooze` | 10 / 120 / 30 | PC alvása – Senki sincs az egérnél és a billentyűzetnél ennyi ideje (perc, 0 = ne nézze) [0–240] / Visszaszámlálás a megszakításhoz (másodperc) [30–3600] / A „Később” ennyit vár (perc) [5–480] |
| `after_schedule` / `after_respect` / `after_repeat` | ki / be / ki | PC alvása – Az időzítés óráinak vége is befejezésnek számít / Várjon, amíg egy másik program tartja ébren a PC-t (film, letöltés) / Minden alkalommal (különben csak egyszer, aztán megint bekapcsolva marad) |
| `after_window` / `after_from` / `after_to` | ki / 22 / 7 | PC alvása – Csak bizonyos órákban / Ettől (óra) / Eddig (óra) |
| `after_desktop` / `after_phone` | be / be | PC alvása – Üzenet ezen a PC-n / Üzenet a telefonra |
| `cost_on` | be | Áramköltség – Az áramköltség megjelenítése (3.0.9) |
| `cost_watts` | 60 | Áramköltség – A PC fogyasztása pörgetés közben (watt) [1–3000] (3.0.9) |
| `cost_price` / `cost_currency` | 0.373 / `EUR` | Áramköltség – Ár kWh-nként [0–10000] / Pénznem (3.0.9) |
| `cost_anyway` | `never` | Áramköltség – Amúgy is be lenne kapcsolva a PC?: `never` = Nem, csak a pörgetés miatt megy, `hours` = Igen, bizonyos órákban, `always` = Igen, mindig (3.0.9) |
| `cost_from` / `cost_to` | 8 / 23 | Áramköltség – Amúgy is bekapcsolva ettől (óra) / Amúgy is bekapcsolva eddig (óra) (3.0.9) |
| `cost_days` | `0, 1, 2, 3, 4, 5, 6` | Áramköltség – Ezeken a napokon: `0` = H, `1` = K, `2` = Sze, `3` = Cs, `4` = P, `5` = Szo, `6` = V (3.0.9) |
| `cost_extra_watts` | 5 | Áramköltség – A pörgetés többletfogyasztása, ha a PC amúgy is be van kapcsolva (watt) [0–1000] (3.0.9) |
| `cost_parts` | `playtime, achievements` | Áramköltség – Mi számít: `playtime` = Játékidő, `achievements` = Teljesítmények (3.0.9) |
| `cost_main` | `month` | Áramköltség – Nagy szám: `today` = Ma, `week` = Utolsó 7 nap, `month` = Ez a hónap, `year` = Ez az év, `all` = Minden feljegyzett (3.0.9) |
| `cost_night` | ki | Áramköltség – Második ár bizonyos órákban (éjszakai áram) (3.0.9) |
| `cost_night_price` / `cost_night_from` / `cost_night_to` | 0.3 / 22 / 6 | Áramköltség – Második ár kWh-nként [0–10000] / Második ár ettől (óra) / Második ár eddig (óra) (3.0.9) |
| `net_watch` | be | Internetkimaradás – Vegye észre, ha elmegy az internet (ajánlott) (2.5.1) |
| `net_check_minutes` | 1 | Internetkimaradás – Ennyi percenként ellenőrizze, van-e internet (1–60, ajánlott 1) (2.5.1) |
| `net_compare` | be | Internetkimaradás – Utána összevetés a Steammel (ajánlott) (2.5.1) |
| `net_compare_minutes` | 120 | Internetkimaradás – Ennyi percet kapjon a Steam a jelentésre (30–720, ajánlott 120) (2.5.1) |
| `net_catch_up` | be | Internetkimaradás – A hiányzó játékidő és teljesítmények pótlása (ajánlott) (2.5.1) |
| `net_min_minutes` | 2 | Internetkimaradás – Csak az ennyi percnél hosszabb kimaradásokat jelentse (0–120, ajánlott 2) (2.5.1) |
| `net_note_back` | be | Internetkimaradás – Szóljon, ha visszajött az internet (ajánlott) (2.5.1) |
| `net_note_result` | be | Internetkimaradás – Szóljon, mit talált az összevetés (ajánlott) (2.5.1) |
| `net_board` | be | Internetkimaradás – Az eredmény egyszeri megjelenítése táblaként a telefonos alkalmazásban (ajánlott) (2.5.1) |
| `net_desktop` | be | Internetkimaradás – Üzenet ezen a PC-n (2.5.1) |
| `net_phone` | be | Internetkimaradás – Üzenet a telefonra (2.5.1) |
| `net_keep` | be | Internetkimaradás – Az internetkimaradások előzményeinek megőrzése. Minden kimaradás bekerül ennek a PC-nek a gyorsítótár-adatbázisába a kezdetével, a végével és a hosszával, meg azzal, amit a Steammel való összevetés talált. A PC és a telefon az „Internet és IP-címek” alatt mutatja. (2.8.5) |
| `net_keep_days` | 365 | Internetkimaradás – Kimaradások megőrzése (nap). 0 = örökké. Legfeljebb a legújabb 5000 kimaradás marad meg. (2.8.5) |
| `net_keep_short` | be | Internetkimaradás – Az üzenet nélküli rövid kimaradások feljegyzése is (2.8.5) |
| `net_public_ip` | be | Internetkimaradás – Az internetes cím lekérdezése. Megkérdezi a Cloudflare-t, milyen címről érkezik ez a PC, és csak akkor, amikor valaki a PC-n vagy a telefonon nézi az áttekintést. Semmi mást nem küld el. (2.8.5) |

## Könyvtár
| Kulcs | Alapértelmezett | Jelentés |
|---|---|---|
| `include_games` / `include_free` / `include_apps` / `include_tools` / `include_extra` | be | mi számít könyvtárnak |
| `include_demos` | ki | Demók. Ki: egyetlen demó sem kap játékidőt, bárhogyan is indulna. Hogy mi demó, azt maga a Steam mondja meg, nem a név. (4.0.6) |
| `include_unclear` | ki | Címek, amelyeket a Steam nem sorol be. A Steam nem árulja el, hogy ezek demók-e. Amíg ez ki van kapcsolva, nem kapnak játékidőt. (4.0.6) |
| `extra_appids` | üres | kézzel hozzáadott AppID-k |
| `excluded` | csalásvédelmes játékok | soha nem indul el |
| `hidden_games` | `[]` | Elrejtett játékok (AppID-k) (3.2.2) |
| `hide_places` | `library, tools, files, phone` | Elrejtés itt: `library` = Játékidő és teljesítmények, `tools` = Statisztika, jelentések és eszközök, `files` = Mentések, képernyőképek és Műhely, `phone` = Telefonos alkalmazások, hang és MI (3.2.2) |
| `hide_running` | ki | Egy rejtett játék látszódjon, amíg fut (3.2.2) |
| `hide_alone` | ki | A rejtett játékok ne pörögjenek, és a teljesítményeiket se oldja fel (3.2.2) |
| `hide_sums` | be | A rejtett játékok számítsanak az összesítésekben és az előrehaladásban (3.2.2) |
| `hide_note` | be | A lista alatt látszódjon, hány játék van elrejtve (3.2.2) |
| `auto_refresh_minutes` | 3 | a könyvtár újratöltése futás közben, 0 = ki |
| `watch_for_new_games` | be | készenlét befejezés helyett |
| `pic_library` / `pic_steam_lookup` / `pic_sgdb` | be / be / be | Játékképek – Képek megjelenítése a könyvtár listájában / Az újabb játékok képének megkeresése a Steamnél / A hiányok pótlása a SteamGridDB-ről (1.6.8) |
| `sgdb_key` | üres | SteamGridDB-kulcs. Ingyenes: jelentkezz be ott a Steammel, és másold ki a kulcsot az API oldaláról. Titkosítva tárolódik. |
| `pic_sgdb_style` | `any` | A SteamGridDB-képek stílusa: `any` = Legjobban értékelt, bármilyen stílus, `alternate` = Más grafika, `blurred` = Elmosott háttér, `white_logo` = Fehér logó, `material` = Lapos és egyszerű, `no_logo` = Logó nélkül |
| `pic_sgdb_humor` / `pic_sgdb_nsfw` | ki / ki | Vicces képek engedélyezése / Felnőtteknek szóló képek engedélyezése |
| `pic_retry_days` | 14 | A hiányzó képek újbóli keresése ennyi nap után, 1–365 |
| `qt_pic_preload` / `qt_pic_prefetch` / `qt_pic_memory_mb` | be / be / 256 | Python: Minden mentett kép beolvasása a memóriába indulás után (ajánlott) / Az egész könyvtár hiányzó képeinek csendes letöltése a Steamről (ajánlott) / Memória a képekhez (MB, ajánlott 256), 8–8192 (1.7.2, 1.7.4) |
| `pic_store_lists` | be | Képek az áruházi keresésben és a Free Packages oldalon is (1.7.4) |
| `spic_on` / `spic_paused` | ki / ki | A teljes Steam áruház képei / Te szüneteltetted (1.7.4) |
| `spic_scope` | `store` | Mely képek: `store` = Az egész áruház (előbb a könyvtár és a kívánságlista), `library` = Csak a könyvtáram, `wishlist` = Csak a kívánságlistám (1.7.4) |
| `spic_size` | `normal` | Képméret: `small` = Kicsi, 231 x 87 (egyenként kb. 12 KB), `normal` = Normál, 460 x 215 (egyenként kb. 42 KB, ajánlott), `large` = Nagy, 920 x 430 (egyenként kb. 95 KB) (1.7.4) |
| `spic_games` / `spic_dlc` / `spic_demos` / `spic_software` / `spic_other` / `spic_soon` | be / be / be / be / be / be | Játékok képei / DLC-k képei / Demók képei / Szoftverek képei / Minden más (zenei albumok, videók, modok, hardver) / Ami még nem jelent meg, az is (1.7.4) |
| `spic_min_reviews` | 0 | Csak a legalább ennyi értékeléssel rendelkező játékok (0 = mind) (1.7.4) |
| `spic_folder` | "" | Hol legyenek ezek a képek (1.7.4) |
| `spic_cap_gb` / `spic_min_free_gb` | 0 / 5 | Legfeljebb ennyi hely ezeknek a képeknek (GB, 0 = nincs korlát) / Ennyi mindig maradjon szabad a meghajtón (GB) (1.7.4) |
| `spic_parallel` / `spic_per_second` / `spic_mbit` | 6 / 20 / 0 | Képek egyszerre (ajánlott: 6) / Legfeljebb ennyi kép másodpercenként (ajánlott: 20, kíméli a Steam kiszolgálóit) / Sebességkorlát (Mbit/s, 0 = nincs) (1.7.4) |
| `spic_when` | `always` | Mikor töltse le: `always` = Mindig, a háttérben (ajánlott), `idle` = Csak ha az alkalmazásnak nincs más dolga, `window` = Csak bizonyos órákban (1.7.4) |
| `spic_from_hour` / `spic_to_hour` | 22 / 7 | Ettől (óra, 0–23) / Eddig (óra, 0–23) (1.7.4) |
| `spic_pause_playing` / `spic_refresh_days` | be / 90 | Szünet, amíg játszom (ajánlott) / A megváltozott képek keresése ennyi nap után (0 = soha) (1.7.4) |
| `family_enabled` / `include_family` / `family_show_all` / `family_owner_column` / `family_playtime` | be / be / be / be / be | Steam-család (kölcsönzött játékok) (1.6.9) – Steam-család beolvasása / Család (kölcsönzött) / A kölcsönözhető, de soha nem játszott játékok is legyenek a listában / A „Tulajdonos” oszlop megjelenítése a könyvtárban / Annak beolvasása, ki mikor melyik játékkal játszott |
| `family_idle` / `family_achievements` | ki / ki | Kölcsönzött játékok pörgetése (játékidő) / Teljesítmények feloldása kölcsönzött játékokban |
| `family_quiet_days` | 14 | Hagyja békén a játékot, ha mások az utolsó … napban játszottak vele (0 = ki) [0–365] |
| `family_min_copies` | 1 | Csak azok a játékok, amelyekből a családnak legalább … példánya van [1–6] |
| `family_max_parallel` | 0 | Egyszerre futó kölcsönzött játékok (0 = nincs külön korlát) [0–32] |
| `family_guard_own_days` | 0 | A saját megosztott játékaimat is hagyja békén, ha mások az utolsó … napban játszottak velük (0 = ki) [0–365] |
| `family_skip_members` | üres | Ezeknek az embereknek a játékait soha ne pörgesse (Nevek vagy SteamID64, vesszővel elválasztva) |
| `family_refresh_hours` | 24 | A Steam újbóli lekérdezése … óra után [1–720] |

## Játékidő
| Kulcs | Alapértelmezett | Jelentés |
|---|---|---|
| `skip_above_hours` | 100 | célzott játékidő, 0 = nincs cél |
| `hours_per_game` | 12 | egy menet felső határa, 0 = nincs |
| `max_parallel` | 30 | játékok egyszerre (1–32) |
| `slot_share` | ki | A teljesítmények szabad helyeit használja a játékidő |
| `slot_share_total` | 32 | Helyek a két módnak együtt (1–32) |
| `slot_share_pick` | `most_left` | Melyik játék ad helyet: `most_left` = A céljától legtávolabb álló / `least_left` = A céljához legközelebb álló / `newest` = A legutóbb elindított / `longest_run` = A legrégebb óta futó |
| `slot_share_same_game` | be | Ha a várakozó játék maga is pörög, a saját helyét használja |
| `playlist_active` | `""` | Mi fusson (2.0.8): `""` = Teljes könyvtár / `@paid` = Csak a fizetős játékok / `@free` = Csak az ingyenes játékok / `@free_first` = Előbb az ingyenes, aztán a fizetős játékok / `@paid_first` = Előbb a fizetős, aztán az ingyenes játékok / `@touch` = Minden játék néhány percig (3.0.3) / `id` = Lejátszási listák |
| `playlists` | `[]` | Lejátszási listák: `name`, `games` (≤ 32), `goal` = `endless` (amíg le nem állítod) / `total` (amíg minden játéknak X órája nem lesz) / `each` (X óra játékonként, aztán leáll) / `app` (a beállításokban lévő cél), `hours`, `parallel` (Játékok egyszerre (0 = automatikus)), `order` = `list` (mint ebben a listában) / `app` (ahogy a könyvtár fölött választottad), `excluded` (A kizárási lista játékai is fussanak) |
| `playlist_paid` | `goal: app` | Csak a fizetős játékok: `goal`, `hours`, `parallel`, `unsold` (A Steamen már nem kapható játékok is (ismeretlen ár)) |
| `playlist_split` | `goal: app` | Előbb az ingyenes, aztán a fizetős játékok / Előbb a fizetős, aztán az ingyenes játékok / Csak az ingyenes játékok: `goal`, `hours`, `parallel`, `fill` (Az alsó táblázat használhassa a felső által üresen hagyott helyeket), `unknown` (Ár nélküli játékok), `family` (A családtól kölcsönzött játékok) = `free` / `paid` / `skip` (3.0.3) |
| `touch_minutes` | `5` | Minden játék néhány percig: Percek játékonként, 1–600 (3.0.3) |
| `touch_games` | `all` | Mely játékok: `all` = Minden játék együtt / `free_first` / `paid_first` / `free` / `paid` (3.0.3) |
| `touch_extra_minutes` | `1` | Plusz percek, 0–30. A Steam egész perceket számol, és kicsit késve. Egy kis tartalékkal biztosan eléri a célt. (3.0.3) |
| `touch_parallel` | `0` | Minden játék néhány percig: Játékok egyszerre (0 = automatikus), 0–32 (3.0.3) |
| `run_save_restart` | `all` | Ha mentesz, miközben játékok futnak: `all` = Minden játék leállítása, aztán újraindítása / `needed` = Csak azoknak a játékoknak az újraindítása, amelyek ideje változik. A Mentés gombos beállításokhoz. A játékok futási ideje mindkét esetben számít. (3.1.6) |
| `plan_active` | `""` | Melyik terv fusson: `id` (3.1.7) |
| `plans` | `[]` | Egy terv egymás után futó blokkokból áll. Minden blokk megmondja, mely játékok, meddig és milyen sorrendben. `name`, `blocks`: `games` = `all` / `paid` / `free` / `list:id`; `goal` = `hours` / `random` / `each` / `price` / `combo` / `beat` / `touch` / `list` / `endless`; `hours`, `cap`, `low`, `high`, `share`, `minutes`, `parallel`, `order`, `wait`, `remember` (3.1.7) |
| `list_start_tab` | `all` | Egy nézet első listája: `all` = Mind / `open` = Nyitott / `done` = Kész / `skipped` = Kihagyva (3.0.3) |
| `list_start_when` | `switch` | Mikor válassza ki: `switch` = Minden alkalommal, amikor egy nézetre váltasz / `start` = Csak a program indításakor, utána minden nézet megjegyzi a listáját (3.0.3) |
| `list_start_playtime` | `""` | Egy nézet első listája – Játékidő: `""` = Mint minden nézetnél (3.0.3) |
| `list_start_achievements` | `""` | Egy nézet első listája – Teljesítmények: `""` = Mint minden nézetnél / `checked` = Ellenőrizve (3.0.3) |
| `list_start_free` | `""` | Egy nézet első listája – Free Packages: `""` = Mint minden nézetnél (3.0.3) |
| `slot_share_resume` | `first` | A szünetelő játékok így folytatódnak: `first` = elsőként, minden más előtt / `queue` = a szokásos sorrendben |
| `slot_share_batch` | 1 | Adjon helyet, ha ennyi játék vár |
| `slot_share_wait_minutes` | 60 | … vagy ennyi perc várakozás után (0 = soha) |
| `slot_share_keep_minutes` | 5 | Ne szüneteltesse az ennyi percen belül elkészülő játékokat |
| `slot_share_min_run_minutes` | 0 | Minden játék fusson legalább ennyi percig |
| `slot_share_return_seconds` | 30 | A hely visszaadása ennyi másodperc után |
| `slot_share_slow_minutes` | 30 | A feloldás ennyitől számít lassúnak (perc játékonként) |
| `slot_share_slow_max` | 0 | Lassú feloldások egyszerre (0 = nincs külön korlát) |
| `playtime_order` | `least_left` | sorrend |
| `target_mode` | `hours` | `hours`, `price`, `combo`, `beat` |
| `price_source` / `price_goal` / `price_max_hours` / `price_country` / `itad_key` | `regular` / 0.00 / 0 / `DE` / üres | az óránkénti ár célja |
| `paid_on` | ki | Kifizetett árak – A vásárlási előzmények beolvasása magától (3.3.0) |
| `paid_days` | 1 | Kifizetett árak – Újbóli beolvasás ennyi nap után [1–30] (3.3.0) |
| `paid_else` | `regular` | Kifizetett árak – Játékok ismert vásárlás nélkül: `regular` = A rendes Steam-ár használata / `current` = A mai Steam-ár használata / `none` = Maradjanak ki (3.3.0) |
| `paid_split` | `price` | Kifizetett árak – Több játék egy vásárlásban: `price` = Elosztás a rendes árak szerint / `even` = Egyenlő elosztás (3.3.0) |
| `paid_dlc` | ki | Kifizetett árak – A DLC-k és a zenei albumok adódjanak a játékuk árához (3.3.0) |
| `paid_gifts` | be | Kifizetett árak – A másoknak szánt ajándékok is kiadásnak számítsanak (3.3.0) |
| `paid_ingame` | be | Kifizetett árak – A játékon belüli vásárlások is kiadásnak számítsanak (3.3.0) |
| `paid_guard` | be | Kifizetett árak – A visszatérítés-védelem a vásárlás valódi napjától számoljon (3.3.0) |
| `paid_tell` | `deadline, cheaper` | Kifizetett árak – Szóljon erről: `deadline` = Hamarosan lejár a visszatérítési idő / `cheaper` = Egy még visszaadható játékom olcsóbb lett (3.3.0) |
| `paid_tell_days` | 2 | Kifizetett árak – Szóljon ennyi nappal a határidő előtt [1–13] (3.3.0) |
| `paid_cheaper` | 20 | Kifizetett árak – Szóljon ennyi százalékkal olcsóbbtól [1–90] (3.3.0) |
| `paid_desktop` | be | Kifizetett árak – Üzenet ezen a PC-n (3.3.0) |
| `paid_phone` | be | Kifizetett árak – Üzenet a telefonra (3.3.0) |
| `beat_kind` / `beat_next_best` / `beat_factor` / `beat_extra_hours` / `beat_min_hours` / `beat_max_hours` / `beat_min_reports` / `beat_missing` | `main` / `true` / 100 / 0 / 0 / 0 / 1 / `skip` | a végigjátszási idő mint cél (1.6.4) |
| `igdb_client_id` / `igdb_client_secret` / `beat_column` / `beat_cache_days` | – / – / `true` / 30 | IGDB-hozzáférés, könyvtári oszlop, ennyi nap után kérdezi újra az IGDB-t (1.6.4) |
| `refund_guard` / `refund_guard_days` / `refund_guard_hours` | be / 14 / 2.0 | visszatérítésvédelem |
| `licence_check` / `licence_retry_days` | be / 7 | A licenc nélküli játékok kihagyása / A Steam újbóli megkérdezése ennyi idő után (nap) [1–365] (1.7.5) |
| `dlc_check` | be | Hagyja ki azoknak a DLC-knek a teljesítményeit, amelyek nincsenek a fiókban (2.4.5) |
| `dlc_archived` | be | Az archivált teljesítményeket is hagyja ki (2.4.5) |
| `dlc_button` | be | „Hiányzó DLC-k” megjelenítése a lista fölött (2.4.5) |
| `dlc_prices` | be | Nézzen utána, mennyibe kerülnek a hiányzó DLC-k (2.4.5) |
| `dlc_retry_days` | 7 | Az ilyen játékok újbóli ellenőrzése (nap) (2.4.5) |
| `dlc_click_minutes` | 10 | Újbóli ellenőrzés, miután egy DLC megnyílt a Steamben (perc) (2.4.5) |
| `dlc_price_hours` | 24 | A hiányzó DLC-k árának megőrzése (óra) (2.4.5) |
| `achs_on` | be | „Készletek” oldal a teljesítmények ablakában (2.5.9) |
| `achs_run` | be | Az automatikus futás tartja magát a célokhoz (2.5.9) |
| `achs_goal` | 100 | Cél készletenként (%) (2.5.9) |
| `achs_goal_dlc` | 100 | Cél DLC-készletenként (%) (2.5.9) |
| `achs_pick` | common | 100% alatt melyek jöjjenek előbb: `common` = A leggyakoribbak elöl (ajánlott), `rare` = A legritkábbak elöl, `order` = A játék sorrendjében, `random` = Véletlenszerűen (2.5.9) |
| `achs_sort` | steam | A készletek sorrendje: `steam` = Mint a Steamen, `name` = Név szerint, `least` = A legkisebb haladás elöl, `most` = A legnagyobb haladás elöl, `size` = A legnagyobb készlet elöl (2.5.9) |
| `achs_show` | mind | Először megjelenített készletek: `all` = Összes készlet, `open` = Még hátravan, `done` = Célba ért, `closed` = Elérhetetlen (2.5.9) |
| `achs_single` | be | Egyetlen készletből álló játékoknál is (2.5.9) |
| `achs_column` | be | „Készlet” oszlop a teljesítmények listájában (2.5.9) |
| `achs_english` | ki | A készletek neve angolul (2.5.9) |
| `pause_when_playing` / `pause_ignore` | be / üres | szünet, amíg te játszol |
| `limit_watch` | be | Szóljon, ha én magam indítok játékot, és minden Steam-hely foglalt (1.9.9) |
| `limit_watch_action` | `room` | Mi történjen ilyenkor: `tell` = Csak szóljon / `room` = Szóljon, és egy pörgő játék adjon helyet |
| `limit_watch_pick` | `most_left` | Melyik játék ad helyet: `most_left` = A céljától legtávolabb álló / `least_left` = A céljához legközelebb álló / `newest` = A legutóbb elindított / `longest_run` = A legrégebb óta futó |
| `limit_watch_total` | 32 | Ennyi játék fölött számít telinek (1–32) |
| `limit_watch_seconds` | 5 | Ellenőrzés ennyi időnként (másodperc) |
| `limit_watch_after_seconds` | 0 | Csak ha a játékom már fut ennyi ideje (másodperc) |
| `limit_watch_repeat_minutes` | 0 | Emlékeztetés ennyi időnként (perc, 0 = játékonként egyszer) |
| `limit_watch_desktop` | be | Értesítés ezen a PC-n |
| `limit_watch_phone` | be | Üzenet a telefonos alkalmazásban |
| `limit_watch_room_default` | be | Az egyszeri átváltás erre: `room` (2.1.7) megtörtént |
| `other_device_enabled` / `other_device_action` / `other_device_modes` | be / `pause` (`notify`) / `playtime, achievements, cards` | Játék másik eszközön |
| `other_device_check_seconds` / `other_device_resume_minutes` / `other_device_error_minutes` | 60 / 2 / 15 | Másodpercek két ellenőrzés között / Ennyi perc várakozás a játék vége után / Folytatás ennyi válasz nélküli perc után (0 = várjon tovább) |
| `other_device_devices` / `other_device_profile` / `other_device_nonsteam` / `other_device_skip_devices` | be / be / ki / üres | A bejelentkezett Steam-eszközeim megkérdezése (Steam-bejelentkezés) / A Steam-profil megkérdezése (webes API-kulcs) / A nem Steam-játékok is számítsanak (csak az eszközlistánál) / Eszközök, amelyek nem számítanak |
| `rank_card` | be | A ranglistavadász megjelenítése a statisztika oldalán (1.9.5) |
| `rank_cards_first` | be | A számkártyák megjelenítése a ranglistavadász fölött (3.0.1) |
| `rank_view` | `all` | Visszaszámlálás és célok ehhez: `all` = Minden / `paid` = Csak a fizetős játékok / `known` = Steam számolja (2.4.9) |
| `rank_table` | be | A „minden / csak fizetős játékok” táblázat megjelenítése (2.4.9) |
| `rank_goal_mode` | `list` | Célok: `list` = egy listából / `step` = ennyi óránként egy |
| `rank_goals` | `10000; 20000; 50000; 100000; 250000; 500000; 1000000` | A célok listája. Pontosvesszővel elválasztva, az 50k is jó. Egy névtől rivális lesz: Barát = 40k. A riválisok mindkét módban számítanak. |
| `rank_step_hours` | 2000 | Ennyi óránként egy cél |
| `rank_step_rows` | 5 | Ennyit mutasson belőlük |
| `rank_far_goal` | 100000 | Második cél mellette, órában (0–100000000). Egy távoli cél saját visszaszámlálással, a következő lépésé mellett. 0 = kikapcsolva; ha elérted, eltűnik. |
| `rank_stripes` | `rows` | A helyezések és célok listájának árnyékolása: `rows` = minden második sor / `columns` = minden második oszlop / `both` = sorok és oszlopok / `off` = semmi (3.0.1) |
| `rank_clock` | `seconds` | Visszaszámlálás: `seconds` = másodpercre pontosan / `minutes` = percre pontosan / `days` = napokban |
| `rank_titles` | be | A rangcímem megjelenítése |
| `rank_decimals` | 3 | A teljes játékidő tizedesjegyei (0–20). A nagy számhoz a statisztika oldalán és a telefonos alkalmazásban; a kis kártyák rövidek maradnak. Maga a Steam csak perceket számol, minden finomabbat a program számol élőben. Az órája nanoszekundumnál ér véget: ps, fs és as alatta már csak látványosság. |
| `rank_split` | be | 4 tizedesjegytől felbontva órára, percre, másodpercre, ezredmásodpercre és így tovább |
| `rank_live_rate` | 10 | Frissítés másodpercenként, ha fel van bontva (1–30) |
| `rank_days` | `total` | A teljes játékidő átváltása napokra alatta: `total` = Nap tizedestörttel (730,4 nap) / `split` = Nap, óra, perc és másodperc / `off` = Ki |
| `rank_pace` | `auto` | Tempó: `auto` = automatikus / `measured` = a program mérése / `two_weeks` = a Steam utolsó két hete / `plan` = legjobb eset (minden hely éjjel-nappal) |
| `rank_window_days` | 7 | Mérés az utolsó ennyi napon |
| `rank_min_hours` | 12 | A mérés ennyi óra után megbízható |
| `rank_history_days` | 0 | A mért előzmények megőrzése ennyi napig. 0 = örökké. Az előzmény óránként egy szám, később naponta egy. |
| `rank_count_free` | be | Az ingyenes játékok is számítsanak |
| `rank_count_apps` | be | A programok is számítsanak |
| `rank_count_tools` | be | Az eszközök is számítsanak (4.0.6) |
| `rank_count_family` | ki | A kölcsönzött családi játékok is számítsanak |
| `rank_paid_unsold` | ki | A már nem kapható játékok is fizetősnek számítsanak (2.4.9) |
| `rank_ladder` | ki | A helyezésem lekérdezése a Steam Laddertől. Elküldi a Steam ID-det és a kulcsodat a steamladder.com oldalnak, semmi mást. Minden fenti nélküle is működik. (2.1.2) |
| `ladder_key` | `""` | Steam Ladder-kulcs. A steamladder.com-fiókodból származik. Titkosítva tárolódik. |
| `rank_ladder_area` | `country` | Riválisok innen: `country` = a saját országomból / `region` = a régiómból (3.0.0) / `world` = az egész világról |
| `rank_ladder_minutes` | 10 | A Steam Ladder számainak újratöltése ennyi percenként. 0 = csak a gombbal. (3.0.0) |
| `rank_ladder_rows` | 5 | Ennyi riválist mutasson |
| `rank_ladder_patron` | ki | Steam Ladder-támogató vagyok a Patreonon. A Steam Ladder ilyenkor óránként magától frissíti a profilodat. Az alkalmazás ezt már nem indítja el, csak a számokat tölti be. (4.0.7) |
| `rank_ladder_refresh` | be | A Steam Ladder olvassa be újra a profilomat a kérdés előtt. E nélkül a helyezésed régi órákon alapulhat. Legfeljebb 4 óránként. (2.9.2) |
| `rank_ladder_refresh_hours` | 4 | Az óráim újbóli beolvastatása ennyi óránként. Rögzített időpontokban, éjféltől számolva. 4 = 0, 4, 8, 12, 16 és 20 órakor. Ha a Steam Ladder elutasítja, a program percenként újra próbálja. (3.0.0) |
| `rank_places` | be | A következő helyezések megjelenítése, messze a legjobb 100 alatt is (2.9.2) |
| `rank_place_rows` | 5 | Ennyi következő helyezést mutasson (2.9.2) |
| `rank_place_step` | 0 | Lépésköz a helyezések között. 1 = minden egyes helyezés. 0 = automatikus: kerek számok, amelyek illenek a helyezésedhez. (2.9.2) |
| `rank_place_since` | `day` | A helyezésem összehasonlítása ezzel: `day` = az előző nappal, `week` = az egy héttel ezelőttivel, `month` = az egy hónappal ezelőttivel, `start` = a legelső lekérdezéssel (2.9.2) |
| `party_on` | be | Ünneplés, ha a teljes játékidő elér egy célt (3.0.7) |
| `party_goals` | `20000` | Megünnepelendő célok. Válaszd el őket pontosvesszővel (;), és ha akarod, adj nekik nevet: 20k; Félút = 50000 (3.0.7) |
| `party_source` | `own` | Mit ünnepeljen: `own` = csak ezeket a célokat / `countdown` = a visszaszámlálás céljait / `both` = mindkettőt (3.0.7) |
| `party_view` | `all` | Az összesítés, amely számít: `all` = Minden / `paid` = Csak a fizetős játékok / `known` = Steam számolja (3.0.7) |
| `party_late_days` | 7 | Az elmaradt ünneplés pótlása legfeljebb ennyi nappal később. Azokhoz a célokhoz, amelyeket elértél, mielőtt a program ünnepelhette volna őket. 0 = soha. (3.0.7) |
| `party_show` | `note` | A PC-n: `note` = egy kis értesítés gombbal / `open` = azonnal a kép, ha az ablak elöl van / `off` = semmi, csak egy sor a statisztikában (3.0.7) |
| `party_animate` | be | Hulljon egy kis konfetti (3.0.7) |
| `party_wait_play` | be | Várakozás, amíg én magam játszom (3.0.7) |
| `party_quiet` | be | Várakozás a csendes időszakban (3.0.7) |
| `party_quiet_from` | 22 | Csend ettől (óra) (3.0.7) |
| `party_quiet_to` | 8 | Csend eddig (óra) (3.0.7) |
| `party_phone` | be | A telefonos alkalmazásnak is szóljon (3.0.7) |
| `party_humor` | be | Egy száraz mondat a szám alatt (3.0.7) |
| `party_pic_form` | `wide` | Formátum: `wide` = fekvő (1920 × 1080) / `square` = négyzetes (1080 × 1080) / `story` = álló (1080 × 1920) (3.0.7) |
| `party_pic_look` | `auto` | Színek: `auto` = mint az ablak / `dark` = sötét / `light` = világos (3.0.7) |
| `party_pic_name` | – | Név a képen. Hagyd üresen, ha név nélküli képet szeretnél. (3.0.7) |
| `party_pic_date` | be | Dátum a képen (3.0.7) |
| `party_pic_days` | be | Megállás nélküli napok a képen (3.0.7) |
| `party_pic_games` | be | Játékok száma a képen (3.0.7) |

## Teljesítmények
| Kulcs | Alapértelmezett | Jelentés |
|---|---|---|
| `achievements_max_parallel` | 1 | játékok egyszerre |
| `achievements_max` | 0 | legfeljebb ennyi játékonként, 0 = mind |
| `achievements_delay_seconds` / `achievements_delay_max_seconds` | 0 / 0 | szünet a teljesítmények között |
| `achievements_natural` | ki | előbb a gyakoriak |
| `ach_pace_mode` | `manual` | Sorrend és szünetek: `manual` = Kézi (saját szünet másodpercben) / `global` = A világszintű feloldási arányokból / `friend` = Mint egy barát nyilvános profiljában |
| `ach_pace_basis` | `game` | Az idő megadása `game` = óra játékonként / `achievement` = átlagos perc teljesítményenként |
| `ach_pace_hours` | 10 | Óra egy játék összes teljesítményéhez |
| `ach_pace_minutes` | 15 | Perc teljesítményenként (átlag) |
| `ach_pace_even_share` | 25 | Az egyenletesen elosztott idő aránya (%) |
| `ach_pace_jitter` | 30 | Minden szünet véletlen ingadozása (± %) |
| `ach_pace_min_gap_seconds` | 20 | Legrövidebb szünet (másodperc) |
| `ach_pace_max_gap_minutes` | 180 | Leghosszabb szünet (perc, 0 = nincs korlát) |
| `ach_pace_first_delay_minutes` | 5 | Várakozás az első teljesítmény előtt (perc) |
| `ach_pace_friend` | – | Barát (SteamID64, profilhivatkozás vagy egyéni név) |
| `ach_pace_friend_speed` | 1 | Sebesség (2 = kétszer olyan gyors, mint a barát) |
| `ach_pace_missing` | `global` | Teljesítmények, amelyek a barátnak nincsenek meg: `global` = feloldás utána, a világszintű arány szerint / `blend` = oldja fel közben, ahová a világszintű arány szerint illik / `skip` = maradjanak zárolva |
| `ach_pace_fallback` | `global` | Ha a profil egy játéknál semmit sem mutat: `global` = a világszintű feloldási arányok használata / `skip` = hagyja békén a játékot |
| `ach_pace_more` | – | További profilok (vesszővel elválasztva) (2.5.4) |
| `ach_pace_pick` | `first` | Több profil esetén: `first` = az első megfelelőt vegye / `most` = azt vegye, amelyikben a legtöbb teljesítmény van (2.5.4) |
| `ach_pace_take` | `both` | Mit vegyen át a profilból: `both` = a sorrendet és a szüneteket / `order` = csak a sorrendet (2.5.4) |
| `ach_pace_stretch` | `speed` | Egy játék hossza: `speed` = mint a profilban, a sebességgel módosítva / `total` = nyújtsa vagy rövidítse a lent megadott időre (2.5.4) |
| `ach_pace_min_cover` | 20 | Ennyi teljesítményhez legyen feloldási időpont a profilban (%, 0 = mindegy) (2.5.4) |
| `ach_pace_max_bulk` | 50 | Profil kihagyása, ha egy pillanatban ennél több jött (%, 100 = soha) (2.5.4) |
| `ach_pace_keep_days` | 30 | Sablonok megőrzése (nap, 0 = minden alkalommal megkérdezi a Steamet) (2.5.4) |
| `ach_pace_night` | ki | Éjjel ne oldjon fel semmit (2.5.4) |
| `ach_pace_night_from` | 23 | Csend ettől (óra) (2.5.4) |
| `ach_pace_night_to` | 7 | Csend eddig (óra) (2.5.4) |
| `ach_pace_night_spread` | 45 | Az éjszaka után véletlenszerűen, legfeljebb ennyi perc múlva folytatja (2.5.4) |
| `ach_pace_games` | – | Saját profil ehhez a játékhoz (2.5.4) |
| `ach_fast_*` | `effort`, 0, 0, 0 … | Leggyorsabb 100%: sorrend (`effort`, `rarest`, `open`, `progress`, `hours`), legtöbb nyitott teljesítmény, legalacsonyabb arány, legkisebb előrehaladás, mely játékok maradnak ki, a ritkák súlya |
| `ach_rates_days`, `ach_scan_parallel`, `ach_scan_delay_ms` | 30, 4, 200 | Meddig maradnak frissek a világszintű arányok, egyszerre beolvasott játékok, szünet két lekérés között |
| `ach_guide_*` | `steam` | Útmutatókeresés: oldal (`steam`, `google`, `duckduckgo`, `bing`, `youtube`, `custom`), saját cím, további szavak, pontos kifejezés, sorrend a Steamen |
| `ach_chart_*` | 90, `day`, `auto` | Diagram: időszak napokban (0 = minden), oszloponként `day`/`week`/`month`/`year`, forrás, logaritmikus skála, göngyölt összeg |
| `ach_count_library` | be | a könyvtár minden teljesítménye számítson |
| `ach_count_steam` | be | számolás úgy, mint a Steam-profilban (1.0.9) |
| `ach_table_on` | be | A „könyvtár, ingyenes csomagok, teljes Steam” táblázat megjelenítése a Teljesítmények lapon (2.2.1) |
| `ach_table_games` | be | Oszlop a játékok számával (2.2.1) |
| `ach_table_have` | be | Oszlop azzal, ami már megvan (2.2.1) |
| `ach_table_gone` | ki | A már nem árult játékok is számítsanak (2.2.1) |
| `ach_table_only_games` | ki | „A Steam összes játéka”: csak valódi játékok, demók és szoftverek nélkül (2.2.1) |
| `perfect_on` | `true` | A 100%-os játékok figyelése (3.2.0) |
| `perfect_hours` | `12` | Ránézés ennyi óránként (1–168) (3.2.0) |
| `perfect_tell` | `["new", "gone"]` | Szóljon erről: `new` Új teljesítmények kerültek be / `gone` Teljesítmények visszaálltak / `back` Egy játék újra 100%-on van (3.2.0) |
| `perfect_min` | `1` | Jelentés ennyi új teljesítménytől (1–100) (3.2.0) |
| `perfect_again` | `"run"` | Mikor oldja fel a teljesítménymód az újakat: `run` Amikor legközelebb fut / `wait` Csak néhány nap után / `hand` Csak ha szólok (3.2.0) |
| `perfect_wait_days` | `7` | Ennyi nap várakozás (1–90) (3.2.0) |
| `perfect_family` | `false` | A Steam-családtól kölcsönzött játékok is (3.2.0) |
| `perfect_keep_days` | `365` | Az újra 100%-os játékok megtartása a listában (nap) (0–3650) (3.2.0) |
| `perfect_desktop` | `true` | Üzenet ezen a PC-n (3.2.0) |
| `perfect_phone` | `true` | Üzenet a telefonra (3.2.0) |
| `catalog_cache` | ki | válaszok gyorsítótárazása a Steam minden alkalmazásához, nem csak a könyvtáradhoz (1.1.9) |
| `cache_dir` | üres | saját mappa minden gyorsítótárnak; üres = `<data folder>\cache` (1.1.9) |
| `log_dir` | üres | saját mappa a naplófájloknak; üres = az adatmappa (1.8.3) |
| `move_compare` | `content` | hogyan vesse össze az áthelyezett másolatot: `content` vagy `size` (1.8.3) |
| `move_originals` | `delete` | az eredetik áthelyezés után: `delete` vagy `keep` (1.8.3) |
| `connect_settings` | `old` | kinek a beállításai számítanak egy régi mappa összekapcsolásakor: `old` (a mappáé) vagy `new` (ezé a PC-é) (2.1.5) |
| `achievements_order` | `progress` | sorrend |

## Free Packages
| Kulcs | Alapértelmezett | Jelentés |
|---|---|---|
| `free_include_games` / `_demos` / `_dlc` / `_software` / `_soundtracks` / `_mods` | be/ki/be/be/ki/ki | típusok |
| `free_only_achievements` / `free_only_trading_cards` | be / ki | jellemzők |
| `free_skip_owned` / `free_owned_from_steam` / `free_precheck` / `free_skip_ignored` | be | ellenőrzések begyűjtés előtt |
| `free_only_wishlist` / `free_only_promos` | ki | szűkítés |
| `free_reload_search` / `free_reload_details` / `free_reload_auto_skips` / `free_reload_manual_skips` | be / be / be / ki | 🔄 Újratöltési ablak: mi törlődjön (az utolsó választást megjegyzi) |
| `free_window_limit` / `free_window_minutes` / `free_cooldown_minutes` | 30 / 90 / 91 | a Steam aktiválási korlátja |
| `free_random_checks` | 2 | véletlen csomagok, amelyek elutasítás után döntenek, 0 = amíg egy nem sikerül |
| `free_request_delay` | 1.5 | másodpercek a lekérések között |
| `free_include_playtests` / `free_playtest_request` | ki / ki | játéktesztek mint típus; hozzáférés kérése a zártakhoz |
| `free_min_rating` / `free_min_reviews` / `free_keep_unrated` / `free_rating_from_base` | 0 / 0 / ki / be | legkisebb értékelés %-ban, értékelések legkisebb száma, az értékelés nélküli címek megtartása, az alapjáték értékelésének használata |
| `free_tags_include` / `free_tags_exclude` / `free_tags_mode` | – / – / bármi | keresett Steam-címkék azonosítói / nem kívánt; `any` vagy `all` közülük |
| `free_languages` / `free_languages_mode` / `free_language_audio` / `free_keep_unknown` | – / bármi / ki / be | Steam-nyelvek számai; `any` vagy `all`, csak teljes hanggal, az adatok nélküli címek megtartása |
| `free_pause_when_playing` / `free_pause_resume_minutes` | be / 0 | a begyűjtés szünetel, amíg játszol; ennyi perc ráadás a játék bezárása után |
| `free_watch_hours` / `free_watch_claim` | 0 / be | figyelő |
| `free_live` / `free_live_minutes` | be / 5 | a Steam változáslistájának olvasása; ennyi perc két ránézés között (1–1440) |
| `free_live_first` / `free_live_tell` | mind / mind | mi kerüljön előre / miről szóljon: `all`, `timed` (csak záró dátummal), `off` |
| `free_live_claim` | ki | A találatok azonnali hozzáadása, akkor is, ha a Free Packages nem fut |
| `free_live_unreleased` / `free_live_recheck_hours` / `free_live_keep_days` | be / 6 / 30 | a még meg nem jelent csomagok megjegyzése; újabb ránézés ennyi óránként: …; egy találat elfelejtése ennyi nap után: … |
| `free_live_catalog` | be | a megváltozott játékok beírása a Steam-katalógusba (ehhez `catalog_cache` kell) |
| `free_dlc` | be | Minden játék ingyenes DLC-inek keresése (2.4.6) |
| `free_dlc_own` | be | A már meglévő játékaid is (2.4.6) |
| `free_dlc_first` | új | A várólista elejére: `new` = Az éppen hozzáadott játékok DLC-i, `all` = Az összes ingyenes DLC, `off` = Semmi, maradjon a lista sorrendje (2.4.6) |
| `free_dlc_claim` | új | Hozzáadás „Indítás” nélkül: `new` = Rögtön a játékuk hozzáadása után, `all` = Mindet, `off` = Soha, csak amíg a Free Packages fut (2.4.6) |
| `free_dlc_always` | be | Akkor is, ha a DLC-k fent ki vannak kapcsolva (2.4.6) |
| `free_dlc_steam` | ki | A csak a Steammel hozzáadható DLC-k megnyitása a Steamben (2.4.6) |
| `free_dlc_tell` | be | Szóljon, ha talált valamit (2.4.6) |
| `free_dlc_days` | 14 | Egy játék újbóli átnézése ennyi nap után (2.4.6) |
| `free_dlc_pause_ms` | 1000 | Szünet két kérdés között (ms) (2.4.6) |
| `pipeline_loop` | be | végtelen ciklus: a következő csomagok a várakozás után (a láncolat többi lépése az 1.0.5-ben megszűnt) |

## Eszközök
| Kulcs | Alapértelmezett | Jelentés |
|---|---|---|
| `cards_parallel` / `cards_check_minutes` | 4 / 20 | játékkártyák |
| `cards_order` | fewest_drops | Sorrend: `fewest_drops` előbb a legkevesebb hátralévő kártya, `most_drops` előbb a legtöbb hátralévő kártya, `least_played` előbb a legkevesebbet játszott, `most_played` előbb a legtöbbet játszott, `name` név szerint, `appid` AppID szerint, `random` véletlen (1.6.1) |
| `cards_warmup_hours` / `cards_warmup_parallel` | 0 / 20 | Bemelegítés: előbb az ennyi óra alatti játékok fussanak együtt (0 = ki) / Egyszerre futó játékok a bemelegítés alatt (1.6.1) |
| `cards_mode` | `sweep` | Játékkártyák – Hogyan: `sweep` = Egy menetben (ajánlott) / `all` = Mind egyszerre / `own` = Saját számok (3.0.4) |
| `cards_sweep_hours` | 3.0 | Játékkártyák – Ennyi óra kell előbb egy játéknak (3.0.4) |
| `cards_quick_minutes` | 5 | Játékkártyák – Új kártyák keresése ennyi percenként (3.0.4) |
| `cards_skip_hours` | 6.0 | Játékkártyák – Ennyi óra kártya nélkül, aztán a többi jön előbb (3.0.4) |
| `cards_hold_others` | be | Játékkártyák – A Játékidő és a Teljesítmények szüneteltetése közben (3.0.4) |
| `cards_tell` | `card` | Játékkártyák – Üzenet a telefonra: `card` = minden kártyánál / `game` = minden elkészült játéknál / `end` = csak amikor minden kész / `off` = soha (3.0.4) |
| `cw_on` | ki | Kártyafigyelő – Nyitott játékkártyák önálló keresése (3.3.1) |
| `cw_hours` | 12 | Kártyafigyelő – Ránéz ennyi óránként [1–168] (3.3.1) |
| `cw_do` | `start` | Kártyafigyelő – Ha vannak nyitott kártyák: `start` = Begyűjtés / `tell` = Csak szóljon (3.3.1) |
| `cw_which` | `all` | Kártyafigyelő – Mely kártyák számítanak: `all` = Minden nyitott kártya / `new` = Csak az utolsó ránézés óta érkezett kártyák (3.3.1) |
| `cw_only` | ki | Kártyafigyelő – Csak az új kártyákat hozó játékokból gyűjtsön (3.3.1) |
| `cw_min` | 1 | Kártyafigyelő – Csak ennyi nyitott kártyától induljon [1–100] (3.3.1) |
| `cw_busy` | `now` | Kártyafigyelő – Ha a játékidő vagy a teljesítmények futnak: `now` = Ennek ellenére is a kártyák indítása / `wait` = Megvárni, amíg végeznek (3.3.1) |
| `cw_refund` | be | Kártyafigyelő – Hagyja békén a még visszatéríthető játékokat (3.3.1) |
| `cw_desktop` | be | Kártyafigyelő – Üzenet ezen a PC-n (3.3.1) |
| `cw_phone` | be | Kártyafigyelő – Üzenet a telefonra (3.3.1) |
| `market_sell_enabled` | ki | Eladás engedélyezése (mindig előnézettel és kérdéssel) (1.6.1) |
| `market_strategy` | legalacsonyabb | Árszabály: `lowest` annyi, mint a legolcsóbb ajánlat, `undercut` épp a legolcsóbb ajánlat alatt, `median` a legutóbbi eladások mediánja, `higher` az ajánlat és a medián közül a magasabb (1.6.1) |
| `market_undercut` | 1 | Alákínálás ennyivel (cent) (1.6.1) |
| `market_adjust_percent` | 0 | Ár emelése vagy csökkentése (%) (1.6.1) |
| `market_min_price` | 0.05 | A legalacsonyabb ár, amelyet a vevő fizet (1.6.1) |
| `market_review_above` | 2 | E fölött az ár fölött csak egyesével (0 = ki) (1.6.1) |
| `market_keep_copies` | 1 | Példányok tárgyanként, amelyek maradnak (1.6.1) |
| `market_keep_foil` | be | Fóliás kártyát soha ne adjon el (1.6.1) |
| `market_kinds` | kártya | A „Javaslat” ezt választja: `card` Kártya, `foil` Fóliás kártya, `booster` Bónuszcsomag, `background` Háttér, `emoticon` Hangulatjel, `gems` Drágakövek, `other` Egyéb (1.6.1) |
| `market_exclude` | "" | Ezeknek a játékoknak a tárgyait soha ne adja el (AppID-k) (1.6.1) |
| `market_daily_items` | 50 | Darab naponta legfeljebb (0 = nincs korlát) (1.6.1) |
| `market_daily_value` | 0 | Összeg naponta legfeljebb (0 = nincs korlát) (1.6.1) |
| `market_price_pause` | 4 | Szünet az árak között (másodperc) (1.6.1) |
| `market_sell_pause` | 10 | Szünet az eladások között (másodperc) (1.6.1) |
| `market_sell_block` | 0 | Hosszabb szünet ennyi tárgy után (0 = soha) (3.2.5) |
| `market_sell_rest` | 5 | A szünet hossza (perc) (3.2.5) |
| `market_sell_waiting` | 0 | Várjon, amíg ennyi hirdetés megerősítetlen (0 = ne nézze) (3.2.5) |
| `market_sell_order` | `list` | Az eladás sorrendje: `list` = mint a listában, `dear` = a legdrágább elöl, `cheap` = a legolcsóbb elöl, `game` = játékonként (3.2.5) |
| `market_backoff_minutes` | 5 | Várakozás „túl sok kérés” után (perc) (1.6.1) |
| `market_price_hours` | 12 | Egy ár használata ennyi ideig (óra) (1.6.1) |
| `market_currency` | 3 | Pénznem, amíg a pénztárca ismeretlen (1.6.1) |
| `market_destroy_enabled` | ki | Drágakövek, kitűzők és bónuszcsomagok engedélyezése (nem vonható vissza) (1.6.1) |
| `market_orders_with_prices` | ki | Az „Árak lekérése” a legmagasabb vételi ajánlatot is lekérdezi (1.8.9) |
| `market_order_min_percent` | 70 | Vételi ajánlatra csak a legolcsóbb ajánlat ekkora részétől adjon el (%, 0 = mindig) (1.8.9) |
| `market_order_levels` | 1 | Hány árszint vételi ajánlatait használja (1.8.9) |
| `market_reprice_raise` | be | Az új ár magasabb is lehet (1.8.9) |
| `market_reprice_max_drop` | 50 | Soha ne csökkentsen árat ennél többel (%) (1.8.9) |
| `market_reprice_min_change` | 1 | A kisebb árváltozásokat hagyja békén (cent) (1.8.9) |
| `market_reprice_min_days` | 0 | Csak a legalább ennyi napos hirdetések (1.8.9) |
| `market_booster_keep` | 0 | Bónuszcsomagok játékonként, amelyek bontatlanok maradnak (1.8.9) |
| `market_booster_gems_keep` | 0 | Drágakő, amely megmarad (1.8.9) |
| `market_booster_untradable` | ki | Olyan drágakövet is használjon, amelyből nem cserélhető csomag lesz (1.8.9) |
| `market_booster_max` | 10 | Egyszerre készített bónuszcsomagok legfeljebb (0 = nincs korlát) (1.8.9) |
| `market_trade_bot` | be | A hiányzó kártyák megjelenítése a cserebotnál (SteamCardExchange) (1.9.1) |
| `market_trade_filter` | mind | A kitűzőlista ezt mutatja: `all` minden kitűző, `some` csak ahol a cserebotnál van kártya, `complete` csak ha a cserebotnál minden hiányzó kártya megvan (1.9.1) |
| `market_trade_max_missing` | 0 | Ezzel a szűrővel: legfeljebb ennyi hiányzó kártya (0 = bármennyi) (1.9.1) |
| `market_trade_max_credits` | 0 | Ezzel a szűrővel: legfeljebb ennyi kredit kártyánként (0 = bármennyi) (1.9.1) |
| `market_trade_auto` | ki | A cserebot megkérdezése a kitűzők minden betöltésekor (1.9.1) |
| `market_trade_details` | be | A „Hiányzó kártyák” a cserebot oldalát is beolvassa a játékhoz (1.9.1) |
| `market_trade_hours` | 6 | A cserebot készlete ennyi óráig jó (1.9.1) |
| `inventory_filter` | {} | Szűrő (1.9.3) |
| `inventory_protect` | [] | Védelem be/ki (1.9.3) |
| `inventory_kinds` | card, foil, booster, background, emoticon, other | A „Minden eladása” ezekre terjed ki (1.9.3) |
| `inventory_keep_copies` | 0 | Példányok tárgyanként, amelyek maradnak (1.9.3) |
| `inventory_keep_foil` | ki | Fóliás kártyát soha ne adjon el (1.9.3) |
| `inventory_min_price` | 0.03 | A legalacsonyabb ár, amelyet a vevő fizet (1.9.3) |
| `inventory_review_above` | 2.0 | E fölött az ár fölött csak egyesével (0 = ki) (1.9.3) |
| `inventory_daily_items` | 0 | Darab naponta legfeljebb (0 = nincs korlát) (1.9.3) |
| `inventory_daily_value` | 0.0 | Összeg naponta legfeljebb (0 = nincs korlát) (1.9.3) |
| `inventory_fresh_hours` | 6 | Eladás előtt kérdezze le újra az ennél régebbi árakat (óra) (1.9.3) |
| `inventory_autoload` | be | A raktár betöltése az oldal megnyitásakor (1.9.3) |
| `inventory_autoprice` | ki | Árak lekérése rögtön a betöltés után (1.9.3) |
| `inventory_skip_games` | "" | Ezeknek a játékoknak a raktárát ne töltse be (AppID-k) (1.9.3) |
| `inventory_load_pause` | 3.0 | Szünet két raktár között (másodperc) (1.9.3) |
| `inventory_double` | market | Dupla kattintás (1.9.3) |
| `inventory_columns` | name, game, kind, count, net, total, state | Oszlopok (1.9.3) |
| `inventory_old_prices` | be | A régi árak maradjanak láthatók (szürkén), amíg nincsenek újak (2.3.8) |
| `inventory_worth` | be | Naponta egyszer jegyezze fel, mennyit ér a raktár (2.3.8) |
| `inventory_history_auto` | ki | Az ártörténet betöltése az árakkal együtt (tárgyanként még egy kérdés) (2.3.8) |
| `inventory_update_days` | 1 | A tárgyaim (tartalom és árak) (2.4.4) |
| `inventory_history_hours` | 168 | Ártörténet újbóli lekérdezése ennyi idő után (óra) (2.3.8) |
| `inventory_history_days` | 0 | Ennyi nap előzmény megőrzése tárgyanként (0 = minden) (2.3.8) |
| `inventory_log_keep` | ki | Meddig őrizze meg (2.4.0) |
| `inventory_log_own_days` | 60 | Saját napszám (a régebbi bejegyzések törlődnek) (2.4.0) |
| `inventory_log_counts` | be | Feljegyzés, ha változik a darabszám (2.4.0) |
| `inventory_log_prices` | be | Feljegyzés, ha változik az ár (2.4.0) |
| `inventory_log_step` | módosítás | Milyen szorosan kövesse az árakat (2.4.0) |
| `inventory_log_auto_hours` | 24 | A raktár magától is töltődjön be ennyi óránként (0 = csak a Betöltés gombra) (2.4.0) |
| `inventory_log_auto_prices` | ki | Ilyenkor az árakat is kérdezze le (tárgyanként egy kérdés) (2.4.0) |
| `inventory_log_items` | {} | Ennek a tárgynak a megőrzése (2.4.0) |
| `wishlist_check_hours` / `wishlist_min_discount` / `wishlist_max_price` / `wishlist_country` | 0 / 50 / 0 / auto | akcióriasztó |
| `wp_scope` | `all` | Kívánságlista és akcióriasztó – Szóljon erről: `all` = a kívánságlista minden játékáról / `own` = csak a saját kívánt árral rendelkező játékokról (3.3.3) |
| `wp_low` | `off` | Kívánságlista és akcióriasztó – Minden játék: a legalacsonyabb árnál is: `off` = nem / `match` = ha eléri / `new` = csak ha alámegy (3.3.3) |
| `wp_ends` | 0 | Kívánságlista és akcióriasztó – Emlékeztessen ennyi órával egy ajánlat vége előtt (0 = nem) [0–168] (3.3.3) |
| `wp_desktop` | be | Kívánságlista és akcióriasztó – Üzenet ezen a PC-n (3.3.3) |
| `wp_phone` | be | Kívánságlista és akcióriasztó – Üzenet a telefonra (3.3.3) |
| `savegame_dir` / `savegame_keep` | adatmappa / 10 | játékállások |
| `asv_on` | ki | A játékállások automatikus mentése – Biztonsági mentés játék után (3.3.4) |
| `asv_keep` | 5 | A játékállások automatikus mentése – Automatikus mentések játékonként (0 = mind) [0–999] (3.3.4) |
| `asv_scope` | `all` | A játékállások automatikus mentése – Mely játékok: `all` = Mind, amivel játszom / `only` = Csak a listában lévők / `except` = Mind, kivéve a listában lévőket (3.3.4) |
| `asv_games` | `[]` | A játékállások automatikus mentése – Játékok listája (AppID-k) (3.3.4) |
| `asv_wait` | 20 | A játékállások automatikus mentése – Várakozás a játék vége után, másodpercben [5–600] (3.3.4) |
| `asv_start` | ki | A játékállások automatikus mentése – Mentés egy játék indulásakor is (3.3.4) |
| `asv_every` | 0 | A játékállások automatikus mentése – Játék közben is, ennyi percenként (0 = nem) [0–240] (3.3.4) |
| `asv_min` | 0 | A játékállások automatikus mentése – Csak legalább ennyi perc játék után [0–120] (3.3.4) |
| `asv_days` | 0 | A játékállások automatikus mentése – Az automatikus mentések törlése ennyi nap után (0 = soha) [0–3650] (3.3.4) |
| `asv_max_mb` | 500 | A játékállások automatikus mentése – Maradjanak ki az ennyi MB-nál nagyobb játékállású játékok [1–100000] (3.3.4) |
| `asv_total_mb` | 0 | A játékállások automatikus mentése – Hely az összes automatikus mentésnek együtt, MB-ban (0 = nincs korlát) [0–10000000] (3.3.4) |
| `asv_tell` | `trouble` | A játékállások automatikus mentése – Üzenetek az automatikus mentésekről: `trouble` = Csak ha valami nem sikerült / `all` = Minden mentés után / `none` = Soha (3.3.4) |
| `asv_desktop` | be | A játékállások automatikus mentése – Üzenet ezen a PC-n (3.3.4) |
| `asv_phone` | be | A játékállások automatikus mentése – Üzenet a telefonra (3.3.4) |
| `lv_on` | ki | Steam-szint – A szintem rendszeres ellenőrzése (3.3.5) |
| `lv_hours` | 12 | Steam-szint – Ránéz ennyi óránként [1–168] (3.3.5) |
| `lv_goal` | `next` | Steam-szint – Cél: `next` = A következő szint / `ten` = A következő kerek tízes (új bemutató) / `own` = Saját magam választotta szint (3.3.5) |
| `lv_own` | 100 | Steam-szint – A célom: szint [1–5000] (3.3.5) |
| `lv_badge` | 5 | Steam-szint – Kitűzők készítése eddig a szintig [1–5] (3.3.5) |
| `lv_foil` | ki | Steam-szint – Fóliás kitűzők is (drága) (3.3.5) |
| `lv_skip_drops` | be | Steam-szint – Azoknak a játékoknak a kihagyása, amelyekből még ingyen esnek kártyák (3.3.5) |
| `lv_step` | 0 | Steam-szint – Legfeljebb ennyit egy kitűzőszintre (0 = nincs korlát) [0–1000] (3.3.5) |
| `lv_budget` | 0 | Steam-szint – Összesen legfeljebb (0 = nincs korlát) [0–100000] (3.3.5) |
| `lv_sets` | 10 | Steam-szint – Ennyi készletet számoljon ki egy menetben [1–200] (3.3.5) |
| `lv_tell` | `up` | Steam-szint – Szóljon: `up` = Minden új szintnél / `goal` = Csak ha elértem a saját célomat / `none` = Soha (3.3.5) |
| `lv_desktop` | be | Steam-szint – Üzenet ezen a PC-n (3.3.5) |
| `lv_phone` | be | Steam-szint – Üzenet a telefonra (3.3.5) |
| `sc_on` | ki | Steam-ellenőrzés – A Steam rendszeres ellenőrzése (3.3.7) |
| `sc_tell` | `changed` | Steam-ellenőrzés – Szóljon erről: `changed` = Csak ha a Steam változtatott valamit / `all` = Lejárt bejelentkezésnél, rossz kulcsnál vagy hibánál is / `none` = Soha (3.3.7) |
| `sc_hours` | 24 | Steam-ellenőrzés – Ránéz ennyi óránként [1–336] (3.3.7) |
| `sc_sure` | 2 | Steam-ellenőrzés – Csak ennyi egymást követő ellenőrzés után szóljon [1–5] (3.3.7) |
| `sc_well` | be | Steam-ellenőrzés – Akkor is szóljon, ha újra működik (3.3.7) |
| `sc_pause` | 1 | Steam-ellenőrzés – Szünet két kérdés között (másodperc) [0.5–30] (3.3.7) |
| `sc_slow` | 10 | Steam-ellenőrzés – A válasz ennyi másodperctől számít lassúnak (0 = soha) [0–60] (3.3.7) |
| `sc_probes` | `all` | Steam-ellenőrzés – Mit kérdezzen a Steamtől: `price` = Árak az áruházban / `dlcs` = Egy játék DLC-i (3.4.9) / `details` = Egy játék adatai / `page` = Egy játék áruházi oldala / `search` = Ingyenes játékok keresése / `tags` = A címkék nevei / `rare` = A teljesítmények ritkasága / `sets` = Teljesítménylista a készleteivel / `news` = Egy játék hírei / `players` = Hányan játszanak egy játékkal (3.5.2) / `mods` = A Műhely-modok verziói (3.5.9) / `servers` = A Steam-kiszolgálók listája / `market` = Árak a piacon / `library` = A játékaid és az óráik / `counts` = A teljesítményeid játékonként / `trophies` = Mennyire ritkák a teljesítményeid (3.4.3) / `level` = A szinted és a kitűzőid / `profile` = A profilod / `wishes` = A kívánságlistád / `friends` = A barátlistád / `owned` = Ami a fiókodé / `licences` = A licenceid / `history` = A vásárlási előzményeid / `cloud` = Fájlok a Steam-felhőben (3.5.3) / `badges` = A kitűzőoldalad a kártyákkal / `inventory` = A raktárad / `wallet` = A tárcád pénzneme és díjai / `listings` = A hirdetéseid a piacon / `boosters` = A bónuszcsomag-készítés oldala / `family` = A Steam-családod / `devices` = A Steambe bejelentkezett eszközök (3.3.7) |
| `sc_desktop` | be | Steam-ellenőrzés – Üzenet ezen a PC-n (3.3.7) |
| `sc_phone` | be | Steam-ellenőrzés – Üzenet a telefonra (3.3.7) |
| `ssg_on` | ki | A képernyőképek automatikus másolása – Az új képernyőképek önműködő másolása (3.3.8) |
| `ssg_dir` | `""` | A képernyőképek automatikus másolása – A másolatok mappája. Üres = „Steam-Screenshots” a képeid között. Ha olyan mappát választasz, amelyet a felhőd szinkronizál, például a Proton Drive vagy a OneDrive, a képek maguktól odakerülnek. (3.3.8) |
| `ssg_layout` | `game` | A képernyőképek automatikus másolása – Így rendeződnek a másolatok: `game` = Játékonként egy mappa / `game_year` = Játék, azon belül év / `year_game` = Év, azon belül játék / `month` = Havonta egy mappa / `flat` = Mind egy mappában (3.3.8) |
| `ssg_scope` | `all` | A képernyőképek automatikus másolása – Mely játékok: `all` = Mind, amivel játszom / `only` = Csak a listában lévők / `except` = Mind, kivéve a listában lévőket (3.3.8) |
| `ssg_games` | `[]` | A képernyőképek automatikus másolása – Játékok listája (AppID-k) (3.3.8) |
| `ssg_play` | be | A képernyőképek automatikus másolása – Nézzen körül, amikor abbahagyok egy játékot (3.3.8) |
| `ssg_wait` | 10 | A képernyőképek automatikus másolása – Várakozás a játék vége után, másodpercben [5–600] (3.3.8) |
| `ssg_every` | 60 | A képernyőképek automatikus másolása – Nézzen körül ennyi percenként is (0 = nem) [0–1440] (3.3.8) |
| `ssg_start` | be | A képernyőképek automatikus másolása – A program indulása után is nézzen körül (3.3.8) |
| `ssg_past` | be | A képernyőképek automatikus másolása – A régebbi képek másolása is (3.3.8) |
| `ssg_readable` | be | A képernyőképek automatikus másolása – A fájlok neve a játék és a dátum legyen (3.3.8) |
| `ssg_hidden` | ki | A képernyőképek automatikus másolása – A rejtett játékok képeinek másolása is (3.3.8) |
| `ssg_accounts` | ki | A képernyőképek automatikus másolása – Az ezen a PC-n lévő összes Steam-fiók képei (3.3.8) |
| `ssg_free_mb` | 1000 | A képernyőképek automatikus másolása – Legalább ennyi MB maradjon szabad a meghajtón (0 = ne nézze) [0–1000000] (3.3.8) |
| `ssg_tell` | `trouble` | A képernyőképek automatikus másolása – Üzenetek a lemásolt képernyőképekről: `trouble` = Csak ha valami nem sikerült / `all` = Mindig, ha valami lemásolódott / `none` = Soha (3.3.8) |
| `ssg_desktop` | be | A képernyőképek automatikus másolása – Üzenet ezen a PC-n (3.3.8) |
| `ssg_phone` | be | A képernyőképek automatikus másolása – Üzenet a telefonra (3.3.8) |
| `room_on` | ki | Helyfelszabadítás a teli meghajtókon – A meghajtók figyelése, és szóljon, ha egy majdnem tele van (3.4.0) |
| `room_mode` | `gb` | Helyfelszabadítás a teli meghajtókon – Egy meghajtó akkor számít majdnem telinek: `gb` = ha egy bizonyos GB alatt van / `percent` = ha a meghajtó egy bizonyos hányada alatt van (3.4.0) |
| `room_gb` | 50 | Helyfelszabadítás a teli meghajtókon – Szóljon ennyi szabad GB alatt [1–100000] (3.4.0) |
| `room_percent` | 10 | Helyfelszabadítás a teli meghajtókon – Szóljon ennyi szabad százalék alatt [1–90] (3.4.0) |
| `room_goal` | 100 | Helyfelszabadítás a teli meghajtókon – A végén ennyi GB legyen szabad [1–100000]. A program csak annyi játékot jelöl meg, amennyi ehhez kell. Kis meghajtókon legfeljebb 90 százalékot kér. (3.4.0) |
| `room_order` | `mix` | Helyfelszabadítás a teli meghajtókon – Mit javasoljon először: `mix` = A nagyokat, amelyekkel régen játszottál / `old` = Amelyekkel a legrégebben játszottál / `size` = A legnagyobbakat / `hours` = A legkevesebb saját órával rendelkezőket (3.4.0) |
| `room_real` | be | Helyfelszabadítás a teli meghajtókon – Előbb vonja le a pörgetésemet. Csak a program által feljegyzett futások vonhatók le. E nélkül egy tegnap pörgetett játék tegnap játszottnak számít. (3.4.0) |
| `room_rest` | 90 | Helyfelszabadítás a teli meghajtókon – Az utolsó ennyi napban tényleg játszott játékok maradnak (0 = mindegy) [0–3650] (3.4.0) |
| `room_fresh` | 14 | Helyfelszabadítás a teli meghajtókon – A ki nem próbált játékok telepítés vagy frissítés után ennyi napig maradnak [0–365] (3.4.0) |
| `room_hours` | 0 | Helyfelszabadítás a teli meghajtókon – Az ennyi vagy több saját órás játékok maradnak (0 = mindegy) [0–100000] (3.4.0) |
| `room_min_mb` | 1000 | Helyfelszabadítás a teli meghajtókon – Az ennyi MB-nál kisebb játékokat ne javasolja [0–1000000] (3.4.0) |
| `room_leftovers` | be | Helyfelszabadítás a teli meghajtókon – Előbb az számítson, amiről a Steam megfeledkezett. Az árnyaló-gyorsítótár, a műhelyfájlok és a már nem telepített játékok letöltései. A „Maradékok” alatt a lomtárba kerülnek, így kevesebb játéknak kell mennie. (3.4.0) |
| `room_never` | `[]` | Helyfelszabadítás a teli meghajtókon – Ezeket a játékokat soha ne javasolja. AppID-k, vesszővel elválasztva. Az ablak listájában és a telefonos alkalmazásban van hozzá gomb. (3.4.0) |
| `room_skip` | `""` | Helyfelszabadítás a teli meghajtókon – Ezeket a meghajtókat hagyja békén. Például D: vagy /media/games, több esetén pontosvesszővel elválasztva. (3.4.0) |
| `room_every` | 60 | Helyfelszabadítás a teli meghajtókon – Ellenőrzés ennyi percenként [5–1440] (3.4.0) |
| `room_again` | 7 | Helyfelszabadítás a teli meghajtókon – Emlékeztessen újra ennyi nap múlva (0 = csak egyszer) [0–365] (3.4.0) |
| `room_desktop` | be | Helyfelszabadítás a teli meghajtókon – Üzenet ezen a PC-n (3.4.0) |
| `room_phone` | be | Helyfelszabadítás a teli meghajtókon – Üzenet a telefonra (3.4.0) |
| `diary_on` | be | Játéknapló – Napló vezetése (3.4.1) |
| `diary_min` | 3 | Játéknapló – Az ennél rövidebb menetek nem számítanak (perc) [0–120] (3.4.1) |
| `diary_gap` | 10 | Játéknapló – Legfeljebb … perc szünet még ugyanaz a menet [0–240]. Újraindítás vagy összeomlás esetére. Maga a szünet nem számít játéknak. (3.4.1) |
| `diary_break` | 0 | Játéknapló – Figyelmeztessen szünetre … perc után (0 = soha) [0–1440] (3.4.1) |
| `diary_limit` | 0 | Játéknapló – Szóljon, ha egy nap … percet játszottam (0 = soha) [0–1440] (3.4.1) |
| `diary_report` | `none` | Játéknapló – Összefoglaló küldése: `none` = Soha / `week` = Minden héten, hétfőn / `month` = Minden hónapban, elsején (3.4.1) |
| `diary_max` | 24 | Játéknapló – Az ennél hosszabb menetek nem számítanak (óra) [0–168]. Valaki elfelejtette bezárni a játékot. 0 = minden menet számít. (3.4.1) |
| `diary_day` | 0 | Játéknapló – Egy nap ennyi órakor kezdődik: … [0–12]. Az 5-ös értékkel a hajnali négyig tartó játék az előző estéhez tartozik. (3.4.1) |
| `diary_never` | `[]` | Játéknapló – Nem kerül a naplóba. AppID-k vesszővel elválasztva: például egész nap futó steames programok. (3.4.1) |
| `diary_keep` | 0 | Játéknapló – Menetek elfelejtése … nap után [0–36500]. 0 = örökre megmarad. Amit elfelejtett, az nem hozható vissza. (3.4.1) |
| `diary_break_again` | 30 | Játéknapló – … és újra … percenként (0 = csak egyszer) [0–1440] (3.4.1) |
| `diary_hour` | 9 | Játéknapló – Összefoglaló nem korábban, mint … óra [0–23] (3.4.1) |
| `diary_desktop` | be | Játéknapló – Üzenet ezen a PC-n (3.4.1) |
| `diary_phone` | be | Játéknapló – Üzenet a telefonra (3.4.1) |
| `trophy_own` | ki | Trófeaszekrény – Csak a program segítsége nélküli játékok. Kihagy minden játékot, amelyben a teljesítménymód valaha futott, vagy amelyet befejezett, amennyire a program emlékszik. (3.4.3) |
| `trophy_on` | ki | Trófeaszekrény – Az újak önműködő keresése (3.4.3) |
| `trophy_hours` | 24 | Trófeaszekrény – Ellenőrzés ennyi óránként [1–336] (3.4.3) |
| `trophy_tell` | `none` | Trófeaszekrény – Szóljon, ha ritka érkezett: `none` = Soha / `own` = Csak a program segítsége nélküli játékok / `all` = Minden játék (3.4.3) |
| `trophy_rare` | 5 | Trófeaszekrény – Ennyitől ritka egy üzenethez: a játékosok legfeljebb ennyi százaléka [0.1–50] (3.4.3) |
| `trophy_secret` | be | Trófeaszekrény – A rejtett teljesítmények szövegének megjelenítése (3.4.3) |
| `trophy_zero` | be | Trófeaszekrény – A 0,0%-os teljesítmények is számítsanak. A Steam akkor is 0,0%-ot ír, ha egy teljesítmény vadonatúj, vagy hibásak a számai. (3.4.3) |
| `trophy_per_game` | 0 | Trófeaszekrény – Játékonként legfeljebb ennyi a listában [0–50]. 0 = játékonként az 50 legritkább. Az összegek mindig mindet számolják. (3.4.3) |
| `trophy_most` | 0 | Trófeaszekrény – Az ennél több teljesítményt tartalmazó játékok kihagyása [0–10000]. 0 = nincs korlát. Némelyik játék ezrével osztogatja őket a semmiért. (3.4.3) |
| `trophy_skip` | `[]` | Trófeaszekrény – Ezeknek a játékoknak a kihagyása. AppID-k, vesszővel elválasztva. Sem a listában, sem az összegekben nem számítanak. (3.4.3) |
| `trophy_days` | 30 | Trófeaszekrény – A százalékok újraolvasása ennyi nap után [1–365]. Közben csak az új teljesítményekkel bővült játékokról kérdez. Ez egy nagy könyvtárnál megkíméli a Steamet, és téged is sok várakozástól. (3.4.3) |
| `trophy_batch` | 50 | Trófeaszekrény – Játékok kérdésenként a Steamhez [5–100] (3.4.3) |
| `trophy_pause` | 1 | Trófeaszekrény – Szünet két kérdés között, másodpercben [0.5–30] (3.4.3) |
| `trophy_desktop` | be | Trófeaszekrény – Üzenet ezen a PC-n (3.4.3) |
| `trophy_phone` | be | Trófeaszekrény – Üzenet a telefonra (3.4.3) |
| `pile_on` | be | Szégyenkupac – A kupac szemmel tartása. Naponta néhányszor ránéz, és naponta egyszer feljegyzi, milyen magas a kupac, a diagramhoz és az üzenetekhez. Ehhez semmit sem kérdez a Steamtől. (3.4.4) |
| `pile_touch` | 15 | Szégyenkupac – Ennyi percnél kevesebb valódi játék = soha nem nyúltál hozzá [0–600] (3.4.4) |
| `pile_rest` | 60 | Szégyenkupac – Félbehagyott ennyi nap játék nélkül [1–3650] (3.4.4) |
| `pile_time` | `main` | Szégyenkupac – Melyik végigjátszási idő számít: `main` = Történet (ajánlott) / `extra` = Történet extrákkal / `full` = Minden (100%). Ha hiányzik, a hozzá legközelebbi másikat használja. A saját időid mindig elsőbbséget élveznek. (3.4.4) |
| `pile_done` | 100 | Szégyenkupac – Befejezett a végigjátszási idő ennyi százalékától [10–500]. A Steam nem árulja el, láttad-e a stáblistát, ezért az óráknak kell elégnek lenniük. Ha egy játéknál téved, állítsd be kézzel a listában. (3.4.4) |
| `pile_full` | be | Szégyenkupac – Minden teljesítmény = mesterien teljesített. Csak ha te magad oldottad fel őket. Nem számítanak azok a játékok, amelyekben ez a program oldott fel teljesítményeket, és azok sem, amelyekkel soha nem játszottál. (3.4.4) |
| `pile_guess` | 0 | Szégyenkupac – Ismert idő nélküli játékok: ennyi órát feltételez (0 = nyitva marad) [0–1000]. A hátralévő időhöz és a „befejezetthez” kell. Az ilyen időket ~ jelöli. (3.4.4) |
| `pile_igdb` | be | Szégyenkupac – A hiányzó idők lekérdezése az IGDB-től. Csak a saját ingyenes IGDB-kulcsoddal, ugyanazzal, mint a könyvtár végigjátszási időinél. Nélküle csak a tárolt és a saját idők számítanak. (3.4.4) |
| `pile_going` | be | Szégyenkupac – A most játszott játékok is a kupacon vannak (3.4.4) |
| `pile_free` | ki | Szégyenkupac – Az ingyenes játékok is számítsanak (3.4.4) |
| `pile_family` | ki | Szégyenkupac – A Steam-családtól kölcsönzött játékok is számítsanak (3.4.4) |
| `pile_never` | `[]` | Szégyenkupac – Nem a kupacra való. AppID-k, vesszővel elválasztva: például teljesítménytesztek és eszközök. (3.4.4) |
| `pile_order` | `near` | Szégyenkupac – Mit fejezz be legközelebb: `near` = A legelőrébb járó elöl / `short` = A legkevesebb hátralévő idő elöl / `old` = A legrégebben váró elöl / `long` = A legtöbb hátralévő idő elöl (3.4.4) |
| `pile_next_max` | 0 | Szégyenkupac – Csak legfeljebb ennyi hátralévő órás játékokat javasoljon (0 = bármit) [0–10000] (3.4.4) |
| `pile_pace` | 0 | Szégyenkupac – Hetente ennyi órát játszom (0 = számolja ki) [0–168]. A játéknaplódból számolja, vagy amíg az még fiatal, a Steam utolsó két hetéből. A pörgetés nem játék. (3.4.4) |
| `pile_pace_days` | 30 | Szégyenkupac – Kiszámítás az utolsó ennyi napból [7–365] (3.4.4) |
| `pile_cheer` | ki | Szégyenkupac – Szóljon, ha befejeztem egy játékot (3.4.4) |
| `pile_report` | `none` | Szégyenkupac – Összefoglaló küldése: `none` = Soha / `week` = Minden héten, hétfőn / `month` = Minden hónapban, elsején (3.4.4) |
| `pile_hour` | 9 | Szégyenkupac – Összefoglaló nem korábban, mint … óra [0–23] (3.4.4) |
| `pile_desktop` | be | Szégyenkupac – Üzenet ezen a PC-n (3.4.4) |
| `pile_phone` | be | Szégyenkupac – Üzenet a telefonra (3.4.4) |
| `gone_on` | be | Már nem kapható – Az áruház figyelése magától. Csak így derül ki, melyik napon tűnik el egy játék. Minden 200 játékhoz egy kérdés megy a Steamnek, kulcs és bejelentkezés nélkül. (3.4.7) |
| `gone_tell` | `none` | Már nem kapható – Üzenet küldése: `none` = Soha / `gone` = Ha egy játék eltűnik / `both` = Ha egy eltűnik vagy visszatér (3.4.7) |
| `gone_order` | `newest` | Már nem kapható – A lista sorrendje: `newest` = Az utoljára eltűnt elöl / `name` = Név szerint / `hours` = A legtöbbet játszottak elöl (3.4.7) |
| `gone_wishes` | ki | Már nem kapható – A kívánságlistám figyelése is. Ami onnan tűnik el, azt a Steamen már egyáltalán nem veheted meg. Az ilyen játékokat szív jelöli a listában. (3.4.7) |
| `gone_elsewhere` | be | Már nem kapható – Ellenőrizze, hogy más országban még árulják-e. Az USA áruházában kérdez rá a hiányzó játékokra (az USA-ban a britben). Amit ott árulnak, az „nem a te országodban” jelölést kap. A te országod az, amelyik a kívánságlistánál be van állítva. (3.4.7) |
| `gone_apps` / `gone_tools` | ki / ki | Már nem kapható – Programok is / Eszközök is (4.0.6) |
| `gone_demos` | ki | Már nem kapható – Demók és tesztverziók is. Ezeket önmagukban soha nem árulták. Ha eltűnt az áruházi oldal, csak a név árulja el, mi volt, például „Playtest” vagy „Demo”. (4.0.6) |
| `gone_family` | ki | Már nem kapható – A Steam-családtól kölcsönzött játékok is számítsanak (3.4.7) |
| `gone_sure` | 12 | Már nem kapható – Nézze meg másodszor is ennyi óra múlva, mielőtt számítana [0–72]. A Steam áruházának is van néha rossz napja. 0 = az első ránézés számít. (3.4.7) |
| `gone_hours` | 24 | Már nem kapható – Ellenőrzés ennyi óránként [6–336] (3.4.7) |
| `gone_batch` | 200 | Már nem kapható – Játékok kérdésenként a Steamhez [20–200] (3.4.7) |
| `gone_pause` | 2 | Már nem kapható – Szünet két kérdés között, másodpercben [0.5–30] (3.4.7) |
| `gone_skip` | `[]` | Már nem kapható – Ezeknek a játékoknak a kihagyása. AppID-k, vesszővel elválasztva. Sem a listában, sem az összegekben nem számítanak. (3.4.7) |
| `gone_desktop` | be | Már nem kapható – Üzenet ezen a PC-n (3.4.7) |
| `gone_phone` | be | Már nem kapható – Üzenet a telefonra (3.4.7) |
| `addon_on` | be | A játékaid DLC-i – Az árak önálló frissen tartása. Egy lekérdezés a Steam felé minden 200 játék és minden 200 DLC után, kulcs és bejelentkezés nélkül. (3.4.9) |
| `addon_tell` | `none` | A játékaid DLC-i – Üzenet küldése: `none` = Soha / `sale` = Amikor egy hiányzó DLC le van árazva / `new` = Amikor új DLC jelenik meg / `both` = Mindkettő (3.4.9) |
| `addon_cut` | 50 | A játékaid DLC-i – Ettől a kedvezménytől, % [1–100] (3.4.9) |
| `addon_max` | 0 | A játékaid DLC-i – Csak eddig az árig (0 = bármennyi) [0–1000]. Az áruházad pénznemében. Csak az üzenetekre vonatkozik, a lista mindig mindent mutat. (3.4.9) |
| `addon_order` | `cut` | A játékaid DLC-i – A lista sorrendje: `cut` = A legnagyobb kedvezmény elöl / `price` = A legolcsóbb elöl / `name` = Név szerint / `game` = Játék szerint / `newest` = A legújabb megjelenés elöl (3.4.9) |
| `addon_games_order` | `near` | A játékaid DLC-i – A játékok sorrendje: `near` = Ahol a legkevesebb hiányzik, elöl / `cost` = A legolcsóbban kiegészíthetők elöl / `name` = Név szerint / `hours` = A legtöbbet játszottak elöl (3.4.9) |
| `addon_music` | be | A játékaid DLC-i – A filmzenék is számítsanak (3.4.9) |
| `addon_soon` | ki | A játékaid DLC-i – A bejelentett DLC-k megjelenítése is (3.4.9) |
| `addon_off` | ki | A játékaid DLC-i – A meg nem vásárolható DLC-k megjelenítése. Soha nem számítanak hiányzónak, mert így senki sem tudna teljessé tenni egy játékot. (3.4.9) |
| `addon_family` | ki | A játékaid DLC-i – A Steam-családtól kölcsönzött játékok is számítsanak (3.4.9) |
| `addon_played` | 0 | A játékaid DLC-i – Csak játékok legalább ennyi órával [0–10000] (3.4.9) |
| `addon_hours` | 24 | A játékaid DLC-i – Ellenőrzés ennyi óránként [6–336] (3.4.9) |
| `addon_days` | 7 | A játékaid DLC-i – Új DLC-k keresése ennyi naponta [1–90] (3.4.9) |
| `addon_batch` | 200 | A játékaid DLC-i – Játékok kérdésenként a Steamhez [20–200] (3.4.9) |
| `addon_pause` | 2 | A játékaid DLC-i – Szünet két kérdés között, másodpercben [0.5–30] (3.4.9) |
| `addon_skip` | `[]` | A játékaid DLC-i – Ezeknek a játékoknak a kihagyása. Játékok vagy egyes DLC-k AppID-i, vesszővel elválasztva. Sem a listában, sem az összegekben nem számítanak. (3.4.9) |
| `addon_desktop` | be | A játékaid DLC-i – Üzenet ezen a PC-n (3.4.9) |
| `addon_phone` | be | A játékaid DLC-i – Üzenet a telefonra (3.4.9) |
| `lo_on` | be | Indítási opciók – Ellenőrizzen magától. Azt az egy fájlt olvassa ezen a PC-n. A Steamtől semmit sem kérdez. (3.5.0) |
| `lo_auto` | be | Indítási opciók – A módosítások kiírása, amint a Steam bezárult. Ki: addig várnak, amíg meg nem nyomod a „Kiírás most” gombot. A Steamet emiatt soha nem zárja be. (3.5.0) |
| `lo_notice` | be | Indítási opciók – Jegyezze fel, ami ezen a programon kívül változik. E nélkül semmi sem hozható vissza, amit a Steam elfelejtett. (3.5.0) |
| `lo_order` | `name` | Indítási opciók – A lista sorrendje: `name` = Név szerint / `hours` = A legtöbbet játszottak elöl / `changed` = Az utoljára módosított elöl (3.5.0) |
| `lo_minutes` | 60 | Indítási opciók – Ellenőrzés ennyi percenként [5–1440] (3.5.0) |
| `lo_wait` | 10 | Indítási opciók – Várjon ennyi másodpercet, miután a Steam bezárult [0–120] (3.5.0) |
| `lo_hints` | be | Indítási opciók – Jelezze, ami elírásnak tűnik. Nyitva maradt idézőjel, dupla szó, hiányzó %command%. Csak tippek: hogy egy játék mit ért meg, azt csak ő tudja. (3.5.0) |
| `lo_tools` | ki | Indítási opciók – Az is, ami nincs a könyvtáradban. A visszatérített játékok és eszközök gyakran hátrahagyják az indítási opcióikat. A Steam itt csak a számukat nevezi meg. (3.5.0) |
| `lo_keep` | 365 | Indítási opciók – A módosítások megőrzése ennyi napig (0 = örökké) [0–3650] (3.5.0) |
| `lo_backups` | 10 | Indítási opciók – Másolatok a Steam fájljáról [1–50]. Minden írás előtt készül egy. Ha több van, a legrégebbi törlődik. (3.5.0) |
| `lo_desktop` | be | Indítási opciók – Üzenet ezen a PC-n (3.5.0) |
| `lo_templates` | `["-novid -nojoy", "-windowed -noborder", "gamemoderun %command%"]` | Indítási opciók – Mentés sablonként (3.5.0) |
| `players_on` | be | Játékosszámok – Ellenőrizzen magától. A Steam kérdésenként egy játékra válaszol. Egy nagy könyvtárat ezért a nap folyamán, kis adagokban kérdez le, kulcs és bejelentkezés nélkül. (3.5.2) |
| `players_hours` | 24 | Játékosszámok – Ellenőrzés ennyi óránként [3–336] (3.5.2) |
| `players_tell` | `none` | Játékosszámok – Üzenet küldése: `none` = Soha / `wake` = Ha egy játék felébred / `fall` = Ha egy játék elalszik / `both` = Mindkettő (3.5.2) |
| `players_order` | `most` | Játékosszámok – A lista sorrendje: `most` = A legtöbb játékos elöl / `least` = A legkevesebb játékos elöl / `change` = A legnagyobb különbség elöl / `name` = Név szerint / `hours` = A legtöbbet játszottak elöl (3.5.2) |
| `players_tiny` | 20 | Játékosszámok – Alig valaki: ennyi játékosnál kevesebb [2–1000] (3.5.2) |
| `players_big` | 10000 | Játékosszámok – Telt ház: … játékostól [100–1000000] (3.5.2) |
| `players_rise` | 200 | Játékosszámok – Felébred: legalább ennyi %-kal több a szokásosnál [20–5000] (3.5.2) |
| `players_fall` | 70 | Játékosszámok – Elalszik: legalább ennyi %-kal kevesebb a szokásosnál [20–95] (3.5.2) |
| `players_least` | 50 | Játékosszámok – … és legalább ennyi játékossal [1–100000]. Egy játékosról négyre különben 300%-os roham lenne. (3.5.2) |
| `players_days` | 14 | Játékosszámok – A szokásos az utolsó ennyi nap közepe [3–60]. A programnak három saját nap kell, mielőtt meg tudja mondani, mi a szokásos egy játéknál. (3.5.2) |
| `players_sure` | 3 | Játékosszámok – Csak akkor számít, ha ennyi óra múlva is így van [0–72]. Hajnali négykor minden játék csendes. 0 = az első ránézés számít. (3.5.2) |
| `players_played` | ki | Játékosszámok – Csak azok a játékok, amelyekkel már játszottam (3.5.2) |
| `players_apps` / `players_tools` / `players_demos` | ki / ki / ki | Játékosszámok – Programok is / Eszközök is / Demók is (4.0.6) |
| `players_family` | be | Játékosszámok – A Steam-családtól kölcsönzött játékok is számítsanak (3.5.2) |
| `players_skip` | `[]` | Játékosszámok – Ezeknek a játékoknak a kihagyása. AppID-k, vesszővel elválasztva. Sem a listában, sem az összegekben nem számítanak. (3.5.2) |
| `players_batch` | 200 | Játékosszámok – Játékok ránézésenként [20–2000]. Egy önálló lekérdezés ennyi játékra kérdez rá, a következők 15 perccel később jönnek. A gomb mindegyikre rákérdez. (3.5.2) |
| `players_pause` | 1.5 | Játékosszámok – Szünet két kérdés között, másodpercben [0.5–30] (3.5.2) |
| `players_keep` | 60 | Játékosszámok – Az egyes napok számainak megőrzése ennyi napig [7–365] (3.5.2) |
| `players_desktop` | be | Játékosszámok – Üzenet ezen a PC-n (3.5.2) |
| `players_phone` | be | Játékosszámok – Üzenet a telefonra (3.5.2) |
| `cl_on` | be | Játékállások a Steam-felhőben – A lista naprakészen tartása. Kell hozzá az ingyenes csomagok webes bejelentkezése, és minden alkalommal egy lekérdezés a Steam felé. (3.5.3) |
| `cl_days` | 3 | Játékállások a Steam-felhőben – Ránéz ennyi naponta [1–90] (3.5.3) |
| `cl_copy` | ki | Játékállások a Steam-felhőben – Új és módosult fájlok önálló másolása. Az első alkalommal ez eltarthat egy ideig: minden játék egy lekérdezés, minden fájl egy letöltés. (3.5.3) |
| `cl_dir` | `""` | Játékállások a Steam-felhőben – A másolatok mappája. Üres = „Steam-Cloud” a dokumentumaid között. Minden játék saját mappát kap. (3.5.3) |
| `cl_scope` | `all` | Játékállások a Steam-felhőben – Mely játékok: `all` = Mind, aminek fájlja van a felhőben / `only` = Csak a listában lévők / `except` = Mind, kivéve a listában lévőket / `absent` = Csak az erre a PC-re nem telepített játékok (3.5.3) |
| `cl_games` | `[]` | Játékállások a Steam-felhőben – Játékok listája (AppID-k). Számok vesszővel, például 620, 440. Az AppID az áruházi oldal címében áll. (3.5.3) |
| `cl_hidden` | ki | Játékállások a Steam-felhőben – A rejtett játékok fájljainak másolása is. A nevük ekkor mindenki számára láthatóan ott állna egy mappán. (3.5.3) |
| `cl_keep` | 3 | Játékállások a Steam-felhőben – Megtartott régebbi verziók fájlonként [0–50]. A játék „_old” mappájában vannak. 0 = az új verzió felülírja a régit. (3.5.3) |
| `cl_recheck` | 14 | Játékállások a Steam-felhőben – Minden játék újbóli átnézése … nap után [1–365]. A Steam listája csak a számot és a kerekített méretet mutatja. Így az a fájl is előkerül, amely úgy változott, hogy közben nem nőtt. (3.5.3) |
| `cl_file_mb` | 500 | Játékállások a Steam-felhőben – Az ennél nagyobb fájlok kihagyása: … MB [1–10000] (3.5.3) |
| `cl_free_mb` | 1000 | Játékállások a Steam-felhőben – Legalább ennyi MB maradjon szabad a meghajtón (0 = ne nézze) [0–1000000] (3.5.3) |
| `cl_pause` | 1 | Játékállások a Steam-felhőben – Szünet két kérdés között, másodpercben [0.5–30] (3.5.3) |
| `cl_order` | `size` | Játékállások a Steam-felhőben – A lista sorrendje: `size` = A legnagyobb elöl / `name` = Név szerint / `files` = A legtöbb fájl elöl / `copied` = Az utoljára másoltak elöl (3.5.3) |
| `cl_tell` | `trouble` | Játékállások a Steam-felhőben – Üzenetek az átmásolt fájlokról: `trouble` = Csak ha valami nem sikerült / `all` = Mindig, ha valami lemásolódott / `none` = Soha (3.5.3) |
| `cl_desktop` | be | Játékállások a Steam-felhőben – Üzenet ezen a PC-n (3.5.3) |
| `cl_phone` | be | Játékállások a Steam-felhőben – Üzenet a telefonra (3.5.3) |
| `jot_tell` | `none` | Játékjegyzetek – Emlékeztető: `none` = Soha / `start` = Amikor egy játék elindul / `stop` = Amikor egy játék véget ér / `both` = Mindkettő. Egy játék kezdetekor megjelenik a jegyzete, a végén pedig kérdést kapsz, hol hagytad abba. Azok a játékok, amelyeket ez a program pörget, nem számítanak. (3.5.5) |
| `jot_scale` | `stars` | Játékjegyzetek – Értékelések formája: `stars` = Öt csillag, felekkel / `ten` = 1–10 / `hundred` = 1–100 (3.5.5) |
| `jot_order` | `changed` | Játékjegyzetek – A lista sorrendje: `changed` = Az utoljára módosított elöl / `name` = Név szerint / `rating` = A legjobb értékelés elöl / `hours` = A legtöbbet játszottak elöl (3.5.5) |
| `jot_pinned` | ki | Játékjegyzetek – Csak a rögzített játékokra emlékeztessen (3.5.5) |
| `jot_known` | ki | Játékjegyzetek – A végén csak akkor kérdezzen, ha a játéknak már van jegyzete (3.5.5) |
| `jot_after` | 10 | Játékjegyzetek – Csak ennyi perc játék után kérdezzen [0–600] (3.5.5) |
| `jot_again` | 60 | Játékjegyzetek – Ugyanaz a jegyzet legkorábban ennyi perc múlva jelenjen meg újra [0–1440] (3.5.5) |
| `jot_show` | 300 | Játékjegyzetek – A jegyzet karakterei egy üzenetben [20–1000] (3.5.5) |
| `jot_never` | `[]` | Játékjegyzetek – Ezekre a játékokra soha ne emlékeztessen (AppID-k, vesszővel elválasztva) (3.5.5) |
| `jot_desktop` | be | Játékjegyzetek – Üzenet ezen a PC-n (3.5.5) |
| `jot_phone` | ki | Játékjegyzetek – Üzenet a telefonra. Az üzenet megnevezi a játékot, és közli, hogy van jegyzet. Amit írtál, az nincs benne. (3.5.5) |
| `shops_on` | ki | Más áruházak játékai – A listák önműködő beolvasása. Csak az üzenetekhez kell. Nélküle a fájlok beolvasása az oldal megnyitásakor történik. (3.5.6) |
| `shops_hours` | 24 | Más áruházak játékai – Ellenőrzés ennyi óránként [1–336] (3.5.6) |
| `shops_tell` | `none` | Más áruházak játékai – Üzenet küldése: `none` = Soha / `double` = Ha egy játékom kétszer is megvan / `wish` = Ha egy kívánságom máshol már megvan / `both` = Mindkettő (3.5.6) |
| `shops_order` | `name` | Más áruházak játékai – A lista sorrendje: `name` = Név szerint / `shop` = Áruház szerint / `hours` = A legtöbbet játszottak elöl (3.5.6) |
| `shops_epic` | be | Más áruházak játékai – Epic Games Launcher. Ismeri a telepített játékaidat, és általában az Epic-könyvtárad többi részét is. (3.5.6) |
| `shops_galaxy` | be | Más áruházak játékai – GOG Galaxy (3.5.6) |
| `shops_linked` | be | Más áruházak játékai – Ami a GOG Galaxyhoz van kapcsolva, az is. Ha a Galaxyban összekapcsoltad az Epicet, az Xboxot, a Ubisoftot vagy mást, azok játékai is felsorolódnak. A Steam kimarad. (3.5.6) |
| `shops_heroic` | be | Más áruházak játékai – Heroic Games Launcher. Ismeri az Epicet, a GOG-ot és az Amazont, Linuxon és Macen is. (3.5.6) |
| `shops_amazon` | be | Más áruházak játékai – Amazon Games (3.5.6) |
| `shops_loose` | be | Más áruházak játékai – Az összevetéskor a kiadás ne számítson. Az „Ultimate Edition” vagy a „GOTY” a név után nem számít. Az ilyen egyezések előtt „valószínűleg” áll. A remaster változatok külön játékok maradnak. (3.5.6) |
| `shops_family` | ki | Más áruházak játékai – A Steam-családtól kölcsönzött játékok is számítsanak (3.5.6) |
| `shops_wishes` | be | Más áruházak játékai – Összevetés a Steam-kívánságlistámmal. A kívánságlistát úgy használja, ahogy a program utoljára beolvasta, ezért a Steamtől ehhez semmit sem kérdez. (3.5.6) |
| `shops_apart` | `[]` | Más áruházak játékai – Ezeket a játékokat soha ne hasonlítsa össze. Nevek, vesszővel elválasztva, olyan játékokhoz, amelyeknek csak véletlenül azonos a neve. A listában a jobb kattintás ugyanezt teszi. (3.5.6) |
| `shops_desktop` | be | Más áruházak játékai – Üzenet ezen a PC-n (3.5.6) |
| `shops_phone` | be | Más áruházak játékai – Üzenet a telefonra (3.5.6) |
| `comp_on` | be | Programok a játékaidhoz – A programok maguktól induljanak és záródjanak be. Kikapcsolva: többé semmi sem indul. Ami most nyitva van, az a játék után még bezáródik. (3.5.8) |
| `comp_linger` | 15 | Programok a játékaidhoz – Várakozás a játék után (másodperc) [0–600]. Az a játék, amely ezen az időn belül összeomlik vagy újraindul, nem zárja be a programokat. (3.5.8) |
| `comp_grace` | 10 | Programok a játékaidhoz – Idő a bezárásra (másodperc) [1–120]. Utána úgy számít, hogy nem záródott be. Erővel csak ott, ahol a programnál ezt választottad. (3.5.8) |
| `comp_keep` | 100 | Programok a játékaidhoz – Bejegyzések az előzményekben (0 = semmi) [0–1000] (3.5.8) |
| `comp_tell` | `trouble` | Programok a játékaidhoz – Üzenet küldése: `none` = Soha / `trouble` = Csak ha valami nem sikerül / `all` = Minden indulásnál és minden végénél (3.5.8) |
| `comp_never` | `[]` | Programok a játékaidhoz – Játékok, amelyek soha nem indítanak programot (AppID-k, vesszővel elválasztva) (3.5.8) |
| `comp_desktop` | be | Programok a játékaidhoz – Üzenet ezen a PC-n (3.5.8) |
| `comp_phone` | ki | Programok a játékaidhoz – Üzenet a telefonra (3.5.8) |
| `mods_on` | be | Műhely-modok – A modjaim figyelése. 100 modonként egy kérdés a Steamnek, kulcs és bejelentkezés nélkül. (3.5.9) |
| `mods_hours` | 12 | Műhely-modok – Ellenőrzés ennyi óránként [1–336] (3.5.9) |
| `mods_fresh` | 14 | Műhely-modok – Ennyi napig számít frissen módosítottnak [1–365] (3.5.9) |
| `mods_sure` | 6 | Műhely-modok – Eltűnt modról csak ennyi óra múlva szóljon [0–72]. Addigra egy második ellenőrzésnek is ugyanezt kell mondania. Néhány készítő csak egy időre rejti el a modját, amíg dolgozik rajta. (3.5.9) |
| `mods_skip` | `[]` | Műhely-modok – Ezeknek a játékoknak a modjait hagyja ki. Számok vesszővel, például 620, 440. Az AppID az áruházi oldal címében áll. (3.5.9) |
| `mods_copy` | ki | Műhely-modok – Az új és megváltozott modok másolása magától. Ugyanannyi hely kell hozzá, mint maguknak a modoknak. A lista mutatja, mennyi az. (3.5.9) |
| `mods_dir` | `` | Műhely-modok – A másolatok mappája. Üres = „Steam-Workshop” a dokumentumaid között. Benne minden játéknak egy mappa, abban pedig minden modnak. (3.5.9) |
| `mods_scope` | `all` | Műhely-modok – Mely játékok modjait másolja: `all` = Minden játék, amelyhez mod tartozik / `only` = Csak a listában lévők / `except` = Mind, kivéve a listában lévőket (3.5.9) |
| `mods_games` | `[]` | Műhely-modok – Játékok listája (AppID-k). Számok vesszővel, például 620, 440. Az AppID az áruházi oldal címében áll. (3.5.9) |
| `mods_gone_only` | ki | Műhely-modok – Csak az eltűnt modok másolása. Sok helyet megtakarít, de a Steam gyorsabb lehet, és törölheti a fájlokat, mielőtt a program észreveszi. (3.5.9) |
| `mods_hidden` | ki | Műhely-modok – A rejtett játékok modjainak másolása is. A nevük ekkor mindenki számára láthatóan ott állna egy mappán. (3.5.9) |
| `mods_keep` | 1 | Műhely-modok – Modonként megőrzött régebbi verziók [0–20]. A játék „_old” mappájában vannak: ez a visszaút, ha egy frissítés tönkreteszi a játékállásodat. 0 = az új verzió lecseréli a régit. (3.5.9) |
| `mods_item_mb` | 5000 | Műhely-modok – Az ennél nagyobb modok kihagyása (MB) [1–200000] (3.5.9) |
| `mods_free_mb` | 5000 | Műhely-modok – Legalább ennyi MB maradjon szabad a meghajtón (0 = ne nézze) [0–1000000] (3.5.9) |
| `mods_order` | `state` | Műhely-modok – A lista sorrendje: `state` = Elöl, ami figyelmet igényel / `changed` = Az utoljára módosított elöl / `name` = Név szerint / `game` = Játék szerint / `size` = A legnagyobb elöl (3.5.9) |
| `mods_tell` | `none` | Műhely-modok – Üzenetek a modokról: `none` = Soha / `gone` = Csak ha egy eltűnt / `update` = Csak a frissítésekről / `both` = Mindkettőről (3.5.9) |
| `mods_desktop` | be | Műhely-modok – Üzenet ezen a PC-n (3.5.9) |
| `mods_phone` | be | Műhely-modok – Üzenet a telefonra (3.5.9) |
| `dl_on` | be | Steam-letöltések – A Steam letöltéseinek figyelése. Azt olvassa, amit a Steam úgyis kiír ezen a PC-n, és listát vezet arról, mi készült el. Ehhez semmit sem kérdez a Steamtől az interneten. (3.4.6) |
| `dl_yield` | ki | Steam-letöltések – A pörgetés helyet ad a letöltéseknek. Csak akkor, ha a Steam azért tart vissza egy letöltést, mert valami pörög. A játékidő, a teljesítmények és a játékkártyák szünetelnek, amíg minden le nem töltődik, aztán maguktól folytatódnak. Ha a Steamben engedélyezed a játék közbeni letöltést, erre nincs szükség. (3.4.6) |
| `dl_power` | `wait` | Steam-letöltések – Letöltések és a PC alvása: `off` = Semmi közük egymáshoz / `wait` = A PC ébren marad, amíg minden le nem töltődik (ajánlott) / `alone` = … és a letöltések önmagukban is kikapcsolhatják utána. Hogy a végén mi történik, azt a „PC alvása” alatt döntöd el; amíg ott semmi sincs kiválasztva, a PC csak ébren marad. Az általad szüneteltetett vagy a Steam által későbbre tervezett letöltések nem számítanak. (3.4.6) |
| `dl_tell` | `none` | Steam-letöltések – Szóljon, ha valami elkészült: `none` = Soha / `each` = Minden játéknál / `all` = Egyszer, amikor minden megvan (3.4.6) |
| `dl_held` | ki | Steam-letöltések – Szóljon, ha a Steam visszatart egy letöltést (3.4.6) |
| `dl_unit` | `bytes` | Steam-letöltések – Sebesség megjelenítése ebben: `bytes` = MB/s / `bits` = Mbit/s (3.4.6) |
| `dl_held_after` | 10 | Steam-letöltések – Lépjen, ha … perce vissza van tartva [1–1440] (3.4.6) |
| `dl_yield_max` | 120 | Steam-letöltések – Legfeljebb … percig adjon helyet [5–1440]. Utána a pörgetés folytatódik, és csak egy másik letöltésnek ad újra helyet. Ha hiába adott helyet, mert semmi sem töltődik, 15 perc után folytatja. (3.4.6) |
| `dl_yield_from` | 0 | Steam-letöltések – Helyet csak … órától adjon [0–23] (3.4.6) |
| `dl_yield_to` | 0 | Steam-letöltések – … eddig: … óra [0–23]. Kétszer ugyanaz az óra egész napot jelent. (3.4.6) |
| `dl_every` | 15 | Steam-letöltések – Amíg van valami nyitva: ránézés … másodpercenként [5–600] (3.4.6) |
| `dl_calm` | 60 | Steam-letöltések – Egyébként: ránézés … másodpercenként [10–3600] (3.4.6) |
| `dl_min_mb` | 0 | Steam-letöltések – Csak … MB-tól szóljon [0–1000000] (3.4.6) |
| `dl_tools` | ki | Steam-letöltések – A Steam saját eszközei is számítsanak (Proton, újraterjeszthető csomagok) (3.4.6) |
| `dl_never` | `[]` | Steam-letöltések – Ezeknek a játékoknak a figyelmen kívül hagyása. AppID-k vesszővel elválasztva. Nem jelennek meg, nem érkezik róluk üzenet, és a pörgetés nem ad nekik helyet. (3.4.6) |
| `dl_keep` | 365 | Steam-letöltések – A lista megőrzése … napig (0 = örökre) [0–3650] (3.4.6) |
| `dl_desktop` | be | Steam-letöltések – Üzenet ezen a PC-n (3.4.6) |
| `dl_phone` | be | Steam-letöltések – Üzenet a telefonra (3.4.6) |
| `savegame_ludusavi`, `savegame_ludusavi_scope`, `_save` / `_config` / `_untagged` / `_other_os` / `_proton` / `_registry` / `_cloud`, `_max_files` / `_max_mb`, `_extra_roots`, `_url` | true, library, true/true/true/false/true/true/true, 20000/4096, [], "" | játékállások (Ludusavi, 1.3.9) |
| `savegame_nonsteam` | true | A mentéseiket is keresse (ajánlott) (2.5.5) |
| `savegame_nonsteam_shortcuts` | true | Játékok, amelyeket te adtál hozzá a Steamhez (2.5.5) |
| `savegame_nonsteam_hidden` | true | A Steamben elrejtettek is (2.5.5) |
| `savegame_nonsteam_unknown` | true | Akkor is szerepeljenek, ha nem ismert a mentési helyük (2.5.5) |
| `savegame_nonsteam_match` | mappa | Keresés az adatbázisban (2.5.5) |
| `savegame_nonsteam_steam_places` | false | A csak a Steam-változathoz való helyeket is nézze meg (2.5.5) |
| `savegame_nonsteam_folders` | [] | Más játékokat tartalmazó mappák (;-vel elválasztva) (2.5.5) |
| `savegame_own_games` | [] | Saját játékok (2.5.5) |
| `savegame_registry_machine` | true | A PC minden felhasználójára érvényes kulcsok is (a visszaállításukhoz rendszergazdai jog kell) (2.5.5) |
| `savegame_registry_mode` | merge | Visszaállításkor (2.5.5) |
| `savegame_registry_max_kb` | 10240 | Biztonsági fék – legfeljebb ennyi KB játékonként (2.5.5) |
| `save_editor_backup` / `_backup_keep` / `_full_backup`, `_confirm`, `_keep_types`, `_check_changed`, `_decompress`, `_hex_fallback`, `_max_mb`, `_sqlite_rows`, `_case` / `_regex` / `_keys` / `_values` / `_whole`, `_hex_width`, `_endian`, `_json_indent`, `_encoding`, `_registry`, `_list_all`, `_format_map` | true / 20 / false, true, true, true, true, true, 64, 5000, false/false/true/true/false, 16, little, auto, auto, true, false, "" | Mentésszerkesztő (1.4.1) |
| `savetab_show`, `_autoscan`, `_extra`, `_backups`, `_sort`, `_double` | all, true, true, true, name, edit | 💾 Játékállások (1.4.7) |
| `cheats_prefer`, `_only_library`, `_confirm`, `_verify`, `_clamp`, `_check_running`, `_group_digits`, `_mod_updates`, `_own_file` | true, false, true, true, true, true, true, true, "" | Játékállások érthető szavakkal, csalásmenü és modok (1.5.7) |
| `collections_rules` / `collections_prefix` | `tag`, `playtime` / `SIA · ` | rend a gyűjteményekben |
| `collections_auto_rules` | [] | saját automatikus szabályok a gyűjteményekhez (1.5.3) |
| `collections_min_size` | 2 | a beépített szabályok legkisebb gyűjteménye (1.5.3) |
| `store_search_facts_limit` | 200 | ennyi játékról kérdez kattintásonként a „Végigjátszási idők és ProtonDB betöltése” az áruházi keresésben (1.9.0) |
| `proton_cache_days` | 30 | ennyi nap után kérdezi újra a ProtonDB-t egy játékról (1.9.0) |
| `proton_pause_ms` | 300 | szünet két ProtonDB-kérdés között ezredmásodpercben (1.9.0) |
| `bundles_auto` | be | Automatikus frissítés, ha a lista túl régi (2.1.1) |
| `bundles_cache_hours` | 24 | Túl régi ennyi óra után (2.1.1) |
| `bundles_full_days` | 14 | Az összes szám újbóli átnézése ennyi nap után (2.1.1) |
| `bundles_pause_ms` | 500 | Szünet a lekérdezések között (ms) (2.1.1) |
| `bundles_limit` | 5000 | Legfeljebb ennyi sor látszik (0 = mind, ajánlott: 5000) (2.1.1) |
| `bundles_double` | áruház | Dupla kattintás (2.1.1) |
| `cart_max_items` | 50 | Legfeljebb kattintásonként (2.1.1) |
| `cart_batch` | 10 | Egyszerre elküldve (2.1.1) |
| `cart_pause_ms` | 1000 | Szünet két adag között (ms) (2.1.1) |
| `cart_confirm` | be | Előbb a lista megjelenítése a mai árakkal (2.1.1) |
| `cart_warn_total` | 50 | Kérdezzen rá még egyszer e fölött (€, 0 = soha) (2.1.1) |
| `cart_unmark` | be | Utána a jelölések törlése (2.1.1) |
| `cart_open` | browser | Utána (2.1.1) |
| `pkgs_on` | ki | A teljes csomagkatalógus gyorsítótárazása (2.1.9) |
| `pkgs_scope` | rejtett | Mennyit (2.1.9) |
| `pkgs_stream` | be | A megváltozott csomagok frissítése a Steam változáslistájából (2.1.9) |
| `pkgs_minutes` | 5 | A változáslista megnézése ennyi időnként (perc) (2.1.9) |
| `pkgs_full_days` | 30 | Minden végignézése újra ennyi idő után (nap) (2.1.9) |
| `pkgs_recent` | 100000 | A legújabb csomagszámok a rövid körben (2.1.9) |
| `pkgs_pause_ms` | 500 | Szünet a lekérdezések között (ms) (2.1.9) |
| `pkgs_single` | ki | Az egyetlen játékot tartalmazó csomagok is jelenjenek meg a csomagkeresőben (2.1.9) |
| `mkt_on` | ki | Az egész Steam Piac megőrzése a gyorsítótárban (2.3.8) |
| `mkt_scope` | mind | Mit töltsön be (2.3.8) |
| `mkt_auto` | be | Automatikus frissítés (2.3.8) |
| `mkt_days` | 7 | Frissítés ennyi időnként (nap) (2.3.8) |
| `mkt_pause` | 5 | Szünet két kérdés között (másodperc) (2.3.8) |
| `mkt_rest_minutes` | 5 | Szünet „túl sok kérés” után (perc, minden alkalommal megduplázódik) (2.3.8) |
| `mkt_only` | "" | Csak ezek a játékok (AppID-k) (2.3.8) |
| `mkt_skip` | "" | Ezeknek a játékoknak a kihagyása (AppID-k) (2.3.8) |
| `mkt_points` | 60 | Tárgyanként megőrzött korábbi árak (2.3.8) |
| `mkt_results` | 1000 | Egy keresés legfeljebb ennyi találatot mutasson (2.3.8) |
| `mkt_convert` | be | Az árak átváltása a saját pénznememre (2.3.8) |
| `mh_on` | ki | Minden tárgy ártörténetének betöltése (2.4.4) |
| `mh_scope` | mind | Mit töltsön be (2.4.4) |
| `mh_own_first` | be | A saját tárgyaim minden más előtt (2.4.4) |
| `mh_order` | ajánlatok | Mi jöjjön először (2.4.4) |
| `mh_days` | 0 | Egy ártörténet újbóli lekérdezése a Steamtől (2.4.4) |
| `mh_keep_days` | 0 | Mennyi ártörténetet őrizzen meg (2.4.4) |
| `mh_min_offers` | 0 | Csak a legalább ennyi ajánlattal rendelkező tárgyak (2.4.4) |
| `mh_min_price` | 0.0 | Csak az ettől az ártól kezdődő tárgyak (USA-dollár) (2.4.4) |
| `mh_only` | "" | Csak ezek a játékok (AppID-k) (2.4.4) |
| `mh_skip` | "" | Ezeknek a játékoknak a kihagyása (AppID-k) (2.4.4) |
| `mh_pause` | 8 | Szünet két kérdés között (másodperc) (2.4.4) |
| `mh_adapt` | be | „Túl sok kérés” után magától lassítson (2.4.4) |
| `mh_rest_minutes` | 5 | Szünet „túl sok kérés” után (perc, minden alkalommal megduplázódik) (2.4.4) |
| `mh_cap_gb` | 10 | A fájl legfeljebb ekkorára nőhet (GB) (2.4.4) |
| `mh_min_free_gb` | 5 | Ennyi mindig maradjon szabad a meghajtón (GB) (2.4.4) |
| `swap_need` | hiányzik | Kártyák cseréje – Te ennyit kapsz (2.6.5) |
| `swap_fair` | hiányzik | Kártyák cseréje – A másik személy kapja (2.6.5) |
| `swap_keep` | 1 | Kártyák cseréje – Ennyit tartasz meg minden kártyából (2.6.5) |
| `swap_max` | 20 | Kártyák cseréje – Legfeljebb ennyi csere ajánlatonként (0 = mind) (2.6.5) |
| `swap_foil` | be | Kártyák cseréje – Fóliás kártyák cseréje is (fóliást csak fóliásra) (2.6.5) |
| `swap_skip_full` | be | Kártyák cseréje – A már legmagasabb szintű kitűzők kihagyása (2.6.5) |
| `swap_keep_theirs` | 1 | Kártyák cseréje – Ennyit tart meg a másik személy minden kártyából (2.6.5) |
| `swap_max_loss` | 0.0 | Kártyák cseréje – A te kártyád legfeljebb ennyivel érhet többet (0 = bármennyivel) (2.6.5) |
| `swap_skip_games` | – | Kártyák cseréje – Ezeknek a játékoknak a kihagyása (AppID-k) (2.6.5) |
| `swap_remember_days` | 3 | Kártyák cseréje – Egy megnyitott ajánlat kártyáinak félretétele ennyi napra (0 = nem) (2.6.5) |
| `swap_most` | 50 | Kártyák cseréje – Legfeljebb ennyi ember keresésenként (0 = mind) (2.6.5) |
| `swap_pause` | 8 | Kártyák cseréje – Szünet két kérdés között (másodperc) (2.6.5) |
| `swap_login` | ki | Kártyák cseréje – Beolvasás a saját bejelentkezéseddel (a csak barátoknak nyitott raktárakat is mutatja) (2.6.5) |
| `swap_fill` | be | Kártyák cseréje – A kártyák megnevezése a csereoldal hivatkozásában (2.6.5) |
| `swap_only` | ki | Kártyák cseréje – Csak azokat sorolja fel, akikkel van megfelelő csere (2.6.5) |
| `swap_hours` | 12 | Kártyák cseréje – A barátok kártyái ennyi óráig számítanak frissnek (2.6.5) |
| `swap_people` | [] | Kártyák cseréje – Személy hozzáadása (2.6.5) |
| `swap_hidden` | [] | Kártyák cseréje – Ezt a személyt soha ne kérdezze (2.6.5) |
| `buy_goal` | `set` | Hiányzó kártyák megvétele – Cél: `set` = minden szett befejezése egyszer / `level` = a választott kitűzőszintig (4.0.1) |
| `buy_level` | 5 | Hiányzó kártyák megvétele – Kártyák gyűjtése eddig a kitűzőszintig [1–5] (3.2.7) |
| `buy_foil` | ki | Hiányzó kártyák megvétele – Fóliás kitűzők is (drága) (3.2.7) |
| `buy_min_have` | 1 | Hiányzó kártyák megvétele – Csak szettek legalább ennyi különböző kártyával (0 = el nem kezdett szettek is) [0–20] (3.2.7) |
| `buy_min_share` | 0 | Hiányzó kártyák megvétele – Csak legalább ennyi százalékban teljes szettek [0–100] (3.2.7) |
| `buy_min_hours` | 0 | Hiányzó kártyák megvétele – Csak játékok legalább ennyi órával [0–100000] (3.2.7) |
| `buy_max_sets` | 10 | Hiányzó kártyák megvétele – Ennyi szett egy menetben (0 = mind) [0–500] (3.2.7) |
| `buy_order` | `fewest` | Hiányzó kártyák megvétele – Mely szettek jöjjenek előbb: `fewest` = legkevesebb hiányzó kártya / `cheap` = legolcsóbb / `played` = a legtöbbet játszott elöl / `name` = név szerint (3.2.7) |
| `buy_max_card` | 0 | Hiányzó kártyák megvétele – Az ennél drágább kártyát tartalmazó szettek kihagyása (0 = nincs korlát) [0–1000] (3.2.7) |
| `buy_max_set` | 0 | Hiányzó kártyák megvétele – Az összesen ennél többe kerülő szettek kihagyása (0 = nincs korlát) [0–10000] (3.2.7) |
| `buy_budget` | 0 | Hiányzó kártyák megvétele – Egy menetben ne lépje túl ezt az összeget (0 = nincs korlát) [0–100000] (3.2.7) |
| `buy_skip_drops` | ki | Hiányzó kártyák megvétele – Azoknak a játékoknak a kihagyása, amelyekből még ingyen esnek kártyák (3.2.7) |
| `buy_skip_games` | – | Hiányzó kártyák megvétele – Ezeknek a játékoknak a kihagyása (AppID-k) (3.2.7) |
| `buy_again_days` | 1 | Hiányzó kártyák megvétele – Egy készletet a Steamen való megnyitás után ennyi napig ne ajánljon újra [0–60] (3.2.7) |
| `buy_per_page` | 15 | Hiányzó kártyák megvétele – Különböző kártyák egy Steam-oldalon [1–100] (3.2.7) |
| `buy_open` | be | Hiányzó kártyák megvétele – Ami túl régi, azt olvassa be az oldal megnyitásakor (3.2.7) |
| `buy_pause` | 3 | Hiányzó kártyák megvétele – Szünet két kérdés között (másodperc) [1–60] (3.2.7) |
| `buy_hours` | 6 | Hiányzó kártyák megvétele – A kártyák és az árak ennyi óráig számítanak frissnek [1–720] (3.2.7) |
| `buy_all` | be | Hiányzó kártyák megvétele – Az összes megfelelő szett árának beolvasása apránként, a háttérben (3.9.8) |
| `buy_all_pause` | 8 | Hiányzó kártyák megvétele – Szünet két kérdés között a háttérben (másodperc) [3–120] (3.9.8) |
| `buy_all_days` | 7 | Hiányzó kártyák megvétele – Az árak újraolvasása a háttérben ennyi nap után [1–90] (3.9.8) |
| `fc_by` | `total` | Összehasonlítás barátokkal – A helyezés alapja: `total` = minden óra / `recent` = az elmúlt két hét (3.1.2) |
| `fc_view` | `friends` | Összehasonlítás barátokkal – Ez látszódjon először: `friends` = Barátok / `together` = Egy barát / `games` = Játékról játékra (3.1.2) |
| `fc_open` | be | Összehasonlítás barátokkal – Ami túl régi, azt olvassa be az oldal megnyitásakor (3.1.2) |
| `fc_free` | be | Összehasonlítás barátokkal – A játszott ingyenes játékok is számítsanak (3.1.2) |
| `fc_private` | be | Összehasonlítás barátokkal – A látható órák nélküli barátok is legyenek a listában (3.1.2) |
| `fc_played` | ki | Összehasonlítás barátokkal – Csak a mindkettőtök által játszott játékok (3.1.2) |
| `fc_min_hours` | 0 | Összehasonlítás barátokkal – Játékok: csak ennyi órától (0 = mind) [0–10000] (3.1.2) |
| `fc_skip_games` | – | Összehasonlítás barátokkal – Ezeknek a játékoknak a kihagyása (AppID-k) (3.1.2) |
| `fc_most` | 0 | Összehasonlítás barátokkal – Egy menetben legfeljebb ennyi barát (0 = mind) [0–2000] (3.1.2) |
| `fc_pause` | 1 | Összehasonlítás barátokkal – Szünet két kérdés között (másodperc) [0–60] (3.1.2) |
| `fc_hours` | 24 | Összehasonlítás barátokkal – A barátok órái ennyi óráig számítanak frissnek [1–720] (3.1.2) |
| `fc_hidden` | [] | Összehasonlítás barátokkal – Ezt a személyt soha ne kérdezze (3.1.2) |
| `ng_kind` | `any` | Játékest – Mit tud: `any` = Minden többjátékos játék / `online` = Online / `coop` = Együtt (kooperatív) / `versus` = Egymás ellen / `couch` = Egy kanapén / `lan` = Helyi hálózaton (3.6.7) |
| `ng_show` | `any` | Játékest – Kinek van meg: `any` = Minden, ami működik / `all` = Mindenkinek megvan / `share` = Egy példány elég / `buy` = Valakinek hiányzik (3.6.7) |
| `ng_sort` | `played` | Játékest – Sorrend: `played` = A legtöbb közös óra / `fresh` = Az alig játszottak elöl / `liked` = A legjobban értékeltek elöl / `name` = Név szerint / `price` = A legolcsóbb elöl (3.6.7) |
| `ng_played` | `any` | Játékest – Eddig játszva: `any` = Új és ismert / `new` = Mindenkinek új / `known` = Mindenki ismeri (3.6.7) |
| `ng_missing` | 1 | Játékest – Vásárlás javaslata, ha legfeljebb ennyi embernek hiányzik a játék (0 = soha) [0–10] (3.6.7) |
| `ng_price` | 0 | Játékest – Vásárlás javaslata személyenként eddig az árig (0 = bármennyi) [0–500] (3.6.7) |
| `ng_reviews` | 0 | Játékest – Értékelések: legalább ennyi százalék pozitív (0 = bármennyi) [0–100] (3.6.7) |
| `ng_share` | be | Játékest – A Remote Play Together-játékok is számítsanak, ahol egy példány elég (3.6.7) |
| `ng_free` | be | Játékest – Azok az ingyenes játékok is, amelyeket valakinek még hozzá kell adnia (3.6.7) |
| `ng_most` | 2000 | Játékest – Az áruháztól legfeljebb ennyi játékról kérdezzen [100–20000] (3.6.7) |
| `ng_open` | be | Játékest – Ami hiányzik, azt olvassa be, amint a csoport változik (3.6.7) |
| `ng_names` | be | Játékest – A másolt szövegben szerepeljen, kinek hiányzik egy játék (3.6.7) |
| `ng_skip` | – | Játékest – Ezeknek a játékoknak a kihagyása (AppID-k) (3.6.7) |
| `ng_hours` | 24 | Játékest – Amit az áruház mondott, ennyi óráig érvényes [1–168] (3.6.7) |
| `fa_by` | `unlocked` | Teljesítmények összehasonlítása – A helyezés alapja: `unlocked` = feloldott teljesítmények / `perfect` = játékok 100%-on / `average` = átlagos készültség (3.2.6) |
| `fa_view` | `friends` | Teljesítmények összehasonlítása – Ez látszódjon először: `friends` = Barátok / `together` = Egy barát / `games` = Játékról játékra (3.2.6) |
| `fa_show` | `all` | Teljesítmények összehasonlítása – Egy barátnál látszódjon: `all` = minden játék / `theirs` = a barátodnak van több / `mine` = neked van több (3.2.6) |
| `fa_open` | be | Teljesítmények összehasonlítása – Ami túl régi, azt olvassa be az oldal megnyitásakor (3.2.6) |
| `fa_secret` | ki | Teljesítmények összehasonlítása – A rejtett teljesítmények szövegének megjelenítése (3.2.6) |
| `fa_started` | ki | Teljesítmények összehasonlítása – Csak a mindkettőtök által elkezdett játékok (3.2.6) |
| `fa_min_total` | 0 | Teljesítmények összehasonlítása – Játékok: csak ennyi teljesítménytől (0 = mind) [0–5000] (3.2.6) |
| `fa_unplayed` | ki | Teljesítmények összehasonlítása – A játékidő nélküli játékokra is kérdezzen rá (több kérdés a Steamhez) (3.2.6) |
| `fa_most` | 0 | Teljesítmények összehasonlítása – Egy menetben legfeljebb ennyi barát (0 = mind) [0–2000] (3.2.6) |
| `fa_pause` | 1 | Teljesítmények összehasonlítása – Szünet két kérdés között (másodperc) [0–60] (3.2.6) |
| `fa_single` | 50 | Teljesítmények összehasonlítása – Ha a Steam csak játékonként válaszol: barátonként legfeljebb ennyi játékról kérdez (0 = egyikről sem) [0–500] (3.2.6) |
| `fa_hours` | 72 | Teljesítmények összehasonlítása – A barátok teljesítményei ennyi óráig számítanak frissnek [1–720] (3.2.6) |
| `boom_timer_seconds` | 120 | Önmegsemmisítő mód – Biztonsági időzítő (másodperc, legalább 120) (2.6.6) |
| `boom_what` | `idle` | Önmegsemmisítő mód – Az önmegsemmisítés fajtája. A „valódiban” azt jelenti: a Steam úgy indítja el a játékot, mintha a Játék gombra kattintottál volna. A programok, az eszközök és a még frissítésre váró játékok kimaradnak, ahogy minden, amit a védelmek távol tartanak. A más indítón keresztül futó játékokat lehet, hogy neked kell bezárnod. `idle` = A teljes könyvtár pörög / `real` = Az összes telepített játék valódiban / `both` = Mindkettő: a telepítettek valódiban, a többi pörög (3.0.2) |
| `boom_phone` | ki | Önmegsemmisítő mód – Telefonok elindíthatják ezt a módot. Kikapcsolva (ajánlott): egyetlen telefon sem indíthatja el, még rendszergazdai telefon sem. Leállítani mindig lehet. Ez a kapcsoló csak itt, a PC-n módosítható. (3.0.2) |
| `boom_real_pause` | 5.0 | Önmegsemmisítő mód – Valódi játékok: szünet kettő között (másodperc) (3.0.2) |
| `boom_real_max` | 0 | Önmegsemmisítő mód – Valódi játékok: legfeljebb (0 = mind) (3.0.2) |
| `boom_real_grace` | 10 | Önmegsemmisítő mód – Valódi játékok: idő, hogy maguktól bezáródjanak (másodperc) (3.0.2) |
| `boom_kinds` | game, free, app, tool, extra, family | Önmegsemmisítő mód – Mi indul el (2.6.6) |
| `boom_excluded` | ki | Önmegsemmisítő mód – A kizárt játékok indítása is (2.6.6) |
| `boom_wave` | 10 | Önmegsemmisítő mód – Játékok hullámonként (2.6.6) |
| `boom_wave_pause` | 1.0 | Önmegsemmisítő mód – Szünet két hullám között (másodperc) (2.6.6) |
| `boom_minutes` | 0 | Önmegsemmisítő mód – Leállás ennyi perc után (0 = amíg le nem állítom) (2.6.6) |
| `boom_min_free_mb` | 0 | Önmegsemmisítő mód – Vészfék: leállás ez alatt (MB szabad memória, 0 = ki) (2.6.6) |
| `boom_low_priority` | be | Önmegsemmisítő mód – A processzort előbb a Windows és a napló kapja (2.6.6) |
| `boom_resume` | be | Önmegsemmisítő mód – Utána folytatni, ami előtte futott (2.6.6) |
| `boom_backup` | be | Önmegsemmisítő mód – A beállítások és adatbázisok biztonsági mentése az indítás előtt (2.6.6) |
| `boom_beat_seconds` | 1.0 | Önmegsemmisítő mód – Összeomlási napló: az állapot feljegyzése ennyi másodpercenként (2.6.6) |
| `boom_keep_logs` | 10 | Önmegsemmisítő mód – Megtartott összeomlási naplók (2.6.6) |
| `mw_on` | be | Árriasztó – A figyelőlista árainak ellenőrzése (ajánlott) (2.6.1) |
| `mw_minutes` | 30 | Árriasztó – Ellenőrzés ennyi percenként (2.6.1) |
| `mw_desktop` | be | Árriasztó – Üzenet ezen a PC-n (2.6.1) |
| `mw_phone` | be | Árriasztó – Üzenet a telefonra (2.6.1) |
| `mw_quiet` | ki | Árriasztó – Csendes órák: ezalatt nincs riasztás (2.6.1) |
| `mw_quiet_from` | 22 | Árriasztó – Csend ettől (óra) (2.6.1) |
| `mw_quiet_to` | 8 | Árriasztó – Csend eddig (óra) (2.6.1) |
| `mw_quiet_do` | később | Árriasztó – Riasztások a csendes időszakból (2.6.1) |
| `mw_new_drop` | 10 | Árriasztó – Szóljon, ha ennyi %-ot esik (0 = nem) (2.6.1) |
| `mw_new_rise` | 0 | Árriasztó – Szóljon, ha ennyi %-ot emelkedik (0 = nem) (2.6.1) |
| `mw_new_days` | 7 | Árriasztó – A változás ezen belül számít (2.6.1) |
| `mw_new_once` | ki | Árriasztó – Csak egyszer riasszon, aztán kapcsoljon ki (2.6.1) |
| `mw_source` | legalacsonyabb | Árriasztó – Melyik ár számít (2.6.1) |
| `mw_confirm` | 1 | Árriasztó – Csak ennyi egymás utáni ellenőrzés után riasszon (2.6.1) |
| `mw_rearm` | 3 | Árriasztó – Újra riaszthat, ha az ár ennyi %-ot visszament (2.6.1) |
| `mw_more` | 10 | Árriasztó – Riasszon újra, ha az ár további ennyi %-ot mozdul (0 = nem) (2.6.1) |
| `mw_repeat_hours` | 0 | Árriasztó – Emlékeztessen ennyi óránként, amíg tart (0 = nem) (2.6.1) |
| `mw_min_sold` | 0 | Árriasztó – Csak akkor riasszon, ha 24 óra alatt legalább ennyi elkelt (2.6.1) |
| `mw_pause` | 8 | Árriasztó – Szünet két kérdés között (másodperc) (2.6.1) |
| `mw_adapt` | be | Árriasztó – „Túl sok kérés” után magától lassítson (2.6.1) |
| `mw_rest_minutes` | 5 | Árriasztó – Szünet „túl sok kérés” után (perc, minden alkalommal megduplázódik) (2.6.1) |
| `mw_log_most` | 200 | Árriasztó – Ennyi korábbi riasztás megőrzése (2.6.1) |
| `cleanup_steam_leftovers` | be | Steam-maradványok |

## Telefonos távirányító
| Kulcs | Alapértelmezett | Jelentés |
|---|---|---|
| `remote_enabled` | ki | be/Ki |
| `remote_port` | 8765 | port |
| `remote_address` (2.2.3) | – | A QR-kódban lévő cím; üres = az első (otthoni hálózat) |
| `remote_tls` | be | titkosítás |
| `remote_cert_renew` / `remote_cert_every` / `remote_cert_unit` | `start` / 30 / `days` | a tanúsítvány megújítása |
| `remote_relay` (2.1.6) | ki | Otthon és útközben |
| `remote_relay_url` | – | A postafiók címe |
| `remote_relay_access` / `remote_relay_key` | – | A postafiók két kulcsa, titkosítva tárolva |
| `remote_relay_actions` | be | Irányítás útközben is (ki: csak nézés) |
| `remote_relay_login` | be | Steam-bejelentkezés útközben is |
| `remote_relay_log` | be | A napló útközben is látszódjon |
| `remote_phones` (2.5.7) | – | A párosított telefonok a kulcsaikkal és jogaikkal, titkosítva tárolva |
| `remote_new_role` | `control` | Az újonnan párosított telefonok jogai (`read`, `control`) |
| `remote_relay_admin` | be | A rendszergazdai telefonok útközben is kezelhessenek telefonokat |
| `remote_control_login` | be | Az „Irányítás” jogú telefonok is bejelentkezhessenek a Steambe |
| `remote_control_settings` (2.9.8) | be | Az „Irányítás” jogú telefonok módosíthassák a program beállításait. A hozzáférésről, a bejelentkezésekről és más szolgáltatásokról szóló oldalakhoz mindig rendszergazdai telefon kell. |
| `remote_sync_phones` (3.1.5) | be | A beállítások módosítására jogosult párosított telefonok közösen használják ennek a PC-nek a beállításait |
| `remote_friends` (3.2.1) | `all` | A telefonok láthassák a barátokkal való összehasonlítást: `all` = Minden párosított telefon / `control` = Csak az „Irányítás” vagy „Rendszergazda” jogú telefonok / `admin` = Csak a rendszergazdai telefonok / `off` = Egyik telefon sem, csak ez a PC. Ilyenkor a barátaid neve és órái erről a PC-ről a telefonra kerülnek, mindig a titkosított vonalon. A telefon semmit sem tárol belőle. |
| `remote_friend_achievements` (3.2.6) | `same` | A telefonok láthassák a teljesítmények összehasonlítását: `same` = Ugyanaz, mint az óráknál / `all` = Minden párosított telefon / `control` = Csak az „Irányítás” vagy „Rendszergazda” jogú telefonok / `admin` = Csak a rendszergazdai telefonok / `off` = Egyik telefon sem, csak ez a PC. Ilyenkor a barátaid neve és teljesítményei erről a PC-ről a telefonra kerülnek, mindig a titkosított vonalon. A Steam mindkettőt úgyis mindenkinek megmutatja, és a telefon semmit sem tárol belőle. |
| `remote_night` (3.6.7) | `same` | A telefonok láthatják a játékestet: `same` = Ugyanaz, mint az óráknál / `all` = Minden párosított telefon / `control` = Csak az „Irányítás” vagy „Rendszergazda” jogú telefonok / `admin` = Csak a rendszergazdai telefonok / `off` = Egyik telefon sem, csak ez a PC. A barátaid neve és az, hogy mely játékaik vannak meg, ilyenkor erről a PC-ről a telefonra kerül, mindig a titkosított vonalon át. A Steam mindkettőt amúgy is mindenkinek mutatja, a telefon pedig semmit sem tárol belőle. |
| `remote_paid` (3.3.0) | `admin` | Mely telefonok láthatják a kifizetett árakat: `all` = Minden párosított telefon / `control` = Csak az „Irányítás” vagy „Rendszergazda” jogú telefonok / `admin` = Csak a rendszergazdai telefonok / `off` = Egyik telefon sem, csak ez a PC. Ilyenkor a vásárlásaid és az áraik erről a PC-ről azokra a telefonokra kerülnek, csak a titkosított vonalon. Fizetési adatot nem olvas és nem küld. |
| `remote_wishes` (3.3.3) | `all` | Mely telefonok láthatják a kívánságlistát: `all` = Minden párosított telefon / `control` = Csak az „Irányítás” vagy „Rendszergazda” jogú telefonok / `admin` = Csak a rendszergazdai telefonok / `off` = Egyik telefon sem, csak ez a PC. A lista, az árai és a kívánságaid ekkor erről a PC-ről ezekre a telefonokra jutnak, csak a titkosított vonalon. Egy kívánság módosításához irányításra jogosult telefon kell. |
| `remote_saves` (3.3.4) | `all` | Mely telefonok láthatják a játékállások mentéseit: `all` = Minden párosított telefon / `control` = Csak az „Irányítás” vagy „Rendszergazda” jogú telefonok / `admin` = Csak a rendszergazdai telefonok / `off` = Egyik telefon sem, csak ez a PC. Csak a játékok neve, valamint a mentések dátuma és mérete jut el ezekre a telefonokra, fájl soha. Az irányításra jogosult telefon mentést is indíthat. |
| `remote_level` (3.3.5) | `all` | Mely telefonok láthatják a Steam-szintet: `all` = Minden párosított telefon / `control` = Csak az „Irányítás” vagy „Rendszergazda” jogú telefonok / `admin` = Csak a rendszergazdai telefonok / `off` = Egyik telefon sem, csak ez a PC. A szinted, az XP-d és a legolcsóbb út kitűzői jutnak el ezekre a telefonokra. Az irányításra jogosult telefon azt is kérheti, hogy a PC újra megkérdezze a Steamet. |
| `remote_steam_check` (3.3.7) | `all` | A telefonok láthatják a Steam-ellenőrzést: `all` = Minden párosított telefon / `control` = Csak az „Irányítás” vagy „Rendszergazda” jogú telefonok / `admin` = Csak a rendszergazdai telefonok / `off` = Egy telefon sem, csak ez a PC. Az oldal csak azt mutatja, mely válaszok olyanok, amilyennek lenniük kell, azt soha, hogy mi áll bennük. |
| `remote_shots` (3.3.8) | `all` | Mely telefonok láthatják, hány képernyőkép van: `all` = Minden párosított telefon / `control` = Csak az „Irányítás” vagy „Rendszergazda” jogú telefonok / `admin` = Csak a rendszergazdai telefonok / `off` = Egyik telefon sem, csak ez a PC. Csak a játékok neve, számok, dátumok és méretek jutnak el ezekre a telefonokra. Az irányításra jogosult telefon az új képek másolását is kérheti. |
| `remote_shot_pics` (3.3.8) | `off` | Mely telefonok láthatják a képernyőképek kis változatát: `all` = Minden párosított telefon / `control` = Csak az „Irányítás” vagy „Rendszergazda” jogú telefonok / `admin` = Csak a rendszergazdai telefonok / `off` = Egyik telefon sem, csak ez a PC. Ki van kapcsolva, amíg te be nem kapcsolod, mert a képernyőképeken csevegések vagy nevek is lehetnek. Csak a Steam kis előnézete megy el, nagyjából 200 képpont szélesen, a titkosított vonalon, és csak akkor, ha az alkalmazásban megnyitsz egy játékot. A telefon nem tárolja el. |
| `remote_room` (3.4.0) | `all` | Ki láthatja a meghajtókat és a telepített játékokat: `all` = Minden párosított telefon / `control` = Csak az „Irányítás” vagy „Rendszergazda” jogú telefonok / `admin` = Csak a rendszergazdai telefonok / `off` = Egyik telefon sem, csak ez a PC. A telefon megkapja minden meghajtó rövid nevét, a szabad helyét, és minden játék nevét, méretét, saját óráit, utolsó játékát és a játékállás biztonsági mentésének korát. Mappákat nem. A telefonról semmi sem távolítható el. |
| `remote_diary` (3.4.1) | `all` | Ki látja a játéknaplót: `all` = Minden párosított telefon / `control` = Csak az „Irányítás” vagy „Rendszergazda” jogú telefonok / `admin` = Csak a rendszergazdai telefonok / `off` = Egyik telefon sem, csak ez a PC. A telefon megkapja, mikor melyik játékot játszottad és mennyi ideig, meg a könyvtárad valódi óráit. A telefonról semmi sem módosítható vagy törölhető. |
| `remote_trophies` (3.4.3) | `all` | Trófeaszekrény a telefonokon: `all` = Minden párosított telefon / `control` = Csak az „Irányítás” vagy „Rendszergazda” jogú telefonok / `admin` = Csak a rendszergazdai telefonok / `off` = Egyik telefon sem, csak ez a PC. A telefon megkapja a legritkább teljesítményeid nevét a játékokkal, a pontokat és az összegeket. A rejtett játékok kimaradnak. |
| `remote_pile` (3.4.4) | `all` | Ki láthatja a Szégyenkupacot: `all` = Minden párosított telefon / `control` = Csak az „Irányítás” vagy „Rendszergazda” jogú telefonok / `admin` = Csak a rendszergazdai telefonok / `off` = Egyik telefon sem, csak ez a PC. A telefon megkapja a játékaid nevét az állapotukkal, a saját óráidat, a végigjátszási időt, és hogy mikor játszottál utoljára tényleg. Egy játék állapotát is beállíthatja. |
| `remote_gone` (3.4.7) | `all` | Már nem kapható játékok a telefonokon: `all` = Minden párosított telefon / `control` = Csak az „Irányítás” vagy „Rendszergazda” jogú telefonok / `admin` = Csak a rendszergazdai telefonok / `off` = Egyik telefon sem, csak ez a PC. A telefon megkapja ezeknek a játékoknak a nevét, mióta tűntek el, és hány órád van bennük, kérésre a kívánságlistád játékaiét is. A rejtett játékok kimaradnak. |
| `remote_addons` (3.4.9) | `all` | A játékaid DLC-i a telefonokon: `all` = Minden párosított telefon / `control` = Csak az „Irányítás” vagy „Rendszergazda” jogú telefonok / `admin` = Csak a rendszergazdai telefonok / `off` = Egyik telefon sem, csak ez a PC. A telefon megkapja a hiányzó DLC-k nevét és árát, és hogy az egyes játékokhoz hány DLC-d van. A rejtett játékok kimaradnak. |
| `remote_launch` (3.5.0) | `control` | Indítási opciók a telefonokon: `all` = Minden párosított telefon / `control` = Csak az „Irányítás” vagy „Rendszergazda” jogú telefonok / `admin` = Csak a rendszergazdai telefonok / `off` = Egyik telefon sem, csak ez a PC. Csak olvasásra: az indítási opciók bármilyen programot elindíthatnak, ezért csak a PC-n módosíthatók. A bennük lévő jelszavak és kulcsok ki vannak takarva, a rejtett játékok kimaradnak. |
| `remote_players` (3.5.2) | `all` | Játékosszámok a telefonokon: `all` = Minden párosított telefon / `control` = Csak az „Irányítás” vagy „Rendszergazda” jogú telefonok / `admin` = Csak a rendszergazdai telefonok / `off` = Egyik telefon sem, csak ez a PC. A telefon megkapja a játékaid nevét, hányan játszanak velük, és a saját óráidat. A rejtett játékok kimaradnak. |
| `remote_cloud` (3.5.3) | `all` | Steam-felhő a telefonokon: `all` = Minden párosított telefon / `control` = Csak az „Irányítás” vagy „Rendszergazda” jogú telefonok / `admin` = Csak a rendszergazdai telefonok / `off` = Egyik telefon sem, csak ez a PC. A telefonok a játékokat látják a fájljaik számával és méretével, a fájlneveket és a tartalmat soha. A másolatok mindig a PC-re kerülnek. A rejtett játékok kimaradnak. |
| `remote_jotter` (3.5.5) | `control` | Játékjegyzetek a telefonokon: `all` = Minden párosított telefon / `control` = Csak az „Irányítás” vagy „Rendszergazda” jogú telefonok / `admin` = Csak a rendszergazdai telefonok / `off` = Egyik telefon sem, csak ez a PC. A telefon mindent megkap, amit írtál, az értékeléseidet, az állapotokat és az óráidat, mindig titkosítva. Semmit sem őriz meg belőle. Az irányításra jogosult telefonok írni is tudnak. A rejtett játékok kimaradnak. |
| `remote_shops` (3.5.6) | `all` | Más áruházak játékai a telefonokon: `all` = Minden párosított telefon / `control` = Csak az „Irányítás” vagy „Rendszergazda” jogú telefonok / `admin` = Csak a rendszergazdai telefonok / `off` = Egyik telefon sem, csak ez a PC. A telefon megkapja a neveket, az áruházakat, hogy telepítve van-e egy játék, az óráidat és az egyezést a Steammel. Mappát soha nem kap. A rejtett játékok kimaradnak. |
| `remote_companions` (3.5.8) | `control` | Játékokhoz tartozó programok a telefonokon: `all` = Minden párosított telefon / `control` = Csak az „Irányítás” vagy „Rendszergazda” jogú telefonok / `admin` = Csak a rendszergazdai telefonok / `off` = Egyik telefon sem, csak ez a PC. A telefon a programok nevét látja, azt, hogy nyitva vannak-e, és hogy mi történt utoljára; fájlt vagy mappát soha. Az irányításra jogosult telefonok be- és kikapcsolhatnak egy programot. Hozzáadni vagy elindítani egyiket sem tudják. |
| `remote_mods` (3.5.9) | `all` | Műhely-modok a telefonokon: `all` = Minden párosított telefon / `control` = Csak az „Irányítás” vagy „Rendszergazda” jogú telefonok / `admin` = Csak a rendszergazdai telefonok / `off` = Egyik telefon sem, csak ez a PC. A telefonok a modokat az állapotukkal és a méretükkel látják, ennek a PC-nek egyetlen mappáját sem. A másolatok mindig a PC-re kerülnek. A rejtett játékok rejtve maradnak. |
| `remote_downloads` (3.4.6) | `all` | Ki látja a Steam letöltéseit: `all` = Minden párosított telefon / `control` = Csak az „Irányítás” vagy „Rendszergazda” jogú telefonok / `admin` = Csak a rendszergazdai telefonok / `off` = Egyik telefon sem, csak ez a PC. A telefon megkapja, mit tölt és mit töltött le a Steam, névvel és mérettel, továbbá a sebességet, és azt, hogy a pörgetés helyet ad-e. Mappákat nem. Az irányításra jogosult telefon megállíthatja vagy folytathatja a pörgetést. |
| `remote_read_log` | be | A „Csak nézés” jogú telefonok láthassák a naplót |
| `remote_phone_note` | be | Üzenet ezen a PC-n, ha egy telefont párosítottak |
| `remote_away_days` | 0 | Az ennyi napja nem látott telefonok kijelentkeztetése (0 = soha) |
| `remote_patch_show` (2.9.4) | be | A biztonsági frissítés dátumának megjelenítése az Android-telefonoknál |
| `remote_patch_days` | 90 | Az ennyi napnál régebbi biztonsági frissítések megjelölése (0 = soha) |
| `remote_relay_pair` (2.7.2) | be | Új telefonok párosítása a postafiókon át |
| `remote_invite_minutes` | 10 | Párosítás bárhonnan: ennyi perc múlva jár le a QR-kód |
| `remote_invite_phones` | 1 | Párosítás bárhonnan: ennyi telefont enged be egy QR-kód |
| `chat_on` (2.5.8) | be | Üzenetküldő e PC és a telefonok között |
| `chat_between` | be | A telefonok írhatnak egymásnak |
| `chat_read_only` | be | A csak nézelődő telefonok is írhatnak |
| `chat_road` | be | Útközben is, a Cloudflare-postafiókodon keresztül |
| `chat_receipts` | be | A többiek lássák, mit olvastam el |
| `chat_sound` | be | Hang új üzenetnél |
| `chat_secret` | ki | Új üzenetek eltakarása (szigorúan titkos) |
| `chat_enter` | be | Az Enter küld, a Shift + Enter új sort kezd |
| `chat_note` | `name` | Értesítés új üzenetnél (`off`, `some`, `name`, `full`) |
| `chat_burn` | 0 | Az új üzenetek olvasás után megsemmisülnek (`0`, `10`, `60`, `3600`, `86400`) |
| `chat_keep_days` | 0 | Üzenetek törlése ezen az eszközön ennyi idő után (`0`, `1`, `7`, `30`, `90`, `365`) |
| `chat_days` | 14 | A kézbesítetlen üzenetek ennyi napig várnak (`1`, `7`, `14`, `30`) |
| `chat_key_days` | 7 | Új levélkulcs ennyi nap után (`1`, `7`, `30`) |
| `chat_sync_what` (2.9.5) | `note, receipts, secret, burn, keep, keys, groups` | Azonos beállítások minden eszközön: Közös az Üzenetküldőből (`note` = Értesítés új üzenetnél, `receipts` = A többiek lássák, mit olvastam el, `secret` = Új üzenetek eltakarása (szigorúan titkos), `burn` = Az új üzenetek olvasás után megsemmisülnek, `keep` = Üzenetek törlése ezen az eszközön ennyi idő után, `keys` = Új levélkulcs ennyi idő után, `groups` = A csoportok módosítása minden eszközről) |
| `chat_sync_more` (2.9.7) | `news_others, news_tests, net_ask, update_told, update_back` | Azonos beállítások minden eszközön: Közös a többi beállításból (`news_others` = `update_log_others`, `news_tests` = `update_log_tests`, `net_ask` = `net_public_ip`, `update_told` = `update_tell_after`, `update_back` = `update_back_updates`) |
| `ping_keep` (2.3.3) | be | A pingek előzményeinek megőrzése |
| `ping_keep_days` | 365 | Pingek megőrzése (nap). 0 = örökre. Legfeljebb a legújabb 4000 mérés marad meg. |
| `nb_way` (2.9.6) | `calm` | Mikor jöjjön az üzenet? `calm` = Összevonva, amint nem jön több új (ajánlott), `every` = Összevonva, rögzített időközönként, `daily` = Összevonva, naponta egyszer, `each` = Azonnal, minden egyes darabról (sok üzenet) |
| `nb_kinds` | `free, game` | Mit vonjon össze: `free` = Új ingyenes csomagok hozzáadva, `game` = Egy játék elérte a célját, `other` = Minden más (Steam-események, árak, internetkimaradás …) |
| `nb_quiet_minutes` / `nb_max_minutes` | 5 / 60 | Nincs újabb ennyi ideje (perc) / De legfeljebb ennyit várjon (perc) |
| `nb_every_minutes` / `nb_hour` | 60 / 18 | Gyakoriság (perc) / Ebben az órában (0–23) |
| `nb_names` | 5 | Ennyi csomagot vagy játékot nevezzen meg (0 = csak a szám) |
| `nb_ver_way` (4.0.2) | `pace` | A program új verziói: `pace` = Az első azonnal, a következők együtt (ajánlott), `daily` = Összevonva, naponta egyszer, `each` = Azonnal, minden egyes darabról (sok üzenet) |
| `nb_ver_hours` / `nb_ver_hour` | 6 / 18 | A következő üzenet legkorábban ennyi óra múlva / Ebben az órában (0–23) |
| `push_enabled` (1.8.8) | ki | Üzenetek küldése a telefonra |
| `push_tell` | `game, finished, stopped, standby, free, notice, offline` | Miről szóljon: `game` = Egy játék elérte a célját, `finished` = Minden befejeződött, `stopped` = Leállt, pedig maradt még teendő, `standby` = Új játékokra vár, `free` = Új ingyenes csomagok hozzáadva, `notice` = Steam-események (leárazások, matricák, dátumok), `offline` = Riasztás: a PC már nem érhető el, `started` = Valami elindult |
| `push_topic` | – | Privát csatorna (tartsd titokban, mint egy jelszót) |
| `push_server` / `push_token` | `https://ntfy.sh` / – | ntfy-kiszolgáló / Hozzáférési token (opcionális) |
| `push_offline_minutes` / `push_offline_running` | 30 / be | Offline riasztás ennyi idő után (perc) / Offline riasztás csak akkor, ha valami fut |
| `push_names` / `push_pc_name` | be / ki | A játékok nevének említése / A PC nevének említése |
| `push_collect_minutes` | 5 | A befejezett játékok gyűjtése ennyi ideig (perc, 0 = azonnal szól) |
| `push_priority` | 3 | Fontosság (1 = hang nélkül, 5 = sürgős) |
| `push_quiet` / `push_quiet_from` / `push_quiet_to` | ki / 22 / 8 | Csendes órák: hang nélkül érkezik / Csend ettől (óra) / Csend eddig (óra) |
| `push_alarm_loud` | ki | Az offline riasztás akkor is szólhat |
| `push_day_max` | 100 | Üzenetek naponta legfeljebb |
| `push_click` | be | Az üzenetre koppintás megnyitja a telefonos alkalmazásunkat |
| `out_discord_on` / `out_telegram_on` / `out_home_on` / `out_web_on` | ki | Hírek a Discordra, a Telegramra és máshová – Hírek küldése ide (2.6.0) |
| `out_discord_tell` / `out_telegram_tell` / `out_home_tell` / `out_web_tell` | `game, finished, stopped, standby, free, event, check, limit, net, morning, price, giveaway, release, news, power, paid, cards, wish, saves, level, steam, shots, room, diary, trophy, pile, download, gone, addon, players, cloud, mods, shops` | Miről szóljon: `game` = Egy játék elérte a célját, `finished` = Minden befejeződött, `stopped` = Leállt, pedig maradt még teendő, `standby` = Új játékokra vár, `free` = Új ingyenes csomagok hozzáadva, `event` = Steam-események (leárazások, matricák, dátumok), `check` = Botlódrót: a játékidő figyelése, `limit` = Minden Steam-hely foglalt, `net` = Internetkimaradás, `morning` = Jóreggelt-jelentés, `price` = Árriasztó, `giveaway` = Ingyenes játékok más áruházakban, `release` = Megjelenési naptár, `news` = A játékaid hírei, `power` = PC alvása, `started` = Valami elindult, `paid` = Kifizetett árak (3.3.0), `cards` = Kártyafigyelő (3.3.1), `wish` = Kívánságlista és akcióriasztó (3.3.3), `saves` = A játékállások automatikus mentése (3.3.4), `level` = Steam-szint (3.3.5), `steam` = Steam-ellenőrzés (3.3.7), `shots` = A képernyőképek automatikus másolása (3.3.8), `room` = Helyfelszabadítás a teli meghajtókon (3.4.0), `diary` = Játéknapló (3.4.1), `trophy` = Trófeaszekrény (3.4.3), `pile` = Szégyenkupac (3.4.4), `download` = Steam-letöltések (3.4.6), `gone` = Már nem kapható (3.4.7), `addon` = A játékaid DLC-i (3.4.9), `players` = Játékosszámok (3.5.2), `cloud` = Játékállások a Steam-felhőben (3.5.3), `mods` = Műhely-modok (3.5.9), `shops` = Más áruházak játékai (3.5.6) |
| `out_discord_names` / `out_telegram_names` / `out_home_names` / `out_web_names` | be | A játékok nevének említése |
| `out_discord_silent` / `out_telegram_silent` / `out_home_silent` / `out_web_silent` | ki | Mindig hang nélkül érkezzen |
| `out_discord_url` / `out_discord_card` | – / be | Discord: Webhook-URL (tartsd titokban) / Színes kártyaként sima szöveg helyett |
| `out_telegram_token` / `out_telegram_chat` / `out_telegram_topic` | – / – / 0 | Telegram: A botod tokenje / A csevegés száma vagy @csatorna / Egy csoport témája (szám, 0 = nincs) |
| `out_home_way` | `panel` | Home Assistant: Így érkezik: `panel` = Értesítés a Home Assistantban, `notify` = Üzenet egy eszközre (notify), `event` = Esemény automatizmusokhoz, `webhook` = Webhook (token nélkül) |
| `out_home_url` / `out_home_token` / `out_home_service` / `out_home_hook` | – | A Home Assistant címe / Hosszú élettartamú hozzáférési token / Szolgáltatás, például mobile_app_my_phone / A webhook azonosítója (tartsd titokban) |
| `out_web_url` / `out_web_token` | – | Saját cím (webhook): Cím (https://…) / Hozzáférési token (opcionális, Bearer-ként megy el) |
| `out_web_form` | `json` | Formátum: `json` = JSON minden részlettel, `slack` = Slack (Mattermost, Rocket.Chat is), `text` = Sima szöveg |
| `out_home_alive` / `out_web_alive` | 0 | Életjel ennyi időnként (perc, 0 = nincs) |
| `out_quiet` / `out_quiet_from` / `out_quiet_to` | ki / 22 / 8 | Csendes órák: hang nélkül érkezik / Csend ettől (óra) / Csend eddig (óra) |
| `out_collect_minutes` / `out_pc_name` / `out_day_max` | 5 / ki / 200 | A befejezett játékok gyűjtése ennyi ideig (perc, 0 = azonnal szól) / A PC nevének említése / Üzenetek naponta legfeljebb |
| `phone_login` (2.0.3) | be | Steam-bejelentkezés a telefonnal: Bejelentkezés engedélyezése a telefonnal |
| `phone_login_keep` | be | A bejelentkezés titkosított megőrzése és megújítása magától |
| `phone_login_notify` | be | Szóljon a telefonnak, ha bejelentkezés kell |
| `phone_login_screen` | be | A QR-kód megjelenítése a PC képernyőjén |
| `phone_login_warn` | be | Szóljon előre, ha a bejelentkezés már nem tudja megújítani magát |
| `phone_login_minutes` | 5 | Várakozás a jóváhagyásra (perc) (1–30) |
| `phone_login_name` | – | A név, amelyet a Steam ehhez a PC-hez mutat (üres = automatikus) |
| `morning_enabled` (1.9.6) | be | Jóreggelt-jelentés: A jelentés elküldése |
| `morning_hour` / `morning_minute` | 8 / 0 | Óra (0–23) / Perc (0–59) |
| `morning_days` | [0,1,2,3,4,5,6] | Ezeken a napokon |
| `morning_late_hours` | 6 | Ki volt kapcsolva a PC: legfeljebb ennyi órával később még küldje el (0 = csak pontosan) |
| `morning_parts` | `hours, games, free, ach, errors, now, total, joke` | Mi legyen benne: `hours` = Játszott órák, `games` = A legtöbb órás játékok, `free` = Új ingyenes játékok, `ach` = Új teljesítmények, `errors` = Hibák, `now` = Ami most fut, `total` = Teljes játékidő, `joke` = Egy zárómondat |
| `morning_top` | 3 | Nevek soronként legfeljebb |
| `morning_skip_empty` | ki | Ne küldjön semmit, ha nem történt semmi |
| `morning_phone` / `morning_desktop` | be / ki | Üzenet a telefonra / Üzenet ezen a PC-n |
| `morning_push_names` | ki | A játéknevek elküldése is az idegen leküldéses kiszolgálón át (ntfy) |

## MI-asszisztensek (MCP)
| Kulcs | Alapértelmezett | Jelentés |
|---|---|---|
| `ai_enabled` | ki | MI-asszisztensek be/ki |
| `ai_control` | ki | irányítás engedélyezése (ki = csak olvasás) |
| `ai_port` | 8766 | port (csak 127.0.0.1) |
| `ai_key` | – | a végpont kulcsa |
| `ai_blocked_tools` | `[]` | Mit használhat egy MI: Vedd ki a pipát, és egyetlen MI-alkalmazás sem látja többé. Minden bepipálva = ajánlott. |
| `ai_max_page` | 200 | Legtöbb bejegyzés válaszonként (10–1000) |
| `ai_lock_tries` | 10 | Ennyi hibás kulcs után zárol (3–100) |
| `ai_lock_seconds` | 60 | A zárolás ideje másodpercben (10–3600) |
| `ai_plugin_link` | ki | A Claude-bővítmény/beépülő modul magától találja meg a címet és a kulcsot (egy fájl, csak a te felhasználói fiókodnak) |

## Böngészőbővítmény (2.7.8)

A böngésződben a Steam oldalain mutatja, hogy itt hol tart egy játék: órák, cél, teljesítmények, fut-e vagy sem. Egy kattintás elindítja vagy leállítja.

| Kulcs | Alapértelmezett | Jelentés |
|---|---|---|
| `browser_enabled` | ki | A böngészőbővítmény beengedése |
| `browser_control` | be | A bővítmény indíthat és leállíthat játékokat. Kikapcsolva: csak néz. Teljesítményeket soha nem tud feloldani, és a kihagyott játékok kihagyva maradnak. |
| `browser_port` | 8767 | port (csak 127.0.0.1) |
| `browser_key` | – | a végpont kulcsa |
| `browser_lock_tries` | 10 | Ennyi hibás kulcs után zárol (3–100) |
| `browser_lock_seconds` | 60 | A zárolás ideje másodpercben (10–3600) |

## Parancssor és kiszolgálómód (1.5.5)
| Kulcs | Alapértelmezett | Jelentés |
|---|---|---|
| `cli_enabled` | be | Ez az ablak válaszol a parancssornak (ajánlott) |
| `cli_achievements` | be | A parancsok elindíthatják teljesítmények feloldását (minden alkalommal csak --yes kapcsolóval) |
| `server_start` | `playtime` | A kiszolgálómód ezt indítja: `playtime` / `achievements` / `both` / `resume` / `none` |
| `server_wait_minutes` | 10 | Ennyi percig várjon induláskor a Steamre és a bejelentkezésre (0 = örökké) |
| `server_check_seconds` | 60 | Másodperc két ellenőrzés között, hogy megvan-e még a Steam (0 = soha) |
| `server_status_minutes` | 30 | Perc két állapotsor között a naplóban (0 = soha) |
| `server_exit_when_done` | ki | A kiszolgálómód érjen véget, ha már nincs tennivaló |
| `server_remote` | be | A kiszolgálómód a telefonos távirányítót is kiszolgálja (ha be van kapcsolva) |
| `server_ai` | be | A kiszolgálómód az MI-asszisztenseket is kiszolgálja (ha be vannak kapcsolva) |

## Gyorsítótárak
**Minden itt van: Beállítások → „Gyorsítótár és Steam-katalógus”:** a raktár, az előzmények, a piaci árak, a játékcsomagok, a ProtonDB, a végigjátszási idők, a teljesítményarányok, a család, a ranglisták, a pingek és a képek beállításai más oldalakon és ablakokban voltak szétszórva. Ide költöztek, téma szerint rendezve; minden értéked maradt, ami volt. (2.4.3)

| Kulcs | Alapértelmezett | Jelentés |
|---|---|---|
| `cache_storage` | `file` | `file` = `steam_cache.db`, `memory` = csak a memóriában, minden indítás után újraépül (1.3.1) |
| `catalog_memory` | `auto` | mennyi van a Steam-katalógusból a memóriában: `full` = mindent, `part` = csak az aktív rész, `auto` = a beépített memóriától függ (2.0.2) |
| `catalog_memory_auto_gb` | `24` | `auto`: minden a memóriában ennyi GB-tól (2–1024) |
| `catalog_memory_entries` | `5000` | `part`: ennyi alkalmazás teljes adatai maradnak a memóriában (500–400000) |
| `cache_refresh` | `{}` | frissítési szabály gyorsítótáranként: `auto`, `never` vagy minden N `minutes`/`hours`/`days`, ha már teljes; alsó határ 60 perc (katalógus, profilellenőrzés, Free Packages) vagy 15 perc (1.3.1) |
| `catalog_prices` | `false` | a katalógus minden fizetős alkalmazásának mostani és valaha volt legalacsonyabb ára megmarad, legfeljebb naponta egyszer frissül (1.3.1) |
| `profile_scan_scope` | `catalog` | mely játékokra terjed ki a Steam-profil ellenőrzése: `library` = csak a könyvtáradra, `catalog` = a könyvtáradra, aztán a Steam-katalógus többi részére (ajánlott); a válaszai legalább 7 napig frissek maradnak, bármit mond is a `cache_refresh` (1.4.6) |
| `profile_page_delay` | `2.0` | másodpercek a Steam-profil ellenőrzésének két áruházi oldala között, 1–60 (1.4.6) |

## Pörgetési időzítések
| Kulcs | Alapértelmezett | Jelentés |
|---|---|---|
| `schedule_enabled` | `false` | időzítések be/ki (1.3.8) |
| `schedule_rules` | `[]` | legfeljebb 50 szabály: `name`, `enabled`, `action` (`allow`/`block`), `days` (0 = hétfő), `start`/`end` (`HH:MM`, a kezdetnél korábbi vég = éjfélen át, egyforma = egész nap), `modes` (`playtime`, `achievements`, `cards`, `free`), `date_from`/`date_until` (`YYYY-MM-DD[ HH:MM]`), `max_parallel` (0 = változatlan) |
| `schedule_modes` | `{}` | funkciónként: `outside` (`pause`, `stop`, `ignore`) és `auto_start` |
| `schedule_log` | `true` | minden váltás kerüljön a naplóba |
| `schedule_apply_parallel` | `true` | a szabályok csökkenthetik az egyszerre futó játékok számát |

## Napló
| Kulcs | Alapértelmezett | Jelentés |
|---|---|---|
| `debug_log_level` | `important` | `off` / `important` / `all` |
| `log_rotate_mb` | 10 | a napló felosztása ennél a méretnél, 0 = soha |
| `log_keep_files` | 3 | ennyi régi rész marad meg, 0 = mind |

## Statisztika- és teljesítményszerkesztő (1.3.7)
| Kulcs | Alapértelmezett | Jelentés |
|---|---|---|
| `stats_editor_enabled` | `true` | a statisztikaszerkesztő felkínálása (jobb kattintás → *Statisztikák szerkesztése*) |
| `stats_confirm` | `always` | kérdezzen mentés előtt: `always` / `warnings` / `never` |
| `stats_respect_limits` | `true` | a játék min./max. értékének betartása |
| `stats_respect_increment_only` | `true` | a „csak nőhet” betartása (`false` = csak figyelmeztet) |
| `stats_respect_max_change` | `true` | figyelmeztetés nagyobb ugrásnál, mint amennyit a játék mentésenként enged |
| `stats_edit_protected` | `false` | a védett statisztikák módosítása mégis |
| `stats_show_protected` / `stats_show_avgrate` | `true` / `true` | a védett statisztikák megjelenítése / átlagos arányok |
| `stats_warn_percent` / `stats_warn_absolute` | 1000 / 1000000 | figyelmeztetés ennyi százalékos változástól / ettől az összegtől, 0 = soha |
| `stats_backup` / `stats_backup_keep` | `true` / 20 | biztonsági mentés mentés előtt / játékonként megtartott mentések, 0 = mind |
| `stats_reset_enabled` / `stats_reset_achievements_too` | `false` / `false` | a *Minden visszaállítása* megjelenítése / a teljesítmények visszaállítása is |
| `stats_save_wait_seconds` | 5 | várakozás másodpercben, amíg a Steam el nem mentette |
| `stats_float_decimals` | 2 | a megjelenített tizedesjegyek |
| `achv_confirm` / `achv_fetch_percent` | `true` / `true` | kérdezzen rá feloldás/zárolás előtt / a globális százalékok betöltése |
| `achv_default_filter` | `all` | szűrő megnyitáskor: `all` / `unlocked` / `locked` / `reachable` / `closed` |
| `achv_allow_protected` | `false` | a védett teljesítmények módosítása mégis |
| `achv_allow_closed` | `false` | Hiányzó DLC-k és archivált készletek teljesítményeinek megpróbálása is (2.5.9) |
