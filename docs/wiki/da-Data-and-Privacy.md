# Data og privatliv

## Hvor er mine data?

Som standard i **`Documents/Steam Idle Automation`** – fælles for alle versioner. *Indstillinger → Datamappe* kan skifte til: ved siden af programmet (Portable), systemets mappe til appdata eller en hvilken som helst mappe, du vælger. Eksisterende filer kopieres med, intet slettes.

## Filer

| Fil | Indhold |
|---|---|
| `config.json` | alle indstillinger |
| `done.json` / `achievements_done.json` | færdige spil (så du kan stoppe og fortsætte) |
| `claimed_free.json` | hentede og oversprungne gratispakker, aktiveringstæller |
| `free_cache.json`, `appdetails_cache.json`, `license_kinds_cache.json`, `store_tags_cache.json`, `prices_cache.json` | cacher med data fra Steam-butikken; `free_cache.json` og `appdetails_cache.json` gemmes læseligt, én post pr. linje (0.9.5) |
| `steam_catalog.json` (1.1.9) | alle cacher i deres egen mappe (standard `<data folder>\cache`, kan ændres i indstillingerne); nyt i 1.1.9: `steam_catalog.json` = hver app på Steam med dens præstationstal |
| `steam_cache.db` (1.3.1) | hver cache i én SQLite-fil i cachemappen (katalog, profilkontrol, søgningen i Gratispakker, butiksdata, priser, tags, licenstyper); JSON-cacherne ovenfor overtages én gang og slettes derefter. *Indstillinger → Cacheadministration*: opdater, slet, eksportér som JSON, kun i hukommelsen |
| `store_pictures.db` (2.1.4) | Spilbilleder (Steam, SteamGridDB) |
| `library_cache`, `family`, `wishlist_cache`, `inventory_cache`, `market_prices`, `trade_stock`, `mod_releases` / `steam_cache.db` (2.1.4) | Spilliste, Steam-familie, Ønskeliste, Lager, Markedspriser, Byttebottens lager, Nyeste mod-versioner |
| `ping_history` / `steam_cache.db` (2.3.3) | Pinghistorik. Hvor længe telefon og pc var om at svare hinanden. Telefonappen viser den. Den findes kun her, så »Opdater« ændrer intet, og sletning er endelig. |
| `net_history` / `steam_cache.db` (2.8.5) | Internettets udfald: start, slut, længde, og hvad sammenligningen med Steam viste. De findes kun her, så sletning er endelig. |
| `store_pictures.db` (1.7.4) | Billeder fra hele Steam-butikken, kun hvis du har slået dem til |
| `family.json` (1.6.9) | Steam-familie: medlemmer, delte spil, senest spillet |
| `changelog_cache` / `steam_cache.db` (2.1.3) | Ændringslog, hentet fra GitHub |
| `steam_packages` / `steam_cache.db` (2.1.9) | Pakkekatalog: hver pakke på Steam: navn, pris, indhold, også dem uden for butikken. Opdater spørger efter priser og ændringer og sletter intet. |
| `price_history` / `steam_cache.db` (2.3.8) | Prishistorik: hvad genstande har kostet, og hvad dit lager har været værd. Opdater mærker den som gammel, og næste gang du kigger, spørges Steam igen; intet går tabt. |
| `inventory_log` / `steam_cache.db` (2.4.0) | Lagerets historik: Hvor mange af hver genstand du havde og hvornår, med priser. Den findes kun her, så »Opdater« ændrer intet, og sletning er endelig. |
| `market_catalog` / `steam_cache.db` (2.3.8) | Steams marked: hver genstand på Steams marked med pris og tilbud. Opdater går markedet igennem igen og sletter intet. |
| `market_history.db` (2.4.4) | Markedets prishistorik: Hvad hver genstand på Steams marked har kostet, i sin egen fil (market_history.db). Opdatering fortsætter med at hente det, der mangler. |
| `card_swaps` / `steam_cache.db` (2.6.5) | Din venneliste og byttekortene hos de personer, du har sammenlignet med. |
| `friend_hours` / `steam_cache.db` (3.1.2) | Din venneliste og dine venners timer i deres spil, som Steam viser dem til alle. Dine venners navne og timer går så fra denne pc til telefonen, altid over den krypterede linje. Telefonen gemmer intet af det. (3.2.1) |
| `friend_achievements` / `steam_cache.db` (3.2.6) | Hvor mange præstationer dine venner har i deres spil, som Steam viser dem til alle. Dine venners navne og deres præstationer går så fra denne pc til telefonen, altid over den krypterede linje. Steam viser alligevel begge dele til alle, og telefonen gemmer intet af det. |
| `ng_groups`, `ng_people` / `config.json` (3.6.7) | Dine gemte grupper til spilleaftenen: et navn og SteamID'erne på de venner, der er med, og hvem der sidst havde hak. Hvad butikken siger om et spil, gemmes i nogle timer. Det bliver på denne pc. Dine venners navne, og hvilke spil de har, går så fra denne pc til telefonen, altid over den krypterede linje. Steam viser alligevel begge dele til alle, og telefonen gemmer intet af det. |
| `purchases.json` (3.3.0) | Dine køb på Steam: dag, navn, pris og transaktionens nummer, og hvilket spil du valgte til et navn. Ingen betalingsoplysninger. Det bliver på denne pc. |
| `card_watch.json` (3.3.1) | For hver Steam-konto: hvornår Kortvagten sidst kiggede, hvilke spil der havde kort tilbage, og hvilke du selv stoppede. Det bliver på denne pc. |
| `wish_prices.json` (3.3.3) | For hver Steam-konto: dine ønskepriser, de laveste priser på spillene på din ønskeliste, og hvilke tilbud du har fået besked om. Det bliver på denne pc. |
| `steam_level.json` (3.3.5) | For hver Steam-konto: dit niveau, din XP dag for dag, og hvor mange emblemer du har. Det bliver på denne pc. |
| `steam_check.json` (3.3.7) | Hvad der blev af hver forespørgsel til Steam, hvor længe svaret var undervejs, hvornår det sidst var i orden, og for hvilken Steam-konto. Aldrig hvad svarene siger. Det bliver på denne pc. |
| `shot_guard.json` (3.3.8) | Hvilke skærmbilleder der blev kopieret, under hvilke navne, og hvert spils mappe. Ingen billeder. Det bliver på denne pc. |
| `room_guard.json` (3.4.0) | Hvilke drev der blev meldt som næsten fulde, og hvornår. Det bliver på denne pc. |
| `play_diary.json` (3.4.1) | Hvilke spil du selv spillede, fra hvornår til hvornår. Det bliver på denne pc; parrede telefoner kan se det, medmindre du slår det fra. |
| `trophies.json` (3.4.3) | Dine oplåste præstationer med deres navne, og hvor sjældne de er, én liste pr. Steam-konto. Det bliver på denne pc; parrede telefoner kan se det, medmindre du slår det fra. |
| `shame_pile.json` (3.4.4) | De tilstande, du selv har sat, og hvor høj bunken var hver dag, pr. Steam-konto. Det bliver på denne pc; parrede telefoner kan se det, medmindre du slår det fra. |
| `gone_games.json` (3.4.7) | Hvad Steams butik sidst sagde om hvert af dine spil, siden hvornår et spil er væk, og de seneste ændringer, pr. Steam-konto. Det bliver på denne pc; parrede telefoner kan se listen, medmindre du slår det fra. |
| `addons.json` (3.4.9) | DLC'erne til dine spil, deres senest kendte priser, hvilke af dem du ejer, og hvilke der er nye, pr. Steam-konto. Det bliver på denne pc; parrede telefoner kan se listerne, medmindre du slår det fra. |
| `launch_options.json` (3.5.0) | Steams startparametre, som programmet sidst læste dem, hvad der venter på at blive skrevet, og det seneste års ændringer, pr. Steam-konto. Mappen `launch_backups` ved siden af indeholder kopier af Steams fil fra før hver skrivning. Begge kan indeholde adgangskoder, hvis du har skrevet nogle i en startparameter. De bliver på denne pc. |
| `players_now.json` (3.5.2) | Hvor mange der spillede hvert af dine spil: det seneste tal, det bedste tal for hver dag, det højeste, der er set, og beskederne om dem. Steam spørges kun om tallet for et spil, aldrig med din konto. |
| `cloud_saves.json` (3.5.3) | Hvilke af dine spil der har filer i Steam Cloud, hvor mange og hvor store, og hvilke af dem der blev kopieret hvornår. Selve kopierne ligger i den mappe, du har valgt. Programmet spørger Steams egen side med dit weblogin, og ingen andre får det at vide. |
| `jotter.json` (3.5.5) | Hvad du har skrevet om hvert spil, din bedømmelse, om det er fastgjort, og hvornår du sidst ændrede det. For slettede noter gemmes kun tidspunktet, så en ældre kopi ikke bringer dem tilbage. Intet af det går til Steam eller nogen andre steder hen. |
| `other_shops.json` (3.5.6) | Spillene fra de andre butikker, som de sidst blev læst: navn, butik, om det er installeret, dine timer dér, og hvilke træffere du allerede har fået besked om. Ingen mapper og ingen logins. Intet af det går til Steam, til butikkerne eller nogen andre steder hen. |
| `companions.json` (3.5.8) | De programmer, du har tilføjet: navn, fil, startparametre, mappe, spil, og hvad der sker til sidst, plus historikken over starter og slutninger. Bliver på denne pc; telefoner får kun navne og tilstande. |
| `mod_watch.json` (3.5.9) | Dine Workshop-mods: nummer, navn, spil, størrelse, seneste ændring, siden hvornår en er forsvundet, og hvilke der har en kopi. Bliver på denne pc; Steam spørges kun med modsenes numre. Kopierne ligger i den mappe, du har valgt. |
| `languages/` (3.6.0) | Sprog, du har hentet senere. Programmet henter dem fra GitHub. Du kan lægge dine egne sprogfiler dér, og opdateringer lader dem være i fred (3.6.5). |
| `downloads.json` (3.4.6) | Hvilke spil Steam har downloadet, med størrelse, varighed og hastighed, i et år, medmindre du vælger andet. Det bliver på denne pc; parrede telefoner kan se det, medmindre du slår det fra. |
| `friend_status.json` (3.2.9) | Din Steam-status fra før kørslen, for hver Steam-konto, så den kommer tilbage selv efter et nedbrud. Det bliver på denne pc. |
| `card_buy` / `steam_cache.db` (3.2.7) | Dine emblemer, kortene i dem, og hvad de manglende koster på markedet. |
| `game_news` / `steam_cache.db` (3.2.4) | titler og de første ord i de seneste indlæg om dine spil. Tømmes den, fyldes den igen af sig selv; læst-mærker og stjerner bliver. |
| `market_watch.json` (2.6.1) | Huskeliste / Prisalarm |
| `own_games.json` (1.7.2) | dine egne spil fra de seneste minutter, så det næste program ikke tror, de kører på en anden enhed |
| `eta_stats.json` | hvad tidsskønnet har lært |
| `window_python.json` | hvor vinduet var sidst (skærm, placering, størrelse, maksimeret/fuld skærm) |
| `first_seen.json` | hvornår et spil dukkede op første gang (refunderingsbeskyttelse) |
| `own_prices.json` | dine egne priser (målet pris pr. time) |
| `own_times.json` (1.6.4) | dine egne gennemspilningstider |
| `rank_hunter.json` (1.9.5) | målt samlet spilletid og det seneste svar fra Steam Ladder; din plads ved hvert opslag (2.9.2) |
| `free_watch.json`, `wishlist_alerts.json` | hukommelse for Vagten og tilbudsalarmen |
| `release_calendar.json` (2.8.1) | udgivelseskalenderens datoer, hvad der allerede er meldt, spil på lydløs |
| `news_marks.json` (3.2.4) | Nyheder om dine spil: hvilke opslag du har læst, spil med stjerne og skjulte spil |
| `perfect_games.json` (3.2.0) | spil på 100 % med deres antal præstationer, og hvilke af dem der mistede det |
| `free_live.json` (1.8.4) | live-fund og gratispakker, der ikke er ude endnu (Steams liste over ændringer) |
| `phone_push.json` (1.8.8) | push-beskeder, der stadig venter, dagens antal og tidspunktet for offline-alarmen |
| `morning_report.json` (1.9.6) | Billede af dit bibliotek til godmorgenrapporten og den seneste rapport |
| `messenger.json`, `messenger_post.json` (2.5.8) | Messenger: denne pc's nøgler og chats, krypteret, og forseglede breve, der stadig venter på deres læser |
| `rgb_restore.json` (2.0.9) | Den gamle pc-belysning, så den kan komme tilbage; kun der, mens programmet styrer den |
| `steam_login_profile/phone_login.json` (2.0.3) | Steam-login med telefonen: Gem dette login krypteret, og forny det af sig selv |
| `keys_redeemed.json` | indløste nøgler, **maskeret** |
| `remote_tls_cert.pem`, `remote_tls_key.pem`, `remote_tls.json` | telefonfjernbetjeningens certifikat |
| `steam_idle.log` (+ dele) | logfil |
| `self_destruct_….log` (2.6.6) | Selvdestruktionstilstand: nedbrudslogs, én pr. kørsel |
| `self_destruct_backup/` (2.6.6) | Selvdestruktionstilstand: kopier af indstillinger, lister og databaser fra før de seneste tre starter |
| `accounts/` (1.5.9) | lister og indstillinger for de konti, der ikke er i brug, én mappe pr. konto, hemmeligheder krypteret; `steam_backup/` indeholder sikkerhedskopierne af Steams indstillinger. Overførselspakken indeholder kun logindata for den konto, der er i brug |
| `version_backups/`, `version_back_*.json` (2.2.0) | Nedgradering: Kopiér indstillinger og lister før en nedgradering |
| `screenshots/` (1.6.3) | sikkerhedskopier af slettede skærmbilleder (`shots_backup_dir` ændrer mappen). Navne på Workshop-elementer hentes fra Steam uden din konto og gemmes i cachen |
| `control_….json` (1.5.5) | hvordan kommandolinjen finder det kørende program (port og engangsnøgle, kan kun læses af dig, slettes, når programmet slutter) |
| `savegames/`, `collections_backup/` | sikkerhedskopier, også de automatiske (3.3.4) |
| `location.json` (pr. bruger) | hvilken datamappe der er aktiv |

## Læselige, sorterede filer (1.1.7)

Alle JSON-filer gemmes læseligt, én post pr. linje, med posterne sorteret fra A til Å og fra 0 til uendelig (AppID'er efter værdi: 9, 10, 100). En ny post, for eksempel et nytjekket spil, lægges på sin plads i stedet for til sidst. Lister, hvor rækkefølgen betyder noget (samlingsregler, søgeresultater, tidslinjer), beholder deres rækkefølge. Logfilen ændres ikke.

## Sikker lagring og gendannelse (1.0.2)

- Hver fil skrives først til en midlertidig fil med et unikt navn, kontrolleres og skiftes først derefter ind. Et nedbrud, et strømsvigt eller en fuld disk lader den forrige version være urørt.
- Før hver lagring beholdes den seneste gode version som `<file>.bak` (én kopi pr. fil). Hvis en fil er beskadiget ved start, gendanner programmet den automatisk fra `.bak`, gemmer den beskadigede som `<file>.corrupt` og siger det til dig.
- Hvis en lagring mislykkes (fuld disk, ingen skriveadgang), ser du en tydelig besked – den vises aldrig som gemt.

## Hvad går hvorhen

- Programmet taler **kun** med Steam (butik, fællesskab, Web API) og – hvis du bruger det – IsThereAnyDeal/SteamGridDB/SteamCardExchange/IGDB/ProtonDB/Steam Ladder og GitHub (opdateringstjek).
- Hvis du vælger push til opdateringer (1.8.5), også med ntfy.sh: Den ser din IP-adresse og programmets version. Andet får den ikke fra programmet.
- Ingen telemetri, ingen konto hos os, ingen sky.
- Telefonfjernbetjening: telefon ↔ pc direkte, krypteret.
- Telefonfjernbetjening på farten (2.1.6, kun hvis du sætter den op): Forseglede beskeder går gennem din egen Cloudflare-konto. Cloudflare ser internetadresser, tidspunkt og størrelse, men ikke indholdet.
- Internet og IP-adresser (2.8.5): Spørger Cloudflare, hvilken adresse denne pc kommer fra, og kun mens nogen ser på oversigten på pc'en eller telefonen. Andet sendes ikke.
- Notifikationer direkte fra telefonappen (2.3.7): Notifikationer er valgfrie. Appen spørger selv din pc efter nyt. Kun hvis du lægger en Apple-push-nøgle i din egen Cloudflare-postkasse, gemmer den postkasse denne iPhones push-adresse, og Apple leverer en kort, generel besked; der er ingen navne på spil i den. Den separate app ntfy er en anden vej med sine egne regler.
- Messenger (2.5.8): Hver besked forsegles på den enhed, der sender, og åbnes kun på dem, der modtager (HPKE med X25519 og AES-256, signeret med Ed25519). Hverken Cloudflare kan læse den eller, mellem to telefoner, pc'en i midten. Pc'en ser, hvem der skriver til hvem og hvornår, og cirka hvor meget. Cloudflare ser kun, at noget passerer forbi.
- Programmets indstillinger på telefonen (2.9.8): **Stadig kun på pc'en:** tabeller, logins, knapper, designet og nogle få ting, der kunne låse dig ude. Adgangskoder og nøgler rejser aldrig, telefonen ser kun, om der er gemt en. Mere følger trin for trin.
- Messenger (2.9.5): Med de samme indstillinger på alle enheder fortæller dem, der er med, hinanden deres indstillinger, forseglet som enhver besked. Ingen er med uden et ja på selve enheden. Den, der er med, kan også ændre indstillinger for de andre, for eksempel hvornår gamle beskeder slettes.
- Nyheder til Discord, Telegram, Home Assistant eller din egen adresse (2.6.0, kun hvis du sætter det op): Beskeden går derhen direkte fra din pc. Discord og Telegram kan læse den og se din IP-adresse. Navne på spil kan udelades.
- Gratis spil hos Epic, GOG og Prime Gaming (2.6.4, kan slås fra): Appen læser offentlige sider hos Epic, GOG og Amazon uden at logge på og uden cookies. Butikkerne ser din IP-adresse; Epic og GOG får også de to bogstaver for dit land.
- Steam Replay (2.6.8, kan slås fra): Når du åbner årets tilbageblik, spørger appen Steam efter dit Replay med dit Steam-login eller din Web API-nøgle. Forespørgslen går kun til Steam, og intet af svaret gemmes.
- Hentning af en skrifttype (3.6.1): Først når du trykker på »Hent«, henter programmet filen hos Google (fonts.gstatic.com, og fonts.google.com, hvis den er flyttet). Google ser så din IP-adresse, og hvilken skrifttype det er. Uden det klik bliver ingen spurgt.

## Hemmeligheder

- **Steam-adgangskode:** aldrig nødvendig, aldrig gemt.
- **Alle andre hemmeligheder** (API-nøgle, parring af telefonen, AI-nøgle, nøgle til IsThereAnyDeal/SteamGridDB, husket Steam-login): i `config.json`, krypteret med AES-256-GCM (`sia1:…`). Hovednøglen ligger i systemets boks (Windows DPAPI, macOS-nøglering, Linux Secret Service) eller, hvis der ikke er en, i en nøglefil, som kun du kan læse (`master_key.json`). Loggen skjuler nøgler, cookies og koder automatisk.
- **Ny pc eller konto (1.3.6):** *Indstillinger → Kryptering og overførsel → Opret overførselspakke*, vælg en adgangskode, kopiér datamappen og pakken, og vælg så *Importér overførselspakke* på den nye pc.
- Del ikke `config.json` eller skærmbilleder af indstillingerne.

## Slet alt

Afinstaller programmet, og slet så `Documents/Steam Idle Automation` og mappen med hovednøglen: Windows `%LOCALAPPDATA%\SteamIdleAutomation`, macOS `~/Library/Application Support/SteamIdleAutomation` (plus posten `SteamIdleAutomation` i nøgleringen), Linux `~/.config/SteamIdleAutomation`.

## Et kig ind i steam_cache.db (1.3.1)

`steam_cache.db` er en almindelig SQLite-fil, så ethvert SQLite-program kan åbne den. Det gratis [DB Browser for SQLite](https://sqlitebrowser.org) fungerer godt:

1. Installér DB Browser for SQLite, og vælg *File → Open Database Read Only…*, og vælg så `steam_cache.db` i din cachemappe (*Indstillinger → Cachemappe → Åbn*). Skrivebeskyttet er sikkert, mens appen kører.
2. Fanen *Browse Data*, tabellen `docs`: `doc` er cachen (for eksempel `steam_catalog`), `key` posten (ofte et AppID), `value` posten som JSON. Skriv i filterrækken over en kolonne for at søge, for eksempel `steam_catalog` under `doc` og `620` under `key`.
3. Tabellen `doc_info` viser, hvornår hver cache sidst blev ændret, tabellen `meta` formatets version og tidspunktet for hver caches seneste opdatering.
4. Fanen *Execute SQL* svarer på spørgsmål, for eksempel `SELECT key, value FROM docs WHERE doc='prices_cache' LIMIT 50;`.
5. Vil du hellere have én almindelig fil? *Indstillinger → Cacheadministration → Eksportér som JSON* skriver den valgte cache til `<cache folder>\export\<cache>.json`. Redigér ikke databasen, mens appen kører.
