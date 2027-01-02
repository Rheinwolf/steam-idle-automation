# Asetusten luettelo

Kaikki asetukset tallennetaan datakansion tiedostoon `config.json`. Nimi muodossa `code` on tiedostossa oleva avain.

Leveällä näytöllä Asetukset-sivu näyttää ryhmänsä enintään kolmessa sarakkeessa: Python noin 2100 px:n ikkunaleveydestä alkaen (kaksi 1300 px:stä). Kapeammissa ikkunoissa säilyy yksi sarake.

## Yleiset
| Avain | Oletus | Merkitys |
|---|---|---|
| `api_key` | tyhjä | Steam Web API -avain (valinnainen, 32 merkkiä) |
| `steam_id` | auto | 17-numeroinen SteamID64-tunnuksesi |
| `language` | auto | ohjelman kieli: tyhjä = järjestelmän kieli (muuten englanti) tai jokin näistä: `en` `de` `fr` `es` `it` `pt-BR` `nl` `pl` `ru` `uk` `tr` `ja` `zh-CN` `zh-TW` `ko` `ar` `hi` `id` `vi` `th` `bn` `ur` `es-419` `pt-PT` `ms` `cs` `hu` `ro` `sv` `el` `bg` `da` `fi` `nb` `hr` `sk` `lt` `sl` `lv` `et` `ga`; tulee voimaan uudelleenkäynnistyksen jälkeen (1.4.0) |
| `language_autofetch` | päällä | Hae puuttuvat kielet automaattisesti. Valittu kieli, päivityksen jälkeen vanhentunut kieli ja sitä pyytävän puhelimen kieli. Ilman tätä vain, kun sanot niin. (3.6.0) |
| `setup_show` | `first` | Näytä käyttöönottoavustaja: `first` (Vain ensimmäisellä kerralla), `always` (Joka käynnistyksellä), `never` (Ei koskaan). Se käy tärkeimmät asetukset läpi vaihe vaiheelta. Tietokoneen mukana käynnistyessä tai päivityksen jälkeen se ei koskaan aukea itsestään. (2.9.1) |
| `steam_path` | auto | Steam-kansio |
| `steam_library` | `steamclient` | `steamclient` = Steamin oma `steamclient64.dll` (suositus); `game` = vianetsintä: pelin `steam_api64.dll`, muuten Steamin oma. Vanhasta `auto`-arvosta tulee `steamclient` |
| `check_updates` | päällä | `update_mode` = `off`: Etsi edelleen uusia versioita ja kerro vain minulle |
| `update_mode` | `load` | Automaattiset päivitykset: `off` = Pois, `load` = Lataa vain ja kerro, kun päivitys on valmis (suositus), `auto` = Asenna itsestään, käynnissä olevat pelit jatkuvat (1.7.7) |
| `update_check_start` / `update_check_plan` | true / `every` | Etsi päivityksiä, kun ohjelma käynnistyy / Etsi päivityksiä ohjelman ollessa käynnissä: `every` = Yhä uudelleen tietyn ajan välein (suositus), `push` = Heti kun versio ilmestyy (push) (1.7.7, 1.8.5) |
| `update_check_every` / `update_check_unit` | 6 / `hours` | Katso aina näin usein (1–999) / Yksikkö: `minutes` = minuutin välein, `hours` = tunnin välein, `days` = päivän välein, `weeks` = viikkoa, `months` = kuukautta (30 päivää) (1.7.7) |
| `update_push_rest_hours` / `update_push_spread_seconds` | 24 / 30 | Push: katso varmuuden vuoksi silti näin usein (tuntia) / Push: odota viestin jälkeen satunnainen aika, enintään (sekuntia) (1.8.5) |
| `update_install_when` / `update_quiet_minutes` | `unused` / 5 | Sopiva hetki: `unused` = Kun en ole käyttänyt tätä ohjelmaa hetkeen (suositus), `away` = Kun kukaan ei ole tietokoneella (ei hiirtä, ei näppäimistöä), `no_games` = Kun täällä ei ole peliä käynnissä, `start` = Vain heti ohjelman käynnistyttyä, `now` = Heti, kun se on ladattu / Odota näin kauan ilman käyttöä (minuuttia) (1.7.7) |
| `update_hours_on` / `update_hours_from` / `update_hours_to` | false / 2 / 7 | Asenna vain tiettyinä vuorokaudenaikoina / Alkaen (tunti, 0–23) / Asti (tunti, 0–23) (1.7.7) |
| `update_countdown_seconds` / `update_later_hours` / `update_tell_after` | 30 / 4 / true | Ilmoita siitä näin kauan etukäteen (sekuntia, 0 = ei lainkaan) / ”Myöhemmin” tarkoittaa: kysy uudelleen tämän ajan kuluttua (tuntia) / Kerro jälkikäteen, mitä asennettiin (1.7.7) |
| `qt_update_note` | `system` | Näytä päivitysilmoitukset: `system` = Windows-ilmoituksena, `window` = Ohjelman ikkunassa, `both` = Molemmat. Jos Windows pitää ilmoituksen itsellään (pois päältä, keskittymisistunto), se ilmestyy ikkunaan. (2.3.5) |
| `qt_title_update` / `qt_title_log` | true / true | Päivityspainike otsikkorivillä / Muutosloki-painike otsikkorivillä (2.3.5) |
| `qt_title_click` | `now` | Napsautus kohdasta ”Päivitä versioon v…”: `now` = Päivittää heti, `window` = Näyttää ensin, mitä uutta on (2.3.5) |
| `qt_update_card` | true | Pieni kortti, kun ikkuna on poissa päivityksen ajan. Kertoo, että päivitys on käynnissä. Ei näytetä, jos ikkuna oli piilossa tai pienennettynä. (2.3.5) |
| `update_min_age_hours` / `update_min_gap_hours` | 0 / 0 | Asenna vain versiot, jotka ovat olleet julki vähintään (tuntia) / Jätä kahden automaattisen päivityksen väliin vähintään näin paljon aikaa (tuntia) (1.7.7) |
| `update_unfinished` | `previous` | Kun uusinta versiota vielä rakennetaan: `previous` = Ota uusin valmis versio (suositus), `wait` = Odota uusinta versiota, `early` = Ota se heti, kun tämän tietokoneen tiedosto on olemassa (1.7.1) |
| `update_pending_minutes` | 15 | Kun versiota rakennetaan, katso uudelleen aina näin usein (minuuttia) (1.7.1) |
| `update_log_language` / `update_log_others` / `update_log_tests` | "" / false / false | Muutoslokin kieli ("" = Sama kuin ohjelmassa) / Muutosloki: näytä myös puhelinsovellus / Muutosloki: näytä myös rivit uusista testeistä (1.7.1) |
| `update_back_updates` | "stay" | Automaattiset päivitykset vanhaan versioon palaamisen jälkeen: `stay` = Pois, mutta kerro silti uusista versioista / `quiet` = Pois, äläkä etsi uusia versioita / `keep` = Jätä ennalleen (voi nostaa ohjelman heti takaisin ylös) (2.2.0) |
| `update_back_backup` / `update_back_keep` | true / 5 | Kopioi asetukset ja luettelot ennen palaamista vanhaan versioon / Säilytä näin monta näistä kopioista, 1–50 (2.2.0) |
| `setup_live_update` / `setup_live_wait_minutes` | true / 10 | Itse käynnistämäsi asennusohjelma saa päivittää ohjelman sen ollessa käynnissä: pelit jatkuvat, ohjelma käynnistyy uudelleen itsestään. Pois: asennusohjelma kysyy ja sulkee ohjelman ensin, kuten ennenkin. Pelit pysähtyvät silloin. / Odota asennusohjelmaa enintään näin kauan (minuuttia), 1–60 (1.7.3) |
| `autostart` | pois | käynnistä tietokoneen mukana (yksi kirjautumismerkintä versiota kohti) |
| `autostart_resume` | päällä | jatka uudelleenkäynnistyksen jälkeen tiloja, jotka olivat käynnissä |
| `autostart_minimized` | päällä | käynnistä pienennettynä, kun käynnistys tapahtuu tietokoneen mukana |
| `autostart_delay` | 60 | sekunteja, jotka odotetaan kirjautumisen jälkeen ennen jatkamista (0–900); odottaa myös Steamiä |
| `start_order` | `staged` | `staged` = ikkuna ja yleiskatsaus ensin, loput yksi kerrallaan, `together` = kaikki kerralla (2.0.4) |
| `start_wait_seconds` | `3` | `staged`: sekunteja, jotka odotetaan yleiskatsauksen ilmestymisen jälkeen (0–120) |
| `start_pause_seconds` | `2` | `staged`: sekunteja kahden osan välillä (0–60) |
| `start_limit_seconds` | `90` | `staged`: jatka ilman yleiskatsausta näin monen sekunnin jälkeen (10–600) |
| `start_pages` | `quiet` | Sivut yleiskatsauksen takana: `quiet` = Rakenna ne hiljaisena hetkenä käynnistyksen jälkeen (suositus) · `needed` = Vasta kun avaan ne (säästää muistia) · `together` = Kaikki ennen kuin ikkuna ilmestyy (2.5.6) |
| `start_pages_seconds` | `1` | `quiet`: Hiiren on oltava näin kauan paikallaan ennen seuraavaa sivua (sekuntia) (0–30) (2.5.6) |
| `close_action` | kysy | mitä ikkunan X tekee: `ask`, `tray` (jatka kellon vieressä) tai `quit` |
| `minimize_to_tray` | pois | myös pienennyspainike piilottaa ikkunan kellon viereen |
| `tray_always` | päällä | Näytä kuvake kellon vieressä aina ohjelman ollessa käynnissä (1.8.7) |
| `tray_keep_shown` | päällä | Pidä kuvake päällä tehtäväpalkin asetuksissa (2.7.0) |
| `remember_window` | päällä | avaa uudelleen samalla näytöllä, samassa paikassa ja samankokoisena, suurennettuna tai koko näytössä kuten viimeksi |
| `stop_all_buttons` | `both` | Painikkeet ikkunassa (1.9.7): `both` = Molemmat (suositus) / `stop` = Vain ”Pysäytä kaikki” / `quit` = Vain ”Pysäytä kaikki ja lopeta” / `none` = Ei kumpaakaan (edelleen kellon vieressä olevassa valikossa) |
| `stop_all_hold` | `manual` | Automaattiset käynnistykset sen jälkeen: `manual` = Lepäävät, kunnes käynnistän jotain (suositus) / `minutes` = Lepäävät määräajan / `none` = Sallittu heti (aikataulu voi käynnistää uudelleen) |
| `stop_all_hold_minutes` | 60 | Lepoa minuutteina |
| `stop_all_parts` | `playtime, achievements, free, cards, tools, events, pictures, scans` | Mitä ”Pysäytä kaikki” pysäyttää: `playtime` = Peliaika / `achievements` = Saavutukset / `free` = Ilmaispaketit / `cards` = Keräilykortit / `tools` = Kauppapaikka, avaimet ja lisenssien siivous / `events` = Tapahtuma-apuri / `pictures` = Kaupan kuvien lataus / `scans` = Haut (luettelo, ilmaislista, hinnat, toivelista) |
| `stop_all_ask` | `never` | Kysy ennen pysäyttämistä: `never` = Ei koskaan, yksi napsautus riittää (suositus) / `running` = Vain kun jotain on käynnissä / `always` = Aina |
| `stop_quit_ask` | `never` | Kysy ennen pysäyttämistä ja lopettamista: `never` = Ei koskaan, yksi napsautus riittää (suositus) / `running` = Vain kun jotain on käynnissä / `always` = Aina |
| `stop_quit_wait_seconds` | 15 | Sekunteja, jotka pelit saavat siistiin lopettamiseen ohjelmaa suljettaessa |
| `stop_quit_resume` | päällä | Seuraava automaattinen käynnistys jatkaa siitä, mikä oli käynnissä |
| `stop_quit_server` | päällä | Lopeta myös taustalla käynnissä oleva palvelintila |
| `ui_window` | `qt` | Python (1.5.8–2.2.7): mikä ikkuna avautui. Ei vaikutusta versiosta 2.2.8 alkaen, on vain Qt-ikkuna |
| `qt_design`, `qt_theme`, `qt_accent`, `qt_glow*` | `fluent`, `auto`, `#66c0f4`, `window` | Python (1.5.8): ulkoasu, omat värit ja ympäri kiertävä valo (paikka, tyyli, värit, nopeus, leveys …) |
| `rgb_sync` (2.0.9) | pois | Python: Synkronoi tietokoneen valaistus sovelluksen kanssa. Kokeellinen: ei vielä testattu oikeilla RGB-laitteilla. Toimi se sinulla tai ei, kerro siitä meille GitHub-ilmoituksessa. |
| `rgb_source` | `auto` | Yhteys: `auto` = Automaattinen: OpenRGB, muuten Windows, `openrgb` = Vain OpenRGB, `windows` = Vain Windowsin dynaaminen valaistus |
| `rgb_host` / `rgb_port` | `127.0.0.1` / 6742 | OpenRGB-palvelimen osoite / OpenRGB-palvelimen portti |
| `rgb_effect` | `app` | Tehoste: `app` = Kuten ikkunassa, `loop`, `comet`, `pulse`, `static` |
| `rgb_colors` | `app` | Värit: `app` = Kuten ikkunassa, `design`, `accent`, `rainbow` |
| `rgb_spread` | `device` | Miten valo jakautuu: `device` = Jokainen laite näyttää täyden kierroksen, `chain` = Yksi valo kulkee kaikkien laitteiden läpi, `same` = Kaikki lamput samanvärisinä |
| `rgb_when` | `always` | Milloin tietokone hohtaa: `always` = Aina, `window` = Vain kun tämä ikkuna on etualalla, `games` = Vain kun pelejä on käynnissä |
| `rgb_brightness` | 100 | Kirkkaus (prosenttia), 5–100 |
| `rgb_seconds` / `rgb_fps` | 0 / 30 | Sekunteja kierrosta kohti (0 = kuten ikkunassa) / Kuvia sekunnissa (suositus 30) |
| `rgb_reverse` / `rgb_restore` | pois / päällä | Kierrä toisin päin / Palauta vanha valaistus lopuksi |
| `rgb_skip` | [] | Mukana olevat laitteet: ✗ |
| `qt_smooth_scroll`, `qt_scroll_*`, `qt_row_height`, `qt_font_scale` | true, `row`, 30, 100 | Python (1.5.8): pehmeä vieritys, pysähtyminen kokonaisille riveille, rivejä rullan pykälää kohti, rivin korkeus, tekstin koko |
| `qt_font` | `""` | Kirjasimet – Tekstin kirjasin (3.6.1) |
| `qt_font_title` | `""` | Kirjasimet – Otsikoiden kirjasin (3.6.1) |
| `qt_font_list` | `""` | Kirjasimet – Listojen kirjasin (3.6.1) |
| `qt_font_mono` | `""` | Kirjasimet – Koodin ja juoksevien numeroiden kirjasin (3.6.1) |
| `font_folders` | `[]` | Kirjasimet – Omat kansiot (3.6.1) |
| `font_web` | päällä | Kirjasimet – Näytä ilmaiset kirjasimet, jotka voi ladata (3.6.1) |
| `font_shuffle` | `false` | Kirjasimet – Vaihda kirjasinta satunnaisesti (3.6.6) |
| `font_shuffle_every` | `1` | Kirjasimet – Vaihtoväli (3.6.6) |
| `font_shuffle_unit` | `"days"` | Kirjasimet – Yksikkö (3.6.6) |
| `font_shuffle_from` | `"program"` | Kirjasimet – Mistä kirjasimista (3.6.6) |
| `font_shuffle_parts` | `"one"` | Kirjasimet – Mikä vaihtuu (3.6.6) |
| `font_shuffle_kinds` | `sans, serif, display, hand, mono, other` | Kirjasimet – Mitkä lajit (3.6.6) |
| `font_shuffle_start` | `false` | Kirjasimet – Myös aina ohjelman käynnistyessä (3.6.6) |
| `font_shuffle_fair` | `true` | Kirjasimet – Ei samaa kahdesti, ennen kuin kaikki ovat olleet vuorossa (3.6.6) |
| `font_shuffle_tell` | `true` | Kirjasimet – Kerro lyhyesti, mikä kirjasin on nyt käytössä (3.6.6) |
| `font_favourites` | `[]` | Kirjasimet – Suosikit (3.6.6) |
| `font_sample` | `""` | Kirjasimet – Oma testitekstisi (3.6.6) |
| `font_sample_size` | `22` | Kirjasimet – Oma testitekstisi (px) (3.6.6) |
| `font_sample_list` | `false` | Kirjasimet – Myös listassa (3.6.6) |
| `qt_list_zoom`, `qt_ui_zoom`, `qt_nav_open` | 115, 100, true | Python (1.7.9): luetteloiden ja koko ikkunan zoomaus prosentteina, valikko nimineen |
| `qt_zoom_snap` | `true` | Zoomausaskeleet osuvat kokonaisiin riveihin (suositus) (3.0.5) |
| `qt_zoom_rows` | `1` | Rivejä enemmän tai vähemmän zoomausaskelta kohti (suositus 1), 1–5 (3.0.5) |
| `review_top` | 8 | Vuosikatsaus: Pelejä työvuorolistalla (3–12) (Python, 1.9.8) |
| `review_ach_runs` | päällä | Vuosikatsaus: Laske mukaan ajot, jotka vain avaavat saavutuksia (Python, 1.9.8) |
| `review_names` | päällä | Vuosikatsaus: Näytä pelien nimet (myös tallennetuissa kuvissa) (Python, 1.9.8) |
| `review_humor` | päällä | Vuosikatsaus: Työtodistus pilke silmäkulmassa (Python, 1.9.8) |
| `review_animate` | päällä | Vuosikatsaus: Sivut ja leima liikkuvat (Python, 1.9.8) |
| `review_remind` | päällä | Vuosikatsaus: Muistuta siitä vuodenvaihteen aikoihin (Python, 1.9.8) |
| `review_steam` | päällä | Vuosikatsaus: Sivu, jolla on Steam Replayn luvut. Kysyy Steamiltä Replaytasi, kun avaat vuosikatsauksen. Siitä ei tallenneta mitään. (2.6.8) |
| `review_steam_compare` | päällä | Vuosikatsaus: Näytä sovelluksen omat luvut vieressä (2.6.8) |
| `review_steam_months` | päällä | Vuosikatsaus: Tunteja kuukaudessa, Steamin laskemina (2.6.8) |
| `review_steam_top` | 5 | Vuosikatsaus: Pelatuimmat pelit, Steamin laskemina (0–10) (2.6.8) |
| `review_steam_open` | `browser` | Vuosikatsaus: Avaa Steamin oma sivu: `browser` = selaimessa, `steam` = steamissä (2.6.8) |
| `qt_scroll_style` / `qt_row_cache` | `direct` / päällä | Python: Liu’un tuntuma: `direct` = Alkaa heti, päättyy pehmeästi (suositus), `soft` = Alkaa ja päättyy pehmeästi / Pidä piirretyt rivit valmiina (pehmeämpi vieritys, suositus) (1.7.2) |
| `row_numbers` | päällä | Python: Numeroi pelilistojen rivit (vain apu vieritykseen, ei järjestä mitään) (1.7.6) |
| `test_appid` | 480 | testipainikkeen peli |
| `account_confirm` / `account_show_login` / `account_allow_unsaved` | päällä / pois / pois | Kysy ennen vaihtoa / Näytä kirjautumisnimet / Salli myös tilit, joiden kirjautumista ei ole muistettu (Steam kysyy silloin salasanan) |
| `account_after` | `none` (`same`, `last`) | Steam-tilit – Vaihdon jälkeen: `none` = Älä käynnistä mitään, `same` = Jatka sitä, mikä oli käynnissä aiemmin, `last` = Käynnistä se, mikä tällä tilillä oli viimeksi käynnissä |
| `account_parts` | `lists, free, targets, library` | Erikseen joka tilille: `lists` = Valmiit pelit, `free` = Ilmaispakettien historia, `targets` = Peliajan ja saavutusten asetukset, `library` = Poissulut ja kirjaston suodattimet |
| `account_start_steam` / `account_silent` / `account_go_online` | päällä / päällä / päällä | Käynnistä Steam sen jälkeen uudelleen / Käynnistä Steam pienennettynä / Poista Steamin offline-tila käytöstä tililtä |
| `account_force_close` / `account_shutdown_seconds` / `account_login_seconds` / `account_backup_keep` | pois / 60 / 120 / 10 | Pakota Steam sulkeutumaan, jos se ei sulkeudu (pilvitallennukset voivat jäädä kesken) / Steamin sulkeutumisen odotusaika sekunteina / Kirjautumisen odotusaika sekunteina / Säilytettävät varmuuskopiot (0 = kaikki) |
| `shots_show` | `all` | Kuvakaappaukset: `all` = Kaikki kuvat, `local` = Vain palveluun lataamattomat, `uploaded` = Vain palveluun ladatut, `unlisted` = Vain Steamin listalta puuttuvat |
| `shots_sort` | `newest` | Kuvakaappaukset – Järjestys: `newest` = Uusimmat ensin, `oldest` = Vanhimmat ensin, `largest` = Suurimmat ensin, `smallest` = Pienimmät ensin |
| `shots_double` / `workshop_double` | `open` / `web` | Kaksoisnapsautus: `open` = Avaamatta, `folder` = Avaa kansio, `steam` = Steamin kuvakaappausten hallinta / `web` = Workshop-sivu, `steam` = Avaa Steamissä, `folder` = Avaa kansio |
| `shots_thumb_size` / `shots_autoscan` / `shots_all_accounts` | `160` / päällä / pois | Esikatselun leveys pikseleinä / Lue, kun sivu avataan / Näytä kaikki tämän tietokoneen Steam-tilit |
| `shots_export_kind` / `shots_export_readable` / `shots_export_folders` | `zip` / päällä / päällä | Vie: `zip` = Yksi ZIP-tiedosto, `folder` = Kansio / Nimeä tiedostot pelin ja päivämäärän mukaan / Yksi kansio peliä kohti |
| `shots_add_date` / `shots_add_quality` / `shots_add_max_side` | `file` / `90` / `0` | Kuvien lisääminen: `file` = Käytä tiedoston päivämäärää, `now` = Käytä tämän päivän päivämäärää / JPG-laatu prosentteina / Pisin sivu pikseleinä (0 = niin suuri kuin Steam sallii) |
| `shots_backup_dir` / `shots_backup_keep` | "" / `20` | Varmuuskopiokansio / Säilytettävät varmuuskopiot (0 = kaikki) |
| `workshop_show` / `workshop_titles` | `all` / päällä | Workshop: `all` = Kaikki kohteet, `outdated` = Vain ne, joille päivitys odottaa, `problems` = Vain ne, joissa on ongelma, `orphan` = Vain pelit, joita ei ole asennettu / Kysy Steamiltä nimet ja uusimmat versiot |
| `event_mode` | `remind` (`off`, `auto`) | Steam-tapahtumat – Mitä sovellus saa tehdä: `off` = Ei mitään, `remind` = Muistuta vain (ei muuta mitään Steamissä), `auto` = Käy jono läpi ja ota ilmaiset esineet automaattisesti |
| `event_queue_type` | `new` (`soon`, `releases`) | Steam-tapahtumat – Mikä jono: `new` = Sinulle uutta, `soon` = Tulossa pian, `releases` = Kaikki uutuudet |
| `event_queue` / `event_queue_always` / `event_sticker` / `event_desktop` / `event_phone` | päällä / pois / päällä / päällä / päällä | Steam-tapahtumat – Käy löytöjono läpi, kun ale antaa siitä jotain / Myös ilman alea (ei anna mitään) / Ota päivän ilmainen tarra, jos alessa on sellainen / Ilmoitus tällä tietokoneella / Ilmoitus puhelimessa |
| `event_check_hours` / `event_start_hour` / `event_queues_max` / `event_item_seconds` / `event_days_before` / `event_last_days` | 6 / 0 / 3 / 5 / 1 / 2 | Steam-tapahtumat – Tunteja kahden tarkistuksen välissä [1–48] / Ei ennen tätä kellonaikaa (0–23) [0–23] / Jonoja päivässä enintään [1–10] / Tauko peliä kohti sekunteina [1–60] / Ilmoita näin monta päivää etukäteen (0 = vasta alussa) [0–14] / Varoita näin monta päivää ennen loppua (0 = ei koskaan) [0–14] |
| `event_notify` | `sale, open, ending, awards, nextfest` | Steam-tapahtumat – Ilmoita minulle: `sale` = Suuren alen alku, `open` = Tänään vielä avoinna olevat esineet, `ending` = Ale päättyy ja esineitä on avoinna, `awards` = Steam-palkinnot, `nextfest` = Next Fest ja ilmaiset demot, `fest` = Teemafestivaalit |
| `gw_on` / `gw_on_time` / `gw_upcoming` / `gw_desktop` / `gw_phone` | päällä / päällä / päällä / päällä / päällä | Muiden kauppojen ilmaiset pelit – Etsi ilmaisia pelejä muista kaupoista / Katso uudelleen pian sen jälkeen, kun ilmoitettu peli alkaa / Näytä myös ilmoitetut pelit / Ilmoitus tällä tietokoneella / Ilmoitus puhelimessa |
| `gw_stores` | `epic, gog, prime` | Muiden kauppojen ilmaiset pelit – Kaupat: `epic` = Epic Games, `gog` = GOG, `prime` = Prime Gaming |
| `gw_tell` | `new` | Muiden kauppojen ilmaiset pelit – Ilmoita minulle: `new` = uusista ilmaisista peleistä, `ending` = pian päättyvistä tarjouksista, `next` = ilmoitetuista peleistä |
| `gw_hours` / `gw_end_hours` | 6 / 6 | Muiden kauppojen ilmaiset pelit – Katso (tunnin välein) [1–168] / ”Päättyy pian” alkaen (tuntia ennen loppua) [1–72] |
| `gw_prime_days` | 34 | Muiden kauppojen ilmaiset pelit – Pidä Prime-pelit listalla (päivää) [7–120]. Amazon kertoo vain päivän, jona peli alkaa, ei koskaan loppua. Näin monen päivän jälkeen peli poistuu listalta; se voi silti olla vielä saatavilla. |
| `gw_extras` / `gw_hide_done` | pois / pois | Muiden kauppojen ilmaiset pelit – Näytä myös ilmaiset lisäosat (DLC) / Piilota pelit, jotka minulla jo on |
| `gw_country` | – | Muiden kauppojen ilmaiset pelit – Kaupan maa. Kaksi kirjainta, ratkaisee valuutan (DE = euro). |
| `cal_on` / `cal_on_time` / `cal_desktop` / `cal_phone` | päällä / päällä / päällä / päällä | Julkaisukalenteri – Seuraa toivelistan julkaisupäiviä / Katso uudelleen pian julkaisun suunnitellun kellonajan jälkeen / Ilmoitus tällä tietokoneella / Ilmoitus puhelimessa |
| `cal_tell` | `soon, out, moved, dated` | Julkaisukalenteri – Ilmoita minulle: `soon` = Julkaisu lähestyy, `out` = On nyt ilmestynyt, `moved` = Päivämäärä siirtyi, `dated` = Päivämäärä ilmoitettiin |
| `cal_days_before` / `cal_days_first` / `cal_from_hour` | 1 / 0 / 9 | Julkaisukalenteri – Muistuta näin monta päivää ennen [1–60] / Lisämuistutus, päiviä ennen (0 = ei) [0–180] / Ei muistutuksia ennen (tunti) [0–23] |
| `cal_extras` / `cal_early` / `cal_rough` / `cal_undated` | päällä / päällä / päällä / päällä | Julkaisukalenteri – Myös DLC:t, soundtrackit ja ohjelmistot / Myös ennakkojulkaisut (Early Access) / Myös pelit, joilla on vain kuukausi, neljännes tai vuosi / Myös pelit ilman mitään päivämäärää |
| `cal_hours` / `cal_past_days` | 12 / 30 | Julkaisukalenteri – Katso (tunnin välein) [1–168] / Pidä ilmestyneet pelit luettelossa (päivää) [0–365] |
| `cal_view` | `month` | Julkaisukalenteri – Kalenteri aukeaa muodossa: `month` = Kuukausi, `list` = Luettelo |
| `cal_week` | `auto` | Julkaisukalenteri – Viikko alkaa: `auto` = Kuten järjestelmässäsi, `monday` = Maanantai, `sunday` = Sunnuntai |
| `gn_on` | päällä | Peliesi uutiset – Kerää pelieni uutiset (3.2.4) |
| `gn_games` | `all` | Peliesi uutiset – Katso: `all` = kirjaston kaikki pelit / `played` = pelit, joita olen pelannut / `recent` = kahden viime viikon pelit (3.2.4) |
| `gn_notify` | `star` | Peliesi uutiset – Ilmoita uutisista: `off` = ei mistään pelistä / `star` = tähdellä merkityistä peleistä / `recent` = kahden viime viikon ja tähdellä merkityistä peleistä / `played` = kaikista peleistä, joita olen pelannut / `all` = kaikki pelit (3.2.4) |
| `gn_tell` | `patch, news` | Peliesi uutiset – Ilmoita minulle: `patch` = Päivitystiedot / `news` = Uutiset / `press` = Lehdistö (3.2.4) |
| `gn_hours_recent` | 6 | Peliesi uutiset – Tähdellä merkityt ja kahden viime viikon pelit: (tunnin välein) [1–168] (3.2.4) |
| `gn_hours_played` | 24 | Peliesi uutiset – Muut pelaamani pelit: (tunnin välein) [1–720] (3.2.4) |
| `gn_hours_rest` | 168 | Peliesi uutiset – Kaikki loput: (tunnin välein) [6–2160] (3.2.4) |
| `gn_most_hour` | 240 | Peliesi uutiset – Kyselyitä Steamille tunnissa enintään [10–1200] (3.2.4) |
| `gn_pause` | 2 | Peliesi uutiset – Tauko kahden kysymyksen välillä (sekuntia) [1–60] (3.2.4) |
| `gn_each` | 5 | Peliesi uutiset – Uusimpia julkaisuja peliä kohti [1–20] (3.2.4) |
| `gn_keep_days` | 90 | Peliesi uutiset – Julkaisut poistuvat listalta (päivän kuluttua) [7–730] (3.2.4) |
| `gn_bundle` | 60 | Peliesi uutiset – Kerää uutisia yhteen ilmoitukseen (minuuttia, 0 = heti) [0–1440] (3.2.4) |
| `gn_press` | pois | Peliesi uutiset – Myös lehdistön artikkelit (3.2.4) |
| `gn_guess` | päällä | Peliesi uutiset – Otsikot, kuten ”Update 1.2”, lasketaan päivitystiedoiksi, myös ilman Steamin merkintää (3.2.4) |
| `gn_translate` | päällä | Peliesi uutiset – Näytä käännetty teksti, jos sellainen on (3.2.4) |
| `gn_open_reads` | päällä | Peliesi uutiset – Julkaisun avaaminen merkitsee sen luetuksi (3.2.4) |
| `gn_unread` | pois | Peliesi uutiset – Aloita pelkillä lukemattomilla julkaisuilla (3.2.4) |
| `gn_view` | `all` | Peliesi uutiset – Näytä ensin: `all` = Kaikki / `patch` = Päivitystiedot / `news` = Uutiset / `press` = Lehdistö (3.2.4) |
| `gn_desktop` | päällä | Peliesi uutiset – Ilmoitus tällä tietokoneella (3.2.4) |
| `gn_phone` | päällä | Peliesi uutiset – Ilmoitus puhelimessa (3.2.4) |
| `tripwire` / `tripwire_stall` / `tripwire_diff` | päällä / päällä / päällä | Ansalanka – Valvo peliaikaa (suositus) / Kerro, kun Steam ei lisää peliaikaa / Kerro, kun sovellus ja Steam näyttävät eri tunteja |
| `tripwire_minutes` | 120 | Ansalanka – Minuutteja ilman uutta peliaikaa ennen hälytystä (30–1440, suositus 120) |
| `tripwire_diff_hours` | 3 | Ansalanka – Sallittu ero tunteina (0,5–100, suositus 3) |
| `tripwire_check_minutes` | 10 | Ansalanka – Kysy Steamiltä … minuutin välein (5–120, suositus 10) |
| `tripwire_confirm` | 3 | Ansalanka – Peräkkäisiä tarkistuksia ennen hälytystä (1–20, suositus 3) |
| `tripwire_repeat_hours` | 24 | Ansalanka – Muistuta samasta ongelmasta … tunnin kuluttua (0 = ei koskaan, suositus 24) |
| `tripwire_learn` / `tripwire_recovered` / `tripwire_desktop` / `tripwire_phone` | päällä / päällä / päällä / päällä | Ansalanka – Opi, kuinka myöhässä Steam yleensä ilmoittaa, ja odota tarvittaessa kauemmin (suositus) / Kerro myös, kun kaikki on taas kunnossa / Ilmoitus tällä tietokoneella / Ilmoitus puhelimessa |
| `tripwire_restart` | päällä | Ansalanka – Lopeta ja käynnistä uudelleen peli, jota Steam ei enää laske (2.8.6) |
| `tripwire_catch_up` | päällä | Ansalanka – Ota Steamistä puuttuva aika kiinni (2.8.6) |
| `tripwire_tries` | 2 | Ansalanka – Yrityksiä peliä kohti ennen kuin sovellus luovuttaa (2.8.6) |
| `tripwire_done_minutes` | 30 | Ansalanka – Valmiit pelit: sallittu poikkeama minuutteina (2.8.6) |
| `tripwire_ignore` | tyhjä | Ansalanka – Älä koskaan tarkista näitä pelejä (AppID:t pilkuilla erotettuina) |
| `dice_state` | `any` | Mitä pelaan tänään? – Mitkä pelit (2.8.0): `any` = kaikki, `new` = ei koskaan kunnolla pelatut, `started` = käynnistetty, `forgotten` = unohdetut |
| `dice_players` | `any` | Mitä pelaan tänään? – Kuka pelaa: `any` = ei väliä, `solo` = yksin, `coop` = yhdessä (yhteistyöpeli), `couch` = samalla sohvalla, `multi` = moninpeli |
| `dice_installed` / `dice_genres` | `any` / `[]` | Mitä pelaan tänään? – Asennettu: `any`, `yes`, `no` / Lajityyppi |
| `dice_time` / `dice_time_from` / `dice_reviews` | 0 / 0 / 0 | Mitä pelaan tänään? – Läpäisty enintään … tunnissa [0–500] / Läpäisy vie vähintään … tuntia [0–500] / Vähintään … % myönteisiä arvosteluja [0–100]; 0 = ei väliä |
| `dice_count` | 1 | Mitä pelaan tänään? – Pelejä heittoa kohti [1–6] |
| `dice_weight` | `equal` | Mitä pelaan tänään? – Tulee esiin useammin: `equal` = kaikki yhtä usein, `new` = tuskin pelatut, `reviews` = hyvin arvioidut, `short` = nopeasti läpäistävät, `forgotten` = pitkään koskemattomat |
| `dice_new_hours` / `dice_rest_days` / `dice_repeat` | 1 / 180 / 20 | Mitä pelaan tänään? – ”Ei koskaan kunnolla pelattu” enintään … tuntia [0–100] / ”Unohdettu” … pelaamattoman päivän jälkeen [1–3650] / Älä toista … viimeistä ehdotusta [0–500] |
| `dice_real` / `dice_free` / `dice_family` | päällä / päällä / päällä | Mitä pelaan tänään? – Laske vain oikea pelaaminen: vähennä aika, jonka tämä sovellus idlasi / Myös ilmaispelit / Myös Steam-perheen pelit |
| `dice_apps` / `dice_tools` / `dice_demos` / `dice_other` / `dice_unknown` / `dice_animate` | pois / pois / pois / pois / pois / päällä | Mitä pelaan tänään? – Myös ohjelmat / Myös työkalut / Myös demot / Myös ääniraidat ja muut lisät / Myös pelit, joiden tiedot puuttuvat / Anna nopan pyöriä |
| `chase_pace` / `chase_pace_hours` | `nonstop` / 12 | Takaa-ajolaskin – Omat tuntini päivässä (3.0.8): `nonstop` = kellon ympäri, `weeks` = kuten kahtena viime viikkona, `own` = oma luku [1–24] |
| `chase_lead` | 1 | Takaa-ajolaskin – Näin monen tunnin johto lasketaan ohitukseksi |
| `chase_still` / `chase_same` / `chase_nonstop` | päällä / päällä / päällä | Takaa-ajolaskin – Näytä nämä tapaukset: Jos pelaaja lopettaa / Jos tahti jatkuu entisellään / Jos peli on käynnissä 24/7 |
| `chase_sort` | `hours` | Takaa-ajolaskin – Järjestys: `hours` = eniten tunteja ensin, `soon` = pian ohitettavat ensin |
| `chase_refresh_hours` | 12 | Takaa-ajolaskin – Lue julkiset profiilit uudelleen … tunnin kuluttua (0 = vain painikkeella) |
| `chase_game` / `chase_rivals` | 0 / `{}` | Takaa-ajolaskin – Etsi peli (AppID) / Pelaaja |
| `dice_conds` / `dice_match` | `[]` / `all` | Mitä pelaan tänään? – Omat ehdot / Peli sopii, jos se täyttää: `all` = kaikki ehdot, `any` = vähintään yhden ehdon |
| `dice_never` / `dice_last` | `[]` / `[]` | Mitä pelaan tänään? – Ei koskaan ehdotettavat (AppID:t) / Älä toista … viimeistä ehdotusta (AppID:t) |
| `awake_on` | päällä | Tietokoneen uni – Pidä tietokone hereillä, kun jotain on käynnissä (2.7.9) |
| `awake_parts` | `playtime, achievements, free, cards` | Tietokoneen uni – Pidä hereillä: `playtime` = Peliaika, `achievements` = Saavutukset, `free` = Ilmaispaketit, `cards` = Korttien keruu |
| `awake_display` / `awake_paused` / `awake_standby` / `awake_battery` | pois / päällä / pois / pois | Tietokoneen uni – Pidä myös näyttö päällä / Myös kun jokin vain odottaa (oma peli, aikataulu, internet, Steam) / Myös kun se vain odottaa uusia pelejä / Myös akkukäytössä |
| `awake_battery_min` | 30 | Tietokoneen uni – Akkukäytössä vain tähän asti (prosenttia) [5–100] |
| `inv_on` | pois | Näkymätön kavereille – Piilota minut kavereilta, kun pelejä idlataan (3.2.9) |
| `inv_status` | `invisible` | Näkymätön kavereille – Tila idlauksen aikana: `invisible` = Näkymätön, keskustelu toimii edelleen (suositus) / `offline` = Offline, ilman keskustelua (3.2.9) |
| `inv_after` | `before` | Näkymätön kavereille – Tila sen jälkeen: `before` = Kuten ennen (suositus) / `online` = Verkossa / `away` = Poissa / `busy` = Varattu / `nothing` = Pysy piilossa (3.2.9) |
| `inv_parts` | `playtime, achievements, cards` | Näkymätön kavereille – Piilota minut, kun käynnissä on: `playtime` = Peliaika / `achievements` = Saavutukset / `cards` = Korttien keruu (3.2.9) |
| `inv_paused` | päällä | Näkymätön kavereille – Pysy piilossa pelien ollessa tauolla (3.2.9) |
| `inv_own` | pois | Näkymätön kavereille – Näytä minut, kun pelaan itse (3.2.9) |
| `inv_delay` | 60 | Näkymätön kavereille – Palaa viimeisen pelin jälkeen (sekuntia) [0–3600] (3.2.9) |
| `inv_respect` | päällä | Näkymätön kavereille – Jätä tilani rauhaan, jos vaihdoin sen sillä välin (3.2.9) |
| `inv_strict` | pois | Näkymätön kavereille – Käynnistä pelit vasta, kun olen piilossa (3.2.9) |
| `inv_window` | pois | Näkymätön kavereille – Vain tiettyinä kellonaikoina (3.2.9) |
| `inv_from` | 8 | Näkymätön kavereille – Alkaen (tunti) [0–23] (3.2.9) |
| `inv_to` | 18 | Näkymätön kavereille – Asti (tunti) [0–23] (3.2.9) |
| `inv_tell` | `trouble` | Näkymätön kavereille – Ilmoitus tietokoneella ja puhelimessa: `trouble` = Vain jos jokin menee pieleen / `all` = Joka kerta / `none` = Ei koskaan (3.2.9) |
| `after_action` | `none` | Tietokoneen uni – Kun kaikki on valmista: `none` = Pysyä päällä, `sleep` = Lepotila, `hibernate` = Horrostila, `shutdown` = Sammua |
| `after_parts` | `playtime, achievements, free, cards` | Tietokoneen uni – Näiden on oltava valmiina |
| `after_idle_minutes` / `after_countdown` / `after_snooze` | 10 / 120 / 30 | Tietokoneen uni – Kukaan ei ole koskenut hiireen ja näppäimistöön (minuuttia, 0 = älä tarkista) [0–240] / Lähtölaskenta peruuttamista varten (sekuntia) [30–3600] / ”Myöhemmin” odottaa (minuuttia) [5–480] |
| `after_schedule` / `after_respect` / `after_repeat` | pois / päällä / pois | Tietokoneen uni – Aikataulun tuntien loppu lasketaan valmiiksi / Odota, kun toinen ohjelma pitää tietokoneen hereillä (elokuva, lataus) / Joka kerta (muuten vain kerran, sitten tietokone pysyy taas päällä) |
| `after_window` / `after_from` / `after_to` | pois / 22 / 7 | Tietokoneen uni – Vain tiettyinä kellonaikoina / Alkaen (tunti) / Asti (tunti) |
| `after_desktop` / `after_phone` | päällä / päällä | Tietokoneen uni – Ilmoitus tällä tietokoneella / Ilmoitus puhelimessa |
| `cost_on` | päällä | Sähkökulut – Näytä sähkökulut (3.0.9) |
| `cost_watts` | 60 | Sähkökulut – Tietokoneen tehonkulutus idlauksen aikana (wattia) [1–3000] (3.0.9) |
| `cost_price` / `cost_currency` | 0.373 / `EUR` | Sähkökulut – Hinta kilowattitunnilta [0–10000] / Valuutta (3.0.9) |
| `cost_anyway` | `never` | Sähkökulut – Olisiko tietokone päällä joka tapauksessa?: `never` = Ei, se on päällä vain idlausta varten, `hours` = Kyllä, tiettyinä kellonaikoina, `always` = Kyllä, aina (3.0.9) |
| `cost_from` / `cost_to` | 8 / 23 | Sähkökulut – Joka tapauksessa päällä alkaen (tunti) / Joka tapauksessa päällä asti (tunti) (3.0.9) |
| `cost_days` | `0, 1, 2, 3, 4, 5, 6` | Sähkökulut – Näinä päivinä: `0` = ma, `1` = ti, `2` = ke, `3` = to, `4` = pe, `5` = la, `6` = su (3.0.9) |
| `cost_extra_watts` | 5 | Sähkökulut – Idlauksen lisäkulutus, kun tietokone on päällä joka tapauksessa (wattia) [0–1000] (3.0.9) |
| `cost_parts` | `playtime, achievements` | Sähkökulut – Mitä lasketaan: `playtime` = Peliaika, `achievements` = Saavutukset (3.0.9) |
| `cost_main` | `month` | Sähkökulut – Iso luku: `today` = Tänään, `week` = Viimeiset 7 päivää, `month` = Tämä kuukausi, `year` = Tämä vuosi, `all` = Kaikki kirjattu (3.0.9) |
| `cost_night` | pois | Sähkökulut – Toinen hinta tiettyinä kellonaikoina (yösähkö) (3.0.9) |
| `cost_night_price` / `cost_night_from` / `cost_night_to` | 0.3 / 22 / 6 | Sähkökulut – Toinen hinta kilowattitunnilta [0–10000] / Toinen hinta alkaen (tunti) / Toinen hinta asti (tunti) (3.0.9) |
| `net_watch` | päällä | Internetkatkos – Huomaa, kun internet katkeaa (suositus) (2.5.1) |
| `net_check_minutes` | 1 | Internetkatkos – Tarkista … minuutin välein, onko internet käytössä (1–60, suositus 1) (2.5.1) |
| `net_compare` | päällä | Internetkatkos – Vertaa jälkikäteen Steamiin (suositus) (2.5.1) |
| `net_compare_minutes` | 120 | Internetkatkos – Anna Steamille näin monta minuuttia aikaa raportoida (30–720, suositus 120) (2.5.1) |
| `net_catch_up` | päällä | Internetkatkos – Kuro puuttuva peliaika ja saavutukset kiinni (suositus) (2.5.1) |
| `net_min_minutes` | 2 | Internetkatkos – Ilmoita vain katkoksista, jotka kestävät vähintään näin monta minuuttia (0–120, suositus 2) (2.5.1) |
| `net_note_back` | päällä | Internetkatkos – Kerro, kun internet on palannut (suositus) (2.5.1) |
| `net_note_result` | päällä | Internetkatkos – Kerro, mitä vertailu löysi (suositus) (2.5.1) |
| `net_board` | päällä | Internetkatkos – Näytä tulos kerran tauluna puhelinsovelluksessa (suositus) (2.5.1) |
| `net_desktop` | päällä | Internetkatkos – Ilmoitus tällä tietokoneella (2.5.1) |
| `net_phone` | päällä | Internetkatkos – Ilmoitus puhelimessa (2.5.1) |
| `net_keep` | päällä | Internetkatkos – Pidä historiaa internetkatkoksista. Jokainen katkos kirjataan tämän tietokoneen välimuistitietokantaan: alku, loppu ja kesto sekä se, mitä Steam-vertailu löysi. Tietokone ja puhelin näyttävät ne kohdassa ”Internet ja IP-osoitteet”. (2.8.5) |
| `net_keep_days` | 365 | Internetkatkos – Säilytä katkokset (päivää). 0 = ikuisesti. Enintään 5 000 uusinta katkosta säilytetään. (2.8.5) |
| `net_keep_short` | päällä | Internetkatkos – Kirjaa myös lyhyet katkokset, joista ei tullut ilmoitusta (2.8.5) |
| `net_public_ip` | päällä | Internetkatkos – Selvitä osoite internetissä. Kysyy Cloudflarelta, mistä osoitteesta tämä tietokone tulee, ja vain silloin, kun joku katsoo yleiskatsausta tietokoneella tai puhelimessa. Mitään muuta ei lähetetä. (2.8.5) |

## Kirjasto
| Avain | Oletus | Merkitys |
|---|---|---|
| `include_games` / `include_free` / `include_apps` / `include_tools` / `include_extra` | päällä | mikä lasketaan kirjastoksi |
| `include_demos` | pois | Demot. Pois: mikään demo ei saa peliaikaa, käynnistettiinpä se miten tahansa. Steam itse kertoo, mikä on demo, ei nimi. (4.0.6) |
| `include_unclear` | pois | Nimikkeet, joita Steam ei luokittele. Steam ei kerro, ovatko nämä demoja. Kun tämä on pois päältä, ne eivät saa peliaikaa. (4.0.6) |
| `extra_appids` | tyhjä | käsin lisätyt AppID:t |
| `excluded` | huijauksenestopelit | ei koskaan käynnistetä |
| `hidden_games` | `[]` | Piilotetut pelit (AppID:t) (3.2.2) |
| `hide_places` | `library, tools, files, phone` | Piilota näissä: `library` = Peliaika ja saavutukset, `tools` = Tilastot, raportit ja työkalut, `files` = Tallennukset, kuvakaappaukset ja Workshop, `phone` = Puhelinsovellukset, puhe ja tekoäly (3.2.2) |
| `hide_running` | pois | Näytä piilotettu peli, kun se on käynnissä (3.2.2) |
| `hide_alone` | pois | Älä idlaa piilotettuja pelejä äläkä avaa niiden saavutuksia (3.2.2) |
| `hide_sums` | päällä | Laske piilotetut pelit mukaan summiin ja edistymiseen (3.2.2) |
| `hide_note` | päällä | Näytä listan alla, montako peliä on piilotettu (3.2.2) |
| `auto_refresh_minutes` | 3 | lataa kirjasto uudelleen ajon aikana, 0 = pois |
| `watch_for_new_games` | päällä | valmiustila päättymisen sijaan |
| `pic_library` / `pic_steam_lookup` / `pic_sgdb` | päällä / päällä / päällä | Pelien kuvat – Näytä kuvat kirjaston listassa / Etsi uudempien pelien kuva Steamistä / Täytä aukot SteamGridDB:stä (1.6.8) |
| `sgdb_key` | tyhjä | SteamGridDB-avain. Ilmainen: kirjaudu siellä Steamillä ja kopioi avain API-sivulta. Se tallennetaan salattuna. |
| `pic_sgdb_style` | `any` | SteamGridDB-kuvien tyyli: `any` = Parhaiten arvioitu, mikä tahansa tyyli, `alternate` = Muu grafiikka, `blurred` = Sumea tausta, `white_logo` = Valkoinen logo, `material` = Litteä ja yksinkertainen, `no_logo` = Ilman logoa |
| `pic_sgdb_humor` / `pic_sgdb_nsfw` | pois / pois | Salli vitsikuvat / Salli aikuisille merkityt kuvat |
| `pic_retry_days` | 14 | Etsi puuttuvia kuvia uudelleen (päivän kuluttua), 1–365 |
| `qt_pic_preload` / `qt_pic_prefetch` / `qt_pic_memory_mb` | päällä / päällä / 256 | Python: Lue kaikki tallennetut kuvat muistiin käynnistyksen jälkeen (suositus) / Hae koko kirjaston puuttuvat kuvat hiljaa Steamistä (suositus) / Muistia kuville (Mt, suositus 256), 8–8192 (1.7.2, 1.7.4) |
| `pic_store_lists` | päällä | Näytä kuvat myös kauppahaussa ja Ilmaispaketeissa (1.7.4) |
| `spic_on` / `spic_paused` | pois / pois | Koko Steam-kaupan kuvat / Sinun keskeyttämäsi (1.7.4) |
| `spic_scope` | `store` | Mitkä kuvat: `store` = Koko kauppa (kirjasto ja toivelista ensin), `library` = Vain kirjastoni, `wishlist` = Vain toivelistani (1.7.4) |
| `spic_size` | `normal` | Kuvan koko: `small` = Pieni, 231 x 87 (noin 12 kt kukin), `normal` = Tavallinen, 460 x 215 (noin 42 kt kukin, suositus), `large` = Suuri, 920 x 430 (noin 95 kt kukin) (1.7.4) |
| `spic_games` / `spic_dlc` / `spic_demos` / `spic_software` / `spic_other` / `spic_soon` | päällä / päällä / päällä / päällä / päällä / päällä | Pelien kuvat / DLC:iden kuvat / Demojen kuvat / Ohjelmistojen kuvat / Kaikki muu (soundtrackit, videot, modit, laitteisto) / Myös vielä julkaisemattomat (1.7.4) |
| `spic_min_reviews` | 0 | Vain pelit, joilla on vähintään näin monta arvostelua (0 = kaikki) (1.7.4) |
| `spic_folder` | "" | Missä näitä kuvia säilytetään (1.7.4) |
| `spic_cap_gb` / `spic_min_free_gb` | 0 / 5 | Tilaa näille kuville enintään (Gt, 0 = ei rajaa) / Jätä asemalle aina näin paljon vapaaksi (Gt) (1.7.4) |
| `spic_parallel` / `spic_per_second` / `spic_mbit` | 6 / 20 / 0 | Kuvia yhtä aikaa (suositus 6) / Kuvia sekunnissa enintään (suositus 20, säästää Steamin palvelimia) / Nopeusraja (Mbit/s, 0 = ei) (1.7.4) |
| `spic_when` | `always` | Milloin ladataan: `always` = Aina, taustalla (suositus), `idle` = Vain kun sovelluksella ei ole muuta tekemistä, `window` = Vain tiettyinä kellonaikoina (1.7.4) |
| `spic_from_hour` / `spic_to_hour` | 22 / 7 | Alkaen (tunti, 0–23) / Asti (tunti, 0–23) (1.7.4) |
| `spic_pause_playing` / `spic_refresh_days` | päällä / 90 | Tauko, kun pelaan (suositus) / Etsi muuttuneita kuvia tämän ajan jälkeen (päivää, 0 = ei koskaan) (1.7.4) |
| `family_enabled` / `include_family` / `family_show_all` / `family_owner_column` / `family_playtime` | päällä / päällä / päällä / päällä / päällä | Steam-perhe (lainatut pelit) (1.6.9) – Lue Steam-perhe / Perhe (lainattu) / Listaa myös lainattavissa olevat pelit, joita en ole koskaan pelannut / Näytä ”Omistaja”-sarake kirjastossa / Lue, kuka pelasi mitäkin peliä ja milloin |
| `family_idle` / `family_achievements` | pois / pois | Idlaa lainattuja pelejä (peliaika) / Avaa saavutuksia lainatuissa peleissä |
| `family_quiet_days` | 14 | Jätä peli rauhaan, jos muut pelasivat sitä … viime päivän aikana (0 = pois) [0–365] |
| `family_min_copies` | 1 | Vain pelit, joita perhe omistaa vähintään … kappaletta [1–6] |
| `family_max_parallel` | 0 | Lainattuja pelejä yhtä aikaa (0 = ei lisärajaa) [0–32] |
| `family_guard_own_days` | 0 | Jätä rauhaan myös omat jaetut pelini, jos muut ovat pelanneet niitä … viime päivän aikana (0 = pois) [0–365] |
| `family_skip_members` | tyhjä | Älä koskaan idlaa näiden henkilöiden pelejä (Nimiä tai SteamID64-tunnuksia pilkuin erotettuina) |
| `family_refresh_hours` | 24 | Kysy Steamiltä uudelleen … tunnin kuluttua [1–720] |

## Peliaika
| Avain | Oletus | Merkitys |
|---|---|---|
| `skip_above_hours` | 100 | tavoitepeliaika, 0 = ei tavoitetta |
| `hours_per_game` | 12 | yläraja ajoa kohti, 0 = ei mitään |
| `max_parallel` | 30 | pelejä yhtä aikaa (1–32) |
| `slot_share` | pois | Käytä vapaat saavutuspaikat peliaikaan |
| `slot_share_total` | 32 | Paikkoja molemmille tiloille yhteensä (1–32) |
| `slot_share_pick` | `most_left` | Mikä peli tekee tilaa: `most_left` = Kauimpana tavoitteestaan / `least_left` = Lähimpänä tavoitettaan / `newest` = Viimeksi käynnistetty / `longest_run` = Pisimpään käynnissä ollut |
| `slot_share_same_game` | päällä | Jos odottava peli itse idlaa, se käyttää omaa paikkaansa |
| `playlist_active` | `""` | Mitä on käynnissä (2.0.8): `""` = Koko kirjasto / `@paid` = Vain maksulliset pelit / `@free` = Vain ilmaiset pelit / `@free_first` = Ilmaiset pelit ensin, sitten maksulliset / `@paid_first` = Maksulliset pelit ensin, sitten ilmaiset / `@touch` = Pelaa jokaista peliä muutama minuutti (3.0.3) / `id` = Soittolistat |
| `playlists` | `[]` | Soittolistat: `name`, `games` (≤ 32), `goal` = `endless` (kunnes pysäytät sen) / `total` (kunnes jokaisella pelillä on X h) / `each` (X h peliä kohti, sitten loppu) / `app` (tavoite asetuksista), `hours`, `parallel` (Pelejä yhtä aikaa (0 = automaattinen)), `order` = `list` (kuten tällä listalla) / `app` (kuten kirjaston yläpuolella valittu), `excluded` (Käytä myös poissulkulistan pelejä) |
| `playlist_paid` | `goal: app` | Vain maksulliset pelit: `goal`, `hours`, `parallel`, `unsold` (Myös pelit, joita Steam ei enää myy (hinta tuntematon)) |
| `playlist_split` | `goal: app` | Ilmaiset pelit ensin, sitten maksulliset / Maksulliset pelit ensin, sitten ilmaiset / Vain ilmaiset pelit: `goal`, `hours`, `parallel`, `fill` (Anna alemman taulukon käyttää paikat, jotka ylempi jättää tyhjiksi), `unknown` (Pelit ilman hintaa), `family` (Perheeltä lainatut pelit) = `free` / `paid` / `skip` (3.0.3) |
| `touch_minutes` | `5` | Pelaa jokaista peliä muutama minuutti: Minuutteja peliä kohti, 1–600 (3.0.3) |
| `touch_games` | `all` | Mitkä pelit: `all` = Kaikki pelit sekaisin / `free_first` / `paid_first` / `free` / `paid` (3.0.3) |
| `touch_extra_minutes` | `1` | Lisäminuutit, 0–30. Steam laskee kokonaisia minuutteja ja hieman myöhässä. Pienellä varalla tavoite täyttyy varmasti. (3.0.3) |
| `touch_parallel` | `0` | Pelaa jokaista peliä muutama minuutti: Pelejä yhtä aikaa (0 = automaattinen), 0–32 (3.0.3) |
| `run_save_restart` | `all` | Kun tallennat pelien ollessa käynnissä: `all` = Pysäytä kaikki pelit ja käynnistä ne sitten uudelleen / `needed` = Käynnistä uudelleen vain pelit, joiden aika muuttuu. Koskee asetuksia, joissa on Tallenna-painike. Pelien käynnissäoloaika lasketaan kummassakin tapauksessa. (3.1.6) |
| `plan_active` | `""` | Mikä suunnitelma on käynnissä: `id` (3.1.7) |
| `plans` | `[]` | Suunnitelma koostuu lohkoista, jotka kulkevat peräkkäin. Jokainen lohko kertoo, mitkä pelit, kuinka kauan ja missä järjestyksessä. `name`, `blocks`: `games` = `all` / `paid` / `free` / `list:id`; `goal` = `hours` / `random` / `each` / `price` / `combo` / `beat` / `touch` / `list` / `endless`; `hours`, `cap`, `low`, `high`, `share`, `minutes`, `parallel`, `order`, `wait`, `remember` (3.1.7) |
| `list_start_tab` | `all` | Näkymän ensimmäinen lista: `all` = Kaikki / `open` = Avaamatta / `done` = Valmiit / `skipped` = Ohitettu (3.0.3) |
| `list_start_when` | `switch` | Milloin se valitaan: `switch` = Joka kerta, kun siirryt näkymään / `start` = Vain ohjelman käynnistyessä, sitten kukin näkymä muistaa listansa (3.0.3) |
| `list_start_playtime` | `""` | Näkymän ensimmäinen lista – Peliaika: `""` = Sama kuin kaikissa näkymissä (3.0.3) |
| `list_start_achievements` | `""` | Näkymän ensimmäinen lista – Saavutukset: `""` = Sama kuin kaikissa näkymissä / `checked` = Tarkistettu (3.0.3) |
| `list_start_free` | `""` | Näkymän ensimmäinen lista – Ilmaispaketit: `""` = Sama kuin kaikissa näkymissä (3.0.3) |
| `slot_share_resume` | `first` | Keskeytetyt pelit jatkuvat: `first` = ensin, ennen kaikkia muita / `queue` = tavallisessa järjestyksessä |
| `slot_share_batch` | 1 | Tee tilaa, kun näin monta peliä odottaa |
| `slot_share_wait_minutes` | 60 | … tai näin monen odotusminuutin jälkeen (0 = ei koskaan) |
| `slot_share_keep_minutes` | 5 | Älä keskeytä pelejä, jotka valmistuvat tämän ajan sisällä (minuuttia) |
| `slot_share_min_run_minutes` | 0 | Anna jokaisen pelin olla käynnissä vähintään (minuuttia) |
| `slot_share_return_seconds` | 30 | Palauta paikka tämän ajan jälkeen (sekuntia) |
| `slot_share_slow_minutes` | 30 | Avaaminen lasketaan hitaaksi alkaen (minuuttia peliä kohti) |
| `slot_share_slow_max` | 0 | Hitaita avauksia yhtä aikaa (0 = ei lisärajaa) |
| `playtime_order` | `least_left` | järjestys |
| `target_mode` | `hours` | `hours`, `price`, `combo`, `beat` |
| `price_source` / `price_goal` / `price_max_hours` / `price_country` / `itad_key` | `regular` / 0.00 / 0 / `DE` / tyhjä | tuntihinnan tavoite |
| `paid_on` | pois | Maksetut hinnat – Lue ostohistoria itsestään (3.3.0) |
| `paid_days` | 1 | Maksetut hinnat – Lue uudelleen (päivän kuluttua) [1–30] (3.3.0) |
| `paid_else` | `regular` | Maksetut hinnat – Pelit, joiden ostoa ei tunneta: `regular` = Käytä Steamin normaalihintaa / `current` = Käytä tämänpäiväistä Steam-hintaa / `none` = Jätä ne pois (3.3.0) |
| `paid_split` | `price` | Maksetut hinnat – Useita pelejä yhdessä ostossa: `price` = Jaa normaalihintojen mukaan / `even` = Jaa tasan (3.3.0) |
| `paid_dlc` | pois | Maksetut hinnat – Lisää DLC:t ja ääniraidat pelinsä hintaan (3.3.0) |
| `paid_gifts` | päällä | Maksetut hinnat – Laske muille annetut lahjat kuluiksi (3.3.0) |
| `paid_ingame` | päällä | Maksetut hinnat – Laske pelien sisäiset ostot kuluiksi (3.3.0) |
| `paid_guard` | päällä | Maksetut hinnat – Hyvityssuoja laskee todellisesta ostopäivästä (3.3.0) |
| `paid_tell` | `deadline, cheaper` | Maksetut hinnat – Ilmoita minulle: `deadline` = Hyvitysaika päättyy pian / `cheaper` = Peli, jonka voin vielä palauttaa, halpeni (3.3.0) |
| `paid_tell_days` | 2 | Maksetut hinnat – Kerro ennen määräaikaa (päivää) [1–13] (3.3.0) |
| `paid_cheaper` | 20 | Maksetut hinnat – Kerro, kun halvempi vähintään näin monta prosenttia [1–90] (3.3.0) |
| `paid_desktop` | päällä | Maksetut hinnat – Ilmoitus tällä tietokoneella (3.3.0) |
| `paid_phone` | päällä | Maksetut hinnat – Ilmoitus puhelimessa (3.3.0) |
| `beat_kind` / `beat_next_best` / `beat_factor` / `beat_extra_hours` / `beat_min_hours` / `beat_max_hours` / `beat_min_reports` / `beat_missing` | `main` / `true` / 100 / 0 / 0 / 0 / 1 / `skip` | läpipeluuaika tavoitteena (1.6.4) |
| `igdb_client_id` / `igdb_client_secret` / `beat_column` / `beat_cache_days` | – / – / `true` / 30 | IGDB-yhteys, kirjaston sarake, päiviä ennen kuin IGDB:ltä kysytään uudelleen (1.6.4) |
| `refund_guard` / `refund_guard_days` / `refund_guard_hours` | päällä / 14 / 2.0 | Hyvityssuoja |
| `licence_check` / `licence_retry_days` | päällä / 7 | Jätä pois pelit, joihin ei ole lisenssiä / Kysy Steamiltä uudelleen (päivän kuluttua) [1–365] (1.7.5) |
| `dlc_check` | päällä | Jätä pois saavutukset DLC:istä, joita tilillä ei ole (2.4.5) |
| `dlc_archived` | päällä | Jätä pois myös arkistoidut saavutukset (2.4.5) |
| `dlc_button` | päällä | Näytä ”Puuttuvat DLC:t” listan yläpuolella (2.4.5) |
| `dlc_prices` | päällä | Selvitä, mitä puuttuvat DLC:t maksavat (2.4.5) |
| `dlc_retry_days` | 7 | Tarkista tällaiset pelit uudelleen (päivän kuluttua) (2.4.5) |
| `dlc_click_minutes` | 10 | Tarkista uudelleen, kun DLC on avattu Steamissä (minuuttia) (2.4.5) |
| `dlc_price_hours` | 24 | Säilytä puuttuvien DLC:iden hinnat (tuntia) (2.4.5) |
| `achs_on` | päällä | Sivu ”Sarjat” saavutusikkunassa (2.5.9) |
| `achs_run` | päällä | Automaattiajo noudattaa tavoitteita (2.5.9) |
| `achs_goal` | 100 | Tavoite sarjaa kohti (%) (2.5.9) |
| `achs_goal_dlc` | 100 | Tavoite DLC-sarjaa kohti (%) (2.5.9) |
| `achs_pick` | yhteiset | Mitkä tulevat ensin, kun tavoite on alle 100 %: `common` = Yleisimmät ensin (suositus), `rare` = Harvinaisimmat ensin, `order` = Pelin omassa järjestyksessä, `random` = Satunnainen (2.5.9) |
| `achs_sort` | steam | Sarjojen järjestys: `steam` = Kuten Steamissä, `name` = Nimen mukaan, `least` = Vähiten edistyneet ensin, `most` = Eniten edistyneet ensin, `size` = Suurin sarja ensin (2.5.9) |
| `achs_show` | kaikki | Aluksi näytettävät sarjat: `all` = Kaikki sarjat, `open` = Vielä tekemättä, `done` = Tavoitteessaan, `closed` = Tavoittamattomissa (2.5.9) |
| `achs_single` | päällä | Myös peleille, joissa on vain yksi sarja (2.5.9) |
| `achs_column` | päällä | Sarake ”Sarja” saavutuslistassa (2.5.9) |
| `achs_english` | pois | Sarjojen nimet englanniksi (2.5.9) |
| `pause_when_playing` / `pause_ignore` | päällä / tyhjä | tauko, kun pelaat |
| `limit_watch` | päällä | Kerro, kun käynnistän itse pelin ja kaikki Steam-paikat ovat varattuja (1.9.9) |
| `limit_watch_action` | `room` | Mitä silloin tapahtuu: `tell` = Ilmoita vain minulle / `room` = Kerro minulle, ja idlattava peli tekee tilaa |
| `limit_watch_pick` | `most_left` | Mikä peli tekee tilaa: `most_left` = Kauimpana tavoitteestaan / `least_left` = Lähimpänä tavoitettaan / `newest` = Viimeksi käynnistetty / `longest_run` = Pisimpään käynnissä ollut |
| `limit_watch_total` | 32 | Lasketaan täydeksi, kun pelejä on enemmän kuin (1–32) |
| `limit_watch_seconds` | 5 | Tarkistusväli (sekuntia) |
| `limit_watch_after_seconds` | 0 | Vasta kun pelini on ollut käynnissä (sekuntia) |
| `limit_watch_repeat_minutes` | 0 | Muistuta minua (minuutin välein, 0 = kerran peliä kohti) |
| `limit_watch_desktop` | päällä | Ilmoitus tällä tietokoneella |
| `limit_watch_phone` | päällä | Ilmoitus puhelinsovelluksessa |
| `limit_watch_room_default` | päällä | Kertaluonteinen vaihto arvoon `room` (2.1.7) on tehty |
| `other_device_enabled` / `other_device_action` / `other_device_modes` | päällä / `pause` (`notify`) / `playtime, achievements, cards` | Pelaaminen toisella laitteella |
| `other_device_check_seconds` / `other_device_resume_minutes` / `other_device_error_minutes` | 60 / 2 / 15 | Sekunteja kahden tarkistuksen välillä / Minuutteja odotusta pelin päätyttyä / Jatka näin monen minuutin jälkeen ilman vastausta (0 = odota edelleen) |
| `other_device_devices` / `other_device_profile` / `other_device_nonsteam` / `other_device_skip_devices` | päällä / päällä / pois / tyhjä | Kysy Steamiin kirjautuneilta laitteiltani (Steam-kirjautuminen) / Kysy Steam-profiililta (Web API -avain) / Laske myös muut kuin Steam-pelit (vain laitelista) / Laitteet, joita ei lasketa |
| `rank_card` | päällä | Näytä sijametsästäjä tilastosivulla (1.9.5) |
| `rank_cards_first` | päällä | Näytä lukukortit sijametsästäjän yläpuolella (3.0.1) |
| `rank_view` | `all` | Lähtölaskenta ja tavoitteet koskevat: `all` = Kaikki / `paid` = Vain maksulliset pelit / `known` = Steam laskee (2.4.9) |
| `rank_table` | päällä | Näytä taulukko ”kaikki / vain maksulliset pelit” (2.4.9) |
| `rank_goal_mode` | `list` | Tavoitteet: `list` = listalta / `step` = aina näin monen tunnin välein |
| `rank_goals` | `10000; 20000; 50000; 100000; 250000; 500000; 1000000` | Tavoitteiden lista. Puolipisteillä erotettuina, 50k käy. Nimi tekee siitä kilpailijan: Kaveri = 40k. Kilpailijat lasketaan molemmissa tiloissa. |
| `rank_step_hours` | 2000 | Tavoite … tunnin välein |
| `rank_step_rows` | 5 | Montako niistä näytetään |
| `rank_far_goal` | 100000 | Toinen tavoite sen vieressä, tunteina (0–100000000). Kaukainen tavoite omalla lähtölaskennallaan seuraavan askeleen vieressä. 0 poistaa sen käytöstä; saavutettuna se katoaa. |
| `rank_stripes` | `rows` | Varjosta sijojen ja tavoitteiden listaa: `rows` = joka toinen rivi / `columns` = joka toinen sarake / `both` = rivit ja sarakkeet / `off` = ei lainkaan (3.0.1) |
| `rank_clock` | `seconds` | Lähtölaskenta: `seconds` = sekunnilleen / `minutes` = minuutilleen / `days` = päivissä |
| `rank_titles` | päällä | Näytä arvonimeni |
| `rank_decimals` | 3 | Kokonaispeliajan desimaalit (0–20). Tilastosivun ja puhelinsovelluksen isolle luvulle; pienet kortit pysyvät lyhyinä. Steam itse laskee vain minuutteja, ohjelma laskee kaiken tarkemman livenä. Sen kello päättyy nanosekunteihin: ps, fs ja niitä pienemmät ovat silkkaa näytöstä. |
| `rank_split` | päällä | 4 desimaalista alkaen jaettuna tunteihin, minuutteihin, sekunteihin, millisekunteihin ja niin edelleen |
| `rank_live_rate` | 10 | Päivityksiä sekunnissa, kun jaettu osiin (1–30) |
| `rank_days` | `total` | Muunna kokonaispeliaika sen alla päiviksi: `total` = Päivät desimaaleilla (730,4 päivää) / `split` = Päivät, tunnit, minuutit ja sekunnit / `off` = Pois |
| `rank_pace` | `auto` | Tahti: `auto` = automaattinen / `measured` = sovelluksen mittaama / `two_weeks` = Steamin kaksi viime viikkoa / `plan` = paras tapaus (kaikki paikat ympäri vuorokauden) |
| `rank_window_days` | 7 | Mittaa viimeisiltä … päivältä |
| `rank_min_hours` | 12 | Luota mittaukseen … tunnin jälkeen |
| `rank_history_days` | 0 | Säilytä mitattu historia … päivää. 0 = ikuisesti. Historia on yksi luku tunnissa, myöhemmin yksi päivässä. |
| `rank_count_free` | päällä | Laske ilmaiset pelit mukaan |
| `rank_count_apps` | päällä | Laske ohjelmat mukaan |
| `rank_count_tools` | päällä | Laske työkalut mukaan (4.0.6) |
| `rank_count_family` | pois | Laske perheeltä lainatut pelit mukaan |
| `rank_paid_unsold` | pois | Laske pelit, joita ei enää myydä, maksullisiksi (2.4.9) |
| `rank_ladder` | pois | Kysy sijoitukseni Steam Ladderilta. Lähettää Steam ID:si ja avaimesi osoitteeseen steamladder.com, ei mitään muuta. Kaikki yllä oleva toimii ilman sitä. (2.1.2) |
| `ladder_key` | `""` | Steam Ladder -avain. Saat sen tililtäsi osoitteessa steamladder.com. Se tallennetaan salattuna. |
| `rank_ladder_area` | `country` | Näytä kilpailijat alueelta: `country` = maani / `region` = alueeni (3.0.0) / `world` = koko maailma |
| `rank_ladder_minutes` | 10 | Lataa luvut Steam Ladderista uudelleen … minuutin välein. 0 = vain painikkeella. (3.0.0) |
| `rank_ladder_rows` | 5 | Näytettäviä kilpailijoita |
| `rank_ladder_patron` | pois | Tuen Steam Ladderia Patreonissa. Steam Ladder päivittää silloin profiilisi itse joka tunti. Sovellus ei enää käynnistä sitä, se vain lataa luvut. (4.0.7) |
| `rank_ladder_refresh` | päällä | Pyydä Steam Ladderia lukemaan profiilini uudelleen ennen kysymistä. Ilman tätä sijoituksesi voi perustua vanhoihin tunteihin. Enintään 4 tunnin välein. (2.9.2) |
| `rank_ladder_refresh_hours` | 4 | Lueta tuntini uudelleen … tunnin välein. Kiinteinä aikoina, keskiyöstä laskien. 4 = klo 0, 4, 8, 12, 16 ja 20. Jos Steam Ladder kieltäytyy, sovellus yrittää joka minuutti uudelleen. (3.0.0) |
| `rank_places` | päällä | Näytä seuraavat sijat, myös kaukana sadan parhaan alapuolella (2.9.2) |
| `rank_place_rows` | 5 | Montako seuraavaa sijaa näytetään (2.9.2) |
| `rank_place_step` | 0 | Sijojen väli. 1 = jokainen sija erikseen. 0 = automaattinen: pyöreitä lukuja, jotka sopivat sijoitukseesi. (2.9.2) |
| `rank_place_since` | `day` | Vertaa sijoitustani: `day` = edelliseen päivään, `week` = viikon takaiseen, `month` = kuukauden takaiseen, `start` = aivan ensimmäiseen katsomiseen (2.9.2) |
| `party_on` | päällä | Juhli, kun kokonaispeliaika saavuttaa tavoitteen (3.0.7) |
| `party_goals` | `20000` | Juhlittavat tavoitteet. Erota ne merkillä ; ja anna halutessasi nimi: 20k; Puolivälissä = 50000 (3.0.7) |
| `party_source` | `own` | Juhli: `own` = vain näitä tavoitteita / `countdown` = takaa-ajolaskimen tavoitteita / `both` = molempia (3.0.7) |
| `party_view` | `all` | Kokonaisaika, joka lasketaan: `all` = Kaikki / `paid` = Vain maksulliset pelit / `known` = Steam laskee (3.0.7) |
| `party_late_days` | 7 | Pidä juhlat jälkikäteen enintään … päivää myöhemmin. Tavoitteille, jotka ohitettiin ennen kuin sovellus ehti juhlia niitä. 0 = ei koskaan. (3.0.7) |
| `party_show` | `note` | Tietokoneella: `note` = pieni ilmoitus, jossa on painike / `open` = kuva heti, jos ikkuna on etualalla / `off` = ei mitään, vain rivi tilastoihin (3.0.7) |
| `party_animate` | päällä | Anna hieman konfettia sataa (3.0.7) |
| `party_wait_play` | päällä | Odota, kun pelaan itse (3.0.7) |
| `party_quiet` | päällä | Odota hiljaisen ajan yli (3.0.7) |
| `party_quiet_from` | 22 | Hiljaista alkaen (tunti) (3.0.7) |
| `party_quiet_to` | 8 | Hiljaista asti (tunti) (3.0.7) |
| `party_phone` | päällä | Kerro myös puhelinsovellukselle (3.0.7) |
| `party_humor` | päällä | Yksi kuiva lause luvun alle (3.0.7) |
| `party_pic_form` | `wide` | Muoto: `wide` = leveä (1920 × 1080) / `square` = neliö (1080 × 1080) / `story` = pysty (1080 × 1920) (3.0.7) |
| `party_pic_look` | `auto` | Värit: `auto` = kuten ikkuna / `dark` = tumma / `light` = vaalea (3.0.7) |
| `party_pic_name` | – | Nimi kuvaan. Jätä tyhjäksi, niin kuvaan ei tule nimeä. (3.0.7) |
| `party_pic_date` | päällä | Päivämäärä kuvaan (3.0.7) |
| `party_pic_days` | päällä | Yhtäjaksoiset päivät kuvaan (3.0.7) |
| `party_pic_games` | päällä | Pelien määrä kuvaan (3.0.7) |

## Saavutukset
| Avain | Oletus | Merkitys |
|---|---|---|
| `achievements_max_parallel` | 1 | pelejä kerralla |
| `achievements_max` | 0 | enintään peliä kohti, 0 = kaikki |
| `achievements_delay_seconds` / `achievements_delay_max_seconds` | 0 / 0 | tauko saavutusten välissä |
| `achievements_natural` | pois | yleiset ensin |
| `ach_pace_mode` | `manual` | Järjestys ja tauot: `manual` = Manuaalinen (oma tauko sekunteina) / `global` = Maailmanlaajuisista avausosuuksista / `friend` = Kuten kaverin julkisessa profiilissa |
| `ach_pace_basis` | `game` | Aika annetaan muodossa `game` = tunteja peliä kohti / `achievement` = minuutteja keskimäärin saavutusta kohti |
| `ach_pace_hours` | 10 | Tunteja pelin kaikkiin saavutuksiin |
| `ach_pace_minutes` | 15 | Minuutteja saavutusta kohti (keskimäärin) |
| `ach_pace_even_share` | 25 | Tasaisesti jaetun ajan osuus (%) |
| `ach_pace_jitter` | 30 | Jokaisen tauon satunnainen vaihtelu (± %) |
| `ach_pace_min_gap_seconds` | 20 | Lyhin tauko (sekuntia) |
| `ach_pace_max_gap_minutes` | 180 | Pisin tauko (minuuttia, 0 = ei rajaa) |
| `ach_pace_first_delay_minutes` | 5 | Odotus ennen ensimmäistä saavutusta (minuuttia) |
| `ach_pace_friend` | – | Kaveri (SteamID64, profiililinkki tai oma nimi) |
| `ach_pace_friend_speed` | 1 | Nopeus (2 = kaksi kertaa kaveria nopeammin) |
| `ach_pace_missing` | `global` | Saavutukset, joita kaverilla ei ole: `global` = avaa lopuksi maailmanlaajuisen osuuden mukaan / `blend` = avaa välissä siinä kohdassa, johon maailmanlaajuinen osuus sopii / `skip` = jätä ne lukituiksi |
| `ach_pace_fallback` | `global` | Kun profiili ei näytä pelistä mitään: `global` = käytä maailmanlaajuisia avausosuuksia / `skip` = jätä peli rauhaan |
| `ach_pace_more` | – | Lisää profiileja (pilkuilla erotettuina) (2.5.4) |
| `ach_pace_pick` | `first` | Kun profiileja on useita: `first` = ota ensimmäinen sopiva / `most` = ota se, jossa on eniten saavutuksia (2.5.4) |
| `ach_pace_take` | `both` | Ota profiilista: `both` = järjestys ja tauot / `order` = vain järjestys (2.5.4) |
| `ach_pace_stretch` | `speed` | Yhden pelin kesto: `speed` = kuten profiilissa, nopeudella muutettuna / `total` = venytä tai lyhennä alla asetettuun aikaan (2.5.4) |
| `ach_pace_min_cover` | 20 | Saavutuksia, joilla profiilissa on oltava avausaika (%, 0 = mikä tahansa) (2.5.4) |
| `ach_pace_max_bulk` | 50 | Ohita profiili, jos yhdellä hetkellä tuli enemmän (%, 100 = ei koskaan) (2.5.4) |
| `ach_pace_keep_days` | 30 | Säilytä mallit (päivää, 0 = kysy Steamiltä joka kerta) (2.5.4) |
| `ach_pace_night` | pois | Älä avaa mitään yöllä (2.5.4) |
| `ach_pace_night_from` | 23 | Hiljaista alkaen (tunti) (2.5.4) |
| `ach_pace_night_to` | 7 | Hiljaista asti (tunti) (2.5.4) |
| `ach_pace_night_spread` | 45 | Jatka satunnaisesti enintään … minuuttia yön jälkeen (2.5.4) |
| `ach_pace_games` | – | Oma profiili tälle pelille (2.5.4) |
| `ach_fast_*` | `effort`, 0, 0, 0 … | Nopeimmat 100 %: järjestys (`effort`, `rarest`, `open`, `progress`, `hours`), avoimia saavutuksia enintään, pienin prosentti, pienin edistyminen, mitkä pelit jätetään pois, harvinaisten paino |
| `ach_rates_days`, `ach_scan_parallel`, `ach_scan_delay_ms` | 30, 4, 200 | Kuinka kauan maailmanlaajuiset prosentit pysyvät tuoreina, yhtä aikaa luettavat pelit, tauko kahden pyynnön välissä |
| `ach_guide_*` | `steam` | Oppaiden haku: sivusto (`steam`, `google`, `duckduckgo`, `bing`, `youtube`, `custom`), oma osoite, lisäsanat, tarkka lause, järjestys Steamissä |
| `ach_chart_*` | 90, `day`, `auto` | Kaavio: ajanjakso päivinä (0 = kaikki), pylväs kutakin kohti: `day`/`week`/`month`/`year`, lähde, logaritminen asteikko, juokseva summa |
| `ach_count_library` | päällä | laske kirjaston jokainen saavutus |
| `ach_count_steam` | päällä | laske kuten Steam-profiili (1.0.9) |
| `ach_table_on` | päällä | Näytä Saavutukset-välilehdellä taulukko ”kirjasto, ilmaispaketit, koko Steam” (2.2.1) |
| `ach_table_games` | päällä | Sarake pelien määrälle (2.2.1) |
| `ach_table_have` | päällä | Sarake sille, mitä sinulla jo on (2.2.1) |
| `ach_table_gone` | pois | Laske mukaan myös pelit, joita ei enää myydä (2.2.1) |
| `ach_table_only_games` | pois | ”Kaikki Steamin pelit”: vain oikeat pelit, ei demoja eikä ohjelmistoja (2.2.1) |
| `perfect_on` | `true` | Seuraa pelejä, joissa on 100 % (3.2.0) |
| `perfect_hours` | `12` | Katso (tunnin välein) (1–168) (3.2.0) |
| `perfect_tell` | `["new", "gone"]` | Ilmoita minulle: `new` Uusia saavutuksia lisättiin / `gone` Saavutukset nollattiin / `back` Pelissä on taas 100 % (3.2.0) |
| `perfect_min` | `1` | Ilmoita, kun uusia saavutuksia on vähintään (1–100) (3.2.0) |
| `perfect_again` | `"run"` | Milloin saavutustila avaa uudet: `run` Kun se on seuraavan kerran käynnissä / `wait` Vasta muutaman päivän päästä / `hand` Vain kun sanon niin (3.2.0) |
| `perfect_wait_days` | `7` | Odota näin monta päivää (1–90) (3.2.0) |
| `perfect_family` | `false` | Myös Steam-perheeltä lainatut pelit (3.2.0) |
| `perfect_keep_days` | `365` | Pidä listalla pelit, joissa on taas 100 % (päivää) (0–3650) (3.2.0) |
| `perfect_desktop` | `true` | Ilmoitus tällä tietokoneella (3.2.0) |
| `perfect_phone` | `true` | Ilmoitus puhelimessa (3.2.0) |
| `catalog_cache` | pois | tallenna välimuistiin vastaukset jokaisesta Steamin sovelluksesta, ei vain kirjastostasi (1.1.9) |
| `cache_dir` | tyhjä | oma kansio kaikille välimuisteille; tyhjä = `<data folder>\cache` (1.1.9) |
| `log_dir` | tyhjä | oma kansio lokitiedostoille; tyhjä = datakansio (1.8.3) |
| `move_compare` | `content` | miten siirrettyä kopiota verrataan: `content` tai `size` (1.8.3) |
| `move_originals` | `delete` | alkuperäiset siirron jälkeen: `delete` tai `keep` (1.8.3) |
| `connect_settings` | `old` | kenen asetukset pätevät, kun vanha kansio yhdistetään: `old` (kansion) tai `new` (tämän tietokoneen) (2.1.5) |
| `achievements_order` | `progress` | järjestys |

## Ilmaispaketit
| Avain | Oletus | Merkitys |
|---|---|---|
| `free_include_games` / `_demos` / `_dlc` / `_software` / `_soundtracks` / `_mods` | päällä/pois/päällä/päällä/pois/pois | lajit |
| `free_only_achievements` / `free_only_trading_cards` | päälle / pois | ominaisuudet |
| `free_skip_owned` / `free_owned_from_steam` / `free_precheck` / `free_skip_ignored` | päällä | tarkistukset ennen lunastusta |
| `free_only_wishlist` / `free_only_promos` | pois | rajaus |
| `free_reload_search` / `free_reload_details` / `free_reload_auto_skips` / `free_reload_manual_skips` | päällä / päällä / päällä / pois | 🔄 Lataa uudelleen -ikkuna: mitä tyhjennetään (viimeisin valinta muistetaan) |
| `free_window_limit` / `free_window_minutes` / `free_cooldown_minutes` | 30 / 90 / 91 | Steamin aktivointiraja |
| `free_random_checks` | 2 | satunnaisia paketteja, jotka ratkaisevat kieltäytymisen jälkeen, 0 = kunnes yksi toimii |
| `free_request_delay` | 1.5 | sekunteja pyyntöjen välissä |
| `free_include_playtests` / `free_playtest_request` | pois / pois | pelitestit tyyppinä; pyydä pääsyä suljettuihin |
| `free_min_rating` / `free_min_reviews` / `free_keep_unrated` / `free_rating_from_base` | 0 / 0 / pois / päällä | vähimmäisarvosana prosentteina, arvostelujen vähimmäismäärä, säilytä arvostelemattomat, käytä peruspelin arvosanaa |
| `free_tags_include` / `free_tags_exclude` / `free_tags_mode` | – / – / mikä tahansa | Halutut Steam-tunnisteiden ID:t / ei-toivotut; `any` tai `all` niistä |
| `free_languages` / `free_languages_mode` / `free_language_audio` / `free_keep_unknown` | – / mikä tahansa / pois / päällä | Steamin kielinumerot; `any` tai `all`, vain täysi ääniraita, säilytä ne, joista ei ole tietoja |
| `free_pause_when_playing` / `free_pause_resume_minutes` | päällä / 0 | keskeytä lunastus, kun pelaat; lisäminuutteja pelin sulkemisen jälkeen |
| `free_watch_hours` / `free_watch_claim` | 0 / päällä | vahti |
| `free_live` / `free_live_minutes` | päällä / 5 | lue Steamin muutosluettelo; minuutteja kahden katsomisen välissä (1–1440) |
| `free_live_first` / `free_live_tell` | kaikki / kaikki | mikä menee eteen / mistä ilmoitetaan: `all`, `timed` (vain ne, joilla on päättymispäivä), `off` |
| `free_live_claim` | pois | lisää löydöt heti, myös kun Ilmaispaketit ei ole käynnissä |
| `free_live_unreleased` / `free_live_recheck_hours` / `free_live_keep_days` | päällä / 6 / 30 | muista paketit, joita ei ole vielä julkaistu; katso niitä uudelleen … tunnin välein; unohda löytö … päivän jälkeen |
| `free_live_catalog` | päällä | kirjoita muuttuneet pelit Steam-luetteloon (vaatii asetuksen `catalog_cache`) |
| `free_dlc` | päällä | Etsi kaikkien pelien ilmaiset DLC:t (2.4.6) |
| `free_dlc_own` | päällä | Myös pelit, jotka sinulla jo on (2.4.6) |
| `free_dlc_first` | uusi | Jonon kärkeen: `new` = Juuri lisättyjen pelien DLC:t, `all` = Kaikki ilmaiset DLC:t, `off` = Ei mitään, säilytä listan järjestys (2.4.6) |
| `free_dlc_claim` | uusi | Lisää ilman ”Käynnistä”-painallusta: `new` = Heti, kun niiden peli on lisätty, `all` = Kaikki, `off` = Ei koskaan, vain kun Ilmaispaketit on käynnissä (2.4.6) |
| `free_dlc_always` | päällä | Myös silloin, kun DLC:t on yllä otettu pois käytöstä (2.4.6) |
| `free_dlc_steam` | pois | Avaa Steamissä ne DLC:t, jotka vain Steam itse voi lisätä (2.4.6) |
| `free_dlc_tell` | päällä | Ilmoita, kun niitä löytyi (2.4.6) |
| `free_dlc_days` | 14 | Katso peli uudelleen (päivän kuluttua) (2.4.6) |
| `free_dlc_pause_ms` | 1000 | Tauko kahden kyselyn välissä (ms) (2.4.6) |
| `pipeline_loop` | päällä | loputon kierto: seuraavat paketit odotusajan jälkeen (ketjun muut vaiheet poistettiin versiossa 1.0.5) |

## Työkalut
| Avain | Oletus | Merkitys |
|---|---|---|
| `cards_parallel` / `cards_check_minutes` | 4 / 20 | keräilykortit |
| `cards_order` | fewest_drops | Järjestys: `fewest_drops` vähiten kortteja ensin, `most_drops` eniten kortteja ensin, `least_played` vähiten pelatut ensin, `most_played` eniten pelatut ensin, `name` nimen mukaan, `appid` AppID:n mukaan, `random` satunnainen (1.6.1) |
| `cards_warmup_hours` / `cards_warmup_parallel` | 0 / 20 | Lämmittely: aja ensin yhdessä pelejä, joilla on alle näin monta tuntia (0 = pois) / Pelejä yhtä aikaa lämmittelyn aikana (1.6.1) |
| `cards_mode` | `sweep` | Keräilykortit – Miten: `sweep` = Yhtenä kierroksena (suositus) / `all` = Kaikki yhtä aikaa / `own` = Omat lukuni (3.0.4) |
| `cards_sweep_hours` | 3.0 | Keräilykortit – Tunnit, jotka peli tarvitsee ensin (3.0.4) |
| `cards_quick_minutes` | 5 | Keräilykortit – Etsi uusia kortteja (minuutin välein) (3.0.4) |
| `cards_skip_hours` | 6.0 | Keräilykortit – Tunteja ilman korttia, ennen kuin muut menevät edelle (3.0.4) |
| `cards_hold_others` | päällä | Keräilykortit – Keskeytä sillä välin Peliaika ja Saavutukset (3.0.4) |
| `cards_tell` | `card` | Keräilykortit – Viesti puhelimeen: `card` = jokaisesta kortista / `game` = jokaisesta valmiista pelistä / `end` = vasta kun kaikki on valmista / `off` = ei koskaan (3.0.4) |
| `cw_on` | pois | Korttivahti – Etsi avoimia keräilykortteja automaattisesti (3.3.1) |
| `cw_hours` | 12 | Korttivahti – Katso (tunnin välein) [1–168] (3.3.1) |
| `cw_do` | `start` | Korttivahti – Kun kortteja on avoinna: `start` = Kerää ne / `tell` = Ilmoita vain minulle (3.3.1) |
| `cw_which` | `all` | Korttivahti – Mitkä kortit lasketaan: `all` = Kaikki avoimet kortit / `new` = Vain edellisen katsauksen jälkeen tulleet kortit (3.3.1) |
| `cw_only` | pois | Korttivahti – Kerää vain peleistä, joissa on uusia kortteja (3.3.1) |
| `cw_min` | 1 | Korttivahti – Käynnistä vasta, kun avoimia kortteja on näin monta [1–100] (3.3.1) |
| `cw_busy` | `now` | Korttivahti – Jos peliaika tai saavutukset ovat käynnissä: `now` = Käynnistä kortit silti / `wait` = Odota, kunnes ne ovat valmiita (3.3.1) |
| `cw_refund` | päällä | Korttivahti – Jätä rauhaan pelit, joista voi vielä saada hyvityksen (3.3.1) |
| `cw_desktop` | päällä | Korttivahti – Ilmoitus tällä tietokoneella (3.3.1) |
| `cw_phone` | päällä | Korttivahti – Ilmoitus puhelimessa (3.3.1) |
| `market_sell_enabled` | pois | Salli myyminen (aina esikatselun ja kysymyksen kera) (1.6.1) |
| `market_strategy` | alin hinta | Hintasääntö: `lowest` sama kuin halvin tarjous, `undercut` juuri alle halvimman tarjouksen, `median` viimeaikaisten myyntien mediaani, `higher` tarjouksesta ja mediaanista korkeampi (1.6.1) |
| `market_undercut` | 1 | Alita (senttiä) (1.6.1) |
| `market_adjust_percent` | 0 | Nosta tai laske hintaa (%) (1.6.1) |
| `market_min_price` | 0.05 | Alin hinta, jonka ostaja maksaa (1.6.1) |
| `market_review_above` | 2 | Tätä kalliimpia vain yksi kerrallaan (0 = pois) (1.6.1) |
| `market_keep_copies` | 1 | Kunkin esineen kappaleet, jotka jäävät (1.6.1) |
| `market_keep_foil` | päällä | Älä koskaan myy kiiltokortteja (1.6.1) |
| `market_kinds` | kortti | ”Ehdota” valitsee: `card` Kortti, `foil` Kiiltokortti, `booster` Lisäkorttipakka, `background` Tausta, `emoticon` Hymiö, `gems` Jalokivet, `other` Muu (1.6.1) |
| `market_exclude` | "" | Älä koskaan myy näiden pelien esineitä (AppID:t) (1.6.1) |
| `market_daily_items` | 50 | Kappaleita päivässä enintään (0 = ei rajaa) (1.6.1) |
| `market_daily_value` | 0 | Summa päivässä enintään (0 = ei rajaa) (1.6.1) |
| `market_price_pause` | 4 | Tauko hintojen välillä (sekuntia) (1.6.1) |
| `market_sell_pause` | 10 | Tauko myyntien välillä (sekuntia) (1.6.1) |
| `market_sell_block` | 0 | Pidempi tauko näin monen esineen jälkeen (0 = ei koskaan) (3.2.5) |
| `market_sell_rest` | 5 | Tämän tauon pituus (minuuttia) (3.2.5) |
| `market_sell_waiting` | 0 | Odota, kun näin monta myynti-ilmoitusta on vahvistamatta (0 = älä tarkista) (3.2.5) |
| `market_sell_order` | `list` | Myyntijärjestys: `list` = kuten luettelossa, `dear` = kalleimmat ensin, `cheap` = halvimmat ensin, `game` = peli kerrallaan (3.2.5) |
| `market_backoff_minutes` | 5 | Odotus viestin ”liikaa pyyntöjä” jälkeen (minuuttia) (1.6.1) |
| `market_price_hours` | 12 | Käytä hintaa (tuntia) (1.6.1) |
| `market_currency` | 3 | Valuutta, kun lompakkoa ei tunneta (1.6.1) |
| `market_destroy_enabled` | pois | Salli jalokivet, merkit ja lisäkorttipakat (ei voi kumota) (1.6.1) |
| `market_orders_with_prices` | pois | ”Hae hinnat” kysyy myös korkeimman ostotarjouksen (1.8.9) |
| `market_order_min_percent` | 70 | Myy ostotarjoukseen vasta, kun se on tämän verran halvimmasta tarjouksesta (%, 0 = aina) (1.8.9) |
| `market_order_levels` | 1 | Montako ostotarjousten hintaporrasta käytetään (1.8.9) |
| `market_reprice_raise` | päällä | Uudet hinnat saavat olla myös korkeampia (1.8.9) |
| `market_reprice_max_drop` | 50 | Älä koskaan laske hintaa enempää kuin (%) (1.8.9) |
| `market_reprice_min_change` | 1 | Jätä pienemmät hintamuutokset tekemättä (senttiä) (1.8.9) |
| `market_reprice_min_days` | 0 | Vain myynti-ilmoitukset, jotka ovat vähintään näin monta päivää vanhoja (1.8.9) |
| `market_booster_keep` | 0 | Kunkin pelin lisäkorttipakat, jotka jäävät avaamatta (1.8.9) |
| `market_booster_gems_keep` | 0 | Säilytettävät jalokivet (1.8.9) |
| `market_booster_untradable` | pois | Käytä myös jalokiviä, joista tulee pakka, jota ei voi vaihtaa (1.8.9) |
| `market_booster_max` | 10 | Kerralla tehtäviä lisäkorttipakkoja enintään (0 = ei rajaa) (1.8.9) |
| `market_trade_bot` | päällä | Näytä puuttuvat kortit vaihtobotilla (SteamCardExchange) (1.9.1) |
| `market_trade_filter` | kaikki | Merkkiluettelo näyttää: `all` kaikki merkit, `some` vain ne, joiden kortteja on vaihtobotilla, `complete` vain jos vaihtobotilla on kaikki puuttuvat kortit (1.9.1) |
| `market_trade_max_missing` | 0 | Tällä suodattimella: puuttuvia kortteja enintään (0 = miten monta tahansa) (1.9.1) |
| `market_trade_max_credits` | 0 | Tällä suodattimella: krediittejä korttia kohti enintään (0 = miten monta tahansa) (1.9.1) |
| `market_trade_auto` | pois | Kysy vaihtobotilta aina, kun merkit ladataan (1.9.1) |
| `market_trade_details` | päällä | ”Puuttuvat kortit” lukee myös kyseisen pelin sivun vaihtobotilta (1.9.1) |
| `market_trade_hours` | 6 | Käytä vaihtobotin varastotietoa (tuntia) (1.9.1) |
| `inventory_filter` | {} | Suodatin (1.9.3) |
| `inventory_protect` | [] | Suojaa / poista suojaus (1.9.3) |
| `inventory_kinds` | card, foil, booster, background, emoticon, other | ”Myy kaikki” sisältää (1.9.3) |
| `inventory_keep_copies` | 0 | Kunkin esineen kappaleet, jotka jäävät (1.9.3) |
| `inventory_keep_foil` | pois | Älä koskaan myy kiiltokortteja (1.9.3) |
| `inventory_min_price` | 0.03 | Alin hinta, jonka ostaja maksaa (1.9.3) |
| `inventory_review_above` | 2.0 | Tätä kalliimpia vain yksi kerrallaan (0 = pois) (1.9.3) |
| `inventory_daily_items` | 0 | Kappaleita päivässä enintään (0 = ei rajaa) (1.9.3) |
| `inventory_daily_value` | 0.0 | Summa päivässä enintään (0 = ei rajaa) (1.9.3) |
| `inventory_fresh_hours` | 6 | Ennen myyntiä kysy uudelleen hinnat, jotka ovat vanhempia kuin (tuntia) (1.9.3) |
| `inventory_autoload` | päällä | Lataa tavaraluettelo, kun tämä sivu avataan (1.9.3) |
| `inventory_autoprice` | pois | Hae hinnat heti lataamisen jälkeen (1.9.3) |
| `inventory_skip_games` | "" | Älä lataa näiden pelien tavaraluetteloita (AppID:t) (1.9.3) |
| `inventory_load_pause` | 3.0 | Tauko kahden tavaraluettelon välillä (sekuntia) (1.9.3) |
| `inventory_double` | kauppapaikka | Kaksoisnapsautus (1.9.3) |
| `inventory_columns` | name, game, kind, count, net, total, state | Sarakkeet (1.9.3) |
| `inventory_old_prices` | päällä | Näytä vanhoja hintoja (harmaina), kunnes uusia on (2.3.8) |
| `inventory_worth` | päällä | Kirjaa kerran päivässä, minkä arvoinen tavaraluettelo on (2.3.8) |
| `inventory_history_auto` | pois | Lataa hintahistoria hintojen mukana (yksi kysymys lisää esinettä kohti) (2.3.8) |
| `inventory_update_days` | 1 | Omat esineeni (sisältö ja hinnat) (2.4.4) |
| `inventory_history_hours` | 168 | Kysy hintahistoriaa uudelleen (tunnin kuluttua) (2.3.8) |
| `inventory_history_days` | 0 | Säilytettävä historia esinettä kohti, päivää (0 = kaikki) (2.3.8) |
| `inventory_log_keep` | pois | Kuinka kauan säilytetään (2.4.0) |
| `inventory_log_own_days` | 60 | Oma päivien määrä (vanhemmat merkinnät poistetaan) (2.4.0) |
| `inventory_log_counts` | päällä | Kirjaa, kun kappalemäärä muuttuu (2.4.0) |
| `inventory_log_prices` | päällä | Kirjaa, kun hinta muuttuu (2.4.0) |
| `inventory_log_step` | muutos | Kuinka tarkasti hintoja seurataan (2.4.0) |
| `inventory_log_auto_hours` | 24 | Lue tavaraluettelo itsestään … tunnin välein (0 = vain kun painat Lataa) (2.4.0) |
| `inventory_log_auto_prices` | pois | Kysy silloin myös hinnat (yksi kysymys esinettä kohti) (2.4.0) |
| `inventory_log_items` | {} | Säilytä tämä esine (2.4.0) |
| `wishlist_check_hours` / `wishlist_min_discount` / `wishlist_max_price` / `wishlist_country` | 0 / 50 / 0 / auto | tarjoushälytys |
| `wp_scope` | `all` | Toivelista ja tarjoushälytys – Ilmoita minulle: `all` = kaikista toivelistan peleistä / `own` = vain peleistä, joilla on oma toivehinta (3.3.3) |
| `wp_low` | `off` | Toivelista ja tarjoushälytys – Kaikki pelit: myös alimpaan hintaan: `off` = ei / `match` = kun se saavutetaan / `new` = vain kun se alitetaan (3.3.3) |
| `wp_ends` | 0 | Toivelista ja tarjoushälytys – Muistuta … tuntia ennen tarjouksen päättymistä (0 = ei) [0–168] (3.3.3) |
| `wp_desktop` | päällä | Toivelista ja tarjoushälytys – Ilmoitus tällä tietokoneella (3.3.3) |
| `wp_phone` | päällä | Toivelista ja tarjoushälytys – Ilmoitus puhelimessa (3.3.3) |
| `savegame_dir` / `savegame_keep` | datakansio / 10 | pelitallennukset |
| `asv_on` | pois | Varmuuskopioi pelitallennukset automaattisesti – Varmuuskopioi pelaamisen jälkeen (3.3.4) |
| `asv_keep` | 5 | Varmuuskopioi pelitallennukset automaattisesti – Automaattisia varmuuskopioita peliä kohti (0 = kaikki) [0–999] (3.3.4) |
| `asv_scope` | `all` | Varmuuskopioi pelitallennukset automaattisesti – Mitkä pelit: `all` = Kaikki, joita pelaan / `only` = Vain luettelossa olevat / `except` = Kaikki paitsi luettelossa olevat (3.3.4) |
| `asv_games` | `[]` | Varmuuskopioi pelitallennukset automaattisesti – Luettelo peleistä (AppID:t) (3.3.4) |
| `asv_wait` | 20 | Varmuuskopioi pelitallennukset automaattisesti – Odotus pelin päättymisen jälkeen (sekuntia) [5–600] (3.3.4) |
| `asv_start` | pois | Varmuuskopioi pelitallennukset automaattisesti – Varmuuskopioi myös, kun peli käynnistyy (3.3.4) |
| `asv_every` | 0 | Varmuuskopioi pelitallennukset automaattisesti – Myös pelaamisen aikana, … minuutin välein (0 = ei) [0–240] (3.3.4) |
| `asv_min` | 0 | Varmuuskopioi pelitallennukset automaattisesti – Vasta kun on pelattu vähintään … minuuttia [0–120] (3.3.4) |
| `asv_days` | 0 | Varmuuskopioi pelitallennukset automaattisesti – Poista automaattiset varmuuskopiot … päivän kuluttua (0 = ei koskaan) [0–3650] (3.3.4) |
| `asv_max_mb` | 500 | Varmuuskopioi pelitallennukset automaattisesti – Jätä pois pelit, joiden tallennukset ovat yli … Mt [1–100000] (3.3.4) |
| `asv_total_mb` | 0 | Varmuuskopioi pelitallennukset automaattisesti – Tila kaikille automaattisille varmuuskopioille yhteensä, Mt (0 = ei rajaa) [0–10000000] (3.3.4) |
| `asv_tell` | `trouble` | Varmuuskopioi pelitallennukset automaattisesti – Viestit automaattisista varmuuskopioista: `trouble` = Vain kun jokin meni vikaan / `all` = Jokaisen varmuuskopion jälkeen / `none` = Ei koskaan (3.3.4) |
| `asv_desktop` | päällä | Varmuuskopioi pelitallennukset automaattisesti – Ilmoitus tällä tietokoneella (3.3.4) |
| `asv_phone` | päällä | Varmuuskopioi pelitallennukset automaattisesti – Ilmoitus puhelimessa (3.3.4) |
| `lv_on` | pois | Steam-taso – Katso tasoani säännöllisesti (3.3.5) |
| `lv_hours` | 12 | Steam-taso – Katso (tunnin välein) [1–168] (3.3.5) |
| `lv_goal` | `next` | Steam-taso – Tavoite: `next` = Seuraava taso / `ten` = Seuraava täysi kymmen (uusi esittelytila) / `own` = Oma taso (3.3.5) |
| `lv_own` | 100 | Steam-taso – Tavoitteeni: taso [1–5000] (3.3.5) |
| `lv_badge` | 5 | Steam-taso – Tee merkkejä tähän tasoon asti [1–5] (3.3.5) |
| `lv_foil` | pois | Steam-taso – Myös kiiltomerkit (kallista) (3.3.5) |
| `lv_skip_drops` | päällä | Steam-taso – Jätä pois pelit, joista putoaa vielä kortteja ilmaiseksi (3.3.5) |
| `lv_step` | 0 | Steam-taso – Enintään yhdestä merkkitasosta (0 = ei rajaa) [0–1000] (3.3.5) |
| `lv_budget` | 0 | Steam-taso – Enintään yhteensä (0 = ei rajaa) [0–100000] (3.3.5) |
| `lv_sets` | 10 | Steam-taso – Laske näin monta sarjaa yhdellä kertaa [1–200] (3.3.5) |
| `lv_tell` | `up` | Steam-taso – Kerro minulle: `up` = Jokaisesta uudesta tasosta / `goal` = Vain kun oma tavoitteeni on saavutettu / `none` = Ei koskaan (3.3.5) |
| `lv_desktop` | päällä | Steam-taso – Ilmoitus tällä tietokoneella (3.3.5) |
| `lv_phone` | päällä | Steam-taso – Ilmoitus puhelimessa (3.3.5) |
| `sc_on` | pois | Steam-tarkistus – Tarkista Steam säännöllisesti (3.3.7) |
| `sc_tell` | `changed` | Steam-tarkistus – Ilmoita minulle: `changed` = Vain kun Steam on muuttanut jotain / `all` = Myös vanhentuneesta kirjautumisesta, väärästä avaimesta tai häiriöstä / `none` = Ei koskaan (3.3.7) |
| `sc_hours` | 24 | Steam-tarkistus – Katso (tunnin välein) [1–336] (3.3.7) |
| `sc_sure` | 2 | Steam-tarkistus – Ilmoita vasta näin monen peräkkäisen katsomisen jälkeen [1–5] (3.3.7) |
| `sc_well` | päällä | Steam-tarkistus – Kerro myös, kun se taas toimii (3.3.7) |
| `sc_pause` | 1 | Steam-tarkistus – Tauko kahden kysymyksen välillä (sekuntia) [0.5–30] (3.3.7) |
| `sc_slow` | 10 | Steam-tarkistus – Vastaus lasketaan hitaaksi alkaen (sekuntia, 0 = ei koskaan) [0–60] (3.3.7) |
| `sc_probes` | `all` | Steam-tarkistus – Mitä Steamiltä kysytään: `price` = Hinnat kaupassa / `dlcs` = Pelin DLC:t (3.4.9) / `details` = Yhden pelin tiedot / `page` = Pelin kauppasivu / `search` = Ilmaisten pelien haku / `tags` = Tunnisteiden nimet / `rare` = Kuinka harvinaisia saavutukset ovat / `sets` = Saavutusluettelo sarjoineen / `news` = Pelin uutiset / `players` = Montako pelaa peliä (3.5.2) / `mods` = Workshop-modien versiot (3.5.9) / `servers` = Luettelo Steamin palvelimista / `market` = Hinnat kauppapaikalla / `library` = Pelisi ja niiden tunnit / `counts` = Saavutuksesi peleittäin / `trophies` = Kuinka harvinaisia saavutuksesi ovat (3.4.3) / `level` = Tasosi ja merkkisi / `profile` = Profiilisi / `wishes` = Toivelistasi / `friends` = Kaverilistasi / `owned` = Mitä tilisi omistaa / `licences` = Lisenssisi / `history` = Ostohistoriasi / `cloud` = Tiedostot Steam Cloudissa (3.5.3) / `badges` = Merkkisivusi ja korttien putoamiset / `inventory` = Tavaraluettelosi / `wallet` = Lompakkosi valuutta ja palkkiot / `listings` = Myynti-ilmoituksesi kauppapaikalla / `boosters` = Lisäkorttipakkojen tekosivu / `family` = Steam-perheesi / `devices` = Steamiin kirjautuneet laitteet (3.3.7) |
| `sc_desktop` | päällä | Steam-tarkistus – Ilmoitus tällä tietokoneella (3.3.7) |
| `sc_phone` | päällä | Steam-tarkistus – Ilmoitus puhelimessa (3.3.7) |
| `ssg_on` | pois | Kopioi kuvakaappaukset automaattisesti – Kopioi uudet kuvakaappaukset itsestään (3.3.8) |
| `ssg_dir` | `""` | Kopioi kuvakaappaukset automaattisesti – Kopioiden kansio. Tyhjä = ”Steam-Screenshots” kuvakansiossasi. Jos valitset kansion, jonka pilvesi pitää ajan tasalla, esimerkiksi Proton Driven tai OneDriven, kuvat päätyvät sinne itsestään. (3.3.8) |
| `ssg_layout` | `game` | Kopioi kuvakaappaukset automaattisesti – Miten kopiot lajitellaan: `game` = Yksi kansio peliä kohti / `game_year` = Peli, sen sisällä vuosi / `year_game` = Vuosi, sen sisällä peli / `month` = Yksi kansio kuukautta kohti / `flat` = Kaikki yhdessä kansiossa (3.3.8) |
| `ssg_scope` | `all` | Kopioi kuvakaappaukset automaattisesti – Mitkä pelit: `all` = Kaikki, joita pelaan / `only` = Vain luettelossa olevat / `except` = Kaikki paitsi luettelossa olevat (3.3.8) |
| `ssg_games` | `[]` | Kopioi kuvakaappaukset automaattisesti – Luettelo peleistä (AppID:t) (3.3.8) |
| `ssg_play` | päällä | Kopioi kuvakaappaukset automaattisesti – Katso, kun lopetan pelin pelaamisen (3.3.8) |
| `ssg_wait` | 10 | Kopioi kuvakaappaukset automaattisesti – Odotus pelin päättymisen jälkeen (sekuntia) [5–600] (3.3.8) |
| `ssg_every` | 60 | Kopioi kuvakaappaukset automaattisesti – Katso myös … minuutin välein (0 = ei) [0–1440] (3.3.8) |
| `ssg_start` | päällä | Kopioi kuvakaappaukset automaattisesti – Katso myös ohjelman käynnistyksen jälkeen (3.3.8) |
| `ssg_past` | päällä | Kopioi kuvakaappaukset automaattisesti – Kopioi myös vanhemmat kuvat (3.3.8) |
| `ssg_readable` | päällä | Kopioi kuvakaappaukset automaattisesti – Nimeä tiedostot pelin ja päivämäärän mukaan (3.3.8) |
| `ssg_hidden` | pois | Kopioi kuvakaappaukset automaattisesti – Kopioi myös piilotettujen pelien kuvat (3.3.8) |
| `ssg_accounts` | pois | Kopioi kuvakaappaukset automaattisesti – Tämän tietokoneen kaikkien Steam-tilien kuvat (3.3.8) |
| `ssg_free_mb` | 1000 | Kopioi kuvakaappaukset automaattisesti – Jätä asemalle vapaaksi vähintään … Mt (0 = älä tarkista) [0–1000000] (3.3.8) |
| `ssg_tell` | `trouble` | Kopioi kuvakaappaukset automaattisesti – Viestit kopioiduista kuvakaappauksista: `trouble` = Vain kun jokin meni vikaan / `all` = Aina kun jotain kopioitiin / `none` = Ei koskaan (3.3.8) |
| `ssg_desktop` | päällä | Kopioi kuvakaappaukset automaattisesti – Ilmoitus tällä tietokoneella (3.3.8) |
| `ssg_phone` | päällä | Kopioi kuvakaappaukset automaattisesti – Ilmoitus puhelimessa (3.3.8) |
| `room_on` | pois | Vapauta tilaa täysiltä asemilta – Vahdi asemia ja kerro, kun jokin on lähes täynnä (3.4.0) |
| `room_mode` | `gb` | Vapauta tilaa täysiltä asemilta – Asema lasketaan lähes täydeksi: `gb` = alle tietyn gigatavumäärän / `percent` = alle tietyn osuuden asemasta (3.4.0) |
| `room_gb` | 50 | Vapauta tilaa täysiltä asemilta – Kerro, kun vapaana on alle … Gt [1–100000] (3.4.0) |
| `room_percent` | 10 | Vapauta tilaa täysiltä asemilta – Kerro, kun vapaana on alle … prosenttia [1–90] (3.4.0) |
| `room_goal` | 100 | Vapauta tilaa täysiltä asemilta – Näin monta gigatavua pitäisi lopulta olla vapaana [1–100000]. Ohjelma merkitsee vain niin monta peliä kuin tähän tarvitaan. Pienillä asemilla se pyytää enintään 90 prosenttia. (3.4.0) |
| `room_order` | `mix` | Vapauta tilaa täysiltä asemilta – Ehdota ensin: `mix` = Suuret ja pitkään pelaamattomat / `old` = Pisimpään pelaamattomat / `size` = Suurimmat / `hours` = Ne, joilla on vähiten omia tunteja (3.4.0) |
| `room_real` | päällä | Vapauta tilaa täysiltä asemilta – Vähennä ensin oma idlaukseni. Vain ohjelman kirjaamat ajot voidaan vähentää. Ilman tätä eilen idlattu peli lasketaan eilen pelatuksi. (3.4.0) |
| `room_rest` | 90 | Vapauta tilaa täysiltä asemilta – Viimeisten … päivän aikana oikeasti pelatut pelit pysyvät (0 = ei väliä) [0–3650] (3.4.0) |
| `room_fresh` | 14 | Vapauta tilaa täysiltä asemilta – Kokeilemattomat pelit pysyvät … päivää asennuksen tai päivityksen jälkeen [0–365] (3.4.0) |
| `room_hours` | 0 | Vapauta tilaa täysiltä asemilta – Pelit, joilla on … omaa tuntia tai enemmän, pysyvät (0 = ei väliä) [0–100000] (3.4.0) |
| `room_min_mb` | 1000 | Vapauta tilaa täysiltä asemilta – Älä ehdota pelejä, joiden koko on alle … Mt [0–1000000] (3.4.0) |
| `room_leftovers` | päällä | Vapauta tilaa täysiltä asemilta – Laske ensin se, minkä Steam unohti. Varjostinvälimuisti, Workshop-tiedostot ja lataukset peleistä, joita ei ole enää asennettuna. Ne menevät roskakoriin kohdassa ”Jäänteet”, jolloin harvemman pelin täytyy lähteä. (3.4.0) |
| `room_never` | `[]` | Vapauta tilaa täysiltä asemilta – Älä koskaan ehdota näitä pelejä. AppID:t pilkuilla erotettuina. Ikkunan luettelossa ja puhelinsovelluksessa on painike sitä varten. (3.4.0) |
| `room_skip` | `""` | Vapauta tilaa täysiltä asemilta – Jätä nämä asemat rauhaan. Esimerkiksi D: tai /media/games, useampi puolipisteillä erotettuina. (3.4.0) |
| `room_every` | 60 | Vapauta tilaa täysiltä asemilta – Katso … minuutin välein [5–1440] (3.4.0) |
| `room_again` | 7 | Vapauta tilaa täysiltä asemilta – Muistuta uudelleen … päivän kuluttua (0 = vain kerran) [0–365] (3.4.0) |
| `room_desktop` | päällä | Vapauta tilaa täysiltä asemilta – Ilmoitus tällä tietokoneella (3.4.0) |
| `room_phone` | päällä | Vapauta tilaa täysiltä asemilta – Ilmoitus puhelimessa (3.4.0) |
| `diary_on` | päällä | Pelipäiväkirja – Pidä päiväkirjaa (3.4.1) |
| `diary_min` | 3 | Pelipäiväkirja – Lyhyempiä pelikertoja ei lasketa (minuuttia) [0–120] (3.4.1) |
| `diary_gap` | 10 | Pelipäiväkirja – Enintään … minuutin tauko kuuluu vielä samaan pelikertaan [0–240]. Uudelleenkäynnistystä tai kaatumista varten. Itse taukoa ei lasketa pelaamiseksi. (3.4.1) |
| `diary_break` | 0 | Pelipäiväkirja – Muistuta tauosta … minuutin jälkeen (0 = ei koskaan) [0–1440] (3.4.1) |
| `diary_limit` | 0 | Pelipäiväkirja – Ilmoita, kun olen pelannut … minuuttia yhden päivän aikana (0 = ei koskaan) [0–1440] (3.4.1) |
| `diary_report` | `none` | Pelipäiväkirja – Tee yhteenveto: `none` = Ei koskaan / `week` = Joka viikko, maanantaisin / `month` = Joka kuukausi, ensimmäisenä päivänä (3.4.1) |
| `diary_max` | 24 | Pelipäiväkirja – Pidempiä pelikertoja ei lasketa (tuntia) [0–168]. Joku unohti sulkea pelin. 0 = jokainen pelikerta lasketaan. (3.4.1) |
| `diary_day` | 0 | Pelipäiväkirja – Päivä alkaa klo … [0–12]. Arvolla 5 neljään asti jatkunut peliyö kuuluu edelliseen iltaan. (3.4.1) |
| `diary_never` | `[]` | Pelipäiväkirja – Ei päiväkirjaan. AppID:t pilkuin erotettuina: esimerkiksi Steamin ohjelmat, jotka ovat käynnissä koko päivän. (3.4.1) |
| `diary_keep` | 0 | Pelipäiväkirja – Unohda pelikerrat … päivän jälkeen [0–36500]. 0 = säilytä ne pysyvästi. Unohdettua ei voi palauttaa. (3.4.1) |
| `diary_break_again` | 30 | Pelipäiväkirja – … ja uudelleen … minuutin välein (0 = vain kerran) [0–1440] (3.4.1) |
| `diary_hour` | 9 | Pelipäiväkirja – Yhteenveto aikaisintaan klo [0–23] (3.4.1) |
| `diary_desktop` | päällä | Pelipäiväkirja – Ilmoitus tällä tietokoneella (3.4.1) |
| `diary_phone` | päällä | Pelipäiväkirja – Ilmoitus puhelimessa (3.4.1) |
| `trophy_own` | pois | Palkintokaappi – Vain pelit ilman tämän ohjelman apua. Jättää pois jokaisen pelin, jossa saavutustila on koskaan ollut käynnissä tai jonka se on saanut valmiiksi, sikäli kuin ohjelma muistaa. (3.4.3) |
| `trophy_on` | pois | Palkintokaappi – Etsi uusia itsestään (3.4.3) |
| `trophy_hours` | 24 | Palkintokaappi – Katso … tunnin välein [1–336] (3.4.3) |
| `trophy_tell` | `none` | Palkintokaappi – Kerro, kun harvinainen on tullut: `none` = Ei koskaan / `own` = Vain pelit ilman tämän ohjelman apua / `all` = Kaikki pelit (3.4.3) |
| `trophy_rare` | 5 | Palkintokaappi – Harvinainen viestiä varten: enintään … % pelaajista [0.1–50] (3.4.3) |
| `trophy_secret` | päällä | Palkintokaappi – Näytä piilotettujen saavutusten teksti (3.4.3) |
| `trophy_zero` | päällä | Palkintokaappi – Laske mukaan saavutukset, joilla on 0,0 %. Steam kirjoittaa 0,0 % myös silloin, kun saavutus on aivan uusi tai sen luvut ovat rikki. (3.4.3) |
| `trophy_per_game` | 0 | Palkintokaappi – Enintään … kustakin pelistä luettelossa [0–50]. 0 = kunkin pelin 50 harvinaisinta. Summiin lasketaan aina kaikki. (3.4.3) |
| `trophy_most` | 0 | Palkintokaappi – Jätä pois pelit, joissa on yli … saavutusta [0–10000]. 0 = ei rajaa. Jotkin pelit jakavat niitä tuhansittain tyhjästä. (3.4.3) |
| `trophy_skip` | `[]` | Palkintokaappi – Jätä nämä pelit pois. AppID:t pilkuilla erotettuina. Niitä ei lasketa luetteloon eikä summiin. (3.4.3) |
| `trophy_days` | 30 | Palkintokaappi – Lue prosentit uudelleen … päivän kuluttua [1–365]. Välillä kysytään vain peleistä, joissa on uusia saavutuksia. Se säästää Steamiä ja isossa kirjastossa sinulta paljon odottelua. (3.4.3) |
| `trophy_batch` | 50 | Palkintokaappi – Pelejä yhtä Steamille esitettyä kysymystä kohti [5–100] (3.4.3) |
| `trophy_pause` | 1 | Palkintokaappi – Tauko kahden kysymyksen välillä, sekuntia [0.5–30] (3.4.3) |
| `trophy_desktop` | päällä | Palkintokaappi – Ilmoitus tällä tietokoneella (3.4.3) |
| `trophy_phone` | päällä | Palkintokaappi – Ilmoitus puhelimessa (3.4.3) |
| `pile_on` | päällä | Häpeäpino – Pidä pinoa silmällä. Katsoo muutaman kerran päivässä ja kirjaa kerran päivässä, kuinka korkea pino on, kaaviota ja ilmoituksia varten. Steamiltä ei kysytä sitä varten mitään. (3.4.4) |
| `pile_touch` | 15 | Häpeäpino – Todella pelattu alle … minuuttia = ei koskaan koskettu [0–600] (3.4.4) |
| `pile_rest` | 60 | Häpeäpino – Jäänyt kesken, kun ei ole pelattu … päivään [1–3650] (3.4.4) |
| `pile_time` | `main` | Häpeäpino – Mikä läpipeluuaika lasketaan: `main` = Tarina (suositus) / `extra` = Tarina ja lisäsisältö / `full` = Kaikki (100 %). Jos se puuttuu, käytetään lähintä toista. Omat aikasi voittavat aina. (3.4.4) |
| `pile_done` | 100 | Häpeäpino – Läpi pelattu, kun läpipeluuajasta on täynnä … % [10–500]. Steam ei kerro, näitkö lopputekstit, joten tuntien on riitettävä. Jos jokin peli on väärin, aseta se listalla käsin. (3.4.4) |
| `pile_full` | päällä | Häpeäpino – Kaikki saavutukset = hallittu. Vain jos avasit ne itse. Pelejä, joissa tämä ohjelma avasi saavutuksia, ei lasketa, eikä myöskään pelejä, joita et koskaan pelannut. (3.4.4) |
| `pile_guess` | 0 | Häpeäpino – Pelit ilman tunnettua aikaa: oleta … tuntia (0 = jätä avoimeksi) [0–1000]. Käytetään jäljellä olevaan aikaan ja kohtaan ”pelattu läpi”. Tällaiset ajat on merkitty merkillä ~. (3.4.4) |
| `pile_igdb` | päällä | Häpeäpino – Kysy puuttuvat ajat IGDB:ltä. Vain omalla ilmaisella IGDB-avaimellasi, samalla kuin kirjaston läpipeluuajoissa. Ilman sitä lasketaan vain tallennetut ja omat ajat. (3.4.4) |
| `pile_going` | päällä | Häpeäpino – Myös parhaillaan pelaamani pelit ovat pinossa (3.4.4) |
| `pile_free` | pois | Häpeäpino – Laske ilmaiset pelit mukaan (3.4.4) |
| `pile_family` | pois | Häpeäpino – Laske mukaan Steam-perheeltä lainatut pelit (3.4.4) |
| `pile_never` | `[]` | Häpeäpino – Ei pinoon. AppID:t pilkuilla erotettuina: esimerkiksi suorituskykytestit ja työkalut. (3.4.4) |
| `pile_order` | `near` | Häpeäpino – Mitä pelata läpi seuraavaksi: `near` = Pisimmällä olevat ensin / `short` = Vähiten aikaa jäljellä ensin / `old` = Kauimmin odottaneet ensin / `long` = Eniten aikaa jäljellä ensin (3.4.4) |
| `pile_next_max` | 0 | Häpeäpino – Ehdota vain pelejä, joissa on jäljellä enintään … tuntia (0 = mikä tahansa) [0–10000] (3.4.4) |
| `pile_pace` | 0 | Häpeäpino – Pelaan … tuntia viikossa (0 = laske se) [0–168]. Lasketaan pelipäiväkirjastasi tai, kun päiväkirja on vielä nuori, Steamin kahdesta viime viikosta. Idlaus ei ole pelaamista. (3.4.4) |
| `pile_pace_days` | 30 | Häpeäpino – Laske se viimeisistä … päivästä [7–365] (3.4.4) |
| `pile_cheer` | pois | Häpeäpino – Kerro, kun olen pelannut pelin läpi (3.4.4) |
| `pile_report` | `none` | Häpeäpino – Tee yhteenveto: `none` = Ei koskaan / `week` = Joka viikko, maanantaisin / `month` = Joka kuukausi, ensimmäisenä päivänä (3.4.4) |
| `pile_hour` | 9 | Häpeäpino – Yhteenveto aikaisintaan klo [0–23] (3.4.4) |
| `pile_desktop` | päällä | Häpeäpino – Ilmoitus tällä tietokoneella (3.4.4) |
| `pile_phone` | päällä | Häpeäpino – Ilmoitus puhelimessa (3.4.4) |
| `gone_on` | päällä | Ei enää myynnissä – Seuraa kauppaa itsestään. Vain silloin tiedetään päivä, jona peli katoaa. Siihen kuluu yksi kysymys Steamille 200 peliä kohti, ilman avainta tai kirjautumista. (3.4.7) |
| `gone_tell` | `none` | Ei enää myynnissä – Lähetä ilmoitus: `none` = Ei koskaan / `gone` = Kun peli katoaa / `both` = Kun peli katoaa tai palaa (3.4.7) |
| `gone_order` | `newest` | Ei enää myynnissä – Listan järjestys: `newest` = Viimeksi kadonnut ensin / `name` = Nimen mukaan / `hours` = Eniten pelatut ensin (3.4.7) |
| `gone_wishes` | pois | Ei enää myynnissä – Seuraa myös toivelistaani. Mitä sieltä katoaa, sitä et voi enää ostaa Steamistä lainkaan. Tällaiset pelit on merkitty listalle sydämellä. (3.4.7) |
| `gone_elsewhere` | päällä | Ei enää myynnissä – Tarkista, myydäänkö sitä vielä toisessa maassa. Kysyy puuttuvista peleistä USA:n kaupasta (USA:ssa Britannian kaupasta). Siellä myytävät näkyvät listalla merkinnällä ”ei maassasi”. Oma maasi on se, joka on asetettu toivelistalle. (3.4.7) |
| `gone_apps` / `gone_tools` | pois / pois | Ei enää myynnissä – Myös ohjelmat / Myös työkalut (4.0.6) |
| `gone_demos` | pois | Ei enää myynnissä – Myös demot ja testiversiot. Niitä ei koskaan myyty yksinään. Kun kauppasivu on poissa, vain nimi kertoo, mikä se oli, esimerkiksi ”Playtest” tai ”Demo”. (4.0.6) |
| `gone_family` | pois | Ei enää myynnissä – Laske mukaan Steam-perheeltä lainatut pelit (3.4.7) |
| `gone_sure` | 12 | Ei enää myynnissä – Katso toisen kerran … tunnin kuluttua, ennen kuin se lasketaan [0–72]. Steamin kaupalla on silloin tällöin huono päivä. 0 = ensimmäinen katsominen riittää. (3.4.7) |
| `gone_hours` | 24 | Ei enää myynnissä – Katso … tunnin välein [6–336] (3.4.7) |
| `gone_batch` | 200 | Ei enää myynnissä – Pelejä yhtä Steamille esitettyä kysymystä kohti [20–200] (3.4.7) |
| `gone_pause` | 2 | Ei enää myynnissä – Tauko kahden kysymyksen välillä, sekuntia [0.5–30] (3.4.7) |
| `gone_skip` | `[]` | Ei enää myynnissä – Jätä nämä pelit pois. AppID:t pilkuilla erotettuina. Niitä ei lasketa luetteloon eikä summiin. (3.4.7) |
| `gone_desktop` | päällä | Ei enää myynnissä – Ilmoitus tällä tietokoneella (3.4.7) |
| `gone_phone` | päällä | Ei enää myynnissä – Ilmoitus puhelimessa (3.4.7) |
| `addon_on` | päällä | Peliesi DLC:t – Pidä hinnat automaattisesti ajan tasalla. Yksi kysely Steamille jokaista 200 peliä ja jokaista 200 DLC:tä kohti, ilman avainta tai kirjautumista. (3.4.9) |
| `addon_tell` | `none` | Peliesi DLC:t – Lähetä ilmoitus: `none` = Ei koskaan / `sale` = Kun puuttuva DLC on alennuksessa / `new` = Kun uusi DLC ilmestyy / `both` = Molemmat (3.4.9) |
| `addon_cut` | 50 | Peliesi DLC:t – Tästä alennuksesta alkaen, % [1–100] (3.4.9) |
| `addon_max` | 0 | Peliesi DLC:t – Vain tähän hintaan asti (0 = ei rajaa) [0–1000]. Kauppasi valuutassa. Koskee vain ilmoituksia, lista näyttää aina kaiken. (3.4.9) |
| `addon_order` | `cut` | Peliesi DLC:t – Listan järjestys: `cut` = Suurin alennus ensin / `price` = Halvin ensin / `name` = Nimen mukaan / `game` = Pelin mukaan / `newest` = Uusin julkaisu ensin (3.4.9) |
| `addon_games_order` | `near` | Peliesi DLC:t – Pelien järjestys: `near` = Vähiten puuttuvia ensin / `cost` = Halvimmalla täydennettävät ensin / `name` = Nimen mukaan / `hours` = Eniten pelatut ensin (3.4.9) |
| `addon_music` | päällä | Peliesi DLC:t – Laske ääniraidat mukaan (3.4.9) |
| `addon_soon` | pois | Peliesi DLC:t – Näytä myös julkistetut DLC:t (3.4.9) |
| `addon_off` | pois | Peliesi DLC:t – Näytä myös DLC:t, joita ei voi ostaa. Niitä ei koskaan lasketa puuttuviksi, koska kukaan ei voi täydentää peliä sillä tavalla. (3.4.9) |
| `addon_family` | pois | Peliesi DLC:t – Laske mukaan Steam-perheeltä lainatut pelit (3.4.9) |
| `addon_played` | 0 | Peliesi DLC:t – Vain pelit, joita on pelattu vähintään … tuntia [0–10000] (3.4.9) |
| `addon_hours` | 24 | Peliesi DLC:t – Katso … tunnin välein [6–336] (3.4.9) |
| `addon_days` | 7 | Peliesi DLC:t – Etsi uusia DLC:itä … päivän välein [1–90] (3.4.9) |
| `addon_batch` | 200 | Peliesi DLC:t – Pelejä yhtä Steamille esitettyä kysymystä kohti [20–200] (3.4.9) |
| `addon_pause` | 2 | Peliesi DLC:t – Tauko kahden kysymyksen välillä, sekuntia [0.5–30] (3.4.9) |
| `addon_skip` | `[]` | Peliesi DLC:t – Jätä nämä pelit pois. Pelien tai yksittäisten DLC:iden AppID:t pilkuin erotettuina. Niitä ei lasketa listaan eikä summiin. (3.4.9) |
| `addon_desktop` | päällä | Peliesi DLC:t – Ilmoitus tällä tietokoneella (3.4.9) |
| `addon_phone` | päällä | Peliesi DLC:t – Ilmoitus puhelimessa (3.4.9) |
| `lo_on` | päällä | Käynnistysasetukset – Katso itsestään. Lukee tämän yhden tiedoston tällä tietokoneella. Steamiltä ei kysytä mitään. (3.5.0) |
| `lo_auto` | päällä | Käynnistysasetukset – Kirjoita muutokset heti, kun Steam on suljettu. Pois: ne odottavat, kunnes painat ”Kirjoita nyt”. Steamiä ei koskaan suljeta tätä varten. (3.5.0) |
| `lo_notice` | päällä | Käynnistysasetukset – Merkitse muistiin, mitä muutetaan tämän ohjelman ulkopuolella. Ilman tätä ei voi palauttaa mitään, minkä Steam on unohtanut. (3.5.0) |
| `lo_order` | `name` | Käynnistysasetukset – Listan järjestys: `name` = Nimen mukaan / `hours` = Eniten pelatut ensin / `changed` = Viimeksi muutettu ensin (3.5.0) |
| `lo_minutes` | 60 | Käynnistysasetukset – Katso … minuutin välein [5–1440] (3.5.0) |
| `lo_wait` | 10 | Käynnistysasetukset – Odota … sekuntia Steamin sulkeutumisen jälkeen [0–120] (3.5.0) |
| `lo_hints` | päällä | Käynnistysasetukset – Kerro, mikä näyttää lipsahdukselta. Avoin lainausmerkki, sana kahdesti, %command% puuttuu. Vain vihjeitä: mitä peli ymmärtää, sen tietää vain se itse. (3.5.0) |
| `lo_tools` | pois | Käynnistysasetukset – Myös kirjastosi ulkopuoliset. Hyvitetyt pelit ja työkalut jättävät usein käynnistysasetuksensa jälkeensä. Steam kertoo niistä täällä vain numeron. (3.5.0) |
| `lo_keep` | 365 | Käynnistysasetukset – Säilytä muutokset … päivää (0 = ikuisesti) [0–3650] (3.5.0) |
| `lo_backups` | 10 | Käynnistysasetukset – Kopioita Steamin tiedostosta [1–50]. Kopio tehdään ennen jokaista kirjoitusta. Vanhin poistuu, kun niitä on enemmän. (3.5.0) |
| `lo_desktop` | päällä | Käynnistysasetukset – Ilmoitus tällä tietokoneella (3.5.0) |
| `lo_templates` | `["-novid -nojoy", "-windowed -noborder", "gamemoderun %command%"]` | Käynnistysasetukset – Tallenna malliksi (3.5.0) |
| `players_on` | päällä | Pelaajamäärät – Katso itsestään. Steam vastaa yhdestä pelistä kysymystä kohti. Siksi suuresta kirjastosta kysytään kourallinen kerrallaan pitkin päivää, ilman avainta tai kirjautumista. (3.5.2) |
| `players_hours` | 24 | Pelaajamäärät – Katso … tunnin välein [3–336] (3.5.2) |
| `players_tell` | `none` | Pelaajamäärät – Lähetä ilmoitus: `none` = Ei koskaan / `wake` = Kun peli herää / `fall` = Kun peli nukahtaa / `both` = Molemmat (3.5.2) |
| `players_order` | `most` | Pelaajamäärät – Listan järjestys: `most` = Eniten pelaajia ensin / `least` = Vähiten pelaajia ensin / `change` = Suurin ero ensin / `name` = Nimen mukaan / `hours` = Eniten pelatut ensin (3.5.2) |
| `players_tiny` | 20 | Pelaajamäärät – Tuskin ketään: alle … pelaajaa [2–1000] (3.5.2) |
| `players_big` | 10000 | Pelaajamäärät – Täysi sali: alkaen … pelaajasta [100–1000000] (3.5.2) |
| `players_rise` | 200 | Pelaajamäärät – Herää: vähintään … % tavallista enemmän [20–5000] (3.5.2) |
| `players_fall` | 70 | Pelaajamäärät – Nukahtaa: vähintään … % tavallista vähemmän [20–95] (3.5.2) |
| `players_least` | 50 | Pelaajamäärät – … ja vähintään näin monella pelaajalla [1–100000]. Muuten yhdestä pelaajasta neljään olisi 300 %:n ryntäys. (3.5.2) |
| `players_days` | 14 | Pelaajamäärät – Tavallinen on viimeisten … päivän keskitaso [3–60]. Ohjelma tarvitsee kolme omaa päivää, ennen kuin se osaa sanoa, mikä pelille on tavallista. (3.5.2) |
| `players_sure` | 3 | Pelaajamäärät – Lasketaan vain, jos tilanne on sama vielä … tunnin kuluttua [0–72]. Neljältä aamulla jokainen peli on hiljainen. 0 = ensimmäinen katsominen riittää. (3.5.2) |
| `players_played` | pois | Pelaajamäärät – Vain pelit, joita olen pelannut (3.5.2) |
| `players_apps` / `players_tools` / `players_demos` | pois / pois / pois | Pelaajamäärät – Myös ohjelmat / Myös työkalut / Myös demot (4.0.6) |
| `players_family` | päällä | Pelaajamäärät – Laske mukaan Steam-perheeltä lainatut pelit (3.5.2) |
| `players_skip` | `[]` | Pelaajamäärät – Jätä nämä pelit pois. AppID:t pilkuilla erotettuina. Niitä ei lasketa luetteloon eikä summiin. (3.5.2) |
| `players_batch` | 200 | Pelaajamäärät – Pelejä katsomista kohti [20–2000]. Itsestään tapahtuva katsominen kysyy näin monesta pelistä, seuraavat tulevat 15 minuutin kuluttua. Painike kysyy niistä kaikista. (3.5.2) |
| `players_pause` | 1.5 | Pelaajamäärät – Tauko kahden kysymyksen välillä, sekuntia [0.5–30] (3.5.2) |
| `players_keep` | 60 | Pelaajamäärät – Säilytä päivittäiset luvut … päivää [7–365] (3.5.2) |
| `players_desktop` | päällä | Pelaajamäärät – Ilmoitus tällä tietokoneella (3.5.2) |
| `players_phone` | päällä | Pelaajamäärät – Ilmoitus puhelimessa (3.5.2) |
| `cl_on` | päällä | Pelitallennukset Steam Cloudissa – Pidä lista ajan tasalla. Tarvitsee ilmaispakettien verkkokirjautumisen ja yhden kyselyn Steamille joka kerta. (3.5.3) |
| `cl_days` | 3 | Pelitallennukset Steam Cloudissa – Katso … päivän välein [1–90] (3.5.3) |
| `cl_copy` | pois | Pelitallennukset Steam Cloudissa – Kopioi uudet ja muuttuneet tiedostot automaattisesti. Ensimmäisellä kerralla tämä voi kestää hetken: jokainen peli vaatii yhden kyselyn, jokainen tiedosto yhden latauksen. (3.5.3) |
| `cl_dir` | `""` | Pelitallennukset Steam Cloudissa – Kopioiden kansio. Tyhjä = ”Steam-Cloud” Tiedostot-kansiossasi. Jokainen peli saa oman kansionsa. (3.5.3) |
| `cl_scope` | `all` | Pelitallennukset Steam Cloudissa – Mitkä pelit: `all` = Kaikki, joilla on tiedostoja pilvessä / `only` = Vain luettelossa olevat / `except` = Kaikki paitsi luettelossa olevat / `absent` = Vain pelit, joita ei ole asennettu tälle tietokoneelle (3.5.3) |
| `cl_games` | `[]` | Pelitallennukset Steam Cloudissa – Luettelo peleistä (AppID:t). Numeroita pilkuilla erotettuina, esimerkiksi 620, 440. AppID näkyy kauppasivun osoitteessa. (3.5.3) |
| `cl_hidden` | pois | Pelitallennukset Steam Cloudissa – Kopioi myös piilotettujen pelien tiedostot. Niiden nimi näkyisi silloin kansiossa kaikille. (3.5.3) |
| `cl_keep` | 3 | Pelitallennukset Steam Cloudissa – Kunkin tiedoston säilytettävät vanhemmat versiot [0–50]. Ne ovat pelin kansiossa ”_old”. 0 = uusi versio korvaa vanhan. (3.5.3) |
| `cl_recheck` | 14 | Pelitallennukset Steam Cloudissa – Katso jokainen peli uudelleen … päivän kuluttua [1–365]. Steamin luettelo näyttää vain määrän ja pyöristetyn koon. Näin löytyy myös tiedosto, joka muuttui kasvamatta. (3.5.3) |
| `cl_file_mb` | 500 | Pelitallennukset Steam Cloudissa – Jätä pois tiedostot, jotka ovat suurempia kuin … Mt [1–10000] (3.5.3) |
| `cl_free_mb` | 1000 | Pelitallennukset Steam Cloudissa – Jätä asemalle vapaaksi vähintään … Mt (0 = älä tarkista) [0–1000000] (3.5.3) |
| `cl_pause` | 1 | Pelitallennukset Steam Cloudissa – Tauko kahden kysymyksen välillä, sekuntia [0.5–30] (3.5.3) |
| `cl_order` | `size` | Pelitallennukset Steam Cloudissa – Listan järjestys: `size` = Suurimmat ensin / `name` = Nimen mukaan / `files` = Eniten tiedostoja ensin / `copied` = Viimeksi kopioidut ensin (3.5.3) |
| `cl_tell` | `trouble` | Pelitallennukset Steam Cloudissa – Ilmoitukset kopioiduista tiedostoista: `trouble` = Vain kun jokin meni vikaan / `all` = Aina kun jotain kopioitiin / `none` = Ei koskaan (3.5.3) |
| `cl_desktop` | päällä | Pelitallennukset Steam Cloudissa – Ilmoitus tällä tietokoneella (3.5.3) |
| `cl_phone` | päällä | Pelitallennukset Steam Cloudissa – Ilmoitus puhelimessa (3.5.3) |
| `jot_tell` | `none` | Pelimuistiinpanot – Muistuta minua: `none` = Ei koskaan / `start` = Kun peli alkaa / `stop` = Kun peli päättyy / `both` = Molemmat. Pelin alkaessa sen muistiinpano tulee näkyviin, lopussa sinulta kysytään, mihin jäit. Tämän ohjelman idlaamia pelejä ei lasketa. (3.5.5) |
| `jot_scale` | `stars` | Pelimuistiinpanot – Arvosanojen muoto: `stars` = Viisi tähteä, myös puolikkaat / `ten` = 1–10 / `hundred` = 1–100 (3.5.5) |
| `jot_order` | `changed` | Pelimuistiinpanot – Listan järjestys: `changed` = Viimeksi muutettu ensin / `name` = Nimen mukaan / `rating` = Paras arvosana ensin / `hours` = Eniten pelatut ensin (3.5.5) |
| `jot_pinned` | pois | Pelimuistiinpanot – Muistuta vain kiinnitetyistä peleistä (3.5.5) |
| `jot_known` | pois | Pelimuistiinpanot – Kysy lopussa vain, jos pelillä on jo muistiinpano (3.5.5) |
| `jot_after` | 10 | Pelimuistiinpanot – Kysy vasta näin monen peliminuutin jälkeen [0–600] (3.5.5) |
| `jot_again` | 60 | Pelimuistiinpanot – Näytä sama muistiinpano uudelleen aikaisintaan … minuutin kuluttua [0–1440] (3.5.5) |
| `jot_show` | 300 | Pelimuistiinpanot – Muistiinpanon merkkejä ilmoituksessa [20–1000] (3.5.5) |
| `jot_never` | `[]` | Pelimuistiinpanot – Älä koskaan muistuta näistä peleistä (AppID:t pilkuilla erotettuina) (3.5.5) |
| `jot_desktop` | päällä | Pelimuistiinpanot – Ilmoitus tällä tietokoneella (3.5.5) |
| `jot_phone` | pois | Pelimuistiinpanot – Ilmoitus puhelimessa. Ilmoitus mainitsee pelin ja kertoo, että muistiinpano on olemassa. Kirjoittamasi teksti ei ole siinä. (3.5.5) |
| `shops_on` | pois | Pelit muista kaupoista – Lue luettelot itsestään. Tarvitaan vain viesteihin. Ilman sitä tiedostot luetaan, kun avaat sivun. (3.5.6) |
| `shops_hours` | 24 | Pelit muista kaupoista – Katso … tunnin välein [1–336] (3.5.6) |
| `shops_tell` | `none` | Pelit muista kaupoista – Lähetä ilmoitus: `none` = Ei koskaan / `double` = Kun omistan pelin kahteen kertaan / `wish` = Kun omistan toiveen jo muualla / `both` = Molemmat (3.5.6) |
| `shops_order` | `name` | Pelit muista kaupoista – Listan järjestys: `name` = Nimen mukaan / `shop` = Kaupoittain / `hours` = Eniten pelatut ensin (3.5.6) |
| `shops_epic` | päällä | Pelit muista kaupoista – Epic Games Launcher. Tuntee asennetut pelisi ja yleensä myös muun Epic-kirjastosi. (3.5.6) |
| `shops_galaxy` | päällä | Pelit muista kaupoista – GOG Galaxy (3.5.6) |
| `shops_linked` | päällä | Pelit muista kaupoista – Myös se, mikä on liitetty GOG Galaxyyn. Jos olet liittänyt Galaxyyn Epicin, Xboxin, Ubisoftin tai muita, myös niiden pelit näkyvät. Steam jätetään pois. (3.5.6) |
| `shops_heroic` | päällä | Pelit muista kaupoista – Heroic Games Launcher. Tuntee Epicin, GOGin ja Amazonin, myös Linuxissa ja Macissa. (3.5.6) |
| `shops_amazon` | päällä | Pelit muista kaupoista – Amazon Games (3.5.6) |
| `shops_loose` | päällä | Pelit muista kaupoista – Jätä versionimi huomiotta verrattaessa. Nimen perässä olevaa ”Ultimate Edition” tai ”GOTY” ei lasketa. Tällaiset osumat merkitään sanalla ”luultavasti”. Remasterit pysyvät omina peleinään. (3.5.6) |
| `shops_family` | pois | Pelit muista kaupoista – Laske mukaan Steam-perheeltä lainatut pelit (3.5.6) |
| `shops_wishes` | päällä | Pelit muista kaupoista – Vertaa Steam-toivelistaani. Käyttää toivelistaa sellaisena kuin tämä ohjelma sen viimeksi luki, joten Steamiltä ei kysytä tätä varten. (3.5.6) |
| `shops_apart` | `[]` | Pelit muista kaupoista – Älä koskaan vertaa näitä pelejä. Nimiä pilkuilla erotettuina, peleille, joilla vain sattuu olemaan sama nimi. Hiiren oikea painike luettelossa tekee saman. (3.5.6) |
| `shops_desktop` | päällä | Pelit muista kaupoista – Ilmoitus tällä tietokoneella (3.5.6) |
| `shops_phone` | päällä | Pelit muista kaupoista – Ilmoitus puhelimessa (3.5.6) |
| `comp_on` | päällä | Ohjelmat peleillesi – Käynnistä ja sulje ohjelmat automaattisesti. Pois: mikään ei enää käynnisty. Juuri nyt auki oleva suljetaan silti pelin jälkeen. (3.5.8) |
| `comp_linger` | 15 | Ohjelmat peleillesi – Odota pelin jälkeen (sekuntia) [0–600]. Peli, joka kaatuu tai käynnistyy uudelleen tässä ajassa, ei sulje ohjelmia. (3.5.8) |
| `comp_grace` | 10 | Ohjelmat peleillesi – Aika sulkeutua (sekuntia) [1–120]. Sen jälkeen se katsotaan sulkeutumattomaksi. Väkisin vain silloin, kun olet valinnut niin ohjelmalle. (3.5.8) |
| `comp_keep` | 100 | Ohjelmat peleillesi – Merkintöjä historiassa (0 = ei yhtään) [0–1000] (3.5.8) |
| `comp_tell` | `trouble` | Ohjelmat peleillesi – Lähetä ilmoitus: `none` = Ei koskaan / `trouble` = Vain kun jokin menee pieleen / `all` = Jokainen käynnistys ja jokainen lopetus (3.5.8) |
| `comp_never` | `[]` | Ohjelmat peleillesi – Pelit, jotka eivät koskaan käynnistä ohjelmaa (AppID:t pilkuin erotettuina) (3.5.8) |
| `comp_desktop` | päällä | Ohjelmat peleillesi – Ilmoitus tällä tietokoneella (3.5.8) |
| `comp_phone` | pois | Ohjelmat peleillesi – Ilmoitus puhelimessa (3.5.8) |
| `mods_on` | päällä | Workshop-modit – Seuraa modejani. Yksi kysymys Steamille 100 modia kohti, ilman avainta ja ilman kirjautumista. (3.5.9) |
| `mods_hours` | 12 | Workshop-modit – Katso … tunnin välein [1–336] (3.5.9) |
| `mods_fresh` | 14 | Workshop-modit – Lasketaan äskettäin päivitetyksi … päivää [1–365] (3.5.9) |
| `mods_sure` | 6 | Workshop-modit – Ilmoita kadonneesta modista vasta … tunnin kuluttua [0–72]. Siihen mennessä toisen katsomisen on sanottava samaa. Jotkut tekijät vain piilottavat modin hetkeksi, kun he työstävät sitä. (3.5.9) |
| `mods_skip` | `[]` | Workshop-modit – Jätä pois näiden pelien modit. Numeroita pilkuilla erotettuina, esimerkiksi 620, 440. AppID näkyy kauppasivun osoitteessa. (3.5.9) |
| `mods_copy` | pois | Workshop-modit – Kopioi uudet ja muuttuneet modit itsestään. Tarvitsee saman verran lisää tilaa kuin itse modit. Lista näyttää, paljonko se on. (3.5.9) |
| `mods_dir` | `` | Workshop-modit – Kopioiden kansio. Tyhjä = ”Steam-Workshop” Tiedostot-kansiossasi. Sen sisällä on kansio jokaiselle pelille ja siinä kansio jokaiselle modille. (3.5.9) |
| `mods_scope` | `all` | Workshop-modit – Minkä pelien modit kopioidaan: `all` = Kaikki pelit, joissa on modeja / `only` = Vain luettelossa olevat / `except` = Kaikki paitsi luettelossa olevat (3.5.9) |
| `mods_games` | `[]` | Workshop-modit – Luettelo peleistä (AppID:t). Numeroita pilkuilla erotettuina, esimerkiksi 620, 440. AppID näkyy kauppasivun osoitteessa. (3.5.9) |
| `mods_gone_only` | pois | Workshop-modit – Kopioi vain kadonneet modit. Säästää paljon tilaa, mutta Steam voi olla nopeampi ja poistaa tiedostot ennen kuin ohjelma huomaa. (3.5.9) |
| `mods_hidden` | pois | Workshop-modit – Kopioi myös piilotettujen pelien modit. Niiden nimi näkyisi silloin kansiossa kaikille. (3.5.9) |
| `mods_keep` | 1 | Workshop-modit – Modin säilytettävät vanhat versiot [0–20]. Ne ovat pelin kansiossa ”_old”: tie takaisin, kun päivitys rikkoo pelitallennuksesi. 0 = uusi versio korvaa vanhan. (3.5.9) |
| `mods_item_mb` | 5000 | Workshop-modit – Jätä pois modit, joiden koko on yli … Mt [1–200000] (3.5.9) |
| `mods_free_mb` | 5000 | Workshop-modit – Jätä asemalle vapaaksi vähintään … Mt (0 = älä tarkista) [0–1000000] (3.5.9) |
| `mods_order` | `state` | Workshop-modit – Listan järjestys: `state` = Ensin ne, jotka kaipaavat huomiota / `changed` = Viimeksi muuttuneet ensin / `name` = Nimen mukaan / `game` = Pelin mukaan / `size` = Suurimmat ensin (3.5.9) |
| `mods_tell` | `none` | Workshop-modit – Ilmoitukset modeista: `none` = Ei koskaan / `gone` = Vain kun jokin on kadonnut / `update` = Vain päivityksistä / `both` = Molemmista (3.5.9) |
| `mods_desktop` | päällä | Workshop-modit – Ilmoitus tällä tietokoneella (3.5.9) |
| `mods_phone` | päällä | Workshop-modit – Ilmoitus puhelimessa (3.5.9) |
| `dl_on` | päällä | Steamin lataukset – Pidä Steamin latauksia silmällä. Lukee, mitä Steam muutenkin kirjoittaa tällä tietokoneella, ja pitää listaa valmistuneista. Steamiltä ei kysytä tätä varten mitään verkosta. (3.4.6) |
| `dl_yield` | pois | Steamin lataukset – Idlaus antaa tilaa latauksille. Vain, kun Steam pidättelee latausta idlauksen vuoksi. Peliaika, saavutukset ja keräilykortit ovat tauolla, kunnes kaikki on ladattu, ja jatkavat sitten itse. Jos sallit Steamissä lataukset pelaamisen aikana, tätä ei tarvita. (3.4.6) |
| `dl_power` | `wait` | Steamin lataukset – Lataukset ja tietokoneen lepotila: `off` = Eivät liity toisiinsa / `wait` = Tietokone pysyy hereillä, kunnes kaikki on ladattu (suositus) / `alone` = … ja pelkät latauksetkin voivat sammuttaa sen lopuksi. Mitä lopussa tapahtuu, päätät kohdassa ”Tietokoneen lepotila”; niin kauan kuin siellä ei ole valittu mitään, tietokone vain pysyy hereillä. Latauksia, jotka olet keskeyttänyt tai jotka Steam on ajoittanut myöhemmäksi, ei lasketa. (3.4.6) |
| `dl_tell` | `none` | Steamin lataukset – Ilmoita, kun jotain valmistuu: `none` = Ei koskaan / `each` = Jokainen peli / `all` = Kerran, kun kaikki on ladattu (3.4.6) |
| `dl_held` | pois | Steamin lataukset – Ilmoita, kun Steam pidättelee latausta (3.4.6) |
| `dl_unit` | `bytes` | Steamin lataukset – Näytä nopeus yksikössä: `bytes` = Mt/s / `bits` = Mbit/s (3.4.6) |
| `dl_held_after` | 10 | Steamin lataukset – Toimi, kun lataus on ollut pidätettynä … minuuttia [1–1440] (3.4.6) |
| `dl_yield_max` | 120 | Steamin lataukset – Anna tilaa enintään … minuuttia [5–1440]. Sen jälkeen idlaus jatkuu ja antaa uudelleen tilaa vasta toiselle lataukselle. Jos mitään ei lataudu, vaikka tilaa annettiin, se jatkuu 15 minuutin kuluttua. (3.4.6) |
| `dl_yield_from` | 0 | Steamin lataukset – Anna tilaa vasta klo … alkaen [0–23] (3.4.6) |
| `dl_yield_to` | 0 | Steamin lataukset – … klo … asti [0–23]. Sama tunti kahdesti tarkoittaa koko päivää. (3.4.6) |
| `dl_every` | 15 | Steamin lataukset – Kun jotain on avoinna: katso … sekunnin välein [5–600] (3.4.6) |
| `dl_calm` | 60 | Steamin lataukset – Muuten: katso … sekunnin välein [10–3600] (3.4.6) |
| `dl_min_mb` | 0 | Steamin lataukset – Ilmoita vasta, kun koko on … Mt [0–1000000] (3.4.6) |
| `dl_tools` | pois | Steamin lataukset – Laske Steamin omat työkalut (Proton, jaettavat paketit) (3.4.6) |
| `dl_never` | `[]` | Steamin lataukset – Ohita nämä pelit. AppID:t pilkuin erotettuina. Niitä ei näytetä eikä niistä ilmoiteta, eikä idlaus anna niille tilaa. (3.4.6) |
| `dl_keep` | 365 | Steamin lataukset – Säilytä lista … päivää (0 = aina) [0–3650] (3.4.6) |
| `dl_desktop` | päällä | Steamin lataukset – Ilmoitus tällä tietokoneella (3.4.6) |
| `dl_phone` | päällä | Steamin lataukset – Ilmoitus puhelimessa (3.4.6) |
| `savegame_ludusavi`, `savegame_ludusavi_scope`, `_save` / `_config` / `_untagged` / `_other_os` / `_proton` / `_registry` / `_cloud`, `_max_files` / `_max_mb`, `_extra_roots`, `_url` | true, library, true/true/true/false/true/true/true, 20000/4096, [], "" | pelitallennukset (Ludusavi, 1.3.9) |
| `savegame_nonsteam` | true | Etsi myös niiden tallennukset (suositus) (2.5.5) |
| `savegame_nonsteam_shortcuts` | true | Pelit, jotka lisäsit Steamiin itse (2.5.5) |
| `savegame_nonsteam_hidden` | true | Myös Steamissä piilotetut (2.5.5) |
| `savegame_nonsteam_unknown` | true | Luettele ne, vaikka tallennuspaikkaa ei tunneta (2.5.5) |
| `savegame_nonsteam_match` | kansio | Etsi tietokannasta (2.5.5) |
| `savegame_nonsteam_steam_places` | false | Tarkista myös paikat, jotka on tarkoitettu vain Steam-versiolle (2.5.5) |
| `savegame_nonsteam_folders` | [] | Kansiot, joissa on muita pelejä (erotin ;) (2.5.5) |
| `savegame_own_games` | [] | Omat pelit (2.5.5) |
| `savegame_registry_machine` | true | Myös tietokoneen kaikkien käyttäjien avaimet (niiden palauttaminen vaatii järjestelmänvalvojan oikeudet) (2.5.5) |
| `savegame_registry_mode` | yhdistä | Palautettaessa (2.5.5) |
| `savegame_registry_max_kb` | 10240 | Turvajarru – enintään kt peliä kohti (2.5.5) |
| `save_editor_backup` / `_backup_keep` / `_full_backup`, `_confirm`, `_keep_types`, `_check_changed`, `_decompress`, `_hex_fallback`, `_max_mb`, `_sqlite_rows`, `_case` / `_regex` / `_keys` / `_values` / `_whole`, `_hex_width`, `_endian`, `_json_indent`, `_encoding`, `_registry`, `_list_all`, `_format_map` | true / 20 / false, true, true, true, true, true, 64, 5000, false/false/true/true/false, 16, little, auto, auto, true, false, "" | pelitallennusten muokkain (1.4.1) |
| `savetab_show`, `_autoscan`, `_extra`, `_backups`, `_sort`, `_double` | all, true, true, true, name, edit | 💾 Pelitallennukset (1.4.7) |
| `cheats_prefer`, `_only_library`, `_confirm`, `_verify`, `_clamp`, `_check_running`, `_group_digits`, `_mod_updates`, `_own_file` | true, false, true, true, true, true, true, true, "" | Pelitallennukset selkokielellä, huijausvalikko ja modit (1.5.7) |
| `collections_rules` / `collections_prefix` | `tag`, `playtime` / `SIA · ` | järjestä kokoelmat |
| `collections_auto_rules` | [] | omat automaattiset säännöt kokoelmille (1.5.3) |
| `collections_min_size` | 2 | sisäänrakennettujen sääntöjen pienin kokoelma (1.5.3) |
| `store_search_facts_limit` | 200 | pelejä, joista kysytään yhdellä napsautuksella: ”Lataa läpipeluuajat ja ProtonDB” kauppahaussa (1.9.0) |
| `proton_cache_days` | 30 | päiviä ennen kuin ProtonDB:ltä kysytään pelistä uudelleen (1.9.0) |
| `proton_pause_ms` | 300 | tauko kahden ProtonDB-kyselyn välissä millisekunteina (1.9.0) |
| `bundles_auto` | päällä | Päivitä automaattisesti, kun lista on liian vanha (2.1.1) |
| `bundles_cache_hours` | 24 | Liian vanha (tunnin jälkeen) (2.1.1) |
| `bundles_full_days` | 14 | Käy kaikki numerot läpi uudelleen (päivän välein) (2.1.1) |
| `bundles_pause_ms` | 500 | Tauko kyselyiden välissä (ms) (2.1.1) |
| `bundles_limit` | 5000 | Näytettäviä rivejä enintään (0 = kaikki, suositus 5000) (2.1.1) |
| `bundles_double` | kauppa | Kaksoisnapsautus (2.1.1) |
| `cart_max_items` | 50 | Enintään napsautusta kohti (2.1.1) |
| `cart_batch` | 10 | Lähetetään kerralla (2.1.1) |
| `cart_pause_ms` | 1000 | Tauko kahden erän välissä (ms) (2.1.1) |
| `cart_confirm` | päällä | Näytä ensin lista päivän hinnoilla (2.1.1) |
| `cart_warn_total` | 50 | Kysy vielä kerran, kun summa ylittää (€, 0 = ei koskaan) (2.1.1) |
| `cart_unmark` | päällä | Poista merkinnät sen jälkeen (2.1.1) |
| `cart_open` | selain | Sen jälkeen (2.1.1) |
| `pkgs_on` | pois | Säilytä koko pakettiluettelo välimuistissa (2.1.9) |
| `pkgs_scope` | piilotettu | Kuinka paljon (2.1.9) |
| `pkgs_stream` | päällä | Päivitä muuttuneet paketit Steamin muutoslistalta (2.1.9) |
| `pkgs_minutes` | 5 | Katso muutoslista (minuutin välein) (2.1.9) |
| `pkgs_full_days` | 30 | Käy kaikki läpi uudelleen (päivän kuluttua) (2.1.9) |
| `pkgs_recent` | 100000 | Uusimmat pakettinumerot lyhyessä ajossa (2.1.9) |
| `pkgs_pause_ms` | 500 | Tauko kyselyiden välissä (ms) (2.1.9) |
| `pkgs_single` | pois | Näytä pelipakettien haussa myös paketit, joissa on vain yksi peli (2.1.9) |
| `mkt_on` | pois | Pidä koko Steamin kauppapaikka välimuistissa (2.3.8) |
| `mkt_scope` | kaikki | Mitä ladataan (2.3.8) |
| `mkt_auto` | päällä | Päivitä automaattisesti (2.3.8) |
| `mkt_days` | 7 | Päivitysväli (päivää) (2.3.8) |
| `mkt_pause` | 5 | Tauko kahden kysymyksen välillä (sekuntia) (2.3.8) |
| `mkt_rest_minutes` | 5 | Tauko viestin ”liikaa pyyntöjä” jälkeen (minuuttia, kaksinkertaistuu joka kerta) (2.3.8) |
| `mkt_only` | "" | Vain nämä pelit (AppID:t) (2.3.8) |
| `mkt_skip` | "" | Jätä pois nämä pelit (AppID:t) (2.3.8) |
| `mkt_points` | 60 | Säilytettävät aiemmat hinnat esinettä kohti (2.3.8) |
| `mkt_results` | 1000 | Haun osumia enintään (2.3.8) |
| `mkt_convert` | päällä | Muunna hinnat omaan valuuttaani (2.3.8) |
| `mh_on` | pois | Lataa jokaisen esineen hintahistoria (2.4.4) |
| `mh_scope` | kaikki | Mitä ladataan (2.4.4) |
| `mh_own_first` | päällä | Omat esineeni ennen kaikkea muuta (2.4.4) |
| `mh_order` | tarjoukset | Mikä tulee ensin (2.4.4) |
| `mh_days` | 0 | Kysy Steamiltä historiaa uudelleen (2.4.4) |
| `mh_keep_days` | 0 | Kuinka paljon historiaa säilytetään (2.4.4) |
| `mh_min_offers` | 0 | Vain esineet, joista on vähintään näin monta tarjousta (2.4.4) |
| `mh_min_price` | 0.0 | Vain esineet, joiden hinta on vähintään (Yhdysvaltain dollaria) (2.4.4) |
| `mh_only` | "" | Vain nämä pelit (AppID:t) (2.4.4) |
| `mh_skip` | "" | Jätä pois nämä pelit (AppID:t) (2.4.4) |
| `mh_pause` | 8 | Tauko kahden kysymyksen välillä (sekuntia) (2.4.4) |
| `mh_adapt` | päällä | Hidasta itse viestin ”liikaa pyyntöjä” jälkeen (2.4.4) |
| `mh_rest_minutes` | 5 | Tauko viestin ”liikaa pyyntöjä” jälkeen (minuuttia, kaksinkertaistuu joka kerta) (2.4.4) |
| `mh_cap_gb` | 10 | Tämä tiedosto saa kasvaa enintään (Gt) (2.4.4) |
| `mh_min_free_gb` | 5 | Jätä asemalle aina näin paljon vapaaksi (Gt) (2.4.4) |
| `swap_need` | puuttuu | Vaihda kortteja – Saat (2.6.5) |
| `swap_fair` | puuttuu | Vaihda kortteja – Toinen henkilö saa (2.6.5) |
| `swap_keep` | 1 | Vaihda kortteja – Montako kutakin korttia pidät itse (2.6.5) |
| `swap_max` | 20 | Vaihda kortteja – Enintään näin monta vaihtoa tarjousta kohti (0 = kaikki) (2.6.5) |
| `swap_foil` | päällä | Vaihda kortteja – Vaihda myös kiiltokortteja (kiilto vain kiiltoon) (2.6.5) |
| `swap_skip_full` | päällä | Vaihda kortteja – Jätä pois merkit, jotka ovat jo korkeimmalla tasolla (2.6.5) |
| `swap_keep_theirs` | 1 | Vaihda kortteja – Montako kutakin korttia toinen henkilö pitää (2.6.5) |
| `swap_max_loss` | 0.0 | Vaihda kortteja – Korttisi saa olla enintään näin paljon arvokkaampi (0 = miten paljon tahansa) (2.6.5) |
| `swap_skip_games` | – | Vaihda kortteja – Ohita nämä pelit (AppID:t) (2.6.5) |
| `swap_remember_days` | 3 | Vaihda kortteja – Pane avatun tarjouksen kortit syrjään näin moneksi päiväksi (0 = ei) (2.6.5) |
| `swap_most` | 50 | Vaihda kortteja – Enintään näin monta henkilöä hakua kohti (0 = kaikki) (2.6.5) |
| `swap_pause` | 8 | Vaihda kortteja – Tauko kahden kysymyksen välillä (sekuntia) (2.6.5) |
| `swap_login` | pois | Vaihda kortteja – Lue omalla kirjautumisellasi (näyttää myös vain kavereille avoimet tavaraluettelot) (2.6.5) |
| `swap_fill` | päällä | Vaihda kortteja – Mainitse kortit vaihtosivun linkissä (2.6.5) |
| `swap_only` | pois | Vaihda kortteja – Luettele vain henkilöt, joiden kanssa on sopivia vaihtoja (2.6.5) |
| `swap_hours` | 12 | Vaihda kortteja – Kavereiden kortit ovat ajan tasalla näin monta tuntia (2.6.5) |
| `swap_people` | [] | Vaihda kortteja – Lisää henkilö (2.6.5) |
| `swap_hidden` | [] | Vaihda kortteja – Älä koskaan kysy tältä henkilöltä (2.6.5) |
| `buy_goal` | `set` | Osta puuttuvat kortit – Tavoite: `set` = jokainen sarja kerran valmiiksi / `level` = valittuun merkkitasoon asti (4.0.1) |
| `buy_level` | 5 | Osta puuttuvat kortit – Kerää kortteja tähän merkkitasoon asti [1–5] (3.2.7) |
| `buy_foil` | pois | Osta puuttuvat kortit – Myös kiiltomerkit (kallista) (3.2.7) |
| `buy_min_have` | 1 | Osta puuttuvat kortit – Vain sarjat, joista on vähintään näin monta eri korttia (0 = myös aloittamattomat) [0–20] (3.2.7) |
| `buy_min_share` | 0 | Osta puuttuvat kortit – Vain sarjat, joista on koossa vähintään tämä prosenttiosuus [0–100] (3.2.7) |
| `buy_min_hours` | 0 | Osta puuttuvat kortit – Vain pelit, joissa on vähintään näin monta tuntia [0–100000] (3.2.7) |
| `buy_max_sets` | 10 | Osta puuttuvat kortit – Näin monta sarjaa kerralla (0 = kaikki) [0–500] (3.2.7) |
| `buy_order` | `fewest` | Osta puuttuvat kortit – Mitkä sarjat tulevat ensin: `fewest` = vähiten puuttuvia kortteja / `cheap` = halvimmat / `played` = eniten pelatut ensin / `name` = nimen mukaan (3.2.7) |
| `buy_max_card` | 0 | Osta puuttuvat kortit – Jätä pois sarjat, joissa on tätä kalliimpi kortti (0 = ei rajaa) [0–1000] (3.2.7) |
| `buy_max_set` | 0 | Osta puuttuvat kortit – Jätä pois sarjat, jotka maksavat yhteensä enemmän kuin (0 = ei rajaa) [0–10000] (3.2.7) |
| `buy_budget` | 0 | Osta puuttuvat kortit – Älä ylitä tätä summaa yhdellä kertaa (0 = ei rajaa) [0–100000] (3.2.7) |
| `buy_skip_drops` | pois | Osta puuttuvat kortit – Jätä pois pelit, joista putoaa vielä kortteja ilmaiseksi (3.2.7) |
| `buy_skip_games` | – | Osta puuttuvat kortit – Ohita nämä pelit (AppID:t) (3.2.7) |
| `buy_again_days` | 1 | Osta puuttuvat kortit – Älä ehdota sarjaa uudelleen näin moneen päivään sen jälkeen, kun se on avattu Steamissä [0–60] (3.2.7) |
| `buy_per_page` | 15 | Osta puuttuvat kortit – Eri kortteja yhdellä Steamin sivulla [1–100] (3.2.7) |
| `buy_open` | päällä | Osta puuttuvat kortit – Lue liian vanhat tiedot, kun sivu avataan (3.2.7) |
| `buy_pause` | 3 | Osta puuttuvat kortit – Tauko kahden kysymyksen välillä (sekuntia) [1–60] (3.2.7) |
| `buy_hours` | 6 | Osta puuttuvat kortit – Kortit ja hinnat ovat ajantasaisia näin monta tuntia [1–720] (3.2.7) |
| `buy_all` | päällä | Osta puuttuvat kortit – Lue kaikkien sopivien sarjojen hinnat vähitellen taustalla (3.9.8) |
| `buy_all_pause` | 8 | Osta puuttuvat kortit – Tauko kahden kysymyksen välillä taustalla (sekuntia) [3–120] (3.9.8) |
| `buy_all_days` | 7 | Osta puuttuvat kortit – Lue hinnat taustalla uudelleen näin monen päivän jälkeen [1–90] (3.9.8) |
| `fc_by` | `total` | Vertaa kavereihin – Sijoitukset lasketaan: `total` = kaikista tunneista / `recent` = kahdesta viime viikosta (3.1.2) |
| `fc_view` | `friends` | Vertaa kavereihin – Näytä ensin: `friends` = Kaverit / `together` = Yksi kaveri / `games` = Peli kerrallaan (3.1.2) |
| `fc_open` | päällä | Vertaa kavereihin – Lue liian vanhat tiedot, kun sivu avataan (3.1.2) |
| `fc_free` | päällä | Vertaa kavereihin – Laske mukaan pelatut ilmaispelit (3.1.2) |
| `fc_private` | päällä | Vertaa kavereihin – Listaa myös kaverit, joiden tunnit eivät näy (3.1.2) |
| `fc_played` | pois | Vertaa kavereihin – Vain pelit, joita molemmat ovat pelanneet (3.1.2) |
| `fc_min_hours` | 0 | Vertaa kavereihin – Pelit: vasta näin monesta tunnista alkaen (0 = kaikki) [0–10000] (3.1.2) |
| `fc_skip_games` | – | Vertaa kavereihin – Ohita nämä pelit (AppID:t) (3.1.2) |
| `fc_most` | 0 | Vertaa kavereihin – Enintään näin monta kaveria kerralla (0 = kaikki) [0–2000] (3.1.2) |
| `fc_pause` | 1 | Vertaa kavereihin – Tauko kahden kysymyksen välillä (sekuntia) [0–60] (3.1.2) |
| `fc_hours` | 24 | Vertaa kavereihin – Kaverien tunnit ovat ajantasaisia näin monta tuntia [1–720] (3.1.2) |
| `fc_hidden` | [] | Vertaa kavereihin – Älä koskaan kysy tältä henkilöltä (3.1.2) |
| `ng_kind` | `any` | Peli-ilta – Mihin se pystyy: `any` = Kaikki moninpelit / `online` = Verkossa / `coop` = Yhdessä (yhteistyöpeli) / `versus` = Toisia vastaan / `couch` = Samalla sohvalla / `lan` = Lähiverkossa (3.6.7) |
| `ng_show` | `any` | Peli-ilta – Kenellä se on: `any` = Kaikki, mikä toimii / `all` = Kaikilla on se / `share` = Yksi kappale riittää / `buy` = Joltakulta se puuttuu (3.6.7) |
| `ng_sort` | `played` | Peli-ilta – Järjestys: `played` = Eniten yhteisiä tunteja / `fresh` = Vähiten pelatut ensin / `liked` = Parhaat arvostelut ensin / `name` = Nimen mukaan / `price` = Halvin ensin (3.6.7) |
| `ng_played` | `any` | Peli-ilta – Pelattu tähän mennessä: `any` = Uudet ja tutut / `new` = Uusi kaikille / `known` = Kaikki tuntevat sen (3.6.7) |
| `ng_missing` | 1 | Peli-ilta – Ehdota ostamista, kun peli puuttuu enintään näin monelta (0 = ei koskaan) [0–10] (3.6.7) |
| `ng_price` | 0 | Peli-ilta – Ehdota ostamista tähän hintaan asti henkilöä kohti (0 = mikä tahansa hinta) [0–500] (3.6.7) |
| `ng_reviews` | 0 | Peli-ilta – Arvostelut: vähintään näin monta prosenttia myönteisiä (0 = ei väliä) [0–100] (3.6.7) |
| `ng_share` | päällä | Peli-ilta – Laske mukaan pelit, joissa on Remote Play Together ja yksi kappale riittää (3.6.7) |
| `ng_free` | päällä | Peli-ilta – Näytä ilmaispelit, jotka jonkun on vielä lisättävä (3.6.7) |
| `ng_most` | 2000 | Peli-ilta – Kysy kaupalta enintään näin monesta pelistä [100–20000] (3.6.7) |
| `ng_open` | päällä | Peli-ilta – Lue puuttuvat tiedot heti, kun ryhmä muuttuu (3.6.7) |
| `ng_names` | päällä | Peli-ilta – Kerro kopioidussa tekstissä, keneltä peli puuttuu (3.6.7) |
| `ng_skip` | – | Peli-ilta – Ohita nämä pelit (AppID:t) (3.6.7) |
| `ng_hours` | 24 | Peli-ilta – Kaupan antamat tiedot ovat voimassa näin monta tuntia [1–168] (3.6.7) |
| `fa_by` | `unlocked` | Vertaa saavutuksia – Sijoitukset lasketaan: `unlocked` = avatut saavutukset / `perfect` = 100 %:n pelit / `average` = keskimääräinen edistyminen (3.2.6) |
| `fa_view` | `friends` | Vertaa saavutuksia – Näytä ensin: `friends` = Kaverit / `together` = Yksi kaveri / `games` = Peli kerrallaan (3.2.6) |
| `fa_show` | `all` | Vertaa saavutuksia – Näytä yhdeltä kaverilta: `all` = kaikki pelit / `theirs` = kaverillasi on enemmän / `mine` = sinulla on enemmän (3.2.6) |
| `fa_open` | päällä | Vertaa saavutuksia – Lue liian vanhat tiedot, kun sivu avataan (3.2.6) |
| `fa_secret` | pois | Vertaa saavutuksia – Näytä piilotettujen saavutusten teksti (3.2.6) |
| `fa_started` | pois | Vertaa saavutuksia – Vain pelit, jotka molemmat ovat aloittaneet (3.2.6) |
| `fa_min_total` | 0 | Vertaa saavutuksia – Pelit: vasta näin monesta saavutuksesta alkaen (0 = kaikki) [0–5000] (3.2.6) |
| `fa_unplayed` | pois | Vertaa saavutuksia – Kysy myös pelejä ilman peliaikaa (enemmän kyselyitä Steamille) (3.2.6) |
| `fa_most` | 0 | Vertaa saavutuksia – Enintään näin monta kaveria kerralla (0 = kaikki) [0–2000] (3.2.6) |
| `fa_pause` | 1 | Vertaa saavutuksia – Tauko kahden kysymyksen välillä (sekuntia) [0–60] (3.2.6) |
| `fa_single` | 50 | Vertaa saavutuksia – Jos Steam vastaa vain peli kerrallaan: kysy enintään näin monesta pelistä kaveria kohti (0 = ei yhtään) [0–500] (3.2.6) |
| `fa_hours` | 72 | Vertaa saavutuksia – Kaverien saavutukset ovat ajantasaisia näin monta tuntia [1–720] (3.2.6) |
| `boom_timer_seconds` | 120 | Itsetuhotila – Turva-ajastin (sekuntia, vähintään 120) (2.6.6) |
| `boom_what` | `idle` | Itsetuhotila – Itsetuhon laji. ”Oikeasti” tarkoittaa: Steam käynnistää pelin aivan kuin olisit napsauttanut Pelaa. Ohjelmat, työkalut ja pelit, jotka tarvitsevat vielä päivityksen, jäävät pois, samoin kaikki, minkä suojaukset estävät. Pelit, jotka toimivat toisen käynnistimen kautta, voit joutua sulkemaan itse. `idle` = Koko kirjasto idlaa / `real` = Kaikki asennetut pelit oikeasti / `both` = Molemmat: asennetut oikeasti, loput idlaavat (3.0.2) |
| `boom_phone` | pois | Itsetuhotila – Puhelimet saavat käynnistää tämän tilan. Pois (suositus): yksikään puhelin ei voi käynnistää sitä, ei edes ylläpitäjän puhelin. Pysäyttäminen toimii aina. Tätä kytkintä voi muuttaa vain täällä tietokoneella. (3.0.2) |
| `boom_real_pause` | 5.0 | Itsetuhotila – Oikeat pelit: tauko kahden välissä (sekuntia) (3.0.2) |
| `boom_real_max` | 0 | Itsetuhotila – Oikeat pelit: enintään (0 = kaikki) (3.0.2) |
| `boom_real_grace` | 10 | Itsetuhotila – Oikeat pelit: aika sulkeutua itse (sekuntia) (3.0.2) |
| `boom_kinds` | game, free, app, tool, extra, family | Itsetuhotila – Mitä käynnistetään (2.6.6) |
| `boom_excluded` | pois | Itsetuhotila – Käynnistä myös poissuljetut pelit (2.6.6) |
| `boom_wave` | 10 | Itsetuhotila – Pelejä aaltoa kohti (2.6.6) |
| `boom_wave_pause` | 1.0 | Itsetuhotila – Tauko kahden aallon välissä (sekuntia) (2.6.6) |
| `boom_minutes` | 0 | Itsetuhotila – Lopeta ajan kuluttua (minuuttia, 0 = kunnes pysäytän sen) (2.6.6) |
| `boom_min_free_mb` | 0 | Itsetuhotila – Hätäjarru: lopeta, kun jäljellä on alle (Mt vapaata muistia, 0 = pois) (2.6.6) |
| `boom_low_priority` | päällä | Itsetuhotila – Anna suoritinaika ensin Windowsille ja lokille (2.6.6) |
| `boom_resume` | päällä | Itsetuhotila – Jatka sen jälkeen sitä, mikä oli käynnissä aiemmin (2.6.6) |
| `boom_backup` | päällä | Itsetuhotila – Varmuuskopioi asetukset ja tietokannat ennen käynnistystä (2.6.6) |
| `boom_beat_seconds` | 1.0 | Itsetuhotila – Kaatumisloki: merkitse tilanne (sekunnin välein) (2.6.6) |
| `boom_keep_logs` | 10 | Itsetuhotila – Säilytettävät kaatumislokit (2.6.6) |
| `mw_on` | päällä | Hintahälytys – Tarkista seurantalistan hinnat (suositus) (2.6.1) |
| `mw_minutes` | 30 | Hintahälytys – Tarkistusväli … minuuttia (2.6.1) |
| `mw_desktop` | päällä | Hintahälytys – Ilmoitus tällä tietokoneella (2.6.1) |
| `mw_phone` | päällä | Hintahälytys – Ilmoitus puhelimessa (2.6.1) |
| `mw_quiet` | pois | Hintahälytys – Hiljainen aika: ei hälytystä tänä aikana (2.6.1) |
| `mw_quiet_from` | 22 | Hintahälytys – Hiljaista alkaen (tunti) (2.6.1) |
| `mw_quiet_to` | 8 | Hintahälytys – Hiljaista asti (tunti) (2.6.1) |
| `mw_quiet_do` | myöhemmin | Hintahälytys – Hiljaisen ajan hälytykset (2.6.1) |
| `mw_new_drop` | 10 | Hintahälytys – Kerro, kun se laskee … % (0 = ei) (2.6.1) |
| `mw_new_rise` | 0 | Hintahälytys – Kerro, kun se nousee … % (0 = ei) (2.6.1) |
| `mw_new_days` | 7 | Hintahälytys – Muutos lasketaan ajalta (2.6.1) |
| `mw_new_once` | pois | Hintahälytys – Hälytä vain kerran ja poista sitten käytöstä (2.6.1) |
| `mw_source` | alin hinta | Hintahälytys – Mikä hinta ratkaisee (2.6.1) |
| `mw_confirm` | 1 | Hintahälytys – Hälytä vasta näin monen peräkkäisen tarkistuksen jälkeen (2.6.1) |
| `mw_rearm` | 3 | Hintahälytys – Valmis hälyttämään taas, kun hinta on palannut … % (2.6.1) |
| `mw_more` | 10 | Hintahälytys – Hälytä uudelleen, jos hinta muuttuu vielä … % (0 = ei) (2.6.1) |
| `mw_repeat_hours` | 0 | Hintahälytys – Muistuta … tunnin välein niin kauan kuin se kestää (0 = ei) (2.6.1) |
| `mw_min_sold` | 0 | Hintahälytys – Hälytä vain, jos 24 tunnissa on myyty vähintään (2.6.1) |
| `mw_pause` | 8 | Hintahälytys – Tauko kahden kysymyksen välillä (sekuntia) (2.6.1) |
| `mw_adapt` | päällä | Hintahälytys – Hidasta itse viestin ”liikaa pyyntöjä” jälkeen (2.6.1) |
| `mw_rest_minutes` | 5 | Hintahälytys – Tauko viestin ”liikaa pyyntöjä” jälkeen (minuuttia, kaksinkertaistuu joka kerta) (2.6.1) |
| `mw_log_most` | 200 | Hintahälytys – Montako aiempaa hälytystä säilytetään (2.6.1) |
| `cleanup_steam_leftovers` | päällä | Steamin jäänteet |

## Puhelinkaukosäädin
| Avain | Oletus | Merkitys |
|---|---|---|
| `remote_enabled` | pois | päällä/Pois |
| `remote_port` | 8765 | portti |
| `remote_address` (2.2.3) | – | QR-koodin osoite; tyhjä = ensimmäinen (kotiverkko) |
| `remote_tls` | päällä | salaus |
| `remote_cert_renew` / `remote_cert_every` / `remote_cert_unit` | `start` / 30 / `days` | varmenteen uusiminen |
| `remote_relay` (2.1.6) | pois | Kotona ja liikkeellä |
| `remote_relay_url` | – | Postilaatikon osoite |
| `remote_relay_access` / `remote_relay_key` | – | Postilaatikon kaksi avainta, tallennettuina salattuina |
| `remote_relay_actions` | päällä | Ohjaa myös liikkeellä (pois: vain katselu) |
| `remote_relay_login` | päällä | Steam-kirjautuminen myös liikkeellä |
| `remote_relay_log` | päällä | Näytä loki myös liikkeellä |
| `remote_phones` (2.5.7) | – | Pariksi liitetyt puhelimet avaimineen ja oikeuksineen, tallennettuina salattuina |
| `remote_new_role` | `control` | Uusien pariksi liitettyjen puhelinten oikeudet (`read`, `control`) |
| `remote_relay_admin` | päällä | Ylläpitäjäpuhelimet saavat hallita puhelimia myös liikkeellä |
| `remote_control_login` | päällä | Myös ”Ohjaus”-puhelimet saavat kirjautua Steamiin |
| `remote_control_settings` (2.9.8) | päällä | Puhelimet, joilla on ”Ohjaus”, saavat muuttaa ohjelman asetuksia. Sivut, jotka koskevat pääsyä, kirjautumisia ja muita palveluja, vaativat aina ylläpitäjän puhelimen. |
| `remote_sync_phones` (3.1.5) | päällä | Pariksi liitetyt puhelimet, jotka saavat muuttaa asetuksia, jakavat tämän tietokoneen asetukset |
| `remote_friends` (3.2.1) | `all` | Puhelimet saavat nähdä kaverivertailun: `all` = Kaikki pariksi liitetyt puhelimet / `control` = Vain puhelimet, joilla on ”Ohjaus” tai ”Ylläpitäjä” / `admin` = Vain ylläpitäjäpuhelimet / `off` = Ei puhelimia, vain tämä tietokone. Kavereidesi nimet ja tunnit kulkevat silloin tältä tietokoneelta puhelimeen, aina salattua yhteyttä pitkin. Puhelin ei tallenna niistä mitään. |
| `remote_friend_achievements` (3.2.6) | `same` | Puhelimet saavat nähdä saavutusvertailun: `same` = Sama kuin tuntien kohdalla / `all` = Kaikki pariksi liitetyt puhelimet / `control` = Vain puhelimet, joilla on ”Ohjaus” tai ”Ylläpitäjä” / `admin` = Vain ylläpitäjäpuhelimet / `off` = Ei puhelimia, vain tämä tietokone. Kavereidesi nimet ja saavutukset kulkevat silloin tältä tietokoneelta puhelimeen, aina salattua yhteyttä pitkin. Steam näyttää molemmat joka tapauksessa kaikille, eikä puhelin tallenna niistä mitään. |
| `remote_night` (3.6.7) | `same` | Puhelimet saavat nähdä peli-illan: `same` = Sama kuin tuntien kohdalla / `all` = Kaikki pariksi liitetyt puhelimet / `control` = Vain puhelimet, joilla on ”Ohjaus” tai ”Ylläpitäjä” / `admin` = Vain ylläpitäjäpuhelimet / `off` = Ei puhelimia, vain tämä tietokone. Kaveriesi nimet ja tieto siitä, mitä pelejä heillä on, kulkevat silloin tältä tietokoneelta puhelimeen, aina salattua yhteyttä pitkin. Steam näyttää molemmat joka tapauksessa kaikille, eikä puhelin tallenna niistä mitään. |
| `remote_paid` (3.3.0) | `admin` | Mitkä puhelimet saavat nähdä maksetut hinnat: `all` = Kaikki pariksi liitetyt puhelimet / `control` = Vain puhelimet, joilla on ”Ohjaus” tai ”Ylläpitäjä” / `admin` = Vain ylläpitäjäpuhelimet / `off` = Ei puhelimia, vain tämä tietokone. Silloin tieto ostoistasi ja niiden hinnoista kulkee tältä tietokoneelta noihin puhelimiin, vain salattua yhteyttä pitkin. Maksutietoja ei lueta eikä lähetetä. |
| `remote_wishes` (3.3.3) | `all` | Mitkä puhelimet saavat nähdä toivelistan: `all` = Kaikki pariksi liitetyt puhelimet / `control` = Vain puhelimet, joilla on ”Ohjaus” tai ”Ylläpitäjä” / `admin` = Vain ylläpitäjäpuhelimet / `off` = Ei puhelimia, vain tämä tietokone. Luettelo, sen hinnat ja toiveesi kulkevat silloin tältä tietokoneelta näihin puhelimiin, vain salatun yhteyden kautta. Toiveen muuttaminen vaatii puhelimen, joka saa ohjata. |
| `remote_saves` (3.3.4) | `all` | Mitkä puhelimet saavat nähdä pelitallennusten varmuuskopiot: `all` = Kaikki pariksi liitetyt puhelimet / `control` = Vain puhelimet, joilla on ”Ohjaus” tai ”Ylläpitäjä” / `admin` = Vain ylläpitäjäpuhelimet / `off` = Ei puhelimia, vain tämä tietokone. Näihin puhelimiin menevät vain pelien nimet sekä varmuuskopioiden päivämäärä ja koko, ei koskaan tiedostoa. Puhelin, joka saa ohjata, voi myös käynnistää varmuuskopioinnin. |
| `remote_level` (3.3.5) | `all` | Mitkä puhelimet saavat nähdä Steam-tason: `all` = Kaikki pariksi liitetyt puhelimet / `control` = Vain puhelimet, joilla on ”Ohjaus” tai ”Ylläpitäjä” / `admin` = Vain ylläpitäjäpuhelimet / `off` = Ei puhelimia, vain tämä tietokone. Näihin puhelimiin menevät tasosi, XP:si ja halvimman tien merkit. Puhelin, joka saa ohjata, voi myös kysyttää tietokoneella Steamiltä uudelleen. |
| `remote_steam_check` (3.3.7) | `all` | Puhelimet saavat nähdä Steam-tarkistuksen: `all` = Kaikki pariksi liitetyt puhelimet / `control` = Vain puhelimet, joilla on ”Ohjaus” tai ”Ylläpitäjä” / `admin` = Vain ylläpitäjäpuhelimet / `off` = Ei puhelimia, vain tämä tietokone. Sivu näyttää vain, mitkä vastaukset ovat odotetunlaisia, ei koskaan, mitä niissä lukee. |
| `remote_shots` (3.3.8) | `all` | Mitkä puhelimet saavat nähdä, montako kuvakaappausta on: `all` = Kaikki pariksi liitetyt puhelimet / `control` = Vain puhelimet, joilla on ”Ohjaus” tai ”Ylläpitäjä” / `admin` = Vain ylläpitäjäpuhelimet / `off` = Ei puhelimia, vain tämä tietokone. Näihin puhelimiin menevät vain pelien nimet, määrät, päivämäärät ja koot. Puhelin, joka saa ohjata, voi myös kopioituttaa uudet kuvat. |
| `remote_shot_pics` (3.3.8) | `off` | Mitkä puhelimet saavat nähdä pienet kuvat kuvakaappauksista: `all` = Kaikki pariksi liitetyt puhelimet / `control` = Vain puhelimet, joilla on ”Ohjaus” tai ”Ylläpitäjä” / `admin` = Vain ylläpitäjäpuhelimet / `off` = Ei puhelimia, vain tämä tietokone. Pois, kunnes otat sen käyttöön, koska kuvakaappauksissa voi näkyä keskusteluja tai nimiä. Vain Steamin pieni esikatselu lähetetään, noin 200 pikseliä leveä, salatun yhteyden kautta ja vain, kun avaat pelin sovelluksessa. Puhelin ei tallenna sitä. |
| `remote_room` (3.4.0) | `all` | Kuka näkee asemat ja asennetut pelit: `all` = Kaikki pariksi liitetyt puhelimet / `control` = Vain puhelimet, joilla on ”Ohjaus” tai ”Ylläpitäjä” / `admin` = Vain ylläpitäjäpuhelimet / `off` = Ei puhelimia, vain tämä tietokone. Puhelin saa kunkin aseman lyhyen nimen ja vapaan tilan sekä kunkin pelin nimen, koon, omat tunnit, viimeisen pelaamisen ja pelitallennuksen varmuuskopion iän. Ei kansioita. Puhelimesta ei voi poistaa mitään. |
| `remote_diary` (3.4.1) | `all` | Kuka näkee pelipäiväkirjan: `all` = Kaikki pariksi liitetyt puhelimet / `control` = Vain puhelimet, joilla on ”Ohjaus” tai ”Ylläpitäjä” / `admin` = Vain ylläpitäjäpuhelimet / `off` = Ei puhelimia, vain tämä tietokone. Puhelin saa tiedon, milloin pelasit mitäkin peliä ja kuinka kauan, sekä kirjastosi todelliset tunnit. Puhelimesta ei voi muuttaa eikä poistaa mitään. |
| `remote_trophies` (3.4.3) | `all` | Palkintokaappi puhelimissa: `all` = Kaikki pariksi liitetyt puhelimet / `control` = Vain puhelimet, joilla on ”Ohjaus” tai ”Ylläpitäjä” / `admin` = Vain ylläpitäjäpuhelimet / `off` = Ei puhelimia, vain tämä tietokone. Puhelin saa harvinaisimpien saavutustesi nimet peleineen, pisteet ja summat. Piilotetut pelit jäävät pois. |
| `remote_pile` (3.4.4) | `all` | Kuka näkee häpeäpinon: `all` = Kaikki pariksi liitetyt puhelimet / `control` = Vain puhelimet, joilla on ”Ohjaus” tai ”Ylläpitäjä” / `admin` = Vain ylläpitäjäpuhelimet / `off` = Ei puhelimia, vain tämä tietokone. Puhelin saa peliesi nimet tiloineen, omat tuntisi, läpipeluuajan ja tiedon, milloin viimeksi todella pelasit. Se voi myös asettaa pelin tilan. |
| `remote_gone` (3.4.7) | `all` | Myynnistä poistuneet pelit puhelimissa: `all` = Kaikki pariksi liitetyt puhelimet / `control` = Vain puhelimet, joilla on ”Ohjaus” tai ”Ylläpitäjä” / `admin` = Vain ylläpitäjäpuhelimet / `off` = Ei puhelimia, vain tämä tietokone. Puhelin saa näiden pelien nimet, tiedon, mistä lähtien ne ovat olleet poissa, ja tuntisi niissä, pyynnöstä myös toivelistasi pelit. Piilotetut pelit jäävät pois. |
| `remote_addons` (3.4.9) | `all` | Peliesi DLC:t puhelimissa: `all` = Kaikki pariksi liitetyt puhelimet / `control` = Vain puhelimet, joilla on ”Ohjaus” tai ”Ylläpitäjä” / `admin` = Vain ylläpitäjäpuhelimet / `off` = Ei puhelimia, vain tämä tietokone. Puhelin saa puuttuvien DLC:iden nimet ja hinnat sekä tiedon, montako DLC:tä sinulla on kustakin pelistä. Piilotetut pelit jäävät pois. |
| `remote_launch` (3.5.0) | `control` | Käynnistysasetukset puhelimissa: `all` = Kaikki pariksi liitetyt puhelimet / `control` = Vain puhelimet, joilla on ”Ohjaus” tai ”Ylläpitäjä” / `admin` = Vain ylläpitäjäpuhelimet / `off` = Ei puhelimia, vain tämä tietokone. Vain luettavaksi: käynnistysasetukset voivat käynnistää minkä tahansa ohjelman, joten niitä muutetaan vain tietokoneella. Niiden salasanat ja avaimet peitetään, piilotetut pelit jäävät pois. |
| `remote_players` (3.5.2) | `all` | Pelaajamäärät puhelimissa: `all` = Kaikki pariksi liitetyt puhelimet / `control` = Vain puhelimet, joilla on ”Ohjaus” tai ”Ylläpitäjä” / `admin` = Vain ylläpitäjäpuhelimet / `off` = Ei puhelimia, vain tämä tietokone. Puhelin saa peliesi nimet, niiden pelaajamäärät ja omat tuntisi. Piilotetut pelit jäävät pois. |
| `remote_cloud` (3.5.3) | `all` | Steam Cloud puhelimissa: `all` = Kaikki pariksi liitetyt puhelimet / `control` = Vain puhelimet, joilla on ”Ohjaus” tai ”Ylläpitäjä” / `admin` = Vain ylläpitäjäpuhelimet / `off` = Ei puhelimia, vain tämä tietokone. Puhelimet näkevät pelit sekä niiden tiedostojen määrän ja koon, eivät koskaan tiedostonimiä tai sisältöä. Kopiot menevät aina tietokoneelle. Piilotetut pelit jäävät pois. |
| `remote_jotter` (3.5.5) | `control` | Pelimuistiinpanot puhelimissa: `all` = Kaikki pariksi liitetyt puhelimet / `control` = Vain puhelimet, joilla on ”Ohjaus” tai ”Ylläpitäjä” / `admin` = Vain ylläpitäjäpuhelimet / `off` = Ei puhelimia, vain tämä tietokone. Puhelin saa kaiken kirjoittamasi, arvosanasi, tilat ja tuntisi, aina salattuina. Se ei säilytä niistä mitään. Puhelimet, jotka saavat ohjata, voivat myös kirjoittaa. Piilotetut pelit jäävät pois. |
| `remote_shops` (3.5.6) | `all` | Muiden kauppojen pelit puhelimissa: `all` = Kaikki pariksi liitetyt puhelimet / `control` = Vain puhelimet, joilla on ”Ohjaus” tai ”Ylläpitäjä” / `admin` = Vain ylläpitäjäpuhelimet / `off` = Ei puhelimia, vain tämä tietokone. Puhelin saa nimet, kaupat, tiedon siitä, onko peli asennettu, tuntisi ja vastaavuuden Steamin kanssa. Se ei koskaan saa kansiota. Piilotetut pelit jäävät pois. |
| `remote_companions` (3.5.8) | `control` | Pelien ohjelmat puhelimissa: `all` = Kaikki pariksi liitetyt puhelimet / `control` = Vain puhelimet, joilla on ”Ohjaus” tai ”Ylläpitäjä” / `admin` = Vain ylläpitäjäpuhelimet / `off` = Ei puhelimia, vain tämä tietokone. Puhelin näkee ohjelmien nimet, ovatko ne auki ja mitä viimeksi tapahtui, ei koskaan tiedostoa tai kansiota. Puhelimet, jotka saavat ohjata, voivat ottaa ohjelman käyttöön tai pois käytöstä. Ne eivät voi lisätä eivätkä käynnistää ohjelmaa. |
| `remote_mods` (3.5.9) | `all` | Workshop-modit puhelimissa: `all` = Kaikki pariksi liitetyt puhelimet / `control` = Vain puhelimet, joilla on ”Ohjaus” tai ”Ylläpitäjä” / `admin` = Vain ylläpitäjäpuhelimet / `off` = Ei puhelimia, vain tämä tietokone. Puhelimet näkevät modit tiloineen ja kokoineen, mutta eivät koskaan tämän tietokoneen kansioita. Kopiot päätyvät aina tietokoneelle. Piilotetut pelit pysyvät piilossa. |
| `remote_downloads` (3.4.6) | `all` | Kuka näkee Steamin lataukset: `all` = Kaikki pariksi liitetyt puhelimet / `control` = Vain puhelimet, joilla on ”Ohjaus” tai ”Ylläpitäjä” / `admin` = Vain ylläpitäjäpuhelimet / `off` = Ei puhelimia, vain tämä tietokone. Puhelin saa tiedon siitä, mitä Steam lataa ja on ladannut, nimet ja koot, nopeuden ja sen, antaako idlaus tilaa. Ei kansioita. Puhelin, joka saa ohjata, voi panna idlauksen antamaan tilaa tai jatkamaan. |
| `remote_read_log` | päällä | ”Vain katselu” -puhelimet saavat nähdä lokin |
| `remote_phone_note` | päällä | Ilmoitus tällä tietokoneella, kun puhelin liitetään pariksi |
| `remote_away_days` | 0 | Kirjaa ulos puhelimet, joita ei ole nähty näin moneen päivään (0 = ei koskaan) |
| `remote_patch_show` (2.9.4) | päällä | Näytä Android-puhelinten suojauspäivityksen päivämäärä |
| `remote_patch_days` | 90 | Merkitse suojauspäivitykset, jotka ovat vanhempia kuin näin monta päivää (0 = ei koskaan) |
| `remote_relay_pair` (2.7.2) | päällä | Liitä uudet puhelimet pariksi postilaatikon kautta |
| `remote_invite_minutes` | 10 | Pariksi liittäminen mistä tahansa: minuutteja QR-koodin vanhenemiseen |
| `remote_invite_phones` | 1 | Pariksi liittäminen mistä tahansa: montako puhelinta yksi QR-koodi päästää sisään |
| `chat_on` (2.5.8) | päällä | Viestin tämän tietokoneen ja puhelinten välillä |
| `chat_between` | päällä | Puhelimet saavat kirjoittaa toisilleen |
| `chat_read_only` | päällä | Vain katseluun oikeutetut puhelimet saavat kirjoittaa |
| `chat_road` | päällä | Myös liikkeellä, Cloudflare-postilaatikkosi kautta |
| `chat_receipts` | päällä | Kerro muille, mitä olen lukenut |
| `chat_sound` | päällä | Ääni uusille viesteille |
| `chat_secret` | pois | Peitä uudet viestit (huippusalaista) |
| `chat_enter` | päällä | Enter lähettää, Vaihto + Enter vaihtaa riviä |
| `chat_note` | `name` | Ilmoitus uusista viesteistä (`off`, `some`, `name`, `full`) |
| `chat_burn` | 0 | Uudet viestit tuhoutuvat lukemisen jälkeen (`0`, `10`, `60`, `3600`, `86400`) |
| `chat_keep_days` | 0 | Poista viestit tältä laitteelta, kun on kulunut (`0`, `1`, `7`, `30`, `90`, `365`) |
| `chat_days` | 14 | Toimittamattomat viestit odottavat (`1`, `7`, `14`, `30`) |
| `chat_key_days` | 7 | Uusi kirjeavain, kun on kulunut (`1`, `7`, `30`) |
| `chat_sync_what` (2.9.5) | `note, receipts, secret, burn, keep, keys, groups` | Samat asetukset kaikilla laitteilla: Jaettu viestimestä (`note` = Ilmoitus uusista viesteistä, `receipts` = Kerro muille, mitä olen lukenut, `secret` = Peitä uudet viestit (huippusalaista), `burn` = Uudet viestit tuhoutuvat lukemisen jälkeen, `keep` = Poista viestit tältä laitteelta, kun on kulunut, `keys` = Uusi kirjeavain, kun on kulunut, `groups` = Muuta ryhmiä miltä tahansa laitteelta) |
| `chat_sync_more` (2.9.7) | `news_others, news_tests, net_ask, update_told, update_back` | Samat asetukset kaikilla laitteilla: Jaettu muista asetuksista (`news_others` = `update_log_others`, `news_tests` = `update_log_tests`, `net_ask` = `net_public_ip`, `update_told` = `update_tell_after`, `update_back` = `update_back_updates`) |
| `ping_keep` (2.3.3) | päällä | Pidä historiaa pingeistä |
| `ping_keep_days` | 365 | Säilytä pingit (päivää). 0 = pysyvästi. Enintään 4 000 uusinta mittausta säilytetään. |
| `nb_way` (2.9.6) | `calm` | Milloin viestin pitäisi tulla? `calm` = Yhdistettynä heti, kun uutta ei enää tule (suositus), `every` = Yhdistettynä tasaisin välein, `daily` = Yhdistettynä kerran päivässä, `each` = Heti, jokainen erikseen (paljon viestejä) |
| `nb_kinds` | `free, game` | Mitä yhdistetään: `free` = Uusia ilmaispaketteja lisätty, `game` = Peli saavutti tavoitteensa, `other` = Kaikki muu (Steam-tapahtumat, hinnat, internetkatkos …) |
| `nb_quiet_minutes` / `nb_max_minutes` | 5 / 60 | Ei mitään uutta (minuuttiin) / Mutta odota enintään (minuuttia) |
| `nb_every_minutes` / `nb_hour` | 60 / 18 | Väli (minuuttia) / Kellonaika (tunti 0–23) |
| `nb_names` | 5 | Mainitse nimeltä näin monta pakettia tai peliä (0 = vain määrä) |
| `nb_ver_way` (4.0.2) | `pace` | Tämän ohjelman uudet versiot: `pace` = Ensimmäinen heti, seuraavat yhdessä (suositus), `daily` = Yhdistettynä kerran päivässä, `each` = Heti, jokainen erikseen (paljon viestejä) |
| `nb_ver_hours` / `nb_ver_hour` | 6 / 18 | Seuraava viesti aikaisintaan (tunnin) päästä / Kellonaika (tunti 0–23) |
| `push_enabled` (1.8.8) | pois | Lähetä viestit puhelimeen |
| `push_tell` | `game, finished, stopped, standby, free, notice, offline` | Mistä ilmoitetaan: `game` = Peli saavutti tavoitteensa, `finished` = Kaikki valmista, `stopped` = Pysäytetty, vaikka työtä on jäljellä, `standby` = Odottaa uusia pelejä, `free` = Uusia ilmaispaketteja lisätty, `notice` = Steam-tapahtumat (alet, tarrat, päivämäärät), `offline` = Hälytys: tietokoneeseen ei enää saada yhteyttä, `started` = Jotain käynnistettiin |
| `push_topic` | – | Yksityinen kanava (pidä salassa kuin salasana) |
| `push_server` / `push_token` | `https://ntfy.sh` / – | ntfy-palvelin / Käyttötunnus (valinnainen) |
| `push_offline_minutes` / `push_offline_running` | 30 / päällä | Yhteyshälytys (minuutin kuluttua) / Yhteyshälytys vain, kun jotain on käynnissä |
| `push_names` / `push_pc_name` | päälle / pois | Mainitse pelien nimet / Mainitse tämän tietokoneen nimi |
| `push_collect_minutes` | 5 | Kerää valmiita pelejä (minuuttia, 0 = kerro heti) |
| `push_priority` | 3 | Tärkeys (1 = äänetön, 5 = kiireellinen) |
| `push_quiet` / `push_quiet_from` / `push_quiet_to` | pois / 22 / 8 | Hiljainen aika: viestit saapuvat äänettömästi / Hiljaista alkaen (tunti) / Hiljaista asti (tunti) |
| `push_alarm_loud` | pois | Yhteyshälytys saa soida silloinkin |
| `push_day_max` | 100 | Viestejä päivässä enintään |
| `push_click` | päällä | Viestin napauttaminen avaa puhelinsovelluksemme |
| `out_discord_on` / `out_telegram_on` / `out_home_on` / `out_web_on` | pois | Uutiset Discordiin, Telegramiin ja muualle – Lähetä uutiset tänne (2.6.0) |
| `out_discord_tell` / `out_telegram_tell` / `out_home_tell` / `out_web_tell` | `game, finished, stopped, standby, free, event, check, limit, net, morning, price, giveaway, release, news, power, paid, cards, wish, saves, level, steam, shots, room, diary, trophy, pile, download, gone, addon, players, cloud, mods, shops` | Mistä ilmoitetaan: `game` = Peli saavutti tavoitteensa, `finished` = Kaikki valmista, `stopped` = Pysäytetty, vaikka työtä on jäljellä, `standby` = Odottaa uusia pelejä, `free` = Uusia ilmaispaketteja lisätty, `event` = Steam-tapahtumat (alet, tarrat, päivämäärät), `check` = Ansalanka: peliajan valvonta, `limit` = Kaikki Steam-paikat ovat varattuja, `net` = Internetkatkos, `morning` = Huomenta-raportti, `price` = Hintahälytys, `giveaway` = Muiden kauppojen ilmaiset pelit, `release` = Julkaisukalenteri, `news` = Peliesi uutiset, `power` = Tietokoneen uni, `started` = Jotain käynnistettiin, `paid` = Maksetut hinnat (3.3.0), `cards` = Korttivahti (3.3.1), `wish` = Toivelista ja tarjoushälytys (3.3.3), `saves` = Varmuuskopioi pelitallennukset automaattisesti (3.3.4), `level` = Steam-taso (3.3.5), `steam` = Steam-tarkistus (3.3.7), `shots` = Kopioi kuvakaappaukset automaattisesti (3.3.8), `room` = Vapauta tilaa täysiltä asemilta (3.4.0), `diary` = Pelipäiväkirja (3.4.1), `trophy` = Palkintokaappi (3.4.3), `pile` = Häpeäpino (3.4.4), `download` = Steamin lataukset (3.4.6), `gone` = Ei enää myynnissä (3.4.7), `addon` = Peliesi DLC:t (3.4.9), `players` = Pelaajamäärät (3.5.2), `cloud` = Pelitallennukset Steam Cloudissa (3.5.3), `mods` = Workshop-modit (3.5.9), `shops` = Pelit muista kaupoista (3.5.6) |
| `out_discord_names` / `out_telegram_names` / `out_home_names` / `out_web_names` | päällä | Mainitse pelien nimet |
| `out_discord_silent` / `out_telegram_silent` / `out_home_silent` / `out_web_silent` | pois | Saapuu aina äänettömästi |
| `out_discord_url` / `out_discord_card` | – / päällä | Discord: Webhookin URL-osoite (pidä salassa) / Värillisenä korttina pelkän tekstin sijaan |
| `out_telegram_token` / `out_telegram_chat` / `out_telegram_topic` | – / – / 0 | Telegram: Bottisi tunnus / Keskustelun numero tai @kanava / Ryhmän aihe (numero, 0 = ei mitään) |
| `out_home_way` | `panel` | Home Assistant: Saapuu muodossa: `panel` = Ilmoitus Home Assistantissa, `notify` = Viesti laitteelle (notify), `event` = Tapahtuma automaatioille, `webhook` = Webhook (ilman käyttötunnusta) |
| `out_home_url` / `out_home_token` / `out_home_service` / `out_home_hook` | – | Home Assistantin osoite / Pitkäikäinen käyttötunnus / Palvelu, esimerkiksi mobile_app_my_phone / Webhookin tunnus (pidä salassa) |
| `out_web_url` / `out_web_token` | – | Oma osoitteesi (webhook): Osoite (https://…) / Käyttötunnus (valinnainen, lähetetään Bearer-tunnuksena) |
| `out_web_form` | `json` | Muoto: `json` = JSON kaikkine tietoineen, `slack` = Slack (myös Mattermost, Rocket.Chat), `text` = Pelkkä teksti |
| `out_home_alive` / `out_web_alive` | 0 | Elonmerkki (minuutin välein, 0 = ei) |
| `out_quiet` / `out_quiet_from` / `out_quiet_to` | pois / 22 / 8 | Hiljainen aika: viestit saapuvat äänettömästi / Hiljaista alkaen (tunti) / Hiljaista asti (tunti) |
| `out_collect_minutes` / `out_pc_name` / `out_day_max` | 5 / pois / 200 | Kerää valmiita pelejä (minuuttia, 0 = kerro heti) / Mainitse tämän tietokoneen nimi / Viestejä päivässä enintään |
| `phone_login` (2.0.3) | päällä | Steam-kirjautuminen puhelimella: Salli kirjautuminen puhelimella |
| `phone_login_keep` | päällä | Säilytä tämä kirjautuminen salattuna ja uusi se itsestään |
| `phone_login_notify` | päällä | Kerro puhelimelle, kun kirjautumista tarvitaan |
| `phone_login_screen` | päällä | Näytä QR-koodi tietokoneen näytöllä |
| `phone_login_warn` | päällä | Varoita ajoissa, kun kirjautuminen ei voi enää uusiutua |
| `phone_login_minutes` | 5 | Odota hyväksyntää (minuuttia) (1–30) |
| `phone_login_name` | – | Nimi, jonka Steam näyttää tästä tietokoneesta (tyhjä = automaattinen) |
| `morning_enabled` (1.9.6) | päällä | Huomenta-raportti: Lähetä raportti |
| `morning_hour` / `morning_minute` | 8 / 0 | Tunti (0–23) / Minuutti (0–59) |
| `morning_days` | [0,1,2,3,4,5,6] | Näinä päivinä |
| `morning_late_hours` | 6 | Tietokone oli pois päältä: lähetä silti enintään näin monta tuntia myöhemmin (0 = vain ajallaan) |
| `morning_parts` | `hours, games, free, ach, errors, now, total, joke` | Mitä siinä on: `hours` = Pelattuja tunteja, `games` = Pelit, joissa on eniten tunteja, `free` = Uudet ilmaiset pelit, `ach` = Uudet saavutukset, `errors` = Virheet, `now` = Mitä on juuri nyt käynnissä, `total` = Kokonaispeliaika, `joke` = Loppukevennys |
| `morning_top` | 3 | Nimiä riviä kohti enintään |
| `morning_skip_empty` | pois | Älä lähetä mitään, kun mitään ei ole tapahtunut |
| `morning_phone` / `morning_desktop` | päälle / pois | Ilmoitus puhelimessa / Ilmoitus tällä tietokoneella |
| `morning_push_names` | pois | Lähetä myös pelien nimet vieraan push-palvelimen (ntfy) kautta |

## Tekoälyavustajat (MCP)
| Avain | Oletus | Merkitys |
|---|---|---|
| `ai_enabled` | pois | tekoälyavustajat päällä/pois |
| `ai_control` | pois | salli ohjaus (pois = vain luku) |
| `ai_port` | 8766 | portti (vain 127.0.0.1) |
| `ai_key` | – | päätepisteen avain |
| `ai_blocked_tools` | `[]` | Mitä tekoäly saa käyttää: Poista rasti jostakin, niin yksikään tekoälysovellus ei enää näe sitä. Kaikki rastitettuina = suositus. |
| `ai_max_page` | 200 | Merkintöjä vastausta kohti enintään (10–1000) |
| `ai_lock_tries` | 10 | Väärien avainten määrä ennen lukitusta (3–100) |
| `ai_lock_seconds` | 60 | Lukitusaika sekunteina (10–3600) |
| `ai_plugin_link` | pois | Anna Claude-laajennuksen tai -liitännäisen löytää osoite ja avain itse (tiedosto vain sinun käyttäjätilillesi) |

## Selainlaajennus (2.7.8)

Näyttää selaimessa Steamin sivuilla, kuinka pitkällä peli on täällä: tunnit, tavoite, saavutukset, käynnissä vai ei. Yksi napsautus käynnistää tai pysäyttää sen.

| Avain | Oletus | Merkitys |
|---|---|---|
| `browser_enabled` | pois | Päästä selainlaajennus sisään |
| `browser_control` | päällä | Laajennus saa käynnistää ja pysäyttää pelejä. Pois: se vain katselee. Se ei voi koskaan avata saavutuksia, ja poissulkemasi pelit pysyvät poissa. |
| `browser_port` | 8767 | portti (vain 127.0.0.1) |
| `browser_key` | – | päätepisteen avain |
| `browser_lock_tries` | 10 | Väärien avainten määrä ennen lukitusta (3–100) |
| `browser_lock_seconds` | 60 | Lukitusaika sekunteina (10–3600) |

## Komentorivi ja palvelintila (1.5.5)
| Avain | Oletus | Merkitys |
|---|---|---|
| `cli_enabled` | päällä | Tämä ikkuna vastaa komentoriville (suositus) |
| `cli_achievements` | päällä | Komennot saavat aloittaa saavutusten avaamisen (joka kerta vain valitsimella --yes) |
| `server_start` | `playtime` | Palvelintila käynnistää: `playtime` / `achievements` / `both` / `resume` / `none` |
| `server_wait_minutes` | 10 | Minuutteja Steamin ja sen kirjautumisen odottamiseen alussa (0 = ikuisesti) |
| `server_check_seconds` | 60 | Sekunteja kahden katsomisen välillä, onko Steam vielä paikalla (0 = ei koskaan) |
| `server_status_minutes` | 30 | Minuutteja kahden tilarivin välillä lokissa (0 = ei koskaan) |
| `server_exit_when_done` | pois | Lopeta palvelintila, kun tehtävää ei enää ole |
| `server_remote` | päällä | Palvelintila palvelee myös puhelinkaukosäädintä (kun se on otettu käyttöön) |
| `server_ai` | päällä | Palvelintila palvelee myös tekoälyavustajia (kun ne on otettu käyttöön) |

## Välimuistit
**Kaikki kohdassa Asetukset → ”Välimuisti ja Steam-luettelo”:** Tavaraluettelon, historian, kauppapaikan hintojen, pelipakettien, ProtonDB:n, läpipeluuajan, saavutusten yleisyyden, perheen, rankinglistojen, pingien ja kuvien valinnat olivat hajallaan muilla sivuilla ja muissa ikkunoissa. Ne ovat muuttaneet tänne aiheittain lajiteltuina; kaikki arvosi pysyvät ennallaan. (2.4.3)

| Avain | Oletus | Merkitys |
|---|---|---|
| `cache_storage` | `file` | `file` = `steam_cache.db`, `memory` = vain muistissa, rakennetaan uudelleen joka käynnistyksen jälkeen (1.3.1) |
| `catalog_memory` | `auto` | kuinka suuri osa Steam-luettelosta on RAM-muistissa: `full` = kaikki, `part` = vain aktiivinen osa, `auto` = riippuu asennetusta RAM-muistista (2.0.2) |
| `catalog_memory_auto_gb` | `24` | `auto`: kaikki RAM-muistiin näin monesta Gt:sta alkaen (2–1024) |
| `catalog_memory_entries` | `5000` | `part`: sovelluksia, joiden täydet tiedot pysyvät RAM-muistissa (500–400000) |
| `cache_refresh` | `{}` | päivityssääntö välimuistia kohti: `auto`, `never` tai joka N. `minutes`/`hours`/`days`, kun se on täydellinen; vähintään 60 min (luettelo, profiilitarkistus, Ilmaispaketit) tai 15 min (1.3.1) |
| `catalog_prices` | `false` | säilytä luettelon jokaisen maksullisen sovelluksen nykyinen ja kaikkien aikojen alin hinta, enintään kerran päivässä (1.3.1) |
| `profile_scan_scope` | `catalog` | mitkä pelit Steam-profiilin tarkistus kattaa: `library` = vain kirjastosi, `catalog` = kirjastosi, sitten muu Steam-luettelo (suositus); sen vastaukset pysyvät tuoreina vähintään 7 päivää, sanoipa `cache_refresh` mitä tahansa (1.4.6) |
| `profile_page_delay` | `2.0` | sekunteja Steam-profiilin tarkistuksen kahden kauppasivun välissä, 1–60 (1.4.6) |

## Idlausaikataulut
| Avain | Oletus | Merkitys |
|---|---|---|
| `schedule_enabled` | `false` | aikataulut päällä/pois (1.3.8) |
| `schedule_rules` | `[]` | enintään 50 sääntöä: `name`, `enabled`, `action` (`allow`/`block`), `days` (0 = maanantai), `start`/`end` (`HH:MM`, loppu ennen alkua = yli keskiyön, samat = koko päivä), `modes` (`playtime`, `achievements`, `cards`, `free`), `date_from`/`date_until` (`YYYY-MM-DD[ HH:MM]`), `max_parallel` (0 = ennallaan) |
| `schedule_modes` | `{}` | toimintoa kohti: `outside` (`pause`, `stop`, `ignore`) ja `auto_start` |
| `schedule_log` | `true` | kirjoita jokainen vaihto lokiin |
| `schedule_apply_parallel` | `true` | säännöt saavat pienentää yhtäaikaisten pelien määrää |

## Loki
| Avain | Oletus | Merkitys |
|---|---|---|
| `debug_log_level` | `important` | `off` / `important` / `all` |
| `log_rotate_mb` | 10 | jaa loki tämän kokoisena, 0 = ei koskaan |
| `log_keep_files` | 3 | säilytettävät vanhat osat, 0 = kaikki |

## Tilastojen ja saavutusten muokkain (1.3.7)
| Avain | Oletus | Merkitys |
|---|---|---|
| `stats_editor_enabled` | `true` | tarjoa tilastojen muokkainta (hiiren kakkospainike → *Muokkaa tilastoja*) |
| `stats_confirm` | `always` | kysy ennen tallennusta: `always` / `warnings` / `never` |
| `stats_respect_limits` | `true` | noudata pelin vähimmäis- ja enimmäisarvoja |
| `stats_respect_increment_only` | `true` | säilytä ”saa vain kasvaa” (`false` = vain varoita) |
| `stats_respect_max_change` | `true` | varoita suuremmista hypyistä kuin peli sallii tallennusta kohti |
| `stats_edit_protected` | `false` | muuta suojattuja tilastoja silti |
| `stats_show_protected` / `stats_show_avgrate` | `true` / `true` | näytä suojatut tilastot / keskiarvot |
| `stats_warn_percent` / `stats_warn_absolute` | 1000 / 1000000 | varoita näin monen prosentin muutoksesta alkaen / tästä määrästä alkaen, 0 = ei koskaan |
| `stats_backup` / `stats_backup_keep` | `true` / 20 | varmuuskopioi ennen tallennusta / säilytettävät varmuuskopiot peliä kohti, 0 = kaikki |
| `stats_reset_enabled` / `stats_reset_achievements_too` | `false` / `false` | näytä *Nollaa kaikki* / nollaa myös saavutukset |
| `stats_save_wait_seconds` | 5 | sekunteja, jotka odotetaan Steamin tallennusta |
| `stats_float_decimals` | 2 | näytettävät desimaalit |
| `achv_confirm` / `achv_fetch_percent` | `true` / `true` | kysy ennen avaamista/lukitsemista / lataa maailmanlaajuiset prosentit |
| `achv_default_filter` | `all` | suodatin avattaessa: `all` / `unlocked` / `locked` / `reachable` / `closed` |
| `achv_allow_protected` | `false` | muuta suojattuja saavutuksia silti |
| `achv_allow_closed` | `false` | Yritä myös puuttuvien DLC:iden ja arkistoituja saavutuksia (2.5.9) |
