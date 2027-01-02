# Přehled nastavení

Všechna nastavení jsou uložená v `config.json` v datové složce. Název v `code` je klíč v souboru.

Na široké obrazovce ukazuje stránka Nastavení své skupiny až ve třech sloupcích: Python od šířky okna asi 2100 px (dva od 1300 px). Užší okna zůstávají u jednoho sloupce.

## Obecné
| Klíč | Výchozí | Význam |
|---|---|---|
| `api_key` | prázdné | Klíč Steam Web API (volitelný, 32 znaků) |
| `steam_id` | automaticky | vaše 17místné SteamID64 |
| `language` | automaticky | jazyk programu: prázdné = jazyk systému (jinak angličtina), nebo jeden z `en` `de` `fr` `es` `it` `pt-BR` `nl` `pl` `ru` `uk` `tr` `ja` `zh-CN` `zh-TW` `ko` `ar` `hi` `id` `vi` `th` `bn` `ur` `es-419` `pt-PT` `ms` `cs` `hu` `ro` `sv` `el` `bg` `da` `fi` `nb` `hr` `sk` `lt` `sl` `lv` `et` `ga`; začne platit po restartu (1.4.0) |
| `language_autofetch` | zapnuto | Chybějící jazyky načítat automaticky. Vybraný jazyk, jazyk, který je po aktualizaci zastaralý, a jazyk telefonu, který se ptá. Bez toho jen tehdy, když to řeknete. (3.6.0) |
| `setup_show` | `first` | Zobrazit průvodce nastavením: `first` (Jen poprvé), `always` (Při každém spuštění), `never` (Nikdy). Projde krok za krokem nejdůležitější nastavení. Po startu s počítačem nebo po aktualizaci se sám nikdy neotevře. (2.9.1) |
| `steam_path` | automaticky | Složka Steamu |
| `steam_library` | `steamclient` | `steamclient` = vlastní `steamclient64.dll` Steamu (doporučeno); `game` = ladění: `steam_api64.dll` některé hry, jinak vlastní knihovna Steamu. Ze starého `auto` se stane `steamclient` |
| `check_updates` | zapnuto | `update_mode` = `off`: Nové verze dál hledat a jen mi o nich říct |
| `update_mode` | `load` | Automatické aktualizace: `off` = Vypnuto, `load` = Jen načíst a říct mi, až bude aktualizace připravená (doporučeno), `auto` = Instalovat samy, běžící hry jedou dál (1.7.7) |
| `update_check_start` / `update_check_plan` | true / `every` | Hledat aktualizace při spuštění programu / Za běhu hledat aktualizace: `every` = Opakovaně po určité době (doporučeno), `push` = Jakmile vyjde nová verze (push) (1.7.7, 1.8.5) |
| `update_check_every` / `update_check_unit` | 6 / `hours` | Dívat se každých (1–999) / Jednotka: `minutes` = minut, `hours` = hodin, `days` = dní, `weeks` = týdnů, `months` = měsíců (30 dní) (1.7.7) |
| `update_push_rest_hours` / `update_push_spread_seconds` | 24 / 30 | Push: pro jistotu se přesto dívat každých (hodin) / Push: po zprávě počkat náhodnou dobu až (sekund) (1.8.5) |
| `update_install_when` / `update_quiet_minutes` | `unused` / 5 | Vhodná chvíle: `unused` = Když jsem tento program chvíli nepoužil(a) (doporučeno), `away` = Když u PC nikdo není (žádná myš, žádná klávesnice), `no_games` = Když tu neběží žádná hra, `start` = Jen hned po spuštění programu, `now` = Hned, jakmile je načtená / Čekat tak dlouho bez používání (minut) (1.7.7) |
| `update_hours_on` / `update_hours_from` / `update_hours_to` | false / 2 / 7 | Instalovat jen v určitých hodinách / Od (hodina, 0 až 23) / Do (hodina, 0 až 23) (1.7.7) |
| `update_countdown_seconds` / `update_later_hours` / `update_tell_after` | 30 / 4 / true | Ohlásit tak dlouho předem (sekund, 0 = vůbec) / „Později“ znamená: zeptat se znovu po (hodinách) / Říct mi potom, co se nainstalovalo (1.7.7) |
| `qt_update_note` | `system` | Zobrazovat upozornění na aktualizace: `system` = Jako oznámení Windows, `window` = V okně programu, `both` = Obojí. Když si Windows oznámení nechá pro sebe (vypnuté, soustředění), objeví se v okně. (2.3.5) |
| `qt_title_update` / `qt_title_log` | true / true | Tlačítko aktualizace v záhlaví okna / Tlačítko seznamu změn v záhlaví okna (2.3.5) |
| `qt_title_click` | `now` | Kliknutí na „Aktualizovat na v…“: `now` = Aktualizuje hned, `window` = Nejdřív ukáže, co je nového (2.3.5) |
| `qt_update_card` | true | Malá karta, když je okno pryč kvůli aktualizaci. Řekne, že aktualizace běží. Neukáže se, když bylo okno skryté nebo minimalizované. (2.3.5) |
| `update_min_age_hours` / `update_min_gap_hours` | 0 / 0 | Instalovat jen verze, které jsou venku aspoň (hodin) / Nechat mezi dvěma automatickými aktualizacemi aspoň tolik času (hodin) (1.7.7) |
| `update_unfinished` | `previous` | Když se nejnovější verze ještě sestavuje: `previous` = Vzít nejnovější hotovou verzi (doporučeno), `wait` = Počkat na nejnovější verzi, `early` = Vzít ji, jakmile je tu soubor pro toto PC (1.7.1) |
| `update_pending_minutes` | 15 | Dokud se verze sestavuje, podívat se znovu každých (minut) (1.7.1) |
| `update_log_language` / `update_log_others` / `update_log_tests` | "" / false / false | Jazyk seznamu změn ("" = stejný jako program) / Seznam změn: ukazovat i aplikaci v telefonu / Seznam změn: ukazovat i řádky o nových testech (1.7.1) |
| `update_back_updates` | "stay" | Automatické aktualizace po návratu ke starší verzi: `stay` = Vypnout, ale o nových verzích mi říkat dál / `quiet` = Vypnout a nové verze nehledat / `keep` = Nechat, jak jsou (mohou program hned zase povýšit) (2.2.0) |
| `update_back_backup` / `update_back_keep` | true / 5 | Před návratem ke starší verzi zkopírovat nastavení a seznamy / Kolik těchto kopií uchovávat, 1–50 (2.2.0) |
| `setup_live_update` / `setup_live_wait_minutes` | true / 10 | Instalátor, který spustíte sami, smí program aktualizovat za běhu: hry jedou dál, program se sám restartuje. Vypnuto: instalátor se zeptá a program nejdřív zavře, jako dřív. Hry se pak zastaví. / Na instalátor čekat nejvýš tak dlouho (minut), 1–60 (1.7.3) |
| `autostart` | vypnuto | spouštět s PC (jedna položka po přihlášení na edici) |
| `autostart_resume` | zapnuto | po restartu pokračovat v režimech, které běžely |
| `autostart_minimized` | zapnuto | při startu s PC spustit minimalizovaně |
| `autostart_delay` | 60 | kolik sekund po přihlášení počkat, než se pokračuje (0–900); čeká i na Steam |
| `start_order` | `staged` | `staged` = nejdřív okno a přehled, zbytek postupně, `together` = všechno najednou (2.0.4) |
| `start_wait_seconds` | `3` | `staged`: kolik sekund počkat, když už je tu přehled (0–120) |
| `start_pause_seconds` | `2` | `staged`: sekund mezi dvěma částmi (0–60) |
| `start_limit_seconds` | `90` | `staged`: po tolika sekundách pokračovat i bez přehledu (10–600) |
| `start_pages` | `quiet` | Stránky za přehledem: `quiet` = Sestavit je po spuštění v klidné chvíli (doporučeno) · `needed` = Až je otevřu (šetří paměť) · `together` = Všechny, než se okno objeví (2.5.6) |
| `start_pages_seconds` | `1` | `quiet`: jak dlouho musí být myš v klidu před další stránkou (sekund) (0–30) (2.5.6) |
| `close_action` | zeptat se | co udělá X okna: `ask`, `tray` (běžet dál vedle hodin) nebo `quit` |
| `minimize_to_tray` | vypnuto | i tlačítko minimalizace skryje okno vedle hodin |
| `tray_always` | zapnuto | Dokud program běží, vždy ukazovat ikonu vedle hodin (1.8.7) |
| `tray_keep_shown` | zapnuto | Držet ikonu v nastavení hlavního panelu zapnutou (2.7.0) |
| `remember_window` | zapnuto | znovu otevřít na stejném monitoru, místě a ve stejné velikosti, maximalizované / na celou obrazovku jako minule |
| `stop_all_buttons` | `both` | Tlačítka v okně (1.9.7): `both` = Obě (doporučeno) / `stop` = Jen „Zastavit vše“ / `quit` = Jen „Zastavit vše a ukončit“ / `none` = Žádné (zůstanou v nabídce vedle hodin) |
| `stop_all_hold` | `manual` | Automatická spuštění potom: `manual` = Odpočívat, dokud něco nespustím (doporučeno) / `minutes` = Odpočívat pevně danou dobu / `none` = Hned povolená (rozvrh může znovu spouštět) |
| `stop_all_hold_minutes` | 60 | Minut odpočinku |
| `stop_all_parts` | `playtime, achievements, free, cards, tools, events, pictures, scans` | Co „Zastavit vše“ zastaví: `playtime` = Herní doba / `achievements` = Achievementy / `free` = Free Packages / `cards` = Sběratelské karty / `tools` = Trh, klíče a úklid licencí / `events` = Pomocník s událostmi / `pictures` = Načítání obrázků obchodu / `scans` = Hledání (katalog, seznam zdarma, ceny, seznam přání) |
| `stop_all_ask` | `never` | Před zastavením se zeptat: `never` = Nikdy, stačí jedno kliknutí (doporučeno) / `running` = Jen když něco běží / `always` = Vždy |
| `stop_quit_ask` | `never` | Před zastavením a ukončením se zeptat: `never` = Nikdy, stačí jedno kliknutí (doporučeno) / `running` = Jen když něco běží / `always` = Vždy |
| `stop_quit_wait_seconds` | 15 | Kolik sekund mají hry na řádné ukončení |
| `stop_quit_resume` | zapnuto | Příští automatické spuštění pokračuje v tom, co běželo |
| `stop_quit_server` | zapnuto | Ukončit i serverový režim běžící na pozadí |
| `ui_window` | `qt` | Python (1.5.8 až 2.2.7): které okno se otevíralo. Od 2.2.8 bez účinku, existuje jen okno Qt |
| `qt_design`, `qt_theme`, `qt_accent`, `qt_glow*` | `fluent`, `auto`, `#66c0f4`, `window` | Python (1.5.8): design, vlastní barvy a běžící světlo (místo, styl, barvy, rychlost, šířka …) |
| `rgb_sync` (2.0.9) | vypnuto | Python: Sladit osvětlení PC s aplikací. Experimentální: zatím nevyzkoušeno se skutečnými zařízeními RGB. Ať už vám to funguje, nebo ne, dejte nám prosím vědět v issue na GitHubu. |
| `rgb_source` | `auto` | Spojení: `auto` = Automaticky: OpenRGB, jinak Windows, `openrgb` = Jen OpenRGB, `windows` = Jen dynamické osvětlení Windows |
| `rgb_host` / `rgb_port` | `127.0.0.1` / 6742 | Adresa serveru OpenRGB / Port serveru OpenRGB |
| `rgb_effect` | `app` | Efekt: `app` = Jako v okně, `loop`, `comet`, `pulse`, `static` |
| `rgb_colors` | `app` | Barvy: `app` = Jako v okně, `design`, `accent`, `rainbow` |
| `rgb_spread` | `device` | Jak se světlo rozloží: `device` = Každé zařízení ukazuje celé kolo, `chain` = Jedno světlo běží všemi zařízeními, `same` = Všechna světla ve stejné barvě |
| `rgb_when` | `always` | Kdy má PC svítit: `always` = Vždy, `window` = Jen když je toto okno vpředu, `games` = Jen když běží hry |
| `rgb_brightness` | 100 | Jas (procenta), 5–100 |
| `rgb_seconds` / `rgb_fps` | 0 / 30 | Sekund na jedno kolo (0 = jako v okně) / Snímků za sekundu (doporučeno 30) |
| `rgb_reverse` / `rgb_restore` | vypnuto / zapnuto | Běžet opačným směrem / Potom vrátit původní osvětlení |
| `rgb_skip` | [] | Zařízení, která se účastní: ✗ |
| `qt_smooth_scroll`, `qt_scroll_*`, `qt_row_height`, `qt_font_scale` | true, `row`, 30, 100 | Python (1.5.8): plynulé posouvání, zastavení na celých řádcích, řádků na jeden krok kolečka, výška řádku, velikost textu |
| `qt_font` | `""` | Písma – Písmo textu (3.6.1) |
| `qt_font_title` | `""` | Písma – Písmo nadpisů (3.6.1) |
| `qt_font_list` | `""` | Písma – Písmo seznamů (3.6.1) |
| `qt_font_mono` | `""` | Písma – Písmo kódu a běžících číslic (3.6.1) |
| `font_folders` | `[]` | Písma – Vlastní složky (3.6.1) |
| `font_web` | zapnuto | Písma – Zobrazit bezplatná písma, která lze stáhnout (3.6.1) |
| `font_shuffle` | `false` | Písma – Náhodně měnit písmo (3.6.6) |
| `font_shuffle_every` | `1` | Písma – Měnit každých (3.6.6) |
| `font_shuffle_unit` | `"days"` | Písma – Jednotka (3.6.6) |
| `font_shuffle_from` | `"program"` | Písma – Z kterých písem (3.6.6) |
| `font_shuffle_parts` | `"one"` | Písma – Co se mění (3.6.6) |
| `font_shuffle_kinds` | `sans, serif, display, hand, mono, other` | Písma – Které druhy (3.6.6) |
| `font_shuffle_start` | `false` | Písma – I při každém spuštění programu (3.6.6) |
| `font_shuffle_fair` | `true` | Písma – Žádné dvakrát, dokud se nevystřídají všechna (3.6.6) |
| `font_shuffle_tell` | `true` | Písma – Krátce říct, které písmo je na řadě (3.6.6) |
| `font_favourites` | `[]` | Písma – Oblíbená (3.6.6) |
| `font_sample` | `""` | Písma – Váš zkušební text (3.6.6) |
| `font_sample_size` | `22` | Písma – Váš zkušební text (px) (3.6.6) |
| `font_sample_list` | `false` | Písma – I v seznamu (3.6.6) |
| `qt_list_zoom`, `qt_ui_zoom`, `qt_nav_open` | 115, 100, true | Python (1.7.9): zvětšení seznamů a celého okna v procentech, nabídka s názvy |
| `qt_zoom_snap` | `true` | Kroky zvětšení zapadnou na celé řádky (doporučeno) (3.0.5) |
| `qt_zoom_rows` | `1` | O kolik řádků víc nebo méně na jeden krok zvětšení (doporučeno 1), 1–5 (3.0.5) |
| `review_top` | 8 | Ohlédnutí za rokem: Her v seznamu služeb (3–12) (Python, 1.9.8) |
| `review_ach_runs` | zapnuto | Ohlédnutí za rokem: Počítat běhy, které jen odemykají achievementy (Python, 1.9.8) |
| `review_names` | zapnuto | Ohlédnutí za rokem: Ukazovat názvy her (i na uložených obrázcích) (Python, 1.9.8) |
| `review_humor` | zapnuto | Ohlédnutí za rokem: Posudek s mrknutím oka (Python, 1.9.8) |
| `review_animate` | zapnuto | Ohlédnutí za rokem: Stránky a razítko se hýbou (Python, 1.9.8) |
| `review_remind` | zapnuto | Ohlédnutí za rokem: Upozornit na něj kolem Nového roku (Python, 1.9.8) |
| `review_steam` | zapnuto | Ohlédnutí za rokem: Stránka s čísly Steam Replay. Když otevřete Ohlédnutí za rokem, požádá Steam o váš Replay. Nic z toho se neukládá. (2.6.8) |
| `review_steam_compare` | zapnuto | Ohlédnutí za rokem: Ukazovat vedle toho vlastní čísla aplikace (2.6.8) |
| `review_steam_months` | zapnuto | Ohlédnutí za rokem: Hodiny po měsících, počítané Steamem (2.6.8) |
| `review_steam_top` | 5 | Ohlédnutí za rokem: Nejhranější hry, počítané Steamem (0–10) (2.6.8) |
| `review_steam_open` | `browser` | Ohlédnutí za rokem: Otevřít vlastní stránku Steamu: `browser` = v prohlížeči, `steam` = ve Steamu (2.6.8) |
| `qt_scroll_style` / `qt_row_cache` | `direct` / zapnuto | Python: Pocit z dojezdu: `direct` = Začne hned, skončí zvolna (doporučeno), `soft` = Začne i skončí zvolna / Držet nakreslené řádky připravené (plynulejší posouvání, doporučeno) (1.7.2) |
| `row_numbers` | zapnuto | Python: Číslovat řádky seznamů her (jen vodítko při posouvání, nic neřadí) (1.7.6) |
| `test_appid` | 480 | hra pro zkušební tlačítko |
| `account_confirm` / `account_show_login` / `account_allow_unsaved` | zapnuto / vypnuto / vypnuto | Před přepnutím se zeptat / Zobrazovat přihlašovací jména / Povolit i účty bez zapamatovaného přihlášení (Steam se pak zeptá na heslo) |
| `account_after` | `none` (`same`, `last`) | Účty Steam – Po přepnutí: `none` = Nic nespouštět, `same` = Pokračovat v tom, co běželo předtím, `last` = Spustit to, co na tom účtu běželo naposledy |
| `account_parts` | `lists, free, targets, library` | Pro každý účet zvlášť: `lists` = Dokončené hry, `free` = Historie Free Packages, `targets` = Nastavení herní doby a achievementů, `library` = Vyloučení a filtry knihovny |
| `account_start_steam` / `account_silent` / `account_go_online` | zapnuto / zapnuto / zapnuto | Poté Steam znovu spustit / Spustit Steam minimalizovaný / Vypnout pro účet offline režim Steamu |
| `account_force_close` / `account_shutdown_seconds` / `account_login_seconds` / `account_backup_keep` | vypnuto / 60 / 120 / 10 | Ukončit Steam násilím, pokud se nezavře (uložené hry v cloudu mohou být neúplné) / Kolik sekund čekat, než se Steam zavře / Kolik sekund čekat na přihlášení / Kolik záloh ponechat (0 = všechny) |
| `shots_show` | `all` | Screenshoty: `all` = Všechny obrázky, `local` = Jen nenahrané, `uploaded` = Jen nahrané, `unlisted` = Jen ty, které chybí v seznamu Steamu |
| `shots_sort` | `newest` | Screenshoty – Pořadí: `newest` = Nejnovější první, `oldest` = Nejstarší první, `largest` = Největší první, `smallest` = Nejmenší první |
| `shots_double` / `workshop_double` | `open` / `web` | Dvojklik: `open` = Otevřít, `folder` = Otevřít složku, `steam` = Správce screenshotů Steamu / `web` = Stránka ve Workshopu, `steam` = Otevřít ve Steamu, `folder` = Otevřít složku |
| `shots_thumb_size` / `shots_autoscan` / `shots_all_accounts` | `160` / zapnuto / vypnuto | Šířka náhledu v pixelech / Číst při otevření stránky / Zobrazit všechny účty Steam na tomto PC |
| `shots_export_kind` / `shots_export_readable` / `shots_export_folders` | `zip` / zapnuto / zapnuto | Exportovat: `zip` = Jeden soubor ZIP, `folder` = Jedna složka / Pojmenovat soubory podle hry a data / Jedna složka na hru |
| `shots_add_date` / `shots_add_quality` / `shots_add_max_side` | `file` / `90` / `0` | Přidávání obrázků: `file` = Použít datum souboru, `now` = Použít dnešní datum / Kvalita JPG v procentech / Nejdelší strana v pixelech (0 = jak velkou Steam dovolí) |
| `shots_backup_dir` / `shots_backup_keep` | "" / `20` | Složka záloh / Kolik záloh ponechat (0 = všechny) |
| `workshop_show` / `workshop_titles` | `all` / zapnuto | Workshop: `all` = Všechny položky, `outdated` = Jen s čekající aktualizací, `problems` = Jen s problémem, `orphan` = Jen nenainstalované hry / Zeptat se Steamu na názvy a nejnovější verze |
| `event_mode` | `remind` (`off`, `auto`) | Události Steamu – Co aplikace smí: `off` = Nic, `remind` = Jen mi to připomenout (na Steamu nic nemění), `auto` = Samo projít frontu a vzít předměty zdarma |
| `event_queue_type` | `new` (`soon`, `releases`) | Události Steamu – Která fronta: `new` = Nové pro vás, `soon` = Připravujeme, `releases` = Všechny novinky |
| `event_queue` / `event_queue_always` / `event_sticker` / `event_desktop` / `event_phone` | zapnuto / vypnuto / zapnuto / zapnuto / zapnuto | Události Steamu – Procházet frontu doporučení, když za to výprodej něco dává / I bez výprodeje (nic za to není) / Vzít denní samolepku zdarma, pokud ji výprodej nabízí / Zpráva na tomto PC / Zpráva na telefonu |
| `event_check_hours` / `event_start_hour` / `event_queues_max` / `event_item_seconds` / `event_days_before` / `event_last_days` | 6 / 0 / 3 / 5 / 1 / 2 | Události Steamu – Hodin mezi dvěma kontrolami [1–48] / Ne dříve než v tuto hodinu (0–23) [0–23] / Front za den nejvýše [1–10] / Pauza na hru v sekundách [1–60] / Oznámit tolik dní předem (0 = až na začátku) [0–14] / Upozornit tolik dní před koncem (0 = nikdy) [0–14] |
| `event_notify` | `sale, open, ending, awards, nextfest` | Události Steamu – Upozornit na: `sale` = Začátek velkého výprodeje, `open` = Předměty, které dnes ještě čekají, `ending` = Konec výprodeje s nevyzvednutými předměty, `awards` = Ceny Steam Awards, `nextfest` = Next Fest s demy zdarma, `fest` = Tematické festivaly |
| `gw_on` / `gw_on_time` / `gw_upcoming` / `gw_desktop` / `gw_phone` | zapnuto / zapnuto / zapnuto / zapnuto / zapnuto | Hry zdarma v jiných obchodech – Hledat hry zdarma v jiných obchodech / Podívat se znovu krátce po začátku ohlášené hry / Ukazovat i ohlášené hry / Zpráva na tomto PC / Zpráva na telefonu |
| `gw_stores` | `epic, gog, prime` | Hry zdarma v jiných obchodech – Obchody: `epic` = Epic Games, `gog` = GOG, `prime` = Prime Gaming |
| `gw_tell` | `new` | Hry zdarma v jiných obchodech – Upozornit na: `new` = nové hry zdarma, `ending` = nabídky, které brzy končí, `next` = ohlášené hry |
| `gw_hours` / `gw_end_hours` | 6 / 6 | Hry zdarma v jiných obchodech – Kontrolovat každých (hodin) [1–168] / „Brzy končí“ od (hodin před koncem) [1–72] |
| `gw_prime_days` | 34 | Hry zdarma v jiných obchodech – Ponechat hry z Prime v seznamu (dní) [7–120]. Amazon uvádí jen den, kdy hra začíná, nikdy konec. Po tolika dnech hra ze seznamu zmizí; může být ale pořád k dispozici. |
| `gw_extras` / `gw_hide_done` | vypnuto / vypnuto | Hry zdarma v jiných obchodech – Ukazovat i doplňky zdarma (DLC) / Skrýt hry, které už mám |
| `gw_country` | – | Hry zdarma v jiných obchodech – Země obchodu. Dvě písmena, určují měnu (CZ = koruna, DE = euro). |
| `cal_on` / `cal_on_time` / `cal_desktop` / `cal_phone` | zapnuto / zapnuto / zapnuto / zapnuto | Kalendář vydání – Hlídat data vydání ze seznamu přání / Podívat se znovu krátce po plánované hodině vydání / Zpráva na tomto PC / Zpráva na telefonu |
| `cal_tell` | `soon, out, moved, dated` | Kalendář vydání – Upozornit na: `soon` = Vydání se blíží, `out` = Právě vyšla, `moved` = Termín byl posunut, `dated` = Termín byl oznámen |
| `cal_days_before` / `cal_days_first` / `cal_from_hour` | 1 / 0 / 9 | Kalendář vydání – Připomenout tolik dní předem [1–60] / Další připomínka, dní předem (0 = žádná) [0–180] / Nepřipomínat před (hodina) [0–23] |
| `cal_extras` / `cal_early` / `cal_rough` / `cal_undated` | zapnuto / zapnuto / zapnuto / zapnuto | Kalendář vydání – I DLC, soundtracky a software / I vydání v předběžném přístupu / I hry jen s měsícem, čtvrtletím nebo rokem / I hry úplně bez termínu |
| `cal_hours` / `cal_past_days` | 12 / 30 | Kalendář vydání – Kontrolovat každých (hodin) [1–168] / Nechávat vydané hry v seznamu (dní) [0–365] |
| `cal_view` | `month` | Kalendář vydání – Kalendář se otevře jako: `month` = Měsíc, `list` = Seznam |
| `cal_week` | `auto` | Kalendář vydání – Týden začíná v: `auto` = Jako v systému, `monday` = pondělí, `sunday` = neděli |
| `gn_on` | zapnuto | Novinky o vašich hrách – Sbírat novinky o mých hrách (3.2.4) |
| `gn_games` | `all` | Novinky o vašich hrách – Sledovat: `all` = všechny hry z knihovny / `played` = hry, které jsem hrál(a) / `recent` = hry z posledních dvou týdnů (3.2.4) |
| `gn_notify` | `star` | Novinky o vašich hrách – Upozorňovat na novinky o: `off` = žádné hře / `star` = hrách s hvězdičkou / `recent` = hrách z posledních dvou týdnů a s hvězdičkou / `played` = všech hrách, které jsem hrál(a) / `all` = všech hrách (3.2.4) |
| `gn_tell` | `patch, news` | Novinky o vašich hrách – Upozornit na: `patch` = Poznámky k aktualizaci / `news` = Novinky / `press` = Tisk (3.2.4) |
| `gn_hours_recent` | 6 | Novinky o vašich hrách – Hry s hvězdičkou a z posledních dvou týdnů: každých (hodin) [1–168] (3.2.4) |
| `gn_hours_played` | 24 | Novinky o vašich hrách – Ostatní hry, které jsem hrál(a): každých (hodin) [1–720] (3.2.4) |
| `gn_hours_rest` | 168 | Novinky o vašich hrách – Všechny zbylé: každých (hodin) [6–2160] (3.2.4) |
| `gn_most_hour` | 240 | Novinky o vašich hrách – Nejvíce dotazů na Steam za hodinu [10–1200] (3.2.4) |
| `gn_pause` | 2 | Novinky o vašich hrách – Pauza mezi dvěma dotazy (sekund) [1–60] (3.2.4) |
| `gn_each` | 5 | Novinky o vašich hrách – Nejnovějších příspěvků na hru [1–20] (3.2.4) |
| `gn_keep_days` | 90 | Novinky o vašich hrách – Příspěvky opouštějí seznam po (dnech) [7–730] (3.2.4) |
| `gn_bundle` | 60 | Novinky o vašich hrách – Sbírat novinky do jedné zprávy (minuty, 0 = hned) [0–1440] (3.2.4) |
| `gn_press` | vypnuto | Novinky o vašich hrách – I články z tisku (3.2.4) |
| `gn_guess` | zapnuto | Novinky o vašich hrách – Nadpisy jako „Update 1.2“ brát jako poznámky k aktualizaci i bez označení Steamu (3.2.4) |
| `gn_translate` | zapnuto | Novinky o vašich hrách – Zobrazit přeložený text, pokud existuje (3.2.4) |
| `gn_open_reads` | zapnuto | Novinky o vašich hrách – Otevření označí příspěvek jako přečtený (3.2.4) |
| `gn_unread` | vypnuto | Novinky o vašich hrách – Začínat jen s nepřečtenými příspěvky (3.2.4) |
| `gn_view` | `all` | Novinky o vašich hrách – Nejprve zobrazit: `all` = Vše / `patch` = Poznámky k aktualizaci / `news` = Novinky / `press` = Tisk (3.2.4) |
| `gn_desktop` | zapnuto | Novinky o vašich hrách – Zpráva na tomto PC (3.2.4) |
| `gn_phone` | zapnuto | Novinky o vašich hrách – Zpráva na telefonu (3.2.4) |
| `tripwire` / `tripwire_stall` / `tripwire_diff` | zapnuto / zapnuto / zapnuto | Nástražný drát – Hlídat herní dobu (doporučeno) / Říct mi, když Steam nepřidává herní dobu / Říct mi, když aplikace a Steam ukazují různé hodiny |
| `tripwire_minutes` | 120 | Nástražný drát – Minut bez nové herní doby před alarmem (30–1440, doporučeno 120) |
| `tripwire_diff_hours` | 3 | Nástražný drát – Povolený rozdíl v hodinách (0,5–100, doporučeno 3) |
| `tripwire_check_minutes` | 10 | Nástražný drát – Ptát se Steamu každých … minut (5–120, doporučeno 10) |
| `tripwire_confirm` | 3 | Nástražný drát – Kontrol v řadě před alarmem (1–20, doporučeno 3) |
| `tripwire_repeat_hours` | 24 | Nástražný drát – Připomenout stejný problém po … hodinách (0 = nikdy, doporučeno 24) |
| `tripwire_learn` / `tripwire_recovered` / `tripwire_desktop` / `tripwire_phone` | zapnuto / zapnuto / zapnuto / zapnuto | Nástražný drát – Učit se, jak pozdě Steam obvykle hlásí, a podle potřeby čekat déle (doporučeno) / Říct mi i to, když je zase všechno v pořádku / Zpráva na tomto PC / Zpráva na telefonu |
| `tripwire_restart` | zapnuto | Nástražný drát – Ukončit a restartovat hru, kterou Steam přestal počítat (2.8.6) |
| `tripwire_catch_up` | zapnuto | Nástražný drát – Dohnat čas, který na Steamu chybí (2.8.6) |
| `tripwire_tries` | 2 | Nástražný drát – Pokusů na hru, než to aplikace vzdá (2.8.6) |
| `tripwire_done_minutes` | 30 | Nástražný drát – Dokončené hry: povolená odchylka v minutách (2.8.6) |
| `tripwire_ignore` | prázdné | Nástražný drát – Tyto hry nikdy nekontrolovat (AppID oddělená čárkami) |
| `dice_state` | `any` | Co budu dnes hrát? – Které hry (2.8.0): `any` = všechny, `new` = nikdy pořádně nehrané, `started` = rozehrané, `forgotten` = zapomenuté |
| `dice_players` | `any` | Co budu dnes hrát? – Kdo hraje: `any` = nezáleží na tom, `solo` = sám, `coop` = společně (kooperace), `couch` = na jednom gauči, `multi` = více hráčů |
| `dice_installed` / `dice_genres` | `any` / `[]` | Co budu dnes hrát? – Nainstalováno: `any`, `yes`, `no` / Žánr |
| `dice_time` / `dice_time_from` / `dice_reviews` | 0 / 0 / 0 | Co budu dnes hrát? – Dohráno nejvýše za … hodin [0–500] / Dohráno nejméně za … hodin [0–500] / Alespoň … % kladných recenzí [0–100]; 0 = nezáleží na tom |
| `dice_count` | 1 | Co budu dnes hrát? – Her na hod [1–6] |
| `dice_weight` | `equal` | Co budu dnes hrát? – Padá častěji: `equal` = všechny stejně, `new` = sotva hrané, `reviews` = dobře hodnocené, `short` = rychle dohrané, `forgotten` = dlouho nehrané |
| `dice_new_hours` / `dice_rest_days` / `dice_repeat` | 1 / 180 / 20 | Co budu dnes hrát? – „Nikdy pořádně nehrané“ do … hodin [0–100] / „Zapomenuté“ po … dnech bez hraní [1–3650] / Neopakovat posledních … návrhů [0–500] |
| `dice_real` / `dice_free` / `dice_family` | zapnuto / zapnuto / zapnuto | Co budu dnes hrát? – Počítat jen skutečné hraní: odečíst čas, který idlovala tato aplikace / I hry zdarma / I hry z rodiny Steam |
| `dice_apps` / `dice_tools` / `dice_demos` / `dice_other` / `dice_unknown` / `dice_animate` | vypnuto / vypnuto / vypnuto / vypnuto / vypnuto / zapnuto | Co budu dnes hrát? – I programy / I nástroje / I dema / I soundtracky a další doplňky / I hry, u kterých chybí podrobnosti / Nechat kostku kutálet |
| `chase_pace` / `chase_pace_hours` | `nonstop` / 12 | Kalkulačka dohánění – Moje hodiny denně (3.0.8): `nonstop` = nepřetržitě, `weeks` = jako za poslední dva týdny, `own` = vlastní číslo [1–24] |
| `chase_lead` | 1 | Kalkulačka dohánění – Tolik hodin náskoku se počítá jako předběhnutí |
| `chase_still` / `chase_same` / `chase_nonstop` | zapnuto / zapnuto / zapnuto | Kalkulačka dohánění – Zobrazit tyto případy: Pokud přestane / Pokud bude pokračovat jako dosud / Pokud poběží 24/7 |
| `chase_sort` | `hours` | Kalkulačka dohánění – Pořadí: `hours` = nejvíce hodin první, `soon` = nejdříve předběhnutí první |
| `chase_refresh_hours` | 12 | Kalkulačka dohánění – Znovu načíst veřejné profily po … hodinách (0 = jen tlačítkem) |
| `chase_game` / `chase_rivals` | 0 / `{}` | Kalkulačka dohánění – Najít hru (AppID) / Hráč |
| `dice_conds` / `dice_match` | `[]` / `all` | Co budu dnes hrát? – Vlastní podmínky / Hra vyhovuje, když splňuje: `all` = všechny podmínky, `any` = alespoň jednu podmínku |
| `dice_never` / `dice_last` | `[]` / `[]` | Co budu dnes hrát? – Nikdy nenavrhovat (AppID) / Neopakovat posledních … návrhů (AppID) |
| `awake_on` | zapnuto | Spánek PC – Držet PC vzhůru, dokud něco běží (2.7.9) |
| `awake_parts` | `playtime, achievements, free, cards` | Spánek PC – Držet vzhůru pro: `playtime` = Herní doba, `achievements` = Achievementy, `free` = Free Packages, `cards` = Sbírání karet |
| `awake_display` / `awake_paused` / `awake_standby` / `awake_battery` | vypnuto / zapnuto / vypnuto / vypnuto | Spánek PC – Nechat zapnutou i obrazovku / I když něco jen čeká (vlastní hra, rozvrh, internet, Steam) / I když to jen čeká na nové hry / I na baterii |
| `awake_battery_min` | 30 | Spánek PC – Na baterii jen do (procent) [5–100] |
| `inv_on` | vypnuto | Neviditelnost pro přátele – Skrýt mě před přáteli, když se hry idlují (3.2.9) |
| `inv_status` | `invisible` | Neviditelnost pro přátele – Stav při idlování: `invisible` = Neviditelný, chat funguje dál (doporučeno) / `offline` = Offline, bez chatu (3.2.9) |
| `inv_after` | `before` | Neviditelnost pro přátele – Stav potom: `before` = Jako předtím (doporučeno) / `online` = Online / `away` = Pryč / `busy` = Nerušit / `nothing` = Zůstat skrytý (3.2.9) |
| `inv_parts` | `playtime, achievements, cards` | Neviditelnost pro přátele – Skrýt mě během: `playtime` = Herní doba / `achievements` = Achievementy / `cards` = Sbírání karet (3.2.9) |
| `inv_paused` | zapnuto | Neviditelnost pro přátele – Zůstat skrytý, i když jsou hry pozastavené (3.2.9) |
| `inv_own` | vypnuto | Neviditelnost pro přátele – Ukázat mě, když sám hraju (3.2.9) |
| `inv_delay` | 60 | Neviditelnost pro přátele – Vrátit se po poslední hře (sekundy) [0–3600] (3.2.9) |
| `inv_respect` | zapnuto | Neviditelnost pro přátele – Nechat můj stav být, pokud jsem ho mezitím změnil (3.2.9) |
| `inv_strict` | vypnuto | Neviditelnost pro přátele – Spouštět hry, až když jsem skrytý (3.2.9) |
| `inv_window` | vypnuto | Neviditelnost pro přátele – Jen v určitých hodinách (3.2.9) |
| `inv_from` | 8 | Neviditelnost pro přátele – Od (hodina) [0–23] (3.2.9) |
| `inv_to` | 18 | Neviditelnost pro přátele – Do (hodina) [0–23] (3.2.9) |
| `inv_tell` | `trouble` | Neviditelnost pro přátele – Zpráva na PC a v telefonu: `trouble` = Jen když se něco nepovede / `all` = Pokaždé / `none` = Nikdy (3.2.9) |
| `after_action` | `none` | Spánek PC – Když je všechno hotové: `none` = Zůstat zapnuté, `sleep` = Uspat se, `hibernate` = Hibernovat, `shutdown` = Vypnout se |
| `after_parts` | `playtime, achievements, free, cards` | Spánek PC – Tohle musí být hotové |
| `after_idle_minutes` / `after_countdown` / `after_snooze` | 10 / 120 / 30 | Spánek PC – Nikdo u myši a klávesnice po dobu (minut, 0 = nekontrolovat) [0–240] / Odpočet pro zrušení (sekund) [30–3600] / „Později“ počká (minut) [5–480] |
| `after_schedule` / `after_respect` / `after_repeat` | vypnuto / zapnuto / vypnuto | Spánek PC – Konec hodin v rozvrhu se počítá jako hotovo / Počkat, když PC drží vzhůru jiný program (film, stahování) / Pokaždé (jinak jen jednou, potom zůstane zase zapnuté) |
| `after_window` / `after_from` / `after_to` | vypnuto / 22 / 7 | Spánek PC – Jen v určitých hodinách / Od (hodina) / Do (hodina) |
| `after_desktop` / `after_phone` | zapnuto / zapnuto | Spánek PC – Zpráva na tomto PC / Zpráva na telefonu |
| `cost_on` | zapnuto | Náklady na elektřinu – Zobrazovat náklady na elektřinu (3.0.9) |
| `cost_watts` | 60 | Náklady na elektřinu – Spotřeba PC při idlování (wattů) [1–3000] (3.0.9) |
| `cost_price` / `cost_currency` | 0.373 / `EUR` | Náklady na elektřinu – Cena za kWh [0–10000] / Měna (3.0.9) |
| `cost_anyway` | `never` | Náklady na elektřinu – Bylo by PC zapnuté tak jako tak?: `never` = Ne, běží jen kvůli idlování, `hours` = Ano, v určitých hodinách, `always` = Ano, vždy (3.0.9) |
| `cost_from` / `cost_to` | 8 / 23 | Náklady na elektřinu – Zapnuté tak jako tak od (hodina) / Zapnuté tak jako tak do (hodina) (3.0.9) |
| `cost_days` | `0, 1, 2, 3, 4, 5, 6` | Náklady na elektřinu – V tyto dny: `0` = Po, `1` = Út, `2` = St, `3` = Čt, `4` = Pá, `5` = So, `6` = Ne (3.0.9) |
| `cost_extra_watts` | 5 | Náklady na elektřinu – Spotřeba idlování navíc, když je PC zapnuté tak jako tak (wattů) [0–1000] (3.0.9) |
| `cost_parts` | `playtime, achievements` | Náklady na elektřinu – Co se počítá: `playtime` = Herní doba, `achievements` = Achievementy (3.0.9) |
| `cost_main` | `month` | Náklady na elektřinu – Velké číslo: `today` = Dnes, `week` = Posledních 7 dní, `month` = Tento měsíc, `year` = Tento rok, `all` = Vše zaznamenané (3.0.9) |
| `cost_night` | vypnuto | Náklady na elektřinu – Druhá cena v určitých hodinách (noční proud) (3.0.9) |
| `cost_night_price` / `cost_night_from` / `cost_night_to` | 0.3 / 22 / 6 | Náklady na elektřinu – Druhá cena za kWh [0–10000] / Druhá cena od (hodina) / Druhá cena do (hodina) (3.0.9) |
| `net_watch` | zapnuto | Výpadek internetu – Všimnout si, když je internet pryč (doporučeno) (2.5.1) |
| `net_check_minutes` | 1 | Výpadek internetu – Každých … minut zjistit, zda internet jde (1–60, doporučeno 1) (2.5.1) |
| `net_compare` | zapnuto | Výpadek internetu – Potom porovnat se Steamem (doporučeno) (2.5.1) |
| `net_compare_minutes` | 120 | Výpadek internetu – Dát Steamu tolik minut na nahlášení (30–720, doporučeno 120) (2.5.1) |
| `net_catch_up` | zapnuto | Výpadek internetu – Dohnat chybějící herní dobu a achievementy (doporučeno) (2.5.1) |
| `net_min_minutes` | 2 | Výpadek internetu – Hlásit výpadky až od tolika minut (0–120, doporučeno 2) (2.5.1) |
| `net_note_back` | zapnuto | Výpadek internetu – Upozornit, když se internet vrátí (doporučeno) (2.5.1) |
| `net_note_result` | zapnuto | Výpadek internetu – Říct mi, co zjistilo porovnání (doporučeno) (2.5.1) |
| `net_board` | zapnuto | Výpadek internetu – Ukázat výsledek jednou jako tabuli v aplikaci v telefonu (doporučeno) (2.5.1) |
| `net_desktop` | zapnuto | Výpadek internetu – Zpráva na tomto PC (2.5.1) |
| `net_phone` | zapnuto | Výpadek internetu – Zpráva na telefonu (2.5.1) |
| `net_keep` | zapnuto | Výpadek internetu – Vést historii výpadků internetu. Každý výpadek se zapíše do databáze mezipaměti tohoto PC se začátkem, koncem a délkou a s tím, co zjistilo porovnání se Steamem. PC i telefon ji ukazují pod „Internet a IP adresy“. (2.8.5) |
| `net_keep_days` | 365 | Výpadek internetu – Uchovávat výpadky (dní). 0 = navždy. Uchovává se nejvýš 5 000 nejnovějších výpadků. (2.8.5) |
| `net_keep_short` | zapnuto | Výpadek internetu – Zapisovat i krátké výpadky bez zprávy (2.8.5) |
| `net_public_ip` | zapnuto | Výpadek internetu – Zjistit adresu na internetu. Zeptá se Cloudflare, ze které adresy toto PC přichází, a to jen tehdy, když se někdo dívá na přehled na PC nebo v telefonu. Nic jiného se neposílá. (2.8.5) |

## Knihovna
| Klíč | Výchozí | Význam |
|---|---|---|
| `include_games` / `include_free` / `include_apps` / `include_tools` / `include_extra` | zapnuto | co se počítá jako knihovna |
| `include_demos` | vypnuto | Dema. Vypnuto: žádné demo nedostane herní čas, ať by se spustilo jakkoli. Co je demo, říká sám Steam, ne název. (4.0.6) |
| `include_unclear` | vypnuto | Tituly, které Steam nezařadil. Steam neříká, zda jsou to dema. Dokud je to vypnuté, nedostanou herní čas. (4.0.6) |
| `extra_appids` | prázdné | AppID přidaná ručně |
| `excluded` | hry s ochranou proti podvádění | nikdy se nespustí |
| `hidden_games` | `[]` | Skryté hry (AppID) (3.2.2) |
| `hide_places` | `library, tools, files, phone` | Skrýt v: `library` = Herní doba a achievementy, `tools` = Statistiky, přehledy a nástroje, `files` = Uložené hry, screenshoty a Workshop, `phone` = Aplikace v telefonu, hlas a AI (3.2.2) |
| `hide_running` | vypnuto | Ukázat skrytou hru, dokud běží (3.2.2) |
| `hide_alone` | vypnuto | Skryté hry neidlovat ani neodemykat jejich achievementy (3.2.2) |
| `hide_sums` | zapnuto | Počítat skryté hry do součtů a postupu (3.2.2) |
| `hide_note` | zapnuto | Pod seznamem ukazovat, kolik her je skrytých (3.2.2) |
| `auto_refresh_minutes` | 3 | za běhu znovu načítat knihovnu, 0 = vypnuto |
| `watch_for_new_games` | zapnuto | pohotovost místo ukončení |
| `pic_library` / `pic_steam_lookup` / `pic_sgdb` | zapnuto / zapnuto / zapnuto | Obrázky her – Zobrazovat obrázky v seznamu knihovny / Vyhledat obrázky novějších her u Steamu / Doplnit mezery ze SteamGridDB (1.6.8) |
| `sgdb_key` | prázdné | Klíč SteamGridDB. Zdarma: přihlaste se tam přes Steam a zkopírujte klíč ze stránky API. Ukládá se zašifrovaný. |
| `pic_sgdb_style` | `any` | Styl obrázků SteamGridDB: `any` = Nejlépe hodnocené, jakýkoli styl, `alternate` = Jiná grafika, `blurred` = Rozmazané pozadí, `white_logo` = Bílé logo, `material` = Plochý a jednoduchý, `no_logo` = Bez loga |
| `pic_sgdb_humor` / `pic_sgdb_nsfw` | vypnuto / vypnuto | Povolit žertovné obrázky / Povolit obrázky označené jako pro dospělé |
| `pic_retry_days` | 14 | Znovu hledat chybějící obrázky po (dnech), 1–365 |
| `qt_pic_preload` / `qt_pic_prefetch` / `qt_pic_memory_mb` | zapnuto / zapnuto / 256 | Python: Po spuštění načíst všechny uložené obrázky do paměti (doporučeno) / Potichu stahovat ze Steamu chybějící obrázky celé knihovny (doporučeno) / Paměť pro obrázky (MB, doporučeno 256), 8–8192 (1.7.2, 1.7.4) |
| `pic_store_lists` | zapnuto | Ukazovat obrázky i v hledání v obchodě a ve Free Packages (1.7.4) |
| `spic_on` / `spic_paused` | vypnuto / vypnuto | Obrázky celého obchodu Steam / Pozastaveno vámi (1.7.4) |
| `spic_scope` | `store` | Které obrázky: `store` = Celý obchod (nejdřív knihovna a seznam přání), `library` = Jen moje knihovna, `wishlist` = Jen můj seznam přání (1.7.4) |
| `spic_size` | `normal` | Velikost obrázku: `small` = Malá, 231 × 87 (asi 12 KB každý), `normal` = Normální, 460 × 215 (asi 42 KB každý, doporučeno), `large` = Velká, 920 × 430 (asi 95 KB každý) (1.7.4) |
| `spic_games` / `spic_dlc` / `spic_demos` / `spic_software` / `spic_other` / `spic_soon` | zapnuto / zapnuto / zapnuto / zapnuto / zapnuto / zapnuto | Obrázky her / Obrázky DLC / Obrázky dem / Obrázky softwaru / Všechno ostatní (soundtracky, videa, mody, hardware) / I to, co ještě nevyšlo (1.7.4) |
| `spic_min_reviews` | 0 | Jen hry s aspoň tolika recenzemi (0 = všechny) (1.7.4) |
| `spic_folder` | "" | Kde jsou tyto obrázky uložené (1.7.4) |
| `spic_cap_gb` / `spic_min_free_gb` | 0 / 5 | Místo pro tyto obrázky nejvýše (GB, 0 = bez omezení) / Vždy nechat na disku volno (GB) (1.7.4) |
| `spic_parallel` / `spic_per_second` / `spic_mbit` | 6 / 20 / 0 | Obrázků současně (doporučeno 6) / Obrázků za sekundu nejvýše (doporučeno 20, šetří servery Steamu) / Omezení rychlosti (Mbit/s, 0 = žádné) (1.7.4) |
| `spic_when` | `always` | Kdy načítat: `always` = Vždy, na pozadí (doporučeno), `idle` = Jen když aplikace nedělá nic jiného, `window` = Jen v určitých hodinách (1.7.4) |
| `spic_from_hour` / `spic_to_hour` | 22 / 7 | Od (hodina, 0–23) / Do (hodina, 0–23) (1.7.4) |
| `spic_pause_playing` / `spic_refresh_days` | zapnuto / 90 | Pozastavit, když hraju (doporučeno) / Hledat změněné obrázky po (dnech, 0 = nikdy) (1.7.4) |
| `family_enabled` / `include_family` / `family_show_all` / `family_owner_column` / `family_playtime` | zapnuto / zapnuto / zapnuto / zapnuto / zapnuto | Rodina Steam (půjčené hry) (1.6.9) – Načíst rodinu Steam / Rodina (půjčeno) / Uvádět i půjčitelné hry, které jsem nikdy nehrál(a) / Zobrazit v knihovně sloupec „Majitel“ / Číst, kdo kterou hru kdy hrál |
| `family_idle` / `family_achievements` | vypnuto / vypnuto | Idlovat půjčené hry (herní doba) / Odemykat achievementy v půjčených hrách |
| `family_quiet_days` | 14 | Nechat hru na pokoji, pokud ji v posledních … dnech hráli ostatní (0 = vypnuto) [0–365] |
| `family_min_copies` | 1 | Jen hry, které rodina vlastní alespoň …krát [1–6] |
| `family_max_parallel` | 0 | Půjčených her najednou (0 = bez zvláštního omezení) [0–32] |
| `family_guard_own_days` | 0 | Nechat na pokoji i mé sdílené hry, pokud je v posledních … dnech hráli ostatní (0 = vypnuto) [0–365] |
| `family_skip_members` | prázdné | Nikdy neidlovat hry těchto lidí (jména nebo SteamID64, oddělené čárkami) |
| `family_refresh_hours` | 24 | Znovu se zeptat Steamu po … hodinách [1–720] |

## Herní doba
| Klíč | Výchozí | Význam |
|---|---|---|
| `skip_above_hours` | 100 | cílová herní doba, 0 = bez cíle |
| `hours_per_game` | 12 | horní mez na jeden běh, 0 = žádná |
| `max_parallel` | 30 | her najednou (1–32) |
| `slot_share` | vypnuto | Využít volná místa achievementů pro herní dobu |
| `slot_share_total` | 32 | Míst pro oba režimy dohromady (1–32) |
| `slot_share_pick` | `most_left` | Která hra uvolní místo: `most_left` = Nejdál od svého cíle / `least_left` = Nejblíž svému cíli / `newest` = Naposledy spuštěná / `longest_run` = Nejdéle běžící |
| `slot_share_same_game` | zapnuto | Pokud se čekající hra sama idluje, použije vlastní místo |
| `playlist_active` | `""` | Co běží (2.0.8): `""` = Celá knihovna / `@paid` = Jen placené hry / `@free` = Jen hry zdarma / `@free_first` = Nejdřív hry zdarma, potom placené / `@paid_first` = Nejdřív placené hry, potom zdarma / `@touch` = Zahrát každou hru pár minut (3.0.3) / `id` = Playlisty |
| `playlists` | `[]` | Playlisty: `name`, `games` (≤ 32), `goal` = `endless` (dokud to nezastavíte) / `total` (dokud každá hra nemá X h) / `each` (X h na hru, pak stop) / `app` (cíl z nastavení), `hours`, `parallel` (Her najednou (0 = automaticky)), `order` = `list` (jako v tomto seznamu) / `app` (jak je zvoleno nad knihovnou), `excluded` (Spouštět i hry ze seznamu vyloučených) |
| `playlist_paid` | `goal: app` | Jen placené hry: `goal`, `hours`, `parallel`, `unsold` (I hry, které Steam už neprodává (cena neznámá)) |
| `playlist_split` | `goal: app` | Nejdřív hry zdarma, potom placené / Nejdřív placené hry, potom zdarma / Jen hry zdarma: `goal`, `hours`, `parallel`, `fill` (Nechat dolní tabulku využít místa, která horní nechá volná), `unknown` (Hry bez ceny), `family` (Hry půjčené z rodiny) = `free` / `paid` / `skip` (3.0.3) |
| `touch_minutes` | `5` | Zahrát každou hru pár minut: Minut na hru, 1–600 (3.0.3) |
| `touch_games` | `all` | Které hry: `all` = Všechny hry dohromady / `free_first` / `paid_first` / `free` / `paid` (3.0.3) |
| `touch_extra_minutes` | `1` | Minuty navíc, 0–30. Steam počítá celé minuty a trochu se opožďuje. S malou rezervou se cíle dosáhne určitě. (3.0.3) |
| `touch_parallel` | `0` | Zahrát každou hru pár minut: Her najednou (0 = automaticky), 0–32 (3.0.3) |
| `run_save_restart` | `all` | Když uložíte nastavení a hry běží: `all` = Zastavit všechny hry a pak znovu spustit / `needed` = Znovu spustit jen hry, kterým se mění čas. Platí pro nastavení s tlačítkem Uložit. Čas, po který hry běžely, se počítá tak jako tak. (3.1.6) |
| `plan_active` | `""` | Který plán běží: `id` (3.1.7) |
| `plans` | `[]` | Plán se skládá z bloků, které běží jeden po druhém. Každý blok říká, které hry, jak dlouho a v jakém pořadí. `name`, `blocks`: `games` = `all` / `paid` / `free` / `list:id`; `goal` = `hours` / `random` / `each` / `price` / `combo` / `beat` / `touch` / `list` / `endless`; `hours`, `cap`, `low`, `high`, `share`, `minutes`, `parallel`, `order`, `wait`, `remember` (3.1.7) |
| `list_start_tab` | `all` | První seznam zobrazení: `all` = Všechny / `open` = Otevřené / `done` = Hotové / `skipped` = Přeskočené (3.0.3) |
| `list_start_when` | `switch` | Kdy se vybere: `switch` = Pokaždé, když přepnete na zobrazení / `start` = Jen při spuštění programu, pak si každé zobrazení svůj seznam pamatuje (3.0.3) |
| `list_start_playtime` | `""` | První seznam zobrazení – Herní doba: `""` = Stejně jako pro všechna zobrazení (3.0.3) |
| `list_start_achievements` | `""` | První seznam zobrazení – Achievementy: `""` = Stejně jako pro všechna zobrazení / `checked` = Zkontrolované (3.0.3) |
| `list_start_free` | `""` | První seznam zobrazení – Free Packages: `""` = Stejně jako pro všechna zobrazení (3.0.3) |
| `slot_share_resume` | `first` | Pozastavené hry pokračují: `first` = jako první, před všemi ostatními / `queue` = v normálním pořadí |
| `slot_share_batch` | 1 | Uvolnit místo, jakmile čeká tolik her |
| `slot_share_wait_minutes` | 60 | … nebo po tolika minutách čekání (0 = nikdy) |
| `slot_share_keep_minutes` | 5 | Nepozastavovat hry, které skončí do (minut) |
| `slot_share_min_run_minutes` | 0 | Nechat každou hru běžet aspoň (minut) |
| `slot_share_return_seconds` | 30 | Vrátit místo po (sekundách) |
| `slot_share_slow_minutes` | 30 | Odemykání se počítá jako pomalé od (minut na hru) |
| `slot_share_slow_max` | 0 | Pomalých odemykání současně (0 = bez dalšího omezení) |
| `playtime_order` | `least_left` | pořadí |
| `target_mode` | `hours` | `hours`, `price`, `combo`, `beat` |
| `price_source` / `price_goal` / `price_max_hours` / `price_country` / `itad_key` | `regular` / 0.00 / 0 / `DE` / prázdné | cílová cena za hodinu |
| `paid_on` | vypnuto | Zaplacené ceny – Načítat historii nákupů automaticky (3.3.0) |
| `paid_days` | 1 | Zaplacené ceny – Načíst znovu po dnech [1–30] (3.3.0) |
| `paid_else` | `regular` | Zaplacené ceny – Hry bez známého nákupu: `regular` = Použít běžnou cenu na Steamu / `current` = Použít dnešní cenu na Steamu / `none` = Vynechat je (3.3.0) |
| `paid_split` | `price` | Zaplacené ceny – Více her v jednom nákupu: `price` = Rozdělit podle běžných cen / `even` = Rozdělit rovnoměrně (3.3.0) |
| `paid_dlc` | vypnuto | Zaplacené ceny – Přičíst DLC a soundtracky k ceně jejich hry (3.3.0) |
| `paid_gifts` | zapnuto | Zaplacené ceny – Počítat dárky pro ostatní jako útratu (3.3.0) |
| `paid_ingame` | zapnuto | Zaplacené ceny – Počítat nákupy uvnitř her jako útratu (3.3.0) |
| `paid_guard` | zapnuto | Zaplacené ceny – Ochrana pro vrácení peněz počítá od skutečného dne nákupu (3.3.0) |
| `paid_tell` | `deadline, cheaper` | Zaplacené ceny – Upozornit na: `deadline` = Lhůta pro vrácení brzy končí / `cheaper` = Hra, kterou ještě můžu vrátit, zlevnila (3.3.0) |
| `paid_tell_days` | 2 | Zaplacené ceny – Upozornit tolik dní před koncem lhůty [1–13] (3.3.0) |
| `paid_cheaper` | 20 | Zaplacené ceny – Upozornit, když je to o tolik procent levnější [1–90] (3.3.0) |
| `paid_desktop` | zapnuto | Zaplacené ceny – Zpráva na tomto PC (3.3.0) |
| `paid_phone` | zapnuto | Zaplacené ceny – Zpráva na telefonu (3.3.0) |
| `beat_kind` / `beat_next_best` / `beat_factor` / `beat_extra_hours` / `beat_min_hours` / `beat_max_hours` / `beat_min_reports` / `beat_missing` | `main` / `true` / 100 / 0 / 0 / 0 / 1 / `skip` | doba dohrání jako cíl (1.6.4) |
| `igdb_client_id` / `igdb_client_secret` / `beat_column` / `beat_cache_days` | – / – / `true` / 30 | přístup k IGDB, sloupec v knihovně, za kolik dní se IGDB ptát znovu (1.6.4) |
| `refund_guard` / `refund_guard_days` / `refund_guard_hours` | zapnuto / 14 / 2.0 | ochrana vrácení peněz |
| `licence_check` / `licence_retry_days` | zapnuto / 7 | Vynechat hry bez licence / Zeptat se Steamu znovu po (dnech) [1–365] (1.7.5) |
| `dlc_check` | zapnuto | Vynechat achievementy DLC, která nejsou na účtu (2.4.5) |
| `dlc_archived` | zapnuto | Vynechat i archivované achievementy (2.4.5) |
| `dlc_button` | zapnuto | Zobrazit nad seznamem „Chybějící DLC“ (2.4.5) |
| `dlc_prices` | zapnuto | Zjišťovat, kolik chybějící DLC stojí (2.4.5) |
| `dlc_retry_days` | 7 | Takové hry znovu zkontrolovat po (dnech) (2.4.5) |
| `dlc_click_minutes` | 10 | Zkontrolovat znovu po otevření DLC ve Steamu (minuty) (2.4.5) |
| `dlc_price_hours` | 24 | Ponechat ceny chybějících DLC (hodiny) (2.4.5) |
| `achs_on` | zapnuto | Stránka „Sady“ v okně achievementů (2.5.9) |
| `achs_run` | zapnuto | Automatický běh se drží cílů (2.5.9) |
| `achs_goal` | 100 | Cíl pro sadu (%) (2.5.9) |
| `achs_goal_dlc` | 100 | Cíl pro sadu DLC (%) (2.5.9) |
| `achs_pick` | běžné | Které přijdou pod 100 % na řadu první: `common` = Nejběžnější první (doporučeno), `rare` = Nejvzácnější první, `order` = V pořadí podle hry, `random` = Náhodně (2.5.9) |
| `achs_sort` | steam | Pořadí sad: `steam` = Jako na Steamu, `name` = Podle názvu, `least` = Nejmenší postup první, `most` = Největší postup první, `size` = Největší sada první (2.5.9) |
| `achs_show` | všechny | Sady zobrazené na začátku: `all` = Všechny sady, `open` = Ještě zbývá, `done` = V cíli, `closed` = Nedosažitelné (2.5.9) |
| `achs_single` | zapnuto | I pro hry s jedinou sadou (2.5.9) |
| `achs_column` | zapnuto | Sloupec „Sada“ v seznamu achievementů (2.5.9) |
| `achs_english` | vypnuto | Názvy sad anglicky (2.5.9) |
| `pause_when_playing` / `pause_ignore` | zapnuto / prázdné | pauza, když hrajete |
| `limit_watch` | zapnuto | Upozornit mě, když sám spustím hru a všechna místa Steamu jsou obsazená (1.9.9) |
| `limit_watch_action` | `room` | Co se pak stane: `tell` = Jen mi dát vědět / `room` = Upozornit mě a jedna idlovaná hra uvolní místo |
| `limit_watch_pick` | `most_left` | Která hra uvolní místo: `most_left` = Nejdál od svého cíle / `least_left` = Nejblíž svému cíli / `newest` = Naposledy spuštěná / `longest_run` = Nejdéle běžící |
| `limit_watch_total` | 32 | Za plné se počítá víc než tolik her (1–32) |
| `limit_watch_seconds` | 5 | Kontrolovat každých (sekund) |
| `limit_watch_after_seconds` | 0 | Až moje hra běží aspoň (sekund) |
| `limit_watch_repeat_minutes` | 0 | Připomínat každých (minut, 0 = jednou na hru) |
| `limit_watch_desktop` | zapnuto | Oznámení na tomto PC |
| `limit_watch_phone` | zapnuto | Zpráva v aplikaci v telefonu |
| `limit_watch_room_default` | zapnuto | Jednorázové přepnutí na `room` (2.1.7) je hotové |
| `other_device_enabled` / `other_device_action` / `other_device_modes` | zapnuto / `pause` (`notify`) / `playtime, achievements, cards` | Hraní na jiném zařízení |
| `other_device_check_seconds` / `other_device_resume_minutes` / `other_device_error_minutes` | 60 / 2 / 15 | Sekund mezi dvěma kontrolami / Minut čekání po skončení hry / Pokračovat po tolika minutách bez odpovědi (0 = čekat dál) |
| `other_device_devices` / `other_device_profile` / `other_device_nonsteam` / `other_device_skip_devices` | zapnuto / zapnuto / vypnuto / prázdné | Zeptat se mých přihlášených zařízení Steam (přihlášení ke Steamu) / Zeptat se profilu Steam (klíč Web API) / Počítat i hry mimo Steam (jen seznam zařízení) / Zařízení, která se nepočítají |
| `rank_card` | zapnuto | Zobrazovat lovce příček na stránce statistik (1.9.5) |
| `rank_cards_first` | zapnuto | Zobrazovat karty s čísly nad lovcem příček (3.0.1) |
| `rank_view` | `all` | Odpočet a cíle pro: `all` = Vše / `paid` = Jen placené hry / `known` = Počítá Steam (2.4.9) |
| `rank_table` | zapnuto | Zobrazit tabulku „všechno / jen placené hry“ (2.4.9) |
| `rank_goal_mode` | `list` | Cíle: `list` = ze seznamu / `step` = každých tolik hodin |
| `rank_goals` | `10000; 20000; 50000; 100000; 250000; 500000; 1000000` | Seznam cílů. Oddělené středníkem, 50k je v pořádku. Jméno z cíle udělá soupeře: Kamarád = 40k. Soupeři platí v obou režimech. |
| `rank_step_hours` | 2000 | Cíl každých … hodin |
| `rank_step_rows` | 5 | Kolik z nich ukazovat |
| `rank_far_goal` | 100000 | Druhý cíl vedle, v hodinách (0–100000000). Vzdálený cíl s vlastním odpočtem, vedle odpočtu dalšího kroku. 0 ho vypne; jakmile ho dosáhnete, zmizí. |
| `rank_stripes` | `rows` | Stínovat seznam příček a cílů: `rows` = každý druhý řádek / `columns` = každý druhý sloupec / `both` = řádky i sloupce / `off` = vůbec (3.0.1) |
| `rank_clock` | `seconds` | Odpočet: `seconds` = na sekundu / `minutes` = na minutu / `days` = ve dnech |
| `rank_titles` | zapnuto | Ukazovat můj titul |
| `rank_decimals` | 3 | Desetinná místa celkové herní doby (0–20). Pro velké číslo na stránce statistik a v aplikaci v telefonu; malé karty zůstávají krátké. Steam sám počítá jen minuty, program počítá všechno jemnější živě. Jeho hodiny končí u nanosekund: ps, fs a as pod nimi jsou čistě na efekt. |
| `rank_split` | zapnuto | Od 4 desetinných míst rozdělit na hodiny, minuty, sekundy, milisekundy a tak dál |
| `rank_live_rate` | 10 | Aktualizací za sekundu při rozdělení (1–30) |
| `rank_days` | `total` | Přepočítat celkovou herní dobu pod ní na dny: `total` = Dny s desetinným místem (730,4 dne) / `split` = Dny, hodiny, minuty a sekundy / `off` = Vypnuto |
| `rank_pace` | `auto` | Tempo: `auto` = automaticky / `measured` = naměřené aplikací / `two_weeks` = poslední dva týdny podle Steamu / `plan` = nejlepší případ (všechna místa nepřetržitě) |
| `rank_window_days` | 7 | Měřit za posledních … dní |
| `rank_min_hours` | 12 | Důvěřovat měření po … hodinách |
| `rank_history_days` | 0 | Uchovávat naměřenou historii … dní. 0 = navždy. Historie je jedno číslo za hodinu, později jedno za den. |
| `rank_count_free` | zapnuto | Počítat hry zdarma |
| `rank_count_apps` | zapnuto | Počítat programy |
| `rank_count_tools` | zapnuto | Počítat nástroje (4.0.6) |
| `rank_count_family` | vypnuto | Počítat hry půjčené z rodiny |
| `rank_paid_unsold` | vypnuto | Počítat hry, které se už neprodávají, jako placené (2.4.9) |
| `rank_ladder` | vypnuto | Zeptat se Steam Ladder na moje místo. Pošle na steamladder.com vaše Steam ID a váš klíč, nic jiného. Všechno nad tím funguje i bez toho. (2.1.2) |
| `ladder_key` | `""` | Klíč Steam Ladder. Najdete ho ve svém účtu na steamladder.com. Ukládá se šifrovaně. |
| `rank_ladder_area` | `country` | Ukazovat soupeře: `country` = z mojí země / `region` = z mého regionu (3.0.0) / `world` = z celého světa |
| `rank_ladder_minutes` | 10 | Načítat čísla ze Steam Ladder znovu každých … minut. 0 = jen tlačítkem. (3.0.0) |
| `rank_ladder_rows` | 5 | Kolik soupeřů ukazovat |
| `rank_ladder_patron` | vypnuto | Podporuji Steam Ladder na Patreonu. Steam Ladder pak váš profil sám aktualizuje každou hodinu. Aplikace to už nespouští, jen načítá čísla. (4.0.7) |
| `rank_ladder_refresh` | zapnuto | Nechat Steam Ladder před dotazem znovu načíst můj profil. Bez toho může vaše místo vycházet ze starých hodin. Nejvýše každé 4 hodiny. (2.9.2) |
| `rank_ladder_refresh_hours` | 4 | Nechat moje hodiny načítat znovu každých … hodin. V pevných časech, počítáno od půlnoci. 4 = v 0, 4, 8, 12, 16 a 20 hodin. Když Steam Ladder odmítne, aplikace to zkouší každou minutu znovu. (3.0.0) |
| `rank_places` | zapnuto | Ukazovat další příčky i hluboko pod první stovkou (2.9.2) |
| `rank_place_rows` | 5 | Kolik dalších příček ukazovat (2.9.2) |
| `rank_place_step` | 0 | Kroky mezi místy. 1 = každé jednotlivé místo. 0 = automaticky: kulatá čísla, která odpovídají vašemu místu. (2.9.2) |
| `rank_place_since` | `day` | Porovnat moje místo s: `day` = předchozím dnem, `week` = stavem před týdnem, `month` = stavem před měsícem, `start` = úplně prvním pohledem (2.9.2) |
| `party_on` | zapnuto | Oslavit, když celková herní doba dosáhne cíle (3.0.7) |
| `party_goals` | `20000` | Cíle k oslavě. Oddělte je znakem ; a když chcete, pojmenujte je: 20k; Půlka = 50000 (3.0.7) |
| `party_source` | `own` | Slavit: `own` = jen tyto cíle / `countdown` = cíle odpočtu / `both` = obojí (3.0.7) |
| `party_view` | `all` | Který součet platí: `all` = Vše / `paid` = Jen placené hry / `known` = Počítá Steam (3.0.7) |
| `party_late_days` | 7 | Dohnat oslavu až … dní zpětně. Pro cíle, které padly dřív, než je aplikace mohla oslavit. 0 = nikdy. (3.0.7) |
| `party_show` | `note` | Na PC: `note` = malé upozornění s tlačítkem / `open` = hned obrázek, pokud je okno vpředu / `off` = nic, jen řádek ve statistikách (3.0.7) |
| `party_animate` | zapnuto | Nechat padat trochu konfet (3.0.7) |
| `party_wait_play` | zapnuto | Počkat, když zrovna hraju (3.0.7) |
| `party_quiet` | zapnuto | Během klidových hodin počkat (3.0.7) |
| `party_quiet_from` | 22 | Klid od (hodina) (3.0.7) |
| `party_quiet_to` | 8 | Klid do (hodina) (3.0.7) |
| `party_phone` | zapnuto | Dát vědět i aplikaci v telefonu (3.0.7) |
| `party_humor` | zapnuto | Jedna suchá věta pod číslem (3.0.7) |
| `party_pic_form` | `wide` | Formát: `wide` = na šířku (1920 × 1080) / `square` = čtverec (1080 × 1080) / `story` = na výšku (1080 × 1920) (3.0.7) |
| `party_pic_look` | `auto` | Barvy: `auto` = jako okno / `dark` = tmavé / `light` = světlé (3.0.7) |
| `party_pic_name` | – | Jméno na obrázku. Nechte prázdné pro obrázek beze jména. (3.0.7) |
| `party_pic_date` | zapnuto | Datum na obrázku (3.0.7) |
| `party_pic_days` | zapnuto | Dny bez přestávky na obrázku (3.0.7) |
| `party_pic_games` | zapnuto | Počet her na obrázku (3.0.7) |

## Achievementy
| Klíč | Výchozí | Význam |
|---|---|---|
| `achievements_max_parallel` | 1 | her najednou |
| `achievements_max` | 0 | nejvýše na hru, 0 = všechny |
| `achievements_delay_seconds` / `achievements_delay_max_seconds` | 0 / 0 | pauza mezi achievementy |
| `achievements_natural` | vypnuto | nejdřív běžné |
| `ach_pace_mode` | `manual` | Pořadí a pauzy: `manual` = Ručně (vlastní pauza v sekundách) / `global` = Podle celosvětové míry odemčení / `friend` = Jako ve veřejném profilu přítele |
| `ach_pace_basis` | `game` | Čas se zadává jako `game` = hodiny na hru / `achievement` = průměrný počet minut na achievement |
| `ach_pace_hours` | 10 | Hodin na všechny achievementy hry |
| `ach_pace_minutes` | 15 | Minut na achievement (průměr) |
| `ach_pace_even_share` | 25 | Podíl času rozložený rovnoměrně (%) |
| `ach_pace_jitter` | 30 | Náhodná odchylka každé pauzy (± %) |
| `ach_pace_min_gap_seconds` | 20 | Nejkratší pauza (sekund) |
| `ach_pace_max_gap_minutes` | 180 | Nejdelší pauza (minut, 0 = bez omezení) |
| `ach_pace_first_delay_minutes` | 5 | Čekání před prvním achievementem (minut) |
| `ach_pace_friend` | – | Přítel (SteamID64, odkaz na profil nebo vlastní jméno) |
| `ach_pace_friend_speed` | 1 | Rychlost (2 = dvakrát rychleji než přítel) |
| `ach_pace_missing` | `global` | Achievementy, které přítel nemá: `global` = odemknout potom podle celosvětové míry / `blend` = odemknout mezitím, kam se hodí podle celosvětové míry / `skip` = nechat zamčené |
| `ach_pace_fallback` | `global` | Když profil u hry nic neukazuje: `global` = použít celosvětovou míru odemčení / `skip` = nechat hru být |
| `ach_pace_more` | – | Další profily (oddělené čárkou) (2.5.4) |
| `ach_pace_pick` | `first` | Při více profilech: `first` = vzít první, který se hodí / `most` = vzít ten s nejvíce achievementy (2.5.4) |
| `ach_pace_take` | `both` | Převzít z profilu: `both` = pořadí i pauzy / `order` = jen pořadí (2.5.4) |
| `ach_pace_stretch` | `speed` | Délka hry: `speed` = jako v profilu, upravená rychlostí / `total` = natáhnout nebo zkrátit na čas nastavený níže (2.5.4) |
| `ach_pace_min_cover` | 20 | Achievementů s časem odemčení, které profil musí mít (%, 0 = cokoli) (2.5.4) |
| `ach_pace_max_bulk` | 50 | Vynechat profil, když jich v jeden okamžik přišlo víc než (%, 100 = nikdy) (2.5.4) |
| `ach_pace_keep_days` | 30 | Uchovávat šablony (dní, 0 = ptát se Steamu pokaždé) (2.5.4) |
| `ach_pace_night` | vypnuto | V noci nic neodemykat (2.5.4) |
| `ach_pace_night_from` | 23 | Klid od (hodina) (2.5.4) |
| `ach_pace_night_to` | 7 | Klid do (hodina) (2.5.4) |
| `ach_pace_night_spread` | 45 | Po noci pokračovat náhodně do … minut (2.5.4) |
| `ach_pace_games` | – | Vlastní profil pro tuto hru (2.5.4) |
| `ach_fast_*` | `effort`, 0, 0, 0 … | Nejrychlejších 100 %: pořadí (`effort`, `rarest`, `open`, `progress`, `hours`), nejvýše otevřených achievementů, nejnižší podíl, nejnižší postup, které hry se vynechají, váha vzácných |
| `ach_rates_days`, `ach_scan_parallel`, `ach_scan_delay_ms` | 30, 4, 200 | Jak dlouho zůstávají celosvětové podíly aktuální, kolik her se čte najednou, pauza mezi dvěma dotazy |
| `ach_guide_*` | `steam` | Hledání návodů: stránka (`steam`, `google`, `duckduckgo`, `bing`, `youtube`, `custom`), vlastní adresa, slova navíc, přesná fráze, pořadí na Steamu |
| `ach_chart_*` | 90, `day`, `auto` | Graf: období ve dnech (0 = všechno), sloupec za `day`/`week`/`month`/`year`, zdroj, logaritmická stupnice, průběžný součet |
| `ach_count_library` | zapnuto | počítat každý achievement v knihovně |
| `ach_count_steam` | zapnuto | počítat jako profil na Steamu (1.0.9) |
| `ach_table_on` | zapnuto | Zobrazit na kartě Achievementy tabulku „knihovna, balíčky zdarma, celý Steam“ (2.2.1) |
| `ach_table_games` | zapnuto | Sloupec s počtem her (2.2.1) |
| `ach_table_have` | zapnuto | Sloupec s tím, co už máte (2.2.1) |
| `ach_table_gone` | vypnuto | Počítat i hry, které se už neprodávají (2.2.1) |
| `ach_table_only_games` | vypnuto | „Každá hra na Steamu“: jen skutečné hry, žádná dema ani software (2.2.1) |
| `perfect_on` | `true` | Hlídat hry, které jsou na 100 % (3.2.0) |
| `perfect_hours` | `12` | Dívat se každých (hodin) (1–168) (3.2.0) |
| `perfect_tell` | `["new", "gone"]` | Upozornit na: `new` Přibyly nové achievementy / `gone` Achievementy byly vynulovány / `back` Hra je zase na 100 % (3.2.0) |
| `perfect_min` | `1` | Hlásit od tolika nových achievementů (1–100) (3.2.0) |
| `perfect_again` | `"run"` | Kdy má režim achievementů odemknout ty nové: `run` Při příštím běhu / `wait` Až po několika dnech / `hand` Jen když řeknu (3.2.0) |
| `perfect_wait_days` | `7` | Počkat tolik dní (1–90) (3.2.0) |
| `perfect_family` | `false` | I hry půjčené z rodiny Steam (3.2.0) |
| `perfect_keep_days` | `365` | Nechat hry, které jsou zase na 100 %, v seznamu (dní) (0–3650) (3.2.0) |
| `perfect_desktop` | `true` | Zpráva na tomto PC (3.2.0) |
| `perfect_phone` | `true` | Zpráva na telefonu (3.2.0) |
| `catalog_cache` | vypnuto | ukládat do mezipaměti odpovědi pro každou aplikaci na Steamu, nejen pro vaši knihovnu (1.1.9) |
| `cache_dir` | prázdné | vlastní složka pro všechny mezipaměti; prázdné = `<data folder>\cache` (1.1.9) |
| `log_dir` | prázdné | vlastní složka pro soubory protokolu; prázdné = datová složka (1.8.3) |
| `move_compare` | `content` | jak se porovnává přesunutá kopie: `content` nebo `size` (1.8.3) |
| `move_originals` | `delete` | originály po přesunu: `delete` nebo `keep` (1.8.3) |
| `connect_settings` | `old` | čí nastavení platí, když se připojí stará složka: `old` (ze složky) nebo `new` (z tohoto PC) (2.1.5) |
| `achievements_order` | `progress` | pořadí |

## Free Packages
| Klíč | Výchozí | Význam |
|---|---|---|
| `free_include_games` / `_demos` / `_dlc` / `_software` / `_soundtracks` / `_mods` | zap./vyp./zap./zap./vyp./vyp. | typy |
| `free_only_achievements` / `free_only_trading_cards` | zapnuto / vypnuto | funkce |
| `free_skip_owned` / `free_owned_from_steam` / `free_precheck` / `free_skip_ignored` | zapnuto | kontroly před přidáním |
| `free_only_wishlist` / `free_only_promos` | vypnuto | zúžit výběr |
| `free_reload_search` / `free_reload_details` / `free_reload_auto_skips` / `free_reload_manual_skips` | zapnuto / zapnuto / zapnuto / vypnuto | Dialog 🔄 Načíst znovu: co se smaže (poslední volba se pamatuje) |
| `free_window_limit` / `free_window_minutes` / `free_cooldown_minutes` | 30 / 90 / 91 | aktivační limit Steamu |
| `free_random_checks` | 2 | náhodné balíčky, které rozhodnou po odmítnutí, 0 = dokud jeden neprojde |
| `free_request_delay` | 1.5 | sekund mezi dotazy |
| `free_include_playtests` / `free_playtest_request` | vypnuto / vypnuto | playtesty jako typ; požádat o přístup k uzavřeným |
| `free_min_rating` / `free_min_reviews` / `free_keep_unrated` / `free_rating_from_base` | 0 / 0 / vypnuto / zapnuto | nejnižší hodnocení v %, nejnižší počet recenzí, ponechat tituly bez recenzí, použít hodnocení základní hry |
| `free_tags_include` / `free_tags_exclude` / `free_tags_mode` | – / – / libovolný | chtěná ID značek Steamu / nechtěné; `any` nebo `all` z nich |
| `free_languages` / `free_languages_mode` / `free_language_audio` / `free_keep_unknown` | – / libovolný / vypnuto / zapnuto | čísla jazyků Steamu; `any` nebo `all`, jen s plným dabingem, ponechat tituly bez údajů |
| `free_pause_when_playing` / `free_pause_resume_minutes` | zapnuto / 0 | pozastavit přidávání, když hrajete; minuty navíc po zavření hry |
| `free_watch_hours` / `free_watch_claim` | 0 / zapnuto | hlídač |
| `free_live` / `free_live_minutes` | zapnuto / 5 | číst seznam změn Steamu; minut mezi dvěma pohledy (1–1440) |
| `free_live_first` / `free_live_tell` | všechny / všechny | co jde dopředu / co se hlásí: `all`, `timed` (jen s koncovým datem), `off` |
| `free_live_claim` | vypnuto | nálezy přidat hned, i když Free Packages neběží |
| `free_live_unreleased` / `free_live_recheck_hours` / `free_live_keep_days` | zapnuto / 6 / 30 | pamatovat si balíčky, které ještě nevyšly; podívat se na ně znovu každých … hodin; zapomenout nález po … dnech |
| `free_live_catalog` | zapnuto | zapisovat změněné hry do katalogu Steamu (vyžaduje `catalog_cache`) |
| `free_dlc` | zapnuto | Hledat DLC zdarma ke každé hře (2.4.6) |
| `free_dlc_own` | zapnuto | I hry, které už máte (2.4.6) |
| `free_dlc_first` | nové | Na začátek fronty: `new` = DLC právě přidaných her, `all` = Všechna DLC zdarma, `off` = Nic, zachovat pořadí seznamu (2.4.6) |
| `free_dlc_claim` | nové | Přidávat i bez „Spustit“: `new` = Hned po přidání jejich hry, `all` = Všechna, `off` = Nikdy, jen když běží Free Packages (2.4.6) |
| `free_dlc_always` | zapnuto | I když jsou DLC nahoře vypnutá (2.4.6) |
| `free_dlc_steam` | vypnuto | Otevírat ve Steamu DLC, která umí přidat jen samotný Steam (2.4.6) |
| `free_dlc_tell` | zapnuto | Upozornit, když se nějaká najdou (2.4.6) |
| `free_dlc_days` | 14 | Podívat se na hru znovu po (dnech) (2.4.6) |
| `free_dlc_pause_ms` | 1000 | Pauza mezi dvěma dotazy (ms) (2.4.6) |
| `pipeline_loop` | zapnuto | nekonečná smyčka: další balíčky po přestávce (ostatní kroky řetězce byly odstraněny v 1.0.5) |

## Nástroje
| Klíč | Výchozí | Význam |
|---|---|---|
| `cards_parallel` / `cards_check_minutes` | 4 / 20 | sběratelské karty |
| `cards_order` | fewest_drops | Pořadí: `fewest_drops` nejméně karet první, `most_drops` nejvíc karet první, `least_played` nejméně hrané první, `most_played` nejvíce hrané první, `name` podle názvu, `appid` podle AppID, `random` náhodně (1.6.1) |
| `cards_warmup_hours` / `cards_warmup_parallel` | 0 / 20 | Zahřátí: nejdřív pustit společně hry pod tolika hodinami (0 = vypnuto) / Her najednou během zahřátí (1.6.1) |
| `cards_mode` | `sweep` | Sběratelské karty – Jak: `sweep` = V jednom tahu (doporučeno) / `all` = Všechny najednou / `own` = Moje vlastní čísla (3.0.4) |
| `cards_sweep_hours` | 3.0 | Sběratelské karty – Hodiny, které hra nejprve potřebuje (3.0.4) |
| `cards_quick_minutes` | 5 | Sběratelské karty – Hledat nové karty každých (minut) (3.0.4) |
| `cards_skip_hours` | 6.0 | Sběratelské karty – Hodin bez karty, než dostanou přednost ostatní (3.0.4) |
| `cards_hold_others` | zapnuto | Sběratelské karty – Herní dobu a Achievementy mezitím pozastavit (3.0.4) |
| `cards_tell` | `card` | Sběratelské karty – Zpráva na telefon: `card` = za každou kartu / `game` = za každou dokončenou hru / `end` = až když je vše hotovo / `off` = nikdy (3.0.4) |
| `cw_on` | vypnuto | Hlídač karet – Samo hledat zbývající sběratelské karty (3.3.1) |
| `cw_hours` | 12 | Hlídač karet – Kontrolovat každých (hodin) [1–168] (3.3.1) |
| `cw_do` | `start` | Hlídač karet – Když zbývají karty: `start` = Získat je / `tell` = Jen mi dát vědět (3.3.1) |
| `cw_which` | `all` | Hlídač karet – Které karty se počítají: `all` = Všechny zbývající karty / `new` = Jen karty, které přibyly od poslední kontroly (3.3.1) |
| `cw_only` | vypnuto | Hlídač karet – Sbírat jen z her s novými kartami (3.3.1) |
| `cw_min` | 1 | Hlídač karet – Spouštět až od tolika zbývajících karet [1–100] (3.3.1) |
| `cw_busy` | `now` | Hlídač karet – Když běží herní doba nebo achievementy: `now` = Karty přesto spustit / `wait` = Počkat, až skončí (3.3.1) |
| `cw_refund` | zapnuto | Hlídač karet – Nechat na pokoji hry, které lze ještě vrátit (3.3.1) |
| `cw_desktop` | zapnuto | Hlídač karet – Zpráva na tomto PC (3.3.1) |
| `cw_phone` | zapnuto | Hlídač karet – Zpráva na telefonu (3.3.1) |
| `market_sell_enabled` | vypnuto | Povolit prodej (vždy s náhledem a dotazem) (1.6.1) |
| `market_strategy` | nejnižší | Cenové pravidlo: `lowest` stejně jako nejlevnější nabídka, `undercut` těsně pod nejlevnější nabídkou, `median` medián posledních prodejů, `higher` vyšší z nabídky a mediánu (1.6.1) |
| `market_undercut` | 1 | Podbízet o (centů) (1.6.1) |
| `market_adjust_percent` | 0 | Zvýšit nebo snížit cenu (%) (1.6.1) |
| `market_min_price` | 0.05 | Nejnižší cena, kterou kupující zaplatí (1.6.1) |
| `market_review_above` | 2 | Nad touto cenou jen po jednom (0 = vypnuto) (1.6.1) |
| `market_keep_copies` | 1 | Kusy každého předmětu, které zůstanou (1.6.1) |
| `market_keep_foil` | zapnuto | Nikdy neprodávat lesklé karty (1.6.1) |
| `market_kinds` | karta | „Navrhnout“ vybírá: `card` Karta, `foil` Lesklá karta, `booster` Balíček karet, `background` Pozadí, `emoticon` Emotikon, `gems` Drahokamy, `other` Ostatní (1.6.1) |
| `market_exclude` | "" | Nikdy neprodávat předměty těchto her (AppID) (1.6.1) |
| `market_daily_items` | 50 | Kusů denně nejvýše (0 = bez omezení) (1.6.1) |
| `market_daily_value` | 0 | Částka denně nejvýše (0 = bez omezení) (1.6.1) |
| `market_price_pause` | 4 | Pauza mezi cenami (sekundy) (1.6.1) |
| `market_sell_pause` | 10 | Pauza mezi prodeji (sekundy) (1.6.1) |
| `market_sell_block` | 0 | Delší přestávka po tolika předmětech (0 = nikdy) (3.2.5) |
| `market_sell_rest` | 5 | Délka té přestávky (minut) (3.2.5) |
| `market_sell_waiting` | 0 | Počkat, když je tolik nabídek nepotvrzených (0 = nekontrolovat) (3.2.5) |
| `market_sell_order` | `list` | Pořadí prodeje: `list` = jako v seznamu, `dear` = nejdražší první, `cheap` = nejlevnější první, `game` = hru po hře (3.2.5) |
| `market_backoff_minutes` | 5 | Čekat po „příliš mnoho požadavků“ (minut) (1.6.1) |
| `market_price_hours` | 12 | Používat cenu po dobu (hodin) (1.6.1) |
| `market_currency` | 3 | Měna, dokud není známá peněženka (1.6.1) |
| `market_destroy_enabled` | vypnuto | Povolit drahokamy, odznaky a balíčky karet (nelze vrátit) (1.6.1) |
| `market_orders_with_prices` | vypnuto | „Zjistit ceny“ se ptá i na nejvyšší nákupní objednávku (1.8.9) |
| `market_order_min_percent` | 70 | Prodat nákupní objednávce jen od tohoto podílu nejlevnější nabídky (%, 0 = vždy) (1.8.9) |
| `market_order_levels` | 1 | Kolik cenových stupňů nákupních objednávek se využije (1.8.9) |
| `market_reprice_raise` | zapnuto | Nové ceny mohou být i vyšší (1.8.9) |
| `market_reprice_max_drop` | 50 | Nikdy nesnížit cenu o víc než (%) (1.8.9) |
| `market_reprice_min_change` | 1 | Menší změny ceny nechat být (centy) (1.8.9) |
| `market_reprice_min_days` | 0 | Jen nabídky staré nejméně tolik dní (1.8.9) |
| `market_booster_keep` | 0 | Balíčky karet od každé hry, které zůstanou zavřené (1.8.9) |
| `market_booster_gems_keep` | 0 | Drahokamy, které zůstanou (1.8.9) |
| `market_booster_untradable` | vypnuto | Použít i drahokamy, ze kterých vznikne neobchodovatelný balíček (1.8.9) |
| `market_booster_max` | 10 | Balíčků karet vyrobených naráz nejvýše (0 = bez omezení) (1.8.9) |
| `market_trade_bot` | zapnuto | Ukazovat chybějící karty u výměnného bota (SteamCardExchange) (1.9.1) |
| `market_trade_filter` | všechny | Seznam odznaků ukazuje: `all` všechny odznaky, `some` jen s kartami u výměnného bota, `complete` jen když má výměnný bot všechny chybějící karty (1.9.1) |
| `market_trade_max_missing` | 0 | S tímto filtrem: nejvýše chybějících karet (0 = libovolně) (1.9.1) |
| `market_trade_max_credits` | 0 | S tímto filtrem: nejvýše kreditů za kartu (0 = libovolně) (1.9.1) |
| `market_trade_auto` | vypnuto | Zeptat se výměnného bota při každém načtení odznaků (1.9.1) |
| `market_trade_details` | zapnuto | „Chybějící karty“ načtou i stránku výměnného bota k dané hře (1.9.1) |
| `market_trade_hours` | 6 | Používat zásoby výměnného bota po dobu (hodin) (1.9.1) |
| `inventory_filter` | {} | Filtr (1.9.3) |
| `inventory_protect` | [] | Chránit / zrušit ochranu (1.9.3) |
| `inventory_kinds` | card, foil, booster, background, emoticon, other | „Prodat vše“ zahrnuje (1.9.3) |
| `inventory_keep_copies` | 0 | Kusy každého předmětu, které zůstanou (1.9.3) |
| `inventory_keep_foil` | vypnuto | Nikdy neprodávat lesklé karty (1.9.3) |
| `inventory_min_price` | 0.03 | Nejnižší cena, kterou kupující zaplatí (1.9.3) |
| `inventory_review_above` | 2.0 | Nad touto cenou jen po jednom (0 = vypnuto) (1.9.3) |
| `inventory_daily_items` | 0 | Kusů denně nejvýše (0 = bez omezení) (1.9.3) |
| `inventory_daily_value` | 0.0 | Částka denně nejvýše (0 = bez omezení) (1.9.3) |
| `inventory_fresh_hours` | 6 | Před prodejem se znovu zeptat na ceny starší než (hodin) (1.9.3) |
| `inventory_autoload` | zapnuto | Načíst inventář při otevření této stránky (1.9.3) |
| `inventory_autoprice` | vypnuto | Hned po načtení zjistit ceny (1.9.3) |
| `inventory_skip_games` | "" | Nenačítat inventáře těchto her (AppID) (1.9.3) |
| `inventory_load_pause` | 3.0 | Pauza mezi dvěma inventáři (sekundy) (1.9.3) |
| `inventory_double` | trh | Dvojklik (1.9.3) |
| `inventory_columns` | name, game, kind, count, net, total, state | Sloupce (1.9.3) |
| `inventory_old_prices` | zapnuto | Ukazovat staré ceny (šedě), dokud nejsou nové (2.3.8) |
| `inventory_worth` | zapnuto | Jednou denně zapsat, jakou má inventář cenu (2.3.8) |
| `inventory_history_auto` | vypnuto | Načítat vývoj cen společně s cenami (o jeden dotaz na předmět víc) (2.3.8) |
| `inventory_update_days` | 1 | Moje předměty (obsah a ceny) (2.4.4) |
| `inventory_history_hours` | 168 | Ptát se na vývoj ceny znovu po (hodinách) (2.3.8) |
| `inventory_history_days` | 0 | Kolik dní vývoje uchovávat u každého předmětu (0 = všechno) (2.3.8) |
| `inventory_log_keep` | vypnuto | Jak dlouho uchovávat (2.4.0) |
| `inventory_log_own_days` | 60 | Vlastní počet dní (starší záznamy se mažou) (2.4.0) |
| `inventory_log_counts` | zapnuto | Zapsat, když se změní počet kusů (2.4.0) |
| `inventory_log_prices` | zapnuto | Zapsat, když se změní cena (2.4.0) |
| `inventory_log_step` | změna | Jak podrobně sledovat ceny (2.4.0) |
| `inventory_log_auto_hours` | 24 | Číst inventář samo každých … hodin (0 = jen po stisknutí Načíst) (2.4.0) |
| `inventory_log_auto_prices` | vypnuto | Ptát se přitom i na ceny (jedna otázka na předmět) (2.4.0) |
| `inventory_log_items` | {} | Uchovávat tento předmět (2.4.0) |
| `wishlist_check_hours` / `wishlist_min_discount` / `wishlist_max_price` / `wishlist_country` | 0 / 50 / 0 / auto | alarm na slevy |
| `wp_scope` | `all` | Seznam přání a hlášení slev – Upozornit na: `all` = všechny hry ze seznamu přání / `own` = jen hry s vlastní cenou na přání (3.3.3) |
| `wp_low` | `off` | Seznam přání a hlášení slev – Všechny hry: i při nejnižší ceně: `off` = ne / `match` = když je dosažena / `new` = jen když je překonána (3.3.3) |
| `wp_ends` | 0 | Seznam přání a hlášení slev – Připomenout … hodin před koncem nabídky (0 = ne) [0–168] (3.3.3) |
| `wp_desktop` | zapnuto | Seznam přání a hlášení slev – Zpráva na tomto PC (3.3.3) |
| `wp_phone` | zapnuto | Seznam přání a hlášení slev – Zpráva na telefonu (3.3.3) |
| `savegame_dir` / `savegame_keep` | datová složka / 10 | uložené hry |
| `asv_on` | vypnuto | Zálohovat uložené hry automaticky – Zálohovat po hraní (3.3.4) |
| `asv_keep` | 5 | Zálohovat uložené hry automaticky – Automatických záloh na hru (0 = všechny) [0–999] (3.3.4) |
| `asv_scope` | `all` | Zálohovat uložené hry automaticky – Které hry: `all` = Všechny, které hraju / `only` = Jen ty v seznamu / `except` = Všechny kromě těch v seznamu (3.3.4) |
| `asv_games` | `[]` | Zálohovat uložené hry automaticky – Seznam her (AppID) (3.3.4) |
| `asv_wait` | 20 | Zálohovat uložené hry automaticky – Kolik sekund počkat po skončení hry [5–600] (3.3.4) |
| `asv_start` | vypnuto | Zálohovat uložené hry automaticky – Zálohovat i při spuštění hry (3.3.4) |
| `asv_every` | 0 | Zálohovat uložené hry automaticky – I během hraní, každých … minut (0 = ne) [0–240] (3.3.4) |
| `asv_min` | 0 | Zálohovat uložené hry automaticky – Až po aspoň … minutách hraní [0–120] (3.3.4) |
| `asv_days` | 0 | Zálohovat uložené hry automaticky – Mazat automatické zálohy po … dnech (0 = nikdy) [0–3650] (3.3.4) |
| `asv_max_mb` | 500 | Zálohovat uložené hry automaticky – Vynechat hry s uloženými pozicemi nad … MB [1–100000] (3.3.4) |
| `asv_total_mb` | 0 | Zálohovat uložené hry automaticky – Místo pro všechny automatické zálohy dohromady v MB (0 = bez omezení) [0–10000000] (3.3.4) |
| `asv_tell` | `trouble` | Zálohovat uložené hry automaticky – Zprávy o automatických zálohách: `trouble` = Jen když se něco pokazilo / `all` = Po každé záloze / `none` = Nikdy (3.3.4) |
| `asv_desktop` | zapnuto | Zálohovat uložené hry automaticky – Zpráva na tomto PC (3.3.4) |
| `asv_phone` | zapnuto | Zálohovat uložené hry automaticky – Zpráva na telefonu (3.3.4) |
| `lv_on` | vypnuto | Úroveň na Steamu – Pravidelně se dívat na moji úroveň (3.3.5) |
| `lv_hours` | 12 | Úroveň na Steamu – Kontrolovat každých (hodin) [1–168] (3.3.5) |
| `lv_goal` | `next` | Úroveň na Steamu – Cíl: `next` = Další úroveň / `ten` = Další celá desítka (nová vitrína) / `own` = Vlastní úroveň (3.3.5) |
| `lv_own` | 100 | Úroveň na Steamu – Můj cíl: úroveň [1–5000] (3.3.5) |
| `lv_badge` | 5 | Úroveň na Steamu – Vyrábět odznaky až do této úrovně [1–5] (3.3.5) |
| `lv_foil` | vypnuto | Úroveň na Steamu – I lesklé odznaky (drahé) (3.3.5) |
| `lv_skip_drops` | zapnuto | Úroveň na Steamu – Vynechat hry, ze kterých karty ještě padají zdarma (3.3.5) |
| `lv_step` | 0 | Úroveň na Steamu – Nejvýše za jednu úroveň odznaku (0 = bez omezení) [0–1000] (3.3.5) |
| `lv_budget` | 0 | Úroveň na Steamu – Nejvýše celkem (0 = bez omezení) [0–100000] (3.3.5) |
| `lv_sets` | 10 | Úroveň na Steamu – Kolik sad spočítat najednou [1–200] (3.3.5) |
| `lv_tell` | `up` | Úroveň na Steamu – Dát mi vědět: `up` = Při každé nové úrovni / `goal` = Jen když dosáhnu vlastního cíle / `none` = Nikdy (3.3.5) |
| `lv_desktop` | zapnuto | Úroveň na Steamu – Zpráva na tomto PC (3.3.5) |
| `lv_phone` | zapnuto | Úroveň na Steamu – Zpráva na telefonu (3.3.5) |
| `sc_on` | vypnuto | Kontrola Steamu – Pravidelně kontrolovat Steam (3.3.7) |
| `sc_tell` | `changed` | Kontrola Steamu – Upozornit na: `changed` = Jen když Steam něco změnil / `all` = I při vypršelém přihlášení, špatném klíči nebo poruše / `none` = Nikdy (3.3.7) |
| `sc_hours` | 24 | Kontrola Steamu – Kontrolovat každých (hodin) [1–336] (3.3.7) |
| `sc_sure` | 2 | Kontrola Steamu – Hlásit až po tolika kontrolách v řadě [1–5] (3.3.7) |
| `sc_well` | zapnuto | Kontrola Steamu – Hlásit i to, když to zase funguje (3.3.7) |
| `sc_pause` | 1 | Kontrola Steamu – Pauza mezi dvěma dotazy (sekundy) [0,5–30] (3.3.7) |
| `sc_slow` | 10 | Kontrola Steamu – Odpověď se počítá jako pomalá od (sekund, 0 = nikdy) [0–60] (3.3.7) |
| `sc_probes` | `all` | Kontrola Steamu – Na co se Steamu ptát: `price` = Ceny v obchodě / `dlcs` = DLC hry (3.4.9) / `details` = Podrobnosti jedné hry / `page` = Stránka hry v obchodě / `search` = Hledání her zdarma / `tags` = Názvy značek / `rare` = Jak vzácné jsou achievementy / `sets` = Seznam achievementů s jeho sadami / `news` = Novinky hry / `players` = Kolik lidí hru hraje (3.5.2) / `mods` = Verze modů z Workshopu (3.5.9) / `servers` = Seznam serverů Steamu / `market` = Ceny na trhu / `library` = Vaše hry a jejich hodiny / `counts` = Vaše achievementy u jednotlivých her / `trophies` = Jak vzácné jsou vaše achievementy (3.4.3) / `level` = Vaše úroveň a odznaky / `profile` = Váš profil / `wishes` = Váš seznam přání / `friends` = Váš seznam přátel / `owned` = Co váš účet vlastní / `licences` = Vaše licence / `history` = Vaše historie nákupů / `cloud` = Soubory v cloudu Steamu (3.5.3) / `badges` = Vaše stránka odznaků se získáváním karet / `inventory` = Váš inventář / `wallet` = Měna a poplatky vaší peněženky / `listings` = Vaše nabídky na trhu / `boosters` = Stránka pro výrobu balíčků karet / `family` = Vaše rodina Steam / `devices` = Zařízení přihlášená ke Steamu (3.3.7) |
| `sc_desktop` | zapnuto | Kontrola Steamu – Zpráva na tomto PC (3.3.7) |
| `sc_phone` | zapnuto | Kontrola Steamu – Zpráva na telefonu (3.3.7) |
| `ssg_on` | vypnuto | Kopírovat screenshoty automaticky – Kopírovat nové screenshoty automaticky (3.3.8) |
| `ssg_dir` | `""` | Kopírovat screenshoty automaticky – Složka pro kopie. Prázdné = „Steam-Screenshots“ ve vašich obrázcích. Když zvolíte složku, kterou synchronizuje váš cloud, například Proton Drive nebo OneDrive, obrázky se tam dostanou samy. (3.3.8) |
| `ssg_layout` | `game` | Kopírovat screenshoty automaticky – Jak jsou kopie roztříděné: `game` = Jedna složka na hru / `game_year` = Hra, v ní rok / `year_game` = Rok, v něm hra / `month` = Jedna složka na měsíc / `flat` = Všechny v jedné složce (3.3.8) |
| `ssg_scope` | `all` | Kopírovat screenshoty automaticky – Které hry: `all` = Všechny, které hraju / `only` = Jen ty v seznamu / `except` = Všechny kromě těch v seznamu (3.3.8) |
| `ssg_games` | `[]` | Kopírovat screenshoty automaticky – Seznam her (AppID) (3.3.8) |
| `ssg_play` | zapnuto | Kopírovat screenshoty automaticky – Podívat se, když přestanu hrát (3.3.8) |
| `ssg_wait` | 10 | Kopírovat screenshoty automaticky – Kolik sekund počkat po skončení hry [5–600] (3.3.8) |
| `ssg_every` | 60 | Kopírovat screenshoty automaticky – Dívat se i každých … minut (0 = ne) [0–1440] (3.3.8) |
| `ssg_start` | zapnuto | Kopírovat screenshoty automaticky – Podívat se i po spuštění programu (3.3.8) |
| `ssg_past` | zapnuto | Kopírovat screenshoty automaticky – Kopírovat i starší obrázky (3.3.8) |
| `ssg_readable` | zapnuto | Kopírovat screenshoty automaticky – Pojmenovat soubory podle hry a data (3.3.8) |
| `ssg_hidden` | vypnuto | Kopírovat screenshoty automaticky – Kopírovat i obrázky skrytých her (3.3.8) |
| `ssg_accounts` | vypnuto | Kopírovat screenshoty automaticky – Obrázky všech účtů Steam na tomto PC (3.3.8) |
| `ssg_free_mb` | 1000 | Kopírovat screenshoty automaticky – Nechat na disku aspoň … MB volných (0 = nekontrolovat) [0–1000000] (3.3.8) |
| `ssg_tell` | `trouble` | Kopírovat screenshoty automaticky – Zprávy o zkopírovaných screenshotech: `trouble` = Jen když se něco pokazilo / `all` = Pokaždé, když se něco zkopírovalo / `none` = Nikdy (3.3.8) |
| `ssg_desktop` | zapnuto | Kopírovat screenshoty automaticky – Zpráva na tomto PC (3.3.8) |
| `ssg_phone` | zapnuto | Kopírovat screenshoty automaticky – Zpráva na telefonu (3.3.8) |
| `room_on` | vypnuto | Uvolnit místo na plných discích – Hlídat disky a říct mi, když je některý skoro plný (3.4.0) |
| `room_mode` | `gb` | Uvolnit místo na plných discích – Disk se počítá jako skoro plný: `gb` = pod určitým počtem GB / `percent` = pod určitým podílem disku (3.4.0) |
| `room_gb` | 50 | Uvolnit místo na plných discích – Hlásit pod … GB volného místa [1–100000] (3.4.0) |
| `room_percent` | 10 | Uvolnit místo na plných discích – Hlásit pod … procent volného místa [1–90] (3.4.0) |
| `room_goal` | 100 | Uvolnit místo na plných discích – Tolik GB má být nakonec volných [1–100000]. Program označí jen tolik her, kolik je k tomu potřeba. Na malých discích požaduje nejvýše 90 procent. (3.4.0) |
| `room_order` | `mix` | Uvolnit místo na plných discích – Navrhovat nejdřív: `mix` = Velké a dlouho nehrané / `old` = Nejdéle nehrané / `size` = Největší / `hours` = Ty s nejméně vlastními hodinami (3.4.0) |
| `room_real` | zapnuto | Uvolnit místo na plných discích – Nejdřív odečíst moje idlování. Odečíst lze jen běhy, které si tento program poznamenal. Bez toho se hra idlovaná včera počítá jako včera hraná. (3.4.0) |
| `room_rest` | 90 | Uvolnit místo na plných discích – Hry opravdu hrané v posledních … dnech zůstanou (0 = nezáleží) [0–3650] (3.4.0) |
| `room_fresh` | 14 | Uvolnit místo na plných discích – Nevyzkoušené hry zůstanou … dní po instalaci nebo aktualizaci [0–365] (3.4.0) |
| `room_hours` | 0 | Uvolnit místo na plných discích – Hry s … a více vlastními hodinami zůstanou (0 = nezáleží) [0–100000] (3.4.0) |
| `room_min_mb` | 1000 | Uvolnit místo na plných discích – Nenavrhovat hry menší než … MB [0–1000000] (3.4.0) |
| `room_leftovers` | zapnuto | Uvolnit místo na plných discích – Nejdřív počítat to, co Steam zapomněl. Mezipaměť shaderů, soubory z Workshopu a stažená data her, které už nejsou nainstalované. Do koše jdou v části „Zbytky“, a pak musí pryč méně her. (3.4.0) |
| `room_never` | `[]` | Uvolnit místo na plných discích – Tyto hry nikdy nenavrhovat. AppID oddělená čárkami. Seznam v okně i aplikace v telefonu na to mají tlačítko. (3.4.0) |
| `room_skip` | `""` | Uvolnit místo na plných discích – Tyto disky nechat být. Například D: nebo /media/games, více oddělených středníkem. (3.4.0) |
| `room_every` | 60 | Uvolnit místo na plných discích – Dívat se každých … minut [5–1440] (3.4.0) |
| `room_again` | 7 | Uvolnit místo na plných discích – Připomenout znovu po … dnech (0 = jen jednou) [0–365] (3.4.0) |
| `room_desktop` | zapnuto | Uvolnit místo na plných discích – Zpráva na tomto PC (3.4.0) |
| `room_phone` | zapnuto | Uvolnit místo na plných discích – Zpráva na telefonu (3.4.0) |
| `diary_on` | zapnuto | Herní deník – Vést deník (3.4.1) |
| `diary_min` | 3 | Herní deník – Kratší sezení se nepočítají (minuty) [0–120] (3.4.1) |
| `diary_gap` | 10 | Herní deník – Přestávka do … minut je pořád totéž sezení [0–240]. Pro restart nebo pád. Samotná přestávka se jako hraní nepočítá. (3.4.1) |
| `diary_break` | 0 | Herní deník – Připomenout přestávku po … minutách (0 = nikdy) [0–1440] (3.4.1) |
| `diary_limit` | 0 | Herní deník – Upozornit mě, když za den odehraji … minut (0 = nikdy) [0–1440] (3.4.1) |
| `diary_report` | `none` | Herní deník – Posílat souhrn: `none` = Nikdy / `week` = Každý týden, v pondělí / `month` = Každý měsíc, prvního (3.4.1) |
| `diary_max` | 24 | Herní deník – Delší sezení se nepočítají (hodiny) [0–168]. Někdo zapomněl hru zavřít. 0 = počítá se každé sezení. (3.4.1) |
| `diary_day` | 0 | Herní deník – Den začíná v … hodin [0–12]. S hodnotou 5 patří noc hraní do čtyř k předchozímu večeru. (3.4.1) |
| `diary_never` | `[]` | Herní deník – Nepatří do deníku. AppID oddělená čárkami: například programy ze Steamu, které běží celý den. (3.4.1) |
| `diary_keep` | 0 | Herní deník – Zapomenout sezení po … dnech [0–36500]. 0 = ponechat navždy. Co je zapomenuto, nelze vrátit. (3.4.1) |
| `diary_break_again` | 30 | Herní deník – … a znovu každých … minut (0 = jen jednou) [0–1440] (3.4.1) |
| `diary_hour` | 9 | Herní deník – Souhrn ne dříve než v … hodin [0–23] (3.4.1) |
| `diary_desktop` | zapnuto | Herní deník – Zpráva na tomto PC (3.4.1) |
| `diary_phone` | zapnuto | Herní deník – Zpráva na telefonu (3.4.1) |
| `trophy_own` | vypnuto | Vitrína trofejí – Jen hry bez pomoci tohoto programu. Vynechá každou hru, ve které někdy běžel režim achievementů nebo kterou dokončil, pokud si to tento program pamatuje. (3.4.3) |
| `trophy_on` | vypnuto | Vitrína trofejí – Hledat nové automaticky (3.4.3) |
| `trophy_hours` | 24 | Vitrína trofejí – Dívat se každých … hodin [1–336] (3.4.3) |
| `trophy_tell` | `none` | Vitrína trofejí – Hlásit, když přibude vzácný: `none` = Nikdy / `own` = Jen hry bez pomoci tohoto programu / `all` = Všechny hry (3.4.3) |
| `trophy_rare` | 5 | Vitrína trofejí – Vzácný pro zprávu: do … % hráčů [0,1–50] (3.4.3) |
| `trophy_secret` | zapnuto | Vitrína trofejí – Zobrazit text skrytých achievementů (3.4.3) |
| `trophy_zero` | zapnuto | Vitrína trofejí – Počítat achievementy s 0,0 %. Steam píše 0,0 % i tehdy, když je achievement úplně nový nebo když jsou jeho čísla rozbitá. (3.4.3) |
| `trophy_per_game` | 0 | Vitrína trofejí – Nejvýše … z každé hry v seznamu [0–50]. 0 = 50 nejvzácnějších z každé hry. Součty vždy počítají všechny. (3.4.3) |
| `trophy_most` | 0 | Vitrína trofejí – Vynechat hry s více než … achievementy [0–10000]. 0 = bez omezení. Některé hry jich rozdávají tisíce za nic. (3.4.3) |
| `trophy_skip` | `[]` | Vitrína trofejí – Vynechat tyto hry. AppID oddělená čárkami. Nepočítají se ani v seznamu, ani v součtech. (3.4.3) |
| `trophy_days` | 30 | Vitrína trofejí – Načíst procenta znovu po … dnech [1–365]. Mezitím se ptá jen na hry s novými achievementy. To Steamu i vám ve velké knihovně ušetří spoustu čekání. (3.4.3) |
| `trophy_batch` | 50 | Vitrína trofejí – Her na jeden dotaz Steamu [5–100] (3.4.3) |
| `trophy_pause` | 1 | Vitrína trofejí – Pauza mezi dvěma dotazy, sekundy [0,5–30] (3.4.3) |
| `trophy_desktop` | zapnuto | Vitrína trofejí – Zpráva na tomto PC (3.4.3) |
| `trophy_phone` | zapnuto | Vitrína trofejí – Zpráva na telefonu (3.4.3) |
| `pile_on` | zapnuto | Hromada hanby – Hlídat hromadu. Podívá se několikrát denně a jednou denně si poznamená, jak je hromada vysoká, pro graf a zprávy. Steamu se kvůli tomu na nic neptá. (3.4.4) |
| `pile_touch` | 15 | Hromada hanby – Opravdu hráno méně než … minut = nikdy nespuštěno [0–600] (3.4.4) |
| `pile_rest` | 60 | Hromada hanby – Zůstala ležet po … dnech bez hraní [1–3650] (3.4.4) |
| `pile_time` | `main` | Hromada hanby – Která doba dohrání platí: `main` = Příběh (doporučeno) / `extra` = Příběh s extra obsahem / `full` = Všechno (100 %). Když chybí, použije se nejbližší jiná. Vaše vlastní časy mají vždy přednost. (3.4.4) |
| `pile_done` | 100 | Hromada hanby – Dohráno od … % doby dohrání [10–500]. Steam neříká, jestli jste viděli závěrečné titulky, takže musí stačit hodiny. Když to u některé hry nesedí, nastavte ji v seznamu ručně. (3.4.4) |
| `pile_full` | zapnuto | Hromada hanby – Všechny achievementy = zvládnuto. Jen když jste je odemkli sami. Hry, ve kterých achievementy odemkl tento program, se nepočítají, stejně jako hry, které jste nikdy nehráli. (3.4.4) |
| `pile_guess` | 0 | Hromada hanby – Hry bez známého času: počítat s … hodinami (0 = nechat otevřené) [0–1000]. Použije se pro zbývající čas a pro „dohráno“. Takové časy jsou označené ~. (3.4.4) |
| `pile_igdb` | zapnuto | Hromada hanby – Ptát se IGDB na chybějící časy. Jen s vaším vlastním bezplatným klíčem IGDB, stejným jako pro doby dohrání v knihovně. Bez něj platí jen uložené a vlastní časy. (3.4.4) |
| `pile_going` | zapnuto | Hromada hanby – Hry, které právě hraju, jsou na hromadě také (3.4.4) |
| `pile_free` | vypnuto | Hromada hanby – Počítat hry zdarma (3.4.4) |
| `pile_family` | vypnuto | Hromada hanby – Počítat hry půjčené z rodiny Steam (3.4.4) |
| `pile_never` | `[]` | Hromada hanby – Nepatří na hromadu. AppID oddělená čárkami: například benchmarky a nástroje. (3.4.4) |
| `pile_order` | `near` | Hromada hanby – Co dohrát příště: `near` = Nejdál rozehrané první / `short` = Nejméně zbývajícího času první / `old` = Nejdéle čekající první / `long` = Nejvíc zbývajícího času první (3.4.4) |
| `pile_next_max` | 0 | Hromada hanby – Navrhovat jen hry, kterým zbývá nejvýše … hodin (0 = libovolně) [0–10000] (3.4.4) |
| `pile_pace` | 0 | Hromada hanby – Hraju … hodin týdně (0 = spočítat) [0–168]. Spočítá se z vašeho herního deníku, nebo z posledních dvou týdnů na Steamu, dokud je deník mladý. Idlování není hraní. (3.4.4) |
| `pile_pace_days` | 30 | Hromada hanby – Spočítat z posledních … dní [7–365] (3.4.4) |
| `pile_cheer` | vypnuto | Hromada hanby – Dát mi vědět, když hru dohraju (3.4.4) |
| `pile_report` | `none` | Hromada hanby – Posílat souhrn: `none` = Nikdy / `week` = Každý týden, v pondělí / `month` = Každý měsíc, prvního (3.4.4) |
| `pile_hour` | 9 | Hromada hanby – Souhrn ne dříve než v … hodin [0–23] (3.4.4) |
| `pile_desktop` | zapnuto | Hromada hanby – Zpráva na tomto PC (3.4.4) |
| `pile_phone` | zapnuto | Hromada hanby – Zpráva na telefonu (3.4.4) |
| `gone_on` | zapnuto | Už se neprodává – Hlídat obchod sám. Jen tak je známý den, kdy hra zmizí. Stojí to jeden dotaz na Steam na každých 200 her, bez klíče a bez přihlášení. (3.4.7) |
| `gone_tell` | `none` | Už se neprodává – Poslat zprávu: `none` = Nikdy / `gone` = Když hra zmizí / `both` = Když některá zmizí nebo se vrátí (3.4.7) |
| `gone_order` | `newest` | Už se neprodává – Pořadí seznamu: `newest` = Naposledy zmizelé první / `name` = Podle názvu / `hours` = Nejhranější první (3.4.7) |
| `gone_wishes` | vypnuto | Už se neprodává – Hlídat i můj seznam přání. Co zmizí tam, to už na Steamu vůbec nekoupíte. Takové hry jsou v seznamu označené srdcem. (3.4.7) |
| `gone_elsewhere` | zapnuto | Už se neprodává – Ověřit, jestli se ještě prodává v jiné zemi. Zeptá se na chybějící hry obchodu USA (v USA britského). Co se prodává tam, je uvedeno jako „ne ve vaší zemi“. Vaše vlastní země je ta, která je nastavená pro seznam přání. (3.4.7) |
| `gone_apps` / `gone_tools` | vypnuto / vypnuto | Už se neprodává – I programy / I nástroje (4.0.6) |
| `gone_demos` | vypnuto | Už se neprodává – I dema a testovací verze. Samostatně se nikdy neprodávaly. Když je stránka v obchodě pryč, prozradí jen název, co to bylo, například „Playtest“ nebo „Demo“. (4.0.6) |
| `gone_family` | vypnuto | Už se neprodává – Počítat hry půjčené z rodiny Steam (3.4.7) |
| `gone_sure` | 12 | Už se neprodává – Podívat se podruhé po … hodinách, než se to započítá [0–72]. Obchod Steamu má občas špatný den. 0 = platí už první pohled. (3.4.7) |
| `gone_hours` | 24 | Už se neprodává – Dívat se každých … hodin [6–336] (3.4.7) |
| `gone_batch` | 200 | Už se neprodává – Her na jeden dotaz Steamu [20–200] (3.4.7) |
| `gone_pause` | 2 | Už se neprodává – Pauza mezi dvěma dotazy, sekundy [0,5–30] (3.4.7) |
| `gone_skip` | `[]` | Už se neprodává – Vynechat tyto hry. AppID oddělená čárkami. Nepočítají se ani v seznamu, ani v součtech. (3.4.7) |
| `gone_desktop` | zapnuto | Už se neprodává – Zpráva na tomto PC (3.4.7) |
| `gone_phone` | zapnuto | Už se neprodává – Zpráva na telefonu (3.4.7) |
| `addon_on` | zapnuto | DLC vašich her – Udržovat ceny aktuální samostatně. Jeden dotaz na Steam na každých 200 her a každých 200 DLC, bez klíče a bez přihlášení. (3.4.9) |
| `addon_tell` | `none` | DLC vašich her – Poslat zprávu: `none` = Nikdy / `sale` = Když je chybějící DLC ve slevě / `new` = Když vyjde nové DLC / `both` = Obojí (3.4.9) |
| `addon_cut` | 50 | DLC vašich her – Od této slevy v % [1–100] (3.4.9) |
| `addon_max` | 0 | DLC vašich her – Jen do této ceny (0 = libovolná) [0–1000]. V měně vašeho obchodu. Platí to jen pro zprávy, seznam vždy ukazuje všechno. (3.4.9) |
| `addon_order` | `cut` | DLC vašich her – Pořadí seznamu: `cut` = Největší sleva první / `price` = Nejlevnější první / `name` = Podle názvu / `game` = Podle hry / `newest` = Nejnovější vydání první (3.4.9) |
| `addon_games_order` | `near` | DLC vašich her – Pořadí her: `near` = Kde chybí nejméně, první / `cost` = Nejlevnější ke zkompletování první / `name` = Podle názvu / `hours` = Nejhranější první (3.4.9) |
| `addon_music` | zapnuto | DLC vašich her – Počítat soundtracky (3.4.9) |
| `addon_soon` | vypnuto | DLC vašich her – Zobrazit i oznámená DLC (3.4.9) |
| `addon_off` | vypnuto | DLC vašich her – Zobrazit DLC, která nelze koupit. Nikdy se nepočítají jako chybějící, protože takhle by hru nedokázal zkompletovat nikdo. (3.4.9) |
| `addon_family` | vypnuto | DLC vašich her – Počítat hry půjčené z rodiny Steam (3.4.9) |
| `addon_played` | 0 | DLC vašich her – Jen hry s alespoň … hodinami [0–10000] (3.4.9) |
| `addon_hours` | 24 | DLC vašich her – Dívat se každých … hodin [6–336] (3.4.9) |
| `addon_days` | 7 | DLC vašich her – Hledat nová DLC každých … dní [1–90] (3.4.9) |
| `addon_batch` | 200 | DLC vašich her – Her na jeden dotaz Steamu [20–200] (3.4.9) |
| `addon_pause` | 2 | DLC vašich her – Pauza mezi dvěma dotazy, sekundy [0,5–30] (3.4.9) |
| `addon_skip` | `[]` | DLC vašich her – Vynechat tyto hry. AppID her nebo jednotlivých DLC oddělená čárkami. Nepočítají se ani v seznamu, ani v součtech. (3.4.9) |
| `addon_desktop` | zapnuto | DLC vašich her – Zpráva na tomto PC (3.4.9) |
| `addon_phone` | zapnuto | DLC vašich her – Zpráva na telefonu (3.4.9) |
| `lo_on` | zapnuto | Možnosti spuštění – Dívat se samostatně. Čte jediný soubor na tomto PC. Steamu se na nic neptá. (3.5.0) |
| `lo_auto` | zapnuto | Možnosti spuštění – Zapsat změny, jakmile je Steam zavřený. Vypnuto: čekají, dokud nestisknete „Zapsat teď“. Steam se kvůli tomu nikdy nezavírá. (3.5.0) |
| `lo_notice` | zapnuto | Možnosti spuštění – Zaznamenat, co se změnilo mimo tento program. Bez toho nelze vrátit nic, co Steam zapomněl. (3.5.0) |
| `lo_order` | `name` | Možnosti spuštění – Pořadí seznamu: `name` = Podle názvu / `hours` = Nejhranější první / `changed` = Naposledy změněné první (3.5.0) |
| `lo_minutes` | 60 | Možnosti spuštění – Dívat se každých … minut [5–1440] (3.5.0) |
| `lo_wait` | 10 | Možnosti spuštění – Čekat … sekund po zavření Steamu [0–120] (3.5.0) |
| `lo_hints` | zapnuto | Možnosti spuštění – Upozornit na to, co vypadá jako překlep. Neuzavřená uvozovka, slovo dvakrát, chybějící %command%. Jen rady: čemu hra rozumí, ví jen ona sama. (3.5.0) |
| `lo_tools` | vypnuto | Možnosti spuštění – I to, co není ve vaší knihovně. Vrácené hry a nástroje po sobě často nechají možnosti spuštění. Steam u nich uvádí jen číslo. (3.5.0) |
| `lo_keep` | 365 | Možnosti spuštění – Uchovávat změny … dní (0 = navždy) [0–3650] (3.5.0) |
| `lo_backups` | 10 | Možnosti spuštění – Kopie souboru Steamu [1–50]. Jedna se vytvoří před každým zápisem. Když jich je víc, nejstarší zmizí. (3.5.0) |
| `lo_desktop` | zapnuto | Možnosti spuštění – Zpráva na tomto PC (3.5.0) |
| `lo_templates` | `["-novid -nojoy", "-windowed -noborder", "gamemoderun %command%"]` | Možnosti spuštění – Uložit jako šablonu (3.5.0) |
| `players_on` | zapnuto | Počty hráčů – Dívat se samostatně. Steam odpovídá na jednu hru na dotaz. Velká knihovna se proto ptá po hrstkách rozložených do celého dne, bez klíče a bez přihlášení. (3.5.2) |
| `players_hours` | 24 | Počty hráčů – Dívat se každých … hodin [3–336] (3.5.2) |
| `players_tell` | `none` | Počty hráčů – Poslat zprávu: `none` = Nikdy / `wake` = Když se hra probouzí / `fall` = Když hra usíná / `both` = Obojí (3.5.2) |
| `players_order` | `most` | Počty hráčů – Pořadí seznamu: `most` = Nejvíce hráčů první / `least` = Nejméně hráčů první / `change` = Největší rozdíl první / `name` = Podle názvu / `hours` = Nejhranější první (3.5.2) |
| `players_tiny` | 20 | Počty hráčů – Skoro nikdo: méně než … hráčů [2–1000] (3.5.2) |
| `players_big` | 10000 | Počty hráčů – Plno: od … hráčů [100–1000000] (3.5.2) |
| `players_rise` | 200 | Počty hráčů – Probouzí se: aspoň o … % víc než obvykle [20–5000] (3.5.2) |
| `players_fall` | 70 | Počty hráčů – Usíná: aspoň o … % méně než obvykle [20–95] (3.5.2) |
| `players_least` | 50 | Počty hráčů – … a aspoň o tolik hráčů [1–100000]. Z jednoho hráče na čtyři by to jinak byl nával o 300 %. (3.5.2) |
| `players_days` | 14 | Počty hráčů – Obvyklý je medián posledních … dní [3–60]. Program potřebuje tři vlastní dny, než dokáže říct, co je u hry obvyklé. (3.5.2) |
| `players_sure` | 3 | Počty hráčů – Počítá se, až když to platí ještě po … hodinách [0–72]. Ve čtyři ráno je ticho v každé hře. 0 = platí už první pohled. (3.5.2) |
| `players_played` | vypnuto | Počty hráčů – Jen hry, které jsem hrál(a) (3.5.2) |
| `players_apps` / `players_tools` / `players_demos` | vypnuto / vypnuto / vypnuto | Počty hráčů – I programy / I nástroje / I dema (4.0.6) |
| `players_family` | zapnuto | Počty hráčů – Počítat hry půjčené z rodiny Steam (3.5.2) |
| `players_skip` | `[]` | Počty hráčů – Vynechat tyto hry. AppID oddělená čárkami. Nepočítají se ani v seznamu, ani v součtech. (3.5.2) |
| `players_batch` | 200 | Počty hráčů – Her na jeden pohled [20–2000]. Samostatný pohled se zeptá na tolik her, další následují o 15 minut později. Tlačítko se zeptá na všechny. (3.5.2) |
| `players_pause` | 1.5 | Počty hráčů – Pauza mezi dvěma dotazy, sekundy [0,5–30] (3.5.2) |
| `players_keep` | 60 | Počty hráčů – Uchovávat čísla každého dne … dní [7–365] (3.5.2) |
| `players_desktop` | zapnuto | Počty hráčů – Zpráva na tomto PC (3.5.2) |
| `players_phone` | zapnuto | Počty hráčů – Zpráva na telefonu (3.5.2) |
| `cl_on` | zapnuto | Uložené hry v cloudu Steamu – Udržovat seznam aktuální. Potřebuje webové přihlášení balíčků zdarma a pokaždé jeden dotaz na Steam. (3.5.3) |
| `cl_days` | 3 | Uložené hry v cloudu Steamu – Kontrolovat každých … dní [1–90] (3.5.3) |
| `cl_copy` | vypnuto | Uložené hry v cloudu Steamu – Kopírovat nové a změněné soubory samostatně. Poprvé to může chvíli trvat: každá hra stojí jeden dotaz, každý soubor jedno stažení. (3.5.3) |
| `cl_dir` | `""` | Uložené hry v cloudu Steamu – Složka pro kopie. Prázdné = „Steam-Cloud“ ve vašich dokumentech. Každá hra dostane vlastní složku. (3.5.3) |
| `cl_scope` | `all` | Uložené hry v cloudu Steamu – Které hry: `all` = Všechny se soubory v cloudu / `only` = Jen ty v seznamu / `except` = Všechny kromě těch v seznamu / `absent` = Jen hry, které na tomto PC nejsou nainstalované (3.5.3) |
| `cl_games` | `[]` | Uložené hry v cloudu Steamu – Seznam her (AppID). Čísla s čárkami, například 620, 440. AppID je v adrese stránky v obchodě. (3.5.3) |
| `cl_hidden` | vypnuto | Uložené hry v cloudu Steamu – Kopírovat i soubory skrytých her. Jejich název by pak stál na složce, kde ho každý uvidí. (3.5.3) |
| `cl_keep` | 3 | Uložené hry v cloudu Steamu – Kolik starších verzí každého souboru ponechat [0–50]. Leží ve složce „_old“ dané hry. 0 = nová verze nahradí starou. (3.5.3) |
| `cl_recheck` | 14 | Uložené hry v cloudu Steamu – Podívat se znovu do každé hry po … dnech [1–365]. Seznam Steamu ukazuje jen počet a zaokrouhlenou velikost. Takhle se najde soubor, který se změnil, aniž by vyrostl. (3.5.3) |
| `cl_file_mb` | 500 | Uložené hry v cloudu Steamu – Vynechat soubory větší než … MB [1–10000] (3.5.3) |
| `cl_free_mb` | 1000 | Uložené hry v cloudu Steamu – Nechat na disku aspoň … MB volných (0 = nekontrolovat) [0–1000000] (3.5.3) |
| `cl_pause` | 1 | Uložené hry v cloudu Steamu – Pauza mezi dvěma dotazy, sekundy [0,5–30] (3.5.3) |
| `cl_order` | `size` | Uložené hry v cloudu Steamu – Pořadí seznamu: `size` = Největší první / `name` = Podle názvu / `files` = Nejvíce souborů první / `copied` = Naposledy zkopírované první (3.5.3) |
| `cl_tell` | `trouble` | Uložené hry v cloudu Steamu – Zprávy o zkopírovaných souborech: `trouble` = Jen když se něco pokazilo / `all` = Pokaždé, když se něco zkopírovalo / `none` = Nikdy (3.5.3) |
| `cl_desktop` | zapnuto | Uložené hry v cloudu Steamu – Zpráva na tomto PC (3.5.3) |
| `cl_phone` | zapnuto | Uložené hry v cloudu Steamu – Zpráva na telefonu (3.5.3) |
| `jot_tell` | `none` | Poznámky ke hrám – Připomínat: `none` = Nikdy / `start` = Když se hra spustí / `stop` = Když hra skončí / `both` = Obojí. Na začátku hry se objeví její poznámka, na konci se program zeptá, kde jste skončili. Hry, které tento program idluje, se nepočítají. (3.5.5) |
| `jot_scale` | `stars` | Poznámky ke hrám – Hodnocení jako: `stars` = Pět hvězdiček, i poloviční / `ten` = 1 až 10 / `hundred` = 1 až 100 (3.5.5) |
| `jot_order` | `changed` | Poznámky ke hrám – Pořadí seznamu: `changed` = Naposledy změněné první / `name` = Podle názvu / `rating` = Nejlepší hodnocení první / `hours` = Nejhranější první (3.5.5) |
| `jot_pinned` | vypnuto | Poznámky ke hrám – Připomínat jen připnuté hry (3.5.5) |
| `jot_known` | vypnuto | Poznámky ke hrám – Na konci se ptát, jen když hra už poznámku má (3.5.5) |
| `jot_after` | 10 | Poznámky ke hrám – Ptát se až po tolika minutách hraní [0–600] (3.5.5) |
| `jot_again` | 60 | Poznámky ke hrám – Stejnou poznámku ukázat znovu nejdříve po … minutách [0–1440] (3.5.5) |
| `jot_show` | 300 | Poznámky ke hrám – Znaků z poznámky ve zprávě [20–1000] (3.5.5) |
| `jot_never` | `[]` | Poznámky ke hrám – Nikdy nepřipomínat tyto hry (AppID oddělená čárkou) (3.5.5) |
| `jot_desktop` | zapnuto | Poznámky ke hrám – Zpráva na tomto PC (3.5.5) |
| `jot_phone` | vypnuto | Poznámky ke hrám – Zpráva na telefonu. Zpráva uvede hru a řekne, že k ní existuje poznámka. Co jste napsali, v ní není. (3.5.5) |
| `shops_on` | vypnuto | Hry z jiných obchodů – Číst seznamy samostatně. Potřeba jen pro zprávy. Bez toho se soubory čtou, když stránku otevřete. (3.5.6) |
| `shops_hours` | 24 | Hry z jiných obchodů – Dívat se každých … hodin [1–336] (3.5.6) |
| `shops_tell` | `none` | Hry z jiných obchodů – Poslat zprávu: `none` = Nikdy / `double` = Když mám hru dvakrát / `wish` = Když už přání vlastním jinde / `both` = Obojí (3.5.6) |
| `shops_order` | `name` | Hry z jiných obchodů – Pořadí seznamu: `name` = Podle názvu / `shop` = Podle obchodu / `hours` = Nejhranější první (3.5.6) |
| `shops_epic` | zapnuto | Hry z jiných obchodů – Epic Games Launcher. Zná vaše nainstalované hry a většinou i zbytek vaší knihovny na Epicu. (3.5.6) |
| `shops_galaxy` | zapnuto | Hry z jiných obchodů – GOG Galaxy (3.5.6) |
| `shops_linked` | zapnuto | Hry z jiných obchodů – I to, co je propojené s GOG Galaxy. Pokud máte v Galaxy propojený Epic, Xbox, Ubisoft nebo jiné, uvedou se i jejich hry. Steam se vynechá. (3.5.6) |
| `shops_heroic` | zapnuto | Hry z jiných obchodů – Heroic Games Launcher. Zná Epic, GOG a Amazon, i na Linuxu a Macu. (3.5.6) |
| `shops_amazon` | zapnuto | Hry z jiných obchodů – Amazon Games (3.5.6) |
| `shops_loose` | zapnuto | Hry z jiných obchodů – Při porovnání ignorovat edici. „Ultimate Edition“ nebo „GOTY“ za názvem se nepočítá. Takové shody jsou označené „pravděpodobně“. Remastery zůstávají samostatnými hrami. (3.5.6) |
| `shops_family` | vypnuto | Hry z jiných obchodů – Počítat hry půjčené z rodiny Steam (3.5.6) |
| `shops_wishes` | zapnuto | Hry z jiných obchodů – Porovnat s mým seznamem přání na Steamu. Použije seznam přání tak, jak ho tento program naposledy načetl, takže se kvůli tomu Steamu neptá. (3.5.6) |
| `shops_apart` | `[]` | Hry z jiných obchodů – Tyto hry nikdy neporovnávat. Názvy oddělené čárkami, pro hry, které se jen náhodou jmenují stejně. Totéž udělá pravé tlačítko myši v seznamu. (3.5.6) |
| `shops_desktop` | zapnuto | Hry z jiných obchodů – Zpráva na tomto PC (3.5.6) |
| `shops_phone` | zapnuto | Hry z jiných obchodů – Zpráva na telefonu (3.5.6) |
| `comp_on` | zapnuto | Programy k vašim hrám – Spouštět a zavírat programy samostatně. Vypnuto: už se nic nespustí. Co je právě otevřené, se po hře ještě zavře. (3.5.8) |
| `comp_linger` | 15 | Programy k vašim hrám – Počkat po hře (sekundy) [0–600]. Hra, která během této doby spadne nebo se spustí znovu, programy nezavře. (3.5.8) |
| `comp_grace` | 10 | Programy k vašim hrám – Čas na zavření (sekundy) [1–120]. Potom se počítá jako nezavřený. Násilím jen tam, kde jste to u programu zvolili. (3.5.8) |
| `comp_keep` | 100 | Programy k vašim hrám – Položek v historii (0 = žádné) [0–1000] (3.5.8) |
| `comp_tell` | `trouble` | Programy k vašim hrám – Poslat zprávu: `none` = Nikdy / `trouble` = Jen když se něco nepovede / `all` = Při každém spuštění a konci (3.5.8) |
| `comp_never` | `[]` | Programy k vašim hrám – Hry, které nikdy nespouštějí žádný program (AppID oddělená čárkami) (3.5.8) |
| `comp_desktop` | zapnuto | Programy k vašim hrám – Zpráva na tomto PC (3.5.8) |
| `comp_phone` | vypnuto | Programy k vašim hrám – Zpráva na telefonu (3.5.8) |
| `mods_on` | zapnuto | Mody z Workshopu – Hlídat moje mody. Jeden dotaz na Steam na 100 modů, bez klíče a bez přihlášení. (3.5.9) |
| `mods_hours` | 12 | Mody z Workshopu – Dívat se každých … hodin [1–336] (3.5.9) |
| `mods_fresh` | 14 | Mody z Workshopu – Za nedávno aktualizované se počítá … dní [1–365] (3.5.9) |
| `mods_sure` | 6 | Mody z Workshopu – Hlásit zmizelý mod až po … hodinách [0–72]. Do té doby musí totéž říct i druhý pohled. Někteří autoři mod jen na chvíli skryjí, když na něm pracují. (3.5.9) |
| `mods_skip` | `[]` | Mody z Workshopu – Vynechat mody těchto her. Čísla s čárkami, například 620, 440. AppID je v adrese stránky v obchodě. (3.5.9) |
| `mods_copy` | vypnuto | Mody z Workshopu – Kopírovat nové a změněné mody samostatně. Potřebuje znovu tolik místa, kolik zabírají samotné mody. Kolik to je, ukazuje seznam. (3.5.9) |
| `mods_dir` | `` | Mody z Workshopu – Složka pro kopie. Prázdné = „Steam-Workshop“ ve vašich dokumentech. V ní složka pro každou hru a v té další pro každý mod. (3.5.9) |
| `mods_scope` | `all` | Mody z Workshopu – Kopírovat mody kterých her: `all` = Všechny hry s mody / `only` = Jen ty v seznamu / `except` = Všechny kromě těch v seznamu (3.5.9) |
| `mods_games` | `[]` | Mody z Workshopu – Seznam her (AppID). Čísla s čárkami, například 620, 440. AppID je v adrese stránky v obchodě. (3.5.9) |
| `mods_gone_only` | vypnuto | Mody z Workshopu – Kopírovat jen mody, které zmizely. Ušetří spoustu místa, ale Steam může být rychlejší a soubory smazat dřív, než si toho program všimne. (3.5.9) |
| `mods_hidden` | vypnuto | Mody z Workshopu – Kopírovat i mody skrytých her. Jejich název by pak stál na složce, kde ho každý uvidí. (3.5.9) |
| `mods_keep` | 1 | Mody z Workshopu – Kolik starších verzí každého modu uchovávat [0–20]. Leží ve složce „_old“ dané hry: cesta zpět, když vám aktualizace rozbije uloženou pozici. 0 = nová verze nahradí starou. (3.5.9) |
| `mods_item_mb` | 5000 | Mody z Workshopu – Vynechat mody větší než … MB [1–200000] (3.5.9) |
| `mods_free_mb` | 5000 | Mody z Workshopu – Nechat na disku aspoň … MB volných (0 = nekontrolovat) [0–1000000] (3.5.9) |
| `mods_order` | `state` | Mody z Workshopu – Pořadí seznamu: `state` = Co vyžaduje pozornost, první / `changed` = Naposledy změněné první / `name` = Podle názvu / `game` = Podle hry / `size` = Největší první (3.5.9) |
| `mods_tell` | `none` | Mody z Workshopu – Zprávy o modech: `none` = Nikdy / `gone` = Jen když některý zmizí / `update` = Jen o aktualizacích / `both` = O obojím (3.5.9) |
| `mods_desktop` | zapnuto | Mody z Workshopu – Zpráva na tomto PC (3.5.9) |
| `mods_phone` | zapnuto | Mody z Workshopu – Zpráva na telefonu (3.5.9) |
| `dl_on` | zapnuto | Stahování Steamu – Sledovat stahování Steamu. Čte to, co Steam na tomto PC stejně zapisuje, a vede seznam dokončených věcí. Steamu se kvůli tomu online na nic neptá. (3.4.6) |
| `dl_yield` | vypnuto | Stahování Steamu – Idlování uvolní místo stahování. Jen když Steam zdržuje stahování, protože se něco idluje. Herní doba, achievementy a sběratelské karty se pozastaví, dokud není vše staženo, a pak samy pokračují. Pokud máte ve Steamu povolené stahování během hraní, není to potřeba. (3.4.6) |
| `dl_power` | `wait` | Stahování Steamu – Stahování a spánek PC: `off` = Nemají spolu nic společného / `wait` = PC zůstane vzhůru, dokud není vše staženo (doporučeno) / `alone` = … a stahování samo ho potom smí vypnout. Co se na konci stane, určíte v části „Spánek PC“; dokud tam není nic zvoleno, zůstane PC jen vzhůru. Stahování, které jste pozastavili nebo které Steam naplánoval na později, se nepočítá. (3.4.6) |
| `dl_tell` | `none` | Stahování Steamu – Upozornit, když se něco dokončí: `none` = Nikdy / `each` = Každá hra / `all` = Jednou, až bude vše (3.4.6) |
| `dl_held` | vypnuto | Stahování Steamu – Upozornit, když Steam stahování zdržuje (3.4.6) |
| `dl_unit` | `bytes` | Stahování Steamu – Zobrazovat rychlost v: `bytes` = MB/s / `bits` = Mbit/s (3.4.6) |
| `dl_held_after` | 10 | Stahování Steamu – Zasáhnout po … minutách zdržení [1–1440] (3.4.6) |
| `dl_yield_max` | 120 | Stahování Steamu – Uvolnit místo nejvýše na … minut [5–1440]. Potom idlování pokračuje a místo znovu uvolní až pro jiné stahování. Když se i přes uvolněné místo nic nestahuje, pokračuje po 15 minutách. (3.4.6) |
| `dl_yield_from` | 0 | Stahování Steamu – Uvolňovat místo jen od … hodin [0–23] (3.4.6) |
| `dl_yield_to` | 0 | Stahování Steamu – … do … hodin [0–23]. Dvakrát stejná hodina znamená celý den. (3.4.6) |
| `dl_every` | 15 | Stahování Steamu – Když je něco otevřené: dívat se každých … sekund [5–600] (3.4.6) |
| `dl_calm` | 60 | Stahování Steamu – Jinak: dívat se každých … sekund [10–3600] (3.4.6) |
| `dl_min_mb` | 0 | Stahování Steamu – Hlásit až od … MB [0–1000000] (3.4.6) |
| `dl_tools` | vypnuto | Stahování Steamu – Počítat i vlastní nástroje Steamu (Proton, redistribuovatelné balíčky) (3.4.6) |
| `dl_never` | `[]` | Stahování Steamu – Ignorovat tyto hry. AppID oddělená čárkami. Ani se neukazují, ani nehlásí a idlování jim neuvolňuje místo. (3.4.6) |
| `dl_keep` | 365 | Stahování Steamu – Ponechat seznam … dní (0 = navždy) [0–3650] (3.4.6) |
| `dl_desktop` | zapnuto | Stahování Steamu – Zpráva na tomto PC (3.4.6) |
| `dl_phone` | zapnuto | Stahování Steamu – Zpráva na telefonu (3.4.6) |
| `savegame_ludusavi`, `savegame_ludusavi_scope`, `_save` / `_config` / `_untagged` / `_other_os` / `_proton` / `_registry` / `_cloud`, `_max_files` / `_max_mb`, `_extra_roots`, `_url` | true, library, true/true/true/false/true/true/true, 20000/4096, [], "" | uložené hry (Ludusavi, 1.3.9) |
| `savegame_nonsteam` | true | Hledat i jejich uložené hry (doporučeno) (2.5.5) |
| `savegame_nonsteam_shortcuts` | true | Hry, které jste do Steamu přidali sami (2.5.5) |
| `savegame_nonsteam_hidden` | true | I ty skryté ve Steamu (2.5.5) |
| `savegame_nonsteam_unknown` | true | Vypsat je, i když není známo žádné místo uložení (2.5.5) |
| `savegame_nonsteam_match` | složka | Najít v databázi (2.5.5) |
| `savegame_nonsteam_steam_places` | false | Kontrolovat i místa určená jen pro verzi ze Steamu (2.5.5) |
| `savegame_nonsteam_folders` | [] | Složky s dalšími hrami (oddělené ;) (2.5.5) |
| `savegame_own_games` | [] | Vlastní hry (2.5.5) |
| `savegame_registry_machine` | true | I klíče pro všechny uživatele PC (jejich obnovení vyžaduje práva správce) (2.5.5) |
| `savegame_registry_mode` | merge | Při obnovení (2.5.5) |
| `savegame_registry_max_kb` | 10240 | Bezpečnostní pojistka – nejvýše KB na hru (2.5.5) |
| `save_editor_backup` / `_backup_keep` / `_full_backup`, `_confirm`, `_keep_types`, `_check_changed`, `_decompress`, `_hex_fallback`, `_max_mb`, `_sqlite_rows`, `_case` / `_regex` / `_keys` / `_values` / `_whole`, `_hex_width`, `_endian`, `_json_indent`, `_encoding`, `_registry`, `_list_all`, `_format_map` | true / 20 / false, true, true, true, true, true, 64, 5000, false/false/true/true/false, 16, little, auto, auto, true, false, "" | editor uložených her (1.4.1) |
| `savetab_show`, `_autoscan`, `_extra`, `_backups`, `_sort`, `_double` | all, true, true, true, name, edit | 💾 Uložené hry (1.4.7) |
| `cheats_prefer`, `_only_library`, `_confirm`, `_verify`, `_clamp`, `_check_running`, `_group_digits`, `_mod_updates`, `_own_file` | true, false, true, true, true, true, true, true, "" | Uložené hry srozumitelně, nabídka cheatů a mody (1.5.7) |
| `collections_rules` / `collections_prefix` | `tag`, `playtime` / `SIA · ` | uklidit kolekce |
| `collections_auto_rules` | [] | vlastní automatická pravidla pro kolekce (1.5.3) |
| `collections_min_size` | 2 | nejmenší kolekce vestavěných pravidel (1.5.3) |
| `store_search_facts_limit` | 200 | na kolik her se ptá jedno kliknutí na „Načíst doby dohrání a ProtonDB“ v hledání v obchodě (1.9.0) |
| `proton_cache_days` | 30 | za kolik dní se ProtonDB na hru zeptat znovu (1.9.0) |
| `proton_pause_ms` | 300 | pauza mezi dvěma dotazy na ProtonDB v milisekundách (1.9.0) |
| `bundles_auto` | zapnuto | Automaticky obnovit, když je seznam příliš starý (2.1.1) |
| `bundles_cache_hours` | 24 | Příliš starý po (hodinách) (2.1.1) |
| `bundles_full_days` | 14 | Znovu projít všechna čísla po (dnech) (2.1.1) |
| `bundles_pause_ms` | 500 | Pauza mezi dotazy (ms) (2.1.1) |
| `bundles_limit` | 5000 | Zobrazených řádků nejvýše (0 = všechny, doporučeno 5000) (2.1.1) |
| `bundles_double` | obchod | Dvojklik (2.1.1) |
| `cart_max_items` | 50 | Nejvýše na jedno kliknutí (2.1.1) |
| `cart_batch` | 10 | Odesílat společně (2.1.1) |
| `cart_pause_ms` | 1000 | Pauza mezi dvěma dávkami (ms) (2.1.1) |
| `cart_confirm` | zapnuto | Nejprve zobrazit seznam s dnešními cenami (2.1.1) |
| `cart_warn_total` | 50 | Zeptat se ještě jednou nad (€, 0 = nikdy) (2.1.1) |
| `cart_unmark` | zapnuto | Poté odstranit označení (2.1.1) |
| `cart_open` | prohlížeč | Poté (2.1.1) |
| `pkgs_on` | vypnuto | Ukládat celý katalog balíčků (2.1.9) |
| `pkgs_scope` | skryté | Rozsah (2.1.9) |
| `pkgs_stream` | zapnuto | Obnovovat změněné balíčky podle seznamu změn Steamu (2.1.9) |
| `pkgs_minutes` | 5 | Dívat se do seznamu změn každých (minut) (2.1.9) |
| `pkgs_full_days` | 30 | Projít vše znovu po (dnech) (2.1.9) |
| `pkgs_recent` | 100000 | Nejnovějších čísel balíčků v krátkém běhu (2.1.9) |
| `pkgs_pause_ms` | 500 | Pauza mezi dotazy (ms) (2.1.9) |
| `pkgs_single` | vypnuto | Ukazovat v hledání sad i balíčky s jedinou hrou (2.1.9) |
| `mkt_on` | vypnuto | Uchovávat celý trh Steamu v mezipaměti (2.3.8) |
| `mkt_scope` | všechny | Co načítat (2.3.8) |
| `mkt_auto` | zapnuto | Aktualizovat automaticky (2.3.8) |
| `mkt_days` | 7 | Aktualizovat každých (dní) (2.3.8) |
| `mkt_pause` | 5 | Pauza mezi dvěma dotazy (sekund) (2.3.8) |
| `mkt_rest_minutes` | 5 | Přestávka po „příliš mnoho požadavků“ (minut, pokaždé se zdvojnásobí) (2.3.8) |
| `mkt_only` | "" | Jen tyto hry (AppID) (2.3.8) |
| `mkt_skip` | "" | Vynechat tyto hry (AppID) (2.3.8) |
| `mkt_points` | 60 | Kolik dřívějších cen uchovávat u předmětu (2.3.8) |
| `mkt_results` | 1000 | Nejvíc nálezů, které hledání ukáže (2.3.8) |
| `mkt_convert` | zapnuto | Přepočítat ceny na moji měnu (2.3.8) |
| `mh_on` | vypnuto | Načíst vývoj ceny každého předmětu (2.4.4) |
| `mh_scope` | všechny | Co načítat (2.4.4) |
| `mh_own_first` | zapnuto | Moje vlastní předměty před vším ostatním (2.4.4) |
| `mh_order` | nabídky | Co přijde první (2.4.4) |
| `mh_days` | 0 | Zeptat se Steamu na vývoj cen znovu (2.4.4) |
| `mh_keep_days` | 0 | Jak dlouhý vývoj uchovávat (2.4.4) |
| `mh_min_offers` | 0 | Jen předměty s aspoň tolika nabídkami (2.4.4) |
| `mh_min_price` | 0.0 | Jen předměty od této ceny (americké dolary) (2.4.4) |
| `mh_only` | "" | Jen tyto hry (AppID) (2.4.4) |
| `mh_skip` | "" | Vynechat tyto hry (AppID) (2.4.4) |
| `mh_pause` | 8 | Pauza mezi dvěma dotazy (sekund) (2.4.4) |
| `mh_adapt` | zapnuto | Po „příliš mnoho požadavků“ samo zpomalit (2.4.4) |
| `mh_rest_minutes` | 5 | Přestávka po „příliš mnoho požadavků“ (minut, pokaždé se zdvojnásobí) (2.4.4) |
| `mh_cap_gb` | 10 | Tento soubor smí narůst nejvýše na (GB) (2.4.4) |
| `mh_min_free_gb` | 5 | Vždy nechat na disku volno (GB) (2.4.4) |
| `swap_need` | chybí | Vyměnit karty – Dostanete (2.6.5) |
| `swap_fair` | chybí | Vyměnit karty – Druhá osoba dostane (2.6.5) |
| `swap_keep` | 1 | Vyměnit karty – Kolik kusů každé karty si necháváte (2.6.5) |
| `swap_max` | 20 | Vyměnit karty – Nejvýše tolik výměn na nabídku (0 = všechny) (2.6.5) |
| `swap_foil` | zapnuto | Vyměnit karty – Vyměňovat i lesklé karty (lesklá jen za lesklou) (2.6.5) |
| `swap_skip_full` | zapnuto | Vyměnit karty – Vynechat odznaky, které už mají nejvyšší úroveň (2.6.5) |
| `swap_keep_theirs` | 1 | Vyměnit karty – Kolik kusů každé karty si nechává druhá osoba (2.6.5) |
| `swap_max_loss` | 0.0 | Vyměnit karty – Vaše karta smí mít cenu nejvýše o tolik vyšší (0 = libovolně) (2.6.5) |
| `swap_skip_games` | – | Vyměnit karty – Přeskočit tyto hry (AppID) (2.6.5) |
| `swap_remember_days` | 3 | Vyměnit karty – Odložit karty otevřené nabídky stranou na tolik dní (0 = ne) (2.6.5) |
| `swap_most` | 50 | Vyměnit karty – Nejvýše tolik lidí na hledání (0 = všichni) (2.6.5) |
| `swap_pause` | 8 | Vyměnit karty – Pauza mezi dvěma dotazy (sekund) (2.6.5) |
| `swap_login` | vypnuto | Vyměnit karty – Číst s vaším přihlášením (ukáže i inventáře otevřené jen přátelům) (2.6.5) |
| `swap_fill` | zapnuto | Vyměnit karty – Uvést karty v odkazu na stránku výměny (2.6.5) |
| `swap_only` | vypnuto | Vyměnit karty – Vypsat jen lidi s vhodnými výměnami (2.6.5) |
| `swap_hours` | 12 | Vyměnit karty – Karty přátel platí za aktuální tolik hodin (2.6.5) |
| `swap_people` | [] | Vyměnit karty – Přidat osobu (2.6.5) |
| `swap_hidden` | [] | Vyměnit karty – Této osoby se nikdy neptat (2.6.5) |
| `buy_goal` | `set` | Koupit chybějící karty – Cíl: `set` = dokončit každou sadu jednou / `level` = do zvolené úrovně odznaku (4.0.1) |
| `buy_level` | 5 | Koupit chybějící karty – Sbírat karty do této úrovně odznaku [1–5] (3.2.7) |
| `buy_foil` | vypnuto | Koupit chybějící karty – I lesklé odznaky (drahé) (3.2.7) |
| `buy_min_have` | 1 | Koupit chybějící karty – Jen sady s alespoň tolika různými kartami (0 = i sady, které jste nezačali) [0–20] (3.2.7) |
| `buy_min_share` | 0 | Koupit chybějící karty – Jen sady hotové alespoň z tolika procent [0–100] (3.2.7) |
| `buy_min_hours` | 0 | Koupit chybějící karty – Jen hry s alespoň tolika hodinami [0–100000] (3.2.7) |
| `buy_max_sets` | 10 | Koupit chybějící karty – Tolik sad najednou (0 = všechny) [0–500] (3.2.7) |
| `buy_order` | `fewest` | Koupit chybějící karty – Které sady přijdou první: `fewest` = nejméně chybějících karet / `cheap` = nejlevnější / `played` = nejvíce hrané první / `name` = podle názvu (3.2.7) |
| `buy_max_card` | 0 | Koupit chybějící karty – Vynechat sady s kartou dražší než (0 = bez omezení) [0–1000] (3.2.7) |
| `buy_max_set` | 0 | Koupit chybějící karty – Vynechat sady, které celkem stojí víc než (0 = bez omezení) [0–10000] (3.2.7) |
| `buy_budget` | 0 | Koupit chybějící karty – Nepřekročit najednou tuto částku (0 = bez omezení) [0–100000] (3.2.7) |
| `buy_skip_drops` | vypnuto | Koupit chybějící karty – Vynechat hry, ze kterých karty ještě padají zdarma (3.2.7) |
| `buy_skip_games` | – | Koupit chybějící karty – Přeskočit tyto hry (AppID) (3.2.7) |
| `buy_again_days` | 1 | Koupit chybějící karty – Po otevření na Steamu sadu znovu nenabízet tolik dní [0–60] (3.2.7) |
| `buy_per_page` | 15 | Koupit chybějící karty – Různých karet na jedné stránce Steamu [1–100] (3.2.7) |
| `buy_open` | zapnuto | Koupit chybějící karty – Při otevření stránky načíst, co je příliš staré (3.2.7) |
| `buy_pause` | 3 | Koupit chybějící karty – Pauza mezi dvěma dotazy (sekund) [1–60] (3.2.7) |
| `buy_hours` | 6 | Koupit chybějící karty – Karty a ceny platí za aktuální tolik hodin [1–720] (3.2.7) |
| `buy_all` | zapnuto | Koupit chybějící karty – Postupně načítat na pozadí ceny všech odpovídajících sad (3.9.8) |
| `buy_all_pause` | 8 | Koupit chybějící karty – Pauza mezi dvěma dotazy na pozadí (sekund) [3–120] (3.9.8) |
| `buy_all_days` | 7 | Koupit chybějící karty – Načíst ceny na pozadí znovu po tolika dnech [1–90] (3.9.8) |
| `fc_by` | `total` | Porovnat s přáteli – Pořadí podle: `total` = všech hodin / `recent` = posledních dvou týdnů (3.1.2) |
| `fc_view` | `friends` | Porovnat s přáteli – Nejprve zobrazit: `friends` = Přátelé / `together` = Jeden přítel / `games` = Hra po hře (3.1.2) |
| `fc_open` | zapnuto | Porovnat s přáteli – Při otevření stránky načíst, co je příliš staré (3.1.2) |
| `fc_free` | zapnuto | Porovnat s přáteli – Počítat hry zdarma, které se hrály (3.1.2) |
| `fc_private` | zapnuto | Porovnat s přáteli – Uvádět i přátele bez viditelných hodin (3.1.2) |
| `fc_played` | vypnuto | Porovnat s přáteli – Jen hry, které jste oba hráli (3.1.2) |
| `fc_min_hours` | 0 | Porovnat s přáteli – Hry: jen od tolika hodin (0 = všechny) [0–10000] (3.1.2) |
| `fc_skip_games` | – | Porovnat s přáteli – Přeskočit tyto hry (AppID) (3.1.2) |
| `fc_most` | 0 | Porovnat s přáteli – Nejvýše tolik přátel najednou (0 = všichni) [0–2000] (3.1.2) |
| `fc_pause` | 1 | Porovnat s přáteli – Pauza mezi dvěma dotazy (sekund) [0–60] (3.1.2) |
| `fc_hours` | 24 | Porovnat s přáteli – Hodiny přátel platí za aktuální tolik hodin [1–720] (3.1.2) |
| `fc_hidden` | [] | Porovnat s přáteli – Této osoby se nikdy neptat (3.1.2) |
| `ng_kind` | `any` | Herní večer – Co umí: `any` = Všechny hry pro více hráčů / `online` = Online / `coop` = Společně (kooperace) / `versus` = Proti sobě / `couch` = Na jednom gauči / `lan` = V místní síti (3.6.7) |
| `ng_show` | `any` | Herní večer – Kdo ji má: `any` = Vše, co jde / `all` = Mají ji všichni / `share` = Stačí jedna kopie / `buy` = Někomu chybí (3.6.7) |
| `ng_sort` | `played` | Herní večer – Pořadí: `played` = Nejvíce společných hodin / `fresh` = Sotva hrané první / `liked` = Nejlepší recenze první / `name` = Podle názvu / `price` = Nejlevnější první (3.6.7) |
| `ng_played` | `any` | Herní večer – Dosud hráno: `any` = Nové i známé / `new` = Pro všechny nová / `known` = Všichni ji znají (3.6.7) |
| `ng_missing` | 1 | Herní večer – Navrhnout koupi, když hru nemá nejvýše tolik lidí (0 = nikdy) [0–10] (3.6.7) |
| `ng_price` | 0 | Herní večer – Navrhovat koupi do této ceny na osobu (0 = jakákoli cena) [0–500] (3.6.7) |
| `ng_reviews` | 0 | Herní večer – Recenze: aspoň tolik procent kladných (0 = libovolně) [0–100] (3.6.7) |
| `ng_share` | zapnuto | Herní večer – Počítat hry s Remote Play Together, kde stačí jedna kopie (3.6.7) |
| `ng_free` | zapnuto | Herní večer – Zobrazit hry zdarma, které si někdo ještě musí přidat (3.6.7) |
| `ng_most` | 2000 | Herní večer – Zeptat se obchodu nejvýše na tolik her [100–20000] (3.6.7) |
| `ng_open` | zapnuto | Herní večer – Chybějící údaje načíst hned, jak se skupina změní (3.6.7) |
| `ng_names` | zapnuto | Herní večer – Ve zkopírovaném textu uvést, kdo hru nemá (3.6.7) |
| `ng_skip` | – | Herní večer – Přeskočit tyto hry (AppID) (3.6.7) |
| `ng_hours` | 24 | Herní večer – Co řekl obchod, platí tolik hodin [1–168] (3.6.7) |
| `fa_by` | `unlocked` | Porovnat achievementy – Pořadí podle: `unlocked` = odemčené achievementy / `perfect` = hry na 100 % / `average` = průměrné dokončení (3.2.6) |
| `fa_view` | `friends` | Porovnat achievementy – Nejprve zobrazit: `friends` = Přátelé / `together` = Jeden přítel / `games` = Hra po hře (3.2.6) |
| `fa_show` | `all` | Porovnat achievementy – U jednoho přítele zobrazit: `all` = všechny hry / `theirs` = víc má přítel / `mine` = máte víc vy (3.2.6) |
| `fa_open` | zapnuto | Porovnat achievementy – Při otevření stránky načíst, co je příliš staré (3.2.6) |
| `fa_secret` | vypnuto | Porovnat achievementy – Zobrazit text skrytých achievementů (3.2.6) |
| `fa_started` | vypnuto | Porovnat achievementy – Jen hry, které jste oba začali (3.2.6) |
| `fa_min_total` | 0 | Porovnat achievementy – Hry: jen od tolika achievementů (0 = všechny) [0–5000] (3.2.6) |
| `fa_unplayed` | vypnuto | Porovnat achievementy – Ptát se i na hry bez herní doby (více dotazů na Steam) (3.2.6) |
| `fa_most` | 0 | Porovnat achievementy – Nejvýše tolik přátel najednou (0 = všichni) [0–2000] (3.2.6) |
| `fa_pause` | 1 | Porovnat achievementy – Pauza mezi dvěma dotazy (sekund) [0–60] (3.2.6) |
| `fa_single` | 50 | Porovnat achievementy – Když Steam odpovídá jen hru po hře: ptát se nejvýše na tolik her na přítele (0 = žádné) [0–500] (3.2.6) |
| `fa_hours` | 72 | Porovnat achievementy – Achievementy přátel platí za aktuální tolik hodin [1–720] (3.2.6) |
| `boom_timer_seconds` | 120 | Režim sebezničení – Bezpečnostní odpočet (sekundy, nejméně 120) (2.6.6) |
| `boom_what` | `idle` | Režim sebezničení – Druh sebezničení. „Doopravdy“ znamená: Steam spustí hru, jako byste klikli na Hrát. Programy, nástroje a hry, které ještě potřebují aktualizaci, zůstanou stranou, stejně jako všechno, co nepustí ochrany. Hry, které běží přes jiný launcher, budete možná muset zavřít sami. `idle` = Idluje se celá knihovna / `real` = Všechny nainstalované hry doopravdy / `both` = Obojí: nainstalované doopravdy, zbytek idluje (3.0.2) |
| `boom_phone` | vypnuto | Režim sebezničení – Telefony smějí tento režim spustit. Vypnuto (doporučeno): nespustí ho žádný telefon, ani telefon správce. Zastavit lze vždy. Tento přepínač lze změnit jen tady na PC. (3.0.2) |
| `boom_real_pause` | 5.0 | Režim sebezničení – Skutečné hry: pauza mezi dvěma (sekundy) (3.0.2) |
| `boom_real_max` | 0 | Režim sebezničení – Skutečné hry: nejvýše (0 = všechny) (3.0.2) |
| `boom_real_grace` | 10 | Režim sebezničení – Skutečné hry: čas na samostatné zavření (sekundy) (3.0.2) |
| `boom_kinds` | game, free, app, tool, extra, family | Režim sebezničení – Co se spustí (2.6.6) |
| `boom_excluded` | vypnuto | Režim sebezničení – Spustit i vyloučené hry (2.6.6) |
| `boom_wave` | 10 | Režim sebezničení – Her v jedné vlně (2.6.6) |
| `boom_wave_pause` | 1.0 | Režim sebezničení – Pauza mezi dvěma vlnami (sekundy) (2.6.6) |
| `boom_minutes` | 0 | Režim sebezničení – Ukončit po (minutách, 0 = dokud to nezastavím) (2.6.6) |
| `boom_min_free_mb` | 0 | Režim sebezničení – Nouzová brzda: ukončit pod (MB volné paměti, 0 = vypnuto) (2.6.6) |
| `boom_low_priority` | zapnuto | Režim sebezničení – Přenechat procesor nejprve Windows a protokolu (2.6.6) |
| `boom_resume` | zapnuto | Režim sebezničení – Poté pokračovat v tom, co běželo předtím (2.6.6) |
| `boom_backup` | zapnuto | Režim sebezničení – Před spuštěním zálohovat nastavení a databáze (2.6.6) |
| `boom_beat_seconds` | 1.0 | Režim sebezničení – Protokol o pádu: zaznamenat stav každých (sekund) (2.6.6) |
| `boom_keep_logs` | 10 | Režim sebezničení – Kolik protokolů o pádu ponechat (2.6.6) |
| `mw_on` | zapnuto | Cenový alarm – Kontrolovat ceny sledovaných předmětů (doporučeno) (2.6.1) |
| `mw_minutes` | 30 | Cenový alarm – Kontrolovat každých … minut (2.6.1) |
| `mw_desktop` | zapnuto | Cenový alarm – Zpráva na tomto PC (2.6.1) |
| `mw_phone` | zapnuto | Cenový alarm – Zpráva na telefonu (2.6.1) |
| `mw_quiet` | vypnuto | Cenový alarm – Klidové hodiny: v této době žádný alarm (2.6.1) |
| `mw_quiet_from` | 22 | Cenový alarm – Klid od (hodina) (2.6.1) |
| `mw_quiet_to` | 8 | Cenový alarm – Klid do (hodina) (2.6.1) |
| `mw_quiet_do` | později | Cenový alarm – Alarmy z klidových hodin (2.6.1) |
| `mw_new_drop` | 10 | Cenový alarm – Upozornit, když klesne o … % (0 = ne) (2.6.1) |
| `mw_new_rise` | 0 | Cenový alarm – Upozornit, když stoupne o … % (0 = ne) (2.6.1) |
| `mw_new_days` | 7 | Cenový alarm – Změna se počítá během (2.6.1) |
| `mw_new_once` | vypnuto | Cenový alarm – Ozvat se jen jednou, pak vypnout (2.6.1) |
| `mw_source` | nejnižší | Cenový alarm – Která cena platí (2.6.1) |
| `mw_confirm` | 1 | Cenový alarm – Ozvat se až po tolika kontrolách za sebou (2.6.1) |
| `mw_rearm` | 3 | Cenový alarm – Ozvat se znovu, až se cena vrátí o … % (2.6.1) |
| `mw_more` | 10 | Cenový alarm – Ozvat se znovu, když se cena pohne o dalších … % (0 = ne) (2.6.1) |
| `mw_repeat_hours` | 0 | Cenový alarm – Připomínat každých … hodin, dokud to trvá (0 = ne) (2.6.1) |
| `mw_min_sold` | 0 | Cenový alarm – Ozvat se, jen když se za 24 hodin prodalo aspoň (2.6.1) |
| `mw_pause` | 8 | Cenový alarm – Pauza mezi dvěma dotazy (sekund) (2.6.1) |
| `mw_adapt` | zapnuto | Cenový alarm – Po „příliš mnoho požadavků“ samo zpomalit (2.6.1) |
| `mw_rest_minutes` | 5 | Cenový alarm – Přestávka po „příliš mnoho požadavků“ (minut, pokaždé se zdvojnásobí) (2.6.1) |
| `mw_log_most` | 200 | Cenový alarm – Kolik minulých alarmů uchovávat (2.6.1) |
| `cleanup_steam_leftovers` | zapnuto | Zbytky po Steamu |

## Ovládání z telefonu
| Klíč | Výchozí | Význam |
|---|---|---|
| `remote_enabled` | vypnuto | zap./vyp |
| `remote_port` | 8765 | port |
| `remote_address` (2.2.3) | – | Adresa v QR kódu; prázdné = první (domácí síť) |
| `remote_tls` | zapnuto | šifrování |
| `remote_cert_renew` / `remote_cert_every` / `remote_cert_unit` | `start` / 30 / `days` | obnova certifikátu |
| `remote_relay` (2.1.6) | vypnuto | Doma i na cestách |
| `remote_relay_url` | – | Adresa schránky |
| `remote_relay_access` / `remote_relay_key` | – | Oba klíče schránky, uložené šifrovaně |
| `remote_relay_actions` | zapnuto | Ovládání i na cestách (vypnuto: jen se dívat) |
| `remote_relay_login` | zapnuto | Přihlášení ke Steamu i na cestách |
| `remote_relay_log` | zapnuto | Ukazovat protokol i na cestách |
| `remote_phones` (2.5.7) | – | Spárované telefony s jejich klíči a právy, uložené šifrovaně |
| `remote_new_role` | `control` | Práva nově spárovaných telefonů (`read`, `control`) |
| `remote_relay_admin` | zapnuto | Telefony správců smějí spravovat telefony i na cestách |
| `remote_control_login` | zapnuto | I telefony s právem „Ovládat“ se smějí přihlásit ke Steamu |
| `remote_control_settings` (2.9.8) | zapnuto | Telefony s právem „Ovládat“ smějí měnit nastavení programu. Stránky o přístupu, přihlášeních a jiných službách vždy vyžadují telefon správce. |
| `remote_sync_phones` (3.1.5) | zapnuto | Spárované telefony, které smějí měnit nastavení, sdílejí nastavení tohoto PC |
| `remote_friends` (3.2.1) | `all` | Telefony smějí vidět porovnání s přáteli: `all` = Všechny spárované telefony / `control` = Jen telefony s právem „Ovládat“ nebo „Správce“ / `admin` = Jen telefony správců / `off` = Žádný telefon, jen toto PC. Jména a hodiny vašich přátel pak jdou z tohoto PC do telefonu, vždy šifrovaným spojením. Telefon si z toho nic neukládá. |
| `remote_friend_achievements` (3.2.6) | `same` | Telefony smějí vidět porovnání achievementů: `same` = Stejně jako u hodin / `all` = Všechny spárované telefony / `control` = Jen telefony s právem „Ovládat“ nebo „Správce“ / `admin` = Jen telefony správců / `off` = Žádný telefon, jen toto PC. Jména vašich přátel a jejich achievementy pak jdou z tohoto PC do telefonu, vždy šifrovaným spojením. Steam obojí stejně ukazuje každému a telefon si z toho nic neukládá. |
| `remote_night` (3.6.7) | `same` | Telefony smějí vidět herní večer: `same` = Stejně jako u hodin / `all` = Všechny spárované telefony / `control` = Jen telefony s právem „Ovládat“ nebo „Správce“ / `admin` = Jen telefony správců / `off` = Žádný telefon, jen toto PC. Jména vašich přátel a to, které hry mají, pak jdou z tohoto PC do telefonu, vždy šifrovaným spojením. Steam obojí stejně ukazuje každému a telefon si z toho nic neukládá. |
| `remote_paid` (3.3.0) | `admin` | Které telefony smějí vidět zaplacené ceny: `all` = Všechny spárované telefony / `control` = Jen telefony s právem „Ovládat“ nebo „Správce“ / `admin` = Jen telefony správců / `off` = Žádný telefon, jen toto PC. Co jste koupili a kolik to stálo, pak jde z tohoto PC do těchto telefonů, jen šifrovaným spojením. Žádné platební údaje se nečtou ani neposílají. |
| `remote_wishes` (3.3.3) | `all` | Které telefony smějí vidět seznam přání: `all` = Všechny spárované telefony / `control` = Jen telefony s právem „Ovládat“ nebo „Správce“ / `admin` = Jen telefony správců / `off` = Žádný telefon, jen toto PC. Seznam, jeho ceny a vaše přání pak jdou z tohoto PC do těchto telefonů, jen šifrovaným spojením. Změnit přání smí jen telefon, který smí ovládat. |
| `remote_saves` (3.3.4) | `all` | Které telefony smějí vidět zálohy uložených her: `all` = Všechny spárované telefony / `control` = Jen telefony s právem „Ovládat“ nebo „Správce“ / `admin` = Jen telefony správců / `off` = Žádný telefon, jen toto PC. Do těchto telefonů jdou jen názvy her a datum a velikost záloh, nikdy soubor. Telefon, který smí ovládat, může zálohu i spustit. |
| `remote_level` (3.3.5) | `all` | Které telefony smějí vidět úroveň na Steamu: `all` = Všechny spárované telefony / `control` = Jen telefony s právem „Ovládat“ nebo „Správce“ / `admin` = Jen telefony správců / `off` = Žádný telefon, jen toto PC. Do těchto telefonů jde vaše úroveň, vaše XP a odznaky nejlevnější cesty. Telefon, který smí ovládat, může PC také nechat zeptat se Steamu znovu. |
| `remote_steam_check` (3.3.7) | `all` | Telefony smějí vidět kontrolu Steamu: `all` = Všechny spárované telefony / `control` = Jen telefony s právem „Ovládat“ nebo „Správce“ / `admin` = Jen telefony správců / `off` = Žádný telefon, jen toto PC. Stránka ukazuje jen to, které odpovědi jsou podle očekávání, nikdy co v nich stojí. |
| `remote_shots` (3.3.8) | `all` | Které telefony smějí vidět, kolik screenshotů je: `all` = Všechny spárované telefony / `control` = Jen telefony s právem „Ovládat“ nebo „Správce“ / `admin` = Jen telefony správců / `off` = Žádný telefon, jen toto PC. Do těchto telefonů jdou jen názvy her, počty, data a velikosti. Telefon, který smí ovládat, může také nechat zkopírovat nové obrázky. |
| `remote_shot_pics` (3.3.8) | `off` | Které telefony smějí vidět malé obrázky screenshotů: `all` = Všechny spárované telefony / `control` = Jen telefony s právem „Ovládat“ nebo „Správce“ / `admin` = Jen telefony správců / `off` = Žádný telefon, jen toto PC. Vypnuto, dokud to nezapnete, protože screenshoty mohou ukazovat chaty nebo jména. Posílá se jen malý náhled ze Steamu, široký asi 200 pixelů, šifrovaným spojením a jen když v aplikaci otevřete hru. Telefon si ho neukládá. |
| `remote_room` (3.4.0) | `all` | Kdo vidí disky a nainstalované hry: `all` = Všechny spárované telefony / `control` = Jen telefony s právem „Ovládat“ nebo „Správce“ / `admin` = Jen telefony správců / `off` = Žádný telefon, jen toto PC. Telefon dostane krátký název každého disku, jeho volné místo a u každé hry název, velikost, vlastní hodiny, poslední hraní a stáří zálohy uložené hry. Žádné složky. Z telefonu nelze nic odinstalovat. |
| `remote_diary` (3.4.1) | `all` | Kdo vidí herní deník: `all` = Všechny spárované telefony / `control` = Jen telefony s právem „Ovládat“ nebo „Správce“ / `admin` = Jen telefony správců / `off` = Žádný telefon, jen toto PC. Telefon dostane, kdy jste hráli kterou hru a jak dlouho, a skutečné hodiny vaší knihovny. Z telefonu nelze nic měnit ani mazat. |
| `remote_trophies` (3.4.3) | `all` | Vitrína trofejí v telefonech: `all` = Všechny spárované telefony / `control` = Jen telefony s právem „Ovládat“ nebo „Správce“ / `admin` = Jen telefony správců / `off` = Žádný telefon, jen toto PC. Telefon dostane názvy vašich nejvzácnějších achievementů s jejich hrami, body a součty. Skryté hry zůstanou stranou. |
| `remote_pile` (3.4.4) | `all` | Kdo vidí hromadu hanby: `all` = Všechny spárované telefony / `control` = Jen telefony s právem „Ovládat“ nebo „Správce“ / `admin` = Jen telefony správců / `off` = Žádný telefon, jen toto PC. Telefon dostane názvy vašich her s jejich stavem, vaše vlastní hodiny, dobu dohrání a kdy jste naposledy opravdu hráli. Může také nastavit stav hry. |
| `remote_gone` (3.4.7) | `all` | Neprodávané hry v telefonech: `all` = Všechny spárované telefony / `control` = Jen telefony s právem „Ovládat“ nebo „Správce“ / `admin` = Jen telefony správců / `off` = Žádný telefon, jen toto PC. Telefon dostane názvy těchto her, odkdy jsou pryč a vaše hodiny v nich, na přání i ty z vašeho seznamu přání. Skryté hry zůstanou stranou. |
| `remote_addons` (3.4.9) | `all` | DLC vašich her na telefonech: `all` = Všechny spárované telefony / `control` = Jen telefony s právem „Ovládat“ nebo „Správce“ / `admin` = Jen telefony správců / `off` = Žádný telefon, jen toto PC. Telefon dostane názvy a ceny chybějících DLC a kolik DLC ke každé hře máte. Skryté hry zůstanou stranou. |
| `remote_launch` (3.5.0) | `control` | Možnosti spuštění v telefonech: `all` = Všechny spárované telefony / `control` = Jen telefony s právem „Ovládat“ nebo „Správce“ / `admin` = Jen telefony správců / `off` = Žádný telefon, jen toto PC. Jen ke čtení: možnosti spuštění dokážou spustit jakýkoli program, proto se mění jen na PC. Hesla a klíče v nich jsou začerněné, skryté hry zůstanou stranou. |
| `remote_players` (3.5.2) | `all` | Počty hráčů v telefonech: `all` = Všechny spárované telefony / `control` = Jen telefony s právem „Ovládat“ nebo „Správce“ / `admin` = Jen telefony správců / `off` = Žádný telefon, jen toto PC. Telefon dostane názvy vašich her, kolik lidí je hraje a vaše vlastní hodiny. Skryté hry zůstanou stranou. |
| `remote_cloud` (3.5.3) | `all` | Cloud Steamu na telefonech: `all` = Všechny spárované telefony / `control` = Jen telefony s právem „Ovládat“ nebo „Správce“ / `admin` = Jen telefony správců / `off` = Žádný telefon, jen toto PC. Telefony vidí hry s počtem a velikostí jejich souborů, nikdy názvy souborů ani obsah. Kopie jdou vždy na PC. Skryté hry zůstanou stranou. |
| `remote_jotter` (3.5.5) | `control` | Poznámky ke hrám v telefonech: `all` = Všechny spárované telefony / `control` = Jen telefony s právem „Ovládat“ nebo „Správce“ / `admin` = Jen telefony správců / `off` = Žádný telefon, jen toto PC. Telefon dostane vše, co jste napsali, vaše hodnocení, stavy a vaše hodiny, vždy šifrovaně. Nic z toho si nenechává. Telefony, které smějí ovládat, mohou i psát. Skryté hry zůstanou stranou. |
| `remote_shops` (3.5.6) | `all` | Hry z jiných obchodů v telefonech: `all` = Všechny spárované telefony / `control` = Jen telefony s právem „Ovládat“ nebo „Správce“ / `admin` = Jen telefony správců / `off` = Žádný telefon, jen toto PC. Telefon dostane názvy, obchody, jestli je hra nainstalovaná, vaše hodiny a shodu se Steamem. Nikdy nedostane složku. Skryté hry zůstanou stranou. |
| `remote_companions` (3.5.8) | `control` | Programy ke hrám na telefonech: `all` = Všechny spárované telefony / `control` = Jen telefony s právem „Ovládat“ nebo „Správce“ / `admin` = Jen telefony správců / `off` = Žádný telefon, jen toto PC. Telefon vidí názvy programů, jestli jsou otevřené a co se stalo naposledy, nikdy soubor ani složku. Telefony, které smějí ovládat, mohou program zapnout nebo vypnout. Nemohou žádný přidat ani spustit. |
| `remote_mods` (3.5.9) | `all` | Mody z Workshopu v telefonech: `all` = Všechny spárované telefony / `control` = Jen telefony s právem „Ovládat“ nebo „Správce“ / `admin` = Jen telefony správců / `off` = Žádný telefon, jen toto PC. Telefony vidí mody s jejich stavem a velikostí, nikdy složku tohoto PC. Kopie vždy skončí na PC. Skryté hry zůstanou skryté. |
| `remote_downloads` (3.4.6) | `all` | Kdo vidí stahování Steamu: `all` = Všechny spárované telefony / `control` = Jen telefony s právem „Ovládat“ nebo „Správce“ / `admin` = Jen telefony správců / `off` = Žádný telefon, jen toto PC. Telefon dostane názvy a velikosti toho, co Steam stahuje a stáhl, rychlost a jestli idlování uvolňuje místo. Žádné složky. Telefon, který smí ovládat, může nechat idlování uvolnit místo nebo pokračovat. |
| `remote_read_log` | zapnuto | Telefony s právem „Jen se dívat“ smějí vidět protokol |
| `remote_phone_note` | zapnuto | Zpráva na tomto PC, když se spáruje telefon |
| `remote_away_days` | 0 | Odhlásit telefony neviděné tolik dní (0 = nikdy) |
| `remote_patch_show` (2.9.4) | zapnuto | Ukazovat u telefonů s Androidem datum aktualizace zabezpečení |
| `remote_patch_days` | 90 | Označit aktualizace zabezpečení starší než tolik dní (0 = nikdy) |
| `remote_relay_pair` (2.7.2) | zapnuto | Párovat nové telefony přes schránku |
| `remote_invite_minutes` | 10 | Párování odkudkoli: minut do vypršení QR kódu |
| `remote_invite_phones` | 1 | Párování odkudkoli: kolik telefonů pustí jeden QR kód |
| `chat_on` (2.5.8) | zapnuto | Messenger mezi tímto PC a telefony |
| `chat_between` | zapnuto | Telefony si smějí psát navzájem |
| `chat_read_only` | zapnuto | Telefony, které se smějí jen dívat, smějí psát |
| `chat_road` | zapnuto | I na cestách, přes vaši schránku Cloudflare |
| `chat_receipts` | zapnuto | Říkat ostatním, co jsem přečetl(a) |
| `chat_sound` | zapnuto | Zvuk při nových zprávách |
| `chat_secret` | vypnuto | Zakrývat nové zprávy (přísně tajné) |
| `chat_enter` | zapnuto | Enter odesílá, Shift + Enter udělá nový řádek |
| `chat_note` | `name` | Upozornění na nové zprávy (`off`, `some`, `name`, `full`) |
| `chat_burn` | 0 | Nové zprávy se po přečtení samy zničí (`0`, `10`, `60`, `3600`, `86400`) |
| `chat_keep_days` | 0 | Mazat zprávy na tomto zařízení po (`0`, `1`, `7`, `30`, `90`, `365`) |
| `chat_days` | 14 | Nedoručené zprávy čekají (`1`, `7`, `14`, `30`) |
| `chat_key_days` | 7 | Nový klíč k dopisům po (`1`, `7`, `30`) |
| `chat_sync_what` (2.9.5) | `note, receipts, secret, burn, keep, keys, groups` | Stejná nastavení na všech zařízeních: Sdílené z messengeru (`note` = Upozornění na nové zprávy, `receipts` = Říkat ostatním, co jsem přečetl(a), `secret` = Zakrývat nové zprávy (přísně tajné), `burn` = Nové zprávy se po přečtení samy zničí, `keep` = Mazat zprávy na tomto zařízení po, `keys` = Nový klíč k dopisům po, `groups` = Měnit skupiny z každého zařízení) |
| `chat_sync_more` (2.9.7) | `news_others, news_tests, net_ask, update_told, update_back` | Stejná nastavení na všech zařízeních: Sdílené z ostatních nastavení (`news_others` = `update_log_others`, `news_tests` = `update_log_tests`, `net_ask` = `net_public_ip`, `update_told` = `update_tell_after`, `update_back` = `update_back_updates`) |
| `ping_keep` (2.3.3) | zapnuto | Vést historii pingů |
| `ping_keep_days` | 365 | Uchovávat měření odezvy po (dnech). 0 = navždy. Uchovává se nejvýše 4000 nejnovějších měření. |
| `nb_way` (2.9.6) | `calm` | Kdy má zpráva přijít? `calm` = Souhrnně, jakmile nic nového nepřibývá (doporučeno), `every` = Souhrnně, v pevném intervalu, `daily` = Souhrnně, jednou denně, `each` = Hned, každá zvlášť (hodně zpráv) |
| `nb_kinds` | `free, game` | Co se spojuje: `free` = Přidány nové balíčky zdarma, `game` = Hra dosáhla cíle, `other` = Vše ostatní (události Steamu, ceny, výpadek internetu …) |
| `nb_quiet_minutes` / `nb_max_minutes` | 5 / 60 | Nic nového po dobu (minut) / Ale nečekat déle než (minut) |
| `nb_every_minutes` / `nb_hour` | 60 / 18 | Interval (minuty) / V kolik hodin (0–23) |
| `nb_names` | 5 | Jmenovat tolik balíčků nebo her (0 = jen počet) |
| `nb_ver_way` (4.0.2) | `pace` | Nové verze tohoto programu: `pace` = První hned, další dohromady (doporučeno), `daily` = Souhrnně, jednou denně, `each` = Hned, každá zvlášť (hodně zpráv) |
| `nb_ver_hours` / `nb_ver_hour` | 6 / 18 | Další zpráva nejdříve za (hodiny) / V kolik hodin (0–23) |
| `push_enabled` (1.8.8) | vypnuto | Posílat zprávy do telefonu |
| `push_tell` | `game, finished, stopped, standby, free, notice, offline` | Co hlásit: `game` = Hra dosáhla cíle, `finished` = Všechno hotové, `stopped` = Zastaveno, i když ještě něco zbývá, `standby` = Čeká na nové hry, `free` = Přidány nové balíčky zdarma, `notice` = Události Steamu (slevy, samolepky, termíny), `offline` = Alarm: PC už není dosažitelné, `started` = Něco se spustilo |
| `push_topic` | – | Soukromý kanál (držte ho v tajnosti jako heslo) |
| `push_server` / `push_token` | `https://ntfy.sh` / – | server ntfy / Přístupový token (volitelný) |
| `push_offline_minutes` / `push_offline_running` | 30 / zapnuto | Alarm odpojení po (minutách) / Alarm odpojení, jen když něco běží |
| `push_names` / `push_pc_name` | zapnuto / vypnuto | Uvádět názvy her / Uvádět název tohoto PC |
| `push_collect_minutes` | 5 | Sbírat dokončené hry po dobu (minut, 0 = hlásit hned) |
| `push_priority` | 3 | Důležitost (1 = bez zvuku, 5 = naléhavé) |
| `push_quiet` / `push_quiet_from` / `push_quiet_to` | vypnuto / 22 / 8 | Klidové hodiny: přijít bez zvuku / Klid od (hodina) / Klid do (hodina) |
| `push_alarm_loud` | vypnuto | Alarm odpojení smí zazvonit i tehdy |
| `push_day_max` | 100 | Nejvýše tolik zpráv za den |
| `push_click` | zapnuto | Klepnutí na zprávu otevře naši aplikaci v telefonu |
| `out_discord_on` / `out_telegram_on` / `out_home_on` / `out_web_on` | vypnuto | Novinky na Discord, Telegram a dál – Posílat novinky sem (2.6.0) |
| `out_discord_tell` / `out_telegram_tell` / `out_home_tell` / `out_web_tell` | `game, finished, stopped, standby, free, event, check, limit, net, morning, price, giveaway, release, news, power, paid, cards, wish, saves, level, steam, shots, room, diary, trophy, pile, download, gone, addon, players, cloud, mods, shops` | Co hlásit: `game` = Hra dosáhla cíle, `finished` = Všechno hotové, `stopped` = Zastaveno, i když ještě něco zbývá, `standby` = Čeká na nové hry, `free` = Přidány nové balíčky zdarma, `event` = Události Steamu (slevy, samolepky, termíny), `check` = Nástražný drát: hlídání herní doby, `limit` = Všechna místa Steamu jsou obsazená, `net` = Výpadek internetu, `morning` = Ranní zpráva, `price` = Cenový alarm, `giveaway` = Hry zdarma v jiných obchodech, `release` = Kalendář vydání, `news` = Novinky o vašich hrách, `power` = Spánek PC, `started` = Něco se spustilo, `paid` = Zaplacené ceny (3.3.0), `cards` = Hlídač karet (3.3.1), `wish` = Seznam přání a hlášení slev (3.3.3), `saves` = Zálohovat uložené hry automaticky (3.3.4), `level` = Úroveň na Steamu (3.3.5), `steam` = Kontrola Steamu (3.3.7), `shots` = Kopírovat screenshoty automaticky (3.3.8), `room` = Uvolnit místo na plných discích (3.4.0), `diary` = Herní deník (3.4.1), `trophy` = Vitrína trofejí (3.4.3), `pile` = Hromada hanby (3.4.4), `download` = Stahování Steamu (3.4.6), `gone` = Už se neprodává (3.4.7), `addon` = DLC vašich her (3.4.9), `players` = Počty hráčů (3.5.2), `cloud` = Uložené hry v cloudu Steamu (3.5.3), `mods` = Mody z Workshopu (3.5.9), `shops` = Hry z jiných obchodů (3.5.6) |
| `out_discord_names` / `out_telegram_names` / `out_home_names` / `out_web_names` | zapnuto | Uvádět názvy her |
| `out_discord_silent` / `out_telegram_silent` / `out_home_silent` / `out_web_silent` | vypnuto | Doručovat vždy bez zvuku |
| `out_discord_url` / `out_discord_card` | – / zapnuto | Discord: URL webhooku (držte v tajnosti) / Jako barevná karta místo prostého textu |
| `out_telegram_token` / `out_telegram_chat` / `out_telegram_topic` | – / – / 0 | Telegram: Token vašeho bota / Číslo chatu nebo @kanál / Téma skupiny (číslo, 0 = žádné) |
| `out_home_way` | `panel` | Home Assistant: Přijde jako: `panel` = Oznámení v Home Assistantu, `notify` = Zpráva na zařízení (notify), `event` = Událost pro automatizace, `webhook` = Webhook (bez tokenu) |
| `out_home_url` / `out_home_token` / `out_home_service` / `out_home_hook` | – | Adresa Home Assistantu / Dlouhodobý přístupový token / Služba, například mobile_app_my_phone / ID webhooku (držte v tajnosti) |
| `out_web_url` / `out_web_token` | – | Vlastní adresa (webhook): Adresa (https://…) / Přístupový token (volitelný, posílá se jako Bearer) |
| `out_web_form` | `json` | Formát: `json` = JSON se všemi podrobnostmi, `slack` = Slack (i Mattermost, Rocket.Chat), `text` = Prostý text |
| `out_home_alive` / `out_web_alive` | 0 | Známka života každých (minut, 0 = žádná) |
| `out_quiet` / `out_quiet_from` / `out_quiet_to` | vypnuto / 22 / 8 | Klidové hodiny: přijít bez zvuku / Klid od (hodina) / Klid do (hodina) |
| `out_collect_minutes` / `out_pc_name` / `out_day_max` | 5 / vypnuto / 200 | Sbírat dokončené hry po dobu (minut, 0 = hlásit hned) / Uvádět název tohoto PC / Nejvýše tolik zpráv za den |
| `phone_login` (2.0.3) | zapnuto | Přihlášení ke Steamu telefonem: Povolit přihlášení telefonem |
| `phone_login_keep` | zapnuto | Uchovat toto přihlášení šifrovaně a samo ho obnovovat |
| `phone_login_notify` | zapnuto | Dát telefonu vědět, když je potřeba přihlášení |
| `phone_login_screen` | zapnuto | Ukázat QR kód na obrazovce PC |
| `phone_login_warn` | zapnuto | Včas upozornit, když se přihlášení už nedokáže samo obnovit |
| `phone_login_minutes` | 5 | Čekat na schválení (minuty) (1–30) |
| `phone_login_name` | – | Jméno, které Steam pro toto PC ukáže (prázdné = automaticky) |
| `morning_enabled` (1.9.6) | zapnuto | Ranní zpráva: Posílat zprávu |
| `morning_hour` / `morning_minute` | 8 / 0 | Hodina (0–23) / Minuta (0–59) |
| `morning_days` | [0,1,2,3,4,5,6] | V tyto dny |
| `morning_late_hours` | 6 | PC bylo vypnuté: poslat ji ještě nejvýše tolik hodin později (0 = jen včas) |
| `morning_parts` | `hours, games, free, ach, errors, now, total, joke` | Co v ní je: `hours` = Odehráno (h), `games` = Hry s nejvíce hodinami, `free` = Nové hry zdarma, `ach` = Nové achievementy, `errors` = Chyby, `now` = Co právě běží, `total` = Celková herní doba, `joke` = Průpovídka na závěr |
| `morning_top` | 3 | Názvů na řádek nejvýše |
| `morning_skip_empty` | vypnuto | Neposílat nic, když se nic nestalo |
| `morning_phone` / `morning_desktop` | zapnuto / vypnuto | Zpráva na telefonu / Zpráva na tomto PC |
| `morning_push_names` | vypnuto | Posílat názvy her i přes cizí push server (ntfy) |

## Asistenti AI (MCP)
| Klíč | Výchozí | Význam |
|---|---|---|
| `ai_enabled` | vypnuto | Asistenti AI zap./vyp. |
| `ai_control` | vypnuto | povolit ovládání (vypnuto = jen čtení) |
| `ai_port` | 8766 | port (jen 127.0.0.1) |
| `ai_key` | – | klíč koncového bodu |
| `ai_blocked_tools` | `[]` | Co smí AI používat: Zrušte zaškrtnutí a žádná aplikace AI to už neuvidí. Vše zaškrtnuté = doporučeno. |
| `ai_max_page` | 200 | Nejvíce položek na odpověď (10–1000) |
| `ai_lock_tries` | 10 | Kolik špatných klíčů, než se zamkne (3–100) |
| `ai_lock_seconds` | 60 | Doba uzamčení v sekundách (10–3600) |
| `ai_plugin_link` | vypnuto | Nechat rozšíření/plugin pro Claude najít adresu a klíč samo (soubor jen pro váš uživatelský účet) |

## Rozšíření prohlížeče (2.7.8)

Ukazuje na stránkách Steamu ve vašem prohlížeči, jak daleko tu hra je: hodiny, cíl, achievementy, zda běží. Jedno kliknutí ji spustí nebo zastaví.

| Klíč | Výchozí | Význam |
|---|---|---|
| `browser_enabled` | vypnuto | Pustit dovnitř rozšíření prohlížeče |
| `browser_control` | zapnuto | Rozšíření smí spouštět a zastavovat hry. Vypnuto: jen se dívá. Nikdy nemůže odemykat achievementy a hry, které jste vyloučili, zůstanou vyloučené. |
| `browser_port` | 8767 | port (jen 127.0.0.1) |
| `browser_key` | – | klíč koncového bodu |
| `browser_lock_tries` | 10 | Kolik špatných klíčů, než se zamkne (3–100) |
| `browser_lock_seconds` | 60 | Doba uzamčení v sekundách (10–3600) |

## Příkazová řádka a serverový režim (1.5.5)
| Klíč | Výchozí | Význam |
|---|---|---|
| `cli_enabled` | zapnuto | Toto okno odpovídá příkazové řádce (doporučeno) |
| `cli_achievements` | zapnuto | Příkazy smějí spustit odemykání achievementů (pokaždé jen s --yes) |
| `server_start` | `playtime` | Serverový režim spouští `playtime` / `achievements` / `both` / `resume` / `none` |
| `server_wait_minutes` | 10 | Kolik minut při startu čekat na Steam a jeho přihlášení (0 = navždy) |
| `server_check_seconds` | 60 | Sekund mezi dvěma pohledy, zda tu Steam ještě je (0 = nikdy) |
| `server_status_minutes` | 30 | Minut mezi dvěma stavovými řádky v protokolu (0 = nikdy) |
| `server_exit_when_done` | vypnuto | Ukončit serverový režim, když už nic nezbývá |
| `server_remote` | zapnuto | Serverový režim obsluhuje i ovládání z telefonu (pokud je zapnuté) |
| `server_ai` | zapnuto | Serverový režim obsluhuje i AI asistenty (pokud jsou zapnutí) |

## Mezipaměti
**Všechno v Nastavení → „Mezipaměť a katalog Steamu“:** Volby pro inventář, historii, ceny na trhu, balíčky her, ProtonDB, dobu dohrání, podíly achievementů, rodinu, žebříčky, měření odezvy a obrázky byly rozházené po jiných stránkách a oknech. Přestěhovaly se sem, seřazené podle tématu; všechny vaše hodnoty zůstávají, jak byly. (2.4.3)

| Klíč | Výchozí | Význam |
|---|---|---|
| `cache_storage` | `file` | `file` = `steam_cache.db`, `memory` = jen v paměti, po každém spuštění se vytvoří znovu (1.3.1) |
| `catalog_memory` | `auto` | kolik z katalogu Steamu leží v RAM: `full` = všechno, `part` = jen aktivní část, `auto` = závisí na vestavěné RAM (2.0.2) |
| `catalog_memory_auto_gb` | `24` | `auto`: všechno v RAM od tolika GB (2–1024) |
| `catalog_memory_entries` | `5000` | `part`: aplikace, jejichž úplné údaje zůstávají v RAM (500–400000) |
| `cache_refresh` | `{}` | pravidlo obnovy pro každou mezipaměť: `auto`, `never` nebo každých N `minutes`/`hours`/`days`, jakmile je úplná; spodní hranice 60 min (katalog, kontrola profilu, Free Packages) nebo 15 min (1.3.1) |
| `catalog_prices` | `false` | uchovávat v katalogu aktuální a historicky nejnižší cenu každé placené aplikace, nejvýše jednou denně (1.3.1) |
| `profile_scan_scope` | `catalog` | které hry pokrývá kontrola profilu na Steamu: `library` = jen vaše knihovna, `catalog` = vaše knihovna, potom zbytek katalogu Steamu (doporučeno); její odpovědi zůstávají aktuální nejméně 7 dní, ať `cache_refresh` říká cokoli (1.4.6) |
| `profile_page_delay` | `2.0` | sekund mezi dvěma stránkami obchodu při kontrole profilu na Steamu, 1–60 (1.4.6) |

## Rozvrhy idlování
| Klíč | Výchozí | Význam |
|---|---|---|
| `schedule_enabled` | `false` | rozvrhy zap./vyp. (1.3.8) |
| `schedule_rules` | `[]` | až 50 pravidel: `name`, `enabled`, `action` (`allow`/`block`), `days` (0 = pondělí), `start`/`end` (`HH:MM`, konec před začátkem = přes půlnoc, stejné = celý den), `modes` (`playtime`, `achievements`, `cards`, `free`), `date_from`/`date_until` (`YYYY-MM-DD[ HH:MM]`), `max_parallel` (0 = beze změny) |
| `schedule_modes` | `{}` | podle funkce: `outside` (`pause`, `stop`, `ignore`) a `auto_start` |
| `schedule_log` | `true` | zapisovat každé přepnutí do protokolu |
| `schedule_apply_parallel` | `true` | pravidla smějí snížit počet her najednou |

## Protokol
| Klíč | Výchozí | Význam |
|---|---|---|
| `debug_log_level` | `important` | `off` / `important` / `all` |
| `log_rotate_mb` | 10 | rozdělit protokol při této velikosti, 0 = nikdy |
| `log_keep_files` | 3 | kolik starých částí uchovávat, 0 = všechny |

## Editor statistik a achievementů (1.3.7)
| Klíč | Výchozí | Význam |
|---|---|---|
| `stats_editor_enabled` | `true` | nabízet editor statistik (pravé tlačítko → *Upravit statistiky*) |
| `stats_confirm` | `always` | před uložením se ptát: `always` / `warnings` / `never` |
| `stats_respect_limits` | `true` | dodržet min./max. hry |
| `stats_respect_increment_only` | `true` | dodržet „smí jen růst“ (`false` = jen varovat) |
| `stats_respect_max_change` | `true` | varovat před většími skoky, než hra dovoluje na jedno uložení |
| `stats_edit_protected` | `false` | přesto měnit chráněné statistiky |
| `stats_show_protected` / `stats_show_avgrate` | `true` / `true` | zobrazit chráněné statistiky / průměrné hodnoty |
| `stats_warn_percent` / `stats_warn_absolute` | 1000 / 1000000 | varovat od změny o tolik procent / o tuto hodnotu, 0 = nikdy |
| `stats_backup` / `stats_backup_keep` | `true` / 20 | zálohovat před uložením / kolik záloh na hru uchovávat, 0 = všechny |
| `stats_reset_enabled` / `stats_reset_achievements_too` | `false` / `false` | zobrazit *Vynulovat vše* / vynulovat i achievementy |
| `stats_save_wait_seconds` | 5 | kolik sekund čekat, než Steam uloží |
| `stats_float_decimals` | 2 | počet zobrazených desetinných míst |
| `achv_confirm` / `achv_fetch_percent` | `true` / `true` | ptát se před odemčením/zamčením / načíst celosvětová procenta |
| `achv_default_filter` | `all` | filtr při otevření: `all` / `unlocked` / `locked` / `reachable` / `closed` |
| `achv_allow_protected` | `false` | přesto měnit chráněné achievementy |
| `achv_allow_closed` | `false` | Zkoušet i achievementy chybějících DLC a archivované (2.5.9) |
