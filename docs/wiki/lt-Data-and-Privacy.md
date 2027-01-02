# Duomenys ir privatumas

## Kur yra mano duomenys?

Numatyta – aplanke **`Documents/Steam Idle Automation`**, bendrame visoms versijoms. *Nustatymai → Duomenų aplankas* leidžia perjungti: šalia programos (nešiojama), sistemos programų duomenų aplankas arba bet kuris jūsų pasirinktas. Esami failai nukopijuojami, niekas neištrinama.

## Failai

| Failas | Turinys |
|---|---|
| `config.json` | visi nustatymai |
| `done.json` / `achievements_done.json` | baigti žaidimai (kad galėtumėte sustabdyti ir tęsti) |
| `claimed_free.json` | paimti ir praleisti nemokami paketai, aktyvinimų skaitiklis |
| `free_cache.json`, `appdetails_cache.json`, `license_kinds_cache.json`, `store_tags_cache.json`, `prices_cache.json` | Steam parduotuvės duomenų podėliai; `free_cache.json` ir `appdetails_cache.json` įrašomi skaitomai, po vieną įrašą eilutėje (0.9.5) |
| `steam_catalog.json` (1.1.9) | visi podėliai atskirame aplanke (numatyta `<data folder>\cache`, keičiama nustatymuose); nauja nuo 1.1.9: `steam_catalog.json` = kiekviena Steam programa su pasiekimų skaičiumi |
| `steam_cache.db` (1.3.1) | visi podėliai viename SQLite faile podėlio aplanke (katalogas, profilio patikra, nemokamų paketų paieška, parduotuvės duomenys, kainos, žymos, licencijų rūšys); aukščiau minėti JSON podėliai vieną kartą perkeliami ir ištrinami. *Nustatymai → Podėlio tvarkymas*: atnaujinti, ištrinti, eksportuoti kaip JSON, tik atmintyje |
| `store_pictures.db` (2.1.4) | Žaidimų paveikslai (Steam, SteamGridDB) |
| `library_cache`, `family`, `wishlist_cache`, `inventory_cache`, `market_prices`, `trade_stock`, `mod_releases` / `steam_cache.db` (2.1.4) | Žaidimų sąrašas, Steam šeima, norų sąrašas, inventorius, turgaus kainos, mainų boto atsargos, naujausios modifikacijų versijos |
| `ping_history` / `steam_cache.db` (2.3.3) | Ping istorija. Per kiek laiko telefonas ir kompiuteris atsakydavo vienas kitam. Ją rodo telefono programėlė. Ji yra tik čia, todėl „Atnaujinti“ nieko nekeičia, o ištrynimas galutinis. |
| `net_history` / `steam_cache.db` (2.8.5) | Interneto trikdžiai: pradžia, pabaiga, trukmė ir ką parodė palyginimas su Steam. Tai yra tik čia, todėl ištrynimas galutinis. |
| `store_pictures.db` (1.7.4) | Visos Steam parduotuvės paveikslai, tik jei juos įjungėte |
| `family.json` (1.6.9) | Steam šeima: nariai, bendrinami žaidimai, kada paskutinį kartą žaista |
| `changelog_cache` / `steam_cache.db` (2.1.3) | Pakeitimų sąrašas, įkeltas iš GitHub |
| `steam_packages` / `steam_cache.db` (2.1.9) | Paketų katalogas: kiekvienas Steam paketas: pavadinimas, kaina, turinys, taip pat ir nesantys parduotuvėje. Atnaujinant klausiama kainų ir pokyčių, niekas neištrinama. |
| `price_history` / `steam_cache.db` (2.3.8) | Kainų istorijos: kiek daiktai kainavo anksčiau ir kiek buvo vertas jūsų inventorius. Atnaujinant jos pažymimos senomis, kitą kartą žiūrint vėl klausiama Steam; niekas neprarandama. |
| `inventory_log` / `steam_cache.db` (2.4.0) | Inventoriaus istorija: kiek kiekvieno daikto ir kada turėjote, su kainomis. Ji yra tik čia, todėl „Atnaujinti“ nieko nekeičia, o ištrynimas galutinis. |
| `market_catalog` / `steam_cache.db` (2.3.8) | Steam turgus: kiekvienas Steam turgaus daiktas su kaina ir pasiūlymais. Atnaujinant turgus pereinamas iš naujo, niekas neištrinama. |
| `market_history.db` (2.4.4) | Turgaus kainų istorijos: kiek anksčiau kainavo kiekvienas Steam turgaus daiktas, atskirame faile (market_history.db). Atnaujinant toliau įkeliama tai, ko trūksta. |
| `card_swaps` / `steam_cache.db` (2.6.5) | Jūsų draugų sąrašas ir žmonių, su kuriais lyginote, kolekcinės kortelės. |
| `friend_hours` / `steam_cache.db` (3.1.2) | Jūsų draugų sąrašas ir draugų valandos jų žaidimuose, kaip Steam jas rodo visiems. Draugų vardai ir valandos tada keliauja iš šio kompiuterio į telefoną, visada šifruotu ryšiu. Telefonas nieko iš to neįrašo. (3.2.1) |
| `friend_achievements` / `steam_cache.db` (3.2.6) | Kiek pasiekimų jūsų draugai turi savo žaidimuose, kaip Steam tai rodo visiems. Draugų vardai ir jų pasiekimai tada keliauja iš šio kompiuterio į telefoną, visada šifruotu ryšiu. Steam abu dalykus ir taip rodo visiems, o telefonas nieko iš to neįrašo. |
| `ng_groups`, `ng_people` / `config.json` (3.6.7) | Jūsų išsaugotos žaidimų vakaro grupės: pavadinimas ir jose esančių draugų SteamID bei kas pažymėtas paskutinį kartą. Ką apie žaidimą sako parduotuvė, laikoma kelias valandas. Tai lieka šiame kompiuteryje. Draugų vardai ir jų turimi žaidimai tada keliauja iš šio kompiuterio į telefoną, visada šifruotu ryšiu. Steam abu dalykus ir taip rodo visiems, o telefonas nieko iš to neįrašo. |
| `purchases.json` (3.3.0) | Jūsų pirkiniai Steam: diena, pavadinimas, kaina ir operacijos numeris, taip pat kurį žaidimą pavadinimui priskyrėte. Jokių mokėjimo duomenų. Tai lieka šiame kompiuteryje. |
| `card_watch.json` (3.3.1) | Kiekvienai Steam paskyrai: kada paskutinį kartą žiūrėjo kortelių sargas, kuriuose žaidimuose buvo likę kortelių ir kuriuos sustabdėte ranka. Tai lieka šiame kompiuteryje. |
| `wish_prices.json` (3.3.3) | Kiekvienai Steam paskyrai: jūsų pageidaujamos kainos, mažiausios norų sąrašo žaidimų kainos ir apie kuriuos pasiūlymus jums pranešta. Tai lieka šiame kompiuteryje. |
| `steam_level.json` (3.3.5) | Kiekvienai Steam paskyrai: jūsų lygis, XP diena iš dienos ir turimų ženkliukų skaičius. Tai lieka šiame kompiuteryje. |
| `steam_check.json` (3.3.7) | Kuo baigėsi kiekvienas klausimas Steam, kiek truko atsakymas, kada paskutinį kartą viskas buvo gerai ir kuriai Steam paskyrai. Niekada – kas atsakymuose parašyta. Tai lieka šiame kompiuteryje. |
| `shot_guard.json` (3.3.8) | Kurios ekrano kopijos nukopijuotos, kokiais pavadinimais, ir kiekvieno žaidimo aplankas. Jokių paveikslų. Tai lieka šiame kompiuteryje. |
| `room_guard.json` (3.4.0) | Apie kuriuos diskus pranešta, kad jie beveik pilni, ir kada. Tai lieka šiame kompiuteryje. |
| `play_diary.json` (3.4.1) | Kuriuos žaidimus žaidėte patys, nuo kada iki kada. Tai lieka šiame kompiuteryje; susieti telefonai gali tai matyti, nebent išjungsite. |
| `trophies.json` (3.4.3) | Jūsų atrakinti pasiekimai su pavadinimais ir retumu, po vieną sąrašą Steam paskyrai. Tai lieka šiame kompiuteryje; susieti telefonai gali tai matyti, nebent išjungsite. |
| `shame_pile.json` (3.4.4) | Jūsų ranka nustatytos būsenos ir krūvos aukštis kiekvieną dieną, kiekvienai Steam paskyrai. Tai lieka šiame kompiuteryje; susieti telefonai gali tai matyti, nebent išjungsite. |
| `gone_games.json` (3.4.7) | Ką apie kiekvieną jūsų žaidimą paskutinį kartą sakė Steam parduotuvė, nuo kada žaidimo nebėra ir naujausi pokyčiai, kiekvienai Steam paskyrai. Tai lieka šiame kompiuteryje; susieti telefonai gali matyti sąrašą, nebent išjungsite. |
| `addons.json` (3.4.9) | Jūsų žaidimų DLC, paskutinės žinomos jų kainos, kuriuos turite ir kurie nauji, kiekvienai Steam paskyrai. Tai lieka šiame kompiuteryje; susieti telefonai gali matyti sąrašus, nebent išjungsite. |
| `launch_options.json` (3.5.0) | Steam paleidimo parametrai, kaip programa juos skaitė paskutinį kartą, kas laukia įrašymo, ir pastarųjų metų pakeitimai, kiekvienai Steam paskyrai. Šalia esančiame aplanke `launch_backups` laikomos Steam failo kopijos iš prieš kiekvieną įrašymą. Abiejuose gali būti slaptažodžių, jei jų įrašėte į paleidimo parametrus. Jie lieka šiame kompiuteryje. |
| `players_now.json` (3.5.2) | Kiek žmonių žaidė kiekvieną jūsų žaidimą: paskutinis skaičius, geriausias kiekvienos dienos skaičius, didžiausias matytas ir pranešimai apie juos. Steam klausiama tik žaidimo numerio, niekada su jūsų paskyra. |
| `cloud_saves.json` (3.5.3) | Kurie jūsų žaidimai turi failų Steam Cloud, kiek jų ir kokio dydžio, ir kurie kada nukopijuoti. Pačios kopijos yra jūsų pasirinktame aplanke. Programa klausia paties Steam puslapio su jūsų žiniatinklio prisijungimu, ir niekas kitas apie tai nesužino. |
| `jotter.json` (3.5.5) | Ką parašėte apie kiekvieną žaidimą, jūsų įvertinimas, ar pastaba prisegta ir kada ją paskutinį kartą keitėte. Iš ištrintų pastabų lieka tik laikas, kad senesnė kopija jų nesugrąžintų. Niekas iš to nekeliauja į Steam ar kur nors kitur. |
| `other_shops.json` (3.5.6) | Kitų parduotuvių žaidimai, kaip jie perskaityti paskutinį kartą: pavadinimas, parduotuvė, ar įdiegta, jūsų valandos ten ir apie kuriuos sutapimus jau pranešta. Jokių aplankų ir prisijungimų. Niekas iš to nekeliauja į Steam, parduotuves ar kur nors kitur. |
| `companions.json` (3.5.8) | Jūsų pridėtos programos: pavadinimas, failas, paleidimo parametrai, aplankas, žaidimai ir kas vyksta pabaigoje, taip pat paleidimų ir pabaigų istorija. Lieka šiame kompiuteryje; telefonai gauna tik pavadinimus ir būsenas. |
| `mod_watch.json` (3.5.9) | Jūsų Workshop modifikacijos: numeris, pavadinimas, žaidimas, dydis, paskutinis pakeitimas, nuo kada kuri dingo ir kurios turi kopiją. Lieka šiame kompiuteryje; Steam klausiama tik su modifikacijų numeriais. Kopijos yra jūsų pasirinktame aplanke. |
| `languages/` (3.6.0) | Vėliau parsiųstos kalbos. Programa jas įkelia iš GitHub. Galite įdėti ir savų kalbų failų, naujinimai jų neliečia (3.6.5). |
| `downloads.json` (3.4.6) | Kuriuos žaidimus Steam atsisiuntė, su dydžiu, trukme ir greičiu, vienus metus, jei nepasirinksite kitaip. Tai lieka šiame kompiuteryje; susieti telefonai gali tai matyti, nebent išjungsite. |
| `friend_status.json` (3.2.9) | Jūsų Steam būsena prieš eigą, kiekvienai Steam paskyrai, kad ji sugrįžtų net po strigties. Tai lieka šiame kompiuteryje. |
| `card_buy` / `steam_cache.db` (3.2.7) | Jūsų ženkliukai, jų kortelės ir kiek turguje kainuoja trūkstamos. |
| `game_news` / `steam_cache.db` (3.2.4) | naujausių įrašų apie jūsų žaidimus pavadinimai ir pirmieji žodžiai. Ištuštintas pildosi iš naujo; perskaitymo žymos ir žvaigždutės lieka. |
| `market_watch.json` (2.6.1) | Stebimų sąrašas / kainų įspėjimas |
| `own_games.json` (1.7.2) | jūsų pačių pastarųjų minučių žaidimai, kad kita programa jų nepalaikytų kitu įrenginiu |
| `eta_stats.json` | ko išmoko likusio laiko įvertis |
| `window_python.json` | kur langas buvo paskutinį kartą (monitorius, vieta, dydis, išdidintas ar per visą ekraną) |
| `first_seen.json` | kada žaidimas pasirodė pirmą kartą (pinigų grąžinimo apsauga) |
| `own_prices.json` | jūsų pačių kainos (kainos už valandą tikslas) |
| `own_times.json` (1.6.4) | jūsų pačių perėjimo laikai |
| `rank_hunter.json` (1.9.5) | išmatuotas visas žaidimo laikas ir paskutinis Steam Ladder atsakymas; jūsų vieta kiekvieną kartą pažiūrėjus (2.9.2) |
| `free_watch.json`, `wishlist_alerts.json` | sargo ir pasiūlymų įspėjimo atmintis |
| `release_calendar.json` (2.8.1) | išleidimo kalendoriaus datos, apie ką jau pranešta, nutildyti žaidimai |
| `news_marks.json` (3.2.4) | Jūsų žaidimų naujienos: kuriuos įrašus skaitėte, žaidimai su žvaigždute ir paslėpti žaidimai |
| `perfect_games.json` (3.2.0) | 100 % žaidimai su pasiekimų skaičiumi ir kurie iš jų tuos 100 % prarado |
| `free_live.json` (1.8.4) | gyvi radiniai ir dar neišleisti nemokami paketai (Steam pakeitimų sąrašas) |
| `phone_push.json` (1.8.8) | dar laukiantys tiesioginiai pranešimai, šios dienos skaičius ir ryšio dingimo įspėjimo laikas |
| `morning_report.json` (1.9.6) | Jūsų bibliotekos vaizdas rytinei ataskaitai ir paskutinė ataskaita |
| `messenger.json`, `messenger_post.json` (2.5.8) | Žinutės: šio kompiuterio raktai ir pokalbiai, užšifruoti, ir užantspauduoti laiškai, dar laukiantys savo skaitytojo |
| `rgb_restore.json` (2.0.9) | Senasis kompiuterio apšvietimas, kad galėtų sugrįžti; yra tik tol, kol jį valdo programa |
| `steam_login_profile/phone_login.json` (2.0.3) | Steam prisijungimas telefonu: išlaikyti šį prisijungimą užšifruotą ir savaime jį pratęsti |
| `keys_redeemed.json` | panaudoti raktai, **uždengti** |
| `remote_tls_cert.pem`, `remote_tls_key.pem`, `remote_tls.json` | valdymo telefonu sertifikatas |
| `steam_idle.log` (+ dalys) | žurnalo failas |
| `self_destruct_….log` (2.6.6) | Susinaikinimo režimas: strigčių žurnalai, po vieną kiekvienai eigai |
| `self_destruct_backup/` (2.6.6) | Susinaikinimo režimas: nustatymų, sąrašų ir duomenų bazių kopijos iš prieš paskutinius tris paleidimus |
| `accounts/` (1.5.9) | nenaudojamų paskyrų sąrašai ir nustatymai, po vieną aplanką paskyrai, paslaptys užšifruotos; `steam_backup/` laiko atsargines Steam nustatymų kopijas. Perkėlimo pakete yra tik naudojamos paskyros prisijungimo duomenys |
| `version_backups/`, `version_back_*.json` (2.2.0) | Grįžimas į senesnę versiją: prieš tai nukopijuoti nustatymus ir sąrašus |
| `screenshots/` (1.6.3) | ištrintų ekrano kopijų atsarginės kopijos (aplanką keičia `shots_backup_dir`). Workshop elementų pavadinimų Steam klausiama be jūsų paskyros, ir jie laikomi podėlyje |
| `control_….json` (1.5.5) | kaip komandų eilutė randa veikiančią programą (prievadas ir vienkartinis raktas, skaityti galite tik jūs, ištrinama programai užsidarius) |
| `savegames/`, `collections_backup/` | atsarginės kopijos, taip pat ir automatinės (3.3.4) |
| `location.json` (kiekvienam naudotojui) | kuris duomenų aplankas naudojamas |

## Skaitomi, surikiuoti failai (1.1.7)

Visi JSON failai įrašomi skaitomai, po vieną įrašą eilutėje, o jų įrašai surikiuoti nuo A iki Z ir nuo 0 iki begalybės (AppID pagal reikšmę: 9, 10, 100). Naujas įrašas, pavyzdžiui, ką tik patikrintas žaidimas, įterpiamas į savo vietą, o ne gale. Sąrašai, kurių tvarka svarbi (kolekcijų taisyklės, paieškos rezultatai, laiko juostos), tvarką išlaiko. Žurnalo failas nekeičiamas.

## Saugus įrašymas ir atkūrimas (1.0.2)

- Kiekvienas failas pirma įrašomas į laikiną failą unikaliu pavadinimu, patikrinamas ir tik tada sukeičiamas. Strigtis, dingusi elektra ar pilnas diskas ankstesnės versijos nepaliečia.
- Prieš kiekvieną įrašymą paskutinė gera versija paliekama kaip `<file>.bak` (po vieną kopiją failui). Jei paleidžiant failas sugadintas, programa jį savaime atkuria iš `.bak`, sugadintąjį palieka kaip `<file>.corrupt` ir apie tai praneša.
- Jei įrašyti nepavyksta (pilnas diskas, nėra rašymo teisių), matote aiškų pranešimą – tai niekada nerodoma kaip įrašyta.

## Kas kur keliauja

- Programa kalbasi **tik** su Steam (parduotuvė, bendruomenė, Web API) ir – jei juos naudojate – su IsThereAnyDeal/SteamGridDB/SteamCardExchange/IGDB/ProtonDB/Steam Ladder ir GitHub (naujinimų patikra).
- Jei naujinimams pasirenkate tiesioginius pranešimus (1.8.5), tada ir su ntfy.sh: ji mato jūsų IP adresą ir programos versiją. Daugiau nieko iš programos ji negauna.
- Jokios telemetrijos, jokios paskyros pas mus, jokio debesies.
- Valdymas telefonu: telefonas ↔ kompiuteris tiesiogiai, šifruotai.
- Valdymas telefonu ne namuose (2.1.6, tik jei nustatote): užantspauduotos žinutės keliauja per jūsų pačių Cloudflare paskyrą. Cloudflare mato interneto adresus, laiką ir dydį, bet ne turinį.
- Internetas ir IP adresai (2.8.5): klausia Cloudflare, iš kokio adreso ateina šis kompiuteris, ir tik tada, kai kas nors žiūri apžvalgą kompiuteryje ar telefone. Daugiau nieko nesiunčiama.
- Pranešimai – tiesiai iš telefono programėlės (2.3.7): pranešimai neprivalomi. Programėlė pati klausia jūsų kompiuterio naujienų. Tik jei į savo Cloudflare pašto dėžutę įdedate Apple tiesioginių pranešimų raktą, ta dėžutė laiko šio iPhone pranešimų adresą, o Apple pristato trumpą bendrą žinutę; žaidimų pavadinimų joje nėra. Atskira programėlė ntfy yra kitas būdas, su savo taisyklėmis.
- Žinutės (2.5.8): kiekviena žinutė užantspauduojama siunčiančiame įrenginyje ir atsidaro tik gaunančiuose (HPKE su X25519 ir AES-256, pasirašyta Ed25519). Jos perskaityti negali nei Cloudflare, nei, tarp dviejų telefonų, per vidurį esantis kompiuteris. Kompiuteris mato, kas kam ir kada rašo ir maždaug kiek. Cloudflare mato tik tai, kad kažkas praeina.
- Programos nustatymai telefone (2.9.8): **vis dar tik kompiuteryje:** lentelės, prisijungimai, mygtukai, dizainas ir keli dalykai, kurie galėtų jus užrakinti lauke. Slaptažodžiai ir raktai niekada nekeliauja, telefonas mato tik tai, ar jie įrašyti. Daugiau atsiras žingsnis po žingsnio.
- Žinutės (2.9.5): naudojant vienodus nustatymus visuose įrenginiuose, dalyvaujantieji praneša vienas kitam savo nustatymus, užantspauduotus kaip kiekviena žinutė. Niekas nedalyvauja be sutikimo pačiame įrenginyje. Kas dalyvauja, gali keisti nustatymus ir kitiems, pavyzdžiui, kada ištrinamos senos žinutės.
- Naujienos į Discord, Telegram, Home Assistant ar jūsų adresą (2.6.0, tik jei nustatote): žinutė ten keliauja tiesiai iš jūsų kompiuterio. Discord ir Telegram gali ją perskaityti ir mato jūsų IP adresą. Žaidimų pavadinimų galima nesiųsti.
- Nemokami Epic, GOG ir Prime Gaming žaidimai (2.6.4, galima išjungti): programa skaito viešus Epic, GOG ir Amazon puslapius, be prisijungimo ir be slapukų. Parduotuvės mato jūsų IP adresą; Epic ir GOG gauna ir dvi jūsų šalies raides.
- Steam Replay (2.6.8, galima išjungti): atidarius metų apžvalgą, programa klausia Steam jūsų Replay, naudodama jūsų Steam prisijungimą arba Web API raktą. Užklausa keliauja tik į Steam, ir niekas iš atsakymo neįrašoma.
- Šrifto įkėlimas (3.6.1): tik paspaudus „Įkelti“ programa parsiunčia failą iš Google (fonts.gstatic.com, o jei jis perkeltas – iš fonts.google.com). Google tada mato jūsų IP adresą ir kuris tai šriftas. Be to spustelėjimo nieko neklausiama.

## Paslaptys

- **Steam slaptažodis:** niekada nereikalingas, niekada neįrašomas.
- **Visos kitos paslaptys** (API raktas, telefono susiejimas, DI raktas, IsThereAnyDeal/SteamGridDB raktas, įsimintas Steam prisijungimas): faile `config.json`, užšifruotos AES-256-GCM (`sia1:…`). Pagrindinis raktas laikomas sistemos seife (Windows DPAPI, macOS raktinėje, Linux Secret Service) arba, jei jo nėra, rakto faile, kurį skaityti galite tik jūs (`master_key.json`). Žurnalas raktus, slapukus ir kodus slepia savaime.
- **Naujas kompiuteris ar paskyra (1.3.6):** *Nustatymai → Šifravimas ir perkėlimas → Sukurti perkėlimo paketą…*, pasirinkite slaptažodį, nukopijuokite duomenų aplanką ir paketą, tada naujame kompiuteryje – *Importuoti perkėlimo paketą…*.
- Nesidalykite `config.json` ir nustatymų ekrano kopijomis.

## Viską ištrinti

Išdiekite programą, tada ištrinkite `Documents/Steam Idle Automation` ir pagrindinio rakto aplanką: Windows – `%LOCALAPPDATA%\SteamIdleAutomation`, macOS – `~/Library/Application Support/SteamIdleAutomation` (ir raktinės įrašą `SteamIdleAutomation`), Linux – `~/.config/SteamIdleAutomation`.

## Žvilgsnis į steam_cache.db vidų (1.3.1)

`steam_cache.db` yra paprastas SQLite failas, todėl jį atidaro bet kuri SQLite peržiūros programa. Gerai tinka nemokama [DB Browser for SQLite](https://sqlitebrowser.org):

1. Įdiekite DB Browser for SQLite ir pasirinkite *File → Open Database Read Only…*, tada savo podėlių aplanke nurodykite `steam_cache.db` (*Nustatymai → Podėlių aplankas → Atidaryti*). Tik skaitant saugu, net kol programa veikia.
2. Kortelė *Browse Data*, lentelė `docs`: `doc` yra podėlis (pavyzdžiui, `steam_catalog`), `key` – įrašas (dažnai AppID), `value` – įrašas kaip JSON. Ieškokite rašydami į filtro eilutę virš stulpelio, pavyzdžiui, `steam_catalog` stulpelyje `doc` ir `620` stulpelyje `key`.
3. Lentelė `doc_info` rodo, kada kiekvienas podėlis keistas paskutinį kartą, lentelė `meta` – formato versiją ir kiekvieno podėlio paskutinio atnaujinimo laiką.
4. Kortelė *Execute SQL* atsako į klausimus, pavyzdžiui, `SELECT key, value FROM docs WHERE doc='prices_cache' LIMIT 50;`.
5. Labiau patinka vienas paprastas failas? *Nustatymai → Podėlio tvarkymas → Eksportuoti kaip JSON …* įrašo pasirinktą podėlį į `<cache folder>\export\<cache>.json`. Nekeiskite duomenų bazės, kol programa veikia.
