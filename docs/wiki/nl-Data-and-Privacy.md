# Gegevens en privacy

## Waar staan mijn gegevens?

Standaard in **`Documenten/Steam Idle Automation`** – gedeeld door alle versies. *Instellingen → Gegevensmap* kan omschakelen naar: naast het programma (portable), de app-gegevensmap van het systeem of een map naar keuze. Bestaande bestanden worden gekopieerd, niets wordt verwijderd.

## Bestanden

| Bestand | Inhoud |
|---|---|
| `config.json` | alle instellingen |
| `done.json` / `achievements_done.json` | voltooide games (zodat je kunt stoppen en verdergaan) |
| `claimed_free.json` | geclaimde en overgeslagen gratis pakketten, activatieteller |
| `free_cache.json`, `appdetails_cache.json`, `license_kinds_cache.json`, `store_tags_cache.json`, `prices_cache.json` | caches van Steam-winkelgegevens; `free_cache.json` en `appdetails_cache.json` worden leesbaar opgeslagen, één item per regel (0.9.5) |
| `steam_catalog.json` (1.1.9) | alle caches, in een eigen map (standaard `<gegevensmap>\cache`, te wijzigen in de instellingen); nieuw in 1.1.9: `steam_catalog.json` = elke app op Steam met zijn aantal prestaties |
| `steam_cache.db` (1.3.1) | elke cache in één SQLite-bestand in de cachemap (catalogus, profielcontrole, Free Packages-zoektocht, winkeldetails, prijzen, tags, licentiesoorten); de JSON-caches hierboven worden één keer overgenomen en daarna verwijderd. *Instellingen → Cachebeheer*: vernieuwen, verwijderen, als JSON exporteren, alleen geheugen |
| `store_pictures.db` (2.1.4) | Spelafbeeldingen (Steam, SteamGridDB) |
| `library_cache`, `family`, `wishlist_cache`, `inventory_cache`, `market_prices`, `trade_stock`, `mod_releases` / `steam_cache.db` (2.1.4) | Spellenlijst, Steam-gezin, Verlanglijst, Inventaris, Marktprijzen, Voorraad van de ruilbot, Nieuwste modversies |
| `ping_history` / `steam_cache.db` (2.3.3) | Pinggeschiedenis. Hoelang telefoon en pc nodig hadden om elkaar te antwoorden. De telefoon-app toont het. Het bestaat alleen hier: 'Vernieuwen' verandert niets en verwijderen is definitief. |
| `net_history` / `steam_cache.db` (2.8.5) | Internetstoringen: begin, einde, duur en de uitkomst van de vergelijking met Steam. Ze bestaan alleen hier, verwijderen is dus definitief. |
| `store_pictures.db` (1.7.4) | Afbeeldingen van de hele Steam-winkel, alleen als je ze hebt ingeschakeld |
| `family.json` (1.6.9) | Steam-familie: leden, gedeelde spellen, laatst gespeeld |
| `changelog_cache` / `steam_cache.db` (2.1.3) | Wijzigingen, geladen van GitHub |
| `steam_packages` / `steam_cache.db` (2.1.9) | Pakkettencatalogus: elk pakket van Steam: naam, prijs, inhoud, ook buiten de winkel. Verversen vraagt prijzen en wijzigingen op en verwijdert niets. |
| `price_history` / `steam_cache.db` (2.3.8) | Prijsverlopen: wat voorwerpen vroeger kostten en wat je inventaris waard was. Vernieuwen markeert ze als oud, bij de volgende blik wordt Steam opnieuw gevraagd; er gaat niets verloren. |
| `inventory_log` / `steam_cache.db` (2.4.0) | Verloop van de inventaris: Hoeveel je van elk item had en wanneer, met prijzen. Het bestaat alleen hier: ‘Vernieuwen’ verandert niets en verwijderen is definitief. |
| `market_catalog` / `steam_cache.db` (2.3.8) | Steam-markt: elk voorwerp van de Steam-markt met prijs en aanbiedingen. Vernieuwen loopt de markt opnieuw door en verwijdert niets. |
| `market_history.db` (2.4.4) | Prijsverlopen van de markt: Wat elk voorwerp op de Steam-markt vroeger kostte, in een eigen bestand (market_history.db). Vernieuwen laadt verder wat nog ontbreekt. |
| `card_swaps` / `steam_cache.db` (2.6.5) | Je vriendenlijst en de ruilkaarten van de mensen met wie je hebt vergeleken. |
| `friend_hours` / `steam_cache.db` (3.1.2) | Je vriendenlijst en de uren van je vrienden in hun spellen, zoals Steam ze aan iedereen toont. Namen en uren van je vrienden gaan dan van deze pc naar de telefoon, altijd via de versleutelde lijn. De telefoon bewaart er niets van. (3.2.1) |
| `friend_achievements` / `steam_cache.db` (3.2.6) | Hoeveel achievements je vrienden in hun spellen hebben, zoals Steam ze aan iedereen toont. Namen van je vrienden en hun achievements gaan dan van deze pc naar de telefoon, altijd via de versleutelde lijn. Steam toont beide toch al aan iedereen, en de telefoon bewaart er niets van. |
| `ng_groups`, `ng_people` / `config.json` (3.6.7) | Je opgeslagen groepen voor de spelavond: een naam en de SteamID's van de vrienden erin, en wie het laatst was aangevinkt. Wat de winkel over een spel zegt, wordt een paar uur bewaard. Het blijft op deze pc. Namen van je vrienden en welke spellen ze hebben gaan dan van deze pc naar de telefoon, altijd over de versleutelde lijn. Steam toont beide toch al aan iedereen, en de telefoon slaat er niets van op. |
| `purchases.json` (3.3.0) | Je aankopen op Steam: dag, naam, prijs en nummer van de transactie, en welk spel je voor een naam koos. Geen betaalgegevens. Het blijft op deze pc. |
| `card_watch.json` (3.3.1) | Per Steam-account: wanneer er voor het laatst is gekeken, welke games nog kaarten hadden en welke je met de hand stopte. Het blijft op deze pc. |
| `wish_prices.json` (3.3.3) | Per Steam-account: je wensprijzen, de laagste prijzen van de spellen op je verlanglijst en welke aanbiedingen al gemeld zijn. Het blijft op deze pc. |
| `steam_level.json` (3.3.5) | Per Steam-account: je level, je XP dag voor dag en hoeveel badges je hebt. Het blijft op deze pc. |
| `steam_check.json` (3.3.7) | Wat er van elke vraag aan Steam geworden is, hoelang het antwoord duurde, wanneer het voor het laatst goed was en voor welk Steam-account. Nooit wat er in de antwoorden staat. Het blijft op deze pc. |
| `shot_guard.json` (3.3.8) | Welke screenshots zijn gekopieerd, onder welke namen, en de map van elke game. Geen afbeeldingen. Het blijft op deze pc. |
| `room_guard.json` (3.4.0) | Welke schijven als bijna vol zijn gemeld, en wanneer. Het blijft op deze pc. |
| `play_diary.json` (3.4.1) | Welke games je zelf hebt gespeeld, van wanneer tot wanneer. Het blijft op deze pc; gekoppelde telefoons kunnen het bekijken, tenzij je dat uitzet. |
| `trophies.json` (3.4.3) | Je ontgrendelde prestaties met naam en zeldzaamheid, één lijst per Steam-account. Hij blijft op deze pc; gekoppelde telefoons kunnen hem bekijken zolang je dat niet uitzet. |
| `shame_pile.json` (3.4.4) | De staten die je zelf hebt ingesteld en hoe hoog de stapel elke dag was, per Steam-account. Het blijft op deze pc; gekoppelde telefoons kunnen de stapel bekijken tenzij je dat uitzet. |
| `gone_games.json` (3.4.7) | Wat de winkel van Steam het laatst over elk van je games zei, sinds wanneer een game weg is en de laatste wijzigingen, per Steam-account. Het blijft op deze pc; gekoppelde telefoons kunnen de lijst bekijken tenzij je dat uitzet. |
| `addons.json` (3.4.9) | De DLC's van je games, hun laatst bekende prijzen, welke van jou zijn en welke nieuw zijn, per Steam-account. Dat blijft op deze pc; gekoppelde telefoons mogen de lijsten bekijken, tenzij je dat uitzet. |
| `launch_options.json` (3.5.0) | De opstartopties van Steam zoals het programma ze het laatst las, wat nog geschreven moet worden en de wijzigingen van het afgelopen jaar, per Steam-account. De map `launch_backups` ernaast bevat kopieën van Steams bestand van vóór elke keer schrijven. Beide kunnen wachtwoorden bevatten als je er een in een opstartoptie hebt gezet. Ze blijven op deze pc. |
| `players_now.json` (3.5.2) | Hoeveel mensen elk van je games speelden: het laatste aantal, het beste van elke dag, het hoogste dat is gezien en de meldingen daarover. Steam wordt alleen naar het nummer van een game gevraagd, nooit met jouw account. |
| `cloud_saves.json` (3.5.3) | Welke van je games bestanden in de Steam Cloud hebben, hoeveel en hoe groot, en welke daarvan wanneer zijn gekopieerd. De kopieën zelf staan in de map die je hebt gekozen. Het programma vraagt Steams eigen pagina op met jouw weblogin, verder komt niemand het te weten. |
| `jotter.json` (3.5.5) | Wat je over elke game hebt geschreven, je cijfer, of hij vastgezet is en wanneer je het voor het laatst wijzigde. Van verwijderde notities blijft alleen het tijdstip, zodat een oudere kopie ze niet terugbrengt. Niets ervan gaat naar Steam of ergens anders heen. |
| `other_shops.json` (3.5.6) | De games van de andere winkels zoals ze het laatst zijn gelezen: naam, winkel, of ze geïnstalleerd zijn, je uren daar en welke overeenkomsten al gemeld zijn. Geen mappen en geen inloggegevens. Niets daarvan gaat naar Steam, naar de winkels of ergens anders heen. |
| `companions.json` (3.5.8) | De programma's die je hebt toegevoegd: naam, bestand, startopties, map, games en wat er aan het eind gebeurt, plus de geschiedenis van starten en stoppen. Blijft op deze pc; telefoons krijgen alleen namen en toestanden. |
| `mod_watch.json` (3.5.9) | Je Workshop-mods: nummer, naam, game, grootte, laatste wijziging, sinds wanneer er een is verdwenen en welke een kopie hebben. Blijft op deze pc; Steam krijgt alleen de nummers van de mods. De kopieën staan in de map die je hebt gekozen. |
| `languages/` (3.6.0) | Talen die je later hebt opgehaald. Het programma laadt ze van GitHub. Je kunt er ook eigen taalbestanden in leggen, updates laten ze met rust (3.6.5). |
| `downloads.json` (3.4.6) | Welke games Steam heeft gedownload, met grootte, duur en snelheid, een jaar lang tenzij je iets anders kiest. Het blijft op deze pc; gekoppelde telefoons kunnen het bekijken tenzij je dat uitzet. |
| `friend_status.json` (3.2.9) | Je Steam-status van vóór de sessie, per Steam-account, zodat die ook na een crash terugkomt. Dit blijft op deze pc. |
| `card_buy` / `steam_cache.db` (3.2.7) | Je badges, de kaarten daarin en wat de ontbrekende op de markt kosten. |
| `game_news` / `steam_cache.db` (3.2.4) | titels en eerste woorden van de nieuwste berichten over je games. Als hij leeg is, vult hij zichzelf weer; leesmarkeringen en sterren blijven. |
| `market_watch.json` (2.6.1) | Volglijst / Prijsalarm |
| `own_games.json` (1.7.2) | je eigen spellen van de laatste minuten, zodat het volgende programma ze niet voor een ander apparaat houdt |
| `eta_stats.json` | wat de tijdschatting heeft geleerd |
| `window_python.json` | waar het venster de vorige keer stond (monitor, positie, grootte, gemaximaliseerd/volledig scherm) |
| `first_seen.json` | wanneer een game voor het eerst verscheen (terugbetalingsbescherming) |
| `own_prices.json` | je eigen prijzen (doel prijs per uur) |
| `own_times.json` (1.6.4) | je eigen uitspeeltijden |
| `rank_hunter.json` (1.9.5) | gemeten totale speeltijd en het laatste antwoord van Steam Ladder; je plaats bij elke blik (2.9.2) |
| `free_watch.json`, `wishlist_alerts.json` | geheugen van wachter en koopjesalarm |
| `release_calendar.json` (2.8.1) | datums van de releasekalender, wat al gemeld is, gedempte games |
| `news_marks.json` (3.2.4) | Nieuws over je games: welke berichten je gelezen hebt, games met een ster en verborgen games |
| `perfect_games.json` (3.2.0) | games met 100 % en hun aantal achievements, en welke die kwijt zijn |
| `free_live.json` (1.8.4) | live vondsten en gratis pakketten die nog niet uit zijn (Steams lijst met wijzigingen) |
| `phone_push.json` (1.8.8) | wachtende pushberichten, teller van vandaag en tijdstip van het offline-alarm |
| `morning_report.json` (1.9.6) | Foto van je bibliotheek voor het goedemorgenrapport, en het laatste rapport |
| `messenger.json`, `messenger_post.json` (2.5.8) | Messenger: sleutels en chats van deze pc, versleuteld, en verzegelde brieven die nog op hun lezer wachten |
| `rgb_restore.json` (2.0.9) | De oude pc-verlichting, zodat die terug kan komen; alleen aanwezig zolang het programma haar bestuurt |
| `steam_login_profile/phone_login.json` (2.0.3) | Bij Steam aanmelden met de telefoon: Deze aanmelding versleuteld bewaren en zelf vernieuwen |
| `keys_redeemed.json` | geactiveerde keys, **gemaskeerd** |
| `remote_tls_cert.pem`, `remote_tls_key.pem`, `remote_tls.json` | certificaat van de telefoonbediening |
| `steam_idle.log` (+ delen) | logbestand |
| `self_destruct_….log` (2.6.6) | Zelfvernietigingsmodus: crashlogs, één per keer |
| `self_destruct_backup/` (2.6.6) | Zelfvernietigingsmodus: kopieën van instellingen, lijsten en databases van vóór de laatste drie starts |
| `accounts/` (1.5.9) | lijsten en instellingen van de accounts die niet in gebruik zijn, één map per account, geheimen versleuteld; in `steam_backup/` staan de back-ups van de Steam-instellingen. Het verhuispakket bevat alleen de inloggegevens van het account in gebruik |
| `version_backups/`, `version_back_*.json` (2.2.0) | Terug naar een oudere versie: Instellingen en lijsten kopiëren vóór een downgrade |
| `screenshots/` (1.6.3) | back-ups van verwijderde screenshots (`shots_backup_dir` wijzigt de map). Namen van Workshop-items worden zonder je account bij Steam opgevraagd en in de cache bewaard |
| `control_….json` (1.5.5) | hoe de opdrachtregel het draaiende programma vindt (poort en eenmalige sleutel, alleen voor jou leesbaar, wordt bij afsluiten verwijderd) |
| `savegames/`, `collections_backup/` | back-ups, ook de automatische (3.3.4) |
| `location.json` (per gebruiker) | welke gegevensmap actief is |

## Leesbare, gesorteerde bestanden (1.1.7)

Alle JSON-bestanden worden leesbaar opgeslagen, één item per regel, gesorteerd van A tot Z en van 0 tot oneindig (AppID's op waarde: 9, 10, 100). Een nieuw item, bijvoorbeeld een nieuw gecontroleerde game, komt op zijn plek in plaats van aan het eind. Lijsten waarvan de volgorde ertoe doet (collectieregels, zoekresultaten, tijdlijnen) houden hun volgorde. Het logbestand wordt niet gewijzigd.

## Veilig opslaan en herstellen (1.0.2)

- Elk bestand wordt eerst naar een tijdelijk bestand met een unieke naam geschreven, gecontroleerd en pas dan omgewisseld. Een crash, stroomuitval of volle schijf laat de vorige versie ongemoeid.
- Vóór elke keer opslaan blijft de laatste goede versie bewaard als `<bestand>.bak` (één kopie per bestand). Is een bestand bij het starten beschadigd, dan herstelt het programma het automatisch uit `.bak`, bewaart het beschadigde als `<bestand>.corrupt` en laat je dat weten.
- Mislukt het opslaan (schijf vol, geen schrijfrechten), dan zie je een duidelijke melding – het wordt nooit als opgeslagen getoond.

## Wat gaat waarheen

- Het programma praat **alleen** met Steam (winkel, community, Web API) en – als je het gebruikt – IsThereAnyDeal/SteamGridDB/SteamCardExchange/IGDB/ProtonDB/Steam Ladder en GitHub (updatecontrole).
- Als je push kiest voor updates (1.8.5), ook met ntfy.sh: dat ziet je IP-adres en de versie van het programma. Meer krijgt het niet van het programma.
- Geen telemetrie, geen account bij ons, geen cloud.
- Telefoonbediening: telefoon ↔ pc rechtstreeks, versleuteld.
- Telefoonbediening onderweg (2.1.6, alleen als je het instelt): verzegelde berichten gaan via je eigen Cloudflare-account. Cloudflare ziet internetadressen, tijd en grootte, maar niet de inhoud.
- Internet en IP-adressen (2.8.5): Vraagt Cloudflare vanaf welk adres deze pc komt, alleen als iemand het overzicht op de pc of telefoon bekijkt. Verder wordt niets verzonden.
- Meldingen – rechtstreeks uit de telefoonapp (2.3.7): Meldingen zijn optioneel. De app vraagt je pc zelf om nieuws. Alleen als je een push-sleutel van Apple in je eigen Cloudflare-postbus zet, bewaart die postbus het push-adres van deze iPhone en bezorgt Apple een korte algemene melding, zonder namen van games. De aparte app ntfy is een andere weg, met eigen regels.
- Messenger (2.5.8): Elk bericht wordt op het apparaat van de afzender verzegeld en gaat alleen bij de ontvanger open (HPKE met X25519 en AES-256, ondertekend met Ed25519). Noch Cloudflare, noch de pc tussen twee telefoons kan meelezen. De pc ziet wie wie schrijft, wanneer en ongeveer hoeveel. Cloudflare ziet alleen dat er iets langskomt.
- De instellingen van het programma op de telefoon (2.9.8): **Nog alleen op de pc:** tabellen, aanmeldingen, knoppen, het uiterlijk en een paar dingen waarmee je jezelf zou kunnen buitensluiten. Wachtwoorden en sleutels reizen nooit mee, de telefoon ziet alleen of er een is opgeslagen. De rest volgt stap voor stap.
- Messenger (2.9.5): Bij dezelfde instellingen op alle apparaten geven de deelnemende apparaten hun instellingen aan elkaar door, verzegeld zoals elk bericht. Geen enkel apparaat doet mee zonder een ja op het apparaat zelf. Wie meedoet, kan ook voor de andere iets wijzigen, bijvoorbeeld wanneer oude berichten worden verwijderd.
- Berichten naar Discord, Telegram, Home Assistant of een eigen adres (2.6.0, alleen als je ze instelt): het bericht gaat rechtstreeks vanaf je pc. Discord en Telegram kunnen het lezen en zien je IP-adres. Spelnamen kun je weglaten.
- Gratis games bij Epic, GOG en Prime Gaming (2.6.4, uit te zetten): de app leest openbare pagina's van Epic, GOG en Amazon, zonder aanmelding en zonder cookies. De winkels zien je IP-adres; Epic en GOG krijgen ook de twee letters van je land.
- Steam Replay (2.6.8, uit te schakelen): open je het jaaroverzicht, dan vraagt de app Steam om je Replay, met je Steam-aanmelding of je Web API-sleutel. De aanvraag gaat alleen naar Steam en van het antwoord wordt niets opgeslagen.
- Een lettertype laden (3.6.1): pas als je op “Laden” drukt, haalt het programma het bestand bij Google op (fonts.gstatic.com, en fonts.google.com als het verhuisd is). Google ziet dan je IP-adres en om welk lettertype het gaat. Zonder die klik wordt niemand iets gevraagd.

## Geheimen

- **Steam-wachtwoord:** nooit nodig, nooit opgeslagen.
- **Alle andere geheimen** (API-sleutel, telefoonkoppeling, AI-sleutel, IsThereAnyDeal/SteamGridDB-sleutel, onthouden Steam-aanmelding): in `config.json`, versleuteld met AES-256-GCM (`sia1:…`). De hoofdsleutel staat in de kluis van het systeem (Windows DPAPI, macOS-sleutelhanger, Linux Secret Service) of, zonder kluis, in een sleutelbestand dat alleen jij kunt lezen (`master_key.json`). Het logboek verbergt sleutels, cookies en codes automatisch.
- **Nieuwe pc of account (1.3.6):** *Instellingen → Versleuteling & verhuizing → Verhuispakket maken*, kies een wachtwoord, kopieer de gegevensmap en het pakket en kies daarna op de nieuwe pc *Verhuispakket importeren*.
- Deel `config.json` of schermafbeeldingen van de instellingen niet.

## Alles verwijderen

Verwijder het programma en daarna `Documenten/Steam Idle Automation` en de map van de hoofdsleutel: Windows `%LOCALAPPDATA%\SteamIdleAutomation`, macOS `~/Library/Application Support/SteamIdleAutomation` (plus het sleutelhanger-item `SteamIdleAutomation`), Linux `~/.config/SteamIdleAutomation`.

## In steam_cache.db kijken (1.3.1)

`steam_cache.db` is een gewoon SQLite-bestand dat elke SQLite-viewer kan openen. De gratis [DB Browser for SQLite](https://sqlitebrowser.org) werkt goed:

1. Installeer DB Browser for SQLite en kies *Bestand → Database alleen-lezen openen…*, daarna `steam_cache.db` in je cachemap (*Instellingen → Cachemap → Openen*). Alleen-lezen is veilig terwijl de app draait.
2. Tabblad *Data bekijken*, tabel `docs`: `doc` is de cache (bijvoorbeeld `steam_catalog`), `key` het item (vaak een AppID), `value` het item als JSON. Typ in de filterregel boven een kolom om te zoeken, bijvoorbeeld `steam_catalog` onder `doc` en `620` onder `key`.
3. Tabel `doc_info` toont wanneer elke cache voor het laatst wijzigde, tabel `meta` de formaatversie en het tijdstip van de laatste vernieuwing van elke cache.
4. Tabblad *SQL uitvoeren* beantwoordt vragen, bijvoorbeeld `SELECT key, value FROM docs WHERE doc='prices_cache' LIMIT 50;`.
5. Liever één gewoon bestand? *Instellingen → Cachebeheer → Als JSON exporteren* schrijft de gekozen cache naar `<cachemap>\export\<cache>.json`. Bewerk de database niet terwijl de app draait.
