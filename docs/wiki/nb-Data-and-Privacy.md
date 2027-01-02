# Data og personvern

## Hvor er dataene mine?

Som standard i **`Documents/Steam Idle Automation`** – felles for alle versjoner. Under *Innstillinger → Datamappe* kan du bytte til: ved siden av programmet (flyttbar), systemets mappe for appdata eller en hvilken som helst mappe du velger. Eksisterende filer kopieres over, ingenting slettes.

## Filer

| Fil | Innhold |
|---|---|
| `config.json` | alle innstillinger |
| `done.json` / `achievements_done.json` | ferdige spill (så du kan stoppe og fortsette) |
| `claimed_free.json` | gratispakker som er løst inn og hoppet over, aktiveringsteller |
| `free_cache.json`, `appdetails_cache.json`, `license_kinds_cache.json`, `store_tags_cache.json`, `prices_cache.json` | hurtigbuffere av Steams butikkdata; `free_cache.json` og `appdetails_cache.json` lagres lesbart, én oppføring per linje (0.9.5) |
| `steam_catalog.json` (1.1.9) | alle hurtigbuffere, i sin egen mappe (standard `<data folder>\cache`, kan endres i innstillingene); nytt i 1.1.9: `steam_catalog.json` = hver app på Steam med prestasjonstallet sitt |
| `steam_cache.db` (1.3.1) | hver hurtigbuffer i én SQLite-fil i buffermappen (katalog, profilkontroll, søket i Gratispakker, butikkdetaljer, priser, merkelapper, lisenstyper); JSON-bufferne ovenfor tas over én gang og slettes så. *Innstillinger → Administrasjon av hurtigbuffere*: oppdater, slett, eksporter som JSON, bare i minnet |
| `store_pictures.db` (2.1.4) | Spillbilder (Steam, SteamGridDB) |
| `library_cache`, `family`, `wishlist_cache`, `inventory_cache`, `market_prices`, `trade_stock`, `mod_releases` / `steam_cache.db` (2.1.4) | Spilliste, Steam-familie, Ønskeliste, Lager, Markedspriser, Byttebotens lager, Nyeste moddversjoner |
| `ping_history` / `steam_cache.db` (2.3.3) | Pinghistorikk. Hvor lang tid telefon og PC trengte på å svare hverandre. Telefonappen viser den. Den finnes bare her, så «Oppdater» endrer ingenting, og sletter du den, er det for godt. |
| `net_history` / `steam_cache.db` (2.8.5) | Internettbrudd: start, slutt, varighet og hva sammenligningen med Steam fant. Finnes bare her, så sletter du det, er det for godt. |
| `store_pictures.db` (1.7.4) | Bilder fra hele Steam-butikken, bare hvis du har slått dem på |
| `family.json` (1.6.9) | Steam-familie: medlemmer, delte spill, sist spilt |
| `changelog_cache` / `steam_cache.db` (2.1.3) | Endringslogg, lastet ned fra GitHub |
| `steam_packages` / `steam_cache.db` (2.1.9) | Pakkekatalog: hver pakke på Steam: navn, pris, innhold, også de utenfor butikken. «Oppdater» spør etter priser og endringer og sletter ingenting. |
| `price_history` / `steam_cache.db` (2.3.8) | Prishistorikk: hva gjenstander kostet før, og hva lageret ditt var verdt. «Oppdater» merker dem som gamle, og neste gang du ser etter, spørres Steam igjen; ingenting går tapt. |
| `inventory_log` / `steam_cache.db` (2.4.0) | Lagerets historikk: hvor mange du hadde av hver gjenstand, og når, med priser. Finnes bare her, så «Oppdater» endrer ingenting, og sletter du den, er det for godt. |
| `market_catalog` / `steam_cache.db` (2.3.8) | Steam-markedet: hver gjenstand på Steam-markedet med pris og tilbud. «Oppdater» går gjennom markedet igjen og sletter ingenting. |
| `market_history.db` (2.4.4) | Markedets prishistorikk: hva hver gjenstand på Steam-markedet kostet før, i en egen fil (market_history.db). «Oppdater» laster videre inn det som mangler. |
| `card_swaps` / `steam_cache.db` (2.6.5) | Vennelisten din og samlekortene til personene du sammenlignet med. |
| `friend_hours` / `steam_cache.db` (3.1.2) | Vennelisten din og timene vennene dine har i spillene sine, slik Steam viser dem til alle. Navnene og timene til vennene dine går da fra denne PC-en til telefonen, alltid over den krypterte forbindelsen. Telefonen lagrer ingenting av det. (3.2.1) |
| `friend_achievements` / `steam_cache.db` (3.2.6) | Hvor mange prestasjoner vennene dine har i spillene sine, slik Steam viser dem til alle. Navnene på vennene dine og prestasjonene deres går da fra denne PC-en til telefonen, alltid over den krypterte forbindelsen. Steam viser uansett begge deler til alle, og telefonen lagrer ingenting av det. |
| `ng_groups`, `ng_people` / `config.json` (3.6.7) | De lagrede gruppene dine til spillkvelden: et navn og SteamID-ene til vennene i den, og hvem som var krysset av sist. Det butikken sier om et spill, beholdes i noen timer. Det blir på denne PC-en. Navnene på vennene dine og hvilke spill de har, går da fra denne PC-en til telefonen, alltid over den krypterte forbindelsen. Steam viser uansett begge deler til alle, og telefonen lagrer ingenting av det. |
| `purchases.json` (3.3.0) | Steam-kjøpene dine: dag, navn, pris og transaksjonsnummer, og hvilket spill du valgte til et navn. Ingen betalingsopplysninger. Det blir på denne PC-en. |
| `card_watch.json` (3.3.1) | For hver Steam-konto: når kortvakten sist så etter, hvilke spill som hadde kort igjen, og hvilke du stoppet for hånd. Det blir på denne PC-en. |
| `wish_prices.json` (3.3.3) | For hver Steam-konto: ønskeprisene dine, de laveste prisene på spillene på ønskelisten din og hvilke tilbud du har fått beskjed om. Det blir på denne PC-en. |
| `steam_level.json` (3.3.5) | For hver Steam-konto: nivået ditt, XP-en din dag for dag og hvor mange merker du har. Det blir på denne PC-en. |
| `steam_check.json` (3.3.7) | Hva det ble av hvert spørsmål til Steam, hvor lang tid svaret tok, når det sist var i orden, og for hvilken Steam-konto. Aldri hva svarene sier. Det blir på denne PC-en. |
| `shot_guard.json` (3.3.8) | Hvilke skjermbilder som ble kopiert, under hvilke navn, og mappen til hvert spill. Ingen bilder. Det blir på denne PC-en. |
| `room_guard.json` (3.4.0) | Hvilke disker som ble meldt som nesten fulle, og når. Det blir på denne PC-en. |
| `play_diary.json` (3.4.1) | Hvilke spill du spilte selv, fra når til når. Det blir på denne PC-en; sammenkoblede telefoner kan se på det med mindre du slår det av. |
| `trophies.json` (3.4.3) | De opplåste prestasjonene dine med navnene sine og hvor sjeldne de er, én liste per Steam-konto. Det blir på denne PC-en; sammenkoblede telefoner kan se på det med mindre du slår det av. |
| `shame_pile.json` (3.4.4) | Tilstandene du satte for hånd, og hvor høy bunken var hver dag, per Steam-konto. Det blir på denne PC-en; sammenkoblede telefoner kan se på det med mindre du slår det av. |
| `gone_games.json` (3.4.7) | Hva Steams butikk sist sa om hvert av spillene dine, siden når et spill er borte, og de siste endringene, per Steam-konto. Det blir på denne PC-en; sammenkoblede telefoner kan se på listen med mindre du slår det av. |
| `addons.json` (3.4.9) | DLC-ene til spillene dine, de sist kjente prisene deres, hvilke av dem du eier, og hvilke som er nye, per Steam-konto. Det blir på denne PC-en; sammenkoblede telefoner kan se på listene med mindre du slår det av. |
| `launch_options.json` (3.5.0) | Steams startalternativer slik programmet leste dem sist, hva som venter på å bli skrevet, og endringene det siste året, per Steam-konto. Mappen `launch_backups` ved siden av inneholder kopier av Steams fil fra før hver skriving. Begge kan inneholde passord hvis du har satt noen inn i et startalternativ. De blir på denne PC-en. |
| `players_now.json` (3.5.2) | Hvor mange som spilte hvert av spillene dine: det siste tallet, det beste tallet hver dag, det høyeste som er sett, og meldingene om dem. Steam spørres bare om tallet til et spill, aldri med kontoen din. |
| `cloud_saves.json` (3.5.3) | Hvilke av spillene dine som har filer i Steam Cloud, hvor mange og hvor store, og hvilke av dem som ble kopiert når. Selve kopiene ligger i mappen du valgte. Programmet spør Steams egen side med nettinnloggingen din, og ingen andre får vite om det. |
| `jotter.json` (3.5.5) | Hva du skrev om hvert spill, vurderingen din, om det er festet, og når du endret det sist. For slettede notater blir bare tidspunktet, så en eldre kopi ikke henter dem tilbake. Ingenting av det går til Steam eller noe annet sted. |
| `other_shops.json` (3.5.6) | Spillene fra de andre butikkene slik de ble lest sist: navn, butikk, om de er installert, timene dine der, og hvilke treff du allerede har fått beskjed om. Ingen mapper og ingen innlogginger. Ingenting av det går til Steam, til butikkene eller noe annet sted. |
| `companions.json` (3.5.8) | Programmene du la til: navn, fil, startalternativer, mappe, spill og hva som skjer til slutt, pluss historikken over start og slutt. Blir på denne PC-en; telefoner får bare navn og tilstander. |
| `mod_watch.json` (3.5.9) | Workshop-moddene dine: nummer, navn, spill, størrelse, siste endring, siden når en er forsvunnet, og hvilke som har en kopi. Blir på denne PC-en; Steam spørres bare med numrene til moddene. Kopiene ligger i mappen du valgte. |
| `languages/` (3.6.0) | Språk du hentet senere. Programmet laster dem ned fra GitHub. Du kan legge egne språkfiler der, og oppdateringer lar dem være i fred (3.6.5). |
| `downloads.json` (3.4.6) | Hvilke spill Steam har lastet ned, med størrelse, varighet og hastighet, i et år med mindre du velger noe annet. Det blir på denne PC-en; sammenkoblede telefoner kan se på det med mindre du slår det av. |
| `friend_status.json` (3.2.9) | Steam-statusen din fra før kjøringen, for hver Steam-konto, så den kommer tilbake selv etter et krasj. Det blir på denne PC-en. |
| `card_buy` / `steam_cache.db` (3.2.7) | Merkene dine, kortene i dem og hva de som mangler, koster på markedet. |
| `game_news` / `steam_cache.db` (3.2.4) | titler og første ord av de siste innleggene om spillene dine. Tømmes den, fyller den seg selv igjen; lesemerker og stjerner blir værende. |
| `market_watch.json` (2.6.1) | Følgeliste / prisalarm |
| `own_games.json` (1.7.2) | dine egne spill fra de siste minuttene, så det neste programmet ikke tar dem for en annen enhet |
| `eta_stats.json` | hva tidsanslaget har lært |
| `window_python.json` | hvor vinduet var sist (skjerm, plassering, størrelse, maksimert/fullskjerm) |
| `first_seen.json` | når et spill dukket opp første gang (refusjonsvern) |
| `own_prices.json` | dine egne priser (mål for pris per time) |
| `own_times.json` (1.6.4) | dine egne gjennomspillingstider |
| `rank_hunter.json` (1.9.5) | målt samlet spilletid og det siste svaret fra Steam Ladder; plassen din hver gang det ble sett etter (2.9.2) |
| `free_watch.json`, `wishlist_alerts.json` | minnet til vakten og tilbudsalarmen |
| `release_calendar.json` (2.8.1) | datoene i lanseringskalenderen, hva som allerede er meldt, dempede spill |
| `news_marks.json` (3.2.4) | Nytt om spillene dine: hvilke innlegg du har lest, spill med en stjerne og skjulte spill |
| `perfect_games.json` (3.2.0) | spill på 100 % med prestasjonstallet sitt, og hvilke av dem som mistet det |
| `free_live.json` (1.8.4) | funn i sanntid og gratispakker som ikke er ute ennå (Steams liste over endringer) |
| `phone_push.json` (1.8.8) | push-meldinger som fortsatt venter, dagens antall og tidspunktet for frakoblingsalarmen |
| `morning_report.json` (1.9.6) | Et bilde av biblioteket ditt til God morgen-rapporten, og den siste rapporten |
| `messenger.json`, `messenger_post.json` (2.5.8) | Meldingsapp: nøklene og chattene til denne PC-en, kryptert, og forseglede brev som fortsatt venter på leseren sin |
| `rgb_restore.json` (2.0.9) | Den gamle PC-belysningen, så den kan komme tilbake; der bare mens programmet styrer den |
| `steam_login_profile/phone_login.json` (2.0.3) | Steam-innlogging med telefonen: behold denne innloggingen kryptert og forny den av seg selv |
| `keys_redeemed.json` | innløste nøkler, **maskert** |
| `remote_tls_cert.pem`, `remote_tls_key.pem`, `remote_tls.json` | sertifikatet til telefonfjernkontrollen |
| `steam_idle.log` (+ deler) | loggfil |
| `self_destruct_….log` (2.6.6) | Selvdestruksjonsmodus: krasjlogger, én per kjøring |
| `self_destruct_backup/` (2.6.6) | Selvdestruksjonsmodus: kopier av innstillinger, lister og databaser fra før de siste tre startene |
| `accounts/` (1.5.9) | lister og innstillinger til kontoene som ikke er i bruk, én mappe per konto, hemmeligheter kryptert; `steam_backup/` inneholder sikkerhetskopiene av Steam-innstillingene. Overføringspakken inneholder bare innloggingsdataene til kontoen som er i bruk |
| `version_backups/`, `version_back_*.json` (2.2.0) | Nedgradering: kopier innstillinger og lister før en nedgradering |
| `screenshots/` (1.6.3) | sikkerhetskopier av slettede skjermbilder (`shots_backup_dir` endrer mappen). Navn på Workshop-gjenstander spørres fra Steam uten kontoen din og hurtigbufres |
| `control_….json` (1.5.5) | hvordan kommandolinjen finner programmet som kjører (port og engangsnøkkel, kan bare leses av deg, slettes når programmet avsluttes) |
| `savegames/`, `collections_backup/` | sikkerhetskopier, også de automatiske (3.3.4) |
| `location.json` (per bruker) | hvilken datamappe som er aktiv |

## Lesbare, sorterte filer (1.1.7)

Alle JSON-filer lagres lesbart, én oppføring per linje, med oppføringene sortert fra A til Å og fra 0 til uendelig (AppID-er etter verdi: 9, 10, 100). En ny oppføring, for eksempel et nylig kontrollert spill, settes inn på plassen sin i stedet for til slutt. Lister der rekkefølgen betyr noe (samlingsregler, søkeresultater, tidslinjer), beholder rekkefølgen. Loggfilen endres ikke.

## Trygg lagring og gjenoppretting (1.0.2)

- Hver fil skrives først til en midlertidig fil med et unikt navn, kontrolleres, og først da byttes den inn. Et krasj, et strømbrudd eller en full disk lar den forrige versjonen være urørt.
- Før hver lagring beholdes den siste gode versjonen som `<file>.bak` (én kopi per fil). Er en fil skadet ved start, gjenoppretter programmet den automatisk fra `.bak`, tar vare på den skadede som `<file>.corrupt` og sier det til deg.
- Mislykkes en lagring (full disk, ingen skrivetilgang), ser du en tydelig melding – den vises aldri som lagret.

## Hva går hvor

- Programmet snakker **bare** med Steam (butikk, fellesskap, Web API) og – hvis du bruker det – IsThereAnyDeal/SteamGridDB/SteamCardExchange/IGDB/ProtonDB/Steam Ladder og GitHub (oppdateringskontroll).
- Velger du push for oppdateringer (1.8.5), også med ntfy.sh: den ser IP-adressen din og versjonen av programmet. Den får ingenting annet fra programmet.
- Ingen telemetri, ingen konto hos oss, ingen sky.
- Telefonfjernkontroll: telefon ↔ PC direkte, kryptert.
- Telefonfjernkontroll på farten (2.1.6, bare hvis du setter den opp): forseglede meldinger går gjennom din egen Cloudflare-konto. Cloudflare ser internettadresser, tidspunkt og størrelse, men ikke innholdet.
- Internett og IP-adresser (2.8.5): spør Cloudflare hvilken adresse denne PC-en kommer fra, og bare mens noen ser på oversikten på PC-en eller telefonen. Ingenting annet sendes.
- Varsler – rett fra telefonappen (2.3.7): varsler er valgfrie. Appen spør PC-en din etter nytt av seg selv. Bare hvis du legger en Apple-push-nøkkel i din egen Cloudflare-postkasse, tar den postkassen vare på push-adressen til denne iPhonen, og Apple leverer en kort, generell melding; navn på spill står ikke i den. Den egne appen ntfy er en annen vei, med sine egne regler.
- Meldingsapp (2.5.8): hver melding forsegles på enheten som sender, og åpnes bare på dem som mottar (HPKE med X25519 og AES-256, signert med Ed25519). Verken Cloudflare eller, mellom to telefoner, PC-en i midten kan lese den. PC-en ser hvem som skriver til hvem og når, og omtrent hvor mye. Cloudflare ser bare at noe går forbi.
- Programmets innstillinger på telefonen (2.9.8): **Fortsatt bare på PC-en:** tabeller, innlogginger, knapper, designet og noen få ting som kunne stenge deg ute. Passord og nøkler reiser aldri, telefonen ser bare om en er lagret. Mer følger trinn for trinn.
- Meldingsapp (2.9.5): med de samme innstillingene på alle enheter forteller de som er med, hverandre innstillingene sine, forseglet som hver melding. Ingen er med uten et ja på selve enheten. Den som er med, kan også endre innstillinger for de andre, for eksempel når gamle meldinger slettes.
- Nytt til Discord, Telegram, Home Assistant eller din egen adresse (2.6.0, bare hvis du setter det opp): meldingen går dit direkte fra PC-en din. Discord og Telegram kan lese den og ser IP-adressen din. Navn på spill kan utelates.
- Gratisspill hos Epic, GOG og Prime Gaming (2.6.4, kan slås av): appen leser offentlige sider hos Epic, GOG og Amazon, uten å logge inn og uten informasjonskapsler. Butikkene ser IP-adressen din; Epic og GOG får også de to bokstavene for landet ditt.
- Steam Replay (2.6.8, kan slås av): når du åpner året i tilbakeblikk, spør appen Steam om din Replay, med Steam-innloggingen eller Web API-nøkkelen din. Forespørselen går bare til Steam, og ingenting av svaret lagres.
- Nedlasting av en skrift (3.6.1): bare når du trykker på «Last ned», henter programmet filen fra Google (fonts.gstatic.com, og fonts.google.com hvis den er flyttet). Google ser da IP-adressen din og hvilken skrift det er. Uten det klikket spørres ingen.

## Hemmeligheter

- **Steam-passord:** trengs aldri, lagres aldri.
- **Alle andre hemmeligheter** (API-nøkkel, telefontilkobling, KI-nøkkel, IsThereAnyDeal-/SteamGridDB-nøkkel, husket Steam-innlogging): i `config.json`, kryptert med AES-256-GCM (`sia1:…`). Hovednøkkelen ligger i systemets hvelv (Windows DPAPI, nøkkelringen i macOS, Linux Secret Service) eller, uten et slikt, i en nøkkelfil bare du kan lese (`master_key.json`). Loggen skjuler nøkler, informasjonskapsler og koder automatisk.
- **Ny PC eller konto (1.3.6):** *Innstillinger → Kryptering og flytting → Lag overføringspakke*, velg et passord, kopier datamappen og pakken, og så *Importer overføringspakke* på den nye PC-en.
- Ikke del `config.json` eller skjermbilder av innstillingene.

## Slett alt

Avinstaller programmet, og slett så `Documents/Steam Idle Automation` og mappen med hovednøkkelen: Windows `%LOCALAPPDATA%\SteamIdleAutomation`, macOS `~/Library/Application Support/SteamIdleAutomation` (pluss oppføringen `SteamIdleAutomation` i nøkkelringen), Linux `~/.config/SteamIdleAutomation`.

## Se inn i steam_cache.db (1.3.1)

`steam_cache.db` er en helt vanlig SQLite-fil, så ethvert SQLite-program kan åpne den. Det gratis [DB Browser for SQLite](https://sqlitebrowser.org) passer godt:

1. Installer DB Browser for SQLite og velg *File → Open Database Read Only…*, og velg så `steam_cache.db` i hurtigbuffermappen din (*Innstillinger → Hurtigbuffermappe → Åpne*). Skrivebeskyttet er trygt mens appen kjører.
2. Fanen *Browse Data*, tabellen `docs`: `doc` er hurtigbufferen (for eksempel `steam_catalog`), `key` oppføringen (ofte en AppID), `value` oppføringen som JSON. Skriv i filterraden over en kolonne for å søke, for eksempel `steam_catalog` under `doc` og `620` under `key`.
3. Tabellen `doc_info` viser når hver hurtigbuffer sist ble endret, tabellen `meta` formatversjonen og tidspunktet for siste oppdatering av hver hurtigbuffer.
4. Fanen *Execute SQL* svarer på spørsmål, for eksempel `SELECT key, value FROM docs WHERE doc='prices_cache' LIMIT 50;`.
5. Foretrekker du én ren fil? *Innstillinger → Administrasjon av hurtigbuffere → Eksporter som JSON* skriver den valgte hurtigbufferen til `<cache folder>\export\<cache>.json`. Ikke rediger databasen mens appen kjører.
