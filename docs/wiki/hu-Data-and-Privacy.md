# Adatok és adatvédelem

## Hol vannak az adataim?

Alapból itt: **`Documents/Steam Idle Automation`**, minden verzió közösen használja. A *Beállítások → Adatmappa* alatt átválthatsz: a program mellé (hordozható), a rendszer alkalmazásadat-mappájába vagy bármely választott mappába. A meglévő fájlok átmásolódnak, semmi sem törlődik.

## Fájlok

| Fájl | Tartalom |
|---|---|
| `config.json` | minden beállítás |
| `done.json` / `achievements_done.json` | befejezett játékok (így leállíthatod és folytathatod) |
| `claimed_free.json` | begyűjtött és kihagyott ingyenes csomagok, aktiválásszámláló |
| `free_cache.json`, `appdetails_cache.json`, `license_kinds_cache.json`, `store_tags_cache.json`, `prices_cache.json` | a Steam áruházi adatainak gyorsítótárai; a `free_cache.json` és az `appdetails_cache.json` olvashatóan, soronként egy bejegyzéssel mentődik (0.9.5) |
| `steam_catalog.json` (1.1.9) | minden gyorsítótár a saját mappájában (alapból `<data folder>\cache`, a beállításokban módosítható); újdonság az 1.1.9-ben: `steam_catalog.json` = a Steam minden alkalmazása a teljesítményszámával |
| `steam_cache.db` (1.3.1) | minden gyorsítótár egyetlen SQLite-fájlban a gyorsítótár mappájában (katalógus, profilellenőrzés, Free Packages-keresés, áruházi adatok, árak, címkék, licencfajták); a fenti JSON-gyorsítótárakat egyszer átveszi, aztán törli. A *Beállítások* gyorsítótár-kezelőjében: frissítés, törlés, exportálás JSON-ba, csak a memóriában |
| `store_pictures.db` (2.1.4) | Játékképek (Steam, SteamGridDB) |
| `library_cache`, `family`, `wishlist_cache`, `inventory_cache`, `market_prices`, `trade_stock`, `mod_releases` / `steam_cache.db` (2.1.4) | Játéklista, Steam-család, kívánságlista, raktár, piaci árak, a cserebot készlete, a modok legújabb verziói |
| `ping_history` / `steam_cache.db` (2.3.3) | Pingelőzmények. Mennyi ideig tartott, amíg a telefon és a PC válaszolt egymásnak. A telefonos alkalmazás mutatja. Csak itt létezik, ezért a frissítés semmit sem változtat rajta, a törlése pedig végleges. |
| `net_history` / `steam_cache.db` (2.8.5) | Internetkimaradások: kezdet, vég, hossz, és mit talált a Steammel való összevetés. Csak itt létezik, ezért a törlése végleges. |
| `store_pictures.db` (1.7.4) | Az egész Steam áruház képei, csak ha bekapcsoltad |
| `family.json` (1.6.9) | Steam-család: tagok, megosztott játékok, mikor játszottak utoljára |
| `changelog_cache` / `steam_cache.db` (2.1.3) | A GitHubról letöltött változásnapló |
| `steam_packages` / `steam_cache.db` (2.1.9) | Csomagkatalógus: a Steam minden csomagja: név, ár, tartalom, az áruházon kívüliek is. A frissítés árakat és változásokat kérdez le, és semmit sem töröl. |
| `price_history` / `steam_cache.db` (2.3.8) | Ártörténetek: mennyibe kerültek régen a tárgyak, és mennyit ért a raktárad. A frissítés elavultnak jelöli őket, a következő megnézéskor újra megkérdezi a Steamet; semmi sem vész el. |
| `inventory_log` / `steam_cache.db` (2.4.0) | A raktár előzményei: melyik tárgyból mikor hány volt, árakkal. Csak itt létezik, ezért a frissítés semmit sem változtat rajta, a törlése pedig végleges. |
| `market_catalog` / `steam_cache.db` (2.3.8) | Steam Piac: a Steam Piac minden tárgya árral és hirdetésekkel. A frissítés újra végigmegy a piacon, és semmit sem töröl. |
| `market_history.db` (2.4.4) | A piac ártörténetei: mennyibe került régen a Steam Piac minden tárgya, saját fájlban (market_history.db). A frissítés folytatja a hiányzók betöltését. |
| `card_swaps` / `steam_cache.db` (2.6.5) | A barátlistád és azoknak a játékkártyái, akikkel összevetetted magad. |
| `friend_hours` / `steam_cache.db` (3.1.2) | A barátlistád és a barátaid órái a játékaikban, ahogy a Steam mindenkinek mutatja. Ilyenkor a barátaid neve és órái erről a PC-ről a telefonra kerülnek, mindig a titkosított vonalon. A telefon semmit sem tárol belőlük. (3.2.1) |
| `friend_achievements` / `steam_cache.db` (3.2.6) | Hány teljesítményük van a barátaidnak a játékaikban, ahogy a Steam mindenkinek mutatja. Ilyenkor a barátaid neve és teljesítményei erről a PC-ről a telefonra kerülnek, mindig a titkosított vonalon. A Steam mindkettőt úgyis mindenkinek megmutatja, a telefon pedig semmit sem tárol belőlük. |
| `ng_groups`, `ng_people` / `config.json` (3.6.7) | A játékestéhez mentett csoportjaid: egy név és a benne lévő barátok SteamID-i, és kik voltak legutóbb kipipálva. Amit az áruház egy játékról mond, azt néhány óráig megőrzi. Ezen a PC-n marad. Ilyenkor a barátaid neve, és hogy mely játékaik vannak, erről a PC-ről a telefonra kerül, mindig a titkosított vonalon. A Steam mindkettőt úgyis mindenkinek megmutatja, a telefon pedig semmit sem tárol belőlük. |
| `purchases.json` (3.3.0) | A Steam-vásárlásaid: nap, név, ár és a tranzakció száma, és hogy egy névhez melyik játékot választottad. Fizetési adatok nincsenek benne. Ezen a PC-n marad. |
| `card_watch.json` (3.3.1) | Steam-fiókonként: mikor nézett körül utoljára a kártyafigyelő, mely játékokban maradt még kártya, és melyeket állítottad le kézzel. Ezen a PC-n marad. |
| `wish_prices.json` (3.3.3) | Steam-fiókonként: a kívánt áraid, a kívánságlistád játékainak legalacsonyabb árai, és mely akciókról kaptál már üzenetet. Ezen a PC-n marad. |
| `steam_level.json` (3.3.5) | Steam-fiókonként: a szinted, az XP-d napról napra, és hány kitűződ van. Ezen a PC-n marad. |
| `steam_check.json` (3.3.7) | Mi lett az egyes, Steamhez intézett kérdésekkel, mennyi ideig tartott a válasz, mikor volt utoljára rendben, és melyik Steam-fiókhoz tartozott. Az soha, hogy mi áll a válaszokban. Ezen a PC-n marad. |
| `shot_guard.json` (3.3.8) | Mely képernyőképek lettek átmásolva, milyen néven, és az egyes játékok mappája. Képek nincsenek benne. Ezen a PC-n marad. |
| `room_guard.json` (3.4.0) | Mely meghajtókról és mikor jelezte, hogy majdnem megteltek. Ezen a PC-n marad. |
| `play_diary.json` (3.4.1) | Mely játékokkal játszottál te magad, mettől meddig. Ezen a PC-n marad; a párosított telefonok megnézhetik, hacsak ki nem kapcsolod. |
| `trophies.json` (3.4.3) | A feloldott teljesítményeid a nevükkel és a ritkaságukkal, Steam-fiókonként egy lista. Ezen a PC-n marad; a párosított telefonok megnézhetik, hacsak ki nem kapcsolod. |
| `shame_pile.json` (3.4.4) | A kézzel beállított állapotok, és hogy milyen magas volt a kupac az egyes napokon, Steam-fiókonként. Ezen a PC-n marad; a párosított telefonok megnézhetik, hacsak ki nem kapcsolod. |
| `gone_games.json` (3.4.7) | Mit mondott utoljára a Steam áruháza az egyes játékaidról, mióta tűnt el egy játék, és a legutóbbi változások, Steam-fiókonként. Ezen a PC-n marad; a párosított telefonok megnézhetik a listát, hacsak ki nem kapcsolod. |
| `addons.json` (3.4.9) | A játékaid DLC-i, az utolsó ismert áraik, melyek vannak meg, és melyek újak, Steam-fiókonként. Ezen a PC-n marad; a párosított telefonok megnézhetik a listákat, hacsak ki nem kapcsolod. |
| `launch_options.json` (3.5.0) | A Steam indítási opciói, ahogy a program legutóbb olvasta őket, mi vár írásra, és az elmúlt év változásai, Steam-fiókonként. A mellette lévő `launch_backups` mappa a Steam fájljának minden írás előtti másolatait tartja. Mindkettőben lehetnek jelszavak, ha egy indítási opcióba írtál ilyet. Ezen a PC-n maradnak. |
| `players_now.json` (3.5.2) | Hányan játszottak az egyes játékaiddal: az utolsó szám, minden nap legjobb száma, a valaha látott legmagasabb és a hozzájuk tartozó üzenetek. A Steamet csak egy játék számával kérdezi, a fiókoddal soha. |
| `cloud_saves.json` (3.5.3) | Mely játékaidnak vannak fájljai a Steam-felhőben, hány és mekkora, és melyikről mikor készült másolat. Maguk a másolatok az általad választott mappában vannak. A program a Steam saját oldalát kérdezi a webes bejelentkezéseddel, és senki más nem tud meg róla semmit. |
| `jotter.json` (3.5.5) | Amit az egyes játékokról írtál, az értékelésed, hogy ki van-e tűzve, és mikor módosítottad utoljára. A törölt jegyzetekből csak az időpont marad, hogy egy régebbi másolat ne hozza vissza őket. Ebből semmi sem kerül a Steamhez vagy máshová. |
| `other_shops.json` (3.5.6) | A többi áruház játékai, ahogy legutóbb olvasta őket: név, áruház, telepítve van-e, az ottani óráid, és mely egyezésekről kaptál már üzenetet. Mappák és bejelentkezések nincsenek benne. Ebből semmi sem kerül a Steamhez, az áruházakhoz vagy máshová. |
| `companions.json` (3.5.8) | Az általad hozzáadott programok: név, fájl, indítási opciók, mappa, játékok, és mi történjen a végén, meg az indítások és befejezések előzményei. Ezen a PC-n marad; a telefonok csak neveket és állapotokat kapnak. |
| `mod_watch.json` (3.5.9) | A Műhely-modjaid: szám, név, játék, méret, utolsó változás, mióta tűnt el valamelyik, és melyikről van másolat. Ezen a PC-n marad; a Steamet csak a modok számaival kérdezi. A másolatok az általad választott mappában vannak. |
| `languages/` (3.6.0) | A később letöltött nyelvek. A program a GitHubról tölti le őket. Saját nyelvi fájlokat is tehetsz ide, a frissítések nem nyúlnak hozzájuk (3.6.5). |
| `downloads.json` (3.4.6) | Mely játékokat töltötte le a Steam, mérettel, időtartammal és sebességgel, egy évig, hacsak mást nem választasz. Ezen a PC-n marad; a párosított telefonok megnézhetik, hacsak ki nem kapcsolod. |
| `friend_status.json` (3.2.9) | A futás előtti Steam-állapotod, Steam-fiókonként, hogy összeomlás után is visszatérjen. Ezen a PC-n marad. |
| `card_buy` / `steam_cache.db` (3.2.7) | A kitűzőid, a bennük lévő kártyák, és hogy a hiányzók mennyibe kerülnek a piacon. |
| `game_news` / `steam_cache.db` (3.2.4) | a játékaidról szóló legújabb bejegyzések címe és első szavai. Ha kiürül, magától újra megtelik; az olvasottság és a csillagok maradnak. |
| `market_watch.json` (2.6.1) | Figyelőlista / Árriasztó |
| `own_games.json` (1.7.2) | a saját játékaid az utolsó percekből, hogy a következő program ne higgye őket másik eszköznek |
| `eta_stats.json` | amit az időbecslés megtanult |
| `window_python.json` | hol volt legutóbb az ablak (monitor, hely, méret, teljes méret/teljes képernyő) |
| `first_seen.json` | mikor jelent meg először egy játék (visszatérítési védelem) |
| `own_prices.json` | a saját áraid (ár/óra szerinti cél) |
| `own_times.json` (1.6.4) | a saját végigjátszási időid |
| `rank_hunter.json` (1.9.5) | a mért összes játékidő és a Steam Ladder utolsó válasza; a helyezésed minden megnézéskor (2.9.2) |
| `free_watch.json`, `wishlist_alerts.json` | a figyelő és az akcióriasztó emlékezete |
| `release_calendar.json` (2.8.1) | a megjelenési naptár dátumai, mit jelzett már, elnémított játékok |
| `news_marks.json` (3.2.4) | Hírek a játékaidról: mely bejegyzéseket olvastad, csillagozott és elrejtett játékok |
| `perfect_games.json` (3.2.0) | 100%-os játékok a teljesítményeik számával, és melyek vesztették el |
| `free_live.json` (1.8.4) | élő találatok és még meg nem jelent ingyenes csomagok (a Steam változáslistája) |
| `phone_push.json` (1.8.8) | még várakozó push üzenetek, a mai szám és a leszakadási riasztás ideje |
| `morning_report.json` (1.9.6) | A könyvtárad állása a jóreggelt-jelentéshez, és a legutóbbi jelentés |
| `messenger.json`, `messenger_post.json` (2.5.8) | Üzenetküldő: ennek a PC-nek a kulcsai és beszélgetései, titkosítva, és lezárt levelek, amelyek még az olvasójukra várnak |
| `rgb_restore.json` (2.0.9) | A PC régi világítása, hogy vissza tudjon jönni; csak addig van itt, amíg a program irányítja |
| `steam_login_profile/phone_login.json` (2.0.3) | Steam-bejelentkezés a telefonnal: a bejelentkezés titkosított megőrzése és megújítása magától |
| `keys_redeemed.json` | beváltott kulcsok, **kitakarva** |
| `remote_tls_cert.pem`, `remote_tls_key.pem`, `remote_tls.json` | a telefonos távirányító tanúsítványa |
| `steam_idle.log` (+ részei) | naplófájl |
| `self_destruct_….log` (2.6.6) | Önmegsemmisítő mód: összeomlási naplók, futásonként egy |
| `self_destruct_backup/` (2.6.6) | Önmegsemmisítő mód: a beállítások, listák és adatbázisok másolatai az utolsó három indítás előttről |
| `accounts/` (1.5.9) | az éppen nem használt fiókok listái és beállításai, fiókonként egy mappában, a titkok titkosítva; a `steam_backup/` tartalmazza a Steam-beállítások biztonsági mentéseit. A költöztető csomag csak a használatban lévő fiók bejelentkezési adatait tartalmazza |
| `version_backups/`, `version_back_*.json` (2.2.0) | Visszaváltás: a beállítások és listák másolata egy visszaváltás előtt |
| `screenshots/` (1.6.3) | törölt képernyőképek biztonsági mentései (a `shots_backup_dir` módosítja a mappát). A Műhely elemeinek nevét a fiókod nélkül kérdezi le a Steamtől, és gyorsítótárba teszi |
| `control_….json` (1.5.5) | hogyan találja meg a parancssor a futó programot (port és egyszeri kulcs, csak te olvashatod, a program végén törlődik) |
| `savegames/`, `collections_backup/` | biztonsági mentések, az automatikusak is (3.3.4) |
| `location.json` (felhasználónként) | melyik adatmappa az aktív |

## Olvasható, rendezett fájlok (1.1.7)

Minden JSON-fájl olvashatóan, soronként egy bejegyzéssel mentődik, a bejegyzések A-tól Z-ig és 0-tól végtelenig rendezve (az AppID-k érték szerint: 9, 10, 100). Egy új bejegyzés, például egy újonnan ellenőrzött játék, a helyére kerül, nem a végére. Azok a listák, amelyeknek számít a sorrendje (gyűjteményszabályok, keresési eredmények, idővonalak), megtartják. A naplófájl nem változik.

## Biztonságos mentés és helyreállítás (1.0.2)

- Minden fájl előbb egy egyedi nevű ideiglenes fájlba íródik, a program ellenőrzi, és csak azután cseréli ki a régit. Összeomlás, áramszünet vagy megtelt lemez esetén az előző változat érintetlen marad.
- Minden mentés előtt az utolsó jó változat `<file>.bak` néven megmarad (fájlonként egy másolat). Ha egy fájl induláskor sérült, a program magától helyreállítja a `.bak` fájlból, a sérültet `<file>.corrupt` néven megőrzi, és szól róla.
- Ha egy mentés nem sikerül (megtelt lemez, nincs írási jog), egyértelmű üzenetet látsz; soha nem tűnik úgy, mintha mentve lenne.

## Mi hová kerül

- A program **csak** a Steammel beszél (áruház, közösség, webes API), és ha használod, az IsThereAnyDeal/SteamGridDB/SteamCardExchange/IGDB/ProtonDB/Steam Ladder szolgáltatással és a GitHubbal (frissítéskeresés).
- Ha a frissítésekhez a push értesítést választod (1.8.5), az ntfy.sh szolgáltatással is: látja az IP-címedet és a program verzióját. Mást nem kap a programtól.
- Nincs telemetria, nincs nálunk fiók, nincs felhő.
- Telefonos távirányító: telefon ↔ PC közvetlenül, titkosítva.
- Telefonos távirányító útközben (2.1.6, csak ha beállítod): lezárt üzenetek haladnak át a saját Cloudflare-fiókodon. A Cloudflare internetes címeket, időpontot és méretet lát, a tartalmat nem.
- Internet- és IP-címek (2.8.5): megkérdezi a Cloudflare-től, milyen címről jön ez a PC, és csak addig, amíg valaki az áttekintést nézi a PC-n vagy a telefonon. Mást nem küld.
- Értesítések egyenesen a telefonos alkalmazásból (2.3.7): az értesítések nem kötelezőek. Az alkalmazás maga kérdezi meg a PC-det, van-e újdonság. Csak ha Apple push-kulcsot teszel a saját Cloudflare-postafiókodba, akkor őrzi meg az a postafiók ennek az iPhone-nak a push-címét, és az Apple egy rövid, általános üzenetet kézbesít; játéknevek nincsenek benne. A különálló ntfy alkalmazás egy másik út, saját szabályokkal.
- Üzenetküldő (2.5.8): minden üzenetet a küldő eszköz pecsétel le, és csak a fogadó eszközökön nyílik ki (HPKE, X25519 és AES-256, Ed25519 aláírással). Sem a Cloudflare nem tudja elolvasni, sem két telefon között a középen lévő PC. A PC látja, ki kinek és mikor ír, és nagyjából mennyit. A Cloudflare csak azt látja, hogy valami elhalad.
- A program beállításai a telefonon (2.9.8): **továbbra is csak a PC-n:** táblázatok, bejelentkezések, gombok, a dizájn és néhány dolog, amellyel kizárhatnád magad. Jelszavak és kulcsok soha nem utaznak, a telefon csak azt látja, hogy van-e tárolva ilyen. Lépésről lépésre további beállítások következnek.
- Üzenetküldő (2.9.5): ha minden eszközön azonosak a beállítások, a részt vevők megmondják egymásnak a beállításaikat, lepecsételve, mint minden üzenetet. Senki sem vesz részt magán az eszközön adott igen nélkül. Aki részt vesz, a többieknek is módosíthat beállításokat, például hogy mikor törlődjenek a régi üzenetek.
- Hírek a Discordra, a Telegramra, a Home Assistantnek vagy a saját címedre (2.6.0, csak ha beállítod): az üzenet közvetlenül a PC-dről megy oda. A Discord és a Telegram el tudja olvasni, és látja az IP-címedet. A játéknevek kihagyhatók.
- Ingyenes játékok az Epicnél, a GOG-nál és a Prime Gamingnél (2.6.4, kikapcsolható): az alkalmazás az Epic, a GOG és az Amazon nyilvános oldalait olvassa, bejelentkezés és sütik nélkül. Az áruházak látják az IP-címedet; az Epic és a GOG az országod két betűjét is megkapja.
- Steam Visszajátszás (2.6.8, kikapcsolható): amikor megnyitod az évvisszatekintőt, az alkalmazás lekéri a Steamtől a Visszajátszásodat, a Steam-bejelentkezéseddel vagy a webes API-kulcsoddal. A kérés csak a Steamhez megy, és a válaszból semmi sem mentődik.
- Betűtípus letöltése (3.6.1): a program csak akkor kéri le a fájlt a Google-től (fonts.gstatic.com, és fonts.google.com, ha elköltözött), ha megnyomod a „Letöltés” gombot. A Google ekkor látja az IP-címedet, és hogy melyik betűtípusról van szó. E kattintás nélkül senkit sem kérdez meg.

## Titkok

- **Steam-jelszó:** soha nem kell, soha nem tárolja.
- **Minden más titok** (API-kulcs, telefonpárosítás, MI-kulcs, IsThereAnyDeal/SteamGridDB-kulcs, megjegyzett Steam-bejelentkezés): a `config.json` fájlban, AES-256-GCM titkosítással (`sia1:…`). A mesterkulcs a rendszer széfjében van (Windows DPAPI, macOS-kulcskarika, Linux Secret Service), vagy ha ilyen nincs, egy csak általad olvasható kulcsfájlban (`master_key.json`). A napló magától elrejti a kulcsokat, sütiket és kódokat.
- **Új PC vagy fiók (1.3.6):** *Beállítások → Titkosítás és költözés → Költöztető csomag készítése…*, válassz jelszót, másold át az adatmappát és a csomagot, aztán az új PC-n: *Költöztető csomag importálása…*.
- Ne add tovább a `config.json` fájlt és a beállítások képernyőképeit.

## Minden törlése

Távolítsd el a programot, aztán töröld a `Documents/Steam Idle Automation` mappát és a mesterkulcs mappáját: Windows `%LOCALAPPDATA%\SteamIdleAutomation`, macOS `~/Library/Application Support/SteamIdleAutomation` (és a kulcskarika `SteamIdleAutomation` bejegyzését), Linux `~/.config/SteamIdleAutomation`.

## Betekintés a steam_cache.db fájlba (1.3.1)

A `steam_cache.db` egy szokásos SQLite-fájl, így bármely SQLite-nézegető meg tudja nyitni. Az ingyenes [DB Browser for SQLite](https://sqlitebrowser.org) jól beválik:

1. Telepítsd a DB Browser for SQLite programot, válaszd a *File → Open Database Read Only…* pontot, majd a `steam_cache.db` fájlt a gyorsítótár mappájából (a *Beállítások* alatt: *A gyorsítótár mappája*, megnyitás). Csak olvasásra akkor is biztonságos, ha az alkalmazás fut.
2. A *Browse Data* lap `docs` táblája: a `doc` a gyorsítótár (például `steam_catalog`), a `key` a bejegyzés (gyakran egy AppID), a `value` a bejegyzés JSON-ként. Kereséshez írj az oszlop fölötti szűrősorba, például `steam_catalog` a `doc` és `620` a `key` alá.
3. A `doc_info` tábla mutatja, mikor változtak utoljára az egyes gyorsítótárak, a `meta` tábla a formátum verzióját és az egyes gyorsítótárak utolsó frissítésének idejét.
4. Az *Execute SQL* lap kérdésekre válaszol, például `SELECT key, value FROM docs WHERE doc='prices_cache' LIMIT 50;`.
5. Inkább egyetlen egyszerű fájlt szeretnél? A *Beállítások* gyorsítótár-kezelőjében az *Exportálás JSON-ként* a kiválasztott gyorsítótárat a `<cache folder>\export\<cache>.json` fájlba írja. Ne szerkeszd az adatbázist, amíg az alkalmazás fut.
