# Podaci i privatnost

## Gdje su moji podaci?

Zadano u **`Documents/Steam Idle Automation`** – zajedničko svim verzijama. *Postavke → Mapa s podacima* može prebaciti na: kraj programa (prijenosno), sustavnu mapu za podatke aplikacija ili bilo koju mapu po izboru. Postojeće se datoteke kopiraju, ništa se ne briše.

## Datoteke

| Datoteka | Sadržaj |
|---|---|
| `config.json` | sve postavke |
| `done.json` / `achievements_done.json` | gotove igre (pa možeš stati i nastaviti) |
| `claimed_free.json` | preuzeti i preskočeni besplatni paketi, brojač aktivacija |
| `free_cache.json`, `appdetails_cache.json`, `license_kinds_cache.json`, `store_tags_cache.json`, `prices_cache.json` | međuspremnici podataka iz Steam trgovine; `free_cache.json` i `appdetails_cache.json` spremaju se čitljivo, jedan unos po retku (0.9.5) |
| `steam_catalog.json` (1.1.9) | svi međuspremnici, u vlastitoj mapi (zadano `<data folder>\cache`, može se promijeniti u postavkama); novo u 1.1.9: `steam_catalog.json` = svaka aplikacija na Steamu s brojem postignuća |
| `steam_cache.db` (1.3.1) | svi međuspremnici u jednoj SQLite datoteci u mapi međuspremnika (katalog, provjera profila, pretraga Besplatnih paketa, pojedinosti iz trgovine, cijene, oznake, vrste licencija); gornji JSON međuspremnici preuzimaju se jednom i zatim brišu. *Postavke → upravljanje međuspremnikom*: osvježavanje, brisanje, izvoz kao JSON, samo memorija |
| `store_pictures.db` (2.1.4) | Slike igara (Steam, SteamGridDB) |
| `library_cache`, `family`, `wishlist_cache`, `inventory_cache`, `market_prices`, `trade_stock`, `mod_releases` / `steam_cache.db` (2.1.4) | Popis igara, Steam obitelj, popis želja, inventar, tržišne cijene, zaliha bota za razmjenu, najnovije verzije modova |
| `ping_history` / `steam_cache.db` (2.3.3) | Povijest odziva. Koliko je telefonu i računalu trebalo da odgovore jedno drugome. Pokazuje je telefonska aplikacija. Postoji samo ovdje, pa „Osvježi” ništa ne mijenja, a brisanje je konačno. |
| `net_history` / `steam_cache.db` (2.8.5) | Prekidi interneta: početak, kraj, trajanje i što je pokazala usporedba sa Steamom. Postoji samo ovdje, pa je brisanje konačno. |
| `store_pictures.db` (1.7.4) | Slike cijele Steam trgovine, samo ako su uključene |
| `family.json` (1.6.9) | Steam obitelj: članovi, dijeljene igre, zadnje igrano |
| `changelog_cache` / `steam_cache.db` (2.1.3) | Popis promjena, učitan s GitHuba |
| `steam_packages` / `steam_cache.db` (2.1.9) | Katalog paketa: svaki Steamov paket: naziv, cijena, sadržaj, i oni izvan trgovine. Osvježavanje pita za cijene i promjene i ništa ne briše. |
| `price_history` / `steam_cache.db` (2.3.8) | Povijest cijena: koliko su predmeti prije stajali i koliko je vrijedio tvoj inventar. Osvježavanje ih označava starima, a sljedeći pogled ponovno pita Steam; ništa se ne gubi. |
| `inventory_log` / `steam_cache.db` (2.4.0) | Povijest inventara: koliko je kojeg predmeta bilo i kada, s cijenama. Postoji samo ovdje, pa „Osvježi” ništa ne mijenja, a brisanje je konačno. |
| `market_catalog` / `steam_cache.db` (2.3.8) | Steam tržište: svaki predmet na Steam tržištu s cijenom i ponudama. Osvježavanje ponovno prolazi kroz tržište i ništa ne briše. |
| `market_history.db` (2.4.4) | Povijest cijena na tržištu: koliko je svaki predmet na Steam tržištu prije stajao, u vlastitoj datoteci (market_history.db). Osvježavanje nastavlja učitavati što nedostaje. |
| `card_swaps` / `steam_cache.db` (2.6.5) | Tvoj popis prijatelja i kolekcionarske kartice ljudi s kojima je napravljena usporedba. |
| `friend_hours` / `steam_cache.db` (3.1.2) | Tvoj popis prijatelja i sati tvojih prijatelja u njihovim igrama, kako ih Steam svima pokazuje. Imena i sati tvojih prijatelja tada idu s ovog računala na telefon, uvijek šifriranom vezom. Telefon od toga ništa ne sprema. (3.2.1) |
| `friend_achievements` / `steam_cache.db` (3.2.6) | Koliko postignuća tvoji prijatelji imaju u svojim igrama, kako ih Steam svima pokazuje. Imena tvojih prijatelja i njihova postignuća tada idu s ovog računala na telefon, uvijek šifriranom vezom. Steam ionako oboje pokazuje svima, a telefon od toga ništa ne sprema. |
| `ng_groups`, `ng_people` / `config.json` (3.6.7) | Tvoje spremljene grupe za večer igranja: naziv i SteamID-ovi prijatelja u njoj te tko je zadnji put bio označen. Što trgovina kaže o igri, čuva se nekoliko sati. Ostaje na ovom računalu. Imena tvojih prijatelja i koje igre imaju tada idu s ovog računala na telefon, uvijek šifriranom vezom. Steam ionako oboje pokazuje svima, a telefon od toga ništa ne sprema. |
| `purchases.json` (3.3.0) | Tvoje kupnje na Steamu: dan, naziv, cijena i broj transakcije te koja je igra odabrana za koji naziv. Bez podataka o plaćanju. Ostaje na ovom računalu. |
| `card_watch.json` (3.3.1) | Za svaki Steam račun: kad je Čuvar kartica zadnji put gledao, koje su igre još imale kartica i koje su zaustavljene ručno. Ostaje na ovom računalu. |
| `wish_prices.json` (3.3.3) | Za svaki Steam račun: tvoje željene cijene, najniže cijene igara s popisa želja i za koje ponude je stigla obavijest. Ostaje na ovom računalu. |
| `steam_level.json` (3.3.5) | Za svaki Steam račun: tvoja razina, tvoj XP dan po dan i koliko značaka imaš. Ostaje na ovom računalu. |
| `steam_check.json` (3.3.7) | Što je bilo sa svakim pitanjem Steamu, koliko je trajao odgovor, kad je zadnji put bilo u redu i za koji Steam račun. Nikad što u odgovorima piše. Ostaje na ovom računalu. |
| `shot_guard.json` (3.3.8) | Koje su snimke zaslona kopirane, pod kojim nazivima i mapa svake igre. Bez slika. Ostaje na ovom računalu. |
| `room_guard.json` (3.4.0) | Koji su diskovi prijavljeni kao gotovo puni i kada. Ostaje na ovom računalu. |
| `play_diary.json` (3.4.1) | Koje su igre stvarno igrane, od kada do kada. Ostaje na ovom računalu; upareni telefoni to mogu pogledati ako ne isključiš. |
| `trophies.json` (3.4.3) | Tvoja otključana postignuća s nazivima i koliko su rijetka, jedan popis po Steam računu. Ostaje na ovom računalu; upareni telefoni to mogu pogledati ako ne isključiš. |
| `shame_pile.json` (3.4.4) | Ručno postavljena stanja i koliko je gomila svaki dan bila visoka, po Steam računu. Ostaje na ovom računalu; upareni telefoni to mogu pogledati ako ne isključiš. |
| `gone_games.json` (3.4.7) | Što je Steamova trgovina zadnje rekla o svakoj tvojoj igri, otkad igre više nema i najnovije promjene, po Steam računu. Ostaje na ovom računalu; upareni telefoni mogu pogledati popis ako ne isključiš. |
| `addons.json` (3.4.9) | DLC-ovi tvojih igara, njihove zadnje poznate cijene, koje od njih imaš i koji su novi, po Steam računu. Ostaje na ovom računalu; upareni telefoni mogu pogledati popise ako ne isključiš. |
| `launch_options.json` (3.5.0) | Steamove opcije pokretanja kako ih je program zadnji put pročitao, što čeka na upis i promjene u zadnjih godinu dana, po Steam računu. Mapa `launch_backups` kraj toga sadrži kopije Steamove datoteke prije svakog upisa. Oboje može sadržavati lozinke ako su upisane u opciju pokretanja. Ostaju na ovom računalu. |
| `players_now.json` (3.5.2) | Koliko je ljudi igralo svaku tvoju igru: zadnji broj, najbolji broj svakog dana, najviši viđen i poruke o tome. Steam se pita samo za broj igre, nikad s tvojim računom. |
| `cloud_saves.json` (3.5.3) | Koje tvoje igre imaju datoteke u Steam Cloudu, koliko i kolike te koje su od njih kada kopirane. Same su kopije u mapi po tvojem izboru. Program pita Steamovu vlastitu stranicu s tvojom web-prijavom, i nitko drugi za to ne sazna. |
| `jotter.json` (3.5.5) | Tvoje bilješke o svakoj igri, tvoja ocjena, je li prikvačena i kad je zadnji put promijenjena. Za izbrisane bilješke ostaje samo vrijeme, da ih starija kopija ne vrati. Ništa od toga ne ide na Steam ni bilo kamo drugamo. |
| `other_shops.json` (3.5.6) | Igre drugih trgovina kako su zadnji put pročitane: naziv, trgovina, je li instalirana, tvoji sati ondje i za koja je podudaranja već stigla obavijest. Bez mapa i bez prijava. Ništa od toga ne ide na Steam, u trgovine ni bilo kamo drugamo. |
| `companions.json` (3.5.8) | Programi koje dodaš: naziv, datoteka, opcije pokretanja, mapa, igre i što se događa na kraju, uz povijest pokretanja i završetaka. Ostaje na ovom računalu; telefoni dobivaju samo nazive i stanja. |
| `mod_watch.json` (3.5.9) | Tvoji modovi iz Radionice: broj, naziv, igra, veličina, zadnja promjena, otkad je koji nestao i koji imaju kopiju. Ostaje na ovom računalu; Steam se pita samo s brojevima modova. Kopije leže u mapi po tvojem izboru. |
| `languages/` (3.6.0) | Jezici preuzeti naknadno. Program ih učitava s GitHuba. Ovamo možeš staviti i vlastite jezične datoteke, a ažuriranja ih ne diraju (3.6.5). |
| `downloads.json` (3.4.6) | Koje je igre Steam preuzeo, s veličinom, trajanjem i brzinom, godinu dana ako ne odabereš drukčije. Ostaje na ovom računalu; upareni telefoni to mogu pogledati ako ne isključiš. |
| `friend_status.json` (3.2.9) | Tvoj Steam status prije prolaza, za svaki Steam račun, da se vrati i nakon rušenja. Ostaje na ovom računalu. |
| `card_buy` / `steam_cache.db` (3.2.7) | Tvoje značke, kartice u njima i koliko one koje nedostaju stoje na tržištu. |
| `game_news` / `steam_cache.db` (3.2.4) | naslovi i prve riječi najnovijih objava o tvojim igrama. Kad se isprazni, sam se ponovno puni; oznake pročitanog i zvjezdice ostaju. |
| `market_watch.json` (2.6.1) | Popis za praćenje / alarm za cijene |
| `own_games.json` (1.7.2) | vlastite igre iz zadnjih minuta, da ih sljedeći program ne smatra drugim uređajem |
| `eta_stats.json` | što je procjena vremena naučila |
| `window_python.json` | gdje je prozor zadnji put bio (monitor, položaj, veličina, maksimizirano/cijeli zaslon) |
| `first_seen.json` | kad se igra prvi put pojavila (zaštita povrata novca) |
| `own_prices.json` | vlastite cijene (ciljna cijena po satu) |
| `own_times.json` (1.6.4) | vlastita vremena prelaska |
| `rank_hunter.json` (1.9.5) | izmjereno ukupno vrijeme igranja i zadnji odgovor Steam Laddera; tvoje mjesto pri svakom pogledu (2.9.2) |
| `free_watch.json`, `wishlist_alerts.json` | pamćenje čuvara i alarma za ponude |
| `release_calendar.json` (2.8.1) | datumi kalendara izlazaka, što je već javljeno, utišane igre |
| `news_marks.json` (3.2.4) | Novosti tvojih igara: koje su objave pročitane, igre sa zvjezdicom i skrivene igre |
| `perfect_games.json` (3.2.0) | igre na 100 % s brojem postignuća i koje su to izgubile |
| `free_live.json` (1.8.4) | nalazi uživo i besplatni paketi koji još nisu izašli (Steamov popis promjena) |
| `phone_push.json` (1.8.8) | push poruke koje još čekaju, današnji broj i vrijeme alarma o nedostupnosti |
| `morning_report.json` (1.9.6) | Slika tvoje biblioteke za jutarnje izvješće i zadnje izvješće |
| `messenger.json`, `messenger_post.json` (2.5.8) | Messenger: ključevi i razgovori ovog računala, šifrirani, i zapečaćena pisma koja još čekaju primatelja |
| `rgb_restore.json` (2.0.9) | Staro osvjetljenje računala, da se može vratiti; postoji samo dok njime upravlja program |
| `steam_login_profile/phone_login.json` (2.0.3) | Steam prijava telefonom: prijavu čuva šifriranu i sama je obnavlja |
| `keys_redeemed.json` | unovčeni ključevi, **zamaskirani** |
| `remote_tls_cert.pem`, `remote_tls_key.pem`, `remote_tls.json` | certifikat telefonskog daljinskog upravljača |
| `steam_idle.log` (+ dijelovi) | datoteka zapisnika |
| `self_destruct_….log` (2.6.6) | Način samouništenja: zapisnici rušenja, jedan po prolazu |
| `self_destruct_backup/` (2.6.6) | Način samouništenja: kopije postavki, popisa i baza podataka prije zadnja tri pokretanja |
| `accounts/` (1.5.9) | popisi i postavke računa koji se ne koriste, jedna mapa po računu, tajne šifrirane; `steam_backup/` drži sigurnosne kopije Steamovih postavki. Paket za prijenos sadrži samo podatke prijave računa koji se koristi |
| `version_backups/`, `version_back_*.json` (2.2.0) | Vraćanje na stariju verziju: kopija postavki i popisa prije vraćanja |
| `screenshots/` (1.6.3) | sigurnosne kopije izbrisanih snimki zaslona (`shots_backup_dir` mijenja mapu). Nazivi stavki iz Radionice traže se od Steama bez tvojeg računa i pamte |
| `control_….json` (1.5.5) | kako naredbeni redak pronalazi program koji radi (port i jednokratni ključ, čitljivo samo tebi, briše se kad program završi) |
| `savegames/`, `collections_backup/` | sigurnosne kopije, i one automatske (3.3.4) |
| `location.json` (po korisniku) | koja je mapa s podacima aktivna |

## Čitljive, poredane datoteke (1.1.7)

Sve JSON datoteke spremaju se čitljivo, jedan unos po retku, s unosima poredanima od A do Z i od 0 do beskonačnosti (AppID-ovi po vrijednosti: 9, 10, 100). Nov unos, na primjer upravo provjerena igra, stavlja se na svoje mjesto umjesto na kraj. Popisi kojima je redoslijed važan (pravila zbirki, rezultati pretrage, vremenski tijekovi) zadržavaju svoj redoslijed. Datoteka zapisnika ne mijenja se.

## Sigurno spremanje i oporavak (1.0.2)

- Svaka se datoteka najprije piše u privremenu datoteku jedinstvenog naziva, provjerava i tek tada zamjenjuje staru. Rušenje, nestanak struje ili pun disk ostavljaju prethodnu verziju netaknutom.
- Prije svakog spremanja zadnja se dobra verzija čuva kao `<file>.bak` (jedna kopija po datoteci). Ako je datoteka pri pokretanju oštećena, program je automatski vraća iz `.bak`, oštećenu čuva kao `<file>.corrupt` i to ti kaže.
- Ako spremanje ne uspije (pun disk, nema prava pisanja), vidiš jasnu poruku – nikad se ne prikazuje kao spremljeno.

## Što ide kamo

- Program razgovara **samo** sa Steamom (trgovina, zajednica, Web API) i – ako ih koristiš – s IsThereAnyDeal/SteamGridDB/SteamCardExchange/IGDB/ProtonDB/Steam Ladder i GitHubom (provjera ažuriranja).
- Ako za ažuriranja odabereš push (1.8.5), i s ntfy.sh: vidi tvoju IP adresu i verziju programa. Ništa drugo od programa ne dobiva.
- Bez telemetrije, bez računa kod nas, bez oblaka.
- Telefonski daljinski upravljač: telefon ↔ računalo izravno, šifrirano.
- Telefonski daljinski upravljač u pokretu (2.1.6, samo ako ga postaviš): zapečaćene poruke prolaze kroz tvoj vlastiti Cloudflare račun. Cloudflare vidi internetske adrese, vrijeme i veličinu, ali ne i sadržaj.
- Internet i IP adrese (2.8.5): pita Cloudflare s koje adrese dolazi ovo računalo, i to samo dok netko gleda pregled na računalu ili telefonu. Ništa se drugo ne šalje.
- Obavijesti – izravno iz telefonske aplikacije (2.3.7): obavijesti su po želji. Aplikacija sama pita tvoje računalo ima li novosti. Samo ako u vlastiti Cloudflare sandučić staviš Appleov push ključ, sandučić čuva push adresu tog iPhonea, a Apple dostavlja kratku općenitu poruku; nazivi igara nisu u njoj. Zasebna aplikacija ntfy drugi je put, s vlastitim pravilima.
- Messenger (2.5.8): svaka se poruka pečati na uređaju koji šalje i otvara samo na onima koji primaju (HPKE s X25519 i AES-256, potpisano s Ed25519). Ne može je pročitati ni Cloudflare ni, između dva telefona, računalo u sredini. Računalo vidi tko kome piše i kada te otprilike koliko. Cloudflare vidi samo da nešto prolazi.
- Postavke programa na telefonu (2.9.8): **I dalje samo na računalu:** tablice, prijave, gumbi, dizajn i nekoliko stvari zbog kojih bi pristup mogao ostati zaključan. Lozinke i ključevi nikad ne putuju, telefon vidi samo je li koji spremljen. Ostalo slijedi korak po korak.
- Messenger (2.9.5): uz iste postavke na svim uređajima oni koji sudjeluju javljaju jedni drugima svoje postavke, zapečaćene kao svaka poruka. Nitko ne sudjeluje bez „da” na samom uređaju. Tko sudjeluje, može mijenjati postavke i ostalima, na primjer kad se stare poruke brišu.
- Novosti na Discord, Telegram, Home Assistant ili vlastitu adresu (2.6.0, samo ako to postaviš): poruka onamo ide izravno s tvojeg računala. Discord i Telegram mogu je pročitati i vide tvoju IP adresu. Nazivi igara mogu se izostaviti.
- Besplatne igre na Epicu, GOG-u i Prime Gamingu (2.6.4, može se isključiti): aplikacija čita javne stranice Epica, GOG-a i Amazona, bez prijave i bez kolačića. Trgovine vide tvoju IP adresu; Epic i GOG dobivaju i dva slova tvoje zemlje.
- Steam Replay (2.6.8, može se isključiti): kad otvoriš godišnji pregled, aplikacija od Steama traži tvoj Replay, s tvojom Steam prijavom ili tvojim Web API ključem. Upit ide samo Steamu, a od odgovora se ništa ne sprema.
- Učitavanje fonta (3.6.1): program preuzima datoteku od Googlea (fonts.gstatic.com, a fonts.google.com ako je premještena) samo kad pritisneš „Preuzmi”. Google tada vidi tvoju IP adresu i o kojem je fontu riječ. Bez tog klika nikoga se ne pita.

## Tajne

- **Steam lozinka:** nikad ne treba, nikad se ne sprema.
- **Sve ostale tajne** (API ključ, uparivanje telefona, AI ključ, ključ za IsThereAnyDeal/SteamGridDB, zapamćena Steam prijava): u `config.json`, šifrirano s AES-256-GCM (`sia1:…`). Glavni ključ živi u trezoru sustava (Windows DPAPI, privjesak ključeva na macOS-u, Linux Secret Service) ili, ako ga nema, u datoteci ključa koju možeš čitati samo ti (`master_key.json`). Zapisnik automatski skriva ključeve, kolačiće i kodove.
- **Novo računalo ili račun (1.3.6):** *Postavke → Šifriranje i prijenos → Napravi paket za prijenos…*, odaberi lozinku, kopiraj mapu s podacima i paket, zatim *Uvezi paket za prijenos…* na novom računalu.
- Ne dijeli `config.json` ni snimke zaslona postavki.

## Brisanje svega

Deinstaliraj program, zatim izbriši `Documents/Steam Idle Automation` i mapu glavnog ključa: Windows `%LOCALAPPDATA%\SteamIdleAutomation`, macOS `~/Library/Application Support/SteamIdleAutomation` (i unos `SteamIdleAutomation` u privjesku ključeva), Linux `~/.config/SteamIdleAutomation`.

## Pogled u steam_cache.db (1.3.1)

`steam_cache.db` je obična SQLite datoteka, pa je može otvoriti svaki SQLite preglednik. Dobro radi besplatni [DB Browser for SQLite](https://sqlitebrowser.org):

1. Instaliraj DB Browser for SQLite i odaberi *File → Open Database Read Only…*, zatim `steam_cache.db` u mapi međuspremnika (*Postavke → Mapa međuspremnika → Otvori*). Samo čitanje je sigurno i dok aplikacija radi.
2. Kartica *Browse Data*, tablica `docs`: `doc` je međuspremnik (na primjer `steam_catalog`), `key` unos (često AppID), `value` unos kao JSON. Za pretragu piši u redak filtra iznad stupca, na primjer `steam_catalog` pod `doc` i `620` pod `key`.
3. Tablica `doc_info` pokazuje kad se koji međuspremnik zadnji put promijenio, a tablica `meta` verziju oblika i vrijeme zadnjeg osvježavanja svakog međuspremnika.
4. Kartica *Execute SQL* odgovara na pitanja, na primjer `SELECT key, value FROM docs WHERE doc='prices_cache' LIMIT 50;`.
5. Radije jedna obična datoteka? *Postavke → upravljanje međuspremnikom → Izvezi kao JSON …* zapisuje odabrani međuspremnik u `<cache folder>\export\<cache>.json`. Bazu ne uređuj dok aplikacija radi.
