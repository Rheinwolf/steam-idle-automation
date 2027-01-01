# Data och integritet

## Var finns mina data?

Som standard i **`Documents/Steam Idle Automation`** – gemensamt för alla versioner. *Inställningar → Datamapp* kan byta till: bredvid programmet (portabelt), systemets mapp för appdata eller valfri mapp. Befintliga filer kopieras över, inget raderas.

## Filer

| Fil | Innehåll |
|---|---|
| `config.json` | alla inställningar |
| `done.json` / `achievements_done.json` | färdiga spel (så att du kan stoppa och fortsätta) |
| `claimed_free.json` | inlösta och överhoppade gratispaket, räknare för aktiveringar |
| `free_cache.json`, `appdetails_cache.json`, `license_kinds_cache.json`, `store_tags_cache.json`, `prices_cache.json` | cacheminnen med Steams butiksdata; `free_cache.json` och `appdetails_cache.json` sparas läsbart, en post per rad (0.9.5) |
| `steam_catalog.json` (1.1.9) | alla cacheminnen, i en egen mapp (standard `<data folder>\cache`, går att ändra i inställningarna); nytt i 1.1.9: `steam_catalog.json` = varje app på Steam med sitt prestationsantal |
| `steam_cache.db` (1.3.1) | varje cache i en SQLite-fil i cachemappen (katalog, profilkontroll, Free Packages-sökning, butiksuppgifter, priser, taggar, licenstyper); JSON-cacheminnena ovan tas över en gång och raderas sedan. *Inställningar → Cachehantering*: uppdatera, radera, exportera som JSON, bara i minnet |
| `store_pictures.db` (2.1.4) | Spelbilder (Steam, SteamGridDB) |
| `library_cache`, `family`, `wishlist_cache`, `inventory_cache`, `market_prices`, `trade_stock`, `mod_releases` / `steam_cache.db` (2.1.4) | Spellista, Steam-familj, önskelista, förråd, marknadspriser, bytesbotens lager, moddarnas nyaste versioner |
| `ping_history` / `steam_cache.db` (2.3.3) | Pinghistorik. Hur länge telefon och dator behövde för att svara varandra. Telefonappen visar den. Den finns bara här, så ”Uppdatera” ändrar inget, och raderas den är den borta för gott. |
| `net_history` / `steam_cache.db` (2.8.5) | Internetavbrott: början, slut, längd och vad jämförelsen med Steam visade. Det finns bara här, så raderas det är det borta för gott. |
| `store_pictures.db` (1.7.4) | Bilder från hela Steam-butiken, bara om du har slagit på dem |
| `family.json` (1.6.9) | Steam-familj: medlemmar, delade spel, senast spelat |
| `changelog_cache` / `steam_cache.db` (2.1.3) | Ändringslogg, hämtad från GitHub |
| `steam_packages` / `steam_cache.db` (2.1.9) | Paketkatalog: varje paket på Steam: namn, pris, innehåll, också de utanför butiken. Uppdatera frågar efter priser och ändringar och raderar inget. |
| `price_history` / `steam_cache.db` (2.3.8) | Prishistorik: vad föremål kostade förut och vad ditt förråd var värt. Uppdatera märker den som gammal, nästa gång du tittar tillfrågas Steam igen; inget går förlorat. |
| `inventory_log` / `steam_cache.db` (2.4.0) | Förrådets historik: Hur många du hade av varje föremål och när, med priser. Den finns bara här, så ”Uppdatera” ändrar inget, och raderas den är den borta för gott. |
| `market_catalog` / `steam_cache.db` (2.3.8) | Steam-marknaden: varje föremål på Steam-marknaden med pris och annonser. Uppdatera går igenom marknaden igen och raderar inget. |
| `market_history.db` (2.4.4) | Marknadens prishistorik: Vad varje föremål på Steam-marknaden kostade förut, i en egen fil (market_history.db). Uppdatering fortsätter hämta det som saknas. |
| `card_swaps` / `steam_cache.db` (2.6.5) | Din vänlista och samlarkorten hos dem du har jämfört med. |
| `friend_hours` / `steam_cache.db` (3.1.2) | Din vänlista och dina vänners timmar i deras spel, som Steam visar dem för alla. Dina vänners namn och timmar går då från den här datorn till telefonen, alltid över den krypterade linjen. Telefonen sparar inget av det. (3.2.1) |
| `friend_achievements` / `steam_cache.db` (3.2.6) | Hur många prestationer dina vänner har i sina spel, som Steam visar dem för alla. Dina vänners namn och prestationer går då från den här datorn till telefonen, alltid över den krypterade linjen. Steam visar ändå båda för alla, och telefonen sparar inget av det. |
| `ng_groups`, `ng_people` / `config.json` (3.6.7) | Dina sparade grupper för spelkvällen: ett namn och SteamID för vännerna i den, och vilka som var ikryssade senast. Det butiken säger om ett spel sparas i några timmar. Det stannar på den här datorn. Dina vänners namn och vilka spel de har går då från den här datorn till telefonen, alltid över den krypterade linjen. Steam visar ändå båda för alla, och telefonen sparar inget av det. |
| `purchases.json` (3.3.0) | Dina Steam-köp: dag, namn, pris och transaktionens nummer, och vilket spel du valde för ett namn. Inga betalningsuppgifter. Det stannar på den här datorn. |
| `card_watch.json` (3.3.1) | För varje Steam-konto: när kortvakten tittade senast, vilka spel som hade kort kvar och vilka du stoppade för hand. Det stannar på den här datorn. |
| `wish_prices.json` (3.3.3) | För varje Steam-konto: dina önskepriser, de lägsta priserna för spelen på din önskelista och vilka erbjudanden du har fått veta om. Det stannar på den här datorn. |
| `steam_level.json` (3.3.5) | För varje Steam-konto: din nivå, din XP dag för dag och hur många märken du har. Det stannar på den här datorn. |
| `steam_check.json` (3.3.7) | Vad som hände med varje fråga till Steam, hur lång tid svaret tog, när det senast gick bra och för vilket Steam-konto. Aldrig vad svaren säger. Det stannar på den här datorn. |
| `shot_guard.json` (3.3.8) | Vilka skärmbilder som kopierades, under vilka namn, och varje spels mapp. Inga bilder. Det stannar på den här datorn. |
| `room_guard.json` (3.4.0) | Vilka enheter som rapporterades som nästan fulla, och när. Det stannar på den här datorn. |
| `play_diary.json` (3.4.1) | Vilka spel du spelade själv, från när till när. Det stannar på den här datorn; kopplade telefoner kan titta på det om du inte stänger av det. |
| `trophies.json` (3.4.3) | Dina upplåsta prestationer med namn och hur sällsynta de är, en lista per Steam-konto. Den stannar på den här datorn; kopplade telefoner kan titta på den om du inte stänger av det. |
| `shame_pile.json` (3.4.4) | Lägena du satte för hand och hur hög högen var varje dag, per Steam-konto. Det stannar på den här datorn; kopplade telefoner kan titta på det om du inte stänger av det. |
| `gone_games.json` (3.4.7) | Vad Steams butik senast sade om vart och ett av dina spel, sedan när ett spel är borta och de senaste ändringarna, per Steam-konto. Det stannar på den här datorn; kopplade telefoner kan titta på listan om du inte stänger av det. |
| `addons.json` (3.4.9) | Dina spels DLC, deras senast kända priser, vilka av dem du äger och vilka som är nya, per Steam-konto. Det stannar på den här datorn; kopplade telefoner kan titta på listorna om du inte stänger av det. |
| `launch_options.json` (3.5.0) | Steams startalternativ som programmet senast läste dem, vad som väntar på att skrivas och det senaste årets ändringar, per Steam-konto. Mappen `launch_backups` bredvid har kopior av Steams fil från före varje skrivning. Båda kan innehålla lösenord om du har lagt in sådana i ett startalternativ. De stannar på den här datorn. |
| `players_now.json` (3.5.2) | Hur många som spelade vart och ett av dina spel: det senaste antalet, det högsta varje dag, det högsta som setts och meddelandena om dem. Steam tillfrågas bara om antalet för ett spel, aldrig med ditt konto. |
| `cloud_saves.json` (3.5.3) | Vilka av dina spel som har filer i Steam Cloud, hur många och hur stora, och vilka av dem som kopierades när. Själva kopiorna finns i mappen du valde. Programmet frågar Steams egen sida med din webbinloggning, och ingen annan får veta det. |
| `jotter.json` (3.5.5) | Vad du skrev om varje spel, ditt betyg, om det är fäst och när du senast ändrade det. För raderade anteckningar stannar bara tiden, så att en äldre kopia inte tar tillbaka dem. Inget av det går till Steam eller någon annanstans. |
| `other_shops.json` (3.5.6) | De andra butikernas spel så som de lästes senast: namn, butik, om de är installerade, dina timmar där och vilka träffar du redan fått veta om. Inga mappar och inga inloggningar. Inget av det går till Steam, till butikerna eller någon annanstans. |
| `companions.json` (3.5.8) | Programmen du lade till: namn, fil, startalternativ, mapp, spel och vad som händer vid slutet, plus historiken över starter och slut. Stannar på den här datorn; telefoner får bara namn och lägen. |
| `mod_watch.json` (3.5.9) | Dina Workshop-moddar: nummer, namn, spel, storlek, senaste ändring, sedan när en är försvunnen och vilka som har en kopia. Stannar på den här datorn; Steam tillfrågas bara med moddarnas nummer. Kopiorna ligger i mappen du valde. |
| `languages/` (3.6.0) | Språk som du hämtat senare. Programmet hämtar dem från GitHub. Du kan lägga egna språkfiler där, och uppdateringar lämnar dem i fred (3.6.5). |
| `downloads.json` (3.4.6) | Vilka spel Steam har hämtat, med storlek, längd och hastighet, i ett år om du inte väljer annat. Det stannar på den här datorn; kopplade telefoner kan titta på det om du inte stänger av det. |
| `friend_status.json` (3.2.9) | Din Steam-status från före körningen, för varje Steam-konto, så att den kommer tillbaka även efter en krasch. Det stannar på den här datorn. |
| `card_buy` / `steam_cache.db` (3.2.7) | Dina märken, korten i dem och vad de som saknas kostar på marknaden. |
| `game_news` / `steam_cache.db` (3.2.4) | rubriker och de första orden i de senaste inläggen om dina spel. När det töms fylls det på igen; läsmarkeringar och stjärnor finns kvar. |
| `market_watch.json` (2.6.1) | Bevakningslista / prisalarm |
| `own_games.json` (1.7.2) | dina egna spel från de senaste minuterna, så att nästa program inte tar dem för en annan enhet |
| `eta_stats.json` | vad tidsberäkningen har lärt sig |
| `window_python.json` | var fönstret var senast (skärm, läge, storlek, maximerat/helskärm) |
| `first_seen.json` | när ett spel först dök upp (återbetalningsskydd) |
| `own_prices.json` | dina egna priser (mål för pris per timme) |
| `own_times.json` (1.6.4) | dina egna genomspelningstider |
| `rank_hunter.json` (1.9.5) | uppmätt total speltid och Steam Ladders senaste svar; din placering vid varje titt (2.9.2) |
| `free_watch.json`, `wishlist_alerts.json` | väktarens och rea-alarmets minne |
| `release_calendar.json` (2.8.1) | datum i släppkalendern, vad som redan rapporterats, tystade spel |
| `news_marks.json` (3.2.4) | Nyheter om dina spel: vilka inlägg du har läst, spel med stjärna och dolda spel |
| `perfect_games.json` (3.2.0) | spel på 100 % med antalet prestationer, och vilka av dem som förlorade det |
| `free_live.json` (1.8.4) | fynd i realtid och gratispaket som inte kommit ut ännu (Steams lista över ändringar) |
| `phone_push.json` (1.8.8) | pushmeddelanden som ännu väntar, dagens antal och offlinelarmets tid |
| `morning_report.json` (1.9.6) | En bild av ditt bibliotek för god morgon-rapporten, och den senaste rapporten |
| `messenger.json`, `messenger_post.json` (2.5.8) | Messenger: den här datorns nycklar och chattar, krypterade, och förseglade brev som ännu väntar på sin läsare |
| `rgb_restore.json` (2.0.9) | Datorns gamla belysning, så att den kan komma tillbaka; finns bara medan programmet styr den |
| `steam_login_profile/phone_login.json` (2.0.3) | Steam-inloggning med telefonen: behåll den här inloggningen krypterad och förnya den av sig själv |
| `keys_redeemed.json` | inlösta nycklar, **maskerade** |
| `remote_tls_cert.pem`, `remote_tls_key.pem`, `remote_tls.json` | telefonfjärrkontrollens certifikat |
| `steam_idle.log` (+ delar) | loggfil |
| `self_destruct_….log` (2.6.6) | Självförstöringsläge: kraschloggar, en per körning |
| `self_destruct_backup/` (2.6.6) | Självförstöringsläge: kopior av inställningar, listor och databaser från före de tre senaste starterna |
| `accounts/` (1.5.9) | listor och inställningar för kontona som inte används, en mapp per konto, hemligheter krypterade; `steam_backup/` har säkerhetskopiorna av Steam-inställningarna. Flyttpaketet innehåller bara inloggningsuppgifterna för kontot som används |
| `version_backups/`, `version_back_*.json` (2.2.0) | Nedgradering: kopia av inställningar och listor före en nedgradering |
| `screenshots/` (1.6.3) | säkerhetskopior av raderade skärmbilder (`shots_backup_dir` ändrar mappen). Namn på Workshop-föremål hämtas från Steam utan ditt konto och cachas |
| `control_….json` (1.5.5) | hur kommandoraden hittar programmet som körs (port och engångsnyckel, läsbar bara för dig, raderas när programmet avslutas) |
| `savegames/`, `collections_backup/` | säkerhetskopior, också de automatiska (3.3.4) |
| `location.json` (per användare) | vilken datamapp som är aktiv |

## Läsbara, sorterade filer (1.1.7)

Alla JSON-filer sparas läsbart, en post per rad, med posterna sorterade från A till Ö och från 0 till oändligheten (AppID efter värde: 9, 10, 100). En ny post, till exempel ett nykontrollerat spel, läggs på sin plats i stället för sist. Listor vars ordning har betydelse (samlingsregler, sökresultat, tidslinjer) behåller sin ordning. Loggfilen ändras inte.

## Säkert sparande och återställning (1.0.2)

- Varje fil skrivs först till en tillfällig fil med unikt namn, kontrolleras och byts först därefter in. En krasch, ett strömavbrott eller en full disk lämnar den förra versionen orörd.
- Före varje sparning behålls den senaste fungerande versionen som `<file>.bak` (en kopia per fil). Om en fil är skadad vid start återställer programmet den automatiskt från `.bak`, behåller den skadade som `<file>.corrupt` och säger det till dig.
- Om en sparning misslyckas (full disk, ingen skrivrätt) ser du ett tydligt meddelande – den visas aldrig som sparad.

## Vad går vart

- Programmet talar **bara** med Steam (butik, gemenskap, Web API) och – om du använder dem – IsThereAnyDeal/SteamGridDB/SteamCardExchange/IGDB/ProtonDB/Steam Ladder och GitHub (uppdateringskontroll).
- Om du väljer push för uppdateringar (1.8.5), också med ntfy.sh: den ser din IP-adress och programmets version. Inget annat får den från programmet.
- Ingen telemetri, inget konto hos oss, inget moln.
- Telefonfjärrkontroll: telefon ↔ dator direkt, krypterat.
- Telefonfjärrkontroll på språng (2.1.6, bara om du ställer in det): förseglade meddelanden går genom ditt eget Cloudflare-konto. Cloudflare ser internetadresser, tid och storlek, men inte innehållet.
- Internet och IP-adresser (2.8.5): Frågar Cloudflare från vilken adress den här datorn kommer, och bara medan någon tittar på översikten på datorn eller telefonen. Inget annat skickas.
- Aviseringar – direkt från telefonappen (2.3.7): Aviseringar är valfria. Appen frågar själv din dator efter nyheter. Bara om du lägger in en Apple-pushnyckel i din egen Cloudflare-brevlåda sparar den brevlådan den här iPhonens pushadress, och Apple levererar ett kort allmänt meddelande; spelnamn står inte i det. Den separata appen ntfy är ett annat sätt, med egna regler.
- Messenger (2.5.8): Varje meddelande förseglas på enheten som skickar och öppnas bara på dem som tar emot (HPKE med X25519 och AES-256, signerat med Ed25519). Varken Cloudflare eller, mellan två telefoner, datorn i mitten kan läsa det. Datorn ser vem som skriver till vem och när, och ungefär hur mycket. Cloudflare ser bara att något passerar.
- Programmets inställningar på telefonen (2.9.8): **Fortfarande bara på datorn:** tabeller, inloggningar, knappar, utseendet och några saker som skulle kunna låsa dig ute. Lösenord och nycklar reser aldrig, telefonen ser bara om ett är sparat. Mer följer steg för steg.
- Messenger (2.9.5): Med samma inställningar på alla enheter berättar de som är med sina inställningar för varandra, förseglade som varje meddelande. Ingen är med utan ett ja på själva enheten. Den som är med kan också ändra inställningar för de andra, till exempel när gamla meddelanden raderas.
- Nyheter till Discord, Telegram, Home Assistant eller en egen adress (2.6.0, bara om du ställer in det): meddelandet går dit direkt från din dator. Discord och Telegram kan läsa det och ser din IP-adress. Spelnamn kan utelämnas.
- Gratisspel hos Epic, GOG och Prime Gaming (2.6.4, går att stänga av): appen läser offentliga sidor hos Epic, GOG och Amazon, utan inloggning och utan kakor. Butikerna ser din IP-adress; Epic och GOG får också ditt lands två bokstäver.
- Steam Replay (2.6.8, går att stänga av): när du öppnar årsöversikten frågar appen Steam efter din Replay, med din Steam-inloggning eller din Web API-nyckel. Förfrågan går bara till Steam, och inget av svaret sparas.
- Hämta ett typsnitt (3.6.1): först när du trycker på ”Hämta” hämtar programmet filen från Google (fonts.gstatic.com, och fonts.google.com om den har flyttat). Google ser då din IP-adress och vilket typsnitt det är. Utan det klicket tillfrågas ingen.

## Hemligheter

- **Steam-lösenord:** behövs aldrig, sparas aldrig.
- **Alla andra hemligheter** (API-nyckel, telefonkoppling, AI-nyckel, nyckel till IsThereAnyDeal/SteamGridDB, sparad Steam-inloggning): i `config.json`, krypterade med AES-256-GCM (`sia1:…`). Huvudnyckeln ligger i systemets valv (Windows DPAPI, macOS nyckelring, Linux Secret Service) eller, om det saknas, i en nyckelfil som bara du kan läsa (`master_key.json`). Loggen döljer automatiskt nycklar, kakor och koder.
- **Ny dator eller nytt konto (1.3.6):** *Inställningar → Kryptering och flytt → Skapa flyttpaket*, välj ett lösenord, kopiera datamappen och paketet, och sedan *Importera flyttpaket* på den nya datorn.
- Dela inte `config.json` eller skärmbilder av inställningarna.

## Radera allt

Avinstallera programmet och radera sedan `Documents/Steam Idle Automation` och huvudnyckelns mapp: Windows `%LOCALAPPDATA%\SteamIdleAutomation`, macOS `~/Library/Application Support/SteamIdleAutomation` (plus posten `SteamIdleAutomation` i nyckelringen), Linux `~/.config/SteamIdleAutomation`.

## Titta in i steam_cache.db (1.3.1)

`steam_cache.db` är en vanlig SQLite-fil, så vilken SQLite-läsare som helst kan öppna den. Det kostnadsfria [DB Browser for SQLite](https://sqlitebrowser.org) fungerar bra:

1. Installera DB Browser for SQLite och välj *File → Open Database Read Only…*, välj sedan `steam_cache.db` i din cachemapp (*Inställningar → Cachemapp → Öppna*). Att bara läsa är säkert medan appen körs.
2. Fliken *Browse Data*, tabellen `docs`: `doc` är cachen (till exempel `steam_catalog`), `key` posten (ofta ett AppID), `value` posten som JSON. Skriv i filterraden ovanför en kolumn för att söka, till exempel `steam_catalog` under `doc` och `620` under `key`.
3. Tabellen `doc_info` visar när varje cache senast ändrades, tabellen `meta` formatets version och tiden för varje caches senaste uppdatering.
4. Fliken *Execute SQL* svarar på frågor, till exempel `SELECT key, value FROM docs WHERE doc='prices_cache' LIMIT 50;`.
5. Hellre en enda vanlig fil? *Inställningar → Cachehantering → Exportera som JSON* skriver den valda cachen till `<cache folder>\export\<cache>.json`. Ändra inte databasen medan appen körs.
