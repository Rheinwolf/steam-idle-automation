# Podatki in zasebnost

## Kje so moji podatki?

Privzeto v **`Documents/Steam Idle Automation`** – skupno vsem različicam. *Nastavitve → Mapa s podatki* lahko preklopi na: ob programu (prenosno), sistemsko mapo za podatke aplikacij ali poljubno mapo po vaši izbiri. Obstoječe datoteke se kopirajo, nič se ne izbriše.

## Datoteke

| Datoteka | Vsebina |
|---|---|
| `config.json` | vse nastavitve |
| `done.json` / `achievements_done.json` | končane igre (da lahko ustavite in nadaljujete) |
| `claimed_free.json` | prevzeti in preskočeni brezplačni paketi, števec aktivacij |
| `free_cache.json`, `appdetails_cache.json`, `license_kinds_cache.json`, `store_tags_cache.json`, `prices_cache.json` | predpomnilniki podatkov trgovine Steam; `free_cache.json` in `appdetails_cache.json` sta shranjena berljivo, en vnos na vrstico (0.9.5) |
| `steam_catalog.json` (1.1.9) | vsi predpomnilniki v svoji mapi (privzeto `<data folder>\cache`, nastavljivo v nastavitvah); novo v 1.1.9: `steam_catalog.json` = vsaka aplikacija v Steamu s številom dosežkov |
| `steam_cache.db` (1.3.1) | vsak predpomnilnik v eni datoteki SQLite v mapi predpomnilnika (katalog, preverjanje profila, iskanje brezplačnih paketov, podatki trgovine, cene, oznake, vrste licenc); zgornji predpomnilniki JSON se enkrat prevzamejo in nato izbrišejo. *Nastavitve → Upravljanje predpomnilnika*: osveževanje, brisanje, izvoz kot JSON, samo v pomnilniku |
| `store_pictures.db` (2.1.4) | Slike iger (Steam, SteamGridDB) |
| `library_cache`, `family`, `wishlist_cache`, `inventory_cache`, `market_prices`, `trade_stock`, `mod_releases` / `steam_cache.db` (2.1.4) | Seznam iger, družina Steam, seznam želja, inventar, cene na tržnici, zaloga bota za menjavo, najnovejše različice modifikacij |
| `ping_history` / `steam_cache.db` (2.3.3) | Zgodovina pingov. Koliko časa sta telefon in računalnik potrebovala, da sta si odgovorila. Pokaže jo aplikacija na telefonu. Obstaja samo tukaj, zato »Osveži« ne spremeni ničesar, brisanje pa je dokončno. |
| `net_history` / `steam_cache.db` (2.8.5) | Izpadi interneta: začetek, konec, trajanje in kaj je ugotovila primerjava s Steamom. Obstaja samo tukaj, zato je brisanje dokončno. |
| `store_pictures.db` (1.7.4) | Slike vse trgovine Steam, samo če ste jih vklopili |
| `family.json` (1.6.9) | Družina Steam: člani, igre v skupni rabi, nazadnje igrano |
| `changelog_cache` / `steam_cache.db` (2.1.3) | Seznam sprememb, naložen z GitHuba |
| `steam_packages` / `steam_cache.db` (2.1.9) | Katalog paketov: vsak paket Steama: ime, cena, vsebina, tudi tisti zunaj trgovine. Osvežitev vpraša za cene in spremembe in ne izbriše ničesar. |
| `price_history` / `steam_cache.db` (2.3.8) | Zgodovine cen: koliko so predmeti nekoč stali in koliko je bil vreden vaš inventar. Osvežitev jih označi kot stare, naslednji ogled znova vpraša Steam; nič se ne izgubi. |
| `inventory_log` / `steam_cache.db` (2.4.0) | Zgodovina inventarja: Koliko posameznega predmeta ste imeli in kdaj, s cenami. Obstaja samo tukaj, zato »Osveži« ne spremeni ničesar, brisanje pa je dokončno. |
| `market_catalog` / `steam_cache.db` (2.3.8) | Tržnica Steam: vsak predmet tržnice Steam s ceno in ponudbami. Osvežitev znova preide tržnico in ne izbriše ničesar. |
| `market_history.db` (2.4.4) | Zgodovine cen na tržnici: Koliko je kdaj stal posamezni predmet na tržnici Steam, v lastni datoteki (market_history.db). Osvežitev nadaljuje nalaganje manjkajočega. |
| `card_swaps` / `steam_cache.db` (2.6.5) | Vaš seznam prijateljev in zbirateljske karte ljudi, s katerimi ste primerjali. |
| `friend_hours` / `steam_cache.db` (3.1.2) | Vaš seznam prijateljev in ure vaših prijateljev v njihovih igrah, kot jih Steam kaže vsem. Imena in ure vaših prijateljev gredo tedaj iz tega računalnika na telefon, vedno po šifrirani povezavi. Telefon ničesar od tega ne shrani. (3.2.1) |
| `friend_achievements` / `steam_cache.db` (3.2.6) | Koliko dosežkov imajo vaši prijatelji v svojih igrah, kot jih Steam kaže vsem. Imena vaših prijateljev in njihovi dosežki gredo tedaj iz tega računalnika na telefon, vedno po šifrirani povezavi. Steam oboje tako ali tako pokaže vsakomur, telefon pa ničesar od tega ne shrani. |
| `ng_groups`, `ng_people` / `config.json` (3.6.7) | Vaše shranjene skupine za igralni večer: ime in SteamID-ji prijateljev v njej ter kdo je bil nazadnje označen. Kar trgovina pove o igri, se hrani nekaj ur. Ostane na tem računalniku. Imena vaših prijateljev in katere igre imajo gredo nato s tega računalnika na telefon, vedno po šifrirani povezavi. Oboje Steam tako ali tako kaže vsem, telefon pa od tega ne shrani ničesar. |
| `purchases.json` (3.3.0) | Vaši nakupi v Steamu: dan, ime, cena in številka transakcije ter katero igro ste izbrali za ime. Brez plačilnih podatkov. Ostane na tem računalniku. |
| `card_watch.json` (3.3.1) | Za vsak račun Steam: kdaj je Čuvaj kart nazadnje pogledal, katere igre so še imele karte in katere ste ustavili ročno. Ostane na tem računalniku. |
| `wish_prices.json` (3.3.3) | Za vsak račun Steam: vaše želene cene, najnižje cene iger s seznama želja in o katerih ponudbah ste že bili obveščeni. Ostane na tem računalniku. |
| `steam_level.json` (3.3.5) | Za vsak račun Steam: vaša raven, vaše točke XP po dnevih in koliko značk imate. Ostane na tem računalniku. |
| `steam_check.json` (3.3.7) | Kaj je bilo s posameznim vprašanjem Steamu, kako dolgo je trajal odgovor, kdaj je bilo nazadnje v redu in za kateri račun Steam. Nikoli, kaj v odgovorih piše. Ostane na tem računalniku. |
| `shot_guard.json` (3.3.8) | Kateri posnetki zaslona so bili kopirani, pod katerimi imeni, in mapa posamezne igre. Brez slik. Ostane na tem računalniku. |
| `room_guard.json` (3.4.0) | Kateri pogoni so bili sporočeni kot skoraj polni in kdaj. Ostane na tem računalniku. |
| `play_diary.json` (3.4.1) | Katere igre ste igrali sami, od kdaj do kdaj. Ostane na tem računalniku; seznanjeni telefoni si to lahko ogledajo, če tega ne izklopite. |
| `trophies.json` (3.4.3) | Vaši odklenjeni dosežki z imeni in kako redki so, en seznam na račun Steam. Ostane na tem računalniku; seznanjeni telefoni si to lahko ogledajo, če tega ne izklopite. |
| `shame_pile.json` (3.4.4) | Stanja, ki ste jih nastavili ročno, in kako visok je bil kup posamezni dan, za vsak račun Steam. Ostane na tem računalniku; seznanjeni telefoni si to lahko ogledajo, če tega ne izklopite. |
| `gone_games.json` (3.4.7) | Kaj je Steamova trgovina nazadnje povedala o posamezni vaši igri, od kdaj igre ni več in zadnje spremembe, za vsak račun Steam. Ostane na tem računalniku; seznanjeni telefoni si seznam lahko ogledajo, če tega ne izklopite. |
| `addons.json` (3.4.9) | DLC-ji vaših iger, njihove zadnje znane cene, katere od njih imate in kateri so novi, za vsak račun Steam. Ostane na tem računalniku; seznanjeni telefoni si sezname lahko ogledajo, če tega ne izklopite. |
| `launch_options.json` (3.5.0) | Steamove zagonske možnosti, kakor jih je program nazadnje prebral, kaj čaka na zapis in spremembe zadnjega leta, za vsak račun Steam. Mapa `launch_backups` ob tem hrani kopije Steamove datoteke izpred vsakega zapisa. Oboje lahko vsebuje gesla, če ste jih vpisali v zagonsko možnost. Ostane na tem računalniku. |
| `players_now.json` (3.5.2) | Koliko ljudi je igralo posamezno vašo igro: zadnje število, najvišje število vsakega dne, najvišje kdaj videno in sporočila o tem. Steam se vpraša samo za število pri igri, nikoli z vašim računom. |
| `cloud_saves.json` (3.5.3) | Katere vaše igre imajo datoteke v Steam Cloud, koliko in kako velike ter katere so bile kdaj kopirane. Same kopije so v mapi, ki ste jo izbrali. Program z vašo spletno prijavo vpraša Steamovo stran in nihče drug ne izve ničesar. |
| `jotter.json` (3.5.5) | Kaj ste zapisali o posamezni igri, vaša ocena, ali je pripeta in kdaj ste to nazadnje spremenili. Pri izbrisanih opombah ostane samo čas, da jih starejša kopija ne vrne. Nič od tega ne gre v Steam ali kam drugam. |
| `other_shops.json` (3.5.6) | Igre drugih trgovin, kakor so bile nazadnje prebrane: ime, trgovina, ali je nameščena, vaše ure tam in o katerih ujemanjih ste že bili obveščeni. Brez map in brez prijav. Nič od tega ne gre v Steam, v trgovine ali kam drugam. |
| `companions.json` (3.5.8) | Programi, ki ste jih dodali: ime, datoteka, zagonske možnosti, mapa, igre in kaj se zgodi na koncu, poleg tega zgodovina zagonov in koncev. Ostane na tem računalniku; telefoni dobijo samo imena in stanja. |
| `mod_watch.json` (3.5.9) | Vaše modifikacije iz Delavnice: številka, ime, igra, velikost, zadnja sprememba, od kdaj je katera izginila in katere imajo kopijo. Ostane na tem računalniku; Steam se vpraša samo s številkami modifikacij. Kopije so v mapi, ki ste jo izbrali. |
| `languages/` (3.6.0) | Jeziki, ki ste jih prenesli pozneje. Program jih naloži z GitHuba. Tja lahko date svoje jezikovne datoteke in posodobitve jih pustijo pri miru (3.6.5). |
| `downloads.json` (3.4.6) | Katere igre je Steam prenesel, z velikostjo, trajanjem in hitrostjo, za eno leto, če ne izberete drugače. Ostane na tem računalniku; seznanjeni telefoni si to lahko ogledajo, če tega ne izklopite. |
| `friend_status.json` (3.2.9) | Vaše stanje v Steamu izpred teka, za vsak račun Steam, da se vrne tudi po sesutju. Ostane na tem računalniku. |
| `card_buy` / `steam_cache.db` (3.2.7) | Vaše značke, karte v njih in koliko manjkajoče stanejo na tržnici. |
| `game_news` / `steam_cache.db` (3.2.4) | naslovi in prve besede najnovejših objav o vaših igrah. Izpraznjen se napolni znova; oznake prebranega in zvezdice ostanejo. |
| `market_watch.json` (2.6.1) | Seznam opazovanih / Cenovni alarm |
| `own_games.json` (1.7.2) | vaše igre iz zadnjih minut, da jih naslednji program ne zamenja za drugo napravo |
| `eta_stats.json` | česa se je naučila ocena časa |
| `window_python.json` | kje je bilo okno nazadnje (zaslon, položaj, velikost, povečano/celozaslonsko) |
| `first_seen.json` | kdaj se je igra prvič pojavila (zaščita vračila) |
| `own_prices.json` | vaše lastne cene (cilj cene na uro) |
| `own_times.json` (1.6.4) | vaši lastni časi prehoda |
| `rank_hunter.json` (1.9.5) | izmerjeni skupni čas igranja in zadnji odgovor Steam Ladder; vaše mesto ob vsakem ogledu (2.9.2) |
| `free_watch.json`, `wishlist_alerts.json` | spomin čuvaja in alarma za ponudbe |
| `release_calendar.json` (2.8.1) | datumi koledarja izidov, kaj je že bilo sporočeno, utišane igre |
| `news_marks.json` (3.2.4) | Novice o vaših igrah: katere objave ste prebrali, igre z zvezdico in skrite igre |
| `perfect_games.json` (3.2.0) | igre s 100 % s številom dosežkov in katere so jih izgubile |
| `free_live.json` (1.8.4) | sprotne najdbe in brezplačni paketi, ki še niso izšli (Steamov seznam sprememb) |
| `phone_push.json` (1.8.8) | potisna sporočila, ki še čakajo, današnje število in čas alarma ob izpadu |
| `morning_report.json` (1.9.6) | Posnetek stanja vaše knjižnice za jutranje poročilo in zadnje poročilo |
| `messenger.json`, `messenger_post.json` (2.5.8) | Sporočila: ključi in klepeti tega računalnika, šifrirano, ter zapečatena pisma, ki še čakajo na bralca |
| `rgb_restore.json` (2.0.9) | Stara osvetlitev računalnika, da se lahko vrne; samo dokler jo upravlja program |
| `steam_login_profile/phone_login.json` (2.0.3) | Prijava v Steam s telefonom: To prijavo hrani šifrirano in jo obnavljaj samodejno |
| `keys_redeemed.json` | unovčeni ključi, **zakriti** |
| `remote_tls_cert.pem`, `remote_tls_key.pem`, `remote_tls.json` | potrdilo upravljanja s telefonom |
| `steam_idle.log` (+ deli) | datoteka dnevnika |
| `self_destruct_….log` (2.6.6) | Način samouničenja: dnevniki sesutij, po eden na tek |
| `self_destruct_backup/` (2.6.6) | Način samouničenja: kopije nastavitev, seznamov in zbirk podatkov izpred zadnjih treh zagonov |
| `accounts/` (1.5.9) | seznami in nastavitve računov, ki niso v rabi, ena mapa na račun, skrivnosti šifrirane; `steam_backup/` hrani varnostne kopije nastavitev Steama. Paket za prenos vsebuje samo prijavne podatke računa, ki je v rabi |
| `version_backups/`, `version_back_*.json` (2.2.0) | Vrnitev na starejšo različico: Pred vrnitvijo na starejšo različico kopiraj nastavitve in sezname |
| `screenshots/` (1.6.3) | varnostne kopije izbrisanih posnetkov zaslona (`shots_backup_dir` spremeni mapo). Za imena predmetov iz Delavnice se Steam vpraša brez vašega računa, nato ostanejo v predpomnilniku |
| `control_….json` (1.5.5) | kako ukazna vrstica najde tekoči program (vrata in enkratni ključ, berljivo samo vam, izbrisano, ko se program konča) |
| `savegames/`, `collections_backup/` | varnostne kopije, tudi samodejne (3.3.4) |
| `location.json` (za vsakega uporabnika) | katera podatkovna mapa je dejavna |

## Berljive, razvrščene datoteke (1.1.7)

Vse datoteke JSON so shranjene berljivo, en vnos na vrstico, vnosi pa razvrščeni od A do Ž in od 0 do neskončnosti (AppID-ji po vrednosti: 9, 10, 100). Nov vnos, na primer na novo preverjena igra, gre na svoje mesto in ne na konec. Seznami, pri katerih je vrstni red pomemben (pravila zbirk, rezultati iskanja, časovnice), ga ohranijo. Datoteka dnevnika se ne spremeni.

## Varno shranjevanje in obnovitev (1.0.2)

- Vsaka datoteka se najprej zapiše v začasno datoteko z enoličnim imenom, preveri in šele nato zamenja staro. Sesutje, izpad elektrike ali poln disk prejšnjo različico pusti nedotaknjeno.
- Pred vsakim shranjevanjem se zadnja dobra različica ohrani kot `<file>.bak` (ena kopija na datoteko). Če je datoteka ob zagonu poškodovana, jo program samodejno obnovi iz `.bak`, poškodovano ohrani kot `<file>.corrupt` in vam to pove.
- Če shranjevanje ne uspe (poln disk, brez pravice pisanja), vidite jasno sporočilo – nikoli ni prikazano kot shranjeno.

## Kaj gre kam

- Program govori **samo** s Steamom (trgovina, skupnost, spletni API) in – če jih uporabljate – z IsThereAnyDeal/SteamGridDB/SteamCardExchange/IGDB/ProtonDB/Steam Ladder ter z GitHubom (preverjanje posodobitev).
- Če za posodobitve izberete potisna obvestila (1.8.5), tudi z ntfy.sh: ta vidi vaš naslov IP in različico programa. Drugega od programa ne dobi.
- Brez telemetrije, brez računa pri nas, brez oblaka.
- Upravljanje s telefonom: telefon ↔ računalnik neposredno, šifrirano.
- Upravljanje s telefonom na poti (2.1.6, samo če ga nastavite): zapečatena sporočila gredo skozi vaš račun Cloudflare. Cloudflare vidi internetne naslove, čas in velikost, vsebine pa ne.
- Internet in naslovi IP (2.8.5): Vpraša Cloudflare, s katerega naslova prihaja ta računalnik, in to samo, dokler kdo na računalniku ali telefonu gleda pregled. Nič drugega se ne pošlje.
- Obvestila – naravnost iz aplikacije za telefon (2.3.7): Obvestila so po želji. Aplikacija sama vpraša vaš računalnik po novostih. Samo če v svoj poštni predal Cloudflare vstavite Applov ključ za potisna obvestila, ta hrani potisni naslov tega iPhona, Apple pa dostavi kratko splošno sporočilo; imen iger v njem ni. Ločena aplikacija ntfy je druga pot, s svojimi pravili.
- Sporočila (2.5.8): Vsako sporočilo se zapečati v napravi, ki ga pošlje, in se odpre šele v tistih, ki ga prejmejo (HPKE z X25519 in AES-256, podpisano z Ed25519). Prebrati ga ne more ne Cloudflare ne, med dvema telefonoma, računalnik na sredi. Računalnik vidi, kdo komu piše, kdaj in približno koliko. Cloudflare vidi samo, da gre nekaj mimo.
- Nastavitve programa na telefonu (2.9.8): **Še vedno samo na računalniku:** tabele, prijave, gumbi, videz in nekaj stvari, ki bi vas lahko zaklenile zunaj. Gesla in ključi nikoli ne potujejo, telefon vidi samo, ali je kateri shranjen. Več bo sledilo korak za korakom.
- Sporočila (2.9.5): Pri enakih nastavitvah v vseh napravah si sodelujoče naprave svoje nastavitve sporočajo, zapečatene kot vsako sporočilo. Brez »da« na sami napravi ne sodeluje nobena. Sodelujoča naprava lahko nastavitve spremeni tudi drugim, na primer kdaj se brišejo stara sporočila.
- Novice na Discord, Telegram, Home Assistant ali vaš naslov (2.6.0, samo če to nastavite): sporočilo gre tja neposredno z vašega računalnika. Discord in Telegram ga lahko prebereta in vidita vaš naslov IP. Imena iger je mogoče izpustiti.
- Brezplačne igre pri Epicu, GOG-u in Prime Gamingu (2.6.4, mogoče izklopiti): program bere javne strani Epica, GOG-a in Amazona, brez prijave in brez piškotkov. Trgovine vidijo vaš naslov IP; Epic in GOG dobita tudi dve črki vaše države.
- Steam Replay (2.6.8, mogoče izklopiti): ko odprete pregled leta, program Steam vpraša po vašem Replayu, z vašo prijavo v Steam ali vašim spletnim ključem API. Zahteva gre samo v Steam in od odgovora se ne shrani nič.
- Nalaganje pisave (3.6.1): program datoteko prenese z Googla (fonts.gstatic.com in fonts.google.com, če se je preselila) šele, ko pritisnete »Naloži«. Google tedaj vidi vaš naslov IP in za katero pisavo gre. Brez tega klika se ne vpraša nikogar.

## Skrivnosti

- **Geslo za Steam:** nikoli potrebno, nikoli shranjeno.
- **Vse druge skrivnosti** (ključ API, seznanitev telefona, ključ UI, ključ IsThereAnyDeal/SteamGridDB, zapomnjena prijava v Steam): v `config.json`, šifrirane z AES-256-GCM (`sia1:…`). Glavni ključ je v sistemskem sefu (Windows DPAPI, veriga ključev macOS, Linux Secret Service) ali, če ga ni, v datoteki s ključem, ki jo lahko berete samo vi (`master_key.json`). Dnevnik ključe, piškotke in kode samodejno skrije.
- **Nov računalnik ali račun (1.3.6):** *Nastavitve → Šifriranje in prenos → Ustvari paket za prenos*, izberite geslo, kopirajte podatkovno mapo in paket, nato na novem računalniku *Uvozi paket za prenos*.
- Datoteke `config.json` in posnetkov zaslona nastavitev ne delite z nikomer.

## Izbriši vse

Odstranite program, nato izbrišite `Documents/Steam Idle Automation` in mapo z glavnim ključem: Windows `%LOCALAPPDATA%\SteamIdleAutomation`, macOS `~/Library/Application Support/SteamIdleAutomation` (in vnos v verigi ključev `SteamIdleAutomation`), Linux `~/.config/SteamIdleAutomation`.

## Pogled v steam_cache.db (1.3.1)

`steam_cache.db` je običajna datoteka SQLite, zato jo odpre vsak pregledovalnik SQLite. Dobro deluje brezplačni [DB Browser for SQLite](https://sqlitebrowser.org):

1. Namestite DB Browser for SQLite in izberite *File → Open Database Read Only…*, nato `steam_cache.db` v svoji mapi predpomnilnika (*Nastavitve → Mapa predpomnilnika → Odpri*). Samo za branje je varno tudi, medtem ko program teče.
2. Zavihek *Browse Data*, tabela `docs`: `doc` je predpomnilnik (na primer `steam_catalog`), `key` vnos (pogosto AppID), `value` vnos kot JSON. Za iskanje tipkajte v vrstico s filtri nad stolpcem, na primer `steam_catalog` pod `doc` in `620` pod `key`.
3. Tabela `doc_info` pokaže, kdaj se je posamezni predpomnilnik nazadnje spremenil, tabela `meta` pa različico zapisa in čas zadnjega osveževanja vsakega predpomnilnika.
4. Zavihek *Execute SQL* odgovarja na vprašanja, na primer `SELECT key, value FROM docs WHERE doc='prices_cache' LIMIT 50;`.
5. Bi raje eno navadno datoteko? *Nastavitve → Upravljanje predpomnilnika → Izvozi kot JSON* izbrani predpomnilnik zapiše v `<cache folder>\export\<cache>.json`. Zbirke podatkov ne urejajte, medtem ko program teče.
