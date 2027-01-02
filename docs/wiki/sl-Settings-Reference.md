# Seznam nastavitev

Vse nastavitve so shranjene v `config.json` v podatkovni mapi. Ime v obliki `code` je ključ v datoteki.

Na širokem zaslonu stran z nastavitvami pokaže svoje skupine v največ treh stolpcih: Python od približno 2100 px širine okna (dva od 1300 px). Ožja okna ohranijo en stolpec.

## Splošno
| Ključ | Privzeto | Pomen |
|---|---|---|
| `api_key` | prazno | Ključ Steam Web API (po želji, 32 znakov) |
| `steam_id` | samodejno | vaš 17-mestni SteamID64 |
| `language` | samodejno | jezik programa: prazno = jezik sistema (sicer angleščina) ali eden od `en` `de` `fr` `es` `it` `pt-BR` `nl` `pl` `ru` `uk` `tr` `ja` `zh-CN` `zh-TW` `ko` `ar` `hi` `id` `vi` `th` `bn` `ur` `es-419` `pt-PT` `ms` `cs` `hu` `ro` `sv` `el` `bg` `da` `fi` `nb` `hr` `sk` `lt` `sl` `lv` `et` `ga`; velja po ponovnem zagonu (1.4.0) |
| `language_autofetch` | vklop | Manjkajoče jezike prenesi samodejno. Izbrani jezik, jezik, ki je po posodobitvi zastarel, in jezik telefona, ki vpraša. Brez tega samo, ko to zahtevate. (3.6.0) |
| `setup_show` | `first` | Pokaži pomočnika za nastavitev: `first` (Samo prvič), `always` (Ob vsakem zagonu), `never` (Nikoli). Korak za korakom gre skozi najpomembnejše nastavitve. Po zagonu z računalnikom ali po posodobitvi se nikoli ne odpre sam. (2.9.1) |
| `steam_path` | samodejno | Mapa Steam |
| `steam_library` | `steamclient` | `steamclient` = Steamov lastni `steamclient64.dll` (priporočeno); `game` = odpravljanje napak: `steam_api64.dll` kakšne igre, sicer Steamov lastni. Stara vrednost `auto` postane `steamclient` |
| `check_updates` | vklop | `update_mode` = `off`: Še vedno išči nove različice in me samo obvesti |
| `update_mode` | `load` | Samodejne posodobitve: `off` = Izklopljeno, `load` = Samo naloži in me obvesti, ko je posodobitev pripravljena (priporočeno), `auto` = Namesti samodejno, tekoče igre tečejo naprej (1.7.7) |
| `update_check_start` / `update_check_plan` | true / `every` | Posodobitve išči ob zagonu programa / Med tekom išči posodobitve: `every` = Vedno znova čez nekaj časa (priporočeno), `push` = Takoj ko izide različica (potisno) (1.7.7, 1.8.5) |
| `update_check_every` / `update_check_unit` | 6 / `hours` | Poglej vsakih (1–999) / Enota: `minutes` = minut, `hours` = ur, `days` = dni, `weeks` = tednov, `months` = mesecev (30 dni) (1.7.7) |
| `update_push_rest_hours` / `update_push_spread_seconds` | 24 / 30 | Potisno: za vsak primer vseeno poglej vsakih (ur) / Potisno: po sporočilu počakaj naključen čas do (sekund) (1.8.5) |
| `update_install_when` / `update_quiet_minutes` | `unused` / 5 | Primeren trenutek: `unused` = Ko programa nekaj časa ne uporabljam (priporočeno), `away` = Ko ni nikogar za računalnikom (brez miške, brez tipkovnice), `no_games` = Ko tukaj ne teče nobena igra, `start` = Samo takoj po zagonu programa, `now` = Takoj, ko je naložena / Počakaj toliko časa brez uporabe (minut) (1.7.7) |
| `update_hours_on` / `update_hours_from` / `update_hours_to` | false / 2 / 7 | Nameščaj samo ob določenih urah dneva / Od (ura, 0 do 23) / Do (ura, 0 do 23) (1.7.7) |
| `update_countdown_seconds` / `update_later_hours` / `update_tell_after` | 30 / 4 / true | Napovej toliko časa prej (sekund, 0 = sploh ne) / »Pozneje« pomeni: vprašaj znova čez (ur) / Potem mi povej, kaj je bilo nameščeno (1.7.7) |
| `qt_update_note` | `system` | Pokaži obvestila o posodobitvah: `system` = Kot obvestilo sistema Windows, `window` = V oknu programa, `both` = Oboje. Če Windows obvestilo obdrži zase (izklopljeno, način osredotočenosti), se prikaže v oknu. (2.3.5) |
| `qt_title_update` / `qt_title_log` | true / true | Gumb za posodobitev v naslovni vrstici / Gumb za seznam sprememb v naslovni vrstici (2.3.5) |
| `qt_title_click` | `now` | Klik na »Posodobi na v…«: `now` = Posodobi takoj, `window` = Najprej pokaže, kaj je novega (2.3.5) |
| `qt_update_card` | true | Majhna kartica, medtem ko okna zaradi posodobitve ni. Pove, da poteka posodobitev. Ne prikaže se, če je bilo okno skrito ali pomanjšano. (2.3.5) |
| `update_min_age_hours` / `update_min_gap_hours` | 0 / 0 | Nameščaj samo različice, ki so zunaj vsaj (ur) / Med dvema samodejnima posodobitvama pusti vsaj toliko časa (ur) (1.7.7) |
| `update_unfinished` | `previous` | Ko se najnovejša različica še gradi: `previous` = Vzemi najnovejšo dokončano različico (priporočeno), `wait` = Počakaj na najnovejšo različico, `early` = Vzemi jo, takoj ko je tu datoteka za ta računalnik (1.7.1) |
| `update_pending_minutes` | 15 | Medtem ko se različica gradi, znova poglej vsakih (minut) (1.7.1) |
| `update_log_language` / `update_log_others` / `update_log_tests` | "" / false / false | Jezik seznama sprememb (»« = Enako kot program) / Seznam sprememb: pokaži tudi aplikacijo za telefon / Seznam sprememb: pokaži tudi vrstice o novih testih (1.7.1) |
| `update_back_updates` | »stay« | Samodejne posodobitve po vrnitvi na starejšo različico: `stay` = Izklopljene, a me še vedno obvesti o novih različicah / `quiet` = Izklopljene in ne išči novih različic / `keep` = Pusti, kot so (lahko program takoj spet posodobijo) (2.2.0) |
| `update_back_backup` / `update_back_keep` | true / 5 | Pred vrnitvijo na starejšo različico kopiraj nastavitve in sezname / Obdrži toliko teh kopij, 1–50 (2.2.0) |
| `setup_live_update` / `setup_live_wait_minutes` | true / 10 | Namestitev, ki jo zaženete sami, sme program posodobiti med tekom: igre tečejo naprej, program se sam znova zažene. Izklopljeno: namestitev vpraša in program najprej zapre, kot doslej. Igre se takrat ustavijo. / Na namestitev čakaj največ toliko (minut), 1–60 (1.7.3) |
| `autostart` | izklopljeno | zagon skupaj z računalnikom (en vnos ob prijavi na izdajo) |
| `autostart_resume` | vklop | po vnovičnem zagonu nadaljuj načine, ki so tekli |
| `autostart_minimized` | vklop | ob zagonu skupaj z računalnikom začni pomanjšano |
| `autostart_delay` | 60 | koliko sekund po prijavi počakati pred nadaljevanjem (0–900); čaka tudi na Steam |
| `start_order` | `staged` | `staged` = najprej okno in pregled, drugo eno za drugim, `together` = vse naenkrat (2.0.4) |
| `start_wait_seconds` | `3` | `staged`: koliko sekund počakati, ko je pregled že tu (0–120) |
| `start_pause_seconds` | `2` | `staged`: sekunde med dvema deloma (0–60) |
| `start_limit_seconds` | `90` | `staged`: po toliko sekundah nadaljuj brez pregleda (10–600) |
| `start_pages` | `quiet` | Strani za pregledom: `quiet` = Sestavi jih v mirnem trenutku po zagonu (priporočeno) · `needed` = Šele ko jih odprem (varčuje s pomnilnikom) · `together` = Vse, preden se okno prikaže (2.5.6) |
| `start_pages_seconds` | `1` | `quiet`: Miška mora pred naslednjo stranjo mirovati toliko časa (sekund) (0–30) (2.5.6) |
| `close_action` | vprašaj | kaj naredi gumb X okna: `ask`, `tray` (teci naprej ob uri) ali `quit` |
| `minimize_to_tray` | izklopljeno | tudi gumb za pomanjšanje skrije okno ob uro |
| `tray_always` | vklop | Ikona ob uri naj bo vidna ves čas, ko program teče (1.8.7) |
| `tray_keep_shown` | vklop | Ikona naj ostane vklopljena v nastavitvah opravilne vrstice (2.7.0) |
| `remember_window` | vklop | znova odpri na istem monitorju, mestu in v isti velikosti, povečano/celozaslonsko kot nazadnje |
| `stop_all_buttons` | `both` | Gumbi v oknu (1.9.7): `both` = Oba (priporočeno) / `stop` = Samo »Ustavi vse« / `quit` = Samo »Ustavi vse in zapri« / `none` = Nobeden (še vedno v meniju ob uri) |
| `stop_all_hold` | `manual` | Samodejni zagoni potem: `manual` = Počivajo, dokler česa ne zaženem (priporočeno) / `minutes` = Počivajo določen čas / `none` = Dovoljeni takoj (urnik lahko spet zažene) |
| `stop_all_hold_minutes` | 60 | Minut počitka |
| `stop_all_parts` | `playtime, achievements, free, cards, tools, events, pictures, scans` | Kaj ustavi »Ustavi vse«: `playtime` = Čas igranja / `achievements` = Dosežki / `free` = Brezplačni paketi / `cards` = Zbirateljske karte / `tools` = Tržnica, ključi in čiščenje licenc / `events` = Pomočnik za dogodke / `pictures` = Nalaganje slik trgovine / `scans` = Iskanja (katalog, seznam brezplačnih, cene, seznam želja) |
| `stop_all_ask` | `never` | Vprašaj pred ustavitvijo: `never` = Nikoli, dovolj je en klik (priporočeno) / `running` = Samo, ko kaj teče / `always` = Vedno |
| `stop_quit_ask` | `never` | Vprašaj pred ustavitvijo in izhodom: `never` = Nikoli, dovolj je en klik (priporočeno) / `running` = Samo, ko kaj teče / `always` = Vedno |
| `stop_quit_wait_seconds` | 15 | Sekund, ki jih imajo igre ob izhodu, da se čisto končajo |
| `stop_quit_resume` | vklop | Naslednji samodejni zagon nadaljuje, kar je teklo |
| `stop_quit_server` | vklop | Končaj tudi strežniški način, ki teče v ozadju |
| `ui_window` | `qt` | Python (od 1.5.8 do 2.2.7): katero okno se je odprlo. Od 2.2.8 brez učinka, obstaja samo še okno Qt |
| `qt_design`, `qt_theme`, `qt_accent`, `qt_glow*` | `fluent`, `auto`, `#66c0f4`, `window` | Python (1.5.8): oblika, lastne barve in luč, ki teče naokrog (mesto, slog, barve, hitrost, širina …) |
| `rgb_sync` (2.0.9) | izklopljeno | Python: Osvetlitev računalnika uskladi s programom. Poskusno: s pravimi napravami RGB še ni preizkušeno. Če vam deluje ali ne, nam to povejte v prijavi na GitHubu. |
| `rgb_source` | `auto` | Povezava: `auto` = Samodejno: OpenRGB, sicer Windows, `openrgb` = Samo OpenRGB, `windows` = Samo Windows Dynamic Lighting |
| `rgb_host` / `rgb_port` | `127.0.0.1` / 6742 | Naslov strežnika OpenRGB / Vrata strežnika OpenRGB |
| `rgb_effect` | `app` | Učinek: `app` = Kot v oknu, `loop`, `comet`, `pulse`, `static` |
| `rgb_colors` | `app` | Barve: `app` = Kot v oknu, `design`, `accent`, `rainbow` |
| `rgb_spread` | `device` | Kako se luč porazdeli: `device` = Vsaka naprava pokaže cel krog, `chain` = Ena luč teče skozi vse naprave, `same` = Vse lučke v isti barvi |
| `rgb_when` | `always` | Kdaj računalnik sveti: `always` = Vedno, `window` = Samo, dokler je to okno spredaj, `games` = Samo, dokler tečejo igre |
| `rgb_brightness` | 100 | Svetlost (odstotki), 5–100 |
| `rgb_seconds` / `rgb_fps` | 0 / 30 | Sekund na krog (0 = kot v oknu) / Sličic na sekundo (priporočeno 30) |
| `rgb_reverse` / `rgb_restore` | izklopljeno / vklop | Teci v drugo smer / Potem vrni staro osvetlitev |
| `rgb_skip` | [] | Naprave, ki sodelujejo: ✗ |
| `qt_smooth_scroll`, `qt_scroll_*`, `qt_row_height`, `qt_font_scale` | true, `row`, 30, 100 | Python (1.5.8): gladko drsenje, ustavi se na celih vrsticah, vrstic na korak koleščka, višina vrstice, velikost besedila |
| `qt_font` | `""` | Pisave – Pisava besedila (3.6.1) |
| `qt_font_title` | `""` | Pisave – Pisava naslovov (3.6.1) |
| `qt_font_list` | `""` | Pisave – Pisava seznamov (3.6.1) |
| `qt_font_mono` | `""` | Pisave – Pisava kode in tekočih števk (3.6.1) |
| `font_folders` | `[]` | Pisave – Lastne mape (3.6.1) |
| `font_web` | vklop | Pisave – Pokaži brezplačne pisave, ki jih je mogoče naložiti (3.6.1) |
| `font_shuffle` | `false` | Pisave – Naključno menjaj pisavo (3.6.6) |
| `font_shuffle_every` | `1` | Pisave – Menjaj vsakih (3.6.6) |
| `font_shuffle_unit` | `"days"` | Pisave – Enota (3.6.6) |
| `font_shuffle_from` | `"program"` | Pisave – Iz katerih pisav (3.6.6) |
| `font_shuffle_parts` | `"one"` | Pisave – Kaj se menja (3.6.6) |
| `font_shuffle_kinds` | `sans, serif, display, hand, mono, other` | Pisave – Katere vrste (3.6.6) |
| `font_shuffle_start` | `false` | Pisave – Tudi ob vsakem zagonu programa (3.6.6) |
| `font_shuffle_fair` | `true` | Pisave – Nobena dvakrat, dokler niso bile na vrsti vse (3.6.6) |
| `font_shuffle_tell` | `true` | Pisave – Na kratko povej, katera pisava je zdaj (3.6.6) |
| `font_favourites` | `[]` | Pisave – Priljubljene (3.6.6) |
| `font_sample` | `""` | Pisave – Vaše preizkusno besedilo (3.6.6) |
| `font_sample_size` | `22` | Pisave – Vaše preizkusno besedilo (px) (3.6.6) |
| `font_sample_list` | `false` | Pisave – Tudi na seznamu (3.6.6) |
| `qt_list_zoom`, `qt_ui_zoom`, `qt_nav_open` | 115, 100, true | Python (1.7.9): povečava seznamov in celotnega okna v odstotkih, meni z njunima imenoma |
| `qt_zoom_snap` | `true` | Koraki povečave se zaskočijo na cele vrstice (priporočeno) (3.0.5) |
| `qt_zoom_rows` | `1` | Vrstic več ali manj na korak povečave (priporočeno 1), 1–5 (3.0.5) |
| `review_top` | 8 | Pregled leta: Igre na razporedu (3–12) (Python, 1.9.8) |
| `review_ach_runs` | vklop | Pregled leta: Štej teke, ki samo odklepajo dosežke (Python, 1.9.8) |
| `review_names` | vklop | Pregled leta: Pokaži imena iger (tudi na shranjenih slikah) (Python, 1.9.8) |
| `review_humor` | vklop | Pregled leta: Priporočilno pismo s pomežikom (Python, 1.9.8) |
| `review_animate` | vklop | Pregled leta: Listi in žig se premikajo (Python, 1.9.8) |
| `review_remind` | vklop | Pregled leta: Okoli novega leta opozori nanj (Python, 1.9.8) |
| `review_steam` | vklop | Pregled leta: Stran s številkami Steam Replay. Ko odprete pregled leta, Steam vpraša za vaš Replay. Nič od tega se ne shrani. (2.6.8) |
| `review_steam_compare` | vklop | Pregled leta: Ob njih pokaži številke programa (2.6.8) |
| `review_steam_months` | vklop | Pregled leta: Ure na mesec, kot jih šteje Steam (2.6.8) |
| `review_steam_top` | 5 | Pregled leta: Najbolj igrane igre, kot jih šteje Steam (0–10) (2.6.8) |
| `review_steam_open` | `browser` | Pregled leta: Odpri stran samega Steama: `browser` = v brskalniku, `steam` = v Steamu (2.6.8) |
| `qt_scroll_style` / `qt_row_cache` | `direct` / vklop | Python: Občutek drsenja: `direct` = Začne takoj, konča nežno (priporočeno), `soft` = Začne in konča nežno / Narisane vrstice imej pripravljene (bolj gladko drsenje, priporočeno) (1.7.2) |
| `row_numbers` | vklop | Python: Oštevilči vrstice seznamov iger (samo vodilo pri drsenju, ne razvršča ničesar) (1.7.6) |
| `test_appid` | 480 | igra za gumb za preizkus |
| `account_confirm` / `account_show_login` / `account_allow_unsaved` | vklop / izklopljeno / izklopljeno | Vprašaj pred zamenjavo / Pokaži prijavna imena / Dovoli tudi račune brez zapomnjene prijave (Steam nato vpraša za geslo) |
| `account_after` | `none` (`same`, `last`) | Računi Steam – Po zamenjavi: `none` = Ne zaženi ničesar, `same` = Nadaljuj, kar je teklo prej, `last` = Zaženi, kar je v tem računu nazadnje teklo |
| `account_parts` | `lists, free, targets, library` | Ločeno za vsak račun: `lists` = Končane igre, `free` = Zgodovina brezplačnih paketov, `targets` = Nastavitve časa igranja in dosežkov, `library` = Izjeme in filtri knjižnice |
| `account_start_steam` / `account_silent` / `account_go_online` | vklop / vklop / vklop | Nato znova zaženi Steam / Zaženi Steam pomanjšan / Izklopi način brez povezave Steama za ta račun |
| `account_force_close` / `account_shutdown_seconds` / `account_login_seconds` / `account_backup_keep` | izklopljeno / 60 / 120 / 10 | Prisilno končaj Steam, če se ne zapre (shranjene igre v oblaku so lahko nepopolne) / Koliko sekund čakati, da se Steam zapre / Koliko sekund čakati na prijavo / Koliko varnostnih kopij obdržati (0 = vse) |
| `shots_show` | `all` | Posnetki zaslona: `all` = Vse slike, `local` = Samo nenaložene, `uploaded` = Samo naložene, `unlisted` = Samo tiste, ki manjkajo na Steamovem seznamu |
| `shots_sort` | `newest` | Posnetki zaslona – Vrstni red: `newest` = Najprej najnovejše, `oldest` = Najprej najstarejše, `largest` = Najprej največje, `smallest` = Najprej najmanjše |
| `shots_double` / `workshop_double` | `open` / `web` | Dvojni klik: `open` = Odprti, `folder` = Odpri mapo, `steam` = Steamov upravitelj posnetkov zaslona / `web` = Stran v Delavnici, `steam` = Odpri v Steamu, `folder` = Odpri mapo |
| `shots_thumb_size` / `shots_autoscan` / `shots_all_accounts` | `160` / vklop / izklopljeno | Širina predogleda v pikslih / Preberi ob odprtju strani / Pokaži vse račune Steam tega računalnika |
| `shots_export_kind` / `shots_export_readable` / `shots_export_folders` | `zip` / vklop / vklop | Izvozi: `zip` = Ena datoteka ZIP, `folder` = Mapa / Datoteke poimenuj po igri in datumu / Ena mapa na igro |
| `shots_add_date` / `shots_add_quality` / `shots_add_max_side` | `file` / `90` / `0` | Dodajanje slik: `file` = Uporabi datum datoteke, `now` = Uporabi današnji datum / Kakovost JPG v odstotkih / Najdaljša stranica v pikslih (0 = tako velika, kot dovoli Steam) |
| `shots_backup_dir` / `shots_backup_keep` | "" / `20` | Mapa varnostnih kopij / Koliko varnostnih kopij obdržati (0 = vse) |
| `workshop_show` / `workshop_titles` | `all` / vklop | Delavnica: `all` = Vsi predmeti, `outdated` = Samo s čakajočo posodobitvijo, `problems` = Samo s težavo, `orphan` = Samo igre, ki niso nameščene / Steam vprašaj za imena in najnovejše različice |
| `event_mode` | `remind` (`off`, `auto`) | Dogodki Steam – Kaj sme program: `off` = Ničesar, `remind` = Samo me opomni (v Steamu ne spremeni ničesar), `auto` = Sam pregleda vrsto in vzame brezplačne predmete |
| `event_queue_type` | `new` (`soon`, `releases`) | Dogodki Steam – Katera vrsta: `new` = Novo za vas, `soon` = Kmalu, `releases` = Vse nove izdaje |
| `event_queue` / `event_queue_always` / `event_sticker` / `event_desktop` / `event_phone` | vklop / izklopljeno / vklop / vklop / vklop | Dogodki Steam – Preglej vrsto za raziskovanje, ko razprodaja zanjo kaj da / Tudi brez razprodaje (ne da ničesar) / Vzemi brezplačno nalepko dneva, če jo razprodaja ima / Sporočilo na tem računalniku / Sporočilo na telefonu |
| `event_check_hours` / `event_start_hour` / `event_queues_max` / `event_item_seconds` / `event_days_before` / `event_last_days` | 6 / 0 / 3 / 5 / 1 / 2 | Dogodki Steam – Ur med dvema preverjanjema [1–48] / Ne pred to uro dneva (0–23) [0–23] / Največ vrst na dan [1–10] / Premor na igro v sekundah [1–60] / Napovej toliko dni prej (0 = samo ob začetku) [0–14] / Opozori toliko dni pred koncem (0 = nikoli) [0–14] |
| `event_notify` | `sale, open, ending, awards, nextfest` | Dogodki Steam – Obvesti me o: `sale` = Začetek velike razprodaje, `open` = Danes še odprti predmeti, `ending` = Konec razprodaje z odprtimi predmeti, `awards` = Steam Awards, `nextfest` = Next Fest z brezplačnimi demo različicami, `fest` = Tematski festivali |
| `gw_on` / `gw_on_time` / `gw_upcoming` / `gw_desktop` / `gw_phone` | vklop / vklop / vklop / vklop / vklop | Brezplačne igre v drugih trgovinah – Išči brezplačne igre v drugih trgovinah / Znova poglej kmalu po začetku napovedane igre / Pokaži tudi napovedane igre / Sporočilo na tem računalniku / Sporočilo na telefonu |
| `gw_stores` | `epic, gog, prime` | Brezplačne igre v drugih trgovinah – Trgovine: `epic` = Epic Games, `gog` = GOG, `prime` = Prime Gaming |
| `gw_tell` | `new` | Brezplačne igre v drugih trgovinah – Obvesti me o: `new` = nove brezplačne igre, `ending` = ponudbe, ki se kmalu končajo, `next` = napovedane igre |
| `gw_hours` / `gw_end_hours` | 6 / 6 | Brezplačne igre v drugih trgovinah – Poglej vsakih (ur) [1–168] / »Kmalu konec« od (ur pred koncem) [1–72] |
| `gw_prime_days` | 34 | Brezplačne igre v drugih trgovinah – Igre Prime obdrži na seznamu (dni) [7–120]. Amazon navede samo dan, ko se igra začne, nikoli konca. Po toliko dneh igra zapusti seznam; morda je še vedno na voljo. |
| `gw_extras` / `gw_hide_done` | izklopljeno / izklopljeno | Brezplačne igre v drugih trgovinah – Pokaži tudi brezplačne dodatke (DLC) / Skrij igre, ki jih že imam |
| `gw_country` | – | Brezplačne igre v drugih trgovinah – Država trgovine. Dve črki, določita valuto (DE = evro). |
| `cal_on` / `cal_on_time` / `cal_desktop` / `cal_phone` | vklop / vklop / vklop / vklop | Koledar izidov – Opazuj datume izida s seznama želja / Znova poglej kmalu po načrtovani uri izida / Sporočilo na tem računalniku / Sporočilo na telefonu |
| `cal_tell` | `soon, out, moved, dated` | Koledar izidov – Obvesti me o: `soon` = Izid je blizu, `out` = Je že izšla, `moved` = Datum je bil prestavljen, `dated` = Datum je bil objavljen |
| `cal_days_before` / `cal_days_first` / `cal_from_hour` | 1 / 0 / 9 | Koledar izidov – Opomni me toliko dni prej [1–60] / Dodatni opomnik, dni prej (0 = brez) [0–180] / Opomniki ne pred (ura) [0–23] |
| `cal_extras` / `cal_early` / `cal_rough` / `cal_undated` | vklop / vklop / vklop / vklop | Koledar izidov – Tudi DLC-ji, glasbene podlage in programska oprema / Tudi izidi v zgodnjem dostopu / Tudi igre samo z mesecem, četrtletjem ali letom / Tudi igre brez kakršnega koli datuma |
| `cal_hours` / `cal_past_days` | 12 / 30 | Koledar izidov – Poglej vsakih (ur) [1–168] / Izdane igre obdrži na seznamu (dni) [0–365] |
| `cal_view` | `month` | Koledar izidov – Koledar se odpre kot: `month` = Mesec, `list` = Seznam |
| `cal_week` | `auto` | Koledar izidov – Teden se začne v: `auto` = Kot v vašem sistemu, `monday` = ponedeljek, `sunday` = nedelja |
| `gn_on` | vklop | Novice vaših iger – Zbiraj novice mojih iger (3.2.4) |
| `gn_games` | `all` | Novice vaših iger – Preglej: `all` = vse igre v knjižnici / `played` = igre, ki sem jih igral/a / `recent` = igre zadnjih dveh tednov (3.2.4) |
| `gn_notify` | `star` | Novice vaših iger – Povej mi o novicah: `off` = nobene igre / `star` = iger z zvezdico / `recent` = iger zadnjih dveh tednov in z zvezdico / `played` = vseh iger, ki sem jih igral/a / `all` = vse igre (3.2.4) |
| `gn_tell` | `patch, news` | Novice vaših iger – Obvesti me o: `patch` = Popravki / `news` = Novice / `press` = Mediji (3.2.4) |
| `gn_hours_recent` | 6 | Novice vaših iger – Igre z zvezdico in igre zadnjih dveh tednov: vsakih (ur) [1–168] (3.2.4) |
| `gn_hours_played` | 24 | Novice vaših iger – Druge igre, ki sem jih igral/a: vsakih (ur) [1–720] (3.2.4) |
| `gn_hours_rest` | 168 | Novice vaših iger – Vse ostalo: vsakih (ur) [6–2160] (3.2.4) |
| `gn_most_hour` | 240 | Novice vaših iger – Največ vprašanj Steamu na uro [10–1200] (3.2.4) |
| `gn_pause` | 2 | Novice vaših iger – Premor med dvema vprašanjema (sekunde) [1–60] (3.2.4) |
| `gn_each` | 5 | Novice vaših iger – Najnovejših objav na igro [1–20] (3.2.4) |
| `gn_keep_days` | 90 | Novice vaših iger – Objave zapustijo seznam po (dnevih) [7–730] (3.2.4) |
| `gn_bundle` | 60 | Novice vaših iger – Novice zbiraj za eno sporočilo (minut, 0 = takoj) [0–1440] (3.2.4) |
| `gn_press` | izklopljeno | Novice vaših iger – Tudi članki medijev (3.2.4) |
| `gn_guess` | vklop | Novice vaših iger – Naslovi kot »Update 1.2« štejejo kot popravki, tudi brez Steamove oznake (3.2.4) |
| `gn_translate` | vklop | Novice vaših iger – Pokaži prevedeno besedilo, kjer obstaja (3.2.4) |
| `gn_open_reads` | vklop | Novice vaših iger – Odprtje objavo označi kot prebrano (3.2.4) |
| `gn_unread` | izklopljeno | Novice vaših iger – Začni samo z neprebranimi objavami (3.2.4) |
| `gn_view` | `all` | Novice vaših iger – Najprej pokaži: `all` = Vse / `patch` = Popravki / `news` = Novice / `press` = Mediji (3.2.4) |
| `gn_desktop` | vklop | Novice vaših iger – Sporočilo na tem računalniku (3.2.4) |
| `gn_phone` | vklop | Novice vaših iger – Sporočilo na telefonu (3.2.4) |
| `tripwire` / `tripwire_stall` / `tripwire_diff` | vklop / vklop / vklop | Alarmna žica – Nadzoruj čas igranja (priporočeno) / Obvesti me, ko Steam ne prišteva časa igranja / Obvesti me, ko program in Steam kažeta različne ure |
| `tripwire_minutes` | 120 | Alarmna žica – Minut brez novega časa igranja pred alarmom (30–1440, priporočeno 120) |
| `tripwire_diff_hours` | 3 | Alarmna žica – Dovoljena razlika v urah (0,5–100, priporočeno 3) |
| `tripwire_check_minutes` | 10 | Alarmna žica – Steam vprašaj vsakih … minut (5–120, priporočeno 10) |
| `tripwire_confirm` | 3 | Alarmna žica – Zaporednih preverjanj pred alarmom (1–20, priporočeno 3) |
| `tripwire_repeat_hours` | 24 | Alarmna žica – Na isto težavo me opomni po … urah (0 = nikoli, priporočeno 24) |
| `tripwire_learn` / `tripwire_recovered` / `tripwire_desktop` / `tripwire_phone` | vklop / vklop / vklop / vklop | Alarmna žica – Nauči se, kako pozno Steam običajno poroča, in po potrebi čakaj dlje (priporočeno) / Obvesti me tudi, ko je spet v redu / Sporočilo na tem računalniku / Sporočilo na telefonu |
| `tripwire_restart` | vklop | Alarmna žica – Igro, ki je Steam ne šteje več, končaj in znova zaženi (2.8.6) |
| `tripwire_catch_up` | vklop | Alarmna žica – Nadoknadi čas, ki manjka pri Steamu (2.8.6) |
| `tripwire_tries` | 2 | Alarmna žica – Poskusov na igro, preden program obupa (2.8.6) |
| `tripwire_done_minutes` | 30 | Alarmna žica – Končane igre: dovoljeno odstopanje v minutah (2.8.6) |
| `tripwire_ignore` | prazno | Alarmna žica – Teh iger nikoli ne preverjaj (AppID-ji, ločeni z vejicami) |
| `dice_state` | `any` | Kaj naj igram danes? – Katere igre (2.8.0): `any` = vse, `new` = nikoli zares igrane, `started` = zagnan, `forgotten` = pozabljene |
| `dice_players` | `any` | Kaj naj igram danes? – Kdo igra: `any` = ni pomembno, `solo` = sam/-a, `coop` = skupaj (sodelovanje), `couch` = na enem kavču, `multi` = več igralcev |
| `dice_installed` / `dice_genres` | `any` / `[]` | Kaj naj igram danes? – Nameščeno: `any`, `yes`, `no` / Žanr |
| `dice_time` / `dice_time_from` / `dice_reviews` | 0 / 0 / 0 | Kaj naj igram danes? – Končano v največ … urah [0–500] / Končano v najmanj … urah [0–500] / Vsaj … % pozitivnih ocen [0–100]; 0 = ni pomembno |
| `dice_count` | 1 | Kaj naj igram danes? – Iger na met [1–6] |
| `dice_weight` | `equal` | Kaj naj igram danes? – Pogosteje padejo: `equal` = vse enako, `new` = malo igrane, `reviews` = dobro ocenjene, `short` = hitro končane, `forgotten` = dolgo nedotaknjene |
| `dice_new_hours` / `dice_rest_days` / `dice_repeat` | 1 / 180 / 20 | Kaj naj igram danes? – »Nikoli zares igrano« do … ur [0–100] / »Pozabljeno« po … dneh brez igranja [1–3650] / Ne ponavljaj zadnjih … predlogov [0–500] |
| `dice_real` / `dice_free` / `dice_family` | vklop / vklop / vklop | Kaj naj igram danes? – Štej samo pravo igranje: odštej čas, ki ga je idlal ta program / Tudi brezplačne igre / Tudi igre družine Steam |
| `dice_apps` / `dice_tools` / `dice_demos` / `dice_other` / `dice_unknown` / `dice_animate` | izklopljeno / izklopljeno / izklopljeno / izklopljeno / izklopljeno / vklop | Kaj naj igram danes? – Tudi programi / Tudi orodja / Tudi demo različice / Tudi glasbene podlage in drugi dodatki / Tudi igre, katerih podatki manjkajo / Naj se kocka kotali |
| `chase_pace` / `chase_pace_hours` | `nonstop` / 12 | Računalo za dohitevanje – Mojih ur na dan (3.0.8): `nonstop` = noč in dan, `weeks` = kot zadnja dva tedna, `own` = lastno število [1–24] |
| `chase_lead` | 1 | Računalo za dohitevanje – Koliko ur naprej šteje kot prehitevanje |
| `chase_still` / `chase_same` / `chase_nonstop` | vklop / vklop / vklop | Računalo za dohitevanje – Pokaži te primere: Če neha / Če nadaljuje kot doslej / Če teče 24/7 |
| `chase_sort` | `hours` | Računalo za dohitevanje – Vrstni red: `hours` = najprej največ ur, `soon` = najprej najhitreje prehiteni |
| `chase_refresh_hours` | 12 | Računalo za dohitevanje – Javne profile znova preberi po … urah (0 = samo z gumbom) |
| `chase_game` / `chase_rivals` | 0 / `{}` | Računalo za dohitevanje – Poišči igro (AppID) / Igralec |
| `dice_conds` / `dice_match` | `[]` / `all` | Kaj naj igram danes? – Lastni pogoji / Igra ustreza, če izpolnjuje: `all` = vse pogoje, `any` = vsaj en pogoj |
| `dice_never` / `dice_last` | `[]` / `[]` | Kaj naj igram danes? – Nikoli predlagane (AppID-ji) / Ne ponavljaj zadnjih … predlogov (AppID-ji) |
| `awake_on` | vklop | Spanje računalnika – Računalnik naj ostane buden, dokler kaj teče (2.7.9) |
| `awake_parts` | `playtime, achievements, free, cards` | Spanje računalnika – Ostane buden za: `playtime` = Čas igranja, `achievements` = Dosežki, `free` = Brezplačni paketi, `cards` = Zbiranje kart |
| `awake_display` / `awake_paused` / `awake_standby` / `awake_battery` | izklopljeno / vklop / izklopljeno / izklopljeno | Spanje računalnika – Vklopljen naj ostane tudi zaslon / Tudi, dokler kaj samo čaka (lastna igra, urnik, internet, Steam) / Tudi, dokler samo čaka na nove igre / Tudi na baterijo |
| `awake_battery_min` | 30 | Spanje računalnika – Na baterijo samo do (odstotkov) [5–100] |
| `inv_on` | izklopljeno | Nevidno za prijatelje – Skrij me pred prijatelji, ko se igre idlajo (3.2.9) |
| `inv_status` | `invisible` | Nevidno za prijatelje – Stanje med idlanjem: `invisible` = Nevidno, klepet deluje naprej (priporočeno) / `offline` = Brez povezave, brez klepeta (3.2.9) |
| `inv_after` | `before` | Nevidno za prijatelje – Stanje potem: `before` = Kot prej (priporočeno) / `online` = Prek spleta / `away` = Odsotno / `busy` = Zasedeno / `nothing` = Ostani skrito (3.2.9) |
| `inv_parts` | `playtime, achievements, cards` | Nevidno za prijatelje – Skrij me med: `playtime` = Čas igranja / `achievements` = Dosežki / `cards` = Zbiranje kart (3.2.9) |
| `inv_paused` | vklop | Nevidno za prijatelje – Ostani skrito, ko so igre začasno ustavljene (3.2.9) |
| `inv_own` | izklopljeno | Nevidno za prijatelje – Pokaži me, ko igro igram jaz (3.2.9) |
| `inv_delay` | 60 | Nevidno za prijatelje – Vrni se po zadnji igri (sekund) [0–3600] (3.2.9) |
| `inv_respect` | vklop | Nevidno za prijatelje – Stanje pusti pri miru, če ga medtem spremenim (3.2.9) |
| `inv_strict` | izklopljeno | Nevidno za prijatelje – Igre zaženi šele, ko sem skrit/-a (3.2.9) |
| `inv_window` | izklopljeno | Nevidno za prijatelje – Samo ob določenih urah (3.2.9) |
| `inv_from` | 8 | Nevidno za prijatelje – Od (ura) [0–23] (3.2.9) |
| `inv_to` | 18 | Nevidno za prijatelje – Do (ura) [0–23] (3.2.9) |
| `inv_tell` | `trouble` | Nevidno za prijatelje – Sporočilo na računalniku in telefonu: `trouble` = Samo, če gre kaj narobe / `all` = Vsakič / `none` = Nikoli (3.2.9) |
| `after_action` | `none` | Spanje računalnika – Ko je vse končano: `none` = Ostane vklopljen, `sleep` = Spanje, `hibernate` = Mirovanje, `shutdown` = Zaustavitev |
| `after_parts` | `playtime, achievements, free, cards` | Spanje računalnika – To mora biti končano |
| `after_idle_minutes` / `after_countdown` / `after_snooze` | 10 / 120 / 30 | Spanje računalnika – Nikogar ob miški in tipkovnici (minut, 0 = ne preverjaj) [0–240] / Odštevanje za preklic (sekunde) [30–3600] / »Pozneje« počaka (minut) [5–480] |
| `after_schedule` / `after_respect` / `after_repeat` | izklopljeno / vklop / izklopljeno | Spanje računalnika – Konec ur urnika šteje kot končano / Počakaj, dokler drug program drži računalnik budnega (film, prenos) / Vsakič (sicer samo enkrat, nato spet ostane vklopljen) |
| `after_window` / `after_from` / `after_to` | izklopljeno / 22 / 7 | Spanje računalnika – Samo ob določenih urah / Od (ura) / Do (ura) |
| `after_desktop` / `after_phone` | vklop / vklop | Spanje računalnika – Sporočilo na tem računalniku / Sporočilo na telefonu |
| `cost_on` | vklop | Stroški elektrike – Pokaži stroške elektrike (3.0.9) |
| `cost_watts` | 60 | Stroški elektrike – Poraba računalnika med idlanjem (vati) [1–3000] (3.0.9) |
| `cost_price` / `cost_currency` | 0.373 / `EUR` | Stroški elektrike – Cena na kWh [0–10000] / Valuta (3.0.9) |
| `cost_anyway` | `never` | Stroški elektrike – Bi bil računalnik tako ali tako vklopljen?: `never` = Ne, teče samo zaradi idlanja, `hours` = Da, ob določenih urah, `always` = Da, vedno (3.0.9) |
| `cost_from` / `cost_to` | 8 / 23 | Stroški elektrike – Tako ali tako vklopljen od (ura) / Tako ali tako vklopljen do (ura) (3.0.9) |
| `cost_days` | `0, 1, 2, 3, 4, 5, 6` | Stroški elektrike – V teh dneh: `0` = pon, `1` = tor, `2` = sre, `3` = čet, `4` = pet, `5` = sob, `6` = ned (3.0.9) |
| `cost_extra_watts` | 5 | Stroški elektrike – Dodatna poraba idlanja, ko je računalnik tako ali tako vklopljen (vati) [0–1000] (3.0.9) |
| `cost_parts` | `playtime, achievements` | Stroški elektrike – Kaj šteje: `playtime` = Čas igranja, `achievements` = Dosežki (3.0.9) |
| `cost_main` | `month` | Stroški elektrike – Velika številka: `today` = Danes, `week` = Zadnjih 7 dni, `month` = Ta mesec, `year` = To leto, `all` = Vse zabeleženo (3.0.9) |
| `cost_night` | izklopljeno | Stroški elektrike – Druga cena ob določenih urah (nočna tarifa) (3.0.9) |
| `cost_night_price` / `cost_night_from` / `cost_night_to` | 0.3 / 22 / 6 | Stroški elektrike – Druga cena na kWh [0–10000] / Druga cena od (ura) / Druga cena do (ura) (3.0.9) |
| `net_watch` | vklop | Izpad interneta – Opazi, ko internet izpade (priporočeno) (2.5.1) |
| `net_check_minutes` | 1 | Izpad interneta – Vsakih … minut preveri, ali je internet na voljo (1–60, priporočeno 1) (2.5.1) |
| `net_compare` | vklop | Izpad interneta – Potem primerjaj s Steamom (priporočeno) (2.5.1) |
| `net_compare_minutes` | 120 | Izpad interneta – Steamu daj za poročanje toliko minut (30–720, priporočeno 120) (2.5.1) |
| `net_catch_up` | vklop | Izpad interneta – Nadoknadi manjkajoči čas igranja in dosežke (priporočeno) (2.5.1) |
| `net_min_minutes` | 2 | Izpad interneta – Sporoči samo izpade od toliko minut naprej (0–120, priporočeno 2) (2.5.1) |
| `net_note_back` | vklop | Izpad interneta – Povej mi, ko je internet spet na voljo (priporočeno) (2.5.1) |
| `net_note_result` | vklop | Izpad interneta – Povej mi, kaj je pokazala primerjava (priporočeno) (2.5.1) |
| `net_board` | vklop | Izpad interneta – Rezultat enkrat pokaži kot tablo v aplikaciji na telefonu (priporočeno) (2.5.1) |
| `net_desktop` | vklop | Izpad interneta – Sporočilo na tem računalniku (2.5.1) |
| `net_phone` | vklop | Izpad interneta – Sporočilo na telefonu (2.5.1) |
| `net_keep` | vklop | Izpad interneta – Vodi zgodovino izpadov interneta. Vsak izpad se zapiše v podatkovno zbirko predpomnilnika tega računalnika z začetkom, koncem in trajanjem ter z ugotovitvami primerjave s Steamom. Računalnik in telefon ga pokažeta pod »Internet in naslovi IP«. (2.8.5) |
| `net_keep_days` | 365 | Izpad interneta – Izpade hrani (dni). 0 = za vedno. Hrani se največ 5.000 najnovejših izpadov. (2.8.5) |
| `net_keep_short` | vklop | Izpad interneta – Zapiši tudi kratke izpade brez sporočila (2.8.5) |
| `net_public_ip` | vklop | Izpad interneta – Poišči naslov na internetu. Vpraša Cloudflare, s katerega naslova prihaja ta računalnik, in to samo, dokler kdo na računalniku ali telefonu gleda pregled. Nič drugega se ne pošlje. (2.8.5) |

## Knjižnica
| Ključ | Privzeto | Pomen |
|---|---|---|
| `include_games` / `include_free` / `include_apps` / `include_tools` / `include_extra` | vklop | kaj šteje kot knjižnica |
| `include_demos` | izklopljeno | Demo različice. Izklopljeno: nobena demo različica ne dobi časa igranja, ne glede na to, kako bi se zagnala. Kaj je demo različica, pove sam Steam, ne ime. (4.0.6) |
| `include_unclear` | izklopljeno | Naslovi, ki jih Steam ne prepozna. Steam ne pove, ali so to demo različice. Dokler je to izklopljeno, ne dobijo časa igranja. (4.0.6) |
| `extra_appids` | prazno | ročno dodani AppID-ji |
| `excluded` | igre z zaščito proti goljufanju | nikoli zagnane |
| `hidden_games` | `[]` | Skrite igre (AppID-ji) (3.2.2) |
| `hide_places` | `library, tools, files, phone` | Skrij v: `library` = Čas igranja in dosežki, `tools` = Statistika, poročila in orodja, `files` = Shranjene igre, posnetki zaslona in Delavnica, `phone` = Aplikaciji na telefonu, glas in UI (3.2.2) |
| `hide_running` | izklopljeno | Skrito igro pokaži, dokler teče (3.2.2) |
| `hide_alone` | izklopljeno | Skritih iger ne idlaj in jim ne odklepaj dosežkov (3.2.2) |
| `hide_sums` | vklop | Skrite igre štej v vsote in napredek (3.2.2) |
| `hide_note` | vklop | Pod seznamom pokaži, koliko iger je skritih (3.2.2) |
| `auto_refresh_minutes` | 3 | vnovično nalaganje knjižnice med tekom, 0 = izklopljeno |
| `watch_for_new_games` | vklop | pripravljenost namesto konca |
| `pic_library` / `pic_steam_lookup` / `pic_sgdb` | vklop / vklop / vklop | Slike iger – Na seznamu knjižnice pokaži slike / Sliko novejših iger poišči v Steamu / Vrzeli zapolni s SteamGridDB (1.6.8) |
| `sgdb_key` | prazno | Ključ SteamGridDB. Brezplačno: tam se prijavite s Steamom in ključ kopirajte s strani API. Shrani se šifrirano. |
| `pic_sgdb_style` | `any` | Slog slik SteamGridDB: `any` = Najbolje ocenjena, poljuben slog, `alternate` = Druga grafika, `blurred` = Zamegljeno ozadje, `white_logo` = Bel logotip, `material` = Ploska in preprosta, `no_logo` = Brez logotipa |
| `pic_sgdb_humor` / `pic_sgdb_nsfw` | izklopljeno / izklopljeno | Dovoli šaljive slike / Dovoli slike, označene za odrasle |
| `pic_retry_days` | 14 | Manjkajoče slike znova poišči po (dneh), 1–365 |
| `qt_pic_preload` / `qt_pic_prefetch` / `qt_pic_memory_mb` | vklop / vklop / 256 | Python: Po zagonu vse shranjene slike preberi v pomnilnik (priporočeno) / Manjkajoče slike vse knjižnice potiho prenesi iz Steama (priporočeno) / Pomnilnik za slike (MB, priporočeno 256), 8–8192 (1.7.2, 1.7.4) |
| `pic_store_lists` | vklop | Slike pokaži tudi v iskanju po trgovini in pri brezplačnih paketih (1.7.4) |
| `spic_on` / `spic_paused` | izklopljeno / izklopljeno | Slike celotne trgovine Steam / Začasno ustavili ste vi (1.7.4) |
| `spic_scope` | `store` | Katere slike: `store` = Vsa trgovina (najprej knjižnica in seznam želja), `library` = Samo moja knjižnica, `wishlist` = Samo moj seznam želja (1.7.4) |
| `spic_size` | `normal` | Velikost slik: `small` = Majhne, 231 x 87 (približno 12 KB vsaka), `normal` = Običajne, 460 x 215 (približno 42 KB vsaka, priporočeno), `large` = Velike, 920 x 430 (približno 95 KB vsaka) (1.7.4) |
| `spic_games` / `spic_dlc` / `spic_demos` / `spic_software` / `spic_other` / `spic_soon` | vklop / vklop / vklop / vklop / vklop / vklop | Slike iger / Slike DLC-jev / Slike demo različic / Slike programske opreme / Vse drugo (glasbene podlage, videi, modifikacije, strojna oprema) / Tudi, kar še ni izšlo (1.7.4) |
| `spic_min_reviews` | 0 | Samo igre z vsaj toliko ocenami (0 = vse) (1.7.4) |
| `spic_folder` | "" | Kje so te slike shranjene (1.7.4) |
| `spic_cap_gb` / `spic_min_free_gb` | 0 / 5 | Največ prostora za te slike (GB, 0 = brez omejitve) / Na pogonu vedno pusti toliko prostora (GB) (1.7.4) |
| `spic_parallel` / `spic_per_second` / `spic_mbit` | 6 / 20 / 0 | Slik hkrati (priporočeno 6) / Največ slik na sekundo (priporočeno 20, prizanaša Steamovim strežnikom) / Omejitev hitrosti (Mbit/s, 0 = brez) (1.7.4) |
| `spic_when` | `always` | Kdaj nalagati: `always` = Vedno, v ozadju (priporočeno), `idle` = Samo, ko program ne počne nič drugega, `window` = Samo ob določenih urah (1.7.4) |
| `spic_from_hour` / `spic_to_hour` | 22 / 7 | Od (ura, 0–23) / Do (ura, 0–23) (1.7.4) |
| `spic_pause_playing` / `spic_refresh_days` | vklop / 90 | Premor, medtem ko igram (priporočeno) / Spremenjene slike poišči po (dneh, 0 = nikoli) (1.7.4) |
| `family_enabled` / `include_family` / `family_show_all` / `family_owner_column` / `family_playtime` | vklop / vklop / vklop / vklop / vklop | Družina Steam (izposojene igre) (1.6.9) – Preberi družino Steam / Družina (izposojeno) / Naštej tudi izposojljive igre, ki jih še nisem igral/a / V knjižnici pokaži stolpec »Lastnik« / Preberi, kdo je kdaj igral katero igro |
| `family_idle` / `family_achievements` | izklopljeno / izklopljeno | Idlaj izposojene igre (čas igranja) / Odklepaj dosežke v izposojenih igrah |
| `family_quiet_days` | 14 | Igro pusti pri miru, če so jo drugi igrali v zadnjih … dneh (0 = izklopljeno) [0–365] |
| `family_min_copies` | 1 | Samo igre, ki jih ima družina vsaj …-krat [1–6] |
| `family_max_parallel` | 0 | Izposojenih iger hkrati (0 = brez dodatne omejitve) [0–32] |
| `family_guard_own_days` | 0 | Pusti pri miru tudi moje deljene igre, če so jih drugi igrali v zadnjih … dneh (0 = izklopljeno) [0–365] |
| `family_skip_members` | prazno | Nikoli ne idlaj iger teh ljudi (Imena ali SteamID64, ločeni z vejicami) |
| `family_refresh_hours` | 24 | Steam znova vprašaj po … urah [1–720] |

## Čas igranja
| Ključ | Privzeto | Pomen |
|---|---|---|
| `skip_above_hours` | 100 | ciljni čas igranja, 0 = brez cilja |
| `hours_per_game` | 12 | zgornja meja na tek, 0 = brez |
| `max_parallel` | 30 | iger hkrati (1–32) |
| `slot_share` | izklopljeno | Prosta mesta za dosežke uporabi za čas igranja |
| `slot_share_total` | 32 | Mesta za oba načina skupaj (1–32) |
| `slot_share_pick` | `most_left` | Katera igra naredi prostor: `most_left` = Najdlje od svojega cilja / `least_left` = Najbližja svojemu cilju / `newest` = Nazadnje zagnana / `longest_run` = Najdlje teče |
| `slot_share_same_game` | vklop | Če se čakajoča igra idla sama, uporabi svoje mesto |
| `playlist_active` | `""` | Kaj teče (2.0.8): `""` = Celotna knjižnica / `@paid` = Samo plačane igre / `@free` = Samo brezplačne igre / `@free_first` = Najprej brezplačne, nato plačane igre / `@paid_first` = Najprej plačane, nato brezplačne igre / `@touch` = Vsako igro igraj nekaj minut (3.0.3) / `id` = Igralni seznami |
| `playlists` | `[]` | Igralni seznami: `name`, `games` (≤ 32), `goal` = `endless` (dokler ne ustavite) / `total` (dokler nima vsaka igra X h) / `each` (X h na igro, nato ustavi) / `app` (cilj iz nastavitev), `hours`, `parallel` (Iger hkrati (0 = samodejno)), `order` = `list` (kot na tem seznamu) / `app` (kot je izbrano nad knjižnico), `excluded` (Poganjaj tudi igre s seznama izjem) |
| `playlist_paid` | `goal: app` | Samo plačane igre: `goal`, `hours`, `parallel`, `unsold` (Tudi igre, ki jih Steam ne prodaja več (cena ni znana)) |
| `playlist_split` | `goal: app` | Najprej brezplačne, nato plačane igre / Najprej plačane, nato brezplačne igre / Samo brezplačne igre: `goal`, `hours`, `parallel`, `fill` (Spodnja tabela naj uporabi mesta, ki jih zgornja pusti prazna), `unknown` (Igre brez cene), `family` (Igre, izposojene iz družine) = `free` / `paid` / `skip` (3.0.3) |
| `touch_minutes` | `5` | Vsako igro igraj nekaj minut: Minut na igro, 1–600 (3.0.3) |
| `touch_games` | `all` | Katere igre: `all` = Vse igre skupaj / `free_first` / `paid_first` / `free` / `paid` (3.0.3) |
| `touch_extra_minutes` | `1` | Dodatne minute, 0–30. Steam šteje cele minute in z majhno zamudo. Z majhno rezervo je cilj zagotovo dosežen. (3.0.3) |
| `touch_parallel` | `0` | Vsako igro igraj nekaj minut: Iger hkrati (0 = samodejno), 0–32 (3.0.3) |
| `run_save_restart` | `all` | Ko shranite, medtem ko tečejo igre: `all` = Ustavi vse igre, nato začni znova / `needed` = Znova zaženi samo igre, katerih čas se spremeni. Za nastavitve z gumbom Shrani. Čas, ko so igre tekle, v vsakem primeru šteje. (3.1.6) |
| `plan_active` | `""` | Kateri načrt teče: `id` (3.1.7) |
| `plans` | `[]` | Načrt je iz blokov, ki tečejo drug za drugim. Vsak blok pove, katere igre, kako dolgo in v kakšnem vrstnem redu. `name`, `blocks`: `games` = `all` / `paid` / `free` / `list:id`; `goal` = `hours` / `random` / `each` / `price` / `combo` / `beat` / `touch` / `list` / `endless`; `hours`, `cap`, `low`, `high`, `share`, `minutes`, `parallel`, `order`, `wait`, `remember` (3.1.7) |
| `list_start_tab` | `all` | Prvi seznam pogleda: `all` = Vsi / `open` = Odprti / `done` = Končano / `skipped` = Preskočeno (3.0.3) |
| `list_start_when` | `switch` | Kdaj naj se izbere: `switch` = Ob vsakem preklopu na pogled / `start` = Samo ob zagonu programa, nato si vsak pogled zapomni svoj seznam (3.0.3) |
| `list_start_playtime` | `""` | Prvi seznam pogleda – Čas igranja: `""` = Enako kot za vse poglede (3.0.3) |
| `list_start_achievements` | `""` | Prvi seznam pogleda – Dosežki: `""` = Enako kot za vse poglede / `checked` = Preverjeno (3.0.3) |
| `list_start_free` | `""` | Prvi seznam pogleda – Brezplačni paketi: `""` = Enako kot za vse poglede (3.0.3) |
| `slot_share_resume` | `first` | Začasno ustavljene igre nadaljujejo: `first` = prve, pred vsemi drugimi / `queue` = v običajnem vrstnem redu |
| `slot_share_batch` | 1 | Naredi prostor, ko čaka toliko iger |
| `slot_share_wait_minutes` | 60 | … ali po toliko minutah čakanja (0 = nikoli) |
| `slot_share_keep_minutes` | 5 | Ne ustavljaj iger, ki se končajo v (minutah) |
| `slot_share_min_run_minutes` | 0 | Vsaka igra naj teče vsaj (minut) |
| `slot_share_return_seconds` | 30 | Mesto vrni po (sekundah) |
| `slot_share_slow_minutes` | 30 | Odklepanje velja za počasno od (minut na igro) |
| `slot_share_slow_max` | 0 | Počasna odklepanja hkrati (0 = brez dodatne omejitve) |
| `playtime_order` | `least_left` | vrstni red |
| `target_mode` | `hours` | `hours`, `price`, `combo`, `beat` |
| `price_source` / `price_goal` / `price_max_hours` / `price_country` / `itad_key` | `regular` / 0.00 / 0 / `DE` / prazno | cilj cene na uro |
| `paid_on` | izklopljeno | Plačane cene – Zgodovino nakupov beri samodejno (3.3.0) |
| `paid_days` | 1 | Plačane cene – Znova preberi po (dneh) [1–30] (3.3.0) |
| `paid_else` | `regular` | Plačane cene – Igre brez znanega nakupa: `regular` = Uporabi običajno ceno v Steamu / `current` = Uporabi današnjo ceno v Steamu / `none` = Izpusti jih (3.3.0) |
| `paid_split` | `price` | Plačane cene – Več iger v enem nakupu: `price` = Razdeli po običajnih cenah / `even` = Razdeli enakomerno (3.3.0) |
| `paid_dlc` | izklopljeno | Plačane cene – DLC-je in glasbene podlage prištej k ceni njihove igre (3.3.0) |
| `paid_gifts` | vklop | Plačane cene – Darila za druge štej kot porabljeno (3.3.0) |
| `paid_ingame` | vklop | Plačane cene – Nakupe v igrah štej kot porabljeno (3.3.0) |
| `paid_guard` | vklop | Plačane cene – Zaščita vračila šteje od pravega dne nakupa (3.3.0) |
| `paid_tell` | `deadline, cheaper` | Plačane cene – Obvesti me o: `deadline` = Rok za vračilo se kmalu izteče / `cheaper` = Igra, ki jo še lahko vrnem, se je pocenila (3.3.0) |
| `paid_tell_days` | 2 | Plačane cene – Povej mi toliko dni pred rokom [1–13] (3.3.0) |
| `paid_cheaper` | 20 | Plačane cene – Povej mi od toliko odstotkov ceneje [1–90] (3.3.0) |
| `paid_desktop` | vklop | Plačane cene – Sporočilo na tem računalniku (3.3.0) |
| `paid_phone` | vklop | Plačane cene – Sporočilo na telefonu (3.3.0) |
| `beat_kind` / `beat_next_best` / `beat_factor` / `beat_extra_hours` / `beat_min_hours` / `beat_max_hours` / `beat_min_reports` / `beat_missing` | `main` / `true` / 100 / 0 / 0 / 0 / 1 / `skip` | čas prehoda kot cilj (1.6.4) |
| `igdb_client_id` / `igdb_client_secret` / `beat_column` / `beat_cache_days` | – / – / `true` / 30 | dostop do IGDB, stolpec v knjižnici, po koliko dneh se IGDB znova vpraša (1.6.4) |
| `refund_guard` / `refund_guard_days` / `refund_guard_hours` | vklop / 14 / 2.0 | zaščita vračila |
| `licence_check` / `licence_retry_days` | vklop / 7 | Izpusti igre brez licence / Steam znova vprašaj po (dnevih) [1–365] (1.7.5) |
| `dlc_check` | vklop | Izpusti dosežke DLC-jev, ki jih ni v računu (2.4.5) |
| `dlc_archived` | vklop | Izpusti tudi arhivirane dosežke (2.4.5) |
| `dlc_button` | vklop | Nad seznamom pokaži »Manjkajoči DLC-ji« (2.4.5) |
| `dlc_prices` | vklop | Poišči, koliko stanejo manjkajoči DLC-ji (2.4.5) |
| `dlc_retry_days` | 7 | Take igre znova preveri po (dnevih) (2.4.5) |
| `dlc_click_minutes` | 10 | Po odprtju DLC-ja v Steamu znova preveri čez (minut) (2.4.5) |
| `dlc_price_hours` | 24 | Cene manjkajočih DLC-jev hrani (ur) (2.4.5) |
| `achs_on` | vklop | Stran »Nabori« v oknu dosežkov (2.5.9) |
| `achs_run` | vklop | Samodejni tek se drži ciljev (2.5.9) |
| `achs_goal` | 100 | Cilj na nabor (%) (2.5.9) |
| `achs_goal_dlc` | 100 | Cilj na nabor DLC (%) (2.5.9) |
| `achs_pick` | common | Kateri pridejo pod 100 % prvi na vrsto: `common` = Najprej najpogostejši (priporočeno), `rare` = Najprej najredkejši, `order` = V vrstnem redu igre, `random` = Naključno (2.5.9) |
| `achs_sort` | steam | Vrstni red naborov: `steam` = Kot v Steamu, `name` = Po imenu, `least` = Najprej najmanjši napredek, `most` = Najprej največji napredek, `size` = Najprej največji nabor (2.5.9) |
| `achs_show` | vse | Nabori, prikazani na začetku: `all` = Vsi nabori, `open` = Še odprti, `done` = Na cilju, `closed` = Nedosegljivo (2.5.9) |
| `achs_single` | vklop | Tudi za igre z enim samim naborom (2.5.9) |
| `achs_column` | vklop | Stolpec »Nabor« na seznamu dosežkov (2.5.9) |
| `achs_english` | izklopljeno | Imena naborov v angleščini (2.5.9) |
| `pause_when_playing` / `pause_ignore` | vklop / prazno | premor, medtem ko igrate |
| `limit_watch` | vklop | Povej mi, ko igro zaženem jaz in so vsa mesta Steama zasedena (1.9.9) |
| `limit_watch_action` | `room` | Kaj se zgodi potem: `tell` = Samo povej mi / `room` = Povej mi, idlana igra pa naredi prostor |
| `limit_watch_pick` | `most_left` | Katera igra naredi prostor: `most_left` = Najdlje od svojega cilja / `least_left` = Najbližja svojemu cilju / `newest` = Nazadnje zagnana / `longest_run` = Najdlje teče |
| `limit_watch_total` | 32 | Šteje kot polno nad toliko igrami (1–32) |
| `limit_watch_seconds` | 5 | Preveri vsakih (sekund) |
| `limit_watch_after_seconds` | 0 | Šele, ko moja igra teče (sekund) |
| `limit_watch_repeat_minutes` | 0 | Opominjaj me vsakih (minut, 0 = enkrat na igro) |
| `limit_watch_desktop` | vklop | Obvestilo v tem računalniku |
| `limit_watch_phone` | vklop | Sporočilo v aplikaciji na telefonu |
| `limit_watch_room_default` | vklop | Enkratni preklop na `room` (2.1.7) je opravljen |
| `other_device_enabled` / `other_device_action` / `other_device_modes` | vklop / `pause` (`notify`) / `playtime, achievements, cards` | Igranje v drugi napravi |
| `other_device_check_seconds` / `other_device_resume_minutes` / `other_device_error_minutes` | 60 / 2 / 15 | Sekund med dvema preverjanjema / Minut čakanja po koncu igre / Nadaljuj po toliko minutah brez odgovora (0 = čakaj naprej) |
| `other_device_devices` / `other_device_profile` / `other_device_nonsteam` / `other_device_skip_devices` | vklop / vklop / izklopljeno / prazno | Vprašaj moje prijavljene naprave Steam (prijava v Steam) / Vprašaj profil Steam (spletni ključ API) / Štej tudi igre zunaj Steama (samo seznam naprav) / Naprave, ki ne štejejo |
| `rank_card` | vklop | Na strani s statistiko pokaži Lovca na mesta (1.9.5) |
| `rank_cards_first` | vklop | Nad Lovcem na mesta pokaži kartice s številkami (3.0.1) |
| `rank_view` | `all` | Odštevanje in cilji za: `all` = Vse / `paid` = Samo plačane igre / `known` = Steam šteje (2.4.9) |
| `rank_table` | vklop | Pokaži tabelo »vse / samo plačane igre« (2.4.9) |
| `rank_goal_mode` | `list` | Cilji: `list` = s seznama / `step` = vsakih toliko ur |
| `rank_goals` | `10000; 20000; 50000; 100000; 250000; 500000; 1000000` | Seznam ciljev. Ločeno s podpičji, 50k je v redu. Ime naredi iz cilja tekmeca: Prijatelj = 40k. Tekmeci štejejo v obeh načinih. |
| `rank_step_hours` | 2000 | Cilj vsakih … ur |
| `rank_step_rows` | 5 | Koliko jih pokazati |
| `rank_far_goal` | 100000 | Drugi cilj ob njem, v urah (0–100000000). Oddaljen cilj z lastnim odštevanjem, ob tistem za naslednji korak. 0 ga izklopi; ko je dosežen, izgine. |
| `rank_stripes` | `rows` | Senči seznam mest in ciljev: `rows` = vsako drugo vrstico / `columns` = vsak drugi stolpec / `both` = vrstice in stolpce / `off` = sploh ne (3.0.1) |
| `rank_clock` | `seconds` | Odštevanje: `seconds` = do sekunde / `minutes` = do minute / `days` = v dneh |
| `rank_titles` | vklop | Pokaži moj naziv |
| `rank_decimals` | 3 | Decimalke skupnega časa igranja (0–20). Za veliko številko na strani s statistiko in v aplikaciji na telefonu; majhne kartice ostanejo kratke. Steam sam šteje samo minute, vse natančnejše šteje program v živo. Njegova ura se konča pri nanosekundah: ps, fs in as pod njimi so čista predstava. |
| `rank_split` | vklop | Od 4 decimalk naprej razdeli na ure, minute, sekunde, milisekunde in tako naprej |
| `rank_live_rate` | 10 | Osvežitev na sekundo, ko je razdeljen (1–30) |
| `rank_days` | `total` | Pod skupnim časom igranja ga pretvori v dni: `total` = Dnevi z decimalko (730,4 dni) / `split` = Dnevi, ure, minute in sekunde / `off` = Izklopljeno |
| `rank_pace` | `auto` | Tempo: `auto` = samodejno / `measured` = izmerjen v programu / `two_weeks` = Steamova zadnja dva tedna / `plan` = najboljši primer (vsa mesta noč in dan) |
| `rank_window_days` | 7 | Meri za zadnjih … dni |
| `rank_min_hours` | 12 | Meritvi zaupaj po … urah |
| `rank_history_days` | 0 | Izmerjeno zgodovino hrani … dni. 0 = za vedno. Zgodovina je ena številka na uro, pozneje ena na dan. |
| `rank_count_free` | vklop | Štej brezplačne igre |
| `rank_count_apps` | vklop | Štej programe |
| `rank_count_tools` | vklop | Štej orodja (4.0.6) |
| `rank_count_family` | izklopljeno | Štej izposojene družinske igre |
| `rank_paid_unsold` | izklopljeno | Igre, ki se ne prodajajo več, štej kot plačane (2.4.9) |
| `rank_ladder` | izklopljeno | Steam Ladder vprašaj za moje mesto. Na steamladder.com pošlje vaš Steam ID in vaš ključ, nič drugega. Vse zgornje deluje tudi brez tega. (2.1.2) |
| `ladder_key` | `""` | Ključ Steam Ladder. Dobite ga iz svojega računa na steamladder.com. Shrani se šifrirano. |
| `rank_ladder_area` | `country` | Pokaži tekmece iz: `country` = moje države / `region` = moja regija (3.0.0) / `world` = vsega sveta |
| `rank_ladder_minutes` | 10 | Številke s Steam Ladder znova naloži vsakih … minut. 0 = samo z gumbom. (3.0.0) |
| `rank_ladder_rows` | 5 | Koliko tekmecev pokazati |
| `rank_ladder_patron` | izklopljeno | Podpiram Steam Ladder na Patreonu. Steam Ladder potem sam vsako uro posodobi vaš profil. Program tega ne sproži več, samo naloži številke. (4.0.7) |
| `rank_ladder_refresh` | vklop | Preden vprašaš, naj Steam Ladder znova prebere moj profil. Brez tega lahko vaše mesto temelji na starih urah. Največ vsake 4 ure. (2.9.2) |
| `rank_ladder_refresh_hours` | 4 | Moje ure naj se znova preberejo vsakih … ur. Ob stalnih časih, šteto od polnoči. 4 = ob 0, 4, 8, 12, 16 in 20. Če Steam Ladder zavrne, program poskusi znova vsako minuto. (3.0.0) |
| `rank_places` | vklop | Pokaži naslednja mesta, tudi daleč pod prvih 100 (2.9.2) |
| `rank_place_rows` | 5 | Koliko naslednjih mest pokazati (2.9.2) |
| `rank_place_step` | 0 | Koraki med mesti. 1 = vsako posamezno mesto. 0 = samodejno: okrogle številke, ki ustrezajo vašemu mestu. (2.9.2) |
| `rank_place_since` | `day` | Moje mesto primerjaj s: `day` = prejšnjim dnem, `week` = tednom prej, `month` = mesecem prej, `start` = čisto prvim pogledom (2.9.2) |
| `party_on` | vklop | Praznuj, ko skupni čas igranja doseže cilj (3.0.7) |
| `party_goals` | `20000` | Cilji za praznovanje. Ločite jih z ; in jim po želji dajte ime: 20k; Na pol poti = 50000 (3.0.7) |
| `party_source` | `own` | Praznuj: `own` = samo te cilje / `countdown` = cilje odštevanja / `both` = oboje (3.0.7) |
| `party_view` | `all` | Vsota, ki šteje: `all` = Vse / `paid` = Samo plačane igre / `known` = Steam šteje (3.0.7) |
| `party_late_days` | 7 | Zabavo nadoknadi do … dni pozneje. Za cilje, ki so bili preseženi, preden jih je program lahko praznoval. 0 = nikoli. (3.0.7) |
| `party_show` | `note` | Na računalniku: `note` = majhno obvestilo z gumbom / `open` = slika takoj, če je okno v ospredju / `off` = nič, samo vrstica v statistiki (3.0.7) |
| `party_animate` | vklop | Naj pade malo konfetov (3.0.7) |
| `party_wait_play` | vklop | Počakaj, dokler igram (3.0.7) |
| `party_quiet` | vklop | Počakaj med tihimi urami (3.0.7) |
| `party_quiet_from` | 22 | Tišina od (ura) (3.0.7) |
| `party_quiet_to` | 8 | Tišina do (ura) (3.0.7) |
| `party_phone` | vklop | Povej tudi aplikaciji na telefonu (3.0.7) |
| `party_humor` | vklop | En suhoparen stavek pod številko (3.0.7) |
| `party_pic_form` | `wide` | Oblika: `wide` = široko (1920 × 1080) / `square` = kvadratno (1080 × 1080) / `story` = pokončno (1080 × 1920) (3.0.7) |
| `party_pic_look` | `auto` | Barve: `auto` = kot okno / `dark` = temno / `light` = svetlo (3.0.7) |
| `party_pic_name` | – | Ime na sliki. Za sliko brez imena pustite prazno. (3.0.7) |
| `party_pic_date` | vklop | Datum na sliki (3.0.7) |
| `party_pic_days` | vklop | Dnevi brez premora na sliki (3.0.7) |
| `party_pic_games` | vklop | Število iger na sliki (3.0.7) |

## Dosežki
| Ključ | Privzeto | Pomen |
|---|---|---|
| `achievements_max_parallel` | 1 | iger hkrati |
| `achievements_max` | 0 | največ na igro, 0 = vsi |
| `achievements_delay_seconds` / `achievements_delay_max_seconds` | 0 / 0 | premor med dosežki |
| `achievements_natural` | izklopljeno | najprej pogosti |
| `ach_pace_mode` | `manual` | Vrstni red in premori: `manual` = Ročno (lasten premor v sekundah) / `global` = Iz svetovnih deležev odklepanja / `friend` = Kot v javnem profilu prijatelja |
| `ach_pace_basis` | `game` | Čas je podan kot `game` = ur na igro / `achievement` = povprečno minut na dosežek |
| `ach_pace_hours` | 10 | Ur za vse dosežke igre |
| `ach_pace_minutes` | 15 | Minut na dosežek (povprečno) |
| `ach_pace_even_share` | 25 | Delež enakomerno razporejenega časa (%) |
| `ach_pace_jitter` | 30 | Naključno odstopanje vsakega premora (± %) |
| `ach_pace_min_gap_seconds` | 20 | Najkrajši premor (sekund) |
| `ach_pace_max_gap_minutes` | 180 | Najdaljši premor (minut, 0 = brez omejitve) |
| `ach_pace_first_delay_minutes` | 5 | Čakanje pred prvim dosežkom (minut) |
| `ach_pace_friend` | – | Prijatelj (SteamID64, povezava do profila ali izbrano ime) |
| `ach_pace_friend_speed` | 1 | Hitrost (2 = dvakrat hitreje kot prijatelj) |
| `ach_pace_missing` | `global` | Dosežki, ki jih prijatelj nima: `global` = odkleni potem po svetovnem deležu / `blend` = odkleni vmes, kamor ustreza svetovni delež / `skip` = pusti zaklenjene |
| `ach_pace_fallback` | `global` | Ko profil za igro ne pokaže ničesar: `global` = uporabi svetovne deleže odklepanja / `skip` = igro pusti pri miru |
| `ach_pace_more` | – | Več profilov (ločenih z vejicami) (2.5.4) |
| `ach_pace_pick` | `first` | Pri več profilih: `first` = vzemi prvega, ki ustreza / `most` = vzemi tistega z največ dosežki (2.5.4) |
| `ach_pace_take` | `both` | Vzemi iz profila: `both` = vrstni red in premore / `order` = samo vrstni red (2.5.4) |
| `ach_pace_stretch` | `speed` | Trajanje igre: `speed` = kot v profilu, spremenjeno s hitrostjo / `total` = raztegni ali skrči na spodaj nastavljeni čas (2.5.4) |
| `ach_pace_min_cover` | 20 | Dosežki s časom odklepanja, ki jih mora imeti profil (%, 0 = poljubno) (2.5.4) |
| `ach_pace_max_bulk` | 50 | Preskoči profil, če jih je v enem trenutku prišlo več (%, 100 = nikoli) (2.5.4) |
| `ach_pace_keep_days` | 30 | Predloge hrani (dni, 0 = vsakič vprašaj Steam) (2.5.4) |
| `ach_pace_night` | izklopljeno | Ponoči ne odklepaj ničesar (2.5.4) |
| `ach_pace_night_from` | 23 | Tišina od (ura) (2.5.4) |
| `ach_pace_night_to` | 7 | Tišina do (ura) (2.5.4) |
| `ach_pace_night_spread` | 45 | Nadaljuj naključno do … minut po noči (2.5.4) |
| `ach_pace_games` | – | Lasten profil za to igro (2.5.4) |
| `ach_fast_*` | `effort`, 0, 0, 0 … | Najhitrejših 100 %: vrstni red (`effort`, `rarest`, `open`, `progress`, `hours`), največ odprtih dosežkov, najmanjši delež, najmanjši napredek, katere igre so izpuščene, utež redkih |
| `ach_rates_days`, `ach_scan_parallel`, `ach_scan_delay_ms` | 30, 4, 200 | Kako dolgo ostanejo svetovni deleži sveži, koliko iger se bere hkrati, premor med dvema zahtevama |
| `ach_guide_*` | `steam` | Iskanje vodnikov: stran (`steam`, `google`, `duckduckgo`, `bing`, `youtube`, `custom`), lasten naslov, dodatne besede, natančna fraza, vrstni red v Steamu |
| `ach_chart_*` | 90, `day`, `auto` | Grafikon: obdobje v dneh (0 = vse), stolpec na `day`/`week`/`month`/`year`, vir, logaritemska lestvica, tekoča vsota |
| `ach_count_library` | vklop | štej vsak dosežek v knjižnici |
| `ach_count_steam` | vklop | štej kot profil Steam (1.0.9) |
| `ach_table_on` | vklop | Na zavihku Dosežki pokaži tabelo »knjižnica, brezplačni paketi, ves Steam« (2.2.1) |
| `ach_table_games` | vklop | Stolpec s številom iger (2.2.1) |
| `ach_table_have` | vklop | Stolpec s tem, kar že imate (2.2.1) |
| `ach_table_gone` | izklopljeno | Štej tudi igre, ki niso več naprodaj (2.2.1) |
| `ach_table_only_games` | izklopljeno | »Vse igre na Steamu«: samo prave igre, brez demo različic in programske opreme (2.2.1) |
| `perfect_on` | `true` | Opazuj igre, ki so na 100 % (3.2.0) |
| `perfect_hours` | `12` | Poglej vsakih (ur) (1–168) (3.2.0) |
| `perfect_tell` | `["new", "gone"]` | Obvesti me o: `new` Dodani so bili novi dosežki / `gone` Dosežki so bili ponastavljeni / `back` Igra je spet na 100 % (3.2.0) |
| `perfect_min` | `1` | Sporoči od toliko novih dosežkov naprej (1–100) (3.2.0) |
| `perfect_again` | `"run"` | Kdaj način za dosežke odklene nove: `run` Ob naslednjem teku / `wait` Šele po nekaj dneh / `hand` Samo, ko to naročim (3.2.0) |
| `perfect_wait_days` | `7` | Počakaj toliko dni (1–90) (3.2.0) |
| `perfect_family` | `false` | Tudi igre, izposojene iz družine Steam (3.2.0) |
| `perfect_keep_days` | `365` | Igre, ki so spet na 100 %, obdrži na seznamu (dni) (0–3650) (3.2.0) |
| `perfect_desktop` | `true` | Sporočilo na tem računalniku (3.2.0) |
| `perfect_phone` | `true` | Sporočilo na telefonu (3.2.0) |
| `catalog_cache` | izklopljeno | v predpomnilnik shrani odgovore za vse aplikacije v Steamu, ne samo za vašo knjižnico (1.1.9) |
| `cache_dir` | prazno | lastna mapa za vse predpomnilnike; prazno = `<data folder>\cache` (1.1.9) |
| `log_dir` | prazno | lastna mapa za datoteke dnevnika; prazno = podatkovna mapa (1.8.3) |
| `move_compare` | `content` | kako se primerja preseljena kopija: `content` ali `size` (1.8.3) |
| `move_originals` | `delete` | izvirniki po selitvi: `delete` ali `keep` (1.8.3) |
| `connect_settings` | `old` | čigave nastavitve veljajo, ko se poveže stara mapa: `old` (mape) ali `new` (tega računalnika) (2.1.5) |
| `achievements_order` | `progress` | vrstni red |

## Brezplačni paketi
| Ključ | Privzeto | Pomen |
|---|---|---|
| `free_include_games` / `_demos` / `_dlc` / `_software` / `_soundtracks` / `_mods` | vklop/izklop/vklop/vklop/izklop/izklop | vrste |
| `free_only_achievements` / `free_only_trading_cards` | vklop / izklop | lastnosti |
| `free_skip_owned` / `free_owned_from_steam` / `free_precheck` / `free_skip_ignored` | vklop | preverjanja pred prevzemom |
| `free_only_wishlist` / `free_only_promos` | izklopljeno | zoženje izbora |
| `free_reload_search` / `free_reload_details` / `free_reload_auto_skips` / `free_reload_manual_skips` | vklop / vklop / vklop / izklopljeno | pogovorno okno 🔄 Znova naloži: kaj se izbriše (zadnja izbira se zapomni) |
| `free_window_limit` / `free_window_minutes` / `free_cooldown_minutes` | 30 / 90 / 91 | Steamova omejitev aktivacij |
| `free_random_checks` | 2 | naključni paketi, ki odločijo po zavrnitvi, 0 = dokler eden ne uspe |
| `free_request_delay` | 1.5 | sekunde med zahtevami |
| `free_include_playtests` / `free_playtest_request` | izklopljeno / izklopljeno | preizkusi (playtest) kot vrsta; zaprosi za dostop do zaprtih |
| `free_min_rating` / `free_min_reviews` / `free_keep_unrated` / `free_rating_from_base` | 0 / 0 / izklopljeno / vklop | najnižja ocena v %, najmanjše število ocen, obdrži naslove brez ocen, uporabi oceno osnovne igre |
| `free_tags_include` / `free_tags_exclude` / `free_tags_mode` | – / – / poljubno | želeni ID-ji oznak Steam / neželene; `any` ali `all` |
| `free_languages` / `free_languages_mode` / `free_language_audio` / `free_keep_unknown` | – / poljubno / izklopljeno / vklop | Steamove številke jezikov; `any` ali `all`, samo s polnim zvokom, obdrži naslove brez podatkov |
| `free_pause_when_playing` / `free_pause_resume_minutes` | vklop / 0 | začasno ustavi prevzemanje, medtem ko igrate; dodatne minute po zaprtju igre |
| `free_watch_hours` / `free_watch_claim` | 0 / vklop | čuvaj |
| `free_live` / `free_live_minutes` | vklop / 5 | beri Steamov seznam sprememb; minute med dvema pogledoma (1–1440) |
| `free_live_first` / `free_live_tell` | vse / vse | kaj gre na začetek / kaj se sporoči: `all`, `timed` (samo s končnim datumom), `off` |
| `free_live_claim` | izklopljeno | najdeno dodaj takoj, tudi ko Brezplačni paketi ne tečejo |
| `free_live_unreleased` / `free_live_recheck_hours` / `free_live_keep_days` | vklop / 6 / 30 | zapomni si pakete, ki še niso izšli; znova jih poglej vsakih … ur; najdbo pozabi po … dneh |
| `free_live_catalog` | vklop | spremenjene igre zapiši v katalog Steam (potrebuje `catalog_cache`) |
| `free_dlc` | vklop | Išči brezplačne DLC-je za vsako igro (2.4.6) |
| `free_dlc_own` | vklop | Tudi igre, ki jih že imate (2.4.6) |
| `free_dlc_first` | novo | Na začetek vrste: `new` = DLC-je pravkar dodanih iger, `all` = Vse brezplačne DLC-je, `off` = Ničesar, ohrani vrstni red seznama (2.4.6) |
| `free_dlc_claim` | novo | Dodaj brez »Zaženi«: `new` = Takoj, ko je bila njihova igra dodana, `all` = Vse, `off` = Nikoli, samo dokler tečejo Brezplačni paketi (2.4.6) |
| `free_dlc_always` | vklop | Tudi če so DLC-ji zgoraj izklopljeni (2.4.6) |
| `free_dlc_steam` | izklopljeno | V Steamu odpri DLC-je, ki jih lahko doda samo Steam sam (2.4.6) |
| `free_dlc_tell` | vklop | Povej mi, ko so kateri najdeni (2.4.6) |
| `free_dlc_days` | 14 | Igro znova poglej po (dnevih) (2.4.6) |
| `free_dlc_pause_ms` | 1000 | Premor med dvema vprašanjema (ms) (2.4.6) |
| `pipeline_loop` | vklop | neskončna zanka: naslednji paketi po premoru (drugi koraki zaporedja so bili odstranjeni v 1.0.5) |

## Orodja
| Ključ | Privzeto | Pomen |
|---|---|---|
| `cards_parallel` / `cards_check_minutes` | 4 / 20 | zbirateljske karte |
| `cards_order` | fewest_drops | Vrstni red: `fewest_drops` najprej najmanj preostalih kart, `most_drops` najprej največ preostalih kart, `least_played` najprej najmanj igrano, `most_played` najprej največ igrano, `name` po imenu, `appid` po AppID, `random` naključno (1.6.1) |
| `cards_warmup_hours` / `cards_warmup_parallel` | 0 / 20 | Ogrevanje: najprej skupaj poganjaj igre pod toliko urami (0 = izklopljeno) / Iger hkrati med ogrevanjem (1.6.1) |
| `cards_mode` | `sweep` | Zbirateljske karte – Kako: `sweep` = V enem obhodu (priporočeno) / `all` = Vse hkrati / `own` = Moje številke (3.0.4) |
| `cards_sweep_hours` | 3.0 | Zbirateljske karte – Ure, ki jih igra najprej potrebuje (3.0.4) |
| `cards_quick_minutes` | 5 | Zbirateljske karte – Nove karte išči vsakih (minut) (3.0.4) |
| `cards_skip_hours` | 6.0 | Zbirateljske karte – Ur brez karte, preden pridejo na vrsto druge (3.0.4) |
| `cards_hold_others` | vklop | Zbirateljske karte – Medtem začasno ustavi čas igranja in dosežke (3.0.4) |
| `cards_tell` | `card` | Zbirateljske karte – Sporočilo na telefon: `card` = za vsako karto / `game` = za vsako končano igro / `end` = šele, ko je vse končano / `off` = nikoli (3.0.4) |
| `cw_on` | izklopljeno | Čuvaj kart – Samodejno išči odprte zbirateljske karte (3.3.1) |
| `cw_hours` | 12 | Čuvaj kart – Poglej vsakih (ur) [1–168] (3.3.1) |
| `cw_do` | `start` | Čuvaj kart – Ko so karte odprte: `start` = Zberi jih / `tell` = Samo povej mi (3.3.1) |
| `cw_which` | `all` | Čuvaj kart – Katere karte štejejo: `all` = Vse odprte karte / `new` = Samo karte, dodane od zadnjega pogleda (3.3.1) |
| `cw_only` | izklopljeno | Čuvaj kart – Zbiraj samo iz iger z novimi kartami (3.3.1) |
| `cw_min` | 1 | Čuvaj kart – Začni šele pri toliko odprtih kartah [1–100] (3.3.1) |
| `cw_busy` | `now` | Čuvaj kart – Če teče čas igranja ali dosežki: `now` = Karte vseeno zaženi / `wait` = Počakaj, da končajo (3.3.1) |
| `cw_refund` | vklop | Čuvaj kart – Pusti pri miru igre, za katere še lahko dobite denar nazaj (3.3.1) |
| `cw_desktop` | vklop | Čuvaj kart – Sporočilo na tem računalniku (3.3.1) |
| `cw_phone` | vklop | Čuvaj kart – Sporočilo na telefonu (3.3.1) |
| `market_sell_enabled` | izklopljeno | Dovoli prodajo (vedno s predogledom in vprašanjem) (1.6.1) |
| `market_strategy` | najnižja | Cenovno pravilo: `lowest` enako kot najcenejša ponudba, `undercut` tik pod najcenejšo ponudbo, `median` mediana zadnjih prodaj, `higher` višje od ponudbe in mediane (1.6.1) |
| `market_undercut` | 1 | Spodbij ceno za (centov) (1.6.1) |
| `market_adjust_percent` | 0 | Ceno zvišaj ali znižaj (%) (1.6.1) |
| `market_min_price` | 0.05 | Najnižja cena, ki jo plača kupec (1.6.1) |
| `market_review_above` | 2 | Nad to ceno samo po eno (0 = izklopljeno) (1.6.1) |
| `market_keep_copies` | 1 | Izvodi posameznega predmeta, ki ostanejo (1.6.1) |
| `market_keep_foil` | vklop | Nikoli ne prodaj bleščečih kart (1.6.1) |
| `market_kinds` | karta | »Predlagaj« izbere: `card` Karta, `foil` Bleščeča karta, `booster` Paket kart, `background` Ozadje, `emoticon` Čustveni simbol, `gems` Dragulji, `other` Drugo (1.6.1) |
| `market_exclude` | "" | Nikoli ne prodaj predmetov teh iger (AppID-ji) (1.6.1) |
| `market_daily_items` | 50 | Največ kosov na dan (0 = brez omejitve) (1.6.1) |
| `market_daily_value` | 0 | Največji znesek na dan (0 = brez omejitve) (1.6.1) |
| `market_price_pause` | 4 | Premor med cenami (sekunde) (1.6.1) |
| `market_sell_pause` | 10 | Premor med prodajami (sekunde) (1.6.1) |
| `market_sell_block` | 0 | Daljši premor po toliko predmetih (0 = nikoli) (3.2.5) |
| `market_sell_rest` | 5 | Trajanje tega premora (minute) (3.2.5) |
| `market_sell_waiting` | 0 | Počakaj, dokler je toliko ponudb nepotrjenih (0 = ne preverjaj) (3.2.5) |
| `market_sell_order` | `list` | Vrstni red prodaje: `list` = kot na seznamu, `dear` = najprej najdražji, `cheap` = najprej najcenejši, `game` = igro za igro (3.2.5) |
| `market_backoff_minutes` | 5 | Po »preveč zahtev« počakaj (minut) (1.6.1) |
| `market_price_hours` | 12 | Ceno uporabljaj (ur) (1.6.1) |
| `market_currency` | 3 | Valuta, dokler denarnica ni znana (1.6.1) |
| `market_destroy_enabled` | izklopljeno | Dovoli dragulje, značke in pakete kart (ni mogoče razveljaviti) (1.6.1) |
| `market_orders_with_prices` | izklopljeno | »Pridobi cene« vpraša tudi za najvišje nakupno naročilo (1.8.9) |
| `market_order_min_percent` | 70 | Nakupnemu naročilu prodaj šele od tega deleža najcenejše ponudbe (%, 0 = vedno) (1.8.9) |
| `market_order_levels` | 1 | Koliko cenovnih stopenj nakupnih naročil se uporabi (1.8.9) |
| `market_reprice_raise` | vklop | Nove cene so lahko tudi višje (1.8.9) |
| `market_reprice_max_drop` | 50 | Cene nikoli ne znižaj za več kot (%) (1.8.9) |
| `market_reprice_min_change` | 1 | Manjše spremembe cen pusti pri miru (centi) (1.8.9) |
| `market_reprice_min_days` | 0 | Samo ponudbe, stare vsaj toliko dni (1.8.9) |
| `market_booster_keep` | 0 | Paketi kart posamezne igre, ki ostanejo zaprti (1.8.9) |
| `market_booster_gems_keep` | 0 | Dragulji, ki ostanejo (1.8.9) |
| `market_booster_untradable` | izklopljeno | Uporabi tudi dragulje, zaradi katerih je paket nezamenljiv (1.8.9) |
| `market_booster_max` | 10 | Največ izdelanih paketov kart naenkrat (0 = brez omejitve) (1.8.9) |
| `market_trade_bot` | vklop | Pokaži manjkajoče karte pri botu za menjavo (SteamCardExchange) (1.9.1) |
| `market_trade_filter` | vse | Seznam značk pokaže: `all` vse značke, `some` samo s kartami pri botu za menjavo, `complete` samo, če ima bot za menjavo vse manjkajoče karte (1.9.1) |
| `market_trade_max_missing` | 0 | S tem filtrom: največ manjkajočih kart (0 = poljubno) (1.9.1) |
| `market_trade_max_credits` | 0 | S tem filtrom: največ dobroimetja na karto (0 = poljubno) (1.9.1) |
| `market_trade_auto` | izklopljeno | Ob vsakem nalaganju značk vprašaj bota za menjavo (1.9.1) |
| `market_trade_details` | vklop | »Manjkajoče karte« prebere tudi stran te igre pri botu za menjavo (1.9.1) |
| `market_trade_hours` | 6 | Zalogo bota za menjavo uporabljaj (ur) (1.9.1) |
| `inventory_filter` | {} | Filter (1.9.3) |
| `inventory_protect` | [] | Zaščiti / sprosti (1.9.3) |
| `inventory_kinds` | card, foil, booster, background, emoticon, other | »Prodaj vse« vključuje (1.9.3) |
| `inventory_keep_copies` | 0 | Izvodi posameznega predmeta, ki ostanejo (1.9.3) |
| `inventory_keep_foil` | izklopljeno | Nikoli ne prodaj bleščečih kart (1.9.3) |
| `inventory_min_price` | 0.03 | Najnižja cena, ki jo plača kupec (1.9.3) |
| `inventory_review_above` | 2.0 | Nad to ceno samo po eno (0 = izklopljeno) (1.9.3) |
| `inventory_daily_items` | 0 | Največ kosov na dan (0 = brez omejitve) (1.9.3) |
| `inventory_daily_value` | 0.0 | Največji znesek na dan (0 = brez omejitve) (1.9.3) |
| `inventory_fresh_hours` | 6 | Pred prodajo znova vprašaj za cene, starejše od (ur) (1.9.3) |
| `inventory_autoload` | vklop | Inventar naloži, ko se odpre ta stran (1.9.3) |
| `inventory_autoprice` | izklopljeno | Cene pridobi takoj po nalaganju (1.9.3) |
| `inventory_skip_games` | "" | Ne naloži inventarjev teh iger (AppID-ji) (1.9.3) |
| `inventory_load_pause` | 3.0 | Premor med dvema inventarjema (sekunde) (1.9.3) |
| `inventory_double` | market | Dvojni klik (1.9.3) |
| `inventory_columns` | name, game, kind, count, net, total, state | Stolpci (1.9.3) |
| `inventory_old_prices` | vklop | Stare cene (sive) kaži naprej, dokler ni novih (2.3.8) |
| `inventory_worth` | vklop | Enkrat na dan zapiši, koliko je vreden inventar (2.3.8) |
| `inventory_history_auto` | izklopljeno | Zgodovino cen naloži skupaj s cenami (še eno vprašanje na predmet) (2.3.8) |
| `inventory_update_days` | 1 | Moji predmeti (vsebina in cene) (2.4.4) |
| `inventory_history_hours` | 168 | Za zgodovino cen znova vprašaj po (urah) (2.3.8) |
| `inventory_history_days` | 0 | Dni zgodovine za posamezni predmet (0 = vse) (2.3.8) |
| `inventory_log_keep` | izklopljeno | Kako dolgo hraniti (2.4.0) |
| `inventory_log_own_days` | 60 | Lastno število dni (starejši vnosi se izbrišejo) (2.4.0) |
| `inventory_log_counts` | vklop | Zapiši, ko se spremeni število kosov (2.4.0) |
| `inventory_log_prices` | vklop | Zapiši, ko se spremeni cena (2.4.0) |
| `inventory_log_step` | sprememba | Kako natančno slediti cenam (2.4.0) |
| `inventory_log_auto_hours` | 24 | Inventar preberi samodejno vsakih … ur (0 = samo, ko pritisnete Naloži) (2.4.0) |
| `inventory_log_auto_prices` | izklopljeno | Takrat vprašaj tudi za cene (eno vprašanje na predmet) (2.4.0) |
| `inventory_log_items` | {} | Ta predmet hrani (2.4.0) |
| `wishlist_check_hours` / `wishlist_min_discount` / `wishlist_max_price` / `wishlist_country` | 0 / 50 / 0 / auto | alarm za ponudbe |
| `wp_scope` | `all` | Seznam želja in alarm za ponudbe – Obvesti me o: `all` = vseh igrah s seznama želja / `own` = samo o igrah z lastno želeno ceno (3.3.3) |
| `wp_low` | `off` | Seznam želja in alarm za ponudbe – Vse igre: tudi pri najnižji ceni: `off` = ne / `match` = ko je dosežena / `new` = samo, ko je cena še nižja (3.3.3) |
| `wp_ends` | 0 | Seznam želja in alarm za ponudbe – Opomni me … ur, preden se ponudba konča (0 = ne) [0–168] (3.3.3) |
| `wp_desktop` | vklop | Seznam želja in alarm za ponudbe – Sporočilo na tem računalniku (3.3.3) |
| `wp_phone` | vklop | Seznam želja in alarm za ponudbe – Sporočilo na telefonu (3.3.3) |
| `savegame_dir` / `savegame_keep` | mapa s podatki / 10 | shranjene igre |
| `asv_on` | izklopljeno | Shranjene igre varnostno kopiraj samodejno – Varnostno kopiraj po igranju (3.3.4) |
| `asv_keep` | 5 | Shranjene igre varnostno kopiraj samodejno – Samodejnih varnostnih kopij na igro (0 = vse) [0–999] (3.3.4) |
| `asv_scope` | `all` | Shranjene igre varnostno kopiraj samodejno – Katere igre: `all` = Vse, ki jih igram / `only` = Samo tiste na seznamu / `except` = Vse razen tistih na seznamu (3.3.4) |
| `asv_games` | `[]` | Shranjene igre varnostno kopiraj samodejno – Seznam iger (AppID-ji) (3.3.4) |
| `asv_wait` | 20 | Shranjene igre varnostno kopiraj samodejno – Sekund čakanja po koncu igre [5–600] (3.3.4) |
| `asv_start` | izklopljeno | Shranjene igre varnostno kopiraj samodejno – Varnostno kopiraj tudi ob začetku igre (3.3.4) |
| `asv_every` | 0 | Shranjene igre varnostno kopiraj samodejno – Tudi med igranjem, vsakih … minut (0 = ne) [0–240] (3.3.4) |
| `asv_min` | 0 | Shranjene igre varnostno kopiraj samodejno – Šele po vsaj … minutah igranja [0–120] (3.3.4) |
| `asv_days` | 0 | Shranjene igre varnostno kopiraj samodejno – Samodejne varnostne kopije izbriši po … dneh (0 = nikoli) [0–3650] (3.3.4) |
| `asv_max_mb` | 500 | Shranjene igre varnostno kopiraj samodejno – Izpusti igre s shranjenimi igrami nad … MB [1–100000] (3.3.4) |
| `asv_total_mb` | 0 | Shranjene igre varnostno kopiraj samodejno – Prostor za vse samodejne varnostne kopije skupaj v MB (0 = brez omejitve) [0–10000000] (3.3.4) |
| `asv_tell` | `trouble` | Shranjene igre varnostno kopiraj samodejno – Sporočila o samodejnih varnostnih kopijah: `trouble` = Samo, če je šlo kaj narobe / `all` = Po vsaki varnostni kopiji / `none` = Nikoli (3.3.4) |
| `asv_desktop` | vklop | Shranjene igre varnostno kopiraj samodejno – Sporočilo na tem računalniku (3.3.4) |
| `asv_phone` | vklop | Shranjene igre varnostno kopiraj samodejno – Sporočilo na telefonu (3.3.4) |
| `lv_on` | izklopljeno | Raven Steam – Redno preverjaj mojo raven (3.3.5) |
| `lv_hours` | 12 | Raven Steam – Poglej vsakih (ur) [1–168] (3.3.5) |
| `lv_goal` | `next` | Raven Steam – Cilj: `next` = Naslednja raven / `ten` = Naslednja polna desetica (nova vitrina) / `own` = Moja lastna raven (3.3.5) |
| `lv_own` | 100 | Raven Steam – Moj cilj: raven [1–5000] (3.3.5) |
| `lv_badge` | 5 | Raven Steam – Značke izdelaj do te ravni [1–5] (3.3.5) |
| `lv_foil` | izklopljeno | Raven Steam – Tudi bleščeče značke (drago) (3.3.5) |
| `lv_skip_drops` | vklop | Raven Steam – Izpusti igre, ki še brezplačno delijo karte (3.3.5) |
| `lv_step` | 0 | Raven Steam – Največ za eno raven značke (0 = brez omejitve) [0–1000] (3.3.5) |
| `lv_budget` | 0 | Raven Steam – Največ skupaj (0 = brez omejitve) [0–100000] (3.3.5) |
| `lv_sets` | 10 | Raven Steam – Izračunaj toliko naborov naenkrat [1–200] (3.3.5) |
| `lv_tell` | `up` | Raven Steam – Obvesti me: `up` = Ob vsaki novi ravni / `goal` = Samo, ko je dosežen moj lastni cilj / `none` = Nikoli (3.3.5) |
| `lv_desktop` | vklop | Raven Steam – Sporočilo na tem računalniku (3.3.5) |
| `lv_phone` | vklop | Raven Steam – Sporočilo na telefonu (3.3.5) |
| `sc_on` | izklopljeno | Preverjanje Steama – Redno preverjaj Steam (3.3.7) |
| `sc_tell` | `changed` | Preverjanje Steama – Obvesti me o: `changed` = Samo, ko je Steam kaj spremenil / `all` = Tudi pri potekli prijavi, napačnem ključu ali motnji / `none` = Nikoli (3.3.7) |
| `sc_hours` | 24 | Preverjanje Steama – Poglej vsakih (ur) [1–336] (3.3.7) |
| `sc_sure` | 2 | Preverjanje Steama – Sporoči šele po toliko zaporednih pogledih [1–5] (3.3.7) |
| `sc_well` | vklop | Preverjanje Steama – Sporoči tudi, ko spet deluje (3.3.7) |
| `sc_pause` | 1 | Preverjanje Steama – Premor med dvema vprašanjema (sekund) [0.5–30] (3.3.7) |
| `sc_slow` | 10 | Preverjanje Steama – Odgovor velja za počasnega od (sekund, 0 = nikoli) [0–60] (3.3.7) |
| `sc_probes` | `all` | Preverjanje Steama – Kaj vprašati Steam: `price` = Cene v trgovini / `dlcs` = DLC-ji igre (3.4.9) / `details` = Podrobnosti ene igre / `page` = Stran igre v trgovini / `search` = Iskanje brezplačnih iger / `tags` = Imena oznak / `rare` = Kako redki so dosežki / `sets` = Seznam dosežkov z nabori / `news` = Novice igre / `players` = Koliko ljudi igra igro (3.5.2) / `mods` = Različice modifikacij iz Delavnice (3.5.9) / `servers` = Seznam Steamovih strežnikov / `market` = Cene na tržnici / `library` = Vaše igre in njihove ure / `counts` = Vaši dosežki po igrah / `trophies` = Kako redki so vaši dosežki (3.4.3) / `level` = Vaša raven in značke / `profile` = Vaš profil / `wishes` = Vaš seznam želja / `friends` = Vaš seznam prijateljev / `owned` = Kaj ima vaš račun / `licences` = Vaše licence / `history` = Vaša zgodovina nakupov / `cloud` = Datoteke v Steam Cloud (3.5.3) / `badges` = Vaša stran z značkami in kartami / `inventory` = Vaš inventar / `wallet` = Valuta in provizije vaše denarnice / `listings` = Vaše ponudbe na tržnici / `boosters` = Stran za izdelavo paketov kart / `family` = Vaša družina Steam / `devices` = Naprave, prijavljene v Steam (3.3.7) |
| `sc_desktop` | vklop | Preverjanje Steama – Sporočilo na tem računalniku (3.3.7) |
| `sc_phone` | vklop | Preverjanje Steama – Sporočilo na telefonu (3.3.7) |
| `ssg_on` | izklopljeno | Posnetke zaslona kopiraj samodejno – Nove posnetke zaslona kopiraj samodejno (3.3.8) |
| `ssg_dir` | `""` | Posnetke zaslona kopiraj samodejno – Mapa za kopije. Prazno = »Steam-Screenshots« v vaših slikah. Če izberete mapo, ki jo usklajuje vaš oblak, na primer Proton Drive ali OneDrive, slike tja pridejo same. (3.3.8) |
| `ssg_layout` | `game` | Posnetke zaslona kopiraj samodejno – Kako so kopije razvrščene: `game` = Ena mapa na igro / `game_year` = Igra, nato leto / `year_game` = Leto, nato igra / `month` = Ena mapa na mesec / `flat` = Vse v eni mapi (3.3.8) |
| `ssg_scope` | `all` | Posnetke zaslona kopiraj samodejno – Katere igre: `all` = Vse, ki jih igram / `only` = Samo tiste na seznamu / `except` = Vse razen tistih na seznamu (3.3.8) |
| `ssg_games` | `[]` | Posnetke zaslona kopiraj samodejno – Seznam iger (AppID-ji) (3.3.8) |
| `ssg_play` | vklop | Posnetke zaslona kopiraj samodejno – Poglej, ko neham igrati igro (3.3.8) |
| `ssg_wait` | 10 | Posnetke zaslona kopiraj samodejno – Sekund čakanja po koncu igre [5–600] (3.3.8) |
| `ssg_every` | 60 | Posnetke zaslona kopiraj samodejno – Poglej tudi vsakih … minut (0 = ne) [0–1440] (3.3.8) |
| `ssg_start` | vklop | Posnetke zaslona kopiraj samodejno – Poglej tudi po zagonu programa (3.3.8) |
| `ssg_past` | vklop | Posnetke zaslona kopiraj samodejno – Kopiraj tudi starejše slike (3.3.8) |
| `ssg_readable` | vklop | Posnetke zaslona kopiraj samodejno – Datoteke poimenuj po igri in datumu (3.3.8) |
| `ssg_hidden` | izklopljeno | Posnetke zaslona kopiraj samodejno – Kopiraj tudi slike skritih iger (3.3.8) |
| `ssg_accounts` | izklopljeno | Posnetke zaslona kopiraj samodejno – Slike vseh računov Steam v tem računalniku (3.3.8) |
| `ssg_free_mb` | 1000 | Posnetke zaslona kopiraj samodejno – Na pogonu pusti prostih vsaj … MB (0 = ne preverjaj) [0–1000000] (3.3.8) |
| `ssg_tell` | `trouble` | Posnetke zaslona kopiraj samodejno – Sporočila o kopiranih posnetkih zaslona: `trouble` = Samo, če je šlo kaj narobe / `all` = Vsakič, ko je bilo kaj kopirano / `none` = Nikoli (3.3.8) |
| `ssg_desktop` | vklop | Posnetke zaslona kopiraj samodejno – Sporočilo na tem računalniku (3.3.8) |
| `ssg_phone` | vklop | Posnetke zaslona kopiraj samodejno – Sporočilo na telefonu (3.3.8) |
| `room_on` | izklopljeno | Sprosti prostor na polnih pogonih – Opazuj pogone in mi povej, ko je kateri skoraj poln (3.4.0) |
| `room_mode` | `gb` | Sprosti prostor na polnih pogonih – Pogon šteje kot skoraj poln: `gb` = pod številom GB / `percent` = pod deležem pogona (3.4.0) |
| `room_gb` | 50 | Sprosti prostor na polnih pogonih – Povej mi pod … GB prostora [1–100000] (3.4.0) |
| `room_percent` | 10 | Sprosti prostor na polnih pogonih – Povej mi pod … odstotki prostora [1–90] (3.4.0) |
| `room_goal` | 100 | Sprosti prostor na polnih pogonih – Toliko GB naj bi bilo na koncu prostih [1–100000]. Program označi samo toliko iger, kolikor jih je za to potrebnih. Na majhnih pogonih zahteva največ 90 odstotkov. (3.4.0) |
| `room_order` | `mix` | Sprosti prostor na polnih pogonih – Najprej predlagaj: `mix` = Velike in dolgo neigrane / `old` = Najdlje neigrane / `size` = Največje / `hours` = Tiste z najmanj vašimi urami (3.4.0) |
| `room_real` | vklop | Sprosti prostor na polnih pogonih – Najprej odštej moje idlanje. Odšteti je mogoče samo teke, ki jih je zabeležil ta program. Brez tega igra, idlana včeraj, šteje kot včeraj igrana. (3.4.0) |
| `room_rest` | 90 | Sprosti prostor na polnih pogonih – Igre, res igrane v zadnjih … dneh, ostanejo (0 = ni pomembno) [0–3650] (3.4.0) |
| `room_fresh` | 14 | Sprosti prostor na polnih pogonih – Nepreizkušene igre ostanejo … dni po namestitvi ali posodobitvi [0–365] (3.4.0) |
| `room_hours` | 0 | Sprosti prostor na polnih pogonih – Igre z … ali več vašimi urami ostanejo (0 = ni pomembno) [0–100000] (3.4.0) |
| `room_min_mb` | 1000 | Sprosti prostor na polnih pogonih – Ne predlagaj iger pod … MB [0–1000000] (3.4.0) |
| `room_leftovers` | vklop | Sprosti prostor na polnih pogonih – Najprej štej, kar je Steam pozabil. Predpomnilnik senčilnikov, datoteke Delavnice in prenosi iger, ki niso več nameščene. Pod »Ostanki« gredo v koš, zato mora oditi manj iger. (3.4.0) |
| `room_never` | `[]` | Sprosti prostor na polnih pogonih – Nikoli ne predlagaj teh iger. AppID-ji, ločeni z vejicami. Seznam v oknu in aplikacija na telefonu imata za to gumb. (3.4.0) |
| `room_skip` | `""` | Sprosti prostor na polnih pogonih – Te pogone pusti pri miru. Na primer D: ali /media/games, več jih ločite s podpičji. (3.4.0) |
| `room_every` | 60 | Sprosti prostor na polnih pogonih – Poglej vsakih … minut [5–1440] (3.4.0) |
| `room_again` | 7 | Sprosti prostor na polnih pogonih – Znova me opomni po … dneh (0 = samo enkrat) [0–365] (3.4.0) |
| `room_desktop` | vklop | Sprosti prostor na polnih pogonih – Sporočilo na tem računalniku (3.4.0) |
| `room_phone` | vklop | Sprosti prostor na polnih pogonih – Sporočilo na telefonu (3.4.0) |
| `diary_on` | vklop | Dnevnik igranja – Piši dnevnik (3.4.1) |
| `diary_min` | 3 | Dnevnik igranja – Krajše seje ne štejejo (minute) [0–120] (3.4.1) |
| `diary_gap` | 10 | Dnevnik igranja – Premor do … minut je še vedno ista seja [0–240]. Za ponovni zagon ali sesutje. Sam premor ne šteje kot igranje. (3.4.1) |
| `diary_break` | 0 | Dnevnik igranja – Na odmor opomni po … minutah (0 = nikoli) [0–1440] (3.4.1) |
| `diary_limit` | 0 | Dnevnik igranja – Povej mi, ko v enem dnevu igram … minut (0 = nikoli) [0–1440] (3.4.1) |
| `diary_report` | `none` | Dnevnik igranja – Povzetek: `none` = Nikoli / `week` = Vsak teden, v ponedeljek / `month` = Vsak mesec, prvega (3.4.1) |
| `diary_max` | 24 | Dnevnik igranja – Daljše seje ne štejejo (ure) [0–168]. Nekdo je pozabil zapreti igro. 0 = šteje vsaka seja. (3.4.1) |
| `diary_day` | 0 | Dnevnik igranja – Dan se začne ob … uri [0–12]. Pri 5 noč igranja do štirih spada k prejšnjemu večeru. (3.4.1) |
| `diary_never` | `[]` | Dnevnik igranja – Ne v dnevnik. AppID-ji, ločeni z vejicami: na primer programi iz Steama, ki tečejo ves dan. (3.4.1) |
| `diary_keep` | 0 | Dnevnik igranja – Seje pozabi po … dneh [0–36500]. 0 = obdrži za vedno. Kar je pozabljeno, se ne vrne. (3.4.1) |
| `diary_break_again` | 30 | Dnevnik igranja – … in znova vsakih … minut (0 = samo enkrat) [0–1440] (3.4.1) |
| `diary_hour` | 9 | Dnevnik igranja – Povzetek ne pred … uro [0–23] (3.4.1) |
| `diary_desktop` | vklop | Dnevnik igranja – Sporočilo na tem računalniku (3.4.1) |
| `diary_phone` | vklop | Dnevnik igranja – Sporočilo na telefonu (3.4.1) |
| `trophy_own` | izklopljeno | Vitrina trofej – Samo igre brez pomoči tega programa. Izpusti vsako igro, v kateri je kdaj tekel način za dosežke ali ki jo je končal, kolikor se ta program spomni. (3.4.3) |
| `trophy_on` | izklopljeno | Vitrina trofej – Nove išči samodejno (3.4.3) |
| `trophy_hours` | 24 | Vitrina trofej – Poglej vsakih … ur [1–336] (3.4.3) |
| `trophy_tell` | `none` | Vitrina trofej – Sporoči, ko pride redek dosežek: `none` = Nikoli / `own` = Samo igre brez pomoči tega programa / `all` = Vse igre (3.4.3) |
| `trophy_rare` | 5 | Vitrina trofej – Dovolj redko za sporočilo: do … % igralcev [0.1–50] (3.4.3) |
| `trophy_secret` | vklop | Vitrina trofej – Pokaži besedilo skritih dosežkov (3.4.3) |
| `trophy_zero` | vklop | Vitrina trofej – Štej tudi dosežke z 0,0 %. Steam zapiše 0,0 % tudi, ko je dosežek čisto nov ali so njegove številke pokvarjene. (3.4.3) |
| `trophy_per_game` | 0 | Vitrina trofej – Na seznamu največ … od vsake igre [0–50]. 0 = 50 najredkejših vsake igre. Vsote vedno štejejo vse. (3.4.3) |
| `trophy_most` | 0 | Vitrina trofej – Izpusti igre z več kot … dosežki [0–10000]. 0 = brez omejitve. Nekatere igre jih za prazen nič delijo na tisoče. (3.4.3) |
| `trophy_skip` | `[]` | Vitrina trofej – Izpusti te igre. AppID-ji z vejicami vmes. Ne štejejo ne na seznamu ne v vsotah. (3.4.3) |
| `trophy_days` | 30 | Vitrina trofej – Odstotke znova preberi po … dneh [1–365]. Vmes se sprašuje samo po igrah z novimi dosežki. To prizanaša Steamu, vam pa pri veliki knjižnici prihrani veliko čakanja. (3.4.3) |
| `trophy_batch` | 50 | Vitrina trofej – Iger na vprašanje Steamu [5–100] (3.4.3) |
| `trophy_pause` | 1 | Vitrina trofej – Premor med dvema vprašanjema, sekund [0.5–30] (3.4.3) |
| `trophy_desktop` | vklop | Vitrina trofej – Sporočilo na tem računalniku (3.4.3) |
| `trophy_phone` | vklop | Vitrina trofej – Sporočilo na telefonu (3.4.3) |
| `pile_on` | vklop | Kup sramote – Spremljaj kup. Pogleda nekajkrat na dan in enkrat na dan zabeleži, kako visok je kup, za grafikon in sporočila. Steam se zaradi tega ne sprašuje ničesar. (3.4.4) |
| `pile_touch` | 15 | Kup sramote – Res igrano manj kot … minut = nikoli dotaknjeno [0–600] (3.4.4) |
| `pile_rest` | 60 | Kup sramote – Obležala po … dneh brez igranja [1–3650] (3.4.4) |
| `pile_time` | `main` | Kup sramote – Kateri čas prehoda šteje: `main` = Zgodba (priporočeno) / `extra` = Zgodba z dodatki / `full` = Vse (100 %). Če manjka, se uporabi najbližji drugi. Vaši lastni časi vedno prevladajo. (3.4.4) |
| `pile_done` | 100 | Kup sramote – Končano od … % časa prehoda [10–500]. Steam ne pove, ali ste videli odjavno špico, zato morajo zadostovati ure. Če pri kateri igri ni prav, jo na seznamu nastavite ročno. (3.4.4) |
| `pile_full` | vklop | Kup sramote – Vsi dosežki = osvojeno. Samo, če ste jih odklenili sami. Igre, v katerih je dosežke odklenil ta program, ne štejejo, prav tako ne igre, ki jih niste nikoli igrali. (3.4.4) |
| `pile_guess` | 0 | Kup sramote – Igre brez znanega časa: predpostavi … ur (0 = pusti odprto) [0–1000]. Uporablja se za preostali čas in za »končano«. Taki časi so označeni z ~. (3.4.4) |
| `pile_igdb` | vklop | Kup sramote – Za manjkajoče čase vprašaj IGDB. Samo z vašim brezplačnim ključem IGDB, istim kot za čase prehoda v knjižnici. Brez njega štejejo samo shranjeni in lastni časi. (3.4.4) |
| `pile_going` | vklop | Kup sramote – Na kupu so tudi igre, ki jih igram prav zdaj (3.4.4) |
| `pile_free` | izklopljeno | Kup sramote – Štej brezplačne igre (3.4.4) |
| `pile_family` | izklopljeno | Kup sramote – Štej igre, izposojene iz družine Steam (3.4.4) |
| `pile_never` | `[]` | Kup sramote – Ne na kup. AppID-ji, ločeni z vejicami: na primer merilniki zmogljivosti in orodja. (3.4.4) |
| `pile_order` | `near` | Kup sramote – Kaj končati naslednje: `near` = Najprej najdlje napredovale / `short` = Najprej najmanj preostalega časa / `old` = Najprej najdlje čakajoče / `long` = Najprej največ preostalega časa (3.4.4) |
| `pile_next_max` | 0 | Kup sramote – Predlagaj samo igre, ki jim manjka največ … ur (0 = poljubno) [0–10000] (3.4.4) |
| `pile_pace` | 0 | Kup sramote – Igram … ur na teden (0 = izračunaj) [0–168]. Izračunano iz vašega dnevnika igranja ali, dokler je ta še mlad, iz zadnjih dveh tednov v Steamu. Idlanje ni igranje. (3.4.4) |
| `pile_pace_days` | 30 | Kup sramote – Izračunaj iz zadnjih … dni [7–365] (3.4.4) |
| `pile_cheer` | izklopljeno | Kup sramote – Povej mi, ko končam igro (3.4.4) |
| `pile_report` | `none` | Kup sramote – Povzetek: `none` = Nikoli / `week` = Vsak teden, v ponedeljek / `month` = Vsak mesec, prvega (3.4.4) |
| `pile_hour` | 9 | Kup sramote – Povzetek ne pred … uro [0–23] (3.4.4) |
| `pile_desktop` | vklop | Kup sramote – Sporočilo na tem računalniku (3.4.4) |
| `pile_phone` | vklop | Kup sramote – Sporočilo na telefonu (3.4.4) |
| `gone_on` | vklop | Ni več naprodaj – Trgovino opazuj samodejno. Samo tako je znan dan, ko igra izgine. Na vsakih 200 iger je potrebno eno vprašanje Steamu, brez ključa ali prijave. (3.4.7) |
| `gone_tell` | `none` | Ni več naprodaj – Pošlji sporočilo: `none` = Nikoli / `gone` = Ko igra izgine / `both` = Ko katera izgine ali se vrne (3.4.7) |
| `gone_order` | `newest` | Ni več naprodaj – Vrstni red seznama: `newest` = Zadnje izginule so prve / `name` = Po imenu / `hours` = Najprej največ igrane (3.4.7) |
| `gone_wishes` | izklopljeno | Ni več naprodaj – Opazuj tudi moj seznam želja. Kar izgine tam, v Steamu sploh ne morete več kupiti. Take igre so na seznamu označene s srcem. (3.4.7) |
| `gone_elsewhere` | vklop | Ni več naprodaj – Preveri, ali se še prodaja v drugi državi. O manjkajočih igrah vpraša trgovino v ZDA (v ZDA pa britansko). Kar se prodaja tam, je navedeno kot »ni v vaši državi«. Vaša država je tista, ki je nastavljena za seznam želja. (3.4.7) |
| `gone_apps` / `gone_tools` | izklopljeno / izklopljeno | Ni več naprodaj – Tudi programi / Tudi orodja (4.0.6) |
| `gone_demos` | izklopljeno | Ni več naprodaj – Tudi demo in preizkusne različice. Same niso bile nikoli naprodaj. Ko stran v trgovini izgine, samo ime pove, kaj je to bilo, na primer »Playtest« ali »Demo«. (4.0.6) |
| `gone_family` | izklopljeno | Ni več naprodaj – Štej igre, izposojene iz družine Steam (3.4.7) |
| `gone_sure` | 12 | Ni več naprodaj – Preden šteje, poglej drugič po … urah [0–72]. Trgovina Steam ima včasih slab dan. 0 = šteje že prvi pogled. (3.4.7) |
| `gone_hours` | 24 | Ni več naprodaj – Poglej vsakih … ur [6–336] (3.4.7) |
| `gone_batch` | 200 | Ni več naprodaj – Iger na vprašanje Steamu [20–200] (3.4.7) |
| `gone_pause` | 2 | Ni več naprodaj – Premor med dvema vprašanjema, sekund [0.5–30] (3.4.7) |
| `gone_skip` | `[]` | Ni več naprodaj – Izpusti te igre. AppID-ji z vejicami vmes. Ne štejejo ne na seznamu ne v vsotah. (3.4.7) |
| `gone_desktop` | vklop | Ni več naprodaj – Sporočilo na tem računalniku (3.4.7) |
| `gone_phone` | vklop | Ni več naprodaj – Sporočilo na telefonu (3.4.7) |
| `addon_on` | vklop | DLC-ji vaših iger – Cene posodabljaj samodejno. Eno vprašanje Steamu na vsakih 200 iger in vsakih 200 DLC-jev, brez ključa in brez prijave. (3.4.9) |
| `addon_tell` | `none` | DLC-ji vaših iger – Pošlji sporočilo: `none` = Nikoli / `sale` = Ko je manjkajoči DLC znižan / `new` = Ko izide nov DLC / `both` = Oboje (3.4.9) |
| `addon_cut` | 50 | DLC-ji vaših iger – Od tega popusta v % [1–100] (3.4.9) |
| `addon_max` | 0 | DLC-ji vaših iger – Samo do te cene (0 = poljubno) [0–1000]. V valuti vaše trgovine. Velja le za sporočila, seznam vedno pokaže vse. (3.4.9) |
| `addon_order` | `cut` | DLC-ji vaših iger – Vrstni red seznama: `cut` = Najprej največji popust / `price` = Najprej najcenejše / `name` = Po imenu / `game` = Po igri / `newest` = Najprej najnovejše (3.4.9) |
| `addon_games_order` | `near` | DLC-ji vaših iger – Vrstni red iger: `near` = Najprej tam, kjer manjka najmanj / `cost` = Najprej najcenejše do popolnosti / `name` = Po imenu / `hours` = Najprej največ igrane (3.4.9) |
| `addon_music` | vklop | DLC-ji vaših iger – Štej glasbene podlage (3.4.9) |
| `addon_soon` | izklopljeno | DLC-ji vaših iger – Pokaži tudi napovedane DLC-je (3.4.9) |
| `addon_off` | izklopljeno | DLC-ji vaših iger – Pokaži DLC-je, ki jih ni mogoče kupiti. Nikoli ne štejejo kot manjkajoči, saj igre tako ne more dopolniti nihče. (3.4.9) |
| `addon_family` | izklopljeno | DLC-ji vaših iger – Štej igre, izposojene iz družine Steam (3.4.9) |
| `addon_played` | 0 | DLC-ji vaših iger – Samo igre z najmanj … urami [0–10000] (3.4.9) |
| `addon_hours` | 24 | DLC-ji vaših iger – Poglej vsakih … ur [6–336] (3.4.9) |
| `addon_days` | 7 | DLC-ji vaših iger – Nove DLC-je išči vsakih … dni [1–90] (3.4.9) |
| `addon_batch` | 200 | DLC-ji vaših iger – Iger na vprašanje Steamu [20–200] (3.4.9) |
| `addon_pause` | 2 | DLC-ji vaših iger – Premor med dvema vprašanjema, sekund [0.5–30] (3.4.9) |
| `addon_skip` | `[]` | DLC-ji vaših iger – Izpusti te igre. AppID-ji iger ali posameznih DLC-jev, ločeni z vejicami. Ne štejejo ne na seznamu ne v vsotah. (3.4.9) |
| `addon_desktop` | vklop | DLC-ji vaših iger – Sporočilo na tem računalniku (3.4.9) |
| `addon_phone` | vklop | DLC-ji vaših iger – Sporočilo na telefonu (3.4.9) |
| `lo_on` | vklop | Zagonske možnosti – Poglej samodejno. Prebere eno datoteko v tem računalniku. Steam se ne sprašuje ničesar. (3.5.0) |
| `lo_auto` | vklop | Zagonske možnosti – Spremembe zapiši, takoj ko je Steam zaprt. Izklopljeno: čakajo, dokler ne pritisnete »Zapiši zdaj«. Steam se zaradi tega nikoli ne zapre. (3.5.0) |
| `lo_notice` | vklop | Zagonske možnosti – Zabeleži, kaj se spremeni zunaj tega programa. Brez tega ni mogoče vrniti ničesar, kar je Steam pozabil. (3.5.0) |
| `lo_order` | `name` | Zagonske možnosti – Vrstni red seznama: `name` = Po imenu / `hours` = Najprej največ igrane / `changed` = Najprej nazadnje spremenjene (3.5.0) |
| `lo_minutes` | 60 | Zagonske možnosti – Poglej vsakih … minut [5–1440] (3.5.0) |
| `lo_wait` | 10 | Zagonske možnosti – Po zaprtju Steama počakaj … sekund [0–120] (3.5.0) |
| `lo_hints` | vklop | Zagonske možnosti – Povej, kaj je videti kot spodrsljaj. Nezaprt narekovaj, podvojena beseda, manjkajoč %command%. Samo namigi: kaj igra razume, ve samo ona. (3.5.0) |
| `lo_tools` | izklopljeno | Zagonske možnosti – Tudi tisto, česar ni v vaši knjižnici. Vrnjene igre in orodja pogosto pustijo za seboj svoje zagonske možnosti. Steam tukaj navede samo njihovo številko. (3.5.0) |
| `lo_keep` | 365 | Zagonske možnosti – Spremembe hrani … dni (0 = za vedno) [0–3650] (3.5.0) |
| `lo_backups` | 10 | Zagonske možnosti – Kopije Steamove datoteke [1–50]. Ena se naredi pred vsakim zapisom. Ko jih je več, odide najstarejša. (3.5.0) |
| `lo_desktop` | vklop | Zagonske možnosti – Sporočilo na tem računalniku (3.5.0) |
| `lo_templates` | `["-novid -nojoy", "-windowed -noborder", "gamemoderun %command%"]` | Zagonske možnosti – Shrani kot predlogo (3.5.0) |
| `players_on` | vklop | Število igralcev – Poglej samodejno. Steam na vsako vprašanje odgovori za eno igro. Velika knjižnica se zato sprašuje po peščicah, porazdeljenih čez dan, brez ključa ali prijave. (3.5.2) |
| `players_hours` | 24 | Število igralcev – Poglej vsakih … ur [3–336] (3.5.2) |
| `players_tell` | `none` | Število igralcev – Pošlji sporočilo: `none` = Nikoli / `wake` = Ko se igra prebudi / `fall` = Ko igra zaspi / `both` = Oboje (3.5.2) |
| `players_order` | `most` | Število igralcev – Vrstni red seznama: `most` = Najprej največ igralcev / `least` = Najprej najmanj igralcev / `change` = Najprej največja razlika / `name` = Po imenu / `hours` = Najprej največ igrane (3.5.2) |
| `players_tiny` | 20 | Število igralcev – Komaj kdo: manj kot … igralcev [2–1000] (3.5.2) |
| `players_big` | 10000 | Število igralcev – Gneča: od … igralcev [100–1000000] (3.5.2) |
| `players_rise` | 200 | Število igralcev – Prebudi se: vsaj … % več kot običajno [20–5000] (3.5.2) |
| `players_fall` | 70 | Število igralcev – Zaspi: vsaj … % manj kot običajno [20–95] (3.5.2) |
| `players_least` | 50 | Število igralcev – … in za vsaj toliko igralcev [1–100000]. Od enega igralca na štiri bi bil sicer naval za 300 %. (3.5.2) |
| `players_days` | 14 | Število igralcev – Običajno je srednja vrednost zadnjih … dni [3–60]. Program potrebuje tri lastne dni, preden lahko pove, kaj je za igro običajno. (3.5.2) |
| `players_sure` | 3 | Število igralcev – Šteje šele, če je po … urah še vedno tako [0–72]. Ob štirih zjutraj je tiha vsaka igra. 0 = šteje že prvi pogled. (3.5.2) |
| `players_played` | izklopljeno | Število igralcev – Samo igre, ki sem jih igral/-a (3.5.2) |
| `players_apps` / `players_tools` / `players_demos` | izklopljeno / izklopljeno / izklopljeno | Število igralcev – Tudi programi / Tudi orodja / Tudi demo različice (4.0.6) |
| `players_family` | vklop | Število igralcev – Štej igre, izposojene iz družine Steam (3.5.2) |
| `players_skip` | `[]` | Število igralcev – Izpusti te igre. AppID-ji z vejicami vmes. Ne štejejo ne na seznamu ne v vsotah. (3.5.2) |
| `players_batch` | 200 | Število igralcev – Iger na pogled [20–2000]. Samodejni pogled vpraša za toliko iger, naslednje pridejo na vrsto 15 minut pozneje. Gumb vpraša za vse. (3.5.2) |
| `players_pause` | 1.5 | Število igralcev – Premor med dvema vprašanjema, sekund [0.5–30] (3.5.2) |
| `players_keep` | 60 | Število igralcev – Števila posameznega dne hrani … dni [7–365] (3.5.2) |
| `players_desktop` | vklop | Število igralcev – Sporočilo na tem računalniku (3.5.2) |
| `players_phone` | vklop | Število igralcev – Sporočilo na telefonu (3.5.2) |
| `cl_on` | vklop | Shranjene igre v Steam Cloud – Seznam sproti posodabljaj. Potrebuje spletno prijavo brezplačnih paketov in vsakič eno vprašanje Steamu. (3.5.3) |
| `cl_days` | 3 | Shranjene igre v Steam Cloud – Poglej vsakih … dni [1–90] (3.5.3) |
| `cl_copy` | izklopljeno | Shranjene igre v Steam Cloud – Nove in spremenjene datoteke kopiraj samodejno. Prvič lahko traja nekaj časa: vsaka igra stane eno vprašanje, vsaka datoteka en prenos. (3.5.3) |
| `cl_dir` | `""` | Shranjene igre v Steam Cloud – Mapa za kopije. Prazno = »Steam-Cloud« v vaših dokumentih. Vsaka igra dobi svojo mapo. (3.5.3) |
| `cl_scope` | `all` | Shranjene igre v Steam Cloud – Katere igre: `all` = Vse z datotekami v oblaku / `only` = Samo tiste na seznamu / `except` = Vse razen tistih na seznamu / `absent` = Samo igre, ki na tem računalniku niso nameščene (3.5.3) |
| `cl_games` | `[]` | Shranjene igre v Steam Cloud – Seznam iger (AppID-ji). Številke, ločene z vejicami, na primer 620, 440. AppID je v naslovu strani v trgovini. (3.5.3) |
| `cl_hidden` | izklopljeno | Shranjene igre v Steam Cloud – Kopiraj tudi datoteke skritih iger. Njihovo ime bi bilo potem vsem na očeh na mapi. (3.5.3) |
| `cl_keep` | 3 | Shranjene igre v Steam Cloud – Koliko starejših različic vsake datoteke obdržati [0–50]. Ležijo v mapi »_old« posamezne igre. 0 = nova različica zamenja staro. (3.5.3) |
| `cl_recheck` | 14 | Shranjene igre v Steam Cloud – Vsako igro znova poglej po … dneh [1–365]. Seznam Steama kaže samo število in zaokroženo velikost. Tako se najde datoteka, ki se je spremenila, ne da bi zrasla. (3.5.3) |
| `cl_file_mb` | 500 | Shranjene igre v Steam Cloud – Izpusti datoteke, večje od … MB [1–10000] (3.5.3) |
| `cl_free_mb` | 1000 | Shranjene igre v Steam Cloud – Na pogonu pusti prostih vsaj … MB (0 = ne preverjaj) [0–1000000] (3.5.3) |
| `cl_pause` | 1 | Shranjene igre v Steam Cloud – Premor med dvema vprašanjema, sekund [0.5–30] (3.5.3) |
| `cl_order` | `size` | Shranjene igre v Steam Cloud – Vrstni red seznama: `size` = Najprej največje / `name` = Po imenu / `files` = Najprej največ datotek / `copied` = Najprej nazadnje kopirane (3.5.3) |
| `cl_tell` | `trouble` | Shranjene igre v Steam Cloud – Sporočila o kopiranih datotekah: `trouble` = Samo, če je šlo kaj narobe / `all` = Vsakič, ko je bilo kaj kopirano / `none` = Nikoli (3.5.3) |
| `cl_desktop` | vklop | Shranjene igre v Steam Cloud – Sporočilo na tem računalniku (3.5.3) |
| `cl_phone` | vklop | Shranjene igre v Steam Cloud – Sporočilo na telefonu (3.5.3) |
| `jot_tell` | `none` | Opombe o igrah – Opomni me: `none` = Nikoli / `start` = Ko se igra začne / `stop` = Ko se igra konča / `both` = Oboje. Ob začetku igre se pokaže njena opomba, na koncu pa vas vpraša, kje ste nehali. Igre, ki jih ta program idla, ne štejejo. (3.5.5) |
| `jot_scale` | `stars` | Opombe o igrah – Ocene kot: `stars` = Pet zvezdic, tudi polovične / `ten` = 1 do 10 / `hundred` = 1 do 100 (3.5.5) |
| `jot_order` | `changed` | Opombe o igrah – Vrstni red seznama: `changed` = Najprej nazadnje spremenjene / `name` = Po imenu / `rating` = Najprej najbolje ocenjene / `hours` = Najprej največ igrane (3.5.5) |
| `jot_pinned` | izklopljeno | Opombe o igrah – Opominjaj samo na pripete igre (3.5.5) |
| `jot_known` | izklopljeno | Opombe o igrah – Na koncu vprašaj samo, če igra že ima opombo (3.5.5) |
| `jot_after` | 10 | Opombe o igrah – Vprašaj šele po toliko minutah igranja [0–600] (3.5.5) |
| `jot_again` | 60 | Opombe o igrah – Isto opombo znova pokaži najprej po … minutah [0–1440] (3.5.5) |
| `jot_show` | 300 | Opombe o igrah – Znakov opombe v sporočilu [20–1000] (3.5.5) |
| `jot_never` | `[]` | Opombe o igrah – Nikoli ne opominjaj na te igre (AppID-ji, ločeni z vejicami) (3.5.5) |
| `jot_desktop` | vklop | Opombe o igrah – Sporočilo na tem računalniku (3.5.5) |
| `jot_phone` | izklopljeno | Opombe o igrah – Sporočilo na telefonu. Sporočilo navede igro in pove, da obstaja opomba. Kaj ste napisali, v njem ne piše. (3.5.5) |
| `shops_on` | izklopljeno | Igre iz drugih trgovin – Sezname beri samodejno. Potrebno samo za sporočila. Brez tega se datoteke preberejo, ko odprete stran. (3.5.6) |
| `shops_hours` | 24 | Igre iz drugih trgovin – Poglej vsakih … ur [1–336] (3.5.6) |
| `shops_tell` | `none` | Igre iz drugih trgovin – Pošlji sporočilo: `none` = Nikoli / `double` = Ko imam igro dvakrat / `wish` = Ko željo že imam drugje / `both` = Oboje (3.5.6) |
| `shops_order` | `name` | Igre iz drugih trgovin – Vrstni red seznama: `name` = Po imenu / `shop` = Po trgovinah / `hours` = Najprej največ igrane (3.5.6) |
| `shops_epic` | vklop | Igre iz drugih trgovin – Epic Games Launcher. Pozna vaše nameščene igre in običajno tudi preostanek vaše knjižnice Epic. (3.5.6) |
| `shops_galaxy` | vklop | Igre iz drugih trgovin – GOG Galaxy (3.5.6) |
| `shops_linked` | vklop | Igre iz drugih trgovin – Tudi, kar je povezano z GOG Galaxy. Če ste v Galaxy povezali Epic, Xbox, Ubisoft ali druge, so naštete tudi njihove igre. Steam je izpuščen. (3.5.6) |
| `shops_heroic` | vklop | Igre iz drugih trgovin – Heroic Games Launcher. Pozna Epic, GOG in Amazon, tudi v Linuxu in na Macu. (3.5.6) |
| `shops_amazon` | vklop | Igre iz drugih trgovin – Amazon Games (3.5.6) |
| `shops_loose` | vklop | Igre iz drugih trgovin – Pri primerjanju ne upoštevaj izdaje. »Ultimate Edition« ali »GOTY« za imenom ne šteje. Taka ujemanja so označena z »verjetno«. Prenovljene različice ostanejo samostojne igre. (3.5.6) |
| `shops_family` | izklopljeno | Igre iz drugih trgovin – Štej igre, izposojene iz družine Steam (3.5.6) |
| `shops_wishes` | vklop | Igre iz drugih trgovin – Primerjaj z mojim seznamom želja v Steamu. Uporabi seznam želja, kot ga je ta program nazadnje prebral, zato se Steam za to ne sprašuje. (3.5.6) |
| `shops_apart` | `[]` | Igre iz drugih trgovin – Teh iger nikoli ne primerjaj. Imena, ločena z vejicami, za igre, ki imajo samo po naključju enako ime. Enako naredi desni klik na seznamu. (3.5.6) |
| `shops_desktop` | vklop | Igre iz drugih trgovin – Sporočilo na tem računalniku (3.5.6) |
| `shops_phone` | vklop | Igre iz drugih trgovin – Sporočilo na telefonu (3.5.6) |
| `comp_on` | vklop | Programi za vaše igre – Programe zaganjaj in zapiraj samodejno. Izklopljeno: nič se ne zažene več. Kar je zdaj odprto, se po igri vseeno zapre. (3.5.8) |
| `comp_linger` | 15 | Programi za vaše igre – Čakaj po igri (sekunde) [0–600]. Igra, ki se v tem času sesuje ali znova zažene, programov ne zapre. (3.5.8) |
| `comp_grace` | 10 | Programi za vaše igre – Čas za zapiranje (sekunde) [1–120]. Potem šteje kot nezaprt. Na silo samo tam, kjer ste to izbrali za program. (3.5.8) |
| `comp_keep` | 100 | Programi za vaše igre – Vnosov v zgodovini (0 = brez) [0–1000] (3.5.8) |
| `comp_tell` | `trouble` | Programi za vaše igre – Pošlji sporočilo: `none` = Nikoli / `trouble` = Samo, ko gre kaj narobe / `all` = Vsak zagon in vsak konec (3.5.8) |
| `comp_never` | `[]` | Programi za vaše igre – Igre, ki nikoli ne zaženejo programa (AppID, ločeni z vejicami) (3.5.8) |
| `comp_desktop` | vklop | Programi za vaše igre – Sporočilo na tem računalniku (3.5.8) |
| `comp_phone` | izklopljeno | Programi za vaše igre – Sporočilo na telefonu (3.5.8) |
| `mods_on` | vklop | Modifikacije iz Delavnice – Opazuj moje modifikacije. Eno vprašanje Steamu na 100 modifikacij, brez ključa in brez prijave. (3.5.9) |
| `mods_hours` | 12 | Modifikacije iz Delavnice – Poglej vsakih … ur [1–336] (3.5.9) |
| `mods_fresh` | 14 | Modifikacije iz Delavnice – Kot nedavno posodobljeno šteje … dni [1–365] (3.5.9) |
| `mods_sure` | 6 | Modifikacije iz Delavnice – Izginulo modifikacijo sporoči šele po … urah [0–72]. Do takrat mora drugi pogled pokazati enako. Nekateri avtorji modifikacijo skrijejo samo za trenutek, medtem ko jo urejajo. (3.5.9) |
| `mods_skip` | `[]` | Modifikacije iz Delavnice – Izpusti modifikacije teh iger. Številke, ločene z vejicami, na primer 620, 440. AppID je v naslovu strani v trgovini. (3.5.9) |
| `mods_copy` | izklopljeno | Modifikacije iz Delavnice – Nove in spremenjene modifikacije kopiraj samodejno. Potrebuje še enkrat toliko prostora kot same modifikacije. Koliko je to, pokaže seznam. (3.5.9) |
| `mods_dir` | `` | Modifikacije iz Delavnice – Mapa za kopije. Prazno = »Steam-Workshop« v vaših dokumentih. V njej je mapa za vsako igro, v tej pa za vsako modifikacijo. (3.5.9) |
| `mods_scope` | `all` | Modifikacije iz Delavnice – Modifikacije katerih iger kopirati: `all` = Vse igre z modifikacijami / `only` = Samo tiste na seznamu / `except` = Vse razen tistih na seznamu (3.5.9) |
| `mods_games` | `[]` | Modifikacije iz Delavnice – Seznam iger (AppID-ji). Številke, ločene z vejicami, na primer 620, 440. AppID je v naslovu strani v trgovini. (3.5.9) |
| `mods_gone_only` | izklopljeno | Modifikacije iz Delavnice – Kopiraj samo modifikacije, ki so izginile. Prihrani veliko prostora, vendar je Steam lahko hitrejši in datoteke izbriše, preden program to opazi. (3.5.9) |
| `mods_hidden` | izklopljeno | Modifikacije iz Delavnice – Kopiraj tudi modifikacije skritih iger. Njihovo ime bi bilo potem vsem na očeh na mapi. (3.5.9) |
| `mods_keep` | 1 | Modifikacije iz Delavnice – Koliko starejših različic posamezne modifikacije hraniti [0–20]. So v mapi »_old« igre: pot nazaj, kadar posodobitev pokvari vašo shranjeno igro. 0 = nova različica zamenja staro. (3.5.9) |
| `mods_item_mb` | 5000 | Modifikacije iz Delavnice – Izpusti modifikacije, večje od … MB [1–200000] (3.5.9) |
| `mods_free_mb` | 5000 | Modifikacije iz Delavnice – Na pogonu pusti prostih vsaj … MB (0 = ne preverjaj) [0–1000000] (3.5.9) |
| `mods_order` | `state` | Modifikacije iz Delavnice – Vrstni red seznama: `state` = Najprej tisto, kar potrebuje pozornost / `changed` = Najprej nazadnje spremenjene / `name` = Po imenu / `game` = Po igri / `size` = Najprej največje (3.5.9) |
| `mods_tell` | `none` | Modifikacije iz Delavnice – Sporočila o modifikacijah: `none` = Nikoli / `gone` = Samo, ko katera izgine / `update` = Samo o posodobitvah / `both` = O obojem (3.5.9) |
| `mods_desktop` | vklop | Modifikacije iz Delavnice – Sporočilo na tem računalniku (3.5.9) |
| `mods_phone` | vklop | Modifikacije iz Delavnice – Sporočilo na telefonu (3.5.9) |
| `dl_on` | vklop | Prenosi v Steamu – Spremljaj prenose v Steamu. Bere, kar Steam na tem računalniku tako ali tako zapisuje, in vodi seznam končanega. Steam se zaradi tega prek spleta ne sprašuje ničesar. (3.4.6) |
| `dl_yield` | izklopljeno | Prenosi v Steamu – Idlanje se umakne prenosom. Samo, ko Steam zadrži prenos, ker se nekaj idla. Čas igranja, dosežki in zbirateljske karte se ustavijo, dokler ni vse preneseno, nato nadaljujejo sami. Če v Steamu dovolite prenose med igranjem, to ni potrebno. (3.4.6) |
| `dl_power` | `wait` | Prenosi v Steamu – Prenosi in spanje računalnika: `off` = Nimata nič skupnega / `wait` = Računalnik ostane buden, dokler ni vse preneseno (priporočeno) / `alone` = … in samo prenosi ga lahko nato izklopijo. Kaj se zgodi na koncu, odločite pod »Spanje računalnika«; dokler tam ni nič izbrano, računalnik samo ostane buden. Prenosi, ki ste jih ustavili ali jih je Steam načrtoval za pozneje, ne štejejo. (3.4.6) |
| `dl_tell` | `none` | Prenosi v Steamu – Povej mi, ko je kaj končano: `none` = Nikoli / `each` = Vsaka igra / `all` = Enkrat, ko je vse tu (3.4.6) |
| `dl_held` | izklopljeno | Prenosi v Steamu – Povej mi, ko Steam zadrži prenos (3.4.6) |
| `dl_unit` | `bytes` | Prenosi v Steamu – Hitrost kaži v: `bytes` = MB/s / `bits` = Mbit/s (3.4.6) |
| `dl_held_after` | 10 | Prenosi v Steamu – Ukrepaj, ko je zadržan … minut [1–1440] (3.4.6) |
| `dl_yield_max` | 120 | Prenosi v Steamu – Umakni se za največ … minut [5–1440]. Potem se idlanje nadaljuje in se umakne šele ob drugem prenosu. Če se kljub umiku nič ne prenaša, nadaljuje po 15 minutah. (3.4.6) |
| `dl_yield_from` | 0 | Prenosi v Steamu – Umakni se samo od … ure [0–23] (3.4.6) |
| `dl_yield_to` | 0 | Prenosi v Steamu – … do … ure [0–23]. Dvakrat ista ura pomeni ves dan. (3.4.6) |
| `dl_every` | 15 | Prenosi v Steamu – Dokler je kaj odprto: poglej vsakih … sekund [5–600] (3.4.6) |
| `dl_calm` | 60 | Prenosi v Steamu – Sicer: poglej vsakih … sekund [10–3600] (3.4.6) |
| `dl_min_mb` | 0 | Prenosi v Steamu – Povej mi šele od … MB [0–1000000] (3.4.6) |
| `dl_tools` | izklopljeno | Prenosi v Steamu – Štej Steamova orodja (Proton, sistemski paketi) (3.4.6) |
| `dl_never` | `[]` | Prenosi v Steamu – Te igre prezri. AppID-ji, ločeni z vejicami. Ne kažejo se in ne javljajo, idlanje pa se zanje ne umakne. (3.4.6) |
| `dl_keep` | 365 | Prenosi v Steamu – Seznam hrani … dni (0 = za vedno) [0–3650] (3.4.6) |
| `dl_desktop` | vklop | Prenosi v Steamu – Sporočilo na tem računalniku (3.4.6) |
| `dl_phone` | vklop | Prenosi v Steamu – Sporočilo na telefonu (3.4.6) |
| `savegame_ludusavi`, `savegame_ludusavi_scope`, `_save` / `_config` / `_untagged` / `_other_os` / `_proton` / `_registry` / `_cloud`, `_max_files` / `_max_mb`, `_extra_roots`, `_url` | true, library, true/true/true/false/true/true/true, 20000/4096, [], "" | shranjene igre (Ludusavi, 1.3.9) |
| `savegame_nonsteam` | true | Poišči tudi njihove shranjene igre (priporočeno) (2.5.5) |
| `savegame_nonsteam_shortcuts` | true | Igre, ki ste jih v Steam dodali sami (2.5.5) |
| `savegame_nonsteam_hidden` | true | Tudi tiste, skrite v Steamu (2.5.5) |
| `savegame_nonsteam_unknown` | true | Naštej jih tudi, če mesto shranjevanja ni znano (2.5.5) |
| `savegame_nonsteam_match` | mapa | Najdi v podatkovni zbirki (2.5.5) |
| `savegame_nonsteam_steam_places` | false | Preveri tudi mesta, namenjena samo različici za Steam (2.5.5) |
| `savegame_nonsteam_folders` | [] | Mape z drugimi igrami (ločene s ;) (2.5.5) |
| `savegame_own_games` | [] | Lastne igre (2.5.5) |
| `savegame_registry_machine` | true | Tudi ključi za vse uporabnike računalnika (njihova obnovitev potrebuje skrbniške pravice) (2.5.5) |
| `savegame_registry_mode` | merge | Pri obnovitvi (2.5.5) |
| `savegame_registry_max_kb` | 10240 | Varovalka – največ KB na igro (2.5.5) |
| `save_editor_backup` / `_backup_keep` / `_full_backup`, `_confirm`, `_keep_types`, `_check_changed`, `_decompress`, `_hex_fallback`, `_max_mb`, `_sqlite_rows`, `_case` / `_regex` / `_keys` / `_values` / `_whole`, `_hex_width`, `_endian`, `_json_indent`, `_encoding`, `_registry`, `_list_all`, `_format_map` | true / 20 / false, true, true, true, true, true, 64, 5000, false/false/true/true/false, 16, little, auto, auto, true, false, "" | urejevalnik shranjenih iger (1.4.1) |
| `savetab_show`, `_autoscan`, `_extra`, `_backups`, `_sort`, `_double` | all, true, true, true, name, edit | 💾 Shranjene igre (1.4.7) |
| `cheats_prefer`, `_only_library`, `_confirm`, `_verify`, `_clamp`, `_check_running`, `_group_digits`, `_mod_updates`, `_own_file` | true, false, true, true, true, true, true, true, "" | Shranjene igre z razumljivimi besedami, meni goljufij in modifikacije (1.5.7) |
| `collections_rules` / `collections_prefix` | `tag`, `playtime` / `SIA · ` | urejanje zbirk |
| `collections_auto_rules` | [] | lastna samodejna pravila za zbirke (1.5.3) |
| `collections_min_size` | 2 | najmanjša zbirka vgrajenih pravil (1.5.3) |
| `store_search_facts_limit` | 200 | koliko iger se vpraša na klik na »Naloži čase prehoda in ProtonDB« v iskanju po trgovini (1.9.0) |
| `proton_cache_days` | 30 | po koliko dneh se ProtonDB za igro znova vpraša (1.9.0) |
| `proton_pause_ms` | 300 | premor med dvema vprašanjema za ProtonDB v milisekundah (1.9.0) |
| `bundles_auto` | vklop | Samodejno posodobi, ko je seznam prestar (2.1.1) |
| `bundles_cache_hours` | 24 | Prestar po (urah) (2.1.1) |
| `bundles_full_days` | 14 | Vse številke znova preglej po (dnevih) (2.1.1) |
| `bundles_pause_ms` | 500 | Premor med vprašanji (ms) (2.1.1) |
| `bundles_limit` | 5000 | Največ prikazanih vrstic (0 = vse, priporočeno 5000) (2.1.1) |
| `bundles_double` | trgovina | Dvojni klik (2.1.1) |
| `cart_max_items` | 50 | Največ na klik (2.1.1) |
| `cart_batch` | 10 | Poslano skupaj (2.1.1) |
| `cart_pause_ms` | 1000 | Premor med dvema pošiljkama (ms) (2.1.1) |
| `cart_confirm` | vklop | Najprej pokaži seznam z današnjimi cenami (2.1.1) |
| `cart_warn_total` | 50 | Še enkrat vprašaj nad (€, 0 = nikoli) (2.1.1) |
| `cart_unmark` | vklop | Nato odstrani oznake (2.1.1) |
| `cart_open` | browser | Nato (2.1.1) |
| `pkgs_on` | izklopljeno | V predpomnilnik shrani ves katalog paketov (2.1.9) |
| `pkgs_scope` | skrito | Koliko (2.1.9) |
| `pkgs_stream` | vklop | Spremenjene pakete osveži s Steamovega seznama sprememb (2.1.9) |
| `pkgs_minutes` | 5 | Seznam sprememb poglej vsakih (minut) (2.1.9) |
| `pkgs_full_days` | 30 | Vse znova preglej po (dneh) (2.1.9) |
| `pkgs_recent` | 100000 | Najnovejših številk paketov v kratkem teku (2.1.9) |
| `pkgs_pause_ms` | 500 | Premor med vprašanji (ms) (2.1.9) |
| `pkgs_single` | izklopljeno | V iskanju paketov iger pokaži tudi pakete z eno samo igro (2.1.9) |
| `mkt_on` | izklopljeno | Vso tržnico Steam hrani v predpomnilniku (2.3.8) |
| `mkt_scope` | vse | Kaj naložiti (2.3.8) |
| `mkt_auto` | vklop | Posodabljaj samodejno (2.3.8) |
| `mkt_days` | 7 | Posodabljaj vsakih (dni) (2.3.8) |
| `mkt_pause` | 5 | Premor med dvema vprašanjema (sekund) (2.3.8) |
| `mkt_rest_minutes` | 5 | Premor po »preveč zahtev« (minute, vsakič se podvoji) (2.3.8) |
| `mkt_only` | "" | Samo te igre (AppID-ji) (2.3.8) |
| `mkt_skip` | "" | Izpusti te igre (AppID-ji) (2.3.8) |
| `mkt_points` | 60 | Koliko prejšnjih cen hraniti za posamezni predmet (2.3.8) |
| `mkt_results` | 1000 | Največ zadetkov, ki jih pokaže iskanje (2.3.8) |
| `mkt_convert` | vklop | Cene pretvori v mojo valuto (2.3.8) |
| `mh_on` | izklopljeno | Naloži zgodovino cen vsakega predmeta (2.4.4) |
| `mh_scope` | vse | Kaj naložiti (2.4.4) |
| `mh_own_first` | vklop | Moji predmeti pred vsem drugim (2.4.4) |
| `mh_order` | ponudbe | Kaj je prvo na vrsti (2.4.4) |
| `mh_days` | 0 | Steam znova vprašaj za zgodovino (2.4.4) |
| `mh_keep_days` | 0 | Koliko zgodovine hraniti (2.4.4) |
| `mh_min_offers` | 0 | Samo predmeti z vsaj toliko ponudbami (2.4.4) |
| `mh_min_price` | 0.0 | Samo predmeti od te cene (ameriški dolarji) (2.4.4) |
| `mh_only` | "" | Samo te igre (AppID-ji) (2.4.4) |
| `mh_skip` | "" | Izpusti te igre (AppID-ji) (2.4.4) |
| `mh_pause` | 8 | Premor med dvema vprašanjema (sekund) (2.4.4) |
| `mh_adapt` | vklop | Po »preveč zahtev« se samodejno upočasni (2.4.4) |
| `mh_rest_minutes` | 5 | Premor po »preveč zahtev« (minute, vsakič se podvoji) (2.4.4) |
| `mh_cap_gb` | 10 | Ta datoteka sme zrasti do največ (GB) (2.4.4) |
| `mh_min_free_gb` | 5 | Na pogonu vedno pusti toliko prostora (GB) (2.4.4) |
| `swap_need` | manjka | Menjaj karte – Dobite (2.6.5) |
| `swap_fair` | manjka | Menjaj karte – Druga oseba dobi (2.6.5) |
| `swap_keep` | 1 | Menjaj karte – Koliko izvodov vsake karte obdržite (2.6.5) |
| `swap_max` | 20 | Menjaj karte – Največ menjav na ponudbo (0 = vse) (2.6.5) |
| `swap_foil` | vklop | Menjaj karte – Menjaj tudi bleščeče karte (bleščeče samo za bleščeče) (2.6.5) |
| `swap_skip_full` | vklop | Menjaj karte – Izpusti značke, ki so že na najvišji ravni (2.6.5) |
| `swap_keep_theirs` | 1 | Menjaj karte – Koliko izvodov vsake karte obdrži druga oseba (2.6.5) |
| `swap_max_loss` | 0.0 | Menjaj karte – Vaša karta sme biti vredna največ toliko več (0 = poljubno) (2.6.5) |
| `swap_skip_games` | – | Menjaj karte – Izpusti te igre (AppID-ji) (2.6.5) |
| `swap_remember_days` | 3 | Menjaj karte – Karte odprte ponudbe daj na stran za toliko dni (0 = ne) (2.6.5) |
| `swap_most` | 50 | Menjaj karte – Največ ljudi na iskanje (0 = vsi) (2.6.5) |
| `swap_pause` | 8 | Menjaj karte – Premor med dvema vprašanjema (sekunde) (2.6.5) |
| `swap_login` | izklopljeno | Menjaj karte – Beri z lastno prijavo (pokaže tudi inventarje, odprte samo prijateljem) (2.6.5) |
| `swap_fill` | vklop | Menjaj karte – Karte navedi v povezavi do strani za menjavo (2.6.5) |
| `swap_only` | izklopljeno | Menjaj karte – Naštej samo ljudi z ustreznimi menjavami (2.6.5) |
| `swap_hours` | 12 | Menjaj karte – Karte prijateljev veljajo za sveže toliko ur (2.6.5) |
| `swap_people` | [] | Menjaj karte – Dodaj osebo (2.6.5) |
| `swap_hidden` | [] | Menjaj karte – Te osebe nikoli ne vprašaj (2.6.5) |
| `buy_goal` | `set` | Kupi manjkajoče karte – Cilj: `set` = vsak nabor dokončaj enkrat / `level` = do izbrane ravni značke (4.0.1) |
| `buy_level` | 5 | Kupi manjkajoče karte – Karte zbiraj do te ravni značke [1–5] (3.2.7) |
| `buy_foil` | izklopljeno | Kupi manjkajoče karte – Tudi bleščeče značke (drago) (3.2.7) |
| `buy_min_have` | 1 | Kupi manjkajoče karte – Samo nabori z najmanj toliko različnimi kartami (0 = tudi nikoli začeti) [0–20] (3.2.7) |
| `buy_min_share` | 0 | Kupi manjkajoče karte – Samo nabori, popolni vsaj do tega odstotka [0–100] (3.2.7) |
| `buy_min_hours` | 0 | Kupi manjkajoče karte – Samo igre z najmanj toliko urami [0–100000] (3.2.7) |
| `buy_max_sets` | 10 | Kupi manjkajoče karte – Toliko naborov naenkrat (0 = vsi) [0–500] (3.2.7) |
| `buy_order` | `fewest` | Kupi manjkajoče karte – Kateri nabori pridejo prvi: `fewest` = najmanj manjkajočih kart / `cheap` = najcenejši / `played` = najprej največ igrane / `name` = po imenu (3.2.7) |
| `buy_max_card` | 0 | Kupi manjkajoče karte – Izpusti nabore s karto, dražjo od tega (0 = brez omejitve) [0–1000] (3.2.7) |
| `buy_max_set` | 0 | Kupi manjkajoče karte – Izpusti nabore, ki skupaj stanejo več kot (0 = brez omejitve) [0–10000] (3.2.7) |
| `buy_budget` | 0 | Kupi manjkajoče karte – Naenkrat ne prekorači tega zneska (0 = brez omejitve) [0–100000] (3.2.7) |
| `buy_skip_drops` | izklopljeno | Kupi manjkajoče karte – Izpusti igre, ki še brezplačno delijo karte (3.2.7) |
| `buy_skip_games` | – | Kupi manjkajoče karte – Izpusti te igre (AppID-ji) (3.2.7) |
| `buy_again_days` | 1 | Kupi manjkajoče karte – Po odprtju nabora v Steamu ga ne predlagaj znova toliko dni [0–60] (3.2.7) |
| `buy_per_page` | 15 | Kupi manjkajoče karte – Različnih kart na eni strani Steama [1–100] (3.2.7) |
| `buy_open` | vklop | Kupi manjkajoče karte – Ob odprtju strani preberi, kar je prestaro (3.2.7) |
| `buy_pause` | 3 | Kupi manjkajoče karte – Premor med dvema vprašanjema (sekunde) [1–60] (3.2.7) |
| `buy_hours` | 6 | Kupi manjkajoče karte – Karte in cene veljajo za sveže toliko ur [1–720] (3.2.7) |
| `buy_all` | vklop | Kupi manjkajoče karte – Cene vseh ustreznih naborov beri po malem v ozadju (3.9.8) |
| `buy_all_pause` | 8 | Kupi manjkajoče karte – Premor med dvema vprašanjema v ozadju (sekunde) [3–120] (3.9.8) |
| `buy_all_days` | 7 | Kupi manjkajoče karte – Cene v ozadju znova preberi po toliko dneh [1–90] (3.9.8) |
| `fc_by` | `total` | Primerjava s prijatelji – Za mesta šteje: `total` = vse ure / `recent` = zadnja dva tedna (3.1.2) |
| `fc_view` | `friends` | Primerjava s prijatelji – Najprej pokaži: `friends` = Prijatelji / `together` = En prijatelj / `games` = Igra za igro (3.1.2) |
| `fc_open` | vklop | Primerjava s prijatelji – Ob odprtju strani preberi, kar je prestaro (3.1.2) |
| `fc_free` | vklop | Primerjava s prijatelji – Štej brezplačne igre, ki so bile igrane (3.1.2) |
| `fc_private` | vklop | Primerjava s prijatelji – Naštej tudi prijatelje brez vidnih ur (3.1.2) |
| `fc_played` | izklopljeno | Primerjava s prijatelji – Samo igre, ki sta jih oba igrala (3.1.2) |
| `fc_min_hours` | 0 | Primerjava s prijatelji – Igre: samo od toliko ur (0 = vse) [0–10000] (3.1.2) |
| `fc_skip_games` | – | Primerjava s prijatelji – Izpusti te igre (AppID-ji) (3.1.2) |
| `fc_most` | 0 | Primerjava s prijatelji – Največ toliko prijateljev naenkrat (0 = vsi) [0–2000] (3.1.2) |
| `fc_pause` | 1 | Primerjava s prijatelji – Premor med dvema vprašanjema (sekunde) [0–60] (3.1.2) |
| `fc_hours` | 24 | Primerjava s prijatelji – Ure prijateljev veljajo za sveže toliko ur [1–720] (3.1.2) |
| `fc_hidden` | [] | Primerjava s prijatelji – Te osebe nikoli ne vprašaj (3.1.2) |
| `ng_kind` | `any` | Igralni večer – Kaj zna: `any` = Vse igre za več igralcev / `online` = Prek spleta / `coop` = Skupaj (sodelovanje) / `versus` = Drug proti drugemu / `couch` = Na enem kavču / `lan` = V krajevnem omrežju (3.6.7) |
| `ng_show` | `any` | Igralni večer – Kdo jo ima: `any` = Vse, kar gre / `all` = Imajo jo vsi / `share` = Zadošča en izvod / `buy` = Nekomu manjka (3.6.7) |
| `ng_sort` | `played` | Igralni večer – Vrstni red: `played` = Največ skupnih ur / `fresh` = Najprej malo igrano / `liked` = Najprej najbolje ocenjeno / `name` = Po imenu / `price` = Najprej najcenejše (3.6.7) |
| `ng_played` | `any` | Igralni večer – Doslej igrano: `any` = Nove in znane / `new` = Nova za vse / `known` = Poznajo jo vsi (3.6.7) |
| `ng_missing` | 1 | Igralni večer – Predlagaj nakup, ko igra manjka največ toliko ljudem (0 = nikoli) [0–10] (3.6.7) |
| `ng_price` | 0 | Igralni večer – Predlagaj nakup do te cene na osebo (0 = katerakoli cena) [0–500] (3.6.7) |
| `ng_reviews` | 0 | Igralni večer – Ocene: vsaj toliko odstotkov pozitivnih (0 = poljubno) [0–100] (3.6.7) |
| `ng_share` | vklop | Igralni večer – Štej igre z Remote Play Together, kjer zadošča en izvod (3.6.7) |
| `ng_free` | vklop | Igralni večer – Pokaži brezplačne igre, ki jih mora kdo še dodati (3.6.7) |
| `ng_most` | 2000 | Igralni večer – Trgovino vprašaj o največ toliko igrah [100–20000] (3.6.7) |
| `ng_open` | vklop | Igralni večer – Preberi, kar manjka, takoj ko se skupina spremeni (3.6.7) |
| `ng_names` | vklop | Igralni večer – V kopiranem besedilu povej, komu igra manjka (3.6.7) |
| `ng_skip` | – | Igralni večer – Izpusti te igre (AppID-ji) (3.6.7) |
| `ng_hours` | 24 | Igralni večer – Kar je povedala trgovina, velja toliko ur [1–168] (3.6.7) |
| `fa_by` | `unlocked` | Primerjaj dosežke – Za mesta šteje: `unlocked` = odklenjeni dosežki / `perfect` = igre s 100 % / `average` = povprečna dokončanost (3.2.6) |
| `fa_view` | `friends` | Primerjaj dosežke – Najprej pokaži: `friends` = Prijatelji / `together` = En prijatelj / `games` = Igra za igro (3.2.6) |
| `fa_show` | `all` | Primerjaj dosežke – Pri prijatelju pokaži: `all` = vse igre / `theirs` = več ima prijatelj / `mine` = več imate vi (3.2.6) |
| `fa_open` | vklop | Primerjaj dosežke – Ob odprtju strani preberi, kar je prestaro (3.2.6) |
| `fa_secret` | izklopljeno | Primerjaj dosežke – Pokaži besedilo skritih dosežkov (3.2.6) |
| `fa_started` | izklopljeno | Primerjaj dosežke – Samo igre, ki sta jih oba začela (3.2.6) |
| `fa_min_total` | 0 | Primerjaj dosežke – Igre: samo od toliko dosežkov (0 = vse) [0–5000] (3.2.6) |
| `fa_unplayed` | izklopljeno | Primerjaj dosežke – Vprašaj tudi za igre brez časa igranja (več vprašanj Steamu) (3.2.6) |
| `fa_most` | 0 | Primerjaj dosežke – Največ toliko prijateljev naenkrat (0 = vsi) [0–2000] (3.2.6) |
| `fa_pause` | 1 | Primerjaj dosežke – Premor med dvema vprašanjema (sekunde) [0–60] (3.2.6) |
| `fa_single` | 50 | Primerjaj dosežke – Če Steam odgovarja samo igro za igro: vprašaj za največ toliko iger na prijatelja (0 = nobene) [0–500] (3.2.6) |
| `fa_hours` | 72 | Primerjaj dosežke – Dosežki prijateljev veljajo za sveže toliko ur [1–720] (3.2.6) |
| `boom_timer_seconds` | 120 | Način samouničenja – Varnostni časovnik (sekunde, najmanj 120) (2.6.6) |
| `boom_what` | `idle` | Način samouničenja – Vrsta samouničenja. »Zares« pomeni: Steam zažene igro, kot da bi kliknili Igraj. Programi, orodja in igre, ki še potrebujejo posodobitev, ostanejo zunaj, prav tako vse, kar zadržijo zaščite. Igre, ki tečejo prek drugega zaganjalnika, boste morda morali zapreti sami. `idle` = Idla se celotna knjižnica / `real` = Vse nameščene igre zares / `both` = Oboje: nameščene zares, preostale se idlajo (3.0.2) |
| `boom_phone` | izklopljeno | Način samouničenja – Telefoni smejo zagnati ta način. Izklopljeno (priporočeno): zagnati ga ne more noben telefon, niti skrbniški. Ustavitev vedno deluje. To stikalo je mogoče spremeniti samo tukaj na računalniku. (3.0.2) |
| `boom_real_pause` | 5.0 | Način samouničenja – Prave igre: premor med dvema (sekunde) (3.0.2) |
| `boom_real_max` | 0 | Način samouničenja – Prave igre: največ (0 = vse) (3.0.2) |
| `boom_real_grace` | 10 | Način samouničenja – Prave igre: čas, da se zaprejo same (sekunde) (3.0.2) |
| `boom_kinds` | game, free, app, tool, extra, family | Način samouničenja – Kaj se zažene (2.6.6) |
| `boom_excluded` | izklopljeno | Način samouničenja – Zaženi tudi izključene igre (2.6.6) |
| `boom_wave` | 10 | Način samouničenja – Iger na val (2.6.6) |
| `boom_wave_pause` | 1.0 | Način samouničenja – Premor med dvema valoma (sekunde) (2.6.6) |
| `boom_minutes` | 0 | Način samouničenja – Končaj po (minutah, 0 = dokler ne ustavim) (2.6.6) |
| `boom_min_free_mb` | 0 | Način samouničenja – Zasilna zavora: končaj pod (MB prostega pomnilnika, 0 = izklopljeno) (2.6.6) |
| `boom_low_priority` | vklop | Način samouničenja – Procesor prepusti najprej sistemu Windows in dnevniku (2.6.6) |
| `boom_resume` | vklop | Način samouničenja – Nato nadaljuj s tem, kar je teklo prej (2.6.6) |
| `boom_backup` | vklop | Način samouničenja – Pred zagonom varnostno kopiraj nastavitve in zbirke podatkov (2.6.6) |
| `boom_beat_seconds` | 1.0 | Način samouničenja – Dnevnik sesutja: stanje zapiši vsakih (sekund) (2.6.6) |
| `boom_keep_logs` | 10 | Način samouničenja – Koliko dnevnikov sesutja obdržati (2.6.6) |
| `mw_on` | vklop | Cenovni alarm – Preverjaj cene seznama opazovanih (priporočeno) (2.6.1) |
| `mw_minutes` | 30 | Cenovni alarm – Preveri vsakih … minut (2.6.1) |
| `mw_desktop` | vklop | Cenovni alarm – Sporočilo na tem računalniku (2.6.1) |
| `mw_phone` | vklop | Cenovni alarm – Sporočilo na telefonu (2.6.1) |
| `mw_quiet` | izklopljeno | Cenovni alarm – Tihe ure: v tem času ni alarma (2.6.1) |
| `mw_quiet_from` | 22 | Cenovni alarm – Tišina od (ura) (2.6.1) |
| `mw_quiet_to` | 8 | Cenovni alarm – Tišina do (ura) (2.6.1) |
| `mw_quiet_do` | pozneje | Cenovni alarm – Alarme iz tihih ur (2.6.1) |
| `mw_new_drop` | 10 | Cenovni alarm – Povej mi, ko pade za … % (0 = ne) (2.6.1) |
| `mw_new_rise` | 0 | Cenovni alarm – Povej mi, ko zraste za … % (0 = ne) (2.6.1) |
| `mw_new_days` | 7 | Cenovni alarm – Sprememba šteje v obdobju (2.6.1) |
| `mw_new_once` | izklopljeno | Cenovni alarm – Sproži se samo enkrat, nato se izklopi (2.6.1) |
| `mw_source` | najnižja | Cenovni alarm – Katera cena šteje (2.6.1) |
| `mw_confirm` | 1 | Cenovni alarm – Sproži se šele po toliko zaporednih preverjanjih (2.6.1) |
| `mw_rearm` | 3 | Cenovni alarm – Spet pripravljen na sprožitev, ko se cena vrne za … % (2.6.1) |
| `mw_more` | 10 | Cenovni alarm – Sproži se znova, če se cena premakne za nadaljnjih … % (0 = ne) (2.6.1) |
| `mw_repeat_hours` | 0 | Cenovni alarm – Opominjaj me vsakih … ur, dokler traja (0 = ne) (2.6.1) |
| `mw_min_sold` | 0 | Cenovni alarm – Sproži se samo, če jih je bilo v 24 urah prodanih vsaj toliko (2.6.1) |
| `mw_pause` | 8 | Cenovni alarm – Premor med dvema vprašanjema (sekunde) (2.6.1) |
| `mw_adapt` | vklop | Cenovni alarm – Po »preveč zahtev« se samodejno upočasni (2.6.1) |
| `mw_rest_minutes` | 5 | Cenovni alarm – Premor po »preveč zahtev« (minute, vsakič se podvoji) (2.6.1) |
| `mw_log_most` | 200 | Cenovni alarm – Koliko preteklih alarmov hraniti (2.6.1) |
| `cleanup_steam_leftovers` | vklop | Ostanki Steama |

## Upravljanje s telefonom
| Ključ | Privzeto | Pomen |
|---|---|---|
| `remote_enabled` | izklopljeno | vklop/izklop |
| `remote_port` | 8765 | vrata |
| `remote_address` (2.2.3) | – | Naslov v kodi QR; prazno = prvi (domače omrežje) |
| `remote_tls` | vklop | šifriranje |
| `remote_cert_renew` / `remote_cert_every` / `remote_cert_unit` | `start` / 30 / `days` | obnova potrdila |
| `remote_relay` (2.1.6) | izklopljeno | Doma in zdoma |
| `remote_relay_url` | – | Naslov poštnega predala |
| `remote_relay_access` / `remote_relay_key` | – | Oba ključa poštnega predala, shranjena šifrirano |
| `remote_relay_actions` | vklop | Upravljanje tudi zdoma (izklopljeno: samo ogled) |
| `remote_relay_login` | vklop | Prijava v Steam tudi zdoma |
| `remote_relay_log` | vklop | Dnevnik pokaži tudi zdoma |
| `remote_phones` (2.5.7) | – | Seznanjeni telefoni s svojimi ključi in pravicami, shranjeni šifrirano |
| `remote_new_role` | `control` | Pravice na novo seznanjenih telefonov (`read`, `control`) |
| `remote_relay_admin` | vklop | Skrbniški telefoni smejo telefone upravljati tudi zdoma |
| `remote_control_login` | vklop | Tudi telefoni z »Upravljanje« se smejo prijaviti v Steam |
| `remote_control_settings` (2.9.8) | vklop | Telefoni z »Upravljanje« smejo spreminjati nastavitve programa. Strani o dostopu, prijavah in drugih storitvah vedno potrebujejo skrbniški telefon. |
| `remote_sync_phones` (3.1.5) | vklop | Seznanjeni telefoni, ki smejo spreminjati nastavitve, si delijo nastavitve tega računalnika |
| `remote_friends` (3.2.1) | `all` | Telefoni smejo videti primerjavo s prijatelji: `all` = Vsi seznanjeni telefoni / `control` = Samo telefoni z »Upravljanje« ali »Skrbnik« / `admin` = Samo skrbniški telefoni / `off` = Noben telefon, samo ta računalnik. Imena in ure vaših prijateljev gredo tedaj iz tega računalnika na telefon, vedno po šifrirani povezavi. Telefon ničesar od tega ne shrani. |
| `remote_friend_achievements` (3.2.6) | `same` | Telefoni smejo videti primerjavo dosežkov: `same` = Enako kot pri urah / `all` = Vsi seznanjeni telefoni / `control` = Samo telefoni z »Upravljanje« ali »Skrbnik« / `admin` = Samo skrbniški telefoni / `off` = Noben telefon, samo ta računalnik. Imena vaših prijateljev in njihovi dosežki gredo tedaj iz tega računalnika na telefon, vedno po šifrirani povezavi. Steam oboje tako ali tako pokaže vsakomur, telefon pa ničesar od tega ne shrani. |
| `remote_night` (3.6.7) | `same` | Telefoni smejo videti igralni večer: `same` = Enako kot pri urah / `all` = Vsi seznanjeni telefoni / `control` = Samo telefoni z »Upravljanje« ali »Skrbnik« / `admin` = Samo skrbniški telefoni / `off` = Noben telefon, samo ta računalnik. Imena vaših prijateljev in katere igre imajo gredo nato s tega računalnika na telefon, vedno po šifrirani povezavi. Oboje Steam tako ali tako kaže vsem, telefon pa od tega ne shrani ničesar. |
| `remote_paid` (3.3.0) | `admin` | Kateri telefoni smejo videti plačane cene: `all` = Vsi seznanjeni telefoni / `control` = Samo telefoni z »Upravljanje« ali »Skrbnik« / `admin` = Samo skrbniški telefoni / `off` = Noben telefon, samo ta računalnik. Kaj ste kupili in koliko je takrat stalo, gre iz tega računalnika na te telefone, samo po šifrirani povezavi. Podatki o plačilu se ne berejo in ne pošiljajo. |
| `remote_wishes` (3.3.3) | `all` | Kateri telefoni smejo videti seznam želja: `all` = Vsi seznanjeni telefoni / `control` = Samo telefoni z »Upravljanje« ali »Skrbnik« / `admin` = Samo skrbniški telefoni / `off` = Noben telefon, samo ta računalnik. Seznam, njegove cene in vaše želje gredo potem iz tega računalnika na te telefone, samo po šifrirani povezavi. Za spremembo želje je potreben telefon, ki sme upravljati. |
| `remote_saves` (3.3.4) | `all` | Kateri telefoni smejo videti varnostne kopije shranjenih iger: `all` = Vsi seznanjeni telefoni / `control` = Samo telefoni z »Upravljanje« ali »Skrbnik« / `admin` = Samo skrbniški telefoni / `off` = Noben telefon, samo ta računalnik. Na te telefone gredo samo imena iger ter datum in velikost varnostnih kopij, nikoli datoteka. Telefon, ki sme upravljati, lahko tudi začne varnostno kopiranje. |
| `remote_level` (3.3.5) | `all` | Kateri telefoni smejo videti raven Steam: `all` = Vsi seznanjeni telefoni / `control` = Samo telefoni z »Upravljanje« ali »Skrbnik« / `admin` = Samo skrbniški telefoni / `off` = Noben telefon, samo ta računalnik. Na te telefone gredo vaša raven, vaše točke XP in značke najcenejše poti. Telefon, ki sme upravljati, lahko tudi naroči računalniku, naj znova vpraša Steam. |
| `remote_steam_check` (3.3.7) | `all` | Telefoni smejo videti preverjanje Steama: `all` = Vsi seznanjeni telefoni / `control` = Samo telefoni z »Upravljanje« ali »Skrbnik« / `admin` = Samo skrbniški telefoni / `off` = Noben telefon, samo ta računalnik. Stran pokaže samo, kateri odgovori so po pričakovanjih, nikoli, kaj v njih piše. |
| `remote_shots` (3.3.8) | `all` | Kateri telefoni smejo videti, koliko posnetkov zaslona je: `all` = Vsi seznanjeni telefoni / `control` = Samo telefoni z »Upravljanje« ali »Skrbnik« / `admin` = Samo skrbniški telefoni / `off` = Noben telefon, samo ta računalnik. Na te telefone gredo samo imena iger, števila, datumi in velikosti. Telefon, ki sme upravljati, lahko tudi naroči kopiranje novih slik. |
| `remote_shot_pics` (3.3.8) | `off` | Kateri telefoni smejo videti majhne slike posnetkov zaslona: `all` = Vsi seznanjeni telefoni / `control` = Samo telefoni z »Upravljanje« ali »Skrbnik« / `admin` = Samo skrbniški telefoni / `off` = Noben telefon, samo ta računalnik. Izklopljeno, dokler ne vklopite, saj lahko posnetki zaslona kažejo klepete ali imena. Pošlje se samo Steamov mali predogled, širok približno 200 pikslov, po šifrirani povezavi in samo, ko v aplikaciji odprete igro. Telefon ga ne shrani. |
| `remote_room` (3.4.0) | `all` | Kdo vidi pogone in nameščene igre: `all` = Vsi seznanjeni telefoni / `control` = Samo telefoni z »Upravljanje« ali »Skrbnik« / `admin` = Samo skrbniški telefoni / `off` = Noben telefon, samo ta računalnik. Telefon dobi kratko ime vsakega pogona, njegov prosti prostor ter ime, velikost, vaše ure, zadnje igranje in starost varnostne kopije shranjenih iger za vsako igro. Brez map. S telefona ni mogoče odstraniti ničesar. |
| `remote_diary` (3.4.1) | `all` | Kdo vidi dnevnik igranja: `all` = Vsi seznanjeni telefoni / `control` = Samo telefoni z »Upravljanje« ali »Skrbnik« / `admin` = Samo skrbniški telefoni / `off` = Noben telefon, samo ta računalnik. Telefon izve, kdaj ste igrali katero igro in kako dolgo, ter prave ure vaše knjižnice. S telefona ni mogoče ničesar spremeniti ali izbrisati. |
| `remote_trophies` (3.4.3) | `all` | Vitrina trofej na telefonih: `all` = Vsi seznanjeni telefoni / `control` = Samo telefoni z »Upravljanje« ali »Skrbnik« / `admin` = Samo skrbniški telefoni / `off` = Noben telefon, samo ta računalnik. Telefon dobi imena vaših najredkejših dosežkov z njihovimi igrami, točke in vsote. Skrite igre ostanejo zunaj. |
| `remote_pile` (3.4.4) | `all` | Kdo vidi kup sramote: `all` = Vsi seznanjeni telefoni / `control` = Samo telefoni z »Upravljanje« ali »Skrbnik« / `admin` = Samo skrbniški telefoni / `off` = Noben telefon, samo ta računalnik. Telefon dobi imena vaših iger z njihovim stanjem, vaše ure, čas prehoda in kdaj ste nazadnje res igrali. Nastavi lahko tudi stanje igre. |
| `remote_gone` (3.4.7) | `all` | Igre, ki niso več naprodaj, na telefonih: `all` = Vsi seznanjeni telefoni / `control` = Samo telefoni z »Upravljanje« ali »Skrbnik« / `admin` = Samo skrbniški telefoni / `off` = Noben telefon, samo ta računalnik. Telefon dobi imena teh iger, od kdaj jih ni več in vaše ure v njih, na željo tudi tiste s seznama želja. Skrite igre ostanejo zunaj. |
| `remote_addons` (3.4.9) | `all` | DLC-ji vaših iger na telefonih: `all` = Vsi seznanjeni telefoni / `control` = Samo telefoni z »Upravljanje« ali »Skrbnik« / `admin` = Samo skrbniški telefoni / `off` = Noben telefon, samo ta računalnik. Telefon dobi imena in cene manjkajočih DLC-jev ter koliko DLC-jev imate pri posamezni igri. Skrite igre ostanejo zunaj. |
| `remote_launch` (3.5.0) | `control` | Zagonske možnosti na telefonih: `all` = Vsi seznanjeni telefoni / `control` = Samo telefoni z »Upravljanje« ali »Skrbnik« / `admin` = Samo skrbniški telefoni / `off` = Noben telefon, samo ta računalnik. Samo za branje: zagonske možnosti lahko zaženejo poljuben program, zato se spreminjajo samo na računalniku. Gesla in ključi v njih so počrnjeni, skrite igre ostanejo zunaj. |
| `remote_players` (3.5.2) | `all` | Število igralcev na telefonih: `all` = Vsi seznanjeni telefoni / `control` = Samo telefoni z »Upravljanje« ali »Skrbnik« / `admin` = Samo skrbniški telefoni / `off` = Noben telefon, samo ta računalnik. Telefon dobi imena vaših iger, koliko ljudi jih igra, in vaše ure. Skrite igre ostanejo zunaj. |
| `remote_cloud` (3.5.3) | `all` | Steam Cloud na telefonih: `all` = Vsi seznanjeni telefoni / `control` = Samo telefoni z »Upravljanje« ali »Skrbnik« / `admin` = Samo skrbniški telefoni / `off` = Noben telefon, samo ta računalnik. Telefoni vidijo igre s številom in velikostjo datotek, nikoli pa imen ali vsebine datotek. Kopije gredo vedno na računalnik. Skrite igre ostanejo zunaj. |
| `remote_jotter` (3.5.5) | `control` | Opombe o igrah na telefonih: `all` = Vsi seznanjeni telefoni / `control` = Samo telefoni z »Upravljanje« ali »Skrbnik« / `admin` = Samo skrbniški telefoni / `off` = Noben telefon, samo ta računalnik. Telefon dobi vse, kar ste napisali, vaše ocene, stanja in vaše ure, vedno šifrirano. Ničesar od tega ne shrani. Telefoni, ki smejo upravljati, lahko tudi pišejo. Skrite igre ostanejo zunaj. |
| `remote_shops` (3.5.6) | `all` | Igre iz drugih trgovin na telefonih: `all` = Vsi seznanjeni telefoni / `control` = Samo telefoni z »Upravljanje« ali »Skrbnik« / `admin` = Samo skrbniški telefoni / `off` = Noben telefon, samo ta računalnik. Telefon dobi imena, trgovine, podatek, ali je igra nameščena, vaše ure in ujemanje s Steamom. Mape ne dobi nikoli. Skrite igre ostanejo zunaj. |
| `remote_companions` (3.5.8) | `control` | Programi za igre na telefonih: `all` = Vsi seznanjeni telefoni / `control` = Samo telefoni z »Upravljanje« ali »Skrbnik« / `admin` = Samo skrbniški telefoni / `off` = Noben telefon, samo ta računalnik. Telefon vidi imena programov, ali so odprti in kaj se je zgodilo nazadnje, nikoli pa datoteke ali mape. Telefoni, ki smejo upravljati, lahko program vklopijo ali izklopijo. Dodati ali zagnati ga ne morejo. |
| `remote_mods` (3.5.9) | `all` | Modifikacije iz Delavnice na telefonih: `all` = Vsi seznanjeni telefoni / `control` = Samo telefoni z »Upravljanje« ali »Skrbnik« / `admin` = Samo skrbniški telefoni / `off` = Noben telefon, samo ta računalnik. Telefoni vidijo modifikacije s stanjem in velikostjo, nikoli pa mape tega računalnika. Kopije so vedno na računalniku. Skrite igre ostanejo skrite. |
| `remote_downloads` (3.4.6) | `all` | Kdo vidi prenose v Steamu: `all` = Vsi seznanjeni telefoni / `control` = Samo telefoni z »Upravljanje« ali »Skrbnik« / `admin` = Samo skrbniški telefoni / `off` = Noben telefon, samo ta računalnik. Telefon dobi imena in velikosti tega, kar Steam prenaša in je prenesel, hitrost in ali se idlanje umika. Map ne. Telefon, ki sme upravljati, lahko idlanje umakne ali nadaljuje. |
| `remote_read_log` | vklop | Telefoni s »Samo ogled« smejo videti dnevnik |
| `remote_phone_note` | vklop | Sporočilo v tem računalniku, ko se telefon seznani |
| `remote_away_days` | 0 | Odjavi telefone, ki jih ni bilo toliko dni (0 = nikoli) |
| `remote_patch_show` (2.9.4) | vklop | Za telefone Android pokaži datum varnostne posodobitve |
| `remote_patch_days` | 90 | Označi varnostne posodobitve, starejše od toliko dni (0 = nikoli) |
| `remote_relay_pair` (2.7.2) | vklop | Nove telefone seznani prek poštnega predala |
| `remote_invite_minutes` | 10 | Seznanitev od koderkoli: minute do poteka kode QR |
| `remote_invite_phones` | 1 | Seznanitev od koderkoli: telefonov, ki jih spusti noter ena koda QR |
| `chat_on` (2.5.8) | vklop | Sporočila med tem računalnikom in telefoni |
| `chat_between` | vklop | Telefoni si smejo pisati med seboj |
| `chat_read_only` | vklop | Telefoni, ki smejo samo gledati, smejo pisati |
| `chat_road` | vklop | Tudi zdoma, prek vašega nabiralnika Cloudflare |
| `chat_receipts` | vklop | Drugim povej, kaj sem prebral/a |
| `chat_sound` | vklop | Zvok ob novih sporočilih |
| `chat_secret` | izklopljeno | Zakrij nova sporočila (strogo zaupno) |
| `chat_enter` | vklop | Enter pošlje, Shift + Enter naredi novo vrstico |
| `chat_note` | `name` | Obvestilo o novih sporočilih (`off`, `some`, `name`, `full`) |
| `chat_burn` | 0 | Nova sporočila se po branju uničijo sama (`0`, `10`, `60`, `3600`, `86400`) |
| `chat_keep_days` | 0 | Sporočila v tej napravi izbriši po (`0`, `1`, `7`, `30`, `90`, `365`) |
| `chat_days` | 14 | Nedostavljena sporočila čakajo (`1`, `7`, `14`, `30`) |
| `chat_key_days` | 7 | Nov ključ za pisma po (`1`, `7`, `30`) |
| `chat_sync_what` (2.9.5) | `note, receipts, secret, burn, keep, keys, groups` | Enake nastavitve v vseh napravah: Deljeno iz Sporočil (`note` = Obvestilo o novih sporočilih, `receipts` = Drugim povej, kaj sem prebral/a, `secret` = Zakrij nova sporočila (strogo zaupno), `burn` = Nova sporočila se po branju uničijo sama, `keep` = Sporočila v tej napravi izbriši po, `keys` = Nov ključ za pisma po, `groups` = Skupine spreminjaj iz vsake naprave) |
| `chat_sync_more` (2.9.7) | `news_others, news_tests, net_ask, update_told, update_back` | Enake nastavitve v vseh napravah: Deljeno iz drugih nastavitev (`news_others` = `update_log_others`, `news_tests` = `update_log_tests`, `net_ask` = `net_public_ip`, `update_told` = `update_tell_after`, `update_back` = `update_back_updates`) |
| `ping_keep` (2.3.3) | vklop | Vodi zgodovino pingov |
| `ping_keep_days` | 365 | Pinge hrani (dni). 0 = za vedno. Hrani se največ 4.000 najnovejših meritev. |
| `nb_way` (2.9.6) | `calm` | Kdaj naj sporočilo pride? `calm` = Združeno, takoj ko ne prihaja nič novega (priporočeno), `every` = Združeno, v stalnem razmiku, `daily` = Združeno, enkrat na dan, `each` = Takoj, vsako posebej (veliko sporočil) |
| `nb_kinds` | `free, game` | Kaj se združi: `free` = Dodani novi brezplačni paketi, `game` = Igra je dosegla svoj cilj, `other` = Vse drugo (dogodki Steam, cene, izpad interneta …) |
| `nb_quiet_minutes` / `nb_max_minutes` | 5 / 60 | Nič novega že (minut) / A ne čakaj dlje kot (minut) |
| `nb_every_minutes` / `nb_hour` | 60 / 18 | Razmik (minute) / Ob tej uri (0–23) |
| `nb_names` | 5 | Navedi toliko paketov ali iger (0 = samo število) |
| `nb_ver_way` (4.0.2) | `pace` | Nove različice tega programa: `pace` = Prva takoj, naslednje skupaj (priporočeno), `daily` = Združeno, enkrat na dan, `each` = Takoj, vsako posebej (veliko sporočil) |
| `nb_ver_hours` / `nb_ver_hour` | 6 / 18 | Naslednje sporočilo najprej po (urah) / Ob tej uri (0–23) |
| `push_enabled` (1.8.8) | izklopljeno | Pošiljaj sporočila na telefon |
| `push_tell` | `game, finished, stopped, standby, free, notice, offline` | Kaj sporočati: `game` = Igra je dosegla svoj cilj, `finished` = Vse končano, `stopped` = Ustavljeno, čeprav je še kaj ostalo, `standby` = Čakanje na nove igre, `free` = Dodani novi brezplačni paketi, `notice` = Dogodki Steam (razprodaje, nalepke, datumi), `offline` = Alarm: računalnik ni več dosegljiv, `started` = Nekaj je bilo zagnano |
| `push_topic` | – | Zasebni kanal (v tajnosti kot geslo) |
| `push_server` / `push_token` | `https://ntfy.sh` / – | strežnik ntfy / Žeton za dostop (neobvezno) |
| `push_offline_minutes` / `push_offline_running` | 30 / vklop | Alarm za nedosegljivost po (minutah) / Alarm za nedosegljivost samo, dokler kaj teče |
| `push_names` / `push_pc_name` | vklop / izklop | Navedi imena iger / Navedi ime tega računalnika |
| `push_collect_minutes` | 5 | Končane igre zbiraj (minut, 0 = povej takoj) |
| `push_priority` | 3 | Pomembnost (1 = brez zvoka, 5 = nujno) |
| `push_quiet` / `push_quiet_from` / `push_quiet_to` | izklopljeno / 22 / 8 | Tihe ure: prispejo brez zvoka / Tišina od (ura) / Tišina do (ura) |
| `push_alarm_loud` | izklopljeno | Alarm za nedosegljivost se lahko oglasi tudi takrat |
| `push_day_max` | 100 | Največ sporočil na dan |
| `push_click` | vklop | Dotik sporočila odpre našo aplikacijo na telefonu |
| `out_discord_on` / `out_telegram_on` / `out_home_on` / `out_web_on` | izklopljeno | Novice v Discord, Telegram in drugam – Novice pošiljaj sem (2.6.0) |
| `out_discord_tell` / `out_telegram_tell` / `out_home_tell` / `out_web_tell` | `game, finished, stopped, standby, free, event, check, limit, net, morning, price, giveaway, release, news, power, paid, cards, wish, saves, level, steam, shots, room, diary, trophy, pile, download, gone, addon, players, cloud, mods, shops` | Kaj sporočati: `game` = Igra je dosegla svoj cilj, `finished` = Vse končano, `stopped` = Ustavljeno, čeprav je še kaj ostalo, `standby` = Čakanje na nove igre, `free` = Dodani novi brezplačni paketi, `event` = Dogodki Steam (razprodaje, nalepke, datumi), `check` = Alarmna žica: spremljaj čas igranja, `limit` = Vsa mesta Steama so zasedena, `net` = Izpad interneta, `morning` = Jutranje poročilo, `price` = Cenovni alarm, `giveaway` = Brezplačne igre v drugih trgovinah, `release` = Koledar izidov, `news` = Novice vaših iger, `power` = Spanje računalnika, `started` = Nekaj je bilo zagnano, `paid` = Plačane cene (3.3.0), `cards` = Čuvaj kart (3.3.1), `wish` = Seznam želja in alarm za ponudbe (3.3.3), `saves` = Shranjene igre varnostno kopiraj samodejno (3.3.4), `level` = Raven Steam (3.3.5), `steam` = Preverjanje Steama (3.3.7), `shots` = Posnetke zaslona kopiraj samodejno (3.3.8), `room` = Sprosti prostor na polnih pogonih (3.4.0), `diary` = Dnevnik igranja (3.4.1), `trophy` = Vitrina trofej (3.4.3), `pile` = Kup sramote (3.4.4), `download` = Prenosi v Steamu (3.4.6), `gone` = Ni več naprodaj (3.4.7), `addon` = DLC-ji vaših iger (3.4.9), `players` = Število igralcev (3.5.2), `cloud` = Shranjene igre v Steam Cloud (3.5.3), `mods` = Modifikacije iz Delavnice (3.5.9), `shops` = Igre iz drugih trgovin (3.5.6) |
| `out_discord_names` / `out_telegram_names` / `out_home_names` / `out_web_names` | vklop | Navedi imena iger |
| `out_discord_silent` / `out_telegram_silent` / `out_home_silent` / `out_web_silent` | izklopljeno | Vedno prispejo brez zvoka |
| `out_discord_url` / `out_discord_card` | – / vklop | Discord: URL webhooka (ohranite ga v tajnosti) / Kot barvna kartica namesto navadnega besedila |
| `out_telegram_token` / `out_telegram_chat` / `out_telegram_topic` | – / – / 0 | Telegram: Žeton vašega bota / Številka klepeta ali @kanal / Tema skupine (številka, 0 = brez) |
| `out_home_way` | `panel` | Home Assistant: Prispe kot: `panel` = Obvestilo v Home Assistantu, `notify` = Sporočilo napravi (notify), `event` = Dogodek za avtomatizacije, `webhook` = Webhook (brez žetona) |
| `out_home_url` / `out_home_token` / `out_home_service` / `out_home_hook` | – | Naslov Home Assistanta / Dolgotrajni žeton za dostop / Storitev, na primer mobile_app_my_phone / ID webhooka (ohranite ga v tajnosti) |
| `out_web_url` / `out_web_token` | – | Vaš naslov (webhook): Naslov (https://…) / Žeton za dostop (neobvezno, poslan kot Bearer) |
| `out_web_form` | `json` | Oblika: `json` = JSON z vsemi podrobnostmi, `slack` = Slack (tudi Mattermost, Rocket.Chat), `text` = Navadno besedilo |
| `out_home_alive` / `out_web_alive` | 0 | Znak življenja vsakih (minut, 0 = brez) |
| `out_quiet` / `out_quiet_from` / `out_quiet_to` | izklopljeno / 22 / 8 | Tihe ure: prispejo brez zvoka / Tišina od (ura) / Tišina do (ura) |
| `out_collect_minutes` / `out_pc_name` / `out_day_max` | 5 / izklopljeno / 200 | Končane igre zbiraj (minut, 0 = povej takoj) / Navedi ime tega računalnika / Največ sporočil na dan |
| `phone_login` (2.0.3) | vklop | Prijava v Steam s telefonom: Dovoli prijavo s telefonom |
| `phone_login_keep` | vklop | To prijavo hrani šifrirano in jo obnavljaj samodejno |
| `phone_login_notify` | vklop | Telefonu povej, ko je potrebna prijava |
| `phone_login_screen` | vklop | Kodo QR pokaži na zaslonu računalnika |
| `phone_login_warn` | vklop | Pravočasno opozori, ko se prijava ne more več obnoviti sama |
| `phone_login_minutes` | 5 | Na potrditev čakaj (minut) (1–30) |
| `phone_login_name` | – | Ime, ki ga Steam pokaže za ta računalnik (prazno = samodejno) |
| `morning_enabled` (1.9.6) | vklop | Jutranje poročilo: Pošlji poročilo |
| `morning_hour` / `morning_minute` | 8 / 0 | Ura (0–23) / Minuta (0–59) |
| `morning_days` | [0,1,2,3,4,5,6] | V teh dneh |
| `morning_late_hours` | 6 | Računalnik je bil ugasnjen: vseeno pošlji do toliko ur pozneje (0 = samo ob pravem času) |
| `morning_parts` | `hours, games, free, ach, errors, now, total, joke` | Kaj je v njem: `hours` = Igrane ure, `games` = Igre z največ urami, `free` = Nove brezplačne igre, `ach` = Novi dosežki, `errors` = Napake, `now` = Kaj pravkar teče, `total` = Skupni čas igranja, `joke` = Sklepna opazka |
| `morning_top` | 3 | Največ imen v vrstici |
| `morning_skip_empty` | izklopljeno | Ne pošlji ničesar, če se ni zgodilo nič |
| `morning_phone` / `morning_desktop` | vklop / izklop | Sporočilo na telefonu / Sporočilo na tem računalniku |
| `morning_push_names` | izklopljeno | Imena iger pošlji tudi prek tujega strežnika za potisna obvestila (ntfy) |

## Pomočniki UI (MCP)
| Ključ | Privzeto | Pomen |
|---|---|---|
| `ai_enabled` | izklopljeno | pomočniki UI vklop/izklop |
| `ai_control` | izklopljeno | dovoli upravljanje (izklopljeno = samo branje) |
| `ai_port` | 8766 | vrata (samo 127.0.0.1) |
| `ai_key` | – | ključ končne točke |
| `ai_blocked_tools` | `[]` | Kaj sme uporabljati UI: Če kaj odkljukate, tega ne vidi več nobena aplikacija UI. Vse obkljukano = priporočeno. |
| `ai_max_page` | 200 | Največ vnosov na odgovor (10–1000) |
| `ai_lock_tries` | 10 | Napačni ključi do zaklepa (3–100) |
| `ai_lock_seconds` | 60 | Čas zaklepa v sekundah (10–3600) |
| `ai_plugin_link` | izklopljeno | Razširitev/vtičnik Claude naj naslov in ključ najde sam (datoteka samo za vaš uporabniški račun) |

## Razširitev brskalnika (2.7.8)

Na straneh Steama v vašem brskalniku pokaže, kako daleč je igra tukaj: ure, cilj, dosežki, teče ali ne. En klik jo zažene ali ustavi.

| Ključ | Privzeto | Pomen |
|---|---|---|
| `browser_enabled` | izklopljeno | Spusti noter razširitev brskalnika |
| `browser_control` | vklop | Razširitev sme zaganjati in ustavljati igre. Izklopljeno: samo gleda. Dosežkov nikoli ne more odkleniti, izpuščene igre pa ostanejo izpuščene. |
| `browser_port` | 8767 | vrata (samo 127.0.0.1) |
| `browser_key` | – | ključ končne točke |
| `browser_lock_tries` | 10 | Napačni ključi do zaklepa (3–100) |
| `browser_lock_seconds` | 60 | Čas zaklepa v sekundah (10–3600) |

## Ukazna vrstica in strežniški način (1.5.5)
| Ključ | Privzeto | Pomen |
|---|---|---|
| `cli_enabled` | vklop | To okno odgovarja ukazni vrstici (priporočeno) |
| `cli_achievements` | vklop | Ukazi smejo začeti odklepati dosežke (vsakič samo z --yes) |
| `server_start` | `playtime` | Strežniški način zažene `playtime` / `achievements` / `both` / `resume` / `none` |
| `server_wait_minutes` | 10 | Minut čakanja na Steam in njegovo prijavo ob zagonu (0 = za vedno) |
| `server_check_seconds` | 60 | Sekund med dvema pogledoma, ali je Steam še tu (0 = nikoli) |
| `server_status_minutes` | 30 | Minut med dvema vrsticama stanja v dnevniku (0 = nikoli) |
| `server_exit_when_done` | izklopljeno | Strežniški način končaj, ko ni več česa početi |
| `server_remote` | vklop | Strežniški način streže tudi upravljanju s telefonom (ko je vklopljeno) |
| `server_ai` | vklop | Strežniški način streže tudi pomočnikom UI (ko so vklopljeni) |

## Predpomnilniki
**Vse pod Nastavitve → »Predpomnilnik in katalog Steam«:** možnosti za inventar, zgodovino, tržne cene, pakete iger, ProtonDB, čas prehoda, deleže dosežkov, družino, lestvice, pinge in slike so bile raztresene po drugih straneh in oknih. Preselile so se sem, razvrščene po temah; vse vaše vrednosti ostanejo, kot so bile. (2.4.3)

| Ključ | Privzeto | Pomen |
|---|---|---|
| `cache_storage` | `file` | `file` = `steam_cache.db`, `memory` = samo v pomnilniku, po vsakem zagonu zgrajeno na novo (1.3.1) |
| `catalog_memory` | `auto` | koliko kataloga Steam je v RAM-u: `full` = vse, `part` = samo dejavni del, `auto` = odvisno od vgrajenega RAM-a (2.0.2) |
| `catalog_memory_auto_gb` | `24` | `auto`: vse v RAM-u od toliko GB naprej (2–1024) |
| `catalog_memory_entries` | `5000` | `part`: aplikacije, katerih polni podatki ostanejo v RAM-u (500–400000) |
| `cache_refresh` | `{}` | pravilo osveževanja za vsak predpomnilnik: `auto`, `never` ali vsakih N `minutes`/`hours`/`days`, ko je popoln; najmanj 60 min (katalog, preverjanje profila, brezplačni paketi) ali 15 min (1.3.1) |
| `catalog_prices` | `false` | za vsako plačljivo aplikacijo v katalogu hrani trenutno in doslej najnižjo ceno, največ enkrat na dan (1.3.1) |
| `profile_scan_scope` | `catalog` | katere igre zajema preverjanje po profilu Steam: `library` = samo vašo knjižnico, `catalog` = vašo knjižnico, nato preostali katalog Steam (priporočeno); njegovi odgovori ostanejo sveži najmanj 7 dni, ne glede na to, kaj pravi `cache_refresh` (1.4.6) |
| `profile_page_delay` | `2.0` | sekunde med dvema stranema trgovine pri preverjanju profila Steam, 1–60 (1.4.6) |

## Urniki idlanja
| Ključ | Privzeto | Pomen |
|---|---|---|
| `schedule_enabled` | `false` | urniki vklop/izklop (1.3.8) |
| `schedule_rules` | `[]` | do 50 pravil: `name`, `enabled`, `action` (`allow`/`block`), `days` (0 = ponedeljek), `start`/`end` (`HH:MM`, konec pred začetkom = čez polnoč, enako = ves dan), `modes` (`playtime`, `achievements`, `cards`, `free`), `date_from`/`date_until` (`YYYY-MM-DD[ HH:MM]`), `max_parallel` (0 = brez spremembe) |
| `schedule_modes` | `{}` | po funkcijah: `outside` (`pause`, `stop`, `ignore`) in `auto_start` |
| `schedule_log` | `true` | vsak preklop zapiši v dnevnik |
| `schedule_apply_parallel` | `true` | pravila smejo znižati število iger hkrati |

## Dnevnik
| Ključ | Privzeto | Pomen |
|---|---|---|
| `debug_log_level` | `important` | `off` / `important` / `all` |
| `log_rotate_mb` | 10 | dnevnik razdeli pri tej velikosti, 0 = nikoli |
| `log_keep_files` | 3 | koliko starih delov se hrani, 0 = vsi |

## Urejevalnik statistike in dosežkov (1.3.7)
| Ključ | Privzeto | Pomen |
|---|---|---|
| `stats_editor_enabled` | `true` | ponudi urejevalnik statistike (desni klik → *Uredi statistiko*) |
| `stats_confirm` | `always` | vprašaj pred shranjevanjem: `always` / `warnings` / `never` |
| `stats_respect_limits` | `true` | upoštevaj najmanjšo/največjo vrednost igre |
| `stats_respect_increment_only` | `true` | upoštevaj »sme samo naraščati« (`false` = samo opozori) |
| `stats_respect_max_change` | `true` | opozori na skoke, večje od tistih, ki jih igra dovoli na shranjevanje |
| `stats_edit_protected` | `false` | vseeno spreminjaj zaščiteno statistiko |
| `stats_show_protected` / `stats_show_avgrate` | `true` / `true` | pokaži zaščiteno statistiko / povprečne vrednosti |
| `stats_warn_percent` / `stats_warn_absolute` | 1000 / 1000000 | opozori od spremembe za toliko odstotkov / za toliko, 0 = nikoli |
| `stats_backup` / `stats_backup_keep` | `true` / 20 | pred shranjevanjem naredi varnostno kopijo / koliko kopij se hrani na igro, 0 = vse |
| `stats_reset_enabled` / `stats_reset_achievements_too` | `false` / `false` | pokaži *Ponastavi vse* / ponastavi tudi dosežke |
| `stats_save_wait_seconds` | 5 | koliko sekund počakati, da Steam shrani |
| `stats_float_decimals` | 2 | prikazane decimalke |
| `achv_confirm` / `achv_fetch_percent` | `true` / `true` | vprašaj pred odklepanjem/zaklepanjem / naloži svetovne odstotke |
| `achv_default_filter` | `all` | filter ob odprtju: `all` / `unlocked` / `locked` / `reachable` / `closed` |
| `achv_allow_protected` | `false` | vseeno spreminjaj zaščitene dosežke |
| `achv_allow_closed` | `false` | Poskusi tudi dosežke manjkajočih DLC-jev in arhivirane (2.5.9) |
