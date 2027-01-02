# Údaje a súkromie

## Kde sú moje údaje?

Predvolene v **`Documents/Steam Idle Automation`** – spoločne pre všetky verzie. *Nastavenia → Priečinok s údajmi* vie prepnúť na: vedľa programu (prenosné), systémový priečinok pre údaje aplikácií alebo ľubovoľný priečinok. Existujúce súbory sa skopírujú, nič sa nemaže.

## Súbory

| Súbor | Obsah |
|---|---|
| `config.json` | všetky nastavenia |
| `done.json` / `achievements_done.json` | dokončené hry (aby ste mohli zastaviť a pokračovať) |
| `claimed_free.json` | získané a preskočené bezplatné balíky, počítadlo aktivácií |
| `free_cache.json`, `appdetails_cache.json`, `license_kinds_cache.json`, `store_tags_cache.json`, `prices_cache.json` | vyrovnávacie pamäte s údajmi z obchodu Steam; `free_cache.json` a `appdetails_cache.json` sa ukladajú čitateľne, jedna položka na riadok (0.9.5) |
| `steam_catalog.json` (1.1.9) | všetky vyrovnávacie pamäte vo vlastnom priečinku (predvolene `<data folder>\cache`, dá sa zmeniť v nastaveniach); nové v 1.1.9: `steam_catalog.json` = každá aplikácia na Steame s počtom achievementov |
| `steam_cache.db` (1.3.1) | každá vyrovnávacia pamäť v jednom súbore SQLite v priečinku vyrovnávacích pamätí (katalóg, kontrola profilu, hľadanie bezplatných balíkov, údaje z obchodu, ceny, značky, druhy licencií); staršie súbory JSON sa raz prevezmú a potom zmažú. *Nastavenia → Správa vyrovnávacej pamäte*: obnoviť, zmazať, exportovať ako JSON, držať len v pamäti |
| `store_pictures.db` (2.1.4) | Obrázky hier (Steam, SteamGridDB) |
| `library_cache`, `family`, `wishlist_cache`, `inventory_cache`, `market_prices`, `trade_stock`, `mod_releases` / `steam_cache.db` (2.1.4) | Zoznam hier, Rodina Steam, Zoznam želaní, Inventár, Trhové ceny, Sklad výmenného bota, Najnovšie verzie modov |
| `ping_history` / `steam_cache.db` (2.3.3) | História pingu. Ako dlho telefónu a PC trvalo, kým si odpovedali. Ukazuje to aplikácia v telefóne. Existuje to len tu, takže „Obnoviť“ nič nezmení a zmazanie je konečné. |
| `net_history` / `steam_cache.db` (2.8.5) | Výpadky internetu: začiatok, koniec, dĺžka a čo zistilo porovnanie so Steamom. Existuje to len tu, takže zmazanie je konečné. |
| `store_pictures.db` (1.7.4) | Obrázky z celého obchodu Steam, len ak ste ich zapli |
| `family.json` (1.6.9) | Rodina Steam: členovia, zdieľané hry, naposledy hrané |
| `changelog_cache` / `steam_cache.db` (2.1.3) | Zoznam zmien, načítaný z GitHubu |
| `steam_packages` / `steam_cache.db` (2.1.9) | Katalóg balíkov: každý balík na Steame: názov, cena, obsah, aj tie mimo obchodu. Obnovenie zisťuje ceny a zmeny a nič nemaže. |
| `price_history` / `steam_cache.db` (2.3.8) | Histórie cien: koľko predmety kedysi stáli a akú hodnotu mal váš inventár. Obnovenie ich označí ako staré, pri ďalšom pohľade sa Steamu opýta znova; nič sa nestratí. |
| `inventory_log` / `steam_cache.db` (2.4.0) | História inventára: Koľko kusov každého predmetu ste mali a kedy, aj s cenami. Existuje len tu, takže „Obnoviť“ nič nezmení a zmazanie je konečné. |
| `market_catalog` / `steam_cache.db` (2.3.8) | Trh Steam: každý predmet na trhu Steam s cenou a ponukami. Obnovenie prejde trh znova a nič nemaže. |
| `market_history.db` (2.4.4) | Histórie cien trhu: Koľko kedysi stál každý predmet na trhu Steam, vo vlastnom súbore (market_history.db). Obnovenie pokračuje v načítavaní toho, čo chýba. |
| `card_swaps` / `steam_cache.db` (2.6.5) | Váš zoznam priateľov a zberateľské karty ľudí, s ktorými ste porovnávali. |
| `friend_hours` / `steam_cache.db` (3.1.2) | Zoznam vašich priateľov a hodiny vašich priateľov v ich hrách, ako ich Steam ukazuje každému. Mená a hodiny vašich priateľov potom idú z tohto PC do telefónu, vždy šifrovaným spojením. Telefón si z toho nič neukladá. (3.2.1) |
| `friend_achievements` / `steam_cache.db` (3.2.6) | Koľko achievementov majú vaši priatelia vo svojich hrách, ako ich Steam ukazuje každému. Mená vašich priateľov a ich achievementy potom idú z tohto PC do telefónu, vždy šifrovaným spojením. Steam oboje aj tak ukazuje každému a telefón si z toho nič neukladá. |
| `ng_groups`, `ng_people` / `config.json` (3.6.7) | Vaše uložené skupiny na herný večer: názov a SteamID priateľov v nich a kto bol naposledy zaškrtnutý. Čo o hre hovorí obchod, sa uchová pár hodín. Zostáva to na tomto PC. Mená vašich priateľov a to, ktoré hry majú, potom idú z tohto PC do telefónu, vždy šifrovaným spojením. Steam oboje aj tak ukazuje každému a telefón si z toho nič neukladá. |
| `purchases.json` (3.3.0) | Vaše nákupy na Steame: deň, názov, cena a číslo transakcie a ktorú hru ste k názvu vybrali. Žiadne platobné údaje. Zostáva to na tomto PC. |
| `card_watch.json` (3.3.1) | Pre každý účet Steam: kedy sa strážca kariet naposledy pozrel, ktorým hrám ešte zostávali karty a ktoré ste zastavili ručne. Zostáva to na tomto PC. |
| `wish_prices.json` (3.3.3) | Pre každý účet Steam: vaše želané ceny, najnižšie ceny hier z vášho zoznamu želaní a o ktorých ponukách ste už dostali správu. Zostáva to na tomto PC. |
| `steam_level.json` (3.3.5) | Pre každý účet Steam: vaša úroveň, vaše XP deň po dni a koľko odznakov máte. Zostáva to na tomto PC. |
| `steam_check.json` (3.3.7) | Ako dopadla každá otázka na Steam, ako dlho trvala odpoveď, kedy bola naposledy v poriadku a pre ktorý účet Steam. Nikdy nie to, čo v odpovediach stojí. Zostáva to na tomto PC. |
| `shot_guard.json` (3.3.8) | Ktoré snímky obrazovky sa skopírovali, pod akými názvami, a priečinok každej hry. Žiadne obrázky. Zostáva to na tomto PC. |
| `room_guard.json` (3.4.0) | Ktoré disky boli nahlásené ako takmer plné a kedy. Zostáva to na tomto PC. |
| `play_diary.json` (3.4.1) | Ktoré hry ste sami hrali, odkedy dokedy. Zostáva to na tomto PC; spárované telefóny si to môžu pozrieť, kým to nevypnete. |
| `trophies.json` (3.4.3) | Vaše odomknuté achievementy s názvami a tým, aké sú vzácne, jeden zoznam na účet Steam. Zostáva to na tomto PC; spárované telefóny si to môžu pozrieť, kým to nevypnete. |
| `shame_pile.json` (3.4.4) | Stavy, ktoré ste nastavili ručne, a aká vysoká bola hromada každý deň, pre každý účet Steam. Zostáva to na tomto PC; spárované telefóny si to môžu pozrieť, kým to nevypnete. |
| `gone_games.json` (3.4.7) | Čo obchod Steam naposledy povedal o každej z vašich hier, odkedy je hra preč a posledné zmeny, pre každý účet Steam. Zostáva to na tomto PC; spárované telefóny si môžu zoznam pozrieť, kým to nevypnete. |
| `addons.json` (3.4.9) | DLC vašich hier, ich posledné známe ceny, ktoré z nich vlastníte a ktoré sú nové, pre každý účet Steam. Zostáva to na tomto PC; spárované telefóny si môžu zoznamy pozrieť, kým to nevypnete. |
| `launch_options.json` (3.5.0) | Možnosti spustenia zo Steamu tak, ako ich program naposledy prečítal, čo čaká na zápis a zmeny za posledný rok, pre každý účet Steam. Priečinok `launch_backups` vedľa drží kópie súboru Steamu spred každého zápisu. Oboje môže obsahovať heslá, ak ste nejaké dali do možností spustenia. Zostáva to na tomto PC. |
| `players_now.json` (3.5.2) | Koľko ľudí hralo každú z vašich hier: posledný počet, najlepší počet každého dňa, najvyšší videný a správy o nich. Steamu sa pýta len na počet pri hre, nikdy nie s vaším účtom. |
| `cloud_saves.json` (3.5.3) | Ktoré z vašich hier majú súbory v Steam Cloude, koľko a aké veľké, a ktoré z nich sa kedy skopírovali. Samotné kópie sú v priečinku, ktorý ste vybrali. Program sa pýta vlastnej stránky Steamu s vaším webovým prihlásením a nikto iný sa o tom nedozvie. |
| `jotter.json` (3.5.5) | Čo ste napísali ku každej hre, vaše hodnotenie, či je pripnutá a kedy ste ju naposledy menili. Pri zmazaných poznámkach zostane len čas, aby ich staršia kópia nevrátila. Nič z toho nejde do Steamu ani nikam inam. |
| `other_shops.json` (3.5.6) | Hry z iných obchodov tak, ako sa naposledy prečítali: názov, obchod, či je nainštalovaná, vaše hodiny v nej a o ktorých zhodách ste už dostali správu. Žiadne priečinky a žiadne prihlásenia. Nič z toho nejde do Steamu, do obchodov ani nikam inam. |
| `companions.json` (3.5.8) | Programy, ktoré ste pridali: názov, súbor, možnosti spustenia, priečinok, hry a čo sa stane na konci, k tomu história spustení a ukončení. Zostáva na tomto PC; telefóny dostanú len názvy a stavy. |
| `mod_watch.json` (3.5.9) | Vaše mody z Workshopu: číslo, názov, hra, veľkosť, posledná zmena, odkedy niektorý zmizol a ktoré majú kópiu. Zostáva na tomto PC; Steamu sa pýta len s číslami modov. Kópie sú v priečinku, ktorý ste vybrali. |
| `languages/` (3.6.0) | Jazyky, ktoré ste stiahli neskôr. Program ich načítava z GitHubu. Môžete sem dať aj vlastné jazykové súbory a aktualizácie ich nechajú na pokoji (3.6.5). |
| `downloads.json` (3.4.6) | Ktoré hry Steam stiahol, s veľkosťou, trvaním a rýchlosťou, rok, ak nevyberiete inak. Zostáva to na tomto PC; spárované telefóny si to môžu pozrieť, kým to nevypnete. |
| `friend_status.json` (3.2.9) | Váš stav v Steame spred behu, pre každý účet Steam, aby sa vrátil aj po páde. Zostáva to na tomto PC. |
| `card_buy` / `steam_cache.db` (3.2.7) | Vaše odznaky, karty v nich a koľko stoja tie chýbajúce na trhu. |
| `game_news` / `steam_cache.db` (3.2.4) | nadpisy a prvé slová najnovších príspevkov o vašich hrách. Po vyprázdnení sa naplní znova; značky prečítania a hviezdičky zostanú. |
| `market_watch.json` (2.6.1) | Zoznam sledovaných / Cenový alarm |
| `own_games.json` (1.7.2) | vaše vlastné hry z posledných minút, aby ich ďalší program nepovažoval za iné zariadenie |
| `eta_stats.json` | čo sa naučil odhad času |
| `window_python.json` | kde bolo okno naposledy (monitor, poloha, veľkosť, maximalizované/celá obrazovka) |
| `first_seen.json` | kedy sa hra prvýkrát objavila (ochrana vrátenia peňazí) |
| `own_prices.json` | vaše vlastné ceny (cieľ ceny za hodinu) |
| `own_times.json` (1.6.4) | vaše vlastné časy prejdenia |
| `rank_hunter.json` (1.9.5) | nameraný celkový herný čas a posledná odpoveď Steam Ladder; vaše miesto pri každom pohľade (2.9.2) |
| `free_watch.json`, `wishlist_alerts.json` | pamäť strážcu a alarmu zliav |
| `release_calendar.json` (2.8.1) | dátumy kalendára vydaní, čo už bolo nahlásené, stíšené hry |
| `news_marks.json` (3.2.4) | Novinky o vašich hrách: ktoré príspevky ste čítali, hry s hviezdičkou a skryté hry |
| `perfect_games.json` (3.2.0) | hry na 100 % s počtom ich achievementov a ktoré z nich ho stratili |
| `free_live.json` (1.8.4) | živé nálezy a bezplatné balíky, ktoré ešte nevyšli (zoznam zmien Steamu) |
| `phone_push.json` (1.8.8) | push správy, ktoré ešte čakajú, dnešný počet a čas alarmu pri odpojení |
| `morning_report.json` (1.9.6) | Obraz vašej knižnice pre ranný prehľad a posledný prehľad |
| `messenger.json`, `messenger_post.json` (2.5.8) | Messenger: kľúče a chaty tohto PC, zašifrované, a zapečatené listy, ktoré ešte čakajú na svojho čitateľa |
| `rgb_restore.json` (2.0.9) | Pôvodné osvetlenie PC, aby sa mohlo vrátiť; je tu len, kým ho program ovláda |
| `steam_login_profile/phone_login.json` (2.0.3) | Prihlásenie do Steamu cez telefón: Uchovať toto prihlásenie zašifrované a obnovovať ho samo |
| `keys_redeemed.json` | uplatnené kľúče, **skryté** |
| `remote_tls_cert.pem`, `remote_tls_key.pem`, `remote_tls.json` | certifikát ovládania z telefónu |
| `steam_idle.log` (+ časti) | súbor protokolu |
| `self_destruct_….log` (2.6.6) | Režim sebazničenia: protokoly pádov, jeden na beh |
| `self_destruct_backup/` (2.6.6) | Režim sebazničenia: kópie nastavení, zoznamov a databáz spred posledných troch štartov |
| `accounts/` (1.5.9) | zoznamy a nastavenia účtov, ktoré sa práve nepoužívajú, jeden priečinok na účet, tajomstvá zašifrované; `steam_backup/` drží zálohy nastavení Steamu. Prenosový balík obsahuje len prihlasovacie údaje práve používaného účtu |
| `version_backups/`, `version_back_*.json` (2.2.0) | Návrat na staršiu verziu: Skopírovať nastavenia a zoznamy pred návratom na staršiu verziu |
| `screenshots/` (1.6.3) | zálohy zmazaných snímok obrazovky (`shots_backup_dir` mení priečinok). Názvy položiek Workshopu sa zisťujú od Steamu bez vášho účtu a ukladajú sa do vyrovnávacej pamäte |
| `control_….json` (1.5.5) | ako príkazový riadok nájde bežiaci program (port a jednorazový kľúč, čitateľný len pre vás, zmaže sa, keď program skončí) |
| `savegames/`, `collections_backup/` | zálohy, aj automatické (3.3.4) |
| `location.json` (pre každého používateľa) | ktorý priečinok s údajmi je aktívny |

## Čitateľné, zoradené súbory (1.1.7)

Všetky súbory JSON sa ukladajú čitateľne, jedna položka na riadok, zoradené od A po Z a od 0 do nekonečna (AppID podľa hodnoty: 9, 10, 100). Nová položka, napríklad práve skontrolovaná hra, sa zaradí na svoje miesto namiesto na koniec. Zoznamy, kde na poradí záleží (pravidlá kolekcií, výsledky hľadania, časové osi), si poradie nechajú. Súbor protokolu sa nemení.

## Bezpečné ukladanie a obnova (1.0.2)

- Každý súbor sa najprv zapíše do dočasného súboru s jedinečným názvom, skontroluje a až potom sa vymení. Pád, výpadok prúdu alebo plný disk nechajú predošlú verziu nedotknutú.
- Pred každým uložením sa posledná dobrá verzia uchová ako `<file>.bak` (jedna kópia na súbor). Ak je súbor pri štarte poškodený, program ho sám obnoví z `.bak`, poškodený si nechá ako `<file>.corrupt` a povie vám to.
- Ak uloženie zlyhá (plný disk, chýba právo na zápis), uvidíte jasnú správu – nikdy sa neukáže ako uložené.

## Čo kam ide

- Program hovorí **len** so Steamom (obchod, komunita, Web API) a – ak to používate – s IsThereAnyDeal/SteamGridDB/SteamCardExchange/IGDB/ProtonDB/Steam Ladder a GitHubom (kontrola aktualizácií).
- Ak si na aktualizácie vyberiete push (1.8.5), aj s ntfy.sh: tá vidí vašu IP adresu a verziu programu. Nič iné od programu nedostane.
- Žiadna telemetria, žiadny účet u nás, žiadny cloud.
- Ovládanie z telefónu: telefón ↔ PC priamo, šifrovane.
- Ovládanie z telefónu na cestách (2.1.6, len ak si ho nastavíte): zapečatené správy prechádzajú cez váš vlastný účet Cloudflare. Cloudflare vidí internetové adresy, čas a veľkosť, ale nie obsah.
- Internet a IP adresy (2.8.5): Pýta sa Cloudflare, z akej adresy toto PC prichádza, a len kým sa niekto na PC alebo v telefóne pozerá na prehľad. Nič iné sa neposiela.
- Oznámenia – priamo z aplikácie v telefóne (2.3.7): Oznámenia sú nepovinné. Aplikácia sa na novinky pýta vášho PC sama. Len ak do vlastnej schránky Cloudflare vložíte kľúč Apple Push, schránka si uchová push adresu tohto iPhonu a Apple doručí krátku všeobecnú správu; názvy hier v nej nie sú. Samostatná aplikácia ntfy je ďalšia cesta s vlastnými pravidlami.
- Messenger (2.5.8): Každá správa sa zapečatí na odosielajúcom zariadení a otvorí sa až na prijímajúcich (HPKE s X25519 a AES-256, podpísané Ed25519). Neprečíta ju ani Cloudflare, ani – medzi dvoma telefónmi – PC uprostred. PC vidí, kto komu a kedy píše a približne koľko. Cloudflare vidí len to, že niečo prechádza.
- Nastavenia programu v telefóne (2.9.8): **Stále len na PC:** tabuľky, prihlásenia, tlačidlá, vzhľad a pár vecí, ktorými by ste sa mohli vymknúť. Heslá a kľúče nikdy neputujú, telefón vidí len to, či je nejaký uložený. Ďalšie pribudnú krok za krokom.
- Messenger (2.9.5): S rovnakými nastaveniami na všetkých zariadeniach si zapojené zariadenia navzájom povedia svoje nastavenia, zapečatené ako každá správa. Nikto sa nezapojí bez súhlasu na samotnom zariadení. Kto je zapojený, môže meniť nastavenia aj ostatným, napríklad kedy sa mažú staré správy.
- Novinky na Discord, Telegram, Home Assistant alebo vlastnú adresu (2.6.0, len ak si to nastavíte): správa tam ide priamo z vášho PC. Discord a Telegram ju môžu čítať a vidia vašu IP adresu. Názvy hier sa dajú vynechať.
- Bezplatné hry na Epic, GOG a Prime Gaming (2.6.4, dá sa vypnúť): aplikácia číta verejné stránky Epicu, GOG a Amazonu bez prihlásenia a bez cookies. Obchody vidia vašu IP adresu; Epic a GOG dostanú aj dve písmená vašej krajiny.
- Steam Replay (2.6.8, dá sa vypnúť): keď otvoríte ohliadnutie za rokom, aplikácia požiada Steam o váš Replay, s vaším prihlásením do Steamu alebo s vaším kľúčom Web API. Požiadavka ide len do Steamu a z odpovede sa nič neuloží.
- Načítanie písma (3.6.1): program stiahne súbor od Googlu (fonts.gstatic.com, a fonts.google.com, ak sa presťahoval), len keď stlačíte „Načítať“. Google potom vidí vašu IP adresu a o ktoré písmo ide. Bez tohto kliknutia sa nikoho nepýta.

## Tajomstvá

- **Heslo do Steamu:** nikdy netreba, nikdy sa neukladá.
- **Všetky ostatné tajomstvá** (kľúč API, párovanie telefónu, kľúč AI, kľúč IsThereAnyDeal/SteamGridDB, zapamätané prihlásenie do Steamu): v `config.json`, zašifrované AES-256-GCM (`sia1:…`). Hlavný kľúč je v systémovom trezore (Windows DPAPI, Kľúčenka v macOS, Secret Service v Linuxe) alebo, ak chýba, v súbore s kľúčom, ktorý môžete čítať len vy (`master_key.json`). Protokol kľúče, cookies a kódy sám skrýva.
- **Nový PC alebo účet (1.3.6):** *Nastavenia → Šifrovanie a prenos → Vytvoriť prenosový balík*, zvoľte heslo, skopírujte priečinok s údajmi aj balík a na novom PC potom *Importovať prenosový balík*.
- Nezdieľajte `config.json` ani snímky obrazovky s nastaveniami.

## Zmazať všetko

Odinštalujte program, potom zmažte `Documents/Steam Idle Automation` a priečinok s hlavným kľúčom: Windows `%LOCALAPPDATA%\SteamIdleAutomation`, macOS `~/Library/Application Support/SteamIdleAutomation` (a položku Kľúčenky `SteamIdleAutomation`), Linux `~/.config/SteamIdleAutomation`.

## Pohľad do steam_cache.db (1.3.1)

`steam_cache.db` je obyčajný súbor SQLite, takže ho otvorí každý prehliadač SQLite. Dobre funguje bezplatný [DB Browser for SQLite](https://sqlitebrowser.org):

1. Nainštalujte DB Browser for SQLite, zvoľte *File → Open Database Read Only…* a vyberte `steam_cache.db` vo vašom priečinku vyrovnávacích pamätí (*Nastavenia → Priečinok vyrovnávacích pamätí → Otvoriť*). Len na čítanie je to bezpečné aj počas behu aplikácie.
2. Karta *Browse Data*, tabuľka `docs`: `doc` je vyrovnávacia pamäť (napríklad `steam_catalog`), `key` položka (často AppID), `value` položka ako JSON. Do riadka filtra nad stĺpcom napíšte, čo hľadáte, napríklad `steam_catalog` pod `doc` a `620` pod `key`.
3. Tabuľka `doc_info` ukazuje, kedy sa ktorá vyrovnávacia pamäť naposledy zmenila, tabuľka `meta` verziu formátu a čas posledného obnovenia každej z nich.
4. Karta *Execute SQL* odpovedá na otázky, napríklad `SELECT key, value FROM docs WHERE doc='prices_cache' LIMIT 50;`.
5. Radšej jeden obyčajný súbor? *Nastavenia → Správa vyrovnávacej pamäte → Exportovať ako JSON* zapíše vybranú vyrovnávaciu pamäť do `<cache folder>\export\<cache>.json`. Počas behu aplikácie databázu neupravujte.
