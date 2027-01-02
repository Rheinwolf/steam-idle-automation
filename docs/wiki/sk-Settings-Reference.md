# Prehľad nastavení

Všetky nastavenia sú uložené v `config.json` v priečinku s údajmi. Názov v tvare `code` je kľúč v súbore.

Na širokej obrazovke ukazuje stránka Nastavenia svoje skupiny až v troch stĺpcoch: Python od šírky okna asi 2100 px (dva od 1300 px). Užšie okná ostanú pri jednom stĺpci.

## Všeobecné
| Kľúč | Predvolené | Význam |
|---|---|---|
| `api_key` | prázdne | Kľúč Steam Web API (voliteľný, 32 znakov) |
| `steam_id` | automaticky | váš 17-miestny SteamID64 |
| `language` | automaticky | jazyk programu: prázdne = jazyk systému (inak angličtina), alebo jeden z `en` `de` `fr` `es` `it` `pt-BR` `nl` `pl` `ru` `uk` `tr` `ja` `zh-CN` `zh-TW` `ko` `ar` `hi` `id` `vi` `th` `bn` `ur` `es-419` `pt-PT` `ms` `cs` `hu` `ro` `sv` `el` `bg` `da` `fi` `nb` `hr` `sk` `lt` `sl` `lv` `et` `ga`; platí po reštarte (1.4.0) |
| `language_autofetch` | zapnuté | Chýbajúce jazyky sťahovať automaticky. Zvolený jazyk, jazyk, ktorý je po aktualizácii zastaraný, a jazyk telefónu, ktorý si ho pýta. Bez toho len vtedy, keď to poviete. (3.6.0) |
| `setup_show` | `first` | Ukázať sprievodcu nastavením: `first` (Len prvýkrát), `always` (Pri každom spustení), `never` (Nikdy). Prejde krok za krokom najdôležitejšie nastavenia. Po spustení s počítačom ani po aktualizácii sa nikdy neotvorí sám. (2.9.1) |
| `steam_path` | automaticky | Priečinok Steamu |
| `steam_library` | `steamclient` | `steamclient` = Vlastný `steamclient64.dll` Steamu (odporúčané); `game` = ladenie: `steam_api64.dll` niektorej hry, inak vlastný súbor Steamu. Zo starého `auto` sa stane `steamclient` |
| `check_updates` | zapnuté | `update_mode` = `off`: Nové verzie hľadať ďalej a len mi o nich povedať |
| `update_mode` | `load` | Automatické aktualizácie: `off` = Vypnuté, `load` = Len načítať a dať vedieť, keď je aktualizácia pripravená (odporúčané), `auto` = Nainštalovať samo, bežiace hry pokračujú (1.7.7) |
| `update_check_start` / `update_check_plan` | true / `every` | Hľadať aktualizácie pri spustení programu / Kým beží, hľadať aktualizácie: `every` = Znova a znova po určitom čase (odporúčané), `push` = Hneď ako verzia vyjde (push) (1.7.7, 1.8.5) |
| `update_check_every` / `update_check_unit` | 6 / `hours` | Pozrieť sa každých (1–999) / Jednotka: `minutes` = minút, `hours` = hodín, `days` = dní, `weeks` = týždňov, `months` = mesiacov (30 dní) (1.7.7) |
| `update_push_rest_hours` / `update_push_spread_seconds` | 24 / 30 | Push: pre istotu sa pozrieť aj každých (hodín) / Push: po správe počkať náhodný čas najviac (sekúnd) (1.8.5) |
| `update_install_when` / `update_quiet_minutes` | `unused` / 5 | Vhodná chvíľa: `unused` = Keď som tento program už chvíľu nepoužil či nepoužila (odporúčané), `away` = Keď pri PC nikto nie je (žiadna myš, žiadna klávesnica), `no_games` = Keď tu nebeží žiadna hra, `start` = Len tesne po spustení programu, `now` = Hneď, ako je načítaná / Počkať na toľkoto času bez používania (minúty) (1.7.7) |
| `update_hours_on` / `update_hours_from` / `update_hours_to` | false / 2 / 7 | Inštalovať len v určitých hodinách dňa / Od (hodina, 0 až 23) / Do (hodina, 0 až 23) (1.7.7) |
| `update_countdown_seconds` / `update_later_hours` / `update_tell_after` | 30 / 4 / true | Ohlásiť ju toľkoto vopred (sekundy, 0 = vôbec) / „Neskôr“ znamená: opýtať sa znova po (hodinách) / Potom mi povedať, čo sa nainštalovalo (1.7.7) |
| `qt_update_note` | `system` | Ukazovať upozornenia na aktualizácie: `system` = Ako upozornenie Windows, `window` = V okne programu, `both` = Oboje. Ak si Windows upozornenie nechá pre seba (vypnuté, režim sústredenia), objaví sa v okne. (2.3.5) |
| `qt_title_update` / `qt_title_log` | true / true | Tlačidlo aktualizácie v záhlaví okna / Tlačidlo zoznamu zmien v záhlaví okna (2.3.5) |
| `qt_title_click` | `now` | Kliknutie na „Aktualizovať na v…“: `now` = Hneď aktualizuje, `window` = Najprv ukáže, čo je nové (2.3.5) |
| `qt_update_card` | true | Malá karta, kým je okno preč kvôli aktualizácii. Hovorí, že prebieha aktualizácia. Neukáže sa, ak bolo okno skryté alebo minimalizované. (2.3.5) |
| `update_min_age_hours` / `update_min_gap_hours` | 0 / 0 | Inštalovať len verzie, ktoré sú vonku aspoň (hodín) / Medzi dvoma automatickými aktualizáciami nechať aspoň (hodín) (1.7.7) |
| `update_unfinished` | `previous` | Keď sa najnovšia verzia ešte zostavuje: `previous` = Vziať najnovšiu hotovú verziu (odporúčané), `wait` = Počkať na najnovšiu verziu, `early` = Vziať ju, hneď ako je súbor pre toto PC (1.7.1) |
| `update_pending_minutes` | 15 | Kým sa verzia zostavuje, pozrieť sa znova každých (minút) (1.7.1) |
| `update_log_language` / `update_log_others` / `update_log_tests` | "" / false / false | Jazyk zoznamu zmien („“ = Rovnaký ako program) / Zoznam zmien: ukazovať aj aplikáciu v telefóne / Zoznam zmien: ukazovať aj riadky o nových testoch (1.7.1) |
| `update_back_updates` | „stay“ | Automatické aktualizácie po návrate na staršiu verziu: `stay` = Vypnuté, ale o nových verziách mi stále povedať / `quiet` = Vypnuté a nové verzie nehľadať / `keep` = Nechať, ako sú (môžu program hneď zasa vytiahnuť hore) (2.2.0) |
| `update_back_backup` / `update_back_keep` | true / 5 | Pred návratom na staršiu verziu skopírovať nastavenia a zoznamy / Koľko týchto kópií ponechať, 1–50 (2.2.0) |
| `setup_live_update` / `setup_live_wait_minutes` | true / 10 | Inštalátor, ktorý spustíte sami, smie aktualizovať program za behu: hry pokračujú, program sa sám reštartuje. Vypnuté: inštalátor sa opýta a program najprv zatvorí, ako doteraz. Hry sa vtedy zastavia. / Čakať na inštalátor najviac (minút), 1–60 (1.7.3) |
| `autostart` | vypnuté | spustiť spolu s PC (jedna položka po prihlásení na vydanie) |
| `autostart_resume` | zapnuté | po reštarte pokračovať v režimoch, ktoré bežali |
| `autostart_minimized` | zapnuté | pri spustení s PC začať minimalizovane |
| `autostart_delay` | 60 | sekundy čakania po prihlásení, kým sa pokračuje (0–900); čaká aj na Steam |
| `start_order` | `staged` | `staged` = najprv okno a prehľad, zvyšok postupne, `together` = všetko naraz (2.0.4) |
| `start_wait_seconds` | `3` | `staged`: sekundy čakania potom, ako je prehľad hotový (0–120) |
| `start_pause_seconds` | `2` | `staged`: sekundy medzi dvoma časťami (0–60) |
| `start_limit_seconds` | `90` | `staged`: po toľkýchto sekundách pokračovať aj bez prehľadu (10–600) |
| `start_pages` | `quiet` | Stránky za prehľadom: `quiet` = Vytvoriť ich v pokojnej chvíli po spustení (odporúčané) · `needed` = Až keď ich otvorím (šetrí pamäť) · `together` = Všetky skôr, než sa objaví okno (2.5.6) |
| `start_pages_seconds` | `1` | `quiet`: Ako dlho musí byť myš v pokoji pred ďalšou stránkou (sekundy) (0–30) (2.5.6) |
| `close_action` | opýtať sa | čo robí krížik okna: `ask`, `tray` (nechať bežať vedľa hodín) alebo `quit` |
| `minimize_to_tray` | vypnuté | aj tlačidlo minimalizácie skryje okno vedľa hodín |
| `tray_always` | zapnuté | Kým program beží, vždy ukazovať ikonu vedľa hodín (1.8.7) |
| `tray_keep_shown` | zapnuté | Držať ikonu v nastaveniach panela úloh zapnutú (2.7.0) |
| `remember_window` | zapnuté | otvoriť znova na rovnakom monitore, mieste a v rovnakej veľkosti, maximalizované alebo na celú obrazovku ako naposledy |
| `stop_all_buttons` | `both` | Tlačidlá v okne (1.9.7): `both` = Obe (odporúčané) / `stop` = Len „Zastaviť všetko“ / `quit` = Len „Zastaviť všetko a skončiť“ / `none` = Žiadne (stále v ponuke vedľa hodín) |
| `stop_all_hold` | `manual` | Automatické spúšťanie potom: `manual` = Odpočíva, kým niečo nespustím (odporúčané) / `minutes` = Odpočíva určený čas / `none` = Hneď povolené (časový plán môže začať znova) |
| `stop_all_hold_minutes` | 60 | Minút odpočinku |
| `stop_all_parts` | `playtime, achievements, free, cards, tools, events, pictures, scans` | Čo zastaví „Zastaviť všetko“: `playtime` = Herný čas / `achievements` = Achievementy / `free` = Bezplatné balíky / `cards` = Zberateľské karty / `tools` = Trh, kľúče a upratovanie licencií / `events` = Pomocník udalostí / `pictures` = Načítavanie obrázkov obchodu / `scans` = Hľadania (katalóg, zoznam zadarmo, ceny, zoznam želaní) |
| `stop_all_ask` | `never` | Pred zastavením sa opýtať: `never` = Nikdy, stačí jedno kliknutie (odporúčané) / `running` = Len kým niečo beží / `always` = Vždy |
| `stop_quit_ask` | `never` | Pred zastavením a skončením sa opýtať: `never` = Nikdy, stačí jedno kliknutie (odporúčané) / `running` = Len kým niečo beží / `always` = Vždy |
| `stop_quit_wait_seconds` | 15 | Sekúnd, ktoré majú hry na čisté ukončenie |
| `stop_quit_resume` | zapnuté | Ďalšie automatické spustenie pokračuje v tom, čo bežalo |
| `stop_quit_server` | zapnuté | Ukončiť aj režim servera bežiaci na pozadí |
| `ui_window` | `qt` | Python (1.5.8 až 2.2.7): ktoré okno sa otvorilo. Od 2.2.8 bez účinku, existuje už len okno Qt |
| `qt_design`, `qt_theme`, `qt_accent`, `qt_glow*` | `fluent`, `auto`, `#66c0f4`, `window` | Python (1.5.8): dizajn, vlastné farby a svetlo, ktoré obieha dookola (miesto, štýl, farby, rýchlosť, šírka …) |
| `rgb_sync` (2.0.9) | vypnuté | Python: Zladiť osvetlenie PC s aplikáciou. Experimentálne: so skutočnými RGB zariadeniami to ešte nie je vyskúšané. Či vám to funguje, alebo nie, napíšte nám to, prosím, v hlásení na GitHube. |
| `rgb_source` | `auto` | Spojenie: `auto` = Automaticky: OpenRGB, inak Windows, `openrgb` = Len OpenRGB, `windows` = Len dynamické osvetlenie Windows |
| `rgb_host` / `rgb_port` | `127.0.0.1` / 6742 | Adresa servera OpenRGB / Port servera OpenRGB |
| `rgb_effect` | `app` | Efekt: `app` = Ako v okne, `loop`, `comet`, `pulse`, `static` |
| `rgb_colors` | `app` | Farby: `app` = Ako v okne, `design`, `accent`, `rainbow` |
| `rgb_spread` | `device` | Ako sa svetlo rozdelí: `device` = Každé zariadenie ukazuje celé kolo, `chain` = Jedno svetlo prebieha všetkými zariadeniami, `same` = Všetky lampy v rovnakej farbe |
| `rgb_when` | `always` | Kedy PC svieti: `always` = Vždy, `window` = Len kým je toto okno v popredí, `games` = Len kým bežia hry |
| `rgb_brightness` | 100 | Jas (percent), 5–100 |
| `rgb_seconds` / `rgb_fps` | 0 / 30 | Sekúnd na jedno kolo (0 = ako v okne) / Snímok za sekundu (odporúčané 30) |
| `rgb_reverse` / `rgb_restore` | vypnuté / zapnuté | Bežať opačným smerom / Potom vrátiť pôvodné osvetlenie |
| `rgb_skip` | [] | Zariadenia, ktoré sa zapoja: ✗ |
| `qt_smooth_scroll`, `qt_scroll_*`, `qt_row_height`, `qt_font_scale` | true, `row`, 30, 100 | Python (1.5.8): plynulé posúvanie, zastaviť na celých riadkoch, riadky na jeden krok kolieska, výška riadka, veľkosť textu |
| `qt_font` | `""` | Písma – Písmo textu (3.6.1) |
| `qt_font_title` | `""` | Písma – Písmo nadpisov (3.6.1) |
| `qt_font_list` | `""` | Písma – Písmo zoznamov (3.6.1) |
| `qt_font_mono` | `""` | Písma – Písmo kódu a bežiacich číslic (3.6.1) |
| `font_folders` | `[]` | Písma – Vlastné priečinky (3.6.1) |
| `font_web` | zapnuté | Písma – Ukázať bezplatné písma, ktoré sa dajú načítať (3.6.1) |
| `font_shuffle` | `false` | Písma – Náhodne meniť písmo (3.6.6) |
| `font_shuffle_every` | `1` | Písma – Meniť každých (3.6.6) |
| `font_shuffle_unit` | `"days"` | Písma – Jednotka (3.6.6) |
| `font_shuffle_from` | `"program"` | Písma – Z ktorých písem (3.6.6) |
| `font_shuffle_parts` | `"one"` | Písma – Čo sa mení (3.6.6) |
| `font_shuffle_kinds` | `sans, serif, display, hand, mono, other` | Písma – Ktoré druhy (3.6.6) |
| `font_shuffle_start` | `false` | Písma – Aj pri každom spustení programu (3.6.6) |
| `font_shuffle_fair` | `true` | Písma – Žiadne dvakrát, kým neprídu na rad všetky (3.6.6) |
| `font_shuffle_tell` | `true` | Písma – Krátko povedať, ktoré písmo je na rade (3.6.6) |
| `font_favourites` | `[]` | Písma – Obľúbené (3.6.6) |
| `font_sample` | `""` | Písma – Váš skúšobný text (3.6.6) |
| `font_sample_size` | `22` | Písma – Váš skúšobný text (px) (3.6.6) |
| `font_sample_list` | `false` | Písma – Aj v zozname (3.6.6) |
| `qt_list_zoom`, `qt_ui_zoom`, `qt_nav_open` | 115, 100, true | Python (1.7.9): priblíženie zoznamov a celého okna v percentách, ponuka s názvami |
| `qt_zoom_snap` | `true` | Kroky priblíženia zaskočia na celé riadky (odporúčané) (3.0.5) |
| `qt_zoom_rows` | `1` | O koľko riadkov viac či menej na jeden krok (odporúčané 1), 1–5 (3.0.5) |
| `review_top` | 8 | Ohliadnutie za rokom: Hry v rozpise služieb (3–12) (Python, 1.9.8) |
| `review_ach_runs` | zapnuté | Ohliadnutie za rokom: Počítať aj behy, ktoré len odomykajú achievementy (Python, 1.9.8) |
| `review_names` | zapnuté | Ohliadnutie za rokom: Ukazovať názvy hier (aj na uložených obrázkoch) (Python, 1.9.8) |
| `review_humor` | zapnuté | Ohliadnutie za rokom: Posudok so žmurknutím (Python, 1.9.8) |
| `review_animate` | zapnuté | Ohliadnutie za rokom: Strany a pečiatka sa hýbu (Python, 1.9.8) |
| `review_remind` | zapnuté | Ohliadnutie za rokom: Okolo Silvestra naň upozorniť (Python, 1.9.8) |
| `review_steam` | zapnuté | Ohliadnutie za rokom: Strana s číslami zo Steam Replay. Keď otvoríte ohliadnutie za rokom, opýta sa Steamu na váš Replay. Nič z neho sa neukladá. (2.6.8) |
| `review_steam_compare` | zapnuté | Ohliadnutie za rokom: Ukázať vedľa aj vlastné čísla aplikácie (2.6.8) |
| `review_steam_months` | zapnuté | Ohliadnutie za rokom: Hodiny za mesiac, ako ich počíta Steam (2.6.8) |
| `review_steam_top` | 5 | Ohliadnutie za rokom: Najhranejšie hry, ako ich počíta Steam (0–10) (2.6.8) |
| `review_steam_open` | `browser` | Ohliadnutie za rokom: Otvoriť vlastnú stránku Steamu: `browser` = v prehliadači, `steam` = v Steame (2.6.8) |
| `qt_scroll_style` / `qt_row_cache` | `direct` / zapnuté | Python: Pocit z kĺzania: `direct` = Začne hneď, skončí jemne (odporúčané), `soft` = Začne aj skončí jemne / Držať nakreslené riadky pripravené (plynulejšie rolovanie, odporúčané) (1.7.2) |
| `row_numbers` | zapnuté | Python: Číslovať riadky zoznamov hier (len orientácia pri rolovaní, nič netriedi) (1.7.6) |
| `test_appid` | 480 | hra pre tlačidlo testu |
| `account_confirm` / `account_show_login` / `account_allow_unsaved` | zapnuté / vypnuté / vypnuté | Opýtať sa pred prepnutím / Zobraziť prihlasovacie mená / Povoliť aj účty bez zapamätaného prihlásenia (Steam si potom vypýta heslo) |
| `account_after` | `none` (`same`, `last`) | Účty Steam – Po prepnutí: `none` = Nespúšťať nič, `same` = Pokračovať v tom, čo bežalo predtým, `last` = Spustiť to, čo na tom účte bežalo naposledy |
| `account_parts` | `lists, free, targets, library` | Zvlášť pre každý účet: `lists` = Hotové hry, `free` = História bezplatných balíkov, `targets` = Nastavenia herného času a achievementov, `library` = Výnimky a filtre knižnice |
| `account_start_steam` / `account_silent` / `account_go_online` | zapnuté / zapnuté / zapnuté | Potom Steam znova spustiť / Spustiť Steam minimalizovaný / Vypnúť pre účet režim offline v Steame |
| `account_force_close` / `account_shutdown_seconds` / `account_login_seconds` / `account_backup_keep` | vypnuté / 60 / 120 / 10 | Ukončiť Steam násilím, ak sa nezatvorí (uložené hry v cloude môžu byť neúplné) / Koľko sekúnd čakať, kým sa Steam zatvorí / Koľko sekúnd čakať na prihlásenie / Koľko záloh ponechať (0 = všetky) |
| `shots_show` | `all` | Snímky obrazovky: `all` = Všetky obrázky, `local` = Len nenahrané, `uploaded` = Len nahrané, `unlisted` = Len tie, čo chýbajú v zozname Steamu |
| `shots_sort` | `newest` | Snímky obrazovky – Poradie: `newest` = Najprv najnovšie, `oldest` = Najprv najstaršie, `largest` = Najprv najväčšie, `smallest` = Najprv najmenšie |
| `shots_double` / `workshop_double` | `open` / `web` | Dvojité kliknutie: `open` = Otvorené, `folder` = Otvoriť priečinok, `steam` = Správca snímok obrazovky Steamu / `web` = Stránka Workshopu, `steam` = Otvoriť v Steame, `folder` = Otvoriť priečinok |
| `shots_thumb_size` / `shots_autoscan` / `shots_all_accounts` | `160` / zapnuté / vypnuté | Šírka náhľadu v pixeloch / Čítať pri otvorení stránky / Ukázať všetky účty Steam na tomto PC |
| `shots_export_kind` / `shots_export_readable` / `shots_export_folders` | `zip` / zapnuté / zapnuté | Exportovať: `zip` = Jeden súbor ZIP, `folder` = Priečinok / Pomenovať súbory podľa hry a dátumu / Jeden priečinok na hru |
| `shots_add_date` / `shots_add_quality` / `shots_add_max_side` | `file` / `90` / `0` | Pridávanie obrázkov: `file` = Použiť dátum súboru, `now` = Použiť dnešný dátum / Kvalita JPG v percentách / Najdlhšia strana v pixeloch (0 = toľko, koľko Steam dovolí) |
| `shots_backup_dir` / `shots_backup_keep` | "" / `20` | Priečinok záloh / Koľko záloh ponechať (0 = všetky) |
| `workshop_show` / `workshop_titles` | `all` / zapnuté | Workshop: `all` = Všetky položky, `outdated` = Len s čakajúcou aktualizáciou, `problems` = Len s problémom, `orphan` = Len hry, ktoré nie sú nainštalované / Pýtať sa Steamu na názvy a najnovšie verzie |
| `event_mode` | `remind` (`off`, `auto`) | Udalosti Steam – Čo aplikácia smie: `off` = Nič, `remind` = Len mi pripomenúť (na Steame nič nemení), `auto` = Prejsť frontu a vziať bezplatné predmety sama |
| `event_queue_type` | `new` (`soon`, `releases`) | Udalosti Steam – Ktorá fronta: `new` = Nové pre vás, `soon` = Už čoskoro, `releases` = Všetky novinky |
| `event_queue` / `event_queue_always` / `event_sticker` / `event_desktop` / `event_phone` | zapnuté / vypnuté / zapnuté / zapnuté / zapnuté | Udalosti Steam – Prejsť frontu objavov, keď za to výpredaj niečo dáva / Aj bez výpredaja (nič za to nie je) / Vziať bezplatnú nálepku dňa, ak ju výpredaj má / Správa na tomto PC / Správa do telefónu |
| `event_check_hours` / `event_start_hour` / `event_queues_max` / `event_item_seconds` / `event_days_before` / `event_last_days` | 6 / 0 / 3 / 5 / 1 / 2 | Udalosti Steam – Hodín medzi dvoma kontrolami [1–48] / Nie skôr než o tejto hodine (0–23) [0–23] / Najviac front denne [1–10] / Pauza na hru v sekundách [1–60] / Ohlásiť toľkoto dní vopred (0 = až na začiatku) [0–14] / Upozorniť toľkoto dní pred koncom (0 = nikdy) [0–14] |
| `event_notify` | `sale, open, ending, awards, nextfest` | Udalosti Steam – Dať mi vedieť o: `sale` = Začiatok veľkého výpredaja, `open` = Predmety, ktoré dnes ešte čakajú, `ending` = Koniec výpredaja s otvorenými predmetmi, `awards` = Ceny Steam, `nextfest` = Next Fest s bezplatnými demami, `fest` = Tematické festivaly |
| `gw_on` / `gw_on_time` / `gw_upcoming` / `gw_desktop` / `gw_phone` | zapnuté / zapnuté / zapnuté / zapnuté / zapnuté | Bezplatné hry v iných obchodoch – Hľadať bezplatné hry v iných obchodoch / Pozrieť sa znova krátko po začiatku ohlásenej hry / Ukazovať aj ohlásené hry / Správa na tomto PC / Správa do telefónu |
| `gw_stores` | `epic, gog, prime` | Bezplatné hry v iných obchodoch – Obchody: `epic` = Epic Games, `gog` = GOG, `prime` = Prime Gaming |
| `gw_tell` | `new` | Bezplatné hry v iných obchodoch – Dať mi vedieť o: `new` = nových bezplatných hrách, `ending` = ponukách, ktoré čoskoro končia, `next` = ohlásených hrách |
| `gw_hours` / `gw_end_hours` | 6 / 6 | Bezplatné hry v iných obchodoch – Pozrieť sa každých (hodín) [1–168] / „Čoskoro končí“ od (hodín pred koncom) [1–72] |
| `gw_prime_days` | 34 | Bezplatné hry v iných obchodoch – Hry z Prime nechať v zozname (dní) [7–120]. Amazon uvádza len deň, keď sa hra začne darovať, nikdy nie koniec. Po toľkýchto dňoch hra zo zoznamu zmizne; stále však môže byť dostupná. |
| `gw_extras` / `gw_hide_done` | vypnuté / vypnuté | Bezplatné hry v iných obchodoch – Ukazovať aj bezplatné doplnky (DLC) / Skryť hry, ktoré už mám |
| `gw_country` | – | Bezplatné hry v iných obchodoch – Krajina obchodu. Dve písmená, určujú menu (DE = euro). |
| `cal_on` / `cal_on_time` / `cal_desktop` / `cal_phone` | zapnuté / zapnuté / zapnuté / zapnuté | Kalendár vydaní – Sledovať dátumy vydania zo zoznamu želaní / Pozrieť sa znova krátko po plánovanej hodine vydania / Správa na tomto PC / Správa do telefónu |
| `cal_tell` | `soon, out, moved, dated` | Kalendár vydaní – Dať mi vedieť o: `soon` = Vydanie sa blíži, `out` = Už vyšlo, `moved` = Dátum sa presunul, `dated` = Dátum bol oznámený |
| `cal_days_before` / `cal_days_first` / `cal_from_hour` | 1 / 0 / 9 | Kalendár vydaní – Pripomenúť toľkoto dní vopred [1–60] / Pripomienka navyše, dní vopred (0 = žiadna) [0–180] / Pripomienky nie skôr než (hodina) [0–23] |
| `cal_extras` / `cal_early` / `cal_rough` / `cal_undated` | zapnuté / zapnuté / zapnuté / zapnuté | Kalendár vydaní – Aj DLC, soundtracky a softvér / Aj vydania v predbežnom prístupe / Aj hry, ktoré majú len mesiac, štvrťrok alebo rok / Aj hry úplne bez dátumu |
| `cal_hours` / `cal_past_days` | 12 / 30 | Kalendár vydaní – Pozrieť sa každých (hodín) [1–168] / Vydané hry nechať v zozname (dní) [0–365] |
| `cal_view` | `month` | Kalendár vydaní – Kalendár sa otvára ako: `month` = Mesiac, `list` = Zoznam |
| `cal_week` | `auto` | Kalendár vydaní – Týždeň sa začína v: `auto` = Ako v systéme, `monday` = Pondelok, `sunday` = Nedeľa |
| `gn_on` | zapnuté | Novinky o vašich hrách – Zbierať novinky o mojich hrách (3.2.4) |
| `gn_games` | `all` | Novinky o vašich hrách – Pozerať sa na: `all` = všetky hry z knižnice / `played` = hrané hry / `recent` = hry z posledných dvoch týždňov (3.2.4) |
| `gn_notify` | `star` | Novinky o vašich hrách – Dať vedieť o novinkách: `off` = žiadnej hry / `star` = hier s hviezdičkou / `recent` = hier z posledných dvoch týždňov a s hviezdičkou / `played` = všetkých hier, ktoré som hral / `all` = všetky hry (3.2.4) |
| `gn_tell` | `patch, news` | Novinky o vašich hrách – Dať mi vedieť o: `patch` = Poznámky k aktualizácii / `news` = Novinky / `press` = Tlač (3.2.4) |
| `gn_hours_recent` | 6 | Novinky o vašich hrách – Hry s hviezdičkou a z posledných dvoch týždňov: každých (hodín) [1–168] (3.2.4) |
| `gn_hours_played` | 24 | Novinky o vašich hrách – Ostatné hrané hry: každých (hodín) [1–720] (3.2.4) |
| `gn_hours_rest` | 168 | Novinky o vašich hrách – Všetko ostatné: každých (hodín) [6–2160] (3.2.4) |
| `gn_most_hour` | 240 | Novinky o vašich hrách – Najviac otázok na Steam za hodinu [10–1200] (3.2.4) |
| `gn_pause` | 2 | Novinky o vašich hrách – Pauza medzi dvoma otázkami (sekundy) [1–60] (3.2.4) |
| `gn_each` | 5 | Novinky o vašich hrách – Najnovších príspevkov na hru [1–20] (3.2.4) |
| `gn_keep_days` | 90 | Novinky o vašich hrách – Príspevky zmiznú zo zoznamu po (dňoch) [7–730] (3.2.4) |
| `gn_bundle` | 60 | Novinky o vašich hrách – Zbierať novinky do jednej správy (minúty, 0 = hneď) [0–1440] (3.2.4) |
| `gn_press` | vypnuté | Novinky o vašich hrách – Aj články z tlače (3.2.4) |
| `gn_guess` | zapnuté | Novinky o vašich hrách – Nadpisy ako „Update 1.2“ sa počítajú ako poznámky k aktualizácii aj bez značky Steamu (3.2.4) |
| `gn_translate` | zapnuté | Novinky o vašich hrách – Ukázať preložený text tam, kde existuje (3.2.4) |
| `gn_open_reads` | zapnuté | Novinky o vašich hrách – Otvorenie príspevku ho označí ako prečítaný (3.2.4) |
| `gn_unread` | vypnuté | Novinky o vašich hrách – Začať len s neprečítanými príspevkami (3.2.4) |
| `gn_view` | `all` | Novinky o vašich hrách – Ako prvé ukázať: `all` = Všetko / `patch` = Poznámky k aktualizácii / `news` = Novinky / `press` = Tlač (3.2.4) |
| `gn_desktop` | zapnuté | Novinky o vašich hrách – Správa na tomto PC (3.2.4) |
| `gn_phone` | zapnuté | Novinky o vašich hrách – Správa do telefónu (3.2.4) |
| `tripwire` / `tripwire_stall` / `tripwire_diff` | zapnuté / zapnuté / zapnuté | Nástražný drôt – Strážiť herný čas (odporúčané) / Dať vedieť, keď Steam nepridáva herný čas / Dať vedieť, keď aplikácia a Steam ukazujú rôzne hodiny |
| `tripwire_minutes` | 120 | Nástražný drôt – Minút bez nového herného času pred alarmom (30–1440, odporúčané 120) |
| `tripwire_diff_hours` | 3 | Nástražný drôt – Povolený rozdiel v hodinách (0,5–100, odporúčané 3) |
| `tripwire_check_minutes` | 10 | Nástražný drôt – Pýtať sa Steamu každých … minút (5–120, odporúčané 10) |
| `tripwire_confirm` | 3 | Nástražný drôt – Kontrol za sebou pred alarmom (1–20, odporúčané 3) |
| `tripwire_repeat_hours` | 24 | Nástražný drôt – Pripomenúť ten istý problém po … hodinách (0 = nikdy, odporúčané 24) |
| `tripwire_learn` / `tripwire_recovered` / `tripwire_desktop` / `tripwire_phone` | zapnuté / zapnuté / zapnuté / zapnuté | Nástražný drôt – Učiť sa, ako neskoro Steam zvyčajne hlási, a v prípade potreby čakať dlhšie (odporúčané) / Dať vedieť aj vtedy, keď je zasa všetko v poriadku / Správa na tomto PC / Správa do telefónu |
| `tripwire_restart` | zapnuté | Nástražný drôt – Ukončiť a znova spustiť hru, ktorú Steam prestal počítať (2.8.6) |
| `tripwire_catch_up` | zapnuté | Nástražný drôt – Dobehnúť čas, ktorý na Steame chýba (2.8.6) |
| `tripwire_tries` | 2 | Nástražný drôt – Pokusov na hru, kým to aplikácia vzdá (2.8.6) |
| `tripwire_done_minutes` | 30 | Nástražný drôt – Hotové hry: povolený posun v minútach (2.8.6) |
| `tripwire_ignore` | prázdne | Nástražný drôt – Nikdy nekontrolovať tieto hry (AppID oddelené čiarkami) |
| `dice_state` | `any` | Čo si dnes zahrám? – Ktoré hry (2.8.0): `any` = všetky, `new` = nikdy poriadne nehrané, `started` = spustené, `forgotten` = zabudnuté |
| `dice_players` | `any` | Čo si dnes zahrám? – Kto hrá: `any` = je to jedno, `solo` = jeden hráč, `coop` = spolu (kooperácia), `couch` = na jednom gauči, `multi` = viac hráčov |
| `dice_installed` / `dice_genres` | `any` / `[]` | Čo si dnes zahrám? – Nainštalované: `any`, `yes`, `no` / Žáner |
| `dice_time` / `dice_time_from` / `dice_reviews` | 0 / 0 / 0 | Čo si dnes zahrám? – Prejdené najviac za … hodín [0–500] / Prejdené najmenej za … hodín [0–500] / Aspoň … % kladných recenzií [0–100]; 0 = je to jedno |
| `dice_count` | 1 | Čo si dnes zahrám? – Hier na jeden hod [1–6] |
| `dice_weight` | `equal` | Čo si dnes zahrám? – Padá častejšie: `equal` = všetko rovnako, `new` = málo hrané, `reviews` = dobre hodnotené, `short` = rýchlo prejdené, `forgotten` = dávno nedotknuté |
| `dice_new_hours` / `dice_rest_days` / `dice_repeat` | 1 / 180 / 20 | Čo si dnes zahrám? – „Nikdy poriadne nehrané“ do … hodín [0–100] / „Zabudnuté“ po … dňoch bez hrania [1–3650] / Neopakovať posledných … návrhov [0–500] |
| `dice_real` / `dice_free` / `dice_family` | zapnuté / zapnuté / zapnuté | Čo si dnes zahrám? – Počítať len skutočné hranie: odpočítať čas, ktorý idlovala táto aplikácia / Aj bezplatné hry / Aj hry rodiny Steam |
| `dice_apps` / `dice_tools` / `dice_demos` / `dice_other` / `dice_unknown` / `dice_animate` | vypnuté / vypnuté / vypnuté / vypnuté / vypnuté / zapnuté | Čo si dnes zahrám? – Aj programy / Aj nástroje / Aj demá / Aj soundtracky a iné doplnky / Aj hry, ktorým chýbajú podrobnosti / Nechať kocku kotúľať sa |
| `chase_pace` / `chase_pace_hours` | `nonstop` / 12 | Kalkulačka dobiehania – Moje hodiny denne (3.0.8): `nonstop` = nonstop, `weeks` = ako za posledné dva týždne, `own` = vlastné číslo [1–24] |
| `chase_lead` | 1 | Kalkulačka dobiehania – Toľkoto hodín náskoku sa počíta ako predbehnutie |
| `chase_still` / `chase_same` / `chase_nonstop` | zapnuté / zapnuté / zapnuté | Kalkulačka dobiehania – Ukázať tieto prípady: Ak prestanú / Ak to pôjde ako doteraz / Ak to beží 24/7 |
| `chase_sort` | `hours` | Kalkulačka dobiehania – Poradie: `hours` = najprv najviac hodín, `soon` = najprv najskôr predbehnutí |
| `chase_refresh_hours` | 12 | Kalkulačka dobiehania – Verejné profily čítať znova po … hodinách (0 = len tlačidlom) |
| `chase_game` / `chase_rivals` | 0 / `{}` | Kalkulačka dobiehania – Nájsť hru (AppID) / Hráč |
| `dice_conds` / `dice_match` | `[]` / `all` | Čo si dnes zahrám? – Vlastné podmienky / Hra vyhovuje, ak spĺňa: `all` = všetky podmienky, `any` = aspoň jednu podmienku |
| `dice_never` / `dice_last` | `[]` / `[]` | Čo si dnes zahrám? – Nikdy nenavrhovať (AppID) / Neopakovať posledných … návrhov (AppID) |
| `awake_on` | zapnuté | Spánok PC – Nenechať PC zaspať, kým niečo beží (2.7.9) |
| `awake_parts` | `playtime, achievements, free, cards` | Spánok PC – Nenechať zaspať počas: `playtime` = Herný čas, `achievements` = Achievementy, `free` = Bezplatné balíky, `cards` = Zbieranie kariet |
| `awake_display` / `awake_paused` / `awake_standby` / `awake_battery` | vypnuté / zapnuté / vypnuté / vypnuté | Spánok PC – Nechať zapnutú aj obrazovku / Aj keď niečo len čaká (vlastná hra, časový plán, internet, Steam) / Aj keď sa len čaká na nové hry / Aj na batériu |
| `awake_battery_min` | 30 | Spánok PC – Na batériu len do (percent) [5–100] |
| `inv_on` | vypnuté | Neviditeľnosť pre priateľov – Skryť ma pred priateľmi, kým sa hry idlujú (3.2.9) |
| `inv_status` | `invisible` | Neviditeľnosť pre priateľov – Stav počas idlovania: `invisible` = Neviditeľné, chat funguje ďalej (odporúčané) / `offline` = Offline, bez chatu (3.2.9) |
| `inv_after` | `before` | Neviditeľnosť pre priateľov – Stav potom: `before` = Ako predtým (odporúčané) / `online` = Online / `away` = Preč / `busy` = Nerušiť / `nothing` = Ponechať skrytie (3.2.9) |
| `inv_parts` | `playtime, achievements, cards` | Neviditeľnosť pre priateľov – Skryť ma počas: `playtime` = Herný čas / `achievements` = Achievementy / `cards` = Zbieranie kariet (3.2.9) |
| `inv_paused` | zapnuté | Neviditeľnosť pre priateľov – Ponechať skrytie, kým sú hry pozastavené (3.2.9) |
| `inv_own` | vypnuté | Neviditeľnosť pre priateľov – Ukázať ma, kým sám hrám hru (3.2.9) |
| `inv_delay` | 60 | Neviditeľnosť pre priateľov – Vrátiť sa po poslednej hre (sekundy) [0–3600] (3.2.9) |
| `inv_respect` | zapnuté | Neviditeľnosť pre priateľov – Nechať môj stav na pokoji, ak som ho medzitým zmenil (3.2.9) |
| `inv_strict` | vypnuté | Neviditeľnosť pre priateľov – Spúšťať hry, až keď som skrytý (3.2.9) |
| `inv_window` | vypnuté | Neviditeľnosť pre priateľov – Len v určitých hodinách (3.2.9) |
| `inv_from` | 8 | Neviditeľnosť pre priateľov – Od (hodina) [0–23] (3.2.9) |
| `inv_to` | 18 | Neviditeľnosť pre priateľov – Do (hodina) [0–23] (3.2.9) |
| `inv_tell` | `trouble` | Neviditeľnosť pre priateľov – Správa na PC a v telefóne: `trouble` = Len keď sa niečo pokazí / `all` = Zakaždým / `none` = Nikdy (3.2.9) |
| `after_action` | `none` | Spánok PC – Keď je všetko hotové: `none` = Zostať zapnuté, `sleep` = Uspať sa, `hibernate` = Hibernovať, `shutdown` = Vypnúť sa |
| `after_parts` | `playtime, achievements, free, cards` | Spánok PC – Toto musí byť hotové |
| `after_idle_minutes` / `after_countdown` / `after_snooze` | 10 / 120 / 30 | Spánok PC – Pri myši a klávesnici nikto nie je (minút, 0 = nepozerať) [0–240] / Odpočet na zrušenie (sekundy) [30–3600] / „Neskôr“ počká (minút) [5–480] |
| `after_schedule` / `after_respect` / `after_repeat` | vypnuté / zapnuté / vypnuté | Spánok PC – Koniec hodín časového plánu sa počíta ako hotovo / Počkať, kým PC drží hore iný program (film, sťahovanie) / Zakaždým (inak len raz, potom zasa zostane zapnuté) |
| `after_window` / `after_from` / `after_to` | vypnuté / 22 / 7 | Spánok PC – Len v určitých hodinách / Od (hodina) / Do (hodina) |
| `after_desktop` / `after_phone` | zapnuté / zapnuté | Spánok PC – Správa na tomto PC / Správa do telefónu |
| `cost_on` | zapnuté | Náklady na elektrinu – Ukazovať náklady na elektrinu (3.0.9) |
| `cost_watts` | 60 | Náklady na elektrinu – Spotreba PC pri idlovaní (watty) [1–3000] (3.0.9) |
| `cost_price` / `cost_currency` | 0.373 / `EUR` | Náklady na elektrinu – Cena za kWh [0–10000] / Mena (3.0.9) |
| `cost_anyway` | `never` | Náklady na elektrinu – Bolo by PC zapnuté aj tak?: `never` = Nie, beží len kvôli idlovaniu, `hours` = Áno, v určitých hodinách, `always` = Áno, vždy (3.0.9) |
| `cost_from` / `cost_to` | 8 / 23 | Náklady na elektrinu – Zapnuté aj tak od (hodina) / Zapnuté aj tak do (hodina) (3.0.9) |
| `cost_days` | `0, 1, 2, 3, 4, 5, 6` | Náklady na elektrinu – V tieto dni: `0` = Po, `1` = Ut, `2` = St, `3` = Št, `4` = Pi, `5` = So, `6` = Ne (3.0.9) |
| `cost_extra_watts` | 5 | Náklady na elektrinu – Spotreba idlovania navyše, kým je PC zapnuté aj tak (watty) [0–1000] (3.0.9) |
| `cost_parts` | `playtime, achievements` | Náklady na elektrinu – Čo sa počíta: `playtime` = Herný čas, `achievements` = Achievementy (3.0.9) |
| `cost_main` | `month` | Náklady na elektrinu – Veľké číslo: `today` = Dnes, `week` = Posledných 7 dní, `month` = Tento mesiac, `year` = Tento rok, `all` = Všetko zaznamenané (3.0.9) |
| `cost_night` | vypnuté | Náklady na elektrinu – Druhá cena v určitých hodinách (nočný prúd) (3.0.9) |
| `cost_night_price` / `cost_night_from` / `cost_night_to` | 0.3 / 22 / 6 | Náklady na elektrinu – Druhá cena za kWh [0–10000] / Druhá cena od (hodina) / Druhá cena do (hodina) (3.0.9) |
| `net_watch` | zapnuté | Výpadok internetu – Všimnúť si, keď internet vypadne (odporúčané) (2.5.1) |
| `net_check_minutes` | 1 | Výpadok internetu – Kontrolovať každých … minút, či internet funguje (1–60, odporúčané 1) (2.5.1) |
| `net_compare` | zapnuté | Výpadok internetu – Potom porovnať so Steamom (odporúčané) (2.5.1) |
| `net_compare_minutes` | 120 | Výpadok internetu – Dať Steamu toľkoto minút na hlásenie (30–720, odporúčané 120) (2.5.1) |
| `net_catch_up` | zapnuté | Výpadok internetu – Dobehnúť chýbajúci herný čas a achievementy (odporúčané) (2.5.1) |
| `net_min_minutes` | 2 | Výpadok internetu – Hlásiť výpadky až od toľkýchto minút (0–120, odporúčané 2) (2.5.1) |
| `net_note_back` | zapnuté | Výpadok internetu – Dať vedieť, keď je internet späť (odporúčané) (2.5.1) |
| `net_note_result` | zapnuté | Výpadok internetu – Dať vedieť, čo zistilo porovnanie (odporúčané) (2.5.1) |
| `net_board` | zapnuté | Výpadok internetu – Ukázať výsledok raz ako tabuľu v aplikácii v telefóne (odporúčané) (2.5.1) |
| `net_desktop` | zapnuté | Výpadok internetu – Správa na tomto PC (2.5.1) |
| `net_phone` | zapnuté | Výpadok internetu – Správa do telefónu (2.5.1) |
| `net_keep` | zapnuté | Výpadok internetu – Uchovávať históriu výpadkov internetu. Každý výpadok sa zapíše do databázy vyrovnávacej pamäte tohto PC so začiatkom, koncom a dĺžkou aj s tým, čo zistilo porovnanie so Steamom. PC aj telefón to ukazujú v časti „Internet a IP adresy“. (2.8.5) |
| `net_keep_days` | 365 | Výpadok internetu – Uchovávať výpadky (dní). 0 = navždy. Uchováva sa najviac 5 000 najnovších výpadkov. (2.8.5) |
| `net_keep_short` | zapnuté | Výpadok internetu – Zapisovať aj krátke výpadky bez správy (2.8.5) |
| `net_public_ip` | zapnuté | Výpadok internetu – Zistiť adresu na internete. Pýta sa Cloudflare, z akej adresy toto PC prichádza, a len kým sa niekto pozerá na prehľad na PC alebo v telefóne. Nič iné sa neposiela. (2.8.5) |

## Knižnica
| Kľúč | Predvolené | Význam |
|---|---|---|
| `include_games` / `include_free` / `include_apps` / `include_tools` / `include_extra` | zapnuté | čo sa počíta ako knižnica |
| `include_demos` | vypnuté | Demá. Vypnuté: žiadne demo nedostane herný čas, nech by sa spustilo akokoľvek. Čo je demo, hovorí sám Steam, nie názov. (4.0.6) |
| `include_unclear` | vypnuté | Tituly, ktoré Steam neurčí. Steam nehovorí, či sú toto demá. Kým je toto vypnuté, nedostávajú herný čas. (4.0.6) |
| `extra_appids` | prázdne | ručne pridané AppID |
| `excluded` | hry s anti-cheatom | nikdy sa nespustia |
| `hidden_games` | `[]` | Skryté hry (AppID) (3.2.2) |
| `hide_places` | `library, tools, files, phone` | Skryť v: `library` = Herný čas a achievementy, `tools` = Štatistiky, prehľady a nástroje, `files` = Uložené hry, snímky obrazovky a Workshop, `phone` = Aplikácie v telefóne, hlas a AI (3.2.2) |
| `hide_running` | vypnuté | Ukázať skrytú hru, kým beží (3.2.2) |
| `hide_alone` | vypnuté | Neidlovať skryté hry ani neodomykať ich achievementy (3.2.2) |
| `hide_sums` | zapnuté | Počítať skryté hry do súčtov a postupu (3.2.2) |
| `hide_note` | zapnuté | Pod zoznamom ukazovať, koľko hier je skrytých (3.2.2) |
| `auto_refresh_minutes` | 3 | znova načítať knižnicu počas behu, 0 = vypnuté |
| `watch_for_new_games` | zapnuté | pohotovosť namiesto ukončenia |
| `pic_library` / `pic_steam_lookup` / `pic_sgdb` | zapnuté / zapnuté / zapnuté | Obrázky hier – Ukazovať obrázky v zozname knižnice / Obrázky novších hier vyhľadať na Steame / Doplniť medzery zo SteamGridDB (1.6.8) |
| `sgdb_key` | prázdne | Kľúč SteamGridDB. Zadarmo: prihláste sa tam cez Steam a skopírujte kľúč zo stránky API. Ukladá sa zašifrovaný. |
| `pic_sgdb_style` | `any` | Štýl obrázkov zo SteamGridDB: `any` = Najlepšie hodnotené, akýkoľvek štýl, `alternate` = Iná grafika, `blurred` = Rozmazané pozadie, `white_logo` = Biele logo, `material` = Ploché a jednoduché, `no_logo` = Bez loga |
| `pic_sgdb_humor` / `pic_sgdb_nsfw` | vypnuté / vypnuté | Povoliť žartovné obrázky / Povoliť obrázky označené ako obsah pre dospelých |
| `pic_retry_days` | 14 | Chýbajúce obrázky hľadať znova po (dňoch), 1–365 |
| `qt_pic_preload` / `qt_pic_prefetch` / `qt_pic_memory_mb` | zapnuté / zapnuté / 256 | Python: Po spustení načítať všetky uložené obrázky do pamäte (odporúčané) / Potichu načítať zo Steamu chýbajúce obrázky celej knižnice (odporúčané) / Pamäť na obrázky (MB, odporúčané 256), 8–8192 (1.7.2, 1.7.4) |
| `pic_store_lists` | zapnuté | Ukazovať obrázky aj v Hľadaní v obchode a v Bezplatných balíkoch (1.7.4) |
| `spic_on` / `spic_paused` | vypnuté / vypnuté | Obrázky celého obchodu Steam / Pozastavené vami (1.7.4) |
| `spic_scope` | `store` | Ktoré obrázky: `store` = Celý obchod (najprv knižnica a zoznam želaní), `library` = Len moja knižnica, `wishlist` = Len môj zoznam želaní (1.7.4) |
| `spic_size` | `normal` | Veľkosť obrázkov: `small` = Malé, 231 x 87 (asi 12 KB každý), `normal` = Bežné, 460 x 215 (asi 42 KB každý, odporúčané), `large` = Veľké, 920 x 430 (asi 95 KB každý) (1.7.4) |
| `spic_games` / `spic_dlc` / `spic_demos` / `spic_software` / `spic_other` / `spic_soon` | zapnuté / zapnuté / zapnuté / zapnuté / zapnuté / zapnuté | Obrázky hier / Obrázky DLC / Obrázky dem / Obrázky softvéru / Všetko ostatné (soundtracky, videá, mody, hardvér) / Aj to, čo ešte nevyšlo (1.7.4) |
| `spic_min_reviews` | 0 | Len hry s aspoň toľkýmito recenziami (0 = všetky) (1.7.4) |
| `spic_folder` | "" | Kde sú tieto obrázky uložené (1.7.4) |
| `spic_cap_gb` / `spic_min_free_gb` | 0 / 5 | Miesto na tieto obrázky najviac (GB, 0 = bez limitu) / Na disku vždy nechať toľkoto voľného miesta (GB) (1.7.4) |
| `spic_parallel` / `spic_per_second` / `spic_mbit` | 6 / 20 / 0 | Obrázkov naraz (odporúčané 6) / Najviac obrázkov za sekundu (odporúčané 20, šetrí servery Steamu) / Limit rýchlosti (Mbit/s, 0 = žiadny) (1.7.4) |
| `spic_when` | `always` | Kedy načítavať: `always` = Vždy, na pozadí (odporúčané), `idle` = Len keď aplikácia nerobí nič iné, `window` = Len v určitých hodinách (1.7.4) |
| `spic_from_hour` / `spic_to_hour` | 22 / 7 | Od (hodina, 0–23) / Do (hodina, 0–23) (1.7.4) |
| `spic_pause_playing` / `spic_refresh_days` | zapnuté / 90 | Pauza, kým hrám (odporúčané) / Hľadať zmenené obrázky po (dňoch, 0 = nikdy) (1.7.4) |
| `family_enabled` / `include_family` / `family_show_all` / `family_owner_column` / `family_playtime` | zapnuté / zapnuté / zapnuté / zapnuté / zapnuté | Rodina Steam (požičané hry) (1.6.9) – Načítať rodinu Steam / Rodina (požičané) / Uvádzať aj požičateľné hry, ktoré na tomto účte ešte nikto nehral / Zobraziť v knižnici stĺpec „Vlastník“ / Čítať, kto hral ktorú hru a kedy |
| `family_idle` / `family_achievements` | vypnuté / vypnuté | Idlovať požičané hry (herný čas) / Odomykať achievementy v požičaných hrách |
| `family_quiet_days` | 14 | Nechať hru na pokoji, ak ju iní hrali za posledných … dní (0 = vypnuté) [0–365] |
| `family_min_copies` | 1 | Len hry, ktoré rodina vlastní aspoň …× [1–6] |
| `family_max_parallel` | 0 | Požičaných hier naraz (0 = bez osobitného limitu) [0–32] |
| `family_guard_own_days` | 0 | Nechať na pokoji aj vlastné zdieľané hry, ak ich iní hrali za posledných … dní (0 = vypnuté) [0–365] |
| `family_skip_members` | prázdne | Nikdy neidlovať hry týchto ľudí (Mená alebo SteamID64 oddelené čiarkami) |
| `family_refresh_hours` | 24 | Znova sa opýtať Steamu po … hodinách [1–720] |

## Herný čas
| Kľúč | Predvolené | Význam |
|---|---|---|
| `skip_above_hours` | 100 | cieľový herný čas, 0 = bez cieľa |
| `hours_per_game` | 12 | horný limit na jeden beh, 0 = žiadny |
| `max_parallel` | 30 | hry naraz (1–32) |
| `slot_share` | vypnuté | Využiť voľné miesta achievementov na herný čas |
| `slot_share_total` | 32 | Miest pre oba režimy spolu (1–32) |
| `slot_share_pick` | `most_left` | Ktorá hra uvoľní miesto: `most_left` = Najďalej od cieľa / `least_left` = Najbližšie k cieľu / `newest` = Spustená ako posledná / `longest_run` = Beží najdlhšie |
| `slot_share_same_game` | zapnuté | Ak čakajúca hra sama idluje, použije vlastné miesto |
| `playlist_active` | `""` | Čo beží (2.0.8): `""` = Celá knižnica / `@paid` = Len platené hry / `@free` = Len bezplatné hry / `@free_first` = Najprv bezplatné hry, potom platené / `@paid_first` = Najprv platené hry, potom bezplatné / `@touch` = Zahrať každú hru na pár minút (3.0.3) / `id` = Playlisty |
| `playlists` | `[]` | Playlisty: `name`, `games` (≤ 32), `goal` = `endless` (kým to nezastavíte) / `total` (kým každá hra nemá X h) / `each` (X h na hru, potom koniec) / `app` (cieľ z nastavení), `hours`, `parallel` (Hier naraz (0 = automaticky)), `order` = `list` (ako v tomto zozname) / `app` (ako je zvolené nad knižnicou), `excluded` (Spúšťať aj hry zo zoznamu výnimiek) |
| `playlist_paid` | `goal: app` | Len platené hry: `goal`, `hours`, `parallel`, `unsold` (Aj hry, ktoré už Steam nepredáva (cena neznáma)) |
| `playlist_split` | `goal: app` | Najprv bezplatné hry, potom platené / Najprv platené hry, potom bezplatné / Len bezplatné hry: `goal`, `hours`, `parallel`, `fill` (Dolná tabuľka smie využiť miesta, ktoré horná nechá voľné), `unknown` (Hry bez ceny), `family` (Hry požičané z rodiny) = `free` / `paid` / `skip` (3.0.3) |
| `touch_minutes` | `5` | Zahrať každú hru na pár minút: Minút na hru, 1–600 (3.0.3) |
| `touch_games` | `all` | Ktoré hry: `all` = Všetky hry spolu / `free_first` / `paid_first` / `free` / `paid` (3.0.3) |
| `touch_extra_minutes` | `1` | Minúty navyše, 0–30. Steam počíta celé minúty a trochu neskoro. S malou rezervou sa cieľ určite dosiahne. (3.0.3) |
| `touch_parallel` | `0` | Zahrať každú hru na pár minút: Hier naraz (0 = automaticky), 0–32 (3.0.3) |
| `run_save_restart` | `all` | Keď ukladáte, kým bežia hry: `all` = Zastaviť všetky hry a potom začať znova / `needed` = Reštartovať len hry, ktorým sa mení čas. Pre nastavenia s tlačidlom Uložiť. Čas, ktorý hry bežali, sa počíta tak či tak. (3.1.6) |
| `plan_active` | `""` | Ktorý plán beží: `id` (3.1.7) |
| `plans` | `[]` | Plán sa skladá z blokov, ktoré bežia jeden po druhom. Každý blok hovorí, ktoré hry, ako dlho a v akom poradí. `name`, `blocks`: `games` = `all` / `paid` / `free` / `list:id`; `goal` = `hours` / `random` / `each` / `price` / `combo` / `beat` / `touch` / `list` / `endless`; `hours`, `cap`, `low`, `high`, `share`, `minutes`, `parallel`, `order`, `wait`, `remember` (3.1.7) |
| `list_start_tab` | `all` | Prvý zoznam zobrazenia: `all` = Všetky / `open` = Otvorené / `done` = Hotové / `skipped` = Preskočené (3.0.3) |
| `list_start_when` | `switch` | Kedy ju vybrať: `switch` = Zakaždým, keď prepnete na zobrazenie / `start` = Len pri spustení programu, potom si každé zobrazenie svoj zoznam pamätá (3.0.3) |
| `list_start_playtime` | `""` | Prvý zoznam zobrazenia – Herný čas: `""` = Rovnako ako pre všetky zobrazenia (3.0.3) |
| `list_start_achievements` | `""` | Prvý zoznam zobrazenia – Achievementy: `""` = Rovnako ako pre všetky zobrazenia / `checked` = Skontrolované (3.0.3) |
| `list_start_free` | `""` | Prvý zoznam zobrazenia – Bezplatné balíky: `""` = Rovnako ako pre všetky zobrazenia (3.0.3) |
| `slot_share_resume` | `first` | Pozastavené hry pokračujú: `first` = prvé, pred všetkými ostatnými / `queue` = v bežnom poradí |
| `slot_share_batch` | 1 | Uvoľniť miesto, keď čaká toľkoto hier |
| `slot_share_wait_minutes` | 60 | … alebo po toľkýchto minútach čakania (0 = nikdy) |
| `slot_share_keep_minutes` | 5 | Nepozastavovať hry, ktoré skončia do (minút) |
| `slot_share_min_run_minutes` | 0 | Nechať každú hru bežať aspoň (minút) |
| `slot_share_return_seconds` | 30 | Vrátiť miesto po (sekundách) |
| `slot_share_slow_minutes` | 30 | Odomykanie sa považuje za pomalé od (minút na hru) |
| `slot_share_slow_max` | 0 | Pomalých odomykaní naraz (0 = bez ďalšieho limitu) |
| `playtime_order` | `least_left` | poradie |
| `target_mode` | `hours` | `hours`, `price`, `combo`, `beat` |
| `price_source` / `price_goal` / `price_max_hours` / `price_country` / `itad_key` | `regular` / 0.00 / 0 / `DE` / prázdne | cieľ ceny za hodinu |
| `paid_on` | vypnuté | Zaplatené ceny – Čítať históriu nákupov samo (3.3.0) |
| `paid_days` | 1 | Zaplatené ceny – Prečítať znova po dňoch [1–30] (3.3.0) |
| `paid_else` | `regular` | Zaplatené ceny – Hry bez známeho nákupu: `regular` = Použiť bežnú cenu na Steame / `current` = Použiť dnešnú cenu na Steame / `none` = Vynechať ich (3.3.0) |
| `paid_split` | `price` | Zaplatené ceny – Viac hier v jednom nákupe: `price` = Rozdeliť podľa bežných cien / `even` = Rozdeliť rovnomerne (3.3.0) |
| `paid_dlc` | vypnuté | Zaplatené ceny – Pripočítať DLC a soundtracky k cene ich hry (3.3.0) |
| `paid_gifts` | zapnuté | Zaplatené ceny – Počítať darčeky pre iných ako výdavok (3.3.0) |
| `paid_ingame` | zapnuté | Zaplatené ceny – Počítať nákupy v hrách ako výdavok (3.3.0) |
| `paid_guard` | zapnuté | Zaplatené ceny – Ochrana vrátenia peňazí počíta od skutočného dňa nákupu (3.3.0) |
| `paid_tell` | `deadline, cheaper` | Zaplatené ceny – Dať mi vedieť o: `deadline` = Lehota na vrátenie sa čoskoro končí / `cheaper` = Hra, ktorú ešte môžem vrátiť, zlacnela (3.3.0) |
| `paid_tell_days` | 2 | Zaplatené ceny – Dať vedieť toľkoto dní pred koncom lehoty [1–13] (3.3.0) |
| `paid_cheaper` | 20 | Zaplatené ceny – Dať vedieť, keď je o toľkoto percent lacnejšia [1–90] (3.3.0) |
| `paid_desktop` | zapnuté | Zaplatené ceny – Správa na tomto PC (3.3.0) |
| `paid_phone` | zapnuté | Zaplatené ceny – Správa do telefónu (3.3.0) |
| `beat_kind` / `beat_next_best` / `beat_factor` / `beat_extra_hours` / `beat_min_hours` / `beat_max_hours` / `beat_min_reports` / `beat_missing` | `main` / `true` / 100 / 0 / 0 / 0 / 1 / `skip` | čas prejdenia ako cieľ (1.6.4) |
| `igdb_client_id` / `igdb_client_secret` / `beat_column` / `beat_cache_days` | – / – / `true` / 30 | prístup k IGDB, stĺpec v knižnici, počet dní, kým sa IGDB opýta znova (1.6.4) |
| `refund_guard` / `refund_guard_days` / `refund_guard_hours` | zapnuté / 14 / 2.0 | ochrana vrátenia peňazí |
| `licence_check` / `licence_retry_days` | zapnuté / 7 | Vynechávať hry bez licencie / Znova sa opýtať Steamu po (dňoch) [1–365] (1.7.5) |
| `dlc_check` | zapnuté | Vynechať achievementy z DLC, ktoré nie sú na účte (2.4.5) |
| `dlc_archived` | zapnuté | Vynechať aj archivované achievementy (2.4.5) |
| `dlc_button` | zapnuté | Ukázať „Chýbajúce DLC“ nad zoznamom (2.4.5) |
| `dlc_prices` | zapnuté | Zistiť, koľko chýbajúce DLC stoja (2.4.5) |
| `dlc_retry_days` | 7 | Takéto hry znova skontrolovať po (dňoch) (2.4.5) |
| `dlc_click_minutes` | 10 | Po otvorení DLC v Steame skontrolovať znova (minúty) (2.4.5) |
| `dlc_price_hours` | 24 | Ceny chýbajúcich DLC uchovať (hodín) (2.4.5) |
| `achs_on` | zapnuté | Stránka „Sady“ v okne achievementov (2.5.9) |
| `achs_run` | zapnuté | Automatický beh dodržiava ciele (2.5.9) |
| `achs_goal` | 100 | Cieľ na sadu (%) (2.5.9) |
| `achs_goal_dlc` | 100 | Cieľ na sadu DLC (%) (2.5.9) |
| `achs_pick` | common | Ktoré prídu prvé pod 100 %: `common` = Najprv najbežnejšie (odporúčané), `rare` = Najprv najvzácnejšie, `order` = V poradí hry, `random` = Náhodne (2.5.9) |
| `achs_sort` | steam | Poradie sád: `steam` = Ako na Steame, `name` = Podľa názvu, `least` = Najprv najmenší postup, `most` = Najprv najväčší postup, `size` = Najprv najväčšia sada (2.5.9) |
| `achs_show` | všetky | Sady zobrazené na začiatku: `all` = Všetky sady, `open` = Ešte treba urobiť, `done` = V cieli, `closed` = Nedosiahnuteľné (2.5.9) |
| `achs_single` | zapnuté | Aj pri hrách s jedinou sadou (2.5.9) |
| `achs_column` | zapnuté | Stĺpec „Sada“ v zozname achievementov (2.5.9) |
| `achs_english` | vypnuté | Názvy sád po anglicky (2.5.9) |
| `pause_when_playing` / `pause_ignore` | zapnuté / prázdne | pauza, kým hráte |
| `limit_watch` | zapnuté | Dať vedieť, keď sám spustím hru a všetky miesta na Steame sú obsadené (1.9.9) |
| `limit_watch_action` | `room` | Čo sa stane potom: `tell` = Len mi dať vedieť / `room` = Dať mi vedieť a jedna idlovaná hra uvoľní miesto |
| `limit_watch_pick` | `most_left` | Ktorá hra uvoľní miesto: `most_left` = Najďalej od cieľa / `least_left` = Najbližšie k cieľu / `newest` = Spustená ako posledná / `longest_run` = Beží najdlhšie |
| `limit_watch_total` | 32 | Za plné sa považuje nad toľkoto hier (1–32) |
| `limit_watch_seconds` | 5 | Kontrolovať každých (sekúnd) |
| `limit_watch_after_seconds` | 0 | Až keď moja hra beží (sekúnd) |
| `limit_watch_repeat_minutes` | 0 | Pripomenúť každých (minút, 0 = raz na hru) |
| `limit_watch_desktop` | zapnuté | Upozornenie na tomto PC |
| `limit_watch_phone` | zapnuté | Správa v aplikácii v telefóne |
| `limit_watch_room_default` | zapnuté | Jednorazové prepnutie na `room` (2.1.7) je hotové |
| `other_device_enabled` / `other_device_action` / `other_device_modes` | zapnuté / `pause` (`notify`) / `playtime, achievements, cards` | Hranie na inom zariadení |
| `other_device_check_seconds` / `other_device_resume_minutes` / `other_device_error_minutes` | 60 / 2 / 15 | Sekúnd medzi dvoma kontrolami / Minút počkať po skončení hry / Pokračovať po toľkýchto minútach bez odpovede (0 = čakať ďalej) |
| `other_device_devices` / `other_device_profile` / `other_device_nonsteam` / `other_device_skip_devices` | zapnuté / zapnuté / vypnuté / prázdne | Pýtať sa mojich prihlásených zariadení Steam (prihlásenie do Steamu) / Pýtať sa profilu Steam (kľúč Web API) / Počítať aj hry mimo Steamu (len zoznam zariadení) / Zariadenia, ktoré sa nepočítajú |
| `rank_card` | zapnuté | Ukazovať lovca rebríčkov na stránke štatistík (1.9.5) |
| `rank_cards_first` | zapnuté | Ukazovať karty s číslami nad lovcom rebríčkov (3.0.1) |
| `rank_view` | `all` | Odpočet a ciele pre: `all` = Všetko / `paid` = Len platené hry / `known` = Steam počíta (2.4.9) |
| `rank_table` | zapnuté | Ukazovať tabuľku „všetko / len platené hry“ (2.4.9) |
| `rank_goal_mode` | `list` | Ciele: `list` = zo zoznamu / `step` = každých niekoľko hodín |
| `rank_goals` | `10000; 20000; 50000; 100000; 250000; 500000; 1000000` | Zoznam cieľov. Oddelené bodkočiarkami, 50k je v poriadku. S menom je z neho súper: Priateľ = 40k. Súperi platia v oboch režimoch. |
| `rank_step_hours` | 2000 | Cieľ každých … hodín |
| `rank_step_rows` | 5 | Koľko z nich ukázať |
| `rank_far_goal` | 100000 | Druhý cieľ vedľa neho, v hodinách (0–100000000). Vzdialený cieľ s vlastným odpočtom vedľa najbližšieho kroku. 0 ho vypne; po dosiahnutí zmizne. |
| `rank_stripes` | `rows` | Tieňovať zoznam miest a cieľov: `rows` = každý druhý riadok / `columns` = každý druhý stĺpec / `both` = riadky aj stĺpce / `off` = vôbec nie (3.0.1) |
| `rank_clock` | `seconds` | Odpočet: `seconds` = na sekundu / `minutes` = na minútu / `days` = v dňoch |
| `rank_titles` | zapnuté | Ukazovať môj titul |
| `rank_decimals` | 3 | Desatinné miesta celkového herného času (0–20). Pre veľké číslo na stránke štatistík a v aplikácii v telefóne; malé karty zostávajú krátke. Steam sám počíta len minúty, program počíta všetko naživo jemnejšie. Jeho hodiny končia pri nanosekundách: ps, fs, as a menej je už čistá paráda. |
| `rank_split` | zapnuté | Od 4 desatinných miest rozdelené na hodiny, minúty, sekundy, milisekundy a tak ďalej |
| `rank_live_rate` | 10 | Aktualizácie za sekundu pri rozdelení (1–30) |
| `rank_days` | `total` | Prepočítať pod ním celkový herný čas na dni: `total` = Dni s desatinným miestom (730,4 dňa) / `split` = Dni, hodiny, minúty a sekundy / `off` = Vypnuté |
| `rank_pace` | `auto` | Tempo: `auto` = automaticky / `measured` = namerané aplikáciou / `two_weeks` = posledné dva týždne podľa Steamu / `plan` = najlepší prípad (všetky miesta nepretržite) |
| `rank_window_days` | 7 | Merať za posledných … dní |
| `rank_min_hours` | 12 | Veriť meraniu po … hodinách |
| `rank_history_days` | 0 | Uchovávať nameranú históriu … dní. 0 = navždy. História je jedno číslo za hodinu, neskôr jedno za deň. |
| `rank_count_free` | zapnuté | Počítať bezplatné hry |
| `rank_count_apps` | zapnuté | Počítať programy |
| `rank_count_tools` | zapnuté | Počítať nástroje (4.0.6) |
| `rank_count_family` | vypnuté | Počítať hry požičané z rodiny |
| `rank_paid_unsold` | vypnuté | Hry, ktoré sa už nepredávajú, počítať ako platené (2.4.9) |
| `rank_ladder` | vypnuté | Pýtať sa Steam Ladder na moje miesto. Posiela na steamladder.com vaše Steam ID a váš kľúč, nič iné. Všetko vyššie funguje aj bez toho. (2.1.2) |
| `ladder_key` | `""` | Kľúč Steam Ladder. Pochádza z vášho účtu na steamladder.com. Ukladá sa zašifrovaný. |
| `rank_ladder_area` | `country` | Ukazovať súperov z: `country` = mojej krajiny / `region` = mojím regiónom (3.0.0) / `world` = celého sveta |
| `rank_ladder_minutes` | 10 | Načítať čísla zo Steam Ladder znova každých … minút. 0 = len tlačidlom. (3.0.0) |
| `rank_ladder_rows` | 5 | Koľko súperov ukázať |
| `rank_ladder_patron` | vypnuté | Podporujem Steam Ladder na Patreone. Steam Ladder potom aktualizuje váš profil každú hodinu sám. Aplikácia to už nespúšťa, len načítava čísla. (4.0.7) |
| `rank_ladder_refresh` | zapnuté | Dať Steam Ladder pred otázkou znova prečítať môj profil. Bez toho môže vaše miesto vychádzať zo starých hodín. Najviac každé 4 hodiny. (2.9.2) |
| `rank_ladder_refresh_hours` | 4 | Dať znova prečítať moje hodiny každých … hodín. V pevných časoch počítaných od polnoci. 4 = o 0., 4., 8., 12., 16. a 20. hodine. Ak Steam Ladder odmietne, aplikácia to skúša každú minútu. (3.0.0) |
| `rank_places` | zapnuté | Ukazovať ďalšie miesta aj hlboko pod prvou stovkou (2.9.2) |
| `rank_place_rows` | 5 | Koľko ďalších miest ukázať (2.9.2) |
| `rank_place_step` | 0 | Kroky medzi miestami. 1 = každé jedno miesto. 0 = automaticky: okrúhle čísla, ktoré sa hodia k vášmu miestu. (2.9.2) |
| `rank_place_since` | `day` | Porovnávať moje miesto s: `day` = predchádzajúcim dňom, `week` = stavom pred týždňom, `month` = stavom pred mesiacom, `start` = úplne prvým pohľadom (2.9.2) |
| `party_on` | zapnuté | Osláviť, keď celkový herný čas dosiahne cieľ (3.0.7) |
| `party_goals` | `20000` | Ciele na oslavu. Oddeľte ich znakom ; a ak chcete, dajte im názov: 20k; Polovica = 50000 (3.0.7) |
| `party_source` | `own` | Oslavovať: `own` = len tieto ciele / `countdown` = ciele odpočtu / `both` = oboje (3.0.7) |
| `party_view` | `all` | Ktorý súčet sa počíta: `all` = Všetko / `paid` = Len platené hry / `known` = Steam počíta (3.0.7) |
| `party_late_days` | 7 | Oslavu dobehnúť najviac … dní neskôr. Pre ciele, ktoré padli skôr, než ich aplikácia vedela osláviť. 0 = nikdy. (3.0.7) |
| `party_show` | `note` | Na PC: `note` = malé upozornenie s tlačidlom / `open` = hneď obrázok, ak je okno v popredí / `off` = nič, len riadok v štatistikách (3.0.7) |
| `party_animate` | zapnuté | Nechať padať trochu konfiet (3.0.7) |
| `party_wait_play` | zapnuté | Počkať, kým hrám (3.0.7) |
| `party_quiet` | zapnuté | Počas tichých hodín počkať (3.0.7) |
| `party_quiet_from` | 22 | Ticho od (hodina) (3.0.7) |
| `party_quiet_to` | 8 | Ticho do (hodina) (3.0.7) |
| `party_phone` | zapnuté | Dať vedieť aj aplikácii v telefóne (3.0.7) |
| `party_humor` | zapnuté | Jedna suchá veta pod číslom (3.0.7) |
| `party_pic_form` | `wide` | Formát: `wide` = na šírku (1920 × 1080) / `square` = štvorec (1080 × 1080) / `story` = na výšku (1080 × 1920) (3.0.7) |
| `party_pic_look` | `auto` | Farby: `auto` = ako okno / `dark` = tmavé / `light` = svetlé (3.0.7) |
| `party_pic_name` | – | Meno na obrázku. Pre obrázok bez mena nechajte prázdne. (3.0.7) |
| `party_pic_date` | zapnuté | Dátum na obrázku (3.0.7) |
| `party_pic_days` | zapnuté | Dni bez prestávky na obrázku (3.0.7) |
| `party_pic_games` | zapnuté | Počet hier na obrázku (3.0.7) |

## Achievementy
| Kľúč | Predvolené | Význam |
|---|---|---|
| `achievements_max_parallel` | 1 | hier naraz |
| `achievements_max` | 0 | najviac na hru, 0 = všetky |
| `achievements_delay_seconds` / `achievements_delay_max_seconds` | 0 / 0 | pauza medzi achievementmi |
| `achievements_natural` | vypnuté | najprv bežné |
| `ach_pace_mode` | `manual` | Poradie a pauzy: `manual` = Ručne (vlastná pauza v sekundách) / `global` = Podľa celosvetových podielov odomknutia / `friend` = Ako vo verejnom profile priateľa |
| `ach_pace_basis` | `game` | Čas sa zadáva ako `game` = hodiny na hru / `achievement` = priemer minút na achievement |
| `ach_pace_hours` | 10 | Hodín na všetky achievementy hry |
| `ach_pace_minutes` | 15 | Minút na achievement (priemer) |
| `ach_pace_even_share` | 25 | Podiel času rozložený rovnomerne (%) |
| `ach_pace_jitter` | 30 | Náhodná odchýlka každej pauzy (± %) |
| `ach_pace_min_gap_seconds` | 20 | Najkratšia pauza (sekundy) |
| `ach_pace_max_gap_minutes` | 180 | Najdlhšia pauza (minúty, 0 = bez limitu) |
| `ach_pace_first_delay_minutes` | 5 | Počkať pred prvým achievementom (minúty) |
| `ach_pace_friend` | – | Priateľ (SteamID64, odkaz na profil alebo vlastný názov) |
| `ach_pace_friend_speed` | 1 | Rýchlosť (2 = dvakrát rýchlejšie než priateľ) |
| `ach_pace_missing` | `global` | Achievementy, ktoré priateľ nemá: `global` = odomknúť potom podľa celosvetového podielu / `blend` = odomknúť medzitým tam, kde to sedí podľa celosvetového podielu / `skip` = nechať ich zamknuté |
| `ach_pace_fallback` | `global` | Keď profil k hre nič neukazuje: `global` = použiť celosvetové podiely odomknutia / `skip` = nechať hru na pokoji |
| `ach_pace_more` | – | Ďalšie profily (oddelené čiarkami) (2.5.4) |
| `ach_pace_pick` | `first` | Pri viacerých profiloch: `first` = vziať prvý, ktorý vyhovuje / `most` = vziať ten s najväčším počtom achievementov (2.5.4) |
| `ach_pace_take` | `both` | Prevziať z profilu: `both` = poradie a pauzy / `order` = len poradie (2.5.4) |
| `ach_pace_stretch` | `speed` | Dĺžka hry: `speed` = ako v profile, upravené rýchlosťou / `total` = natiahnuť alebo skrátiť na čas nastavený nižšie (2.5.4) |
| `ach_pace_min_cover` | 20 | Achievementy s časom odomknutia, ktoré profil musí mať (%, 0 = koľkokoľvek) (2.5.4) |
| `ach_pace_max_bulk` | 50 | Profil vynechať, ak v jednej chvíli prišlo viac (%, 100 = nikdy) (2.5.4) |
| `ach_pace_keep_days` | 30 | Uchovávať šablóny (dní, 0 = zakaždým sa opýtať Steamu) (2.5.4) |
| `ach_pace_night` | vypnuté | V noci nič neodomykať (2.5.4) |
| `ach_pace_night_from` | 23 | Ticho od (hodina) (2.5.4) |
| `ach_pace_night_to` | 7 | Ticho do (hodina) (2.5.4) |
| `ach_pace_night_spread` | 45 | Po noci pokračovať náhodne do … minút (2.5.4) |
| `ach_pace_games` | – | Vlastný profil pre túto hru (2.5.4) |
| `ach_fast_*` | `effort`, 0, 0, 0 … | Najrýchlejších 100 %: poradie (`effort`, `rarest`, `open`, `progress`, `hours`), najviac otvorených achievementov, najnižší podiel, najnižší postup, ktoré hry sa vynechajú, váha vzácnych |
| `ach_rates_days`, `ach_scan_parallel`, `ach_scan_delay_ms` | 30, 4, 200 | Ako dlho platia celosvetové podiely, koľko hier sa číta naraz, pauza medzi dvoma požiadavkami |
| `ach_guide_*` | `steam` | Hľadanie návodov: stránka (`steam`, `google`, `duckduckgo`, `bing`, `youtube`, `custom`), vlastná adresa, slová navyše, presná fráza, poradie na Steame |
| `ach_chart_*` | 90, `day`, `auto` | Graf: obdobie v dňoch (0 = všetko), stĺpec na `day`/`week`/`month`/`year`, zdroj, logaritmická mierka, priebežný súčet |
| `ach_count_library` | zapnuté | počítať každý achievement knižnice |
| `ach_count_steam` | zapnuté | počítať ako profil Steam (1.0.9) |
| `ach_table_on` | zapnuté | Zobraziť na karte Achievementy tabuľku „knižnica, bezplatné balíky, celý Steam“ (2.2.1) |
| `ach_table_games` | zapnuté | Stĺpec s počtom hier (2.2.1) |
| `ach_table_have` | zapnuté | Stĺpec s tým, čo už máte (2.2.1) |
| `ach_table_gone` | vypnuté | Počítať aj hry, ktoré sa už nepredávajú (2.2.1) |
| `ach_table_only_games` | vypnuté | „Všetky hry na Steame“: len skutočné hry, žiadne demá ani softvér (2.2.1) |
| `perfect_on` | `true` | Sledovať hry, ktoré majú 100 % (3.2.0) |
| `perfect_hours` | `12` | Pozrieť sa každých (hodín) (1–168) (3.2.0) |
| `perfect_tell` | `["new", "gone"]` | Dať mi vedieť o: `new` Pribudli nové achievementy / `gone` Achievementy boli vynulované / `back` Hra má zasa 100 % (3.2.0) |
| `perfect_min` | `1` | Hlásiť od toľkýchto nových achievementov (1–100) (3.2.0) |
| `perfect_again` | `"run"` | Kedy režim achievementov odomkne nové: `run` Keď nabudúce pobeží / `wait` Až po niekoľkých dňoch / `hand` Len keď to poviem (3.2.0) |
| `perfect_wait_days` | `7` | Počkať toľkoto dní (1–90) (3.2.0) |
| `perfect_family` | `false` | Aj hry požičané z Rodiny Steam (3.2.0) |
| `perfect_keep_days` | `365` | Hry, ktoré majú zasa 100 %, nechať v zozname (dní) (0–3650) (3.2.0) |
| `perfect_desktop` | `true` | Správa na tomto PC (3.2.0) |
| `perfect_phone` | `true` | Správa do telefónu (3.2.0) |
| `catalog_cache` | vypnuté | ukladať odpovede pre každú aplikáciu na Steame, nielen pre vašu knižnicu (1.1.9) |
| `cache_dir` | prázdne | vlastný priečinok pre všetky vyrovnávacie pamäte; prázdne = `<data folder>\cache` (1.1.9) |
| `log_dir` | prázdne | vlastný priečinok pre súbory protokolu; prázdne = priečinok s údajmi (1.8.3) |
| `move_compare` | `content` | ako sa porovnáva presunutá kópia: `content` alebo `size` (1.8.3) |
| `move_originals` | `delete` | originály po presune: `delete` alebo `keep` (1.8.3) |
| `connect_settings` | `old` | čie nastavenia platia, keď sa pripojí starý priečinok: `old` (z priečinka) alebo `new` (z tohto PC) (2.1.5) |
| `achievements_order` | `progress` | poradie |

## Bezplatné balíky
| Kľúč | Predvolené | Význam |
|---|---|---|
| `free_include_games` / `_demos` / `_dlc` / `_software` / `_soundtracks` / `_mods` | zapnuté/vypnuté/zapnuté/zapnuté/vypnuté/vypnuté | druhy |
| `free_only_achievements` / `free_only_trading_cards` | zap. / vyp | vlastnosti |
| `free_skip_owned` / `free_owned_from_steam` / `free_precheck` / `free_skip_ignored` | zapnuté | kontroly pred získaním |
| `free_only_wishlist` / `free_only_promos` | vypnuté | zúženie výberu |
| `free_reload_search` / `free_reload_details` / `free_reload_auto_skips` / `free_reload_manual_skips` | zapnuté / zapnuté / zapnuté / vypnuté | Dialóg 🔄 na nové načítanie: čo sa vymaže (posledná voľba sa zapamätá) |
| `free_window_limit` / `free_window_minutes` / `free_cooldown_minutes` | 30 / 90 / 91 | limit aktivácií Steamu |
| `free_random_checks` | 2 | náhodné balíky, ktoré rozhodujú po odmietnutí, 0 = kým jeden neprejde |
| `free_request_delay` | 1.5 | sekundy medzi požiadavkami |
| `free_include_playtests` / `free_playtest_request` | vypnuté / vypnuté | playtesty ako typ; žiadať o prístup k uzavretým |
| `free_min_rating` / `free_min_reviews` / `free_keep_unrated` / `free_rating_from_base` | 0 / 0 / vypnuté / zapnuté | minimálne hodnotenie v %, minimálny počet recenzií, ponechať tituly bez recenzií, použiť hodnotenie základnej hry |
| `free_tags_include` / `free_tags_exclude` / `free_tags_mode` | – / – / ľubovoľné | želané ID značiek Steamu / nechcené; `any` alebo `all` |
| `free_languages` / `free_languages_mode` / `free_language_audio` / `free_keep_unknown` | – / ľubovoľné / vypnuté / zapnuté | čísla jazykov Steamu; `any` alebo `all`, len s plným dabingom, ponechať tituly bez údajov |
| `free_pause_when_playing` / `free_pause_resume_minutes` | zapnuté / 0 | pozastaviť získavanie, kým hráte; minúty navyše po zatvorení hry |
| `free_watch_hours` / `free_watch_claim` | 0 / zapnuté | strážca |
| `free_live` / `free_live_minutes` | zapnuté / 5 | čítať zoznam zmien Steamu; minúty medzi dvoma pohľadmi (1–1440) |
| `free_live_first` / `free_live_tell` | všetky / všetky | čo ide dopredu / čo sa hlási: `all`, `timed` (len s dátumom konca), `off` |
| `free_live_claim` | vypnuté | pridávať nálezy hneď, aj keď Bezplatné balíky nebežia |
| `free_live_unreleased` / `free_live_recheck_hours` / `free_live_keep_days` | zapnuté / 6 / 30 | zapamätať si balíky, ktoré ešte nevyšli; pozrieť sa na ne znova každých … hodín; zabudnúť nález po … dňoch |
| `free_live_catalog` | zapnuté | zapisovať zmenené hry do katalógu Steamu (potrebuje `catalog_cache`) |
| `free_dlc` | zapnuté | Hľadať bezplatné DLC každej hry (2.4.6) |
| `free_dlc_own` | zapnuté | Aj hry, ktoré už máte (2.4.6) |
| `free_dlc_first` | nové | Na začiatok fronty: `new` = DLC práve pridaných hier, `all` = Všetky bezplatné DLC, `off` = Nič, zachovať poradie zoznamu (2.4.6) |
| `free_dlc_claim` | nové | Pridávať bez „Spustiť“: `new` = Hneď po pridaní ich hry, `all` = Všetky, `off` = Nikdy, len kým bežia Bezplatné balíky (2.4.6) |
| `free_dlc_always` | zapnuté | Aj keď sú DLC vyššie vypnuté (2.4.6) |
| `free_dlc_steam` | vypnuté | Otvárať v Steame DLC, ktoré môže pridať len samotný Steam (2.4.6) |
| `free_dlc_tell` | zapnuté | Dať vedieť, keď sa nejaké našli (2.4.6) |
| `free_dlc_days` | 14 | Na hru sa znova pozrieť po (dňoch) (2.4.6) |
| `free_dlc_pause_ms` | 1000 | Pauza medzi dvoma otázkami (ms) (2.4.6) |
| `pipeline_loop` | zapnuté | nekonečná slučka: po čakaní ďalšie balíky (ostatné kroky reťaze boli odstránené v 1.0.5) |

## Nástroje
| Kľúč | Predvolené | Význam |
|---|---|---|
| `cards_parallel` / `cards_check_minutes` | 4 / 20 | zberateľské karty |
| `cards_order` | fewest_drops | Poradie: `fewest_drops` najprv najmenej zostávajúcich kariet, `most_drops` najprv najviac zostávajúcich kariet, `least_played` najprv najmenej hrané, `most_played` najprv najviac hrané, `name` podľa názvu, `appid` podľa AppID, `random` náhodne (1.6.1) |
| `cards_warmup_hours` / `cards_warmup_parallel` | 0 / 20 | Zahrievanie: hry pod týmto počtom hodín najprv spustiť spolu (0 = vypnuté) / Hier naraz počas zahrievania (1.6.1) |
| `cards_mode` | `sweep` | Zberateľské karty – Ako: `sweep` = Jednou obchôdzkou (odporúčané) / `all` = Všetky naraz / `own` = Vlastné čísla (3.0.4) |
| `cards_sweep_hours` | 3.0 | Zberateľské karty – Koľko hodín hra najprv potrebuje (3.0.4) |
| `cards_quick_minutes` | 5 | Zberateľské karty – Hľadať nové karty každých (minút) (3.0.4) |
| `cards_skip_hours` | 6.0 | Zberateľské karty – Hodín bez karty, kým idú najprv ostatné (3.0.4) |
| `cards_hold_others` | zapnuté | Zberateľské karty – Medzitým pozastaviť herný čas a achievementy (3.0.4) |
| `cards_tell` | `card` | Zberateľské karty – Správa do telefónu: `card` = pri každej karte / `game` = pri každej hotovej hre / `end` = až keď je všetko hotové / `off` = nikdy (3.0.4) |
| `cw_on` | vypnuté | Strážca kariet – Hľadať otvorené zberateľské karty automaticky (3.3.1) |
| `cw_hours` | 12 | Strážca kariet – Pozrieť sa každých (hodín) [1–168] (3.3.1) |
| `cw_do` | `start` | Strážca kariet – Keď sú karty otvorené: `start` = Zbierať ich / `tell` = Len mi dať vedieť (3.3.1) |
| `cw_which` | `all` | Strážca kariet – Ktoré karty sa počítajú: `all` = Všetky otvorené karty / `new` = Len karty pridané od posledného pohľadu (3.3.1) |
| `cw_only` | vypnuté | Strážca kariet – Zbierať len z hier s novými kartami (3.3.1) |
| `cw_min` | 1 | Strážca kariet – Spustiť až od toľkých otvorených kariet [1–100] (3.3.1) |
| `cw_busy` | `now` | Strážca kariet – Ak beží herný čas alebo achievementy: `now` = Karty aj tak spustiť / `wait` = Počkať, kým skončia (3.3.1) |
| `cw_refund` | zapnuté | Strážca kariet – Nechať na pokoji hry, ktoré sa ešte dajú vrátiť (3.3.1) |
| `cw_desktop` | zapnuté | Strážca kariet – Správa na tomto PC (3.3.1) |
| `cw_phone` | zapnuté | Strážca kariet – Správa do telefónu (3.3.1) |
| `market_sell_enabled` | vypnuté | Povoliť predaj (vždy s náhľadom a otázkou) (1.6.1) |
| `market_strategy` | najnižšia | Pravidlo ceny: `lowest` rovnaká ako najlacnejšia ponuka, `undercut` tesne pod najlacnejšou ponukou, `median` medián nedávnych predajov, `higher` vyššia z ponuky a mediánu (1.6.1) |
| `market_undercut` | 1 | Podliezť o (centy) (1.6.1) |
| `market_adjust_percent` | 0 | Zvýšiť alebo znížiť cenu (%) (1.6.1) |
| `market_min_price` | 0.05 | Najnižšia cena, ktorú zaplatí kupujúci (1.6.1) |
| `market_review_above` | 2 | Nad touto cenou len po jednom (0 = vypnuté) (1.6.1) |
| `market_keep_copies` | 1 | Kusy z každého predmetu, ktoré zostanú (1.6.1) |
| `market_keep_foil` | zapnuté | Nikdy nepredávať lesklé karty (1.6.1) |
| `market_kinds` | karta | „Navrhnúť“ vyberá: `card` Karta, `foil` Lesklá karta, `booster` Balíček kariet, `background` Pozadie, `emoticon` Emotikon, `gems` Drahokamy, `other` Ostatné (1.6.1) |
| `market_exclude` | "" | Nikdy nepredávať predmety z týchto hier (AppID) (1.6.1) |
| `market_daily_items` | 50 | Najviac kusov za deň (0 = bez limitu) (1.6.1) |
| `market_daily_value` | 0 | Najvyššia suma za deň (0 = bez limitu) (1.6.1) |
| `market_price_pause` | 4 | Pauza medzi cenami (sekundy) (1.6.1) |
| `market_sell_pause` | 10 | Pauza medzi predajmi (sekundy) (1.6.1) |
| `market_sell_block` | 0 | Dlhšia prestávka po toľkýchto predmetoch (0 = nikdy) (3.2.5) |
| `market_sell_rest` | 5 | Dĺžka tej prestávky (minúty) (3.2.5) |
| `market_sell_waiting` | 0 | Počkať, kým je nepotvrdených toľkoto ponúk (0 = nekontrolovať) (3.2.5) |
| `market_sell_order` | `list` | Poradie predaja: `list` = ako v zozname, `dear` = najprv najdrahšie, `cheap` = najprv najlacnejšie, `game` = hra po hre (3.2.5) |
| `market_backoff_minutes` | 5 | Čakať po hlásení „priveľa požiadaviek“ (minúty) (1.6.1) |
| `market_price_hours` | 12 | Používať cenu (hodín) (1.6.1) |
| `market_currency` | 3 | Mena, kým nie je známa peňaženka (1.6.1) |
| `market_destroy_enabled` | vypnuté | Povoliť drahokamy, odznaky a balíčky kariet (nedá sa vrátiť) (1.6.1) |
| `market_orders_with_prices` | vypnuté | „Zistiť ceny“ zisťuje aj najvyššiu nákupnú objednávku (1.8.9) |
| `market_order_min_percent` | 70 | Predať do nákupnej objednávky len od tohto podielu z najlacnejšej ponuky (%, 0 = vždy) (1.8.9) |
| `market_order_levels` | 1 | Koľko cenových stupňov nákupných objednávok sa použije (1.8.9) |
| `market_reprice_raise` | zapnuté | Nové ceny smú byť aj vyššie (1.8.9) |
| `market_reprice_max_drop` | 50 | Nikdy neznížiť cenu o viac než (%) (1.8.9) |
| `market_reprice_min_change` | 1 | Menšie zmeny ceny nechať tak (centy) (1.8.9) |
| `market_reprice_min_days` | 0 | Len ponuky staré aspoň toľkoto dní (1.8.9) |
| `market_booster_keep` | 0 | Balíčky kariet každej hry, ktoré zostanú zatvorené (1.8.9) |
| `market_booster_gems_keep` | 0 | Drahokamy, ktoré zostanú (1.8.9) |
| `market_booster_untradable` | vypnuté | Použiť aj drahokamy, z ktorých vznikne nevymeniteľný balíček (1.8.9) |
| `market_booster_max` | 10 | Najviac balíčkov kariet vyrobených naraz (0 = bez limitu) (1.8.9) |
| `market_trade_bot` | zapnuté | Ukázať chýbajúce karty u výmenného bota (SteamCardExchange) (1.9.1) |
| `market_trade_filter` | všetky | Zoznam odznakov ukazuje: `all` všetky odznaky, `some` len s kartami u výmenného bota, `complete` len ak má výmenný bot všetky chýbajúce karty (1.9.1) |
| `market_trade_max_missing` | 0 | S týmto filtrom: najviac chýbajúcich kariet (0 = koľkokoľvek) (1.9.1) |
| `market_trade_max_credits` | 0 | S týmto filtrom: najviac kreditov na kartu (0 = koľkokoľvek) (1.9.1) |
| `market_trade_auto` | vypnuté | Pri každom načítaní odznakov sa opýtať výmenného bota (1.9.1) |
| `market_trade_details` | zapnuté | „Chýbajúce karty“ prečíta aj stránku tej hry u výmenného bota (1.9.1) |
| `market_trade_hours` | 6 | Používať zásobu výmenného bota (hodín) (1.9.1) |
| `inventory_filter` | {} | Filter (1.9.3) |
| `inventory_protect` | [] | Ochrániť / zrušiť ochranu (1.9.3) |
| `inventory_kinds` | card, foil, booster, background, emoticon, other | „Predať všetko“ zahŕňa (1.9.3) |
| `inventory_keep_copies` | 0 | Kusy z každého predmetu, ktoré zostanú (1.9.3) |
| `inventory_keep_foil` | vypnuté | Nikdy nepredávať lesklé karty (1.9.3) |
| `inventory_min_price` | 0.03 | Najnižšia cena, ktorú zaplatí kupujúci (1.9.3) |
| `inventory_review_above` | 2.0 | Nad touto cenou len po jednom (0 = vypnuté) (1.9.3) |
| `inventory_daily_items` | 0 | Najviac kusov za deň (0 = bez limitu) (1.9.3) |
| `inventory_daily_value` | 0.0 | Najvyššia suma za deň (0 = bez limitu) (1.9.3) |
| `inventory_fresh_hours` | 6 | Pred predajom znova zistiť ceny staršie než (hodiny) (1.9.3) |
| `inventory_autoload` | zapnuté | Načítať inventár pri otvorení tejto stránky (1.9.3) |
| `inventory_autoprice` | vypnuté | Hneď po načítaní zistiť ceny (1.9.3) |
| `inventory_skip_games` | "" | Nenačítavať inventáre týchto hier (AppID) (1.9.3) |
| `inventory_load_pause` | 3.0 | Pauza medzi dvoma inventármi (sekundy) (1.9.3) |
| `inventory_double` | market | Dvojité kliknutie (1.9.3) |
| `inventory_columns` | name, game, kind, count, net, total, state | Stĺpce (1.9.3) |
| `inventory_old_prices` | zapnuté | Ukazovať staré ceny ďalej (sivo), kým neprídu nové (2.3.8) |
| `inventory_worth` | zapnuté | Raz denne zapísať, akú hodnotu má inventár (2.3.8) |
| `inventory_history_auto` | vypnuté | Načítať históriu cien spolu s cenami (jedna otázka navyše na predmet) (2.3.8) |
| `inventory_update_days` | 1 | Moje predmety (obsah a ceny) (2.4.4) |
| `inventory_history_hours` | 168 | Pýtať sa na históriu cien znova po (hodinách) (2.3.8) |
| `inventory_history_days` | 0 | Dní histórie na predmet (0 = všetko) (2.3.8) |
| `inventory_log_keep` | vypnuté | Ako dlho uchovávať (2.4.0) |
| `inventory_log_own_days` | 60 | Vlastný počet dní (staršie záznamy sa zmažú) (2.4.0) |
| `inventory_log_counts` | zapnuté | Zapísať, keď sa zmení počet kusov (2.4.0) |
| `inventory_log_prices` | zapnuté | Zapísať, keď sa zmení cena (2.4.0) |
| `inventory_log_step` | zmena | Ako podrobne sledovať ceny (2.4.0) |
| `inventory_log_auto_hours` | 24 | Čítať inventár samo každých … hodín (0 = len po stlačení Načítať) (2.4.0) |
| `inventory_log_auto_prices` | vypnuté | Zisťovať vtedy aj ceny (jedna otázka na predmet) (2.4.0) |
| `inventory_log_items` | {} | Uchovávať tento predmet (2.4.0) |
| `wishlist_check_hours` / `wishlist_min_discount` / `wishlist_max_price` / `wishlist_country` | 0 / 50 / 0 / auto | alarm zliav |
| `wp_scope` | `all` | Zoznam želaní a strážca zliav – Dať mi vedieť o: `all` = všetkých hrách zoznamu želaní / `own` = len hrách s vlastnou želanou cenou (3.3.3) |
| `wp_low` | `off` | Zoznam želaní a strážca zliav – Všetky hry: aj za najnižšiu cenu: `off` = nie / `match` = keď je dosiahnutá / `new` = len keď je prekonaná (3.3.3) |
| `wp_ends` | 0 | Zoznam želaní a strážca zliav – Pripomenúť … hodín pred koncom ponuky (0 = nie) [0–168] (3.3.3) |
| `wp_desktop` | zapnuté | Zoznam želaní a strážca zliav – Správa na tomto PC (3.3.3) |
| `wp_phone` | zapnuté | Zoznam želaní a strážca zliav – Správa do telefónu (3.3.3) |
| `savegame_dir` / `savegame_keep` | priečinok s údajmi / 10 | uložené hry |
| `asv_on` | vypnuté | Zálohovať uložené hry automaticky – Zálohovať po hraní (3.3.4) |
| `asv_keep` | 5 | Zálohovať uložené hry automaticky – Automatických záloh na hru (0 = všetky) [0–999] (3.3.4) |
| `asv_scope` | `all` | Zálohovať uložené hry automaticky – Ktoré hry: `all` = Všetky, ktoré hrám / `only` = Len tie v zozname / `except` = Všetky okrem tých v zozname (3.3.4) |
| `asv_games` | `[]` | Zálohovať uložené hry automaticky – Zoznam hier (AppID) (3.3.4) |
| `asv_wait` | 20 | Zálohovať uložené hry automaticky – Sekúnd počkať po skončení hry [5–600] (3.3.4) |
| `asv_start` | vypnuté | Zálohovať uložené hry automaticky – Zálohovať aj pri spustení hry (3.3.4) |
| `asv_every` | 0 | Zálohovať uložené hry automaticky – Aj počas hrania, každých … minút (0 = nie) [0–240] (3.3.4) |
| `asv_min` | 0 | Zálohovať uložené hry automaticky – Až po aspoň … minútach hrania [0–120] (3.3.4) |
| `asv_days` | 0 | Zálohovať uložené hry automaticky – Mazať automatické zálohy po … dňoch (0 = nikdy) [0–3650] (3.3.4) |
| `asv_max_mb` | 500 | Zálohovať uložené hry automaticky – Vynechať hry, ktorých uložené hry majú viac než … MB [1–100000] (3.3.4) |
| `asv_total_mb` | 0 | Zálohovať uložené hry automaticky – Miesto pre všetky automatické zálohy spolu v MB (0 = bez limitu) [0–10000000] (3.3.4) |
| `asv_tell` | `trouble` | Zálohovať uložené hry automaticky – Správy o automatických zálohách: `trouble` = Len keď sa niečo pokazilo / `all` = Po každej zálohe / `none` = Nikdy (3.3.4) |
| `asv_desktop` | zapnuté | Zálohovať uložené hry automaticky – Správa na tomto PC (3.3.4) |
| `asv_phone` | zapnuté | Zálohovať uložené hry automaticky – Správa do telefónu (3.3.4) |
| `lv_on` | vypnuté | Úroveň Steam – Pozerať sa na moju úroveň pravidelne (3.3.5) |
| `lv_hours` | 12 | Úroveň Steam – Pozrieť sa každých (hodín) [1–168] (3.3.5) |
| `lv_goal` | `next` | Úroveň Steam – Cieľ: `next` = Ďalšia úroveň / `ten` = Ďalšia celá desiatka (nová vitrína) / `own` = Vlastná úroveň (3.3.5) |
| `lv_own` | 100 | Úroveň Steam – Môj cieľ: úroveň [1–5000] (3.3.5) |
| `lv_badge` | 5 | Úroveň Steam – Vyrábať odznaky až po túto úroveň [1–5] (3.3.5) |
| `lv_foil` | vypnuté | Úroveň Steam – Aj lesklé odznaky (drahé) (3.3.5) |
| `lv_skip_drops` | zapnuté | Úroveň Steam – Vynechať hry, z ktorých karty ešte padajú zadarmo (3.3.5) |
| `lv_step` | 0 | Úroveň Steam – Najviac za jednu úroveň odznaku (0 = bez limitu) [0–1000] (3.3.5) |
| `lv_budget` | 0 | Úroveň Steam – Spolu najviac (0 = bez limitu) [0–100000] (3.3.5) |
| `lv_sets` | 10 | Úroveň Steam – Koľko sád vypočítať naraz [1–200] (3.3.5) |
| `lv_tell` | `up` | Úroveň Steam – Dať vedieť: `up` = Pri každej novej úrovni / `goal` = Len keď dosiahnem vlastný cieľ / `none` = Nikdy (3.3.5) |
| `lv_desktop` | zapnuté | Úroveň Steam – Správa na tomto PC (3.3.5) |
| `lv_phone` | zapnuté | Úroveň Steam – Správa do telefónu (3.3.5) |
| `sc_on` | vypnuté | Kontrola Steamu – Kontrolovať Steam pravidelne (3.3.7) |
| `sc_tell` | `changed` | Kontrola Steamu – Dať mi vedieť o: `changed` = Len keď Steam niečo zmenil / `all` = Aj pri vypršanom prihlásení, zlom kľúči alebo poruche / `none` = Nikdy (3.3.7) |
| `sc_hours` | 24 | Kontrola Steamu – Pozrieť sa každých (hodín) [1–336] (3.3.7) |
| `sc_sure` | 2 | Kontrola Steamu – Hlásiť až po toľkýchto pohľadoch za sebou [1–5] (3.3.7) |
| `sc_well` | zapnuté | Kontrola Steamu – Ohlásiť aj to, keď to znova funguje (3.3.7) |
| `sc_pause` | 1 | Kontrola Steamu – Pauza medzi dvoma otázkami (sekundy) [0.5–30] (3.3.7) |
| `sc_slow` | 10 | Kontrola Steamu – Odpoveď sa považuje za pomalú od (sekúnd, 0 = nikdy) [0–60] (3.3.7) |
| `sc_probes` | `all` | Kontrola Steamu – Na čo sa Steamu pýtať: `price` = Ceny v obchode / `dlcs` = DLC k hre (3.4.9) / `details` = Údaje o jednej hre / `page` = Stránka hry v obchode / `search` = Hľadanie bezplatných hier / `tags` = Názvy značiek / `rare` = Aké vzácne sú achievementy / `sets` = Zoznam achievementov s ich sadami / `news` = Novinky o hre / `players` = Koľko ľudí hru hrá (3.5.2) / `mods` = Verzie modov z Workshopu (3.5.9) / `servers` = Zoznam serverov Steamu / `market` = Ceny na trhu / `library` = Vaše hry a ich hodiny / `counts` = Vaše achievementy pri každej hre / `trophies` = Aké vzácne sú vaše achievementy (3.4.3) / `level` = Vaša úroveň a odznaky / `profile` = Váš profil / `wishes` = Váš zoznam želaní / `friends` = Váš zoznam priateľov / `owned` = Čo vlastní váš účet / `licences` = Vaše licencie / `history` = Vaša história nákupov / `cloud` = Súbory v Steam Cloude (3.5.3) / `badges` = Vaša stránka odznakov s kartami / `inventory` = Váš inventár / `wallet` = Mena a poplatky vašej peňaženky / `listings` = Vaše ponuky na trhu / `boosters` = Stránka na výrobu balíčkov kariet / `family` = Vaša Rodina Steam / `devices` = Zariadenia prihlásené do Steamu (3.3.7) |
| `sc_desktop` | zapnuté | Kontrola Steamu – Správa na tomto PC (3.3.7) |
| `sc_phone` | zapnuté | Kontrola Steamu – Správa do telefónu (3.3.7) |
| `ssg_on` | vypnuté | Kopírovať snímky obrazovky automaticky – Kopírovať nové snímky obrazovky samo (3.3.8) |
| `ssg_dir` | `""` | Kopírovať snímky obrazovky automaticky – Priečinok pre kópie. Prázdne = „Steam-Screenshots“ vo vašich obrázkoch. Ak vyberiete priečinok, ktorý synchronizuje váš cloud, napríklad Proton Drive alebo OneDrive, obrázky sa tam dostanú samy. (3.3.8) |
| `ssg_layout` | `game` | Kopírovať snímky obrazovky automaticky – Ako sú kópie zoradené: `game` = Jeden priečinok na hru / `game_year` = Hra, potom rok / `year_game` = Rok, potom hra / `month` = Jeden priečinok na mesiac / `flat` = Všetko v jednom priečinku (3.3.8) |
| `ssg_scope` | `all` | Kopírovať snímky obrazovky automaticky – Ktoré hry: `all` = Všetky, ktoré hrám / `only` = Len tie v zozname / `except` = Všetky okrem tých v zozname (3.3.8) |
| `ssg_games` | `[]` | Kopírovať snímky obrazovky automaticky – Zoznam hier (AppID) (3.3.8) |
| `ssg_play` | zapnuté | Kopírovať snímky obrazovky automaticky – Pozrieť sa, keď prestanem hrať hru (3.3.8) |
| `ssg_wait` | 10 | Kopírovať snímky obrazovky automaticky – Sekúnd počkať po skončení hry [5–600] (3.3.8) |
| `ssg_every` | 60 | Kopírovať snímky obrazovky automaticky – Pozrieť sa aj každých … minút (0 = nie) [0–1440] (3.3.8) |
| `ssg_start` | zapnuté | Kopírovať snímky obrazovky automaticky – Pozrieť sa aj po spustení programu (3.3.8) |
| `ssg_past` | zapnuté | Kopírovať snímky obrazovky automaticky – Kopírovať aj staršie obrázky (3.3.8) |
| `ssg_readable` | zapnuté | Kopírovať snímky obrazovky automaticky – Pomenovať súbory podľa hry a dátumu (3.3.8) |
| `ssg_hidden` | vypnuté | Kopírovať snímky obrazovky automaticky – Kopírovať aj obrázky skrytých hier (3.3.8) |
| `ssg_accounts` | vypnuté | Kopírovať snímky obrazovky automaticky – Obrázky všetkých účtov Steam na tomto PC (3.3.8) |
| `ssg_free_mb` | 1000 | Kopírovať snímky obrazovky automaticky – Nechať na disku voľných aspoň … MB (0 = nekontrolovať) [0–1000000] (3.3.8) |
| `ssg_tell` | `trouble` | Kopírovať snímky obrazovky automaticky – Správy o skopírovaných snímkach: `trouble` = Len keď sa niečo pokazilo / `all` = Vždy, keď sa niečo skopírovalo / `none` = Nikdy (3.3.8) |
| `ssg_desktop` | zapnuté | Kopírovať snímky obrazovky automaticky – Správa na tomto PC (3.3.8) |
| `ssg_phone` | zapnuté | Kopírovať snímky obrazovky automaticky – Správa do telefónu (3.3.8) |
| `room_on` | vypnuté | Uvoľniť miesto na plných diskoch – Sledovať disky a dať vedieť, keď je niektorý takmer plný (3.4.0) |
| `room_mode` | `gb` | Uvoľniť miesto na plných diskoch – Disk sa považuje za takmer plný: `gb` = pod určitým počtom GB / `percent` = pod určitým podielom disku (3.4.0) |
| `room_gb` | 50 | Uvoľniť miesto na plných diskoch – Dať vedieť pod … GB voľných [1–100000] (3.4.0) |
| `room_percent` | 10 | Uvoľniť miesto na plných diskoch – Dať vedieť pod … percent voľných [1–90] (3.4.0) |
| `room_goal` | 100 | Uvoľniť miesto na plných diskoch – Toľkoto GB má byť nakoniec voľných [1–100000]. Program označí len toľko hier, koľko na to treba. Na malých diskoch žiada najviac 90 percent. (3.4.0) |
| `room_order` | `mix` | Uvoľniť miesto na plných diskoch – Navrhovať najprv: `mix` = Veľké a dlho nehrané / `old` = Najdlhšie nehrané / `size` = Najväčšie / `hours` = Tie s najmenej vlastnými hodinami (3.4.0) |
| `room_real` | zapnuté | Uvoľniť miesto na plných diskoch – Najprv odpočítať moje idlovanie. Odpočítať sa dajú len behy, ktoré si tento program zapísal. Bez toho sa hra idlovaná včera počíta ako včera hraná. (3.4.0) |
| `room_rest` | 90 | Uvoľniť miesto na plných diskoch – Hry naozaj hrané za posledných … dní zostanú (0 = nehľadieť na to) [0–3650] (3.4.0) |
| `room_fresh` | 14 | Uvoľniť miesto na plných diskoch – Nevyskúšané hry zostanú … dní po inštalácii alebo aktualizácii [0–365] (3.4.0) |
| `room_hours` | 0 | Uvoľniť miesto na plných diskoch – Hry s … a viac vlastnými hodinami zostanú (0 = nehľadieť na to) [0–100000] (3.4.0) |
| `room_min_mb` | 1000 | Uvoľniť miesto na plných diskoch – Nenavrhovať hry pod … MB [0–1000000] (3.4.0) |
| `room_leftovers` | zapnuté | Uvoľniť miesto na plných diskoch – Najprv počítať to, na čo Steam zabudol. Vyrovnávacia pamäť shaderov, súbory Workshopu a sťahovania hier, ktoré už nie sú nainštalované. Idú do koša v časti „Zvyšky“, potom musí odísť menej hier. (3.4.0) |
| `room_never` | `[]` | Uvoľniť miesto na plných diskoch – Tieto hry nikdy nenavrhovať. AppID oddelené čiarkami. Zoznam v okne aj aplikácia v telefóne na to majú tlačidlo. (3.4.0) |
| `room_skip` | `""` | Uvoľniť miesto na plných diskoch – Tieto disky nechať na pokoji. Napríklad D: alebo /media/games, viac ich oddeľte bodkočiarkami. (3.4.0) |
| `room_every` | 60 | Uvoľniť miesto na plných diskoch – Pozrieť sa každých … minút [5–1440] (3.4.0) |
| `room_again` | 7 | Uvoľniť miesto na plných diskoch – Pripomenúť znova po … dňoch (0 = len raz) [0–365] (3.4.0) |
| `room_desktop` | zapnuté | Uvoľniť miesto na plných diskoch – Správa na tomto PC (3.4.0) |
| `room_phone` | zapnuté | Uvoľniť miesto na plných diskoch – Správa do telefónu (3.4.0) |
| `diary_on` | zapnuté | Herný denník – Viesť denník (3.4.1) |
| `diary_min` | 3 | Herný denník – Kratšie relácie sa nepočítajú (minúty) [0–120] (3.4.1) |
| `diary_gap` | 10 | Herný denník – Prestávka do … minút je ešte tá istá relácia [0–240]. Pre reštart alebo pád. Samotná prestávka sa ako hranie nepočíta. (3.4.1) |
| `diary_break` | 0 | Herný denník – Pripomenúť prestávku po … minútach (0 = nikdy) [0–1440] (3.4.1) |
| `diary_limit` | 0 | Herný denník – Dať vedieť, keď v jeden deň odohrám … minút (0 = nikdy) [0–1440] (3.4.1) |
| `diary_report` | `none` | Herný denník – Súhrn: `none` = Nikdy / `week` = Každý týždeň, v pondelok / `month` = Každý mesiac, prvého (3.4.1) |
| `diary_max` | 24 | Herný denník – Dlhšie relácie sa nepočítajú (hodiny) [0–168]. Niekto zabudol hru zatvoriť. 0 = počíta sa každá relácia. (3.4.1) |
| `diary_day` | 0 | Herný denník – Deň sa začína o … hodine [0–12]. Pri 5 patrí noc hrania do štvrtej ešte k predošlému večeru. (3.4.1) |
| `diary_never` | `[]` | Herný denník – Nie do denníka. AppID oddelené čiarkami: napríklad programy zo Steamu, ktoré bežia celý deň. (3.4.1) |
| `diary_keep` | 0 | Herný denník – Zabudnúť relácie po … dňoch [0–36500]. 0 = ponechať navždy. Čo sa zabudne, to sa nedá vrátiť. (3.4.1) |
| `diary_break_again` | 30 | Herný denník – … a znova každých … minút (0 = len raz) [0–1440] (3.4.1) |
| `diary_hour` | 9 | Herný denník – Súhrn nie skôr než o … hodine [0–23] (3.4.1) |
| `diary_desktop` | zapnuté | Herný denník – Správa na tomto PC (3.4.1) |
| `diary_phone` | zapnuté | Herný denník – Správa do telefónu (3.4.1) |
| `trophy_own` | vypnuté | Vitrína trofejí – Len hry bez pomoci tohto programu. Vynechá každú hru, v ktorej niekedy bežal režim achievementov alebo ktorú dokončil, pokiaľ si to tento program pamätá. (3.4.3) |
| `trophy_on` | vypnuté | Vitrína trofejí – Hľadať nové samo (3.4.3) |
| `trophy_hours` | 24 | Vitrína trofejí – Pozrieť sa každých … hodín [1–336] (3.4.3) |
| `trophy_tell` | `none` | Vitrína trofejí – Ohlásiť, keď pribudne vzácny: `none` = Nikdy / `own` = Len hry bez pomoci tohto programu / `all` = Všetky hry (3.4.3) |
| `trophy_rare` | 5 | Vitrína trofejí – Vzácne pre správu: do … % hráčov [0.1–50] (3.4.3) |
| `trophy_secret` | zapnuté | Vitrína trofejí – Zobraziť text skrytých achievementov (3.4.3) |
| `trophy_zero` | zapnuté | Vitrína trofejí – Počítať achievementy s 0,0 %. Steam píše 0,0 % aj vtedy, keď je achievement úplne nový alebo sú jeho čísla pokazené. (3.4.3) |
| `trophy_per_game` | 0 | Vitrína trofejí – Najviac … z každej hry v zozname [0–50]. 0 = 50 najvzácnejších z každej hry. Súčty vždy počítajú všetky. (3.4.3) |
| `trophy_most` | 0 | Vitrína trofejí – Vynechať hry s viac než … achievementmi [0–10000]. 0 = bez limitu. Niektoré hry ich rozdávajú tisíce za nič. (3.4.3) |
| `trophy_skip` | `[]` | Vitrína trofejí – Vynechať tieto hry. AppID oddelené čiarkami. Nepočítajú sa do zoznamu ani do súčtov. (3.4.3) |
| `trophy_days` | 30 | Vitrína trofejí – Percentá prečítať znova po … dňoch [1–365]. Medzitým sa pýta len na hry s novými achievementmi. Pri veľkej knižnici to Steamu aj vám ušetrí veľa čakania. (3.4.3) |
| `trophy_batch` | 50 | Vitrína trofejí – Hier na jednu otázku Steamu [5–100] (3.4.3) |
| `trophy_pause` | 1 | Vitrína trofejí – Pauza medzi dvoma otázkami, sekundy [0.5–30] (3.4.3) |
| `trophy_desktop` | zapnuté | Vitrína trofejí – Správa na tomto PC (3.4.3) |
| `trophy_phone` | zapnuté | Vitrína trofejí – Správa do telefónu (3.4.3) |
| `pile_on` | zapnuté | Hromada hanby – Dohliadať na hromadu. Pozrie sa niekoľkokrát denne a raz za deň si zapíše, aká vysoká je hromada, pre graf a správy. Steamu sa pritom na nič nepýta. (3.4.4) |
| `pile_touch` | 15 | Hromada hanby – Naozaj hrané menej než … minút = nedotknuté [0–600] (3.4.4) |
| `pile_rest` | 60 | Hromada hanby – Ležiace po … dňoch bez hrania [1–3650] (3.4.4) |
| `pile_time` | `main` | Hromada hanby – Ktorý čas prejdenia sa počíta: `main` = Príbeh (odporúčané) / `extra` = Príbeh s extrami / `full` = Všetko (100 %). Ak chýba, použije sa najbližší iný. Vaše vlastné časy majú vždy prednosť. (3.4.4) |
| `pile_done` | 100 | Hromada hanby – Dohrané od … % času prejdenia [10–500]. Steam neprezradí, či ste videli záverečné titulky, takže musia stačiť hodiny. Ak pri niektorej hre stav nesedí, nastavte ho ručne v zozname. (3.4.4) |
| `pile_full` | zapnuté | Hromada hanby – Všetky achievementy = zvládnuté. Len ak ste ich odomkli sami. Hry, v ktorých achievementy odomkol tento program, sa nepočítajú a rovnako ani hry, ktoré ste nikdy nehrali. (3.4.4) |
| `pile_guess` | 0 | Hromada hanby – Hry bez známeho času: predpokladať … hodín (0 = nechať otvorené) [0–1000]. Používa sa pre zostávajúci čas a pre „dohrané“. Také časy sú označené znakom ~. (3.4.4) |
| `pile_igdb` | zapnuté | Hromada hanby – Pýtať sa IGDB na chýbajúce časy. Len s vaším vlastným bezplatným kľúčom IGDB, rovnakým ako pre časy prejdenia v knižnici. Bez neho sa počítajú len uložené a vlastné časy. (3.4.4) |
| `pile_going` | zapnuté | Hromada hanby – Na hromade sú aj hry, ktoré práve hrám (3.4.4) |
| `pile_free` | vypnuté | Hromada hanby – Počítať bezplatné hry (3.4.4) |
| `pile_family` | vypnuté | Hromada hanby – Počítať hry požičané z Rodiny Steam (3.4.4) |
| `pile_never` | `[]` | Hromada hanby – Nedávať na hromadu. AppID oddelené čiarkami: napríklad benchmarky a nástroje. (3.4.4) |
| `pile_order` | `near` | Hromada hanby – Čo dohrať ako ďalšie: `near` = Najprv tie najďalej rozohrané / `short` = Najprv tie s najmenším zvyškom času / `old` = Najprv tie, čo čakajú najdlhšie / `long` = Najprv tie s najväčším zvyškom času (3.4.4) |
| `pile_next_max` | 0 | Hromada hanby – Navrhovať len hry, ktorým zostáva najviac … hodín (0 = akékoľvek) [0–10000] (3.4.4) |
| `pile_pace` | 0 | Hromada hanby – Hrám … hodín týždenne (0 = vypočítať) [0–168]. Počíta sa z vášho herného denníka alebo z posledných dvoch týždňov na Steame, kým je denník mladý. Idlovanie nie je hranie. (3.4.4) |
| `pile_pace_days` | 30 | Hromada hanby – Vypočítať z posledných … dní [7–365] (3.4.4) |
| `pile_cheer` | vypnuté | Hromada hanby – Dať vedieť, keď dohrám hru (3.4.4) |
| `pile_report` | `none` | Hromada hanby – Súhrn: `none` = Nikdy / `week` = Každý týždeň, v pondelok / `month` = Každý mesiac, prvého (3.4.4) |
| `pile_hour` | 9 | Hromada hanby – Súhrn nie skôr než o … hodine [0–23] (3.4.4) |
| `pile_desktop` | zapnuté | Hromada hanby – Správa na tomto PC (3.4.4) |
| `pile_phone` | zapnuté | Hromada hanby – Správa do telefónu (3.4.4) |
| `gone_on` | zapnuté | Už sa nepredávajú – Sledovať obchod samo od seba. Len tak je známy deň, keď hra zmizne. Na každých 200 hier stačí jedna otázka na Steam, bez kľúča aj prihlásenia. (3.4.7) |
| `gone_tell` | `none` | Už sa nepredávajú – Poslať správu: `none` = Nikdy / `gone` = Keď hra zmizne / `both` = Keď niektorá zmizne alebo sa vráti (3.4.7) |
| `gone_order` | `newest` | Už sa nepredávajú – Poradie zoznamu: `newest` = Naposledy zmiznuté ako prvé / `name` = Podľa názvu / `hours` = Najprv najhranejšie (3.4.7) |
| `gone_wishes` | vypnuté | Už sa nepredávajú – Sledovať aj môj zoznam želaní. Čo zmizne odtiaľ, to si na Steame už vôbec nekúpite. Takéto hry majú v zozname srdiečko. (3.4.7) |
| `gone_elsewhere` | zapnuté | Už sa nepredávajú – Overiť, či sa ešte predáva v inej krajine. Na chýbajúce hry sa opýta obchodu USA (v USA britského). Čo sa tam predáva, je uvedené ako „nie vo vašej krajine“. Vaša krajina je tá, ktorá je nastavená pre zoznam želaní. (3.4.7) |
| `gone_apps` / `gone_tools` | vypnuté / vypnuté | Už sa nepredávajú – Aj programy / Aj nástroje (4.0.6) |
| `gone_demos` | vypnuté | Už sa nepredávajú – Aj demá a testovacie verzie. Samostatne sa nikdy nepredávali. Keď stránka v obchode zmizne, len názov prezradí, čo to bolo, napríklad „Playtest“ alebo „Demo“. (4.0.6) |
| `gone_family` | vypnuté | Už sa nepredávajú – Počítať hry požičané z Rodiny Steam (3.4.7) |
| `gone_sure` | 12 | Už sa nepredávajú – Pozrieť sa druhý raz po … hodinách, až potom sa to počíta [0–72]. Obchod Steam máva zlý deň. 0 = počíta sa prvý pohľad. (3.4.7) |
| `gone_hours` | 24 | Už sa nepredávajú – Pozrieť sa každých … hodín [6–336] (3.4.7) |
| `gone_batch` | 200 | Už sa nepredávajú – Hier na jednu otázku Steamu [20–200] (3.4.7) |
| `gone_pause` | 2 | Už sa nepredávajú – Pauza medzi dvoma otázkami, sekundy [0.5–30] (3.4.7) |
| `gone_skip` | `[]` | Už sa nepredávajú – Vynechať tieto hry. AppID oddelené čiarkami. Nepočítajú sa do zoznamu ani do súčtov. (3.4.7) |
| `gone_desktop` | zapnuté | Už sa nepredávajú – Správa na tomto PC (3.4.7) |
| `gone_phone` | zapnuté | Už sa nepredávajú – Správa do telefónu (3.4.7) |
| `addon_on` | zapnuté | DLC vašich hier – Udržiavať ceny aktuálne automaticky. Jedna otázka na Steam na každých 200 hier a každých 200 DLC, bez kľúča a bez prihlásenia. (3.4.9) |
| `addon_tell` | `none` | DLC vašich hier – Poslať správu: `none` = Nikdy / `sale` = Keď je chýbajúce DLC v zľave / `new` = Keď vyjde nové DLC / `both` = Oboje (3.4.9) |
| `addon_cut` | 50 | DLC vašich hier – Od tejto zľavy v % [1–100] (3.4.9) |
| `addon_max` | 0 | DLC vašich hier – Len do tejto ceny (0 = ľubovoľná) [0–1000]. V mene vášho obchodu. Platí len pre správy, zoznam vždy ukazuje všetko. (3.4.9) |
| `addon_order` | `cut` | DLC vašich hier – Poradie zoznamu: `cut` = Najprv najväčšia zľava / `price` = Najprv najlacnejšie / `name` = Podľa názvu / `game` = Podľa hry / `newest` = Najprv najnovšie vydané (3.4.9) |
| `addon_games_order` | `near` | DLC vašich hier – Poradie hier: `near` = Najprv tam, kde chýba najmenej / `cost` = Najprv najlacnejšie skompletizovateľné / `name` = Podľa názvu / `hours` = Najprv najhranejšie (3.4.9) |
| `addon_music` | zapnuté | DLC vašich hier – Počítať soundtracky (3.4.9) |
| `addon_soon` | vypnuté | DLC vašich hier – Zobraziť aj ohlásené DLC (3.4.9) |
| `addon_off` | vypnuté | DLC vašich hier – Zobraziť DLC, ktoré sa nedajú kúpiť. Nikdy sa nepočítajú ako chýbajúce, lebo takto hru nemôže skompletizovať nikto. (3.4.9) |
| `addon_family` | vypnuté | DLC vašich hier – Počítať hry požičané z Rodiny Steam (3.4.9) |
| `addon_played` | 0 | DLC vašich hier – Len hry s aspoň … hodinami [0–10000] (3.4.9) |
| `addon_hours` | 24 | DLC vašich hier – Pozrieť sa každých … hodín [6–336] (3.4.9) |
| `addon_days` | 7 | DLC vašich hier – Hľadať nové DLC každých … dní [1–90] (3.4.9) |
| `addon_batch` | 200 | DLC vašich hier – Hier na jednu otázku Steamu [20–200] (3.4.9) |
| `addon_pause` | 2 | DLC vašich hier – Pauza medzi dvoma otázkami, sekundy [0.5–30] (3.4.9) |
| `addon_skip` | `[]` | DLC vašich hier – Vynechať tieto hry. AppID hier alebo jednotlivých DLC oddelené čiarkami. Nepočítajú sa ani v zozname, ani v súčtoch. (3.4.9) |
| `addon_desktop` | zapnuté | DLC vašich hier – Správa na tomto PC (3.4.9) |
| `addon_phone` | zapnuté | DLC vašich hier – Správa do telefónu (3.4.9) |
| `lo_on` | zapnuté | Možnosti spustenia – Pozerať sa samo. Číta jediný súbor na tomto PC. Steamu sa to na nič nepýta. (3.5.0) |
| `lo_auto` | zapnuté | Možnosti spustenia – Zapísať zmeny hneď po zatvorení Steamu. Vypnuté: počkajú, kým nestlačíte „Zapísať teraz“. Steam sa kvôli tomu nikdy nezatvára. (3.5.0) |
| `lo_notice` | zapnuté | Možnosti spustenia – Zaznamenať, čo sa zmení mimo tohto programu. Bez toho sa nedá vrátiť nič, čo Steam zabudol. (3.5.0) |
| `lo_order` | `name` | Možnosti spustenia – Poradie zoznamu: `name` = Podľa názvu / `hours` = Najprv najhranejšie / `changed` = Naposledy zmenené ako prvé (3.5.0) |
| `lo_minutes` | 60 | Možnosti spustenia – Pozrieť sa každých … minút [5–1440] (3.5.0) |
| `lo_wait` | 10 | Možnosti spustenia – Počkať … sekúnd po zatvorení Steamu [0–120] (3.5.0) |
| `lo_hints` | zapnuté | Možnosti spustenia – Upozorniť na to, čo vyzerá ako preklep. Neuzavretá úvodzovka, slovo dvakrát, chýbajúce %command%. Len rady: čomu hra rozumie, vie iba ona. (3.5.0) |
| `lo_tools` | vypnuté | Možnosti spustenia – Aj to, čo nie je vo vašej knižnici. Po vrátených hrách a nástrojoch často zostanú možnosti spustenia. Steam tu uvádza len ich číslo. (3.5.0) |
| `lo_keep` | 365 | Možnosti spustenia – Uchovávať zmeny … dní (0 = navždy) [0–3650] (3.5.0) |
| `lo_backups` | 10 | Možnosti spustenia – Kópie súboru Steamu [1–50]. Pred každým zápisom sa urobí jedna. Keď ich je viac, najstaršia zmizne. (3.5.0) |
| `lo_desktop` | zapnuté | Možnosti spustenia – Správa na tomto PC (3.5.0) |
| `lo_templates` | `["-novid -nojoy", "-windowed -noborder", "gamemoderun %command%"]` | Možnosti spustenia – Uložiť ako šablónu (3.5.0) |
| `players_on` | zapnuté | Počty hráčov – Pozerať sa samo. Steam na jednu otázku odpovie za jednu hru. Veľkej knižnice sa preto pýta po hŕstkach rozložených cez deň, bez kľúča aj bez prihlásenia. (3.5.2) |
| `players_hours` | 24 | Počty hráčov – Pozrieť sa každých … hodín [3–336] (3.5.2) |
| `players_tell` | `none` | Počty hráčov – Poslať správu: `none` = Nikdy / `wake` = Keď sa hra prebúdza / `fall` = Keď hra zaspáva / `both` = Oboje (3.5.2) |
| `players_order` | `most` | Počty hráčov – Poradie zoznamu: `most` = Najprv najviac hráčov / `least` = Najprv najmenej hráčov / `change` = Najprv najväčší rozdiel / `name` = Podľa názvu / `hours` = Najprv najhranejšie (3.5.2) |
| `players_tiny` | 20 | Počty hráčov – Takmer nikto: menej než … hráčov [2–1000] (3.5.2) |
| `players_big` | 10000 | Počty hráčov – Plný dom: od … hráčov [100–1000000] (3.5.2) |
| `players_rise` | 200 | Počty hráčov – Prebúdza sa: aspoň o … % viac než zvyčajne [20–5000] (3.5.2) |
| `players_fall` | 70 | Počty hráčov – Zaspáva: aspoň o … % menej než zvyčajne [20–95] (3.5.2) |
| `players_least` | 50 | Počty hráčov – … a aspoň o toľkoto hráčov [1–100000]. Z jedného hráča na štyroch by inak bol nával 300 %. (3.5.2) |
| `players_days` | 14 | Počty hráčov – Zvyčajné je stred posledných … dní [3–60]. Program potrebuje tri vlastné dni, kým vie povedať, čo je pri hre zvyčajné. (3.5.2) |
| `players_sure` | 3 | Počty hráčov – Platí, až keď je to tak aj po … hodinách [0–72]. O štvrtej ráno je ticho v každej hre. 0 = platí prvý pohľad. (3.5.2) |
| `players_played` | vypnuté | Počty hráčov – Len hry, ktoré som už hral či hrala (3.5.2) |
| `players_apps` / `players_tools` / `players_demos` | vypnuté / vypnuté / vypnuté | Počty hráčov – Aj programy / Aj nástroje / Aj demá (4.0.6) |
| `players_family` | zapnuté | Počty hráčov – Počítať hry požičané z Rodiny Steam (3.5.2) |
| `players_skip` | `[]` | Počty hráčov – Vynechať tieto hry. AppID oddelené čiarkami. Nepočítajú sa do zoznamu ani do súčtov. (3.5.2) |
| `players_batch` | 200 | Počty hráčov – Hier na jeden pohľad [20–2000]. Automatický pohľad sa spýta na toľkoto hier, ďalšie nasledujú o 15 minút. Tlačidlo sa spýta na všetky. (3.5.2) |
| `players_pause` | 1.5 | Počty hráčov – Pauza medzi dvoma otázkami, sekundy [0.5–30] (3.5.2) |
| `players_keep` | 60 | Počty hráčov – Uchovávať čísla každého dňa … dní [7–365] (3.5.2) |
| `players_desktop` | zapnuté | Počty hráčov – Správa na tomto PC (3.5.2) |
| `players_phone` | zapnuté | Počty hráčov – Správa do telefónu (3.5.2) |
| `cl_on` | zapnuté | Uložené hry v Steam Cloude – Udržiavať zoznam aktuálny. Potrebuje webové prihlásenie z bezplatných balíkov a zakaždým jednu otázku na Steam. (3.5.3) |
| `cl_days` | 3 | Uložené hry v Steam Cloude – Pozrieť sa každých … dní [1–90] (3.5.3) |
| `cl_copy` | vypnuté | Uložené hry v Steam Cloude – Kopírovať nové a zmenené súbory automaticky. Prvýkrát to môže chvíľu trvať: každá hra stojí jednu otázku, každý súbor jedno stiahnutie. (3.5.3) |
| `cl_dir` | `""` | Uložené hry v Steam Cloude – Priečinok pre kópie. Prázdne = „Steam-Cloud“ vo vašich dokumentoch. Každá hra dostane vlastný priečinok. (3.5.3) |
| `cl_scope` | `all` | Uložené hry v Steam Cloude – Ktoré hry: `all` = Všetky so súbormi v cloude / `only` = Len tie v zozname / `except` = Všetky okrem tých v zozname / `absent` = Len hry, ktoré na tomto PC nie sú nainštalované (3.5.3) |
| `cl_games` | `[]` | Uložené hry v Steam Cloude – Zoznam hier (AppID). Čísla oddelené čiarkami, napríklad 620, 440. AppID je v adrese stránky v obchode. (3.5.3) |
| `cl_hidden` | vypnuté | Uložené hry v Steam Cloude – Kopírovať aj súbory skrytých hier. Ich názov by potom stál na priečinku, kde ho vidí každý. (3.5.3) |
| `cl_keep` | 3 | Uložené hry v Steam Cloude – Koľko starších verzií každého súboru ponechať [0–50]. Sú v priečinku „_old“ danej hry. 0 = nová verzia nahradí starú. (3.5.3) |
| `cl_recheck` | 14 | Uložené hry v Steam Cloude – Do každej hry sa znova pozrieť po … dňoch [1–365]. Zoznam Steamu ukazuje len počet a zaokrúhlenú veľkosť. Takto sa nájde aj súbor, ktorý sa zmenil, ale nenarástol. (3.5.3) |
| `cl_file_mb` | 500 | Uložené hry v Steam Cloude – Vynechať súbory väčšie než … MB [1–10000] (3.5.3) |
| `cl_free_mb` | 1000 | Uložené hry v Steam Cloude – Nechať na disku voľných aspoň … MB (0 = nekontrolovať) [0–1000000] (3.5.3) |
| `cl_pause` | 1 | Uložené hry v Steam Cloude – Pauza medzi dvoma otázkami, sekundy [0.5–30] (3.5.3) |
| `cl_order` | `size` | Uložené hry v Steam Cloude – Poradie zoznamu: `size` = Najprv najväčšie / `name` = Podľa názvu / `files` = Najprv najviac súborov / `copied` = Najprv naposledy skopírované (3.5.3) |
| `cl_tell` | `trouble` | Uložené hry v Steam Cloude – Správy o skopírovaných súboroch: `trouble` = Len keď sa niečo pokazilo / `all` = Vždy, keď sa niečo skopírovalo / `none` = Nikdy (3.5.3) |
| `cl_desktop` | zapnuté | Uložené hry v Steam Cloude – Správa na tomto PC (3.5.3) |
| `cl_phone` | zapnuté | Uložené hry v Steam Cloude – Správa do telefónu (3.5.3) |
| `jot_tell` | `none` | Poznámky o hrách – Pripomenúť mi: `none` = Nikdy / `start` = Keď sa hra spustí / `stop` = Keď sa hra skončí / `both` = Oboje. Pri spustení hry sa ukáže jej poznámka, na konci otázka, kde ste skončili. Hry, ktoré idluje tento program, sa nepočítajú. (3.5.5) |
| `jot_scale` | `stars` | Poznámky o hrách – Hodnotiť ako: `stars` = Päť hviezdičiek, aj polovičky / `ten` = 1 až 10 / `hundred` = 1 až 100 (3.5.5) |
| `jot_order` | `changed` | Poznámky o hrách – Poradie zoznamu: `changed` = Naposledy zmenené ako prvé / `name` = Podľa názvu / `rating` = Najlepšie hodnotenie ako prvé / `hours` = Najprv najhranejšie (3.5.5) |
| `jot_pinned` | vypnuté | Poznámky o hrách – Pripomínať len pripnuté hry (3.5.5) |
| `jot_known` | vypnuté | Poznámky o hrách – Na konci sa pýtať, len ak hra už poznámku má (3.5.5) |
| `jot_after` | 10 | Poznámky o hrách – Opýtať sa až po toľkýchto minútach hrania [0–600] (3.5.5) |
| `jot_again` | 60 | Poznámky o hrách – Tú istú poznámku znova ukázať najskôr po … minútach [0–1440] (3.5.5) |
| `jot_show` | 300 | Poznámky o hrách – Znakov poznámky v správe [20–1000] (3.5.5) |
| `jot_never` | `[]` | Poznámky o hrách – Na tieto hry nikdy neupozorňovať (AppID oddelené čiarkami) (3.5.5) |
| `jot_desktop` | zapnuté | Poznámky o hrách – Správa na tomto PC (3.5.5) |
| `jot_phone` | vypnuté | Poznámky o hrách – Správa do telefónu. Správa uvedie hru a to, že k nej je poznámka. Čo ste napísali, v nej nie je. (3.5.5) |
| `shops_on` | vypnuté | Hry z iných obchodov – Čítať zoznamy samo. Treba to len pre správy. Inak sa súbory prečítajú, keď otvoríte stránku. (3.5.6) |
| `shops_hours` | 24 | Hry z iných obchodov – Pozrieť sa každých … hodín [1–336] (3.5.6) |
| `shops_tell` | `none` | Hry z iných obchodov – Poslať správu: `none` = Nikdy / `double` = Keď mám hru dvakrát / `wish` = Keď už želanú hru mám inde / `both` = Oboje (3.5.6) |
| `shops_order` | `name` | Hry z iných obchodov – Poradie zoznamu: `name` = Podľa názvu / `shop` = Podľa obchodu / `hours` = Najprv najhranejšie (3.5.6) |
| `shops_epic` | zapnuté | Hry z iných obchodov – Epic Games Launcher. Pozná vaše nainštalované hry a zvyčajne aj zvyšok vašej knižnice Epic. (3.5.6) |
| `shops_galaxy` | zapnuté | Hry z iných obchodov – GOG Galaxy (3.5.6) |
| `shops_linked` | zapnuté | Hry z iných obchodov – Aj to, čo je prepojené s GOG Galaxy. Ak máte v Galaxy prepojený Epic, Xbox, Ubisoft alebo iné, uvedú sa aj ich hry. Steam sa vynechá. (3.5.6) |
| `shops_heroic` | zapnuté | Hry z iných obchodov – Heroic Games Launcher. Pozná Epic, GOG a Amazon, aj na Linuxe a Macu. (3.5.6) |
| `shops_amazon` | zapnuté | Hry z iných obchodov – Amazon Games (3.5.6) |
| `shops_loose` | zapnuté | Hry z iných obchodov – Pri porovnávaní nehľadieť na edíciu. „Ultimate Edition“ alebo „GOTY“ za názvom sa nepočíta. Také zhody sú označené slovom „asi“. Remastery zostávajú samostatnými hrami. (3.5.6) |
| `shops_family` | vypnuté | Hry z iných obchodov – Počítať hry požičané z Rodiny Steam (3.5.6) |
| `shops_wishes` | zapnuté | Hry z iných obchodov – Porovnať s mojím zoznamom želaní na Steame. Použije zoznam želaní tak, ako ho tento program prečítal naposledy, takže sa Steamu nepýta. (3.5.6) |
| `shops_apart` | `[]` | Hry z iných obchodov – Tieto hry nikdy neporovnávať. Názvy oddelené čiarkami, pre hry, ktoré sa len náhodou volajú rovnako. To isté urobí kliknutie pravým tlačidlom v zozname. (3.5.6) |
| `shops_desktop` | zapnuté | Hry z iných obchodov – Správa na tomto PC (3.5.6) |
| `shops_phone` | zapnuté | Hry z iných obchodov – Správa do telefónu (3.5.6) |
| `comp_on` | zapnuté | Programy pre vaše hry – Spúšťať a zatvárať programy automaticky. Vypnuté: nič sa už nespustí. Čo je práve otvorené, sa po hre ešte zatvorí. (3.5.8) |
| `comp_linger` | 15 | Programy pre vaše hry – Počkať po hre (sekundy) [0–600]. Hra, ktorá spadne alebo sa v tomto čase spustí znova, programy nezatvorí. (3.5.8) |
| `comp_grace` | 10 | Programy pre vaše hry – Čas na zatvorenie (sekundy) [1–120]. Potom sa to berie ako nezatvorené. Násilím len tam, kde ste to pri programe zvolili. (3.5.8) |
| `comp_keep` | 100 | Programy pre vaše hry – Položiek v histórii (0 = žiadne) [0–1000] (3.5.8) |
| `comp_tell` | `trouble` | Programy pre vaše hry – Poslať správu: `none` = Nikdy / `trouble` = Len keď sa niečo pokazí / `all` = Každé spustenie a každé ukončenie (3.5.8) |
| `comp_never` | `[]` | Programy pre vaše hry – Hry, ktoré nikdy nespustia program (AppID oddelené čiarkami) (3.5.8) |
| `comp_desktop` | zapnuté | Programy pre vaše hry – Správa na tomto PC (3.5.8) |
| `comp_phone` | vypnuté | Programy pre vaše hry – Správa do telefónu (3.5.8) |
| `mods_on` | zapnuté | Mody z Workshopu – Sledovať moje mody. Jedna otázka na Steam na 100 modov, bez kľúča a bez prihlásenia. (3.5.9) |
| `mods_hours` | 12 | Mody z Workshopu – Pozrieť sa každých … hodín [1–336] (3.5.9) |
| `mods_fresh` | 14 | Mody z Workshopu – Za nedávno aktualizované sa považuje … dní [1–365] (3.5.9) |
| `mods_sure` | 6 | Mody z Workshopu – Zmiznutý mod oznámiť až po … hodinách [0–72]. Dovtedy musí to isté potvrdiť druhý pohľad. Niektorí autori mod len na chvíľu skryjú, kým na ňom pracujú. (3.5.9) |
| `mods_skip` | `[]` | Mody z Workshopu – Vynechať mody týchto hier. Čísla oddelené čiarkami, napríklad 620, 440. AppID je v adrese stránky v obchode. (3.5.9) |
| `mods_copy` | vypnuté | Mody z Workshopu – Kopírovať nové a zmenené mody samo. Potrebuje ešte raz toľko miesta ako samotné mody. Koľko to je, ukazuje zoznam. (3.5.9) |
| `mods_dir` | `` | Mody z Workshopu – Priečinok pre kópie. Prázdne = „Steam-Workshop“ vo vašich dokumentoch. V ňom priečinok pre každú hru a v tom pre každý mod. (3.5.9) |
| `mods_scope` | `all` | Mody z Workshopu – Mody ktorých hier kopírovať: `all` = Všetky hry s modmi / `only` = Len tie v zozname / `except` = Všetky okrem tých v zozname (3.5.9) |
| `mods_games` | `[]` | Mody z Workshopu – Zoznam hier (AppID). Čísla oddelené čiarkami, napríklad 620, 440. AppID je v adrese stránky v obchode. (3.5.9) |
| `mods_gone_only` | vypnuté | Mody z Workshopu – Kopírovať len mody, ktoré zmizli. Šetrí veľa miesta, ale Steam môže byť rýchlejší a súbory zmaže skôr, než si to program všimne. (3.5.9) |
| `mods_hidden` | vypnuté | Mody z Workshopu – Kopírovať aj mody skrytých hier. Ich názov by potom stál na priečinku, kde ho vidí každý. (3.5.9) |
| `mods_keep` | 1 | Mody z Workshopu – Starších verzií každého modu ponechať [0–20]. Ležia v priečinku „_old“ danej hry: cesta späť, keď aktualizácia pokazí uloženú hru. 0 = nová verzia nahradí starú. (3.5.9) |
| `mods_item_mb` | 5000 | Mody z Workshopu – Vynechať mody väčšie než … MB [1–200000] (3.5.9) |
| `mods_free_mb` | 5000 | Mody z Workshopu – Nechať na disku voľných aspoň … MB (0 = nekontrolovať) [0–1000000] (3.5.9) |
| `mods_order` | `state` | Mody z Workshopu – Poradie zoznamu: `state` = Najprv to, čo si žiada pozornosť / `changed` = Naposledy zmenené ako prvé / `name` = Podľa názvu / `game` = Podľa hry / `size` = Najprv najväčšie (3.5.9) |
| `mods_tell` | `none` | Mody z Workshopu – Správy o modoch: `none` = Nikdy / `gone` = Len keď niektorý zmizne / `update` = Len o aktualizáciách / `both` = O oboch (3.5.9) |
| `mods_desktop` | zapnuté | Mody z Workshopu – Správa na tomto PC (3.5.9) |
| `mods_phone` | zapnuté | Mody z Workshopu – Správa do telefónu (3.5.9) |
| `dl_on` | zapnuté | Sťahovanie v Steame – Dohliadať na sťahovanie v Steame. Číta to, čo Steam na tomto PC aj tak zapisuje, a vedie zoznam dokončeného. Steam sa preto online na nič nepýta. (3.4.6) |
| `dl_yield` | vypnuté | Sťahovanie v Steame – Idlovanie uvoľňuje miesto sťahovaniu. Len keď Steam zadržiava sťahovanie, lebo sa niečo idluje. Herný čas, achievementy a zberateľské karty sa pozastavia, kým sa všetko nestiahne, a potom samy pokračujú. Ak v Steame povolíte sťahovanie počas hrania, netreba to. (3.4.6) |
| `dl_power` | `wait` | Sťahovanie v Steame – Sťahovanie a spánok PC: `off` = Nemajú spolu nič spoločné / `wait` = PC zostane hore, kým sa všetko nestiahne (odporúčané) / `alone` = … a samotné sťahovanie ho potom môže vypnúť. Čo sa stane na konci, určíte v časti „Spánok PC“; kým tam nič nezvolíte, PC len zostane hore. Sťahovania, ktoré ste pozastavili alebo ktoré Steam naplánoval na neskôr, sa nepočítajú. (3.4.6) |
| `dl_tell` | `none` | Sťahovanie v Steame – Dať vedieť, keď je niečo hotové: `none` = Nikdy / `each` = Každá hra / `all` = Raz, keď je všetko stiahnuté (3.4.6) |
| `dl_held` | vypnuté | Sťahovanie v Steame – Dať vedieť, keď Steam sťahovanie zadržiava (3.4.6) |
| `dl_unit` | `bytes` | Sťahovanie v Steame – Zobraziť rýchlosť v: `bytes` = MB/s / `bits` = Mbit/s (3.4.6) |
| `dl_held_after` | 10 | Sťahovanie v Steame – Konať, keď je zadržané … minút [1–1440] (3.4.6) |
| `dl_yield_max` | 120 | Sťahovanie v Steame – Uvoľniť miesto najviac na … minút [5–1440]. Potom idlovanie pokračuje a miesto uvoľní až pre ďalšie sťahovanie. Ak sa nič nesťahuje, hoci uvoľnilo miesto, pokračuje po 15 minútach. (3.4.6) |
| `dl_yield_from` | 0 | Sťahovanie v Steame – Uvoľňovať miesto len od … hodiny [0–23] (3.4.6) |
| `dl_yield_to` | 0 | Sťahovanie v Steame – … do … hodiny [0–23]. Dvakrát tá istá hodina znamená celý deň. (3.4.6) |
| `dl_every` | 15 | Sťahovanie v Steame – Kým je niečo otvorené: pozrieť sa každých … sekúnd [5–600] (3.4.6) |
| `dl_calm` | 60 | Sťahovanie v Steame – Inak: pozrieť sa každých … sekúnd [10–3600] (3.4.6) |
| `dl_min_mb` | 0 | Sťahovanie v Steame – Dať vedieť až od … MB [0–1000000] (3.4.6) |
| `dl_tools` | vypnuté | Sťahovanie v Steame – Počítať vlastné nástroje Steamu (Proton, redistribuovateľné súčasti) (3.4.6) |
| `dl_never` | `[]` | Sťahovanie v Steame – Ignorovať tieto hry. AppID oddelené čiarkami. Nezobrazujú sa ani nehlásia a idlovanie im neuvoľňuje miesto. (3.4.6) |
| `dl_keep` | 365 | Sťahovanie v Steame – Uchovať zoznam … dní (0 = navždy) [0–3650] (3.4.6) |
| `dl_desktop` | zapnuté | Sťahovanie v Steame – Správa na tomto PC (3.4.6) |
| `dl_phone` | zapnuté | Sťahovanie v Steame – Správa do telefónu (3.4.6) |
| `savegame_ludusavi`, `savegame_ludusavi_scope`, `_save` / `_config` / `_untagged` / `_other_os` / `_proton` / `_registry` / `_cloud`, `_max_files` / `_max_mb`, `_extra_roots`, `_url` | true, library, true/true/true/false/true/true/true, 20000/4096, [], "" | uložené hry (Ludusavi, 1.3.9) |
| `savegame_nonsteam` | true | Hľadať aj ich uložené hry (odporúčané) (2.5.5) |
| `savegame_nonsteam_shortcuts` | true | Hry, ktoré ste do Steamu pridali sami (2.5.5) |
| `savegame_nonsteam_hidden` | true | Aj tie, ktoré sú v Steame skryté (2.5.5) |
| `savegame_nonsteam_unknown` | true | Uviesť ich, aj keď nie je známe miesto ukladania (2.5.5) |
| `savegame_nonsteam_match` | priečinok | Nájsť v databáze (2.5.5) |
| `savegame_nonsteam_steam_places` | false | Kontrolovať aj miesta určené len pre verziu zo Steamu (2.5.5) |
| `savegame_nonsteam_folders` | [] | Priečinky s inými hrami (oddelené znakom ;) (2.5.5) |
| `savegame_own_games` | [] | Vlastné hry (2.5.5) |
| `savegame_registry_machine` | true | Aj kľúče pre všetkých používateľov PC (ich obnovenie potrebuje práva správcu) (2.5.5) |
| `savegame_registry_mode` | merge | Pri obnovení (2.5.5) |
| `savegame_registry_max_kb` | 10240 | Poistka – najviac KB na hru (2.5.5) |
| `save_editor_backup` / `_backup_keep` / `_full_backup`, `_confirm`, `_keep_types`, `_check_changed`, `_decompress`, `_hex_fallback`, `_max_mb`, `_sqlite_rows`, `_case` / `_regex` / `_keys` / `_values` / `_whole`, `_hex_width`, `_endian`, `_json_indent`, `_encoding`, `_registry`, `_list_all`, `_format_map` | true / 20 / false, true, true, true, true, true, 64, 5000, false/false/true/true/false, 16, little, auto, auto, true, false, "" | editor uložených hier (1.4.1) |
| `savetab_show`, `_autoscan`, `_extra`, `_backups`, `_sort`, `_double` | all, true, true, true, name, edit | 💾 Uložené hry (1.4.7) |
| `cheats_prefer`, `_only_library`, `_confirm`, `_verify`, `_clamp`, `_check_running`, `_group_digits`, `_mod_updates`, `_own_file` | true, false, true, true, true, true, true, true, "" | Uložené hry zrozumiteľne, ponuka cheatov a mody (1.5.7) |
| `collections_rules` / `collections_prefix` | `tag`, `playtime` / `SIA · ` | upratať kolekcie |
| `collections_auto_rules` | [] | vlastné automatické pravidlá pre kolekcie (1.5.3) |
| `collections_min_size` | 2 | najmenšia kolekcia zo zabudovaných pravidiel (1.5.3) |
| `store_search_facts_limit` | 200 | hry načítané na jedno kliknutie na „Načítať časy prejdenia a ProtonDB“ v hľadaní v obchode (1.9.0) |
| `proton_cache_days` | 30 | koľko dní potrvá, kým sa ProtonDB na hru opýta znova (1.9.0) |
| `proton_pause_ms` | 300 | pauza medzi dvoma otázkami na ProtonDB v milisekundách (1.9.0) |
| `bundles_auto` | zapnuté | Aktualizovať automaticky, keď je zoznam príliš starý (2.1.1) |
| `bundles_cache_hours` | 24 | Príliš starý po (hodinách) (2.1.1) |
| `bundles_full_days` | 14 | Znova prejsť všetky čísla po (dňoch) (2.1.1) |
| `bundles_pause_ms` | 500 | Pauza medzi otázkami (ms) (2.1.1) |
| `bundles_limit` | 5000 | Najviac ukázaných riadkov (0 = všetky, odporúčané 5000) (2.1.1) |
| `bundles_double` | obchod | Dvojité kliknutie (2.1.1) |
| `cart_max_items` | 50 | Najviac na jeden klik (2.1.1) |
| `cart_batch` | 10 | Odoslať spolu (2.1.1) |
| `cart_pause_ms` | 1000 | Pauza medzi dvoma dávkami (ms) (2.1.1) |
| `cart_confirm` | zapnuté | Najprv ukázať zoznam s dnešnými cenami (2.1.1) |
| `cart_warn_total` | 50 | Opýtať sa ešte raz nad (€, 0 = nikdy) (2.1.1) |
| `cart_unmark` | zapnuté | Potom označenie zrušiť (2.1.1) |
| `cart_open` | browser | Potom (2.1.1) |
| `pkgs_on` | vypnuté | Uložiť celý katalóg balíkov do vyrovnávacej pamäte (2.1.9) |
| `pkgs_scope` | skryté | Koľko (2.1.9) |
| `pkgs_stream` | zapnuté | Obnovovať zmenené balíky podľa zoznamu zmien Steamu (2.1.9) |
| `pkgs_minutes` | 5 | Pozrieť do zoznamu zmien každých (minút) (2.1.9) |
| `pkgs_full_days` | 30 | Prejsť všetko znova po (dňoch) (2.1.9) |
| `pkgs_recent` | 100000 | Najnovšie čísla balíkov v krátkom prechode (2.1.9) |
| `pkgs_pause_ms` | 500 | Pauza medzi otázkami (ms) (2.1.9) |
| `pkgs_single` | vypnuté | V hľadaní balíkov ukazovať aj balíky s jedinou hrou (2.1.9) |
| `mkt_on` | vypnuté | Držať celý trh Steam vo vyrovnávacej pamäti (2.3.8) |
| `mkt_scope` | všetky | Čo načítať (2.3.8) |
| `mkt_auto` | zapnuté | Aktualizovať automaticky (2.3.8) |
| `mkt_days` | 7 | Aktualizovať každých (dní) (2.3.8) |
| `mkt_pause` | 5 | Pauza medzi dvoma otázkami (sekundy) (2.3.8) |
| `mkt_rest_minutes` | 5 | Prestávka po „priveľa požiadaviek“ (minúty, zakaždým sa zdvojnásobí) (2.3.8) |
| `mkt_only` | "" | Len tieto hry (AppID) (2.3.8) |
| `mkt_skip` | "" | Vynechať tieto hry (AppID) (2.3.8) |
| `mkt_points` | 60 | Starších cien uchovávať na predmet (2.3.8) |
| `mkt_results` | 1000 | Najviac zhôd, ktoré hľadanie ukáže (2.3.8) |
| `mkt_convert` | zapnuté | Prepočítať ceny na moju menu (2.3.8) |
| `mh_on` | vypnuté | Načítať históriu cien každého predmetu (2.4.4) |
| `mh_scope` | všetky | Čo načítať (2.4.4) |
| `mh_own_first` | zapnuté | Moje vlastné predmety pred všetkým ostatným (2.4.4) |
| `mh_order` | ponuky | Čo ide prvé (2.4.4) |
| `mh_days` | 0 | Znova sa Steamu opýtať na históriu (2.4.4) |
| `mh_keep_days` | 0 | Ako dlhú históriu uchovávať (2.4.4) |
| `mh_min_offers` | 0 | Len predmety s aspoň toľkýmito ponukami (2.4.4) |
| `mh_min_price` | 0.0 | Len predmety od tejto ceny (americké doláre) (2.4.4) |
| `mh_only` | "" | Len tieto hry (AppID) (2.4.4) |
| `mh_skip` | "" | Vynechať tieto hry (AppID) (2.4.4) |
| `mh_pause` | 8 | Pauza medzi dvoma otázkami (sekundy) (2.4.4) |
| `mh_adapt` | zapnuté | Po „priveľa požiadaviek“ samo spomaliť (2.4.4) |
| `mh_rest_minutes` | 5 | Prestávka po „priveľa požiadaviek“ (minúty, zakaždým sa zdvojnásobí) (2.4.4) |
| `mh_cap_gb` | 10 | Tento súbor smie narásť najviac na (GB) (2.4.4) |
| `mh_min_free_gb` | 5 | Na disku vždy nechať toľkoto voľného miesta (GB) (2.4.4) |
| `swap_need` | chýba | Vymeniť karty – Dostanete (2.6.5) |
| `swap_fair` | chýba | Vymeniť karty – Druhá osoba dostane (2.6.5) |
| `swap_keep` | 1 | Vymeniť karty – Koľko kusov z každej karty si necháte (2.6.5) |
| `swap_max` | 20 | Vymeniť karty – Najviac výmen v jednej ponuke (0 = všetky) (2.6.5) |
| `swap_foil` | zapnuté | Vymeniť karty – Vymieňať aj lesklé karty (lesklé len za lesklé) (2.6.5) |
| `swap_skip_full` | zapnuté | Vymeniť karty – Vynechať odznaky, ktoré už majú najvyššiu úroveň (2.6.5) |
| `swap_keep_theirs` | 1 | Vymeniť karty – Koľko kusov z každej karty si nechá druhá osoba (2.6.5) |
| `swap_max_loss` | 0.0 | Vymeniť karty – Vaša karta smie mať vyššiu hodnotu najviac o (0 = o koľkokoľvek) (2.6.5) |
| `swap_skip_games` | – | Vymeniť karty – Vynechať tieto hry (AppID) (2.6.5) |
| `swap_remember_days` | 3 | Vymeniť karty – Karty z otvorenej ponuky odložiť nabok na toľkoto dní (0 = nie) (2.6.5) |
| `swap_most` | 50 | Vymeniť karty – Najviac ľudí na jedno hľadanie (0 = všetci) (2.6.5) |
| `swap_pause` | 8 | Vymeniť karty – Pauza medzi dvoma otázkami (sekundy) (2.6.5) |
| `swap_login` | vypnuté | Vymeniť karty – Čítať s vlastným prihlásením (ukáže aj inventáre otvorené len pre priateľov) (2.6.5) |
| `swap_fill` | zapnuté | Vymeniť karty – Uviesť karty v odkaze na stránku výmeny (2.6.5) |
| `swap_only` | vypnuté | Vymeniť karty – Ukázať len ľudí s vhodnou výmenou (2.6.5) |
| `swap_hours` | 12 | Vymeniť karty – Karty priateľov platia za aktuálne toľkoto hodín (2.6.5) |
| `swap_people` | [] | Vymeniť karty – Pridať osobu (2.6.5) |
| `swap_hidden` | [] | Vymeniť karty – Nikdy sa nepýtať na túto osobu (2.6.5) |
| `buy_goal` | `set` | Kúpiť chýbajúce karty – Cieľ: `set` = každú sadu dokončiť raz / `level` = po zvolenú úroveň odznaku (4.0.1) |
| `buy_level` | 5 | Kúpiť chýbajúce karty – Zbierať karty po túto úroveň odznaku [1–5] (3.2.7) |
| `buy_foil` | vypnuté | Kúpiť chýbajúce karty – Aj lesklé odznaky (drahé) (3.2.7) |
| `buy_min_have` | 1 | Kúpiť chýbajúce karty – Len sady s aspoň toľkými rôznymi kartami (0 = aj nikdy nezačaté sady) [0–20] (3.2.7) |
| `buy_min_share` | 0 | Kúpiť chýbajúce karty – Len sady dokončené aspoň na toľkoto percent [0–100] (3.2.7) |
| `buy_min_hours` | 0 | Kúpiť chýbajúce karty – Len hry s aspoň toľkými hodinami [0–100000] (3.2.7) |
| `buy_max_sets` | 10 | Kúpiť chýbajúce karty – Toľkoto sád naraz (0 = všetky) [0–500] (3.2.7) |
| `buy_order` | `fewest` | Kúpiť chýbajúce karty – Ktoré sady idú prvé: `fewest` = najmenej chýbajúcich kariet / `cheap` = najlacnejšie / `played` = najprv najviac hrané / `name` = podľa názvu (3.2.7) |
| `buy_max_card` | 0 | Kúpiť chýbajúce karty – Vynechať sady s kartou drahšou než (0 = bez limitu) [0–1000] (3.2.7) |
| `buy_max_set` | 0 | Kúpiť chýbajúce karty – Vynechať sady, ktoré spolu stoja viac než (0 = bez limitu) [0–10000] (3.2.7) |
| `buy_budget` | 0 | Kúpiť chýbajúce karty – Neprekročiť naraz túto sumu (0 = bez limitu) [0–100000] (3.2.7) |
| `buy_skip_drops` | vypnuté | Kúpiť chýbajúce karty – Vynechať hry, z ktorých karty ešte padajú zadarmo (3.2.7) |
| `buy_skip_games` | – | Kúpiť chýbajúce karty – Vynechať tieto hry (AppID) (3.2.7) |
| `buy_again_days` | 1 | Kúpiť chýbajúce karty – Po otvorení sady na Steame ju toľkoto dní znova nenavrhovať [0–60] (3.2.7) |
| `buy_per_page` | 15 | Kúpiť chýbajúce karty – Rôznych kariet na jednej stránke Steamu [1–100] (3.2.7) |
| `buy_open` | zapnuté | Kúpiť chýbajúce karty – Pri otvorení stránky načítať, čo je príliš staré (3.2.7) |
| `buy_pause` | 3 | Kúpiť chýbajúce karty – Pauza medzi dvoma otázkami (sekundy) [1–60] (3.2.7) |
| `buy_hours` | 6 | Kúpiť chýbajúce karty – Karty a ceny sa berú ako aktuálne toľkoto hodín [1–720] (3.2.7) |
| `buy_all` | zapnuté | Kúpiť chýbajúce karty – Čítať ceny všetkých vyhovujúcich sád postupne na pozadí (3.9.8) |
| `buy_all_pause` | 8 | Kúpiť chýbajúce karty – Pauza medzi dvoma otázkami na pozadí (sekundy) [3–120] (3.9.8) |
| `buy_all_days` | 7 | Kúpiť chýbajúce karty – Ceny na pozadí načítať znova po toľkoto dňoch [1–90] (3.9.8) |
| `fc_by` | `total` | Porovnať s priateľmi – Miesta sa počítajú podľa: `total` = všetkých hodín / `recent` = posledných dvoch týždňov (3.1.2) |
| `fc_view` | `friends` | Porovnať s priateľmi – Ako prvé ukázať: `friends` = Priatelia / `together` = Jeden priateľ / `games` = Hra po hre (3.1.2) |
| `fc_open` | zapnuté | Porovnať s priateľmi – Pri otvorení stránky načítať, čo je príliš staré (3.1.2) |
| `fc_free` | zapnuté | Porovnať s priateľmi – Počítať hrané bezplatné hry (3.1.2) |
| `fc_private` | zapnuté | Porovnať s priateľmi – Uvádzať aj priateľov bez viditeľných hodín (3.1.2) |
| `fc_played` | vypnuté | Porovnať s priateľmi – Len hry, ktoré hrali obaja (3.1.2) |
| `fc_min_hours` | 0 | Porovnať s priateľmi – Hry: len od toľkých hodín (0 = všetky) [0–10000] (3.1.2) |
| `fc_skip_games` | – | Porovnať s priateľmi – Vynechať tieto hry (AppID) (3.1.2) |
| `fc_most` | 0 | Porovnať s priateľmi – Najviac toľkoto priateľov naraz (0 = všetci) [0–2000] (3.1.2) |
| `fc_pause` | 1 | Porovnať s priateľmi – Pauza medzi dvoma otázkami (sekundy) [0–60] (3.1.2) |
| `fc_hours` | 24 | Porovnať s priateľmi – Hodiny priateľov sa berú ako aktuálne toľkoto hodín [1–720] (3.1.2) |
| `fc_hidden` | [] | Porovnať s priateľmi – Nikdy sa nepýtať na túto osobu (3.1.2) |
| `ng_kind` | `any` | Herný večer – Čo vie: `any` = Všetky hry pre viacerých hráčov / `online` = Online / `coop` = Spolu (kooperácia) / `versus` = Proti sebe / `couch` = Na jednom gauči / `lan` = V miestnej sieti (3.6.7) |
| `ng_show` | `any` | Herný večer – Kto ju má: `any` = Všetko, čo sa dá hrať / `all` = Majú ju všetci / `share` = Stačí jeden kus / `buy` = Niekomu chýba (3.6.7) |
| `ng_sort` | `played` | Herný večer – Poradie: `played` = Najviac spoločných hodín / `fresh` = Najprv sotva hrané / `liked` = Najprv najlepšie recenzie / `name` = Podľa názvu / `price` = Najprv najlacnejšie (3.6.7) |
| `ng_played` | `any` | Herný večer – Doteraz hrané: `any` = Nové aj známe / `new` = Nová pre všetkých / `known` = Poznajú ju všetci (3.6.7) |
| `ng_missing` | 1 | Herný večer – Navrhnúť kúpu, keď hra chýba najviac toľkýmto ľuďom (0 = nikdy) [0–10] (3.6.7) |
| `ng_price` | 0 | Herný večer – Navrhovať kúpu do tejto ceny na osobu (0 = akákoľvek cena) [0–500] (3.6.7) |
| `ng_reviews` | 0 | Herný večer – Recenzie: aspoň toľkoto percent kladných (0 = akékoľvek) [0–100] (3.6.7) |
| `ng_share` | zapnuté | Herný večer – Počítať hry s Remote Play Together, kde stačí jeden kus (3.6.7) |
| `ng_free` | zapnuté | Herný večer – Ukázať bezplatné hry, ktoré si niekto ešte musí pridať (3.6.7) |
| `ng_most` | 2000 | Herný večer – Opýtať sa obchodu najviac na toľkoto hier [100–20000] (3.6.7) |
| `ng_open` | zapnuté | Herný večer – Načítať, čo chýba, hneď ako sa skupina zmení (3.6.7) |
| `ng_names` | zapnuté | Herný večer – V skopírovanom texte uviesť, komu hra chýba (3.6.7) |
| `ng_skip` | – | Herný večer – Vynechať tieto hry (AppID) (3.6.7) |
| `ng_hours` | 24 | Herný večer – Odpoveď obchodu platí toľkoto hodín [1–168] (3.6.7) |
| `fa_by` | `unlocked` | Porovnať achievementy – Miesta sa počítajú podľa: `unlocked` = odomknuté achievementy / `perfect` = hry na 100 % / `average` = priemerné dokončenie (3.2.6) |
| `fa_view` | `friends` | Porovnať achievementy – Ako prvé ukázať: `friends` = Priatelia / `together` = Jeden priateľ / `games` = Hra po hre (3.2.6) |
| `fa_show` | `all` | Porovnať achievementy – Ukázať od jedného priateľa: `all` = všetky hry / `theirs` = priateľ má viac / `mine` = máte viac (3.2.6) |
| `fa_open` | zapnuté | Porovnať achievementy – Pri otvorení stránky načítať, čo je príliš staré (3.2.6) |
| `fa_secret` | vypnuté | Porovnať achievementy – Zobraziť text skrytých achievementov (3.2.6) |
| `fa_started` | vypnuté | Porovnať achievementy – Len hry, ktoré začali obaja (3.2.6) |
| `fa_min_total` | 0 | Porovnať achievementy – Hry: len od toľkých achievementov (0 = všetky) [0–5000] (3.2.6) |
| `fa_unplayed` | vypnuté | Porovnať achievementy – Pýtať sa aj na hry bez herného času (viac otázok na Steam) (3.2.6) |
| `fa_most` | 0 | Porovnať achievementy – Najviac toľkoto priateľov naraz (0 = všetci) [0–2000] (3.2.6) |
| `fa_pause` | 1 | Porovnať achievementy – Pauza medzi dvoma otázkami (sekundy) [0–60] (3.2.6) |
| `fa_single` | 50 | Porovnať achievementy – Ak Steam odpovedá len hru po hre: pýtať sa najviac na toľkoto hier na priateľa (0 = žiadne) [0–500] (3.2.6) |
| `fa_hours` | 72 | Porovnať achievementy – Achievementy priateľov sa berú ako aktuálne toľkoto hodín [1–720] (3.2.6) |
| `boom_timer_seconds` | 120 | Režim sebazničenia – Bezpečnostný odpočet (sekundy, aspoň 120) (2.6.6) |
| `boom_what` | `idle` | Režim sebazničenia – Druh sebazničenia. „Naozaj“ znamená: Steam spustí hru, akoby ste klikli na Hrať. Programy, nástroje a hry, ktoré ešte potrebujú aktualizáciu, zostávajú mimo, rovnako ako všetko, čo zadržia ochrany. Hry, ktoré bežia cez iný launcher, možno budete musieť zatvoriť sami. `idle` = Idluje celá knižnica / `real` = Všetky nainštalované hry naozaj / `both` = Oboje: nainštalované naozaj, ostatné idlujú (3.0.2) |
| `boom_phone` | vypnuté | Režim sebazničenia – Telefóny smú spustiť tento režim. Vypnuté (odporúčané): nespustí ho žiadny telefón, ani správcovský. Zastaviť sa dá vždy. Tento prepínač sa dá zmeniť len tu na PC. (3.0.2) |
| `boom_real_pause` | 5.0 | Režim sebazničenia – Skutočné hry: pauza medzi dvoma (sekundy) (3.0.2) |
| `boom_real_max` | 0 | Režim sebazničenia – Skutočné hry: najviac (0 = všetky) (3.0.2) |
| `boom_real_grace` | 10 | Režim sebazničenia – Skutočné hry: čas na vlastné zatvorenie (sekundy) (3.0.2) |
| `boom_kinds` | game, free, app, tool, extra, family | Režim sebazničenia – Čo sa spustí (2.6.6) |
| `boom_excluded` | vypnuté | Režim sebazničenia – Spustiť aj vylúčené hry (2.6.6) |
| `boom_wave` | 10 | Režim sebazničenia – Hier v jednej vlne (2.6.6) |
| `boom_wave_pause` | 1.0 | Režim sebazničenia – Pauza medzi dvoma vlnami (sekundy) (2.6.6) |
| `boom_minutes` | 0 | Režim sebazničenia – Ukončiť po (minútach, 0 = kým to nezastavím) (2.6.6) |
| `boom_min_free_mb` | 0 | Režim sebazničenia – Núdzová brzda: ukončiť pod (MB voľnej pamäte, 0 = vypnuté) (2.6.6) |
| `boom_low_priority` | zapnuté | Režim sebazničenia – Procesor nechať najprv Windowsu a záznamu (2.6.6) |
| `boom_resume` | zapnuté | Režim sebazničenia – Potom pokračovať v tom, čo bežalo predtým (2.6.6) |
| `boom_backup` | zapnuté | Režim sebazničenia – Pred štartom zálohovať nastavenia a databázy (2.6.6) |
| `boom_beat_seconds` | 1.0 | Režim sebazničenia – Záznam o páde: zapisovať stav každých (sekúnd) (2.6.6) |
| `boom_keep_logs` | 10 | Režim sebazničenia – Koľko záznamov o páde ponechať (2.6.6) |
| `mw_on` | zapnuté | Cenový alarm – Kontrolovať ceny sledovaných predmetov (odporúčané) (2.6.1) |
| `mw_minutes` | 30 | Cenový alarm – Kontrolovať každých … minút (2.6.1) |
| `mw_desktop` | zapnuté | Cenový alarm – Správa na tomto PC (2.6.1) |
| `mw_phone` | zapnuté | Cenový alarm – Správa do telefónu (2.6.1) |
| `mw_quiet` | vypnuté | Cenový alarm – Tiché hodiny: v tomto čase žiadny alarm (2.6.1) |
| `mw_quiet_from` | 22 | Cenový alarm – Ticho od (hodina) (2.6.1) |
| `mw_quiet_to` | 8 | Cenový alarm – Ticho do (hodina) (2.6.1) |
| `mw_quiet_do` | neskôr | Cenový alarm – Alarmy z tichých hodín (2.6.1) |
| `mw_new_drop` | 10 | Cenový alarm – Dať vedieť, keď klesne o … % (0 = nie) (2.6.1) |
| `mw_new_rise` | 0 | Cenový alarm – Dať vedieť, keď stúpne o … % (0 = nie) (2.6.1) |
| `mw_new_days` | 7 | Cenový alarm – Zmena sa počíta za (2.6.1) |
| `mw_new_once` | vypnuté | Cenový alarm – Ozvať sa len raz, potom vypnúť (2.6.1) |
| `mw_source` | najnižšia | Cenový alarm – Ktorá cena sa počíta (2.6.1) |
| `mw_confirm` | 1 | Cenový alarm – Ozvať sa až po toľkýchto kontrolách za sebou (2.6.1) |
| `mw_rearm` | 3 | Cenový alarm – Znova pripravené ozvať sa, keď sa cena vráti o … % (2.6.1) |
| `mw_more` | 10 | Cenový alarm – Ozvať sa znova, ak sa cena pohne o ďalších … % (0 = nie) (2.6.1) |
| `mw_repeat_hours` | 0 | Cenový alarm – Kým to trvá, pripomínať každých … hodín (0 = nie) (2.6.1) |
| `mw_min_sold` | 0 | Cenový alarm – Ozvať sa, len ak sa za 24 hodín predalo aspoň toľkoto kusov (2.6.1) |
| `mw_pause` | 8 | Cenový alarm – Pauza medzi dvoma otázkami (sekundy) (2.6.1) |
| `mw_adapt` | zapnuté | Cenový alarm – Po „priveľa požiadaviek“ samo spomaliť (2.6.1) |
| `mw_rest_minutes` | 5 | Cenový alarm – Prestávka po „priveľa požiadaviek“ (minúty, zakaždým sa zdvojnásobí) (2.6.1) |
| `mw_log_most` | 200 | Cenový alarm – Koľko minulých alarmov uchovávať (2.6.1) |
| `cleanup_steam_leftovers` | zapnuté | zvyšky po Steame |

## Ovládanie z telefónu
| Kľúč | Predvolené | Význam |
|---|---|---|
| `remote_enabled` | vypnuté | zap./vyp |
| `remote_port` | 8765 | port |
| `remote_address` (2.2.3) | – | Adresa v QR kóde; prázdne = prvá (domáca sieť) |
| `remote_tls` | zapnuté | šifrovanie |
| `remote_cert_renew` / `remote_cert_every` / `remote_cert_unit` | `start` / 30 / `days` | obnova certifikátu |
| `remote_relay` (2.1.6) | vypnuté | Doma aj na cestách |
| `remote_relay_url` | – | Adresa schránky |
| `remote_relay_access` / `remote_relay_key` | – | Dva kľúče schránky, uložené šifrovane |
| `remote_relay_actions` | zapnuté | Ovládanie aj na cestách (vypnuté: len pozerať) |
| `remote_relay_login` | zapnuté | Prihlásenie do Steamu aj na cestách |
| `remote_relay_log` | zapnuté | Ukazovať protokol aj na cestách |
| `remote_phones` (2.5.7) | – | Spárované telefóny s kľúčmi a právami, uložené šifrovane |
| `remote_new_role` | `control` | Práva novo spárovaných telefónov (`read`, `control`) |
| `remote_relay_admin` | zapnuté | Telefóny správcu smú spravovať telefóny aj na cestách |
| `remote_control_login` | zapnuté | Telefóny s právom „Ovládanie“ sa smú prihlasovať aj do Steamu |
| `remote_control_settings` (2.9.8) | zapnuté | Telefóny s právom „Ovládanie“ smú meniť nastavenia programu. Stránky o prístupe, prihláseniach a iných službách vždy potrebujú telefón správcu. |
| `remote_sync_phones` (3.1.5) | zapnuté | Spárované telefóny, ktoré smú meniť nastavenia, zdieľajú nastavenia tohto PC |
| `remote_friends` (3.2.1) | `all` | Telefóny smú vidieť porovnanie s priateľmi: `all` = Všetky spárované telefóny / `control` = Len telefóny s právom „Ovládanie“ alebo „Správca“ / `admin` = Len telefóny správcu / `off` = Žiadny telefón, len toto PC. Mená a hodiny vašich priateľov potom idú z tohto PC do telefónu, vždy šifrovaným spojením. Telefón si z toho nič neukladá. |
| `remote_friend_achievements` (3.2.6) | `same` | Telefóny smú vidieť porovnanie achievementov: `same` = Rovnako ako pri hodinách / `all` = Všetky spárované telefóny / `control` = Len telefóny s právom „Ovládanie“ alebo „Správca“ / `admin` = Len telefóny správcu / `off` = Žiadny telefón, len toto PC. Mená vašich priateľov a ich achievementy potom idú z tohto PC do telefónu, vždy šifrovaným spojením. Steam aj tak ukazuje oboje každému a telefón si z toho nič neukladá. |
| `remote_night` (3.6.7) | `same` | Telefóny smú vidieť herný večer: `same` = Rovnako ako pri hodinách / `all` = Všetky spárované telefóny / `control` = Len telefóny s právom „Ovládanie“ alebo „Správca“ / `admin` = Len telefóny správcu / `off` = Žiadny telefón, len toto PC. Mená vašich priateľov a to, ktoré hry majú, potom idú z tohto PC do telefónu, vždy šifrovaným spojením. Steam aj tak ukazuje oboje každému a telefón si z toho nič neukladá. |
| `remote_paid` (3.3.0) | `admin` | Ktoré telefóny smú vidieť zaplatené ceny: `all` = Všetky spárované telefóny / `control` = Len telefóny s právom „Ovládanie“ alebo „Správca“ / `admin` = Len telefóny správcu / `off` = Žiadny telefón, len toto PC. Čo ste kúpili a koľko to stálo, potom ide z tohto PC do tých telefónov, len šifrovaným spojením. Platobné údaje sa nečítajú ani neposielajú. |
| `remote_wishes` (3.3.3) | `all` | Ktoré telefóny smú vidieť zoznam želaní: `all` = Všetky spárované telefóny / `control` = Len telefóny s právom „Ovládanie“ alebo „Správca“ / `admin` = Len telefóny správcu / `off` = Žiadny telefón, len toto PC. Zoznam, jeho ceny a vaše želania potom idú z tohto PC do tých telefónov, len šifrovaným spojením. Zmeniť želanie smie len telefón, ktorý smie ovládať. |
| `remote_saves` (3.3.4) | `all` | Ktoré telefóny smú vidieť zálohy uložených hier: `all` = Všetky spárované telefóny / `control` = Len telefóny s právom „Ovládanie“ alebo „Správca“ / `admin` = Len telefóny správcu / `off` = Žiadny telefón, len toto PC. Do tých telefónov idú len názvy hier a dátum a veľkosť záloh, nikdy súbor. Telefón, ktorý smie ovládať, môže zálohu aj spustiť. |
| `remote_level` (3.3.5) | `all` | Ktoré telefóny smú vidieť úroveň Steam: `all` = Všetky spárované telefóny / `control` = Len telefóny s právom „Ovládanie“ alebo „Správca“ / `admin` = Len telefóny správcu / `off` = Žiadny telefón, len toto PC. Do tých telefónov ide vaša úroveň, vaše XP a odznaky najlacnejšej cesty. Telefón, ktorý smie ovládať, môže dať PC aj znova opýtať Steamu. |
| `remote_steam_check` (3.3.7) | `all` | Telefóny smú vidieť kontrolu Steamu: `all` = Všetky spárované telefóny / `control` = Len telefóny s právom „Ovládanie“ alebo „Správca“ / `admin` = Len telefóny správcu / `off` = Žiadny telefón, len toto PC. Stránka ukazuje len to, ktoré odpovede sú podľa očakávania, nikdy nie to, čo v nich je. |
| `remote_shots` (3.3.8) | `all` | Ktoré telefóny smú vidieť, koľko je snímok: `all` = Všetky spárované telefóny / `control` = Len telefóny s právom „Ovládanie“ alebo „Správca“ / `admin` = Len telefóny správcu / `off` = Žiadny telefón, len toto PC. Do tých telefónov idú len názvy hier, počty, dátumy a veľkosti. Telefón, ktorý smie ovládať, môže dať skopírovať aj nové obrázky. |
| `remote_shot_pics` (3.3.8) | `off` | Ktoré telefóny smú vidieť malé obrázky snímok: `all` = Všetky spárované telefóny / `control` = Len telefóny s právom „Ovládanie“ alebo „Správca“ / `admin` = Len telefóny správcu / `off` = Žiadny telefón, len toto PC. Vypnuté, kým to nezapnete, lebo snímky môžu ukazovať chaty alebo mená. Posiela sa len malý náhľad zo Steamu, široký asi 200 pixelov, šifrovaným spojením a len keď v aplikácii otvoríte hru. Telefón si ho neukladá. |
| `remote_room` (3.4.0) | `all` | Kto vidí disky a nainštalované hry: `all` = Všetky spárované telefóny / `control` = Len telefóny s právom „Ovládanie“ alebo „Správca“ / `admin` = Len telefóny správcu / `off` = Žiadny telefón, len toto PC. Telefón dostane krátky názov každého disku, jeho voľné miesto a pri každej hre názov, veľkosť, vlastné hodiny, posledné hranie a vek zálohy uložených hier. Žiadne priečinky. Z telefónu sa nedá nič odinštalovať. |
| `remote_diary` (3.4.1) | `all` | Kto vidí herný denník: `all` = Všetky spárované telefóny / `control` = Len telefóny s právom „Ovládanie“ alebo „Správca“ / `admin` = Len telefóny správcu / `off` = Žiadny telefón, len toto PC. Telefón dostane, kedy ste ktorú hru hrali a ako dlho, a skutočné hodiny vašej knižnice. Z telefónu sa nedá nič zmeniť ani zmazať. |
| `remote_trophies` (3.4.3) | `all` | Vitrína trofejí na telefónoch: `all` = Všetky spárované telefóny / `control` = Len telefóny s právom „Ovládanie“ alebo „Správca“ / `admin` = Len telefóny správcu / `off` = Žiadny telefón, len toto PC. Telefón dostane názvy vašich najvzácnejších achievementov s ich hrami, body a súčty. Skryté hry zostávajú mimo. |
| `remote_pile` (3.4.4) | `all` | Kto vidí hromadu hanby: `all` = Všetky spárované telefóny / `control` = Len telefóny s právom „Ovládanie“ alebo „Správca“ / `admin` = Len telefóny správcu / `off` = Žiadny telefón, len toto PC. Telefón dostane názvy vašich hier s ich stavom, vaše vlastné hodiny, čas prejdenia a kedy ste naposledy naozaj hrali. Stav hry môže aj nastaviť. |
| `remote_gone` (3.4.7) | `all` | Hry, ktoré sa už nepredávajú, na telefónoch: `all` = Všetky spárované telefóny / `control` = Len telefóny s právom „Ovládanie“ alebo „Správca“ / `admin` = Len telefóny správcu / `off` = Žiadny telefón, len toto PC. Telefón dostane názvy týchto hier, odkedy sú preč a vaše hodiny v nich, na želanie aj tie z vášho zoznamu želaní. Skryté hry zostávajú mimo. |
| `remote_addons` (3.4.9) | `all` | DLC vašich hier v telefónoch: `all` = Všetky spárované telefóny / `control` = Len telefóny s právom „Ovládanie“ alebo „Správca“ / `admin` = Len telefóny správcu / `off` = Žiadny telefón, len toto PC. Telefón dostane názvy a ceny chýbajúcich DLC a počet DLC, ktoré z každej hry máte. Skryté hry zostávajú mimo. |
| `remote_launch` (3.5.0) | `control` | Možnosti spustenia na telefónoch: `all` = Všetky spárované telefóny / `control` = Len telefóny s právom „Ovládanie“ alebo „Správca“ / `admin` = Len telefóny správcu / `off` = Žiadny telefón, len toto PC. Len na čítanie: možnosti spustenia môžu spustiť akýkoľvek program, preto sa menia iba na PC. Heslá a kľúče v nich sú začiernené, skryté hry zostávajú mimo. |
| `remote_players` (3.5.2) | `all` | Počty hráčov na telefónoch: `all` = Všetky spárované telefóny / `control` = Len telefóny s právom „Ovládanie“ alebo „Správca“ / `admin` = Len telefóny správcu / `off` = Žiadny telefón, len toto PC. Telefón dostane názvy vašich hier, koľko ľudí ich hrá a vaše vlastné hodiny. Skryté hry zostávajú mimo. |
| `remote_cloud` (3.5.3) | `all` | Steam Cloud v telefónoch: `all` = Všetky spárované telefóny / `control` = Len telefóny s právom „Ovládanie“ alebo „Správca“ / `admin` = Len telefóny správcu / `off` = Žiadny telefón, len toto PC. Telefóny vidia hry s počtom a veľkosťou súborov, nikdy nie názvy súborov ani obsah. Kópie idú vždy na PC. Skryté hry zostávajú mimo. |
| `remote_jotter` (3.5.5) | `control` | Poznámky o hrách na telefónoch: `all` = Všetky spárované telefóny / `control` = Len telefóny s právom „Ovládanie“ alebo „Správca“ / `admin` = Len telefóny správcu / `off` = Žiadny telefón, len toto PC. Telefón dostane všetko, čo ste napísali, vaše hodnotenia, stavy aj hodiny, vždy zašifrované. Nič z toho si nenecháva. Telefóny, ktoré smú ovládať, môžu aj písať. Skryté hry zostávajú mimo. |
| `remote_shops` (3.5.6) | `all` | Hry z iných obchodov na telefónoch: `all` = Všetky spárované telefóny / `control` = Len telefóny s právom „Ovládanie“ alebo „Správca“ / `admin` = Len telefóny správcu / `off` = Žiadny telefón, len toto PC. Telefón dostane názvy, obchody, či je hra nainštalovaná, vaše hodiny a zhodu so Steamom. Nikdy nedostane priečinok. Skryté hry zostávajú mimo. |
| `remote_companions` (3.5.8) | `control` | Programy k hrám v telefónoch: `all` = Všetky spárované telefóny / `control` = Len telefóny s právom „Ovládanie“ alebo „Správca“ / `admin` = Len telefóny správcu / `off` = Žiadny telefón, len toto PC. Telefón vidí názvy programov, či sú otvorené a čo sa stalo naposledy, nikdy nie súbor ani priečinok. Telefóny, ktoré smú ovládať, môžu program zapnúť alebo vypnúť. Nemôžu ho pridať ani spustiť. |
| `remote_mods` (3.5.9) | `all` | Mody z Workshopu na telefónoch: `all` = Všetky spárované telefóny / `control` = Len telefóny s právom „Ovládanie“ alebo „Správca“ / `admin` = Len telefóny správcu / `off` = Žiadny telefón, len toto PC. Telefóny vidia mody s ich stavom a veľkosťou, nikdy priečinok tohto PC. Kópie vždy končia na PC. Skryté hry zostávajú skryté. |
| `remote_downloads` (3.4.6) | `all` | Kto vidí sťahovanie v Steame: `all` = Všetky spárované telefóny / `control` = Len telefóny s právom „Ovládanie“ alebo „Správca“ / `admin` = Len telefóny správcu / `off` = Žiadny telefón, len toto PC. Telefón dostane názvy a veľkosti toho, čo Steam sťahuje a stiahol, rýchlosť a to, či idlovanie uvoľňuje miesto. Žiadne priečinky. Telefón, ktorý smie ovládať, môže nechať idlovanie uvoľniť miesto alebo pokračovať. |
| `remote_read_log` | zapnuté | Telefóny s právom „Len pozerať“ smú vidieť protokol |
| `remote_phone_note` | zapnuté | Správa na tomto PC, keď sa spáruje telefón |
| `remote_away_days` | 0 | Odhlásiť telefóny, ktoré sa neozvali toľkoto dní (0 = nikdy) |
| `remote_patch_show` (2.9.4) | zapnuté | Ukazovať dátum bezpečnostnej aktualizácie pri telefónoch s Androidom |
| `remote_patch_days` | 90 | Označiť bezpečnostné aktualizácie staršie než toľkoto dní (0 = nikdy) |
| `remote_relay_pair` (2.7.2) | zapnuté | Párovať nové telefóny cez schránku |
| `remote_invite_minutes` | 10 | Párovanie odkiaľkoľvek: minút, kým QR kód vyprší |
| `remote_invite_phones` | 1 | Párovanie odkiaľkoľvek: koľko telefónov pustí dnu jeden QR kód |
| `chat_on` (2.5.8) | zapnuté | Messenger medzi týmto PC a telefónmi |
| `chat_between` | zapnuté | Telefóny si smú písať navzájom |
| `chat_read_only` | zapnuté | Písať smú aj telefóny, ktoré sa smú len pozerať |
| `chat_road` | zapnuté | Aj na cestách, cez vašu schránku Cloudflare |
| `chat_receipts` | zapnuté | Ukazovať ostatným, čo som si prečítal |
| `chat_sound` | zapnuté | Zvuk pri nových správach |
| `chat_secret` | vypnuté | Zakrývať nové správy (prísne tajné) |
| `chat_enter` | zapnuté | Enter odosiela, Shift + Enter urobí nový riadok |
| `chat_note` | `name` | Upozornenie na nové správy (`off`, `some`, `name`, `full`) |
| `chat_burn` | 0 | Nové správy sa po prečítaní zničia samy (`0`, `10`, `60`, `3600`, `86400`) |
| `chat_keep_days` | 0 | Mazať správy na tomto zariadení po (`0`, `1`, `7`, `30`, `90`, `365`) |
| `chat_days` | 14 | Nedoručené správy čakajú (`1`, `7`, `14`, `30`) |
| `chat_key_days` | 7 | Nový kľúč na listy po (`1`, `7`, `30`) |
| `chat_sync_what` (2.9.5) | `note, receipts, secret, burn, keep, keys, groups` | Rovnaké nastavenia na všetkých zariadeniach: Zdieľané z messengera (`note` = Upozornenie na nové správy, `receipts` = Ukazovať ostatným, čo som si prečítal, `secret` = Zakrývať nové správy (prísne tajné), `burn` = Nové správy sa po prečítaní zničia samy, `keep` = Mazať správy na tomto zariadení po, `keys` = Nový kľúč na listy po, `groups` = Meniť skupiny z každého zariadenia) |
| `chat_sync_more` (2.9.7) | `news_others, news_tests, net_ask, update_told, update_back` | Rovnaké nastavenia na všetkých zariadeniach: Zdieľané z ostatných nastavení (`news_others` = `update_log_others`, `news_tests` = `update_log_tests`, `net_ask` = `net_public_ip`, `update_told` = `update_tell_after`, `update_back` = `update_back_updates`) |
| `ping_keep` (2.3.3) | zapnuté | Uchovávať históriu pingu |
| `ping_keep_days` | 365 | Uchovávať pingy (dní). 0 = navždy. Uchováva sa najviac 4 000 najnovších meraní. |
| `nb_way` (2.9.6) | `calm` | Kedy má správa prísť? `calm` = Spolu, hneď ako nepribúda nič nové (odporúčané), `every` = Spolu, v pevnom intervale, `daily` = Spolu, raz denne, `each` = Hneď, každá zvlášť (veľa správ) |
| `nb_kinds` | `free, game` | Čo sa spája: `free` = Pridané nové bezplatné balíky, `game` = Hra dosiahla cieľ, `other` = Všetko ostatné (udalosti Steam, ceny, výpadok internetu …) |
| `nb_quiet_minutes` / `nb_max_minutes` | 5 / 60 | Nič nové počas (minút) / Ale nečakať dlhšie než (minút) |
| `nb_every_minutes` / `nb_hour` | 60 / 18 | Interval (minúty) / O tejto hodine (0–23) |
| `nb_names` | 5 | Uviesť toľkoto balíkov či hier (0 = len počet) |
| `nb_ver_way` (4.0.2) | `pace` | Nové verzie tohto programu: `pace` = Prvá hneď, ďalšie spolu (odporúčané), `daily` = Spolu, raz denne, `each` = Hneď, každá zvlášť (veľa správ) |
| `nb_ver_hours` / `nb_ver_hour` | 6 / 18 | Ďalšia správa najskôr po (hodinách) / O tejto hodine (0–23) |
| `push_enabled` (1.8.8) | vypnuté | Posielať správy do telefónu |
| `push_tell` | `game, finished, stopped, standby, free, notice, offline` | Čo hlásiť: `game` = Hra dosiahla cieľ, `finished` = Všetko hotové, `stopped` = Zastavené, hoci ešte niečo zostáva, `standby` = Čaká sa na nové hry, `free` = Pridané nové bezplatné balíky, `notice` = Udalosti Steam (výpredaje, nálepky, termíny), `offline` = Alarm: PC už nie je dostupný, `started` = Niečo sa spustilo |
| `push_topic` | – | Súkromný kanál (držte ho v tajnosti ako heslo) |
| `push_server` / `push_token` | `https://ntfy.sh` / – | server ntfy / Prístupový token (nepovinný) |
| `push_offline_minutes` / `push_offline_running` | 30 / zapnuté | Alarm pri výpadku po (minútach) / Alarm pri výpadku, len kým niečo beží |
| `push_names` / `push_pc_name` | zap. / vyp | Uvádzať názvy hier / Uvádzať názov tohto PC |
| `push_collect_minutes` | 5 | Zbierať hotové hry (minút, 0 = hlásiť hneď) |
| `push_priority` | 3 | Dôležitosť (1 = bez zvuku, 5 = naliehavé) |
| `push_quiet` / `push_quiet_from` / `push_quiet_to` | vypnuté / 22 / 8 | Tiché hodiny: prísť bez zvuku / Ticho od (hodina) / Ticho do (hodina) |
| `push_alarm_loud` | vypnuté | Alarm pri výpadku smie zvoniť aj vtedy |
| `push_day_max` | 100 | Najviac správ za deň |
| `push_click` | zapnuté | Ťuknutie na správu otvorí našu aplikáciu v telefóne |
| `out_discord_on` / `out_telegram_on` / `out_home_on` / `out_web_on` | vypnuté | Novinky na Discord, Telegram a ďalej – Posielať sem novinky (2.6.0) |
| `out_discord_tell` / `out_telegram_tell` / `out_home_tell` / `out_web_tell` | `game, finished, stopped, standby, free, event, check, limit, net, morning, price, giveaway, release, news, power, paid, cards, wish, saves, level, steam, shots, room, diary, trophy, pile, download, gone, addon, players, cloud, mods, shops` | Čo hlásiť: `game` = Hra dosiahla cieľ, `finished` = Všetko hotové, `stopped` = Zastavené, hoci ešte niečo zostáva, `standby` = Čaká sa na nové hry, `free` = Pridané nové bezplatné balíky, `event` = Udalosti Steam (výpredaje, nálepky, termíny), `check` = Nástražný drôt: sledovať herný čas, `limit` = Všetky miesta na Steame sú obsadené, `net` = Výpadok internetu, `morning` = Ranný prehľad, `price` = Cenový alarm, `giveaway` = Bezplatné hry v iných obchodoch, `release` = Kalendár vydaní, `news` = Novinky o vašich hrách, `power` = Spánok PC, `started` = Niečo sa spustilo, `paid` = Zaplatené ceny (3.3.0), `cards` = Strážca kariet (3.3.1), `wish` = Zoznam želaní a strážca zliav (3.3.3), `saves` = Zálohovať uložené hry automaticky (3.3.4), `level` = Úroveň Steam (3.3.5), `steam` = Kontrola Steamu (3.3.7), `shots` = Kopírovať snímky obrazovky automaticky (3.3.8), `room` = Uvoľniť miesto na plných diskoch (3.4.0), `diary` = Herný denník (3.4.1), `trophy` = Vitrína trofejí (3.4.3), `pile` = Hromada hanby (3.4.4), `download` = Sťahovanie v Steame (3.4.6), `gone` = Už sa nepredávajú (3.4.7), `addon` = DLC vašich hier (3.4.9), `players` = Počty hráčov (3.5.2), `cloud` = Uložené hry v Steam Cloude (3.5.3), `mods` = Mody z Workshopu (3.5.9), `shops` = Hry z iných obchodov (3.5.6) |
| `out_discord_names` / `out_telegram_names` / `out_home_names` / `out_web_names` | zapnuté | Uvádzať názvy hier |
| `out_discord_silent` / `out_telegram_silent` / `out_home_silent` / `out_web_silent` | vypnuté | Vždy prísť bez zvuku |
| `out_discord_url` / `out_discord_card` | – / zapnuté | Discord: URL webhooku (držte ju v tajnosti) / Ako farebná karta namiesto obyčajného textu |
| `out_telegram_token` / `out_telegram_chat` / `out_telegram_topic` | – / – / 0 | Telegram: Token vášho bota / Číslo chatu alebo @kanál / Téma skupiny (číslo, 0 = žiadna) |
| `out_home_way` | `panel` | Home Assistant: Príde ako: `panel` = Poznámka v Home Assistante, `notify` = Správa do zariadenia (notify), `event` = Udalosť pre automatizácie, `webhook` = Webhook (bez tokenu) |
| `out_home_url` / `out_home_token` / `out_home_service` / `out_home_hook` | – | Adresa Home Assistanta / Dlhodobý prístupový token / Služba, napríklad mobile_app_my_phone / ID webhooku (držte ho v tajnosti) |
| `out_web_url` / `out_web_token` | – | Vlastná adresa (webhook): Adresa (https://…) / Prístupový token (nepovinný, posiela sa ako Bearer) |
| `out_web_form` | `json` | Formát: `json` = JSON so všetkými podrobnosťami, `slack` = Slack (aj Mattermost, Rocket.Chat), `text` = Obyčajný text |
| `out_home_alive` / `out_web_alive` | 0 | Známka života každých (minút, 0 = žiadna) |
| `out_quiet` / `out_quiet_from` / `out_quiet_to` | vypnuté / 22 / 8 | Tiché hodiny: prísť bez zvuku / Ticho od (hodina) / Ticho do (hodina) |
| `out_collect_minutes` / `out_pc_name` / `out_day_max` | 5 / vypnuté / 200 | Zbierať hotové hry (minút, 0 = hlásiť hneď) / Uvádzať názov tohto PC / Najviac správ za deň |
| `phone_login` (2.0.3) | zapnuté | Prihlásenie do Steamu cez telefón: Povoliť prihlásenie cez telefón |
| `phone_login_keep` | zapnuté | Uchovať toto prihlásenie zašifrované a obnovovať ho samo |
| `phone_login_notify` | zapnuté | Dať vedieť telefónu, keď sa treba prihlásiť |
| `phone_login_screen` | zapnuté | Ukázať QR kód na obrazovke PC |
| `phone_login_warn` | zapnuté | Včas varovať, keď sa prihlásenie už nevie samo obnoviť |
| `phone_login_minutes` | 5 | Čakať na potvrdenie (minút) (1–30) |
| `phone_login_name` | – | Názov, ktorý Steam pre toto PC ukáže (prázdne = automaticky) |
| `morning_enabled` (1.9.6) | zapnuté | Ranný prehľad: Posielať prehľad |
| `morning_hour` / `morning_minute` | 8 / 0 | Hodina (0–23) / Minúta (0–59) |
| `morning_days` | [0,1,2,3,4,5,6] | V tieto dni |
| `morning_late_hours` | 6 | PC bolo vypnuté: poslať ho ešte najviac toľkoto hodín neskôr (0 = len načas) |
| `morning_parts` | `hours, games, free, ach, errors, now, total, joke` | Čo v ňom je: `hours` = Odohrané hodiny, `games` = Hry s najväčším počtom hodín, `free` = Nové bezplatné hry, `ach` = Nové achievementy, `errors` = Chyby, `now` = Čo práve beží, `total` = Celkový herný čas, `joke` = Poznámka na záver |
| `morning_top` | 3 | Najviac názvov na riadok |
| `morning_skip_empty` | vypnuté | Neposielať nič, keď sa nič nestalo |
| `morning_phone` / `morning_desktop` | zap. / vyp | Správa do telefónu / Správa na tomto PC |
| `morning_push_names` | vypnuté | Posielať cez cudzí server push (ntfy) aj názvy hier |

## Asistenti AI (MCP)
| Kľúč | Predvolené | Význam |
|---|---|---|
| `ai_enabled` | vypnuté | asistenti AI zapnutí/vypnutí |
| `ai_control` | vypnuté | dovoliť ovládanie (vypnuté = len na čítanie) |
| `ai_port` | 8766 | port (len 127.0.0.1) |
| `ai_key` | – | kľúč koncového bodu |
| `ai_blocked_tools` | `[]` | Čo smie AI používať: Čo odškrtnete, to už žiadna aplikácia AI neuvidí. Všetko zaškrtnuté = odporúčané. |
| `ai_max_page` | 200 | Najviac položiek v odpovedi (10–1000) |
| `ai_lock_tries` | 10 | Nesprávne kľúče do zamknutia (3–100) |
| `ai_lock_seconds` | 60 | Dĺžka zamknutia v sekundách (10–3600) |
| `ai_plugin_link` | vypnuté | Nechať rozšírenie/plugin pre Claude nájsť adresu a kľúč samo (súbor len pre váš používateľský účet) |

## Rozšírenie prehliadača (2.7.8)

Ukazuje na stránkach Steamu vo vašom prehliadači, ako ďaleko tu hra je: hodiny, cieľ, achievementy, či beží. Jedno kliknutie ju spustí alebo zastaví.

| Kľúč | Predvolené | Význam |
|---|---|---|
| `browser_enabled` | vypnuté | Pustiť dnu rozšírenie prehliadača |
| `browser_control` | zapnuté | Rozšírenie smie spúšťať a zastavovať hry. Vypnuté: len sa pozerá. Achievementy nemôže odomknúť nikdy a vylúčené hry zostávajú vylúčené. |
| `browser_port` | 8767 | port (len 127.0.0.1) |
| `browser_key` | – | kľúč koncového bodu |
| `browser_lock_tries` | 10 | Nesprávne kľúče do zamknutia (3–100) |
| `browser_lock_seconds` | 60 | Dĺžka zamknutia v sekundách (10–3600) |

## Príkazový riadok a režim servera (1.5.5)
| Kľúč | Predvolené | Význam |
|---|---|---|
| `cli_enabled` | zapnuté | Toto okno odpovedá príkazovému riadku (odporúčané) |
| `cli_achievements` | zapnuté | Príkazy smú spustiť odomykanie achievementov (zakaždým len s --yes) |
| `server_start` | `playtime` | Režim servera spustí `playtime` / `achievements` / `both` / `resume` / `none` |
| `server_wait_minutes` | 10 | Minút čakať pri štarte na Steam a jeho prihlásenie (0 = navždy) |
| `server_check_seconds` | 60 | Sekúnd medzi dvoma pohľadmi, či je Steam ešte tu (0 = nikdy) |
| `server_status_minutes` | 30 | Minút medzi dvoma stavovými riadkami v protokole (0 = nikdy) |
| `server_exit_when_done` | vypnuté | Ukončiť režim servera, keď nezostáva nič na prácu |
| `server_remote` | zapnuté | Režim servera obsluhuje aj ovládanie z telefónu (keď je zapnuté) |
| `server_ai` | zapnuté | Režim servera obsluhuje aj asistentov AI (keď sú zapnutí) |

## Vyrovnávacie pamäte
**Všetko v časti Nastavenia → „Vyrovnávacia pamäť a katalóg Steamu“:** možnosti pre inventár, históriu, ceny trhu, balíky hier, ProtonDB, čas prejdenia, podiely achievementov, rodinu, rebríčky, ping a obrázky boli roztrúsené po iných stránkach a oknách. Presťahovali sa sem, zoradené podľa témy; všetky vaše hodnoty zostávajú. (2.4.3)

| Kľúč | Predvolené | Význam |
|---|---|---|
| `cache_storage` | `file` | `file` = `steam_cache.db`, `memory` = len v pamäti, po každom spustení sa vytvorí nanovo (1.3.1) |
| `catalog_memory` | `auto` | koľko z katalógu Steamu leží v RAM: `full` = všetko, `part` = len aktívna časť, `auto` = podľa veľkosti RAM (2.0.2) |
| `catalog_memory_auto_gb` | `24` | `auto`: všetko v RAM od toľkýchto GB (2–1024) |
| `catalog_memory_entries` | `5000` | `part`: aplikácie, ktorých úplné údaje zostanú v RAM (500–400000) |
| `cache_refresh` | `{}` | pravidlo obnovy pre každú vyrovnávaciu pamäť: `auto`, `never` alebo každých N `minutes`/`hours`/`days`, keď je úplná; spodná hranica 60 min (katalóg, kontrola profilu, bezplatné balíky) alebo 15 min (1.3.1) |
| `catalog_prices` | `false` | uchovávať v katalógu aktuálnu a historicky najnižšiu cenu každej platenej aplikácie, najviac raz denne (1.3.1) |
| `profile_scan_scope` | `catalog` | ktoré hry pokrýva kontrola profilu Steam: `library` = len vaša knižnica, `catalog` = vaša knižnica, potom zvyšok katalógu Steamu (odporúčané); jej odpovede platia aspoň 7 dní bez ohľadu na `cache_refresh` (1.4.6) |
| `profile_page_delay` | `2.0` | sekundy medzi dvoma stránkami obchodu pri kontrole profilu Steam, 1–60 (1.4.6) |

## Časové plány idlovania
| Kľúč | Predvolené | Význam |
|---|---|---|
| `schedule_enabled` | `false` | časové plány zapnuté/vypnuté (1.3.8) |
| `schedule_rules` | `[]` | najviac 50 pravidiel: `name`, `enabled`, `action` (`allow`/`block`), `days` (0 = pondelok), `start`/`end` (`HH:MM`, koniec pred začiatkom = cez polnoc, rovnaké = celý deň), `modes` (`playtime`, `achievements`, `cards`, `free`), `date_from`/`date_until` (`YYYY-MM-DD[ HH:MM]`), `max_parallel` (0 = bez zmeny) |
| `schedule_modes` | `{}` | podľa funkcie: `outside` (`pause`, `stop`, `ignore`) a `auto_start` |
| `schedule_log` | `true` | zapísať každé prepnutie do protokolu |
| `schedule_apply_parallel` | `true` | pravidlá smú znížiť počet hier naraz |

## Protokol
| Kľúč | Predvolené | Význam |
|---|---|---|
| `debug_log_level` | `important` | `off` / `important` / `all` |
| `log_rotate_mb` | 10 | rozdeliť protokol pri tejto veľkosti, 0 = nikdy |
| `log_keep_files` | 3 | koľko starých častí sa uchová, 0 = všetky |

## Editor štatistík a achievementov (1.3.7)
| Kľúč | Predvolené | Význam |
|---|---|---|
| `stats_editor_enabled` | `true` | ponúkať editor štatistík (pravé tlačidlo → *Upraviť štatistiky*) |
| `stats_confirm` | `always` | opýtať sa pred uložením: `always` / `warnings` / `never` |
| `stats_respect_limits` | `true` | dodržať min./max. hry |
| `stats_respect_increment_only` | `true` | dodržať „smie len rásť“ (`false` = len upozorniť) |
| `stats_respect_max_change` | `true` | upozorniť na väčšie skoky, než hra dovolí na jedno uloženie |
| `stats_edit_protected` | `false` | aj tak meniť chránené štatistiky |
| `stats_show_protected` / `stats_show_avgrate` | `true` / `true` | ukazovať chránené štatistiky / priemerné hodnoty |
| `stats_warn_percent` / `stats_warn_absolute` | 1000 / 1000000 | upozorniť od zmeny o toľkoto percent / o túto hodnotu, 0 = nikdy |
| `stats_backup` / `stats_backup_keep` | `true` / 20 | zálohovať pred uložením / počet záloh na hru, 0 = všetky |
| `stats_reset_enabled` / `stats_reset_achievements_too` | `false` / `false` | ukazovať *Vynulovať všetko* / vynulovať aj achievementy |
| `stats_save_wait_seconds` | 5 | sekundy čakania, kým Steam uloží |
| `stats_float_decimals` | 2 | počet ukázaných desatinných miest |
| `achv_confirm` / `achv_fetch_percent` | `true` / `true` | opýtať sa pred odomknutím/zamknutím / načítať celosvetové percentá |
| `achv_default_filter` | `all` | filter pri otvorení: `all` / `unlocked` / `locked` / `reachable` / `closed` |
| `achv_allow_protected` | `false` | aj tak meniť chránené achievementy |
| `achv_allow_closed` | `false` | Skúšať aj achievementy chýbajúcich DLC a archivované (2.5.9) |
