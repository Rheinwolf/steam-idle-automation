# Andmed ja privaatsus

## Kus mu andmed on?

Vaikimisi kaustas **`Documents/Steam Idle Automation`** – ühine kõigile versioonidele. *Sätted → Andmekaust* lubab valida: programmi kõrval (kaasaskantav), süsteemi rakendusandmete kaust või mis tahes oma kaust. Olemasolevad failid kopeeritakse üle, midagi ei kustutata.

## Failid

| Fail | Sisu |
|---|---|
| `config.json` | kõik sätted |
| `done.json` / `achievements_done.json` | lõpetatud mängud (et saaksite peatada ja jätkata) |
| `claimed_free.json` | lunastatud ja vahele jäetud tasuta paketid, aktiveerimiste loendur |
| `free_cache.json`, `appdetails_cache.json`, `license_kinds_cache.json`, `store_tags_cache.json`, `prices_cache.json` | Steami poe andmete vahemälud; `free_cache.json` ja `appdetails_cache.json` salvestatakse loetavalt, üks kirje rea kohta (0.9.5) |
| `steam_catalog.json` (1.1.9) | kõik vahemälud oma kaustas (vaikimisi `<data folder>\cache`, sätetes muudetav); uus versioonis 1.1.9: `steam_catalog.json` = iga Steami rakendus koos saavutuste arvuga |
| `steam_cache.db` (1.3.1) | iga vahemälu ühes SQLite’i failis vahemälu kaustas (kataloog, profiili kontroll, tasuta pakettide otsing, poe üksikasjad, hinnad, sildid, litsentside liigid); ülal nimetatud JSON-vahemälud võetakse üks kord üle ja siis kustutatakse. Vahemälu haldus sätetes: värskendamine, kustutamine, eksport JSON-ina, ainult muutmälus |
| `store_pictures.db` (2.1.4) | Mängupildid (Steam, SteamGridDB) |
| `library_cache`, `family`, `wishlist_cache`, `inventory_cache`, `market_prices`, `trade_stock`, `mod_releases` / `steam_cache.db` (2.1.4) | Mängude loend, Steami pere, soovinimekiri, inventar, turuhinnad, kauplemisroboti laoseis, modide uusimad versioonid |
| `ping_history` / `steam_cache.db` (2.3.3) | Pingide ajalugu. Kui kaua telefonil ja arvutil läks teineteisele vastamiseks. Telefonirakendus näitab seda. See on olemas ainult siin, nii et „Värskenda“ ei muuda midagi ja kustutamine on lõplik. |
| `net_history` / `steam_cache.db` (2.8.5) | Internetikatkestused: algus, lõpp, kestus ja mida võrdlus Steamiga leidis. See on olemas ainult siin, nii et kustutamine on lõplik. |
| `store_pictures.db` (1.7.4) | Kogu Steami poe pildid, ainult kui te need sisse lülitasite |
| `family.json` (1.6.9) | Steami pere: liikmed, jagatud mängud, viimati mängitud |
| `changelog_cache` / `steam_cache.db` (2.1.3) | Muudatuste logi, laaditud GitHubist |
| `steam_packages` / `steam_cache.db` (2.1.9) | Paketikataloog: iga Steami pakett: nimi, hind, sisu, ka need, mis pole poes. Värskendamine küsib hindu ja muudatusi ega kustuta midagi. |
| `price_history` / `steam_cache.db` (2.3.8) | Hinnaajalood: mis esemed varem maksid ja mida teie inventar väärt oli. Värskendamine märgib need vanaks, järgmine vaatamine küsib Steamilt uuesti; midagi ei lähe kaotsi. |
| `inventory_log` / `steam_cache.db` (2.4.0) | Inventari ajalugu: mitu tükki igast esemest teil millal oli, koos hindadega. See on olemas ainult siin, nii et „Värskenda“ ei muuda midagi ja kustutamine on lõplik. |
| `market_catalog` / `steam_cache.db` (2.3.8) | Steami turg: iga Steami turu ese koos hinna ja pakkumistega. Värskendamine käib turu uuesti läbi ega kustuta midagi. |
| `market_history.db` (2.4.4) | Turu hinnaajalood: mis iga Steami turu ese varem maksis, omaette failis (market_history.db). Värskendamine laadib edasi seda, mis puudub. |
| `card_swaps` / `steam_cache.db` (2.6.5) | Teie sõprade loend ja nende inimeste kogumiskaardid, kellega võrdlesite. |
| `friend_hours` / `steam_cache.db` (3.1.2) | Teie sõprade loend ja teie sõprade tunnid nende mängudes, nagu Steam neid kõigile näitab. Sõprade nimed ja tunnid lähevad siis sellest arvutist telefoni, alati krüptitud ühenduse kaudu. Telefon ei salvesta neist midagi. (3.2.1) |
| `friend_achievements` / `steam_cache.db` (3.2.6) | Kui palju saavutusi on teie sõpradel nende mängudes, nagu Steam neid kõigile näitab. Sõprade nimed ja saavutused lähevad siis sellest arvutist telefoni, alati krüptitud ühenduse kaudu. Steam näitab mõlemat niikuinii kõigile ja telefon ei salvesta neist midagi. |
| `ng_groups`, `ng_people` / `config.json` (3.6.7) | Teie salvestatud rühmad mänguõhtu jaoks: nimi ja seal olevate sõprade SteamID-d ning kes viimati märgitud oli. Seda, mida pood mängu kohta ütleb, hoitakse mõni tund. See jääb sellesse arvutisse. Sõprade nimed ja see, millised mängud neil on, lähevad siis sellest arvutist telefoni, alati krüptitud ühenduse kaudu. Steam näitab mõlemat niikuinii kõigile ja telefon ei salvesta neist midagi. |
| `purchases.json` (3.3.0) | Teie Steami ostud: päev, nimi, hind ja tehingu number ning millise mängu te nimele valisite. Makseandmeid pole. See jääb sellesse arvutisse. |
| `card_watch.json` (3.3.1) | Iga Steami konto kohta: millal kaardivalvur viimati vaatas, millistel mängudel oli veel kaarte ja millised te käsitsi peatasite. See jääb sellesse arvutisse. |
| `wish_prices.json` (3.3.3) | Iga Steami konto kohta: teie soovihinnad, soovinimekirja mängude madalaimad hinnad ja millistest pakkumistest teile teatati. See jääb sellesse arvutisse. |
| `steam_level.json` (3.3.5) | Iga Steami konto kohta: teie tase, XP päevade kaupa ja mitu märki teil on. See jääb sellesse arvutisse. |
| `steam_check.json` (3.3.7) | Mis igast Steamile esitatud küsimusest sai, kui kaua vastus võttis, millal see viimati korras oli ja millise Steami konto jaoks. Mitte kunagi vastuste sisu. See jääb sellesse arvutisse. |
| `shot_guard.json` (3.3.8) | Millised ekraanipildid kopeeriti, mis nimedega, ja iga mängu kaust. Pilte mitte. See jääb sellesse arvutisse. |
| `room_guard.json` (3.4.0) | Millistest ketastest teatati, et need on peaaegu täis, ja millal. See jääb sellesse arvutisse. |
| `play_diary.json` (3.4.1) | Milliseid mänge te ise mängisite, millest millal. See jääb sellesse arvutisse; seotud telefonid võivad seda vaadata, kui te seda välja ei lülita. |
| `trophies.json` (3.4.3) | Teie avatud saavutused koos nimede ja haruldusega, üks loend Steami konto kohta. See jääb sellesse arvutisse; seotud telefonid võivad seda vaadata, kui te seda välja ei lülita. |
| `shame_pile.json` (3.4.4) | Teie käsitsi määratud olekud ja kui kõrge hunnik iga päev oli, Steami konto kohta. See jääb sellesse arvutisse; seotud telefonid võivad seda vaadata, kui te seda välja ei lülita. |
| `gone_games.json` (3.4.7) | Mida Steami pood iga teie mängu kohta viimati ütles, millal mäng kadus ja viimased muudatused, Steami konto kohta. See jääb sellesse arvutisse; seotud telefonid võivad loendit vaadata, kui te seda välja ei lülita. |
| `addons.json` (3.4.9) | Teie mängude DLC-d, nende viimased teadaolevad hinnad, millised teil on ja millised on uued, Steami konto kohta. See jääb sellesse arvutisse; seotud telefonid võivad loendeid vaadata, kui te seda välja ei lülita. |
| `launch_options.json` (3.5.0) | Steami käivitussuvandid nii, nagu programm need viimati luges, mis ootab kirjutamist ja viimase aasta muudatused, Steami konto kohta. Kõrval olev kaust `launch_backups` hoiab koopiaid Steami failist enne iga kirjutamist. Mõlemas võib olla paroole, kui te mõne käivitussuvandisse panite. Need jäävad sellesse arvutisse. |
| `players_now.json` (3.5.2) | Kui palju inimesi iga teie mängu mängis: viimane arv, iga päeva parim arv, kõrgeim nähtud arv ja nendega seotud teated. Steamilt küsitakse ainult mängu numbri kohta, mitte kunagi teie kontoga. |
| `cloud_saves.json` (3.5.3) | Millistel teie mängudel on faile Steami pilves, kui palju ja kui suuri, ning millised neist millal kopeeriti. Koopiad ise on teie valitud kaustas. Programm küsib Steami enda lehelt teie veebisisselogimisega ja keegi teine sellest teada ei saa. |
| `jotter.json` (3.5.5) | Mida te iga mängu kohta kirjutasite, teie hinne, kas see on kinnitatud ja millal te seda viimati muutsite. Kustutatud märkmetest jääb ainult aeg, et vanem koopia neid tagasi ei tooks. Midagi sellest ei lähe Steami ega mujale. |
| `other_shops.json` (3.5.6) | Teiste poodide mängud nii, nagu need viimati loeti: nimi, pood, kas installitud, teie tunnid seal ja millistest vastetest teile juba teatati. Kaustu ega sisselogimisi pole. Midagi sellest ei lähe Steami, poodidesse ega mujale. |
| `companions.json` (3.5.8) | Teie lisatud programmid: nimi, fail, käivitussuvandid, kaust, mängud ja mis lõpus juhtub, lisaks käivitamiste ja lõpetamiste ajalugu. Jääb sellesse arvutisse; telefonid saavad ainult nimed ja olekud. |
| `mod_watch.json` (3.5.9) | Teie Töökoja modid: number, nimi, mäng, suurus, viimane muudatus, millal mõni kadus ja millistest on koopia. Jääb sellesse arvutisse; Steamilt küsitakse ainult modide numbritega. Koopiad on teie valitud kaustas. |
| `languages/` (3.6.0) | Hiljem toodud keeled. Programm laadib need GitHubist. Võite sinna panna oma keelefaile ja värskendused jätavad need rahule (3.6.5). |
| `downloads.json` (3.4.6) | Milliseid mänge Steam on alla laadinud, koos suuruse, kestuse ja kiirusega, aasta jooksul, kui te ei vali teisiti. See jääb sellesse arvutisse; seotud telefonid võivad seda vaadata, kui te seda välja ei lülita. |
| `friend_status.json` (3.2.9) | Teie Steami olek enne käitust, iga Steami konto kohta, et see tuleks tagasi ka pärast krahhi. See jääb sellesse arvutisse. |
| `card_buy` / `steam_cache.db` (3.2.7) | Teie märgid, nende kaardid ja see, mida puuduvad turul maksavad. |
| `game_news` / `steam_cache.db` (3.2.4) | teie mänge puudutavate viimaste postituste pealkirjad ja esimesed sõnad. Tühjendatuna täitub see ise uuesti; loetuks märkimised ja tärnid jäävad alles. |
| `market_watch.json` (2.6.1) | Jälgimisloend / Hinnaalarm |
| `own_games.json` (1.7.2) | viimaste minutite teie enda mängud, et järgmine programm ei peaks neid teise seadme omadeks |
| `eta_stats.json` | mida ajahinnang on õppinud |
| `window_python.json` | kus aken viimati oli (monitor, asukoht, suurus, maksimeeritud/täisekraan) |
| `first_seen.json` | millal mäng esimest korda ilmus (tagastuskaitse) |
| `own_prices.json` | teie enda hinnad (tunnihinna siht) |
| `own_times.json` (1.6.4) | teie enda läbimisajad |
| `rank_hunter.json` (1.9.5) | mõõdetud kogu mänguaeg ja Steam Ladderi viimane vastus; teie koht igal vaatamisel (2.9.2) |
| `free_watch.json`, `wishlist_alerts.json` | valvuri ja pakkumiste alarmi mälu |
| `release_calendar.json` (2.8.1) | ilmumiskalendri kuupäevad, millest juba teatati, vaigistatud mängud |
| `news_marks.json` (3.2.4) | Teie mängude uudised: millised postitused olete lugenud, tähega mängud ja peidetud mängud |
| `perfect_games.json` (3.2.0) | 100% mängud koos saavutuste arvuga ja millised neist selle kaotasid |
| `free_live.json` (1.8.4) | reaalajas leiud ja tasuta paketid, mis pole veel väljas (Steami muudatuste loend) |
| `phone_push.json` (1.8.8) | veel ootavad tõuketeated, tänane arv ja võrguühenduseta alarmi aeg |
| `morning_report.json` (1.9.6) | Pilt teie teegist hommikuaruande jaoks ja viimane aruanne |
| `messenger.json`, `messenger_post.json` (2.5.8) | Sõnumside: selle arvuti võtmed ja vestlused krüptitult ning pitseeritud kirjad, mis lugejat alles ootavad |
| `rgb_restore.json` (2.0.9) | Arvuti vana valgustus, et see saaks tagasi tulla; olemas ainult seni, kuni programm seda juhib |
| `steam_login_profile/phone_login.json` (2.0.3) | Steami sisselogimine telefoniga: hoia seda sisselogimist krüptitult ja uuenda seda ise |
| `keys_redeemed.json` | lunastatud koodid, **maskeeritult** |
| `remote_tls_cert.pem`, `remote_tls_key.pem`, `remote_tls.json` | telefoni kaugjuhtimise sertifikaat |
| `steam_idle.log` (+ osad) | logifail |
| `self_destruct_….log` (2.6.6) | Enesehävitusrežiim: krahhilogid, üks käituse kohta |
| `self_destruct_backup/` (2.6.6) | Enesehävitusrežiim: sätete, loendite ja andmebaaside koopiad viimase kolme käivitamise eelsest ajast |
| `accounts/` (1.5.9) | praegu mittekasutatavate kontode loendid ja sätted, üks kaust konto kohta, saladused krüptitud; `steam_backup/` hoiab Steami sätete varukoopiaid. Ülekandepakett sisaldab ainult kasutusel oleva konto sisselogimisandmeid |
| `version_backups/`, `version_back_*.json` (2.2.0) | Vanemale versioonile minek: sätete ja loendite koopia enne seda |
| `screenshots/` (1.6.3) | kustutatud ekraanipiltide varukoopiad (`shots_backup_dir` muudab kausta). Töökoja esemete nimesid küsitakse Steamilt ilma teie kontota ja hoitakse vahemälus |
| `control_….json` (1.5.5) | kuidas käsurida käiva programmi leiab (port ja ühekordne võti, loetav ainult teile, kustutatakse programmi lõppedes) |
| `savegames/`, `collections_backup/` | varukoopiad, ka automaatsed (3.3.4) |
| `location.json` (kasutaja kohta) | milline andmekaust on aktiivne |

## Loetavad, sorditud failid (1.1.7)

Kõik JSON-failid salvestatakse loetavalt, üks kirje rea kohta, kirjed sorditud A-st Z-ni ja 0-st lõpmatuseni (AppID-d väärtuse järgi: 9, 10, 100). Uus kirje, näiteks äsja kontrollitud mäng, läheb oma kohale, mitte lõppu. Loendid, mille järjekord loeb (kollektsioonide reeglid, otsingutulemused, ajajooned), hoiavad oma järjekorda. Logifaili ei muudeta.

## Turvaline salvestamine ja taastamine (1.0.2)

- Iga fail kirjutatakse enne ainulaadse nimega ajutisse faili, kontrollitakse ja alles siis vahetatakse sisse. Krahh, voolukatkestus või täis ketas jätab eelmise versiooni puutumata.
- Enne iga salvestamist jääb viimane hea versioon alles kujul `<file>.bak` (üks koopia faili kohta). Kui fail on käivitamisel kahjustatud, taastab programm selle automaatselt `.bak` failist, hoiab kahjustatu alles kujul `<file>.corrupt` ja ütleb seda teile.
- Kui salvestamine ebaõnnestub (ketas täis, kirjutamisõigust pole), näete selget teadet – seda ei kuvata kunagi salvestatuna.

## Mis kuhu läheb

- Programm räägib **ainult** Steamiga (pood, kogukond, Web API) ja – kui te neid kasutate – teenustega IsThereAnyDeal/SteamGridDB/SteamCardExchange/IGDB/ProtonDB/Steam Ladder ning GitHubiga (värskenduste kontroll).
- Kui valite värskendusteks tõuketeated (1.8.5), siis ka teenusega ntfy.sh: see näeb teie IP-aadressi ja programmi versiooni. Muud see programmilt ei saa.
- Telemeetriat, kontot meie juures ega pilve pole.
- Telefoni kaugjuhtimine: telefon ↔ arvuti otse, krüptitult.
- Telefoni kaugjuhtimine teel olles (2.1.6, ainult kui te selle seadistate): pitseeritud teated läbivad teie enda Cloudflare’i konto. Cloudflare näeb internetiaadresse, aega ja suurust, kuid mitte sisu.
- Internet ja IP-aadressid (2.8.5): küsib Cloudflare’ilt, milliselt aadressilt see arvuti tuleb, ja ainult siis, kui keegi vaatab ülevaadet arvutis või telefonis. Muud ei saadeta.
- Teavitused – otse telefonirakendusest (2.3.7): teavitused on valikulised. Rakendus küsib teie arvutilt uudiseid ise. Ainult siis, kui panete oma Cloudflare’i postkasti Apple’i tõuketeadete võtme, hoiab see postkast selle iPhone’i tõukeaadressi ja Apple toimetab kohale lühikese üldise teate; mängude nimesid selles pole. Eraldi rakendus ntfy on teine võimalus, oma reeglitega.
- Sõnumside (2.5.8): iga sõnum pitseeritakse saatvas seadmes ja avaneb ainult vastuvõtvates (HPKE X25519 ja AES-256-ga, allkirjastatud Ed25519-ga). Seda ei saa lugeda Cloudflare ega kahe telefoni vahel ka keskel olev arvuti. Arvuti näeb, kes kellele ja millal kirjutab ning umbes kui palju. Cloudflare näeb ainult, et midagi läheb mööda.
- Programmi sätted telefonis (2.9.8): **Endiselt ainult arvutis:** tabelid, sisselogimised, nupud, kujundus ja mõni asi, mis võiks teid välja lukustada. Paroolid ja võtmed ei liigu kunagi, telefon näeb ainult, kas mõni on salvestatud. Rohkem tuleb samm-sammult.
- Sõnumside (2.9.5): samade sätetega kõigis seadmetes ütlevad osalejad üksteisele oma sätted, pitseeritult nagu iga sõnumi. Keegi ei osale ilma seadmes endas antud jah-sõnata. Osaleja võib muuta ka teiste sätteid, näiteks seda, millal vanad sõnumid kustutatakse.
- Uudised Discordi, Telegrami, Home Assistanti või teie enda aadressile (2.6.0, ainult kui te selle seadistate): teade läheb sinna otse teie arvutist. Discord ja Telegram saavad seda lugeda ja näevad teie IP-aadressi. Mängude nimed saab välja jätta.
- Tasuta mängud Epicus, GOG-is ja Prime Gamingus (2.6.4, välja lülitatav): rakendus loeb Epicu, GOG-i ja Amazoni avalikke lehti, sisse logimata ja küpsisteta. Poed näevad teie IP-aadressi; Epic ja GOG saavad ka teie riigi kaks tähte.
- Steam Replay (2.6.8, välja lülitatav): kui avate aasta ülevaate, küsib rakendus Steamilt teie Replayd teie Steami sisselogimise või Web API võtmega. Päring läheb ainult Steamile ja vastusest ei salvestata midagi.
- Fondi laadimine (3.6.1): programm toob faili Google’ist ainult siis, kui vajutate „Laadi“ (fonts.gstatic.com ja fonts.google.com, kui see on kolinud). Google näeb siis teie IP-aadressi ja seda, milline font see on. Ilma selle klõpsuta ei küsita kelleltki.

## Saladused

- **Steami parool:** pole kunagi vaja, seda ei salvestata kunagi.
- **Kõik muud saladused** (API võti, telefoni sidumine, AI võti, IsThereAnyDeali/SteamGridDB võti, meelde jäetud Steami sisselogimine): failis `config.json`, krüptitud AES-256-GCM-iga (`sia1:…`). Peavõti elab süsteemi hoidlas (Windows DPAPI, macOS-i võtmehoidja, Linux Secret Service) või selle puudumisel võtmefailis, mida saate lugeda ainult teie (`master_key.json`). Logi peidab võtmed, küpsised ja koodid automaatselt.
- **Uus arvuti või konto (1.3.6):** *Sätted → Krüptimine ja ülekandmine → Loo ülekandepakett…*, valige parool, kopeerige andmekaust ja pakett ning seejärel uues arvutis *Impordi ülekandepakett…*.
- Ärge jagage faili `config.json` ega sätete ekraanipilte.

## Kõige kustutamine

Desinstallige programm, siis kustutage `Documents/Steam Idle Automation` ja peavõtme kaust: Windowsis `%LOCALAPPDATA%\SteamIdleAutomation`, macOS-is `~/Library/Application Support/SteamIdleAutomation` (lisaks võtmehoidja kirje `SteamIdleAutomation`), Linuxis `~/.config/SteamIdleAutomation`.

## Pilk faili steam_cache.db sisse (1.3.1)

`steam_cache.db` on tavaline SQLite’i fail, nii et selle saab avada iga SQLite’i vaatur. Tasuta [DB Browser for SQLite](https://sqlitebrowser.org) sobib hästi:

1. Installige DB Browser for SQLite ja valige *File → Open Database Read Only…*, siis valige oma vahemälu kaustast `steam_cache.db` (*Sätted → Vahemälu kaust → Ava*). Ainult lugemiseks avamine on ohutu ka siis, kui rakendus käib.
2. Vahekaart *Browse Data*, tabel `docs`: `doc` on vahemälu (näiteks `steam_catalog`), `key` kirje (sageli AppID), `value` kirje JSON-ina. Otsimiseks tippige veeru kohal olevasse filtriritta, näiteks `steam_catalog` veergu `doc` ja `620` veergu `key`.
3. Tabel `doc_info` näitab, millal iga vahemälu viimati muutus, tabel `meta` vormingu versiooni ja iga vahemälu viimase värskendamise aega.
4. Vahekaart *Execute SQL* vastab küsimustele, näiteks `SELECT key, value FROM docs WHERE doc='prices_cache' LIMIT 50;`.
5. Eelistate üht lihtsat faili? Vahemälu haldus sätetes kirjutab nupuga *Ekspordi JSON-ina …* valitud vahemälu faili `<cache folder>\export\<cache>.json`. Ärge muutke andmebaasi, kui rakendus käib.
