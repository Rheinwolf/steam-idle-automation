# Data a soukromí

## Kde jsou moje data?

Ve výchozím stavu v **`Documents/Steam Idle Automation`** – společné pro všechny verze. *Nastavení → Datová složka* umí přepnout na: vedle programu (přenosné), složku systému pro data aplikací, nebo jakoukoli vaši složku. Stávající soubory se zkopírují, nic se nesmaže.

## Soubory

| Soubor | Obsah |
|---|---|
| `config.json` | všechna nastavení |
| `done.json` / `achievements_done.json` | hotové hry (abyste mohli zastavit a pokračovat) |
| `claimed_free.json` | přidané a přeskočené balíčky zdarma, počitadlo aktivací |
| `free_cache.json`, `appdetails_cache.json`, `license_kinds_cache.json`, `store_tags_cache.json`, `prices_cache.json` | mezipaměti údajů z obchodu Steam; `free_cache.json` a `appdetails_cache.json` se ukládají čitelně, jeden záznam na řádek (0.9.5) |
| `steam_catalog.json` (1.1.9) | všechny mezipaměti ve vlastní složce (výchozí `<data folder>\cache`, lze změnit v nastavení); nové v 1.1.9: `steam_catalog.json` = každá aplikace na Steamu s počtem achievementů |
| `steam_cache.db` (1.3.1) | každá mezipaměť v jednom souboru SQLite ve složce mezipaměti (katalog, kontrola profilu, hledání Free Packages, údaje obchodu, ceny, značky, druhy licencí); mezipaměti JSON výše se jednou převezmou a potom smažou. *Nastavení → Správa mezipaměti*: obnovit, smazat, exportovat jako JSON, jen v paměti |
| `store_pictures.db` (2.1.4) | Obrázky her (Steam, SteamGridDB) |
| `library_cache`, `family`, `wishlist_cache`, `inventory_cache`, `market_prices`, `trade_stock`, `mod_releases` / `steam_cache.db` (2.1.4) | Seznam her, rodina Steam, Seznam přání, Inventář, Tržní ceny, Zásoba výměnného bota, Nejnovější verze modů |
| `ping_history` / `steam_cache.db` (2.3.3) | Historie pingů. Jak dlouho si telefon a PC navzájem odpovídaly. Ukazuje ji aplikace v telefonu. Existuje jen tady, takže „Obnovit“ nic nezmění a smazání je konečné. |
| `net_history` / `steam_cache.db` (2.8.5) | Výpadky internetu: začátek, konec, délka a co zjistilo srovnání se Steamem. Existuje jen tady, takže smazání je konečné. |
| `store_pictures.db` (1.7.4) | Obrázky celého obchodu Steam, jen pokud jste je zapnuli |
| `family.json` (1.6.9) | Rodina Steam: členové, sdílené hry, naposledy hráno |
| `changelog_cache` / `steam_cache.db` (2.1.3) | Seznam změn, načtený z GitHubu |
| `steam_packages` / `steam_cache.db` (2.1.9) | Katalog balíčků: každý balíček Steamu: název, cena, obsah, i ty mimo obchod. Obnovení se zeptá na ceny a změny a nic nesmaže. |
| `price_history` / `steam_cache.db` (2.3.8) | Vývoj cen: kolik předměty stály dřív a jakou hodnotu měl váš inventář. Obnovení je označí jako staré, příští pohled se Steamu zeptá znovu; nic se neztratí. |
| `inventory_log` / `steam_cache.db` (2.4.0) | Historie inventáře: kolik kusů každého předmětu jste kdy měli, i s cenami. Existuje jen tady, takže „Obnovit“ nic nezmění a smazání je konečné. |
| `market_catalog` / `steam_cache.db` (2.3.8) | Trh Steamu: každý předmět trhu Steamu s cenou a nabídkami. Obnovení projde trh znovu a nic nesmaže. |
| `market_history.db` (2.4.4) | Vývoj cen trhu: kolik každý předmět na trhu Steamu stál dřív, ve vlastním souboru (market_history.db). Obnovení dál načítá, co chybí. |
| `card_swaps` / `steam_cache.db` (2.6.5) | Váš seznam přátel a sběratelské karty lidí, se kterými jste porovnávali. |
| `friend_hours` / `steam_cache.db` (3.1.2) | Seznam vašich přátel a jejich hodiny ve hrách, jak je Steam ukazuje každému. Jména a hodiny přátel pak jdou z tohoto PC do telefonu, vždy šifrovaným spojením. Telefon si nic z toho neukládá. (3.2.1) |
| `friend_achievements` / `steam_cache.db` (3.2.6) | Kolik achievementů mají vaši přátelé ve svých hrách, jak to Steam ukazuje každému. Jména přátel a jejich achievementy pak jdou z tohoto PC do telefonu, vždy šifrovaným spojením. Obojí Steam ukazuje každému i tak a telefon si nic z toho neukládá. |
| `ng_groups`, `ng_people` / `config.json` (3.6.7) | Vaše uložené skupiny pro herní večer: název a SteamID přátel v nich a kdo byl zaškrtnutý naposledy. Co obchod říká o hře, se drží několik hodin. Zůstává na tomto PC. Jména přátel a to, které hry mají, pak jdou z tohoto PC do telefonu, vždy šifrovaným spojením. Obojí Steam ukazuje každému i tak a telefon si nic z toho neukládá. |
| `purchases.json` (3.3.0) | Vaše nákupy na Steamu: den, název, cena a číslo transakce a kterou hru jste k názvu vybrali. Žádné platební údaje. Zůstává na tomto PC. |
| `card_watch.json` (3.3.1) | Pro každý účet Steam: kdy se Hlídač karet naposledy díval, ve kterých hrách ještě zbývaly karty a které jste zastavili ručně. Zůstává na tomto PC. |
| `wish_prices.json` (3.3.3) | Pro každý účet Steam: vaše vysněné ceny, nejnižší ceny her na vašem seznamu přání a o kterých nabídkách jste už dostali zprávu. Zůstává na tomto PC. |
| `steam_level.json` (3.3.5) | Pro každý účet Steam: vaše úroveň, vaše XP den po dni a kolik máte odznaků. Zůstává na tomto PC. |
| `steam_check.json` (3.3.7) | Jak dopadl každý dotaz na Steam, jak dlouho odpověď trvala, kdy byla naposledy v pořádku a pro který účet Steam. Nikdy ne to, co v odpovědích stojí. Zůstává na tomto PC. |
| `shot_guard.json` (3.3.8) | Které screenshoty se zkopírovaly, pod jakými názvy, a složka každé hry. Žádné obrázky. Zůstává na tomto PC. |
| `room_guard.json` (3.4.0) | Které disky byly ohlášené jako skoro plné a kdy. Zůstává na tomto PC. |
| `play_diary.json` (3.4.1) | Které hry jste hráli sami, odkdy dokdy. Zůstává na tomto PC; spárované telefony se na to mohou podívat, pokud to nevypnete. |
| `trophies.json` (3.4.3) | Vaše odemčené achievementy s názvy a vzácností, jeden seznam na účet Steam. Zůstává na tomto PC; spárované telefony se na to mohou podívat, pokud to nevypnete. |
| `shame_pile.json` (3.4.4) | Stavy, které jste nastavili ručně, a jak vysoká byla hromada každý den, podle účtu Steam. Zůstává na tomto PC; spárované telefony se na to mohou podívat, pokud to nevypnete. |
| `gone_games.json` (3.4.7) | Co obchod Steamu naposledy řekl o každé vaší hře, odkdy je hra pryč a poslední změny, podle účtu Steam. Zůstává na tomto PC; spárované telefony se na seznam mohou podívat, pokud to nevypnete. |
| `addons.json` (3.4.9) | DLC vašich her, jejich poslední známé ceny, která vlastníte a která jsou nová, podle účtu Steam. Zůstává na tomto PC; spárované telefony se na seznamy mohou podívat, pokud to nevypnete. |
| `launch_options.json` (3.5.0) | Možnosti spuštění ze Steamu, jak je program naposledy přečetl, co čeká na zápis a změny za poslední rok, podle účtu Steam. Složka `launch_backups` vedle toho obsahuje kopie souboru Steamu z doby před každým zápisem. Obojí může obsahovat hesla, pokud jste nějaké do možností spuštění dali. Zůstává na tomto PC. |
| `players_now.json` (3.5.2) | Kolik lidí hrálo každou vaši hru: poslední číslo, nejlepší číslo každého dne, nejvyšší zaznamenané a zprávy o nich. Steamu se ptáme jen na číslo hry, nikdy s vaším účtem. |
| `cloud_saves.json` (3.5.3) | Které z vašich her mají soubory v cloudu Steamu, kolik a jak velkých, a které se kdy zkopírovaly. Samotné kopie jsou ve složce, kterou jste vybrali. Program se ptá vlastní stránky Steamu s vaším webovým přihlášením a nikdo jiný se to nedozví. |
| `jotter.json` (3.5.5) | Co jste ke každé hře napsali, vaše hodnocení, jestli je připnutá a kdy jste ji naposledy změnili. U smazaných poznámek zůstává jen čas, aby je starší kopie nevrátila. Nic z toho nejde na Steam ani nikam jinam. |
| `other_shops.json` (3.5.6) | Hry z ostatních obchodů, jak byly naposledy přečtené: název, obchod, jestli jsou nainstalované, vaše hodiny tam a o kterých shodách jste už dostali zprávu. Žádné složky ani přihlášení. Nic z toho nejde na Steam, do obchodů ani nikam jinam. |
| `companions.json` (3.5.8) | Programy, které jste přidali: název, soubor, možnosti spuštění, složka, hry a co se stane na konci, a k tomu historie spuštění a ukončení. Zůstává na tomto PC; telefony dostanou jen názvy a stavy. |
| `mod_watch.json` (3.5.9) | Vaše mody z Workshopu: číslo, název, hra, velikost, poslední změna, odkdy některý zmizel a které mají kopii. Zůstává na tomto PC; Steamu se ptáme jen s čísly modů. Kopie leží ve složce, kterou jste vybrali. |
| `languages/` (3.6.0) | Jazyky, které jste si stáhli později. Program je načítá z GitHubu. Můžete tam dát i vlastní jazykové soubory a aktualizace je nechají být (3.6.5). |
| `downloads.json` (3.4.6) | Které hry Steam stáhl, s velikostí, dobou a rychlostí, po dobu jednoho roku, pokud nezvolíte jinak. Zůstává na tomto PC; spárované telefony se na to mohou podívat, pokud to nevypnete. |
| `friend_status.json` (3.2.9) | Váš stav na Steamu z doby před během, pro každý účet Steam, aby se vrátil i po pádu. Zůstává na tomto PC. |
| `card_buy` / `steam_cache.db` (3.2.7) | Vaše odznaky, karty v nich a kolik stojí ty chybějící na trhu. |
| `game_news` / `steam_cache.db` (3.2.4) | nadpisy a první slova nejnovějších příspěvků o vašich hrách. Po vyprázdnění se samo zase naplní; označení jako přečtené a hvězdičky zůstávají. |
| `market_watch.json` (2.6.1) | Sledované / Cenový alarm |
| `own_games.json` (1.7.2) | vaše vlastní hry z posledních minut, aby je příští program nepovažoval za jiné zařízení |
| `eta_stats.json` | co se odhad času naučil |
| `window_python.json` | kde bylo okno naposledy (monitor, poloha, velikost, maximalizace/celá obrazovka) |
| `first_seen.json` | kdy se hra objevila poprvé (ochrana vrácení peněz) |
| `own_prices.json` | vaše vlastní ceny (cíl ceny za hodinu) |
| `own_times.json` (1.6.4) | vaše vlastní doby dohrání |
| `rank_hunter.json` (1.9.5) | naměřená celková herní doba a poslední odpověď Steam Ladder; vaše místo při každém pohledu (2.9.2) |
| `free_watch.json`, `wishlist_alerts.json` | paměť hlídače a alarmu na slevy |
| `release_calendar.json` (2.8.1) | data kalendáře vydání, co už se ohlásilo, ztlumené hry |
| `news_marks.json` (3.2.4) | Novinky vašich her: které příspěvky jste četli, hry s hvězdičkou a skryté hry |
| `perfect_games.json` (3.2.0) | hry na 100 % s počtem achievementů a které o ně přišly |
| `free_live.json` (1.8.4) | živé nálezy a balíčky zdarma, které ještě nevyšly (seznam změn Steamu) |
| `phone_push.json` (1.8.8) | čekající upozornění, dnešní počet a čas alarmu při výpadku |
| `morning_report.json` (1.9.6) | Obraz vaší knihovny pro ranní hlášení a poslední hlášení |
| `messenger.json`, `messenger_post.json` (2.5.8) | Messenger: klíče a chaty tohoto PC, zašifrované, a zapečetěné dopisy, které ještě čekají na čtenáře |
| `rgb_restore.json` (2.0.9) | Staré osvětlení PC, aby se mohlo vrátit; jen dokud ho program řídí |
| `steam_login_profile/phone_login.json` (2.0.3) | Přihlášení ke Steamu telefonem: uchovat přihlášení zašifrované a samo ho obnovovat |
| `keys_redeemed.json` | uplatněné klíče, **zamaskované** |
| `remote_tls_cert.pem`, `remote_tls_key.pem`, `remote_tls.json` | certifikát ovládání z telefonu |
| `steam_idle.log` (+ části) | soubor protokolu |
| `self_destruct_….log` (2.6.6) | Režim sebezničení: protokoly pádů, jeden na běh |
| `self_destruct_backup/` (2.6.6) | Režim sebezničení: kopie nastavení, seznamů a databází z doby před posledními třemi starty |
| `accounts/` (1.5.9) | seznamy a nastavení účtů, které se právě nepoužívají, jedna složka na účet, tajné údaje zašifrované; `steam_backup/` obsahuje zálohy nastavení Steamu. Přenosový balíček obsahuje jen přihlašovací údaje právě používaného účtu |
| `version_backups/`, `version_back_*.json` (2.2.0) | Návrat ke starší verzi: před návratem zkopírovat nastavení a seznamy |
| `screenshots/` (1.6.3) | zálohy smazaných screenshotů (`shots_backup_dir` změní složku). Na názvy položek z Workshopu se Steamu ptáme bez vašeho účtu a ukládáme je do mezipaměti |
| `control_….json` (1.5.5) | jak příkazová řádka najde běžící program (port a jednorázový klíč, čitelné jen pro vás, smaže se, když program skončí) |
| `savegames/`, `collections_backup/` | zálohy, i ty automatické (3.3.4) |
| `location.json` (podle uživatele) | která datová složka je aktivní |

## Čitelné, seřazené soubory (1.1.7)

Všechny soubory JSON se ukládají čitelně, jeden záznam na řádek, se záznamy seřazenými od A do Z a od 0 do nekonečna (AppID podle hodnoty: 9, 10, 100). Nový záznam, například nově zkontrolovaná hra, se zařadí na své místo místo na konec. Seznamy, u kterých na pořadí záleží (pravidla kolekcí, výsledky hledání, časové osy), si pořadí nechávají. Soubor protokolu se nemění.

## Bezpečné ukládání a obnova (1.0.2)

- Každý soubor se nejdřív zapíše do dočasného souboru s jedinečným názvem, zkontroluje a teprve pak vymění. Pád, výpadek proudu nebo plný disk nechá předchozí verzi nedotčenou.
- Před každým uložením se poslední dobrá verze uschová jako `<file>.bak` (jedna kopie na soubor). Když je soubor při startu poškozený, program ho sám obnoví z `.bak`, poškozený uschová jako `<file>.corrupt` a řekne vám to.
- Když se uložení nepovede (plný disk, chybí právo zápisu), uvidíte jasnou zprávu – nikdy se neukáže jako uložené.

## Co kam jde

- Program mluví **jen** se Steamem (obchod, komunita, Web API) a – pokud to používáte – s IsThereAnyDeal/SteamGridDB/SteamCardExchange/IGDB/ProtonDB/Steam Ladder a GitHubem (kontrola aktualizací).
- Když si zvolíte upozornění na aktualizace (1.8.5), také s ntfy.sh: ta vidí vaši IP adresu a verzi programu. Nic jiného od programu nedostane.
- Žádná telemetrie, žádný účet u nás, žádný cloud.
- Ovládání z telefonu: telefon ↔ PC přímo, šifrovaně.
- Ovládání z telefonu na cestách (2.1.6, jen když si ho nastavíte): zapečetěné zprávy procházejí vaším vlastním účtem Cloudflare. Cloudflare vidí internetové adresy, čas a velikost, ale ne obsah.
- Internet a IP adresy (2.8.5): zeptá se Cloudflare, ze které adresy toto PC přichází, a to jen tehdy, když se někdo dívá na přehled na PC nebo v telefonu. Nic jiného se neposílá.
- Upozornění – přímo z aplikace v telefonu (2.3.7): upozornění jsou volitelná. Aplikace se vašeho PC ptá na novinky sama. Jen když do vlastní schránky u Cloudflare vložíte klíč Apple Push, uchová schránka adresu tohoto iPhonu pro upozornění a Apple doručí krátkou obecnou zprávu; názvy her v ní nejsou. Samostatná aplikace ntfy je jiná cesta, s vlastními pravidly.
- Messenger (2.5.8): každá zpráva se zapečetí na odesílajícím zařízení a otevře se až na přijímajících (HPKE s X25519 a AES-256, podepsáno Ed25519). Přečíst ji nemůže Cloudflare ani, mezi dvěma telefony, PC uprostřed. PC vidí, kdo komu a kdy píše a zhruba kolik. Cloudflare vidí jen to, že něco prochází.
- Nastavení programu v telefonu (2.9.8): **Zatím jen na PC:** tabulky, přihlášení, tlačítka, vzhled a pár věcí, které by vás mohly odříznout. Hesla a klíče nikdy necestují, telefon vidí jen to, jestli je nějaký uložený. Další přibudou krok za krokem.
- Messenger (2.9.5): se stejným nastavením na všech zařízeních si ta, která se účastní, navzájem sdělují svá nastavení, zapečetěná jako každá zpráva. Bez souhlasu přímo na zařízení se neúčastní nikdo. Kdo se účastní, může nastavení měnit i ostatním, například kdy se mažou staré zprávy.
- Zprávy do Discordu, Telegramu, Home Assistantu nebo na vlastní adresu (2.6.0, jen když si to nastavíte): zpráva tam jde přímo z vašeho PC. Discord a Telegram ji mohou přečíst a vidí vaši IP adresu. Názvy her lze vynechat.
- Hry zdarma na Epicu, GOG a Prime Gaming (2.6.4, lze vypnout): aplikace čte veřejné stránky Epicu, GOG a Amazonu, bez přihlášení a bez cookies. Obchody vidí vaši IP adresu; Epic a GOG dostanou navíc dvě písmena vaší země.
- Steam Replay (2.6.8, lze vypnout): když otevřete Ohlédnutí za rokem, aplikace požádá Steam o váš Replay, s vaším přihlášením ke Steamu nebo klíčem Web API. Dotaz jde jen na Steam a z odpovědi se nic neukládá.
- Stažení písma (3.6.1): až když stisknete „Stáhnout“, vezme si program soubor od Googlu (fonts.gstatic.com, a fonts.google.com, pokud se přestěhoval). Google pak vidí vaši IP adresu a které písmo to je. Bez toho kliknutí se nikoho neptáme.

## Tajné údaje

- **Heslo ke Steamu:** nikdy není potřeba, nikdy se neukládá.
- **Všechny ostatní tajné údaje** (klíč API, párování telefonu, klíč AI, klíč IsThereAnyDeal/SteamGridDB, zapamatované přihlášení ke Steamu): v `config.json`, zašifrované pomocí AES-256-GCM (`sia1:…`). Hlavní klíč bydlí v trezoru systému (Windows DPAPI, klíčenka macOS, Secret Service v Linuxu), nebo, když žádný není, v souboru s klíčem, který přečtete jen vy (`master_key.json`). Protokol klíče, cookies a kódy skrývá sám.
- **Nové PC nebo účet (1.3.6):** *Nastavení → Šifrování a přenos → Vytvořit přenosový balíček*, zvolte heslo, zkopírujte datovou složku i balíček a na novém PC pak *Importovat přenosový balíček*.
- Nesdílejte `config.json` ani screenshoty nastavení.

## Všechno smazat

Odinstalujte program a potom smažte `Documents/Steam Idle Automation` a složku hlavního klíče: Windows `%LOCALAPPDATA%\SteamIdleAutomation`, macOS `~/Library/Application Support/SteamIdleAutomation` (a položku klíčenky `SteamIdleAutomation`), Linux `~/.config/SteamIdleAutomation`.

## Pohled dovnitř steam_cache.db (1.3.1)

`steam_cache.db` je obyčejný soubor SQLite, takže ho otevře jakýkoli prohlížeč SQLite. Dobře poslouží bezplatný [DB Browser for SQLite](https://sqlitebrowser.org):

1. Nainstalujte DB Browser for SQLite a zvolte *File → Open Database Read Only…*, potom vyberte `steam_cache.db` ve složce mezipaměti (*Nastavení → Složka mezipaměti → Otevřít*). Otevření jen ke čtení je bezpečné i za běhu aplikace.
2. Záložka *Browse Data*, tabulka `docs`: `doc` je mezipaměť (například `steam_catalog`), `key` záznam (často AppID), `value` záznam jako JSON. Pro hledání pište do řádku filtrů nad sloupcem, například `steam_catalog` pod `doc` a `620` pod `key`.
3. Tabulka `doc_info` ukazuje, kdy se která mezipaměť naposledy změnila, tabulka `meta` verzi formátu a čas poslední obnovy každé mezipaměti.
4. Záložka *Execute SQL* odpovídá na otázky, například `SELECT key, value FROM docs WHERE doc='prices_cache' LIMIT 50;`.
5. Chcete raději jeden obyčejný soubor? *Nastavení → Správa mezipaměti → Exportovat jako JSON* zapíše vybranou mezipaměť do `<cache folder>\export\<cache>.json`. Databázi za běhu aplikace neupravujte.
