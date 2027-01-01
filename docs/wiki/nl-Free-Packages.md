# Free Packages 🎁

Steam geeft regelmatig games, DLC's en tools gratis weg („gratis licenties”). Het programma vindt ze en voegt ze toe aan je account – als een verzamelaar die door de winkel loopt en elk gratis proefje meeneemt.

## Inloggen

Voor claimen is een Steam-winkellogin nodig (cookies `sessionid` + `steamLoginSecure`).

1. Tabblad 🎁 → **🌐 Steam-login**. Er opent een klein browservenster (Edge/Chrome/Brave).
2. Log gewoon in (met Steam Guard). Het venster sluit vanzelf.
3. De cookies staan in `config.json`, op elk systeem versleuteld met AES-256-GCM (sinds 1.3.6; daarvoor bewaarde Windows ze in Referentiebeheer), nooit als platte tekst. *Onthoud mij* vernieuwt ze elke 24 uur op de achtergrond.
4. **Sinds 1.2.7** overleeft de aanmelding ook updates en herstarts: start het programma zonder cookies, dan leest het ze op de achtergrond uit de mini-browser (die zijn eigen Steam-aanmelding houdt). Het venster sluiten telt als *geannuleerd*.
5. **Op tijd vernieuwd:** tot drie uur voordat de Steam-aanmelding verloopt, haalt het programma op de achtergrond een nieuwe op, zonder Free Packages te onderbreken. Vink daarvoor bij het aanmelden één keer *Onthoud mij* aan. Het kleine browservenster wordt nu netjes gesloten, zodat de aanmelding echt bewaard blijft. **Alleen Free Packages wacht:** moet je je toch opnieuw aanmelden, dan lopen speeltijd en achievements door. Daarna gaat Free Packages verder met hetzelfde pakket. Geen melding houdt nog het hele programma tegen. (2.0.0)

## Zoeken en filters

- Soorten: games, demo's (standaard uit), DLC, software, soundtracks, mods.
- Alleen met prestaties (aan), alleen met kaarten, zoekterm.
- **Alleen weggeefacties** (`free_only_promos`): alleen tijdelijke -100 %-aanbiedingen, geen free-to-play.
- **Alleen verlanglijst**, genegeerde overslaan, bezit overslaan.
- Een lijst SubID's van **SteamDB** plakken.

### Fijnfilter voor Free Packages (1.5.1)

- **Filteren op beoordeling, tags en taal:** Free Packages kun je verfijnen op minimale beoordeling (aandeel positieve recensies, minimaal aantal recensies), gewenste en ongewenste tags en talen, desgewenst alleen met volledige spraak. Bij DLC en demo's zonder eigen recensies telt de beoordeling van het basisspel. Er wordt niets weggegooid: versoepel het filter en de titels zijn meteen terug.
- **Playtests zijn een eigen soort:** standaard uit. Aan open playtests doet het programma direct mee, bij gesloten vraagt het alleen toegang aan als je dat toestaat. Ze tellen niet mee voor Steams activeringslimiet.
- **Claimen pauzeert terwijl je speelt:** draait er een spel dat het programma niet heeft gestart, dan wacht het claimen en gaat het verder zodra je het sluit, desgewenst pas na een paar extra minuten. Standaard aan.
- **Na de update:** de catalogus vraagt Steam één keer naar de talen van alle titels (ongeveer 25 minuten op de achtergrond). Alle opties staan in `config.json` (`free_*`).

### Nieuwe gratis pakketten live van Steam (1.8.4)

- **Minuten in plaats van de volgende zoekronde:** Steam houdt een openbare lijst bij van alles wat in de winkel verandert. Het programma leest die nu elke vijf minuten, en een nieuw gratis pakket komt vooraan in de rij van Free Packages, vóór de duizenden die al wachten. Tot nu toe dook het pas op als de hele lijst opnieuw werd doorzocht.
- **Zonder aanmelden:** de lijst wordt anoniem gelezen, zonder je account, naam of wachtwoord. Alleen voor het ophalen is zoals altijd je Steam-login nodig.
- **Gratis, maar nog niet uit:** zulke pakketten worden onthouden en toegevoegd zodra ze verschijnen. Wat gebeurde terwijl het programma dicht was, wordt bij de volgende start ingehaald.
- **Ook de Steam-catalogus blijft vers:** dezelfde lijst noemt elke game, DLC en demo die net is gewijzigd. Staat de Steam-catalogus aan, dan zoekt het programma ze op in de winkel en schrijft het de antwoorden meteen in de cache: prijs, korting, verschijningsdatum, recensies, nieuwe titels. De gewone catalogusupdate blijft lopen voor alles wat Steams lijst niet meer dekt.
- **Jij beslist:** negen opties in het nieuwe vak *Live van Steam* in Free Packages: hoe vaak, wat vooraan komt, wat wordt gemeld, of vondsten meteen worden opgehaald, ook als Free Packages niet loopt (standaard uit), en hoe lang alles wordt onthouden.

### Elke game brengt zijn gratis DLC's mee (2.4.6)

- **Eerst de game, meteen daarna de DLC's:** telkens als er een game bij komt, vraagt het programma aan Steam welke DLC's gratis zijn en zet die als volgende klaar. De basisgame is er dan al, en ‘heeft de basisgame nodig’ gebeurt bij hen niet meer.
- **Games die je al hebt:** die worden op de achtergrond doorlopen, en na 14 dagen opnieuw. Wat wordt gevonden, staat in de lijst met het aantal achievements. Wat geld kost, valt af.
- **Gratis, maar alleen via Steam:** sommige gratis DLC's hebben geen pakket op het web, alleen Steam zelf kan ze toevoegen. Ze blijven bij de overgeslagen items staan, een rechtsklik opent ze in Steam, en op verzoek doet het programma dat zelf.
- **Jij kiest:** negen opties in het nieuwe vak *Gratis DLC's van je games*: welke games, wat vooraan komt, wat zonder start wordt toegevoegd, meldingen en hoe vaak opnieuw wordt gekeken.

### “19 nog niet geladen”, terwijl alles er al was (2.4.7)

- **Goed geteld:** Pakketten uit de livestroom en gratis DLC's stonden in de lijst, maar niet in het aantal *geladen*. De pagina vroeg dus om pakketten die geen klik kon laden. Nu telt alles wat in de lijst staat, en ontbreekt er alleen iets zolang het zoeken echt niet klaar is.
- ***ALLES laden* antwoordt:** Terwijl er pakketten werden toegevoegd of het programma op Steam wachtte, liet een klik helemaal niets zien. Nu meldt een kort bericht het resultaat.

### Het venster stond stil terwijl alleen de achtergrond bezig was (2.5.3)

- **Free Packages:** De pagina las Steams lange pakketlijst steeds opnieuw in het venster zelf. Dat gebeurt nu op de achtergrond, en alleen als Steam de lijst heeft gewijzigd.
- **Inventaris en statistieken:** Prijzen na kosten worden één keer per prijs berekend in plaats van één keer per regel. De statistieken worden naast het venster geteld.
- **Geen spel verloren bij een update:** Had Windows of een opruimprogramma de tijdelijke map geleegd, dan konden losse spellen niet aan de nieuwe versie worden overgedragen. De map wordt nu gewoon opnieuw aangemaakt.
- **Het logboek noemt de schuldige:** Reageert het venster langer dan 1,5 seconde niet, dan staat in het logboek ook welk ander deel van het programma bezig was.

## Controles vóór het claimen (0.6.2)

Het programma vraagt Steam wat je al bezit, wat op je verlang- en negeerlijst staat, en slaat pakketten over die Steam toch zou weigeren (DLC zonder basisgame, geen winkelpagina). Scheelt tijd en activaties.

**DLC, soundtracks en mods (0.9.2):** het basisspel komt uit Steams storegegevens of, bij communitymods, van de storepagina. Steam weigert zo'n pakket zonder basisspel met een lege HTTP 500; het programma controleert dan de store, slaat het pakket definitief over (*needs the base game …*) en telt het niet als cooldown-teken.

**Uit de catalogus** (1.2.0): met *Hele Steam-catalogus cachen* komen basisgame en betaald/gratis-controle eerst uit de catalogus, en gratis apps uit de catalogus die je nog niet hebt (0 € met pakket, free to play) komen in de lijst.

**Free Packages: gratis basisspellen, betaalde spellen, knop Opnieuw proberen (0.9.3):**

- **Eerst het gratis basisspel:** als een DLC een basisspel nodig heeft dat zelf gratis is (free-to-play of een -100 %-actie), voegt het programma eerst het basisspel en dan de DLC toe, in plaats van de DLC voorgoed over te slaan. Sommige free-to-play-spellen (bijv. *Simutrans*) kun je alleen in de Steam-client toevoegen – dan meldt de DLC dat, en rechtsklik › *Basisspel in Steam toevoegen (client)* opent het installatievenster van Steam (gewoon sluiten, het spel blijft in je bibliotheek).
- **Overgeslagen komt vanzelf terug:** DLC's die op een basisspel wachten, staan weer onder *Open* zodra je het basisspel hebt.
- **Betaalde spellen worden niet meer geprobeerd:** Steams "gratis"-zoekopdracht toont ook spellen in een gratis weekend of proefversie (bijv. *Battlefield 6* voor 17,49 €). Die worden nu als *Kost geld* overgeslagen voordat het programma zelfs maar naar een licentie zoekt.
- **Knop Opnieuw proberen gerepareerd:** *Overgeslagen opnieuw proberen ▾* opent een menu: alle overgeslagen pakketten (behalve al bezeten en handmatig overgeslagen) of één soort, elk met aantal. Eerder haalde hij alleen "geweigerde" terug en leek hij niets te doen. "Kost geld" wordt na een week opnieuw gecontroleerd.

**Beschermde prestaties opnieuw proberen, echt herladen bij Free Packages, markering (0.9.4):**

- **🔄 Herladen begint echt bij nul:** een kort venster vraagt wat gewist moet worden: zoekcache (lijst, totaal, aantal prestaties), app-detailscache (prijzen, basisspellen), automatisch overgeslagen (kost geld, basisspel ontbreekt, geen gratis pakket …) en desgewenst je eigen overgeslagen titels. De keuze wordt onthouden. Al toegevoegde titels blijven altijd staan. De tellers beginnen bij 0 en groeien weer terwijl de hele Store wordt doorzocht. *⚡ ALLES laden* houdt daarentegen alles en gaat alleen verder waar de laatste zoektocht stopte.
- **Markering verdwijnt:** een klik ergens buiten een lijst (erboven, op een knop, in een andere lijst) of op een lege plek in de lijst haalt de gemarkeerde rij nu weg. Een item uit het rechtsklikmenu kiezen houdt hem.

**Tellers tijdens het zoeken, vensters op de juiste monitor (0.9.7):**

- **Tellers tijdens het zoeken:** *Geladen / Totaal* toont het totaal van Steam met een *~* tot alle pagina's geladen zijn (Steam schat het alleen), en *open* telt alleen titels die al geladen zijn – hetzelfde getal als het tabblad *Open*, bv. *10.530 open · ~13.104 nog niet geladen*. Eerder telden nog niet geladen titels als open (23.634 in plaats van 10.530). De voortgangsregel luidt *Geladen: 11.600 / ~24.704*.
- **Vensters openen op de juiste monitor:** extra vensters (Herladen-venster, geschiedenis, licenties opruimen …) en meldingen openen gecentreerd boven het programmavenster, op dezelfde monitor. Eerder zette Windows ze linksboven op de hoofdmonitor – met het programma schermvullend op een tweede monitor leek dat op een crash.

**Een duidelijke reden in plaats van "geen gratis SubID" (0.9.8):**

- **Duidelijke redenen in plaats van "geen gratis SubID":** als een winkelpagina niets aanbiedt om toe te voegen, zegt de lijst nu waarom: *kost geld (17,49€, -75%)* voor games die alleen in de aanbieding zijn of een gratis weekend hebben, *Early Access zonder koopoptie – wordt niet meer aan nieuwe spelers verkocht*, *uit de verkoop gehaald*, *nog niet verschenen (binnenkort)*, *free-to-play alleen via de Steam-client* of *geen koopoptie op de winkelpagina – verwijderd of niet verkocht in jouw regio*. Betaalde titels komen in de groep *kost geld* en worden na een week opnieuw gecontroleerd.
- Eerder overgeslagen items houden hun oude tekst tot je *Overgeslagen opnieuw proberen* gebruikt.

**Early Access, gesloten playtests, Steam beslist over de limiet (1.0.0):**

- **Early Access wordt nu herkend:** 0.9.8 schreef bij Idle Medieval Tavern nog "geen gratis SubID". De oorzaak: elke Steam-winkelpagina bevat een stijlregel die het koopvak noemt, ook als de pagina helemaal geen koopvak heeft, en de controle zag dat aan voor een koopvak. Nu telt alleen een echt koopvak, dus de lijst zegt *Early Access zonder koopoptie – wordt niet meer aan nieuwe spelers verkocht*. Als `/api/appdetails` niets over een app weet (uit de winkel gehaalde games), wordt ook de winkelpagina zelf gelezen in plaats van "geen winkelpagina voor je account".
- **Gesloten playtests:** Gridiron, NightSpawn en soortgelijke pagina's bieden alleen *Toegang aanvragen* – de lijst zegt nu *gesloten playtest – alleen via "Toegang aanvragen" op de winkelpagina*.
- **Steam beslist over de limiet, niet onze teller:** de eigen teller (ongeveer 30 per 90 minuten) schat Steams limiet alleen; handmatig toevoegen en de andere app kunnen hem laten voorlopen (hij toonde 32/30 terwijl handmatig toevoegen nog werkte). Zegt hij "vol", dan wordt het volgende pakket toch geprobeerd: accepteert Steam het, dan beslist Steam vanaf dan tot het zelf de limiet meldt – pas dan begint de cooldown.

**Ophaalvolgorde = lijstvolgorde (1.0.3):**

- **De zichtbare top eerst:** met *Store-zoektocht: nieuwste* en de lijst gesorteerd op prestaties pakte de app de nieuwste titels (vaak zonder bekend aantal prestaties, dus ver onderaan) terwijl de top van de lijst niet bewoog. Nu pakt hij pakketten precies in de volgorde van de lijst: de bovenste titel wordt gecontroleerd, toegevoegd en verdwijnt uit *Open*, daarna schuift de volgende op.

**Inlogpagina terwijl ingelogd = activatielimiet (1.0.5):**

- **Geen valse ‘sessie verlopen’ meer:** na zo’n 30 pakketten in een paar minuten stuurde Steam de volgende naar zijn inlogpagina, terwijl de login gewoon in orde was (de controle zei elke keer *ingelogd*). De app zag dat als een verlopen sessie, vernieuwde die steeds opnieuw en vroeg uiteindelijk om nieuwe cookies. Nu controleert hij de login: ingelogd maar toch naar de inlogpagina gestuurd = activatielimiet van Steam, dus start de normale wachttijd en blijft de sessie ongemoeid.

## Steams limiet

Steam staat ongeveer **30 activaties per 90 minuten** toe (glijdend venster). Het programma telt zelf mee (`free_window_limit` / `free_window_minutes`, instelbaar) en wacht tijdens de pauze (standaard 91 minuten) in plaats van Steam te bestoken.

## Fouten uitgelegd

Elk antwoord van Steam (alle 84 aankoopresultaatcodes) wordt in gewone taal getoond, gegroepeerd (limiet, al in bezit, regioblokkade, …). **HTTP 403 met geldige login** = dit pakket is geblokkeerd, het wordt overgeslagen. Wordt een pakket geweigerd, dan beslissen willekeurige andere (`free_random_checks`, standaard 2): lukt er één, dan wordt het geweigerde overgeslagen, anders pauzeert het programma. Rechtsklik › *Overslaan* / *Opnieuw proberen* met de hand.

**Geen internet (0.8.9):** is Steam helemaal niet bereikbaar, dan telt dat niet als weigering. Het programma toont *Geen internet*, wacht tot de verbinding terug is en probeert daarna hetzelfde pakket opnieuw. Een storing veroorzaakt dus nooit een pauze of automatisch overslaan.

## Alleen pakketten toevoegen (sinds 1.0.5)

*Start* voegt alleen pakketten toe. Met de doorlopende lus (`pipeline_loop`) aan worden na de wachttijd automatisch de volgende pakketten gehaald. Prestaties en Speeltijd start je apart op hun eigen tabbladen; de vroegere automatische keten (bibliotheek herladen → prestaties → speeltijd) is in 1.0.5 verwijderd.

## Wachter (0.6.9)

Kijkt elke N uur naar nieuwe weggeefacties (`free_watch_hours`, 0 = uit) en claimt ze (of meldt ze alleen).

## Gratis licenties opruimen (0.7.0)

Toont de gratis licenties op je account met soort (game, demo, DLC, software) en prestaties. Verwijder wat je niet wilt (bijv. alle demo's). **Games met prestaties zijn standaard beschermd.**

**Waarom toonde Free Packages ineens ~29.000 regels in plaats van ~24.700?** Tot 1.4.4 voegde de complete Steam-catalogus zo'n 4.600 aangekondigde maar niet uitgebrachte (*Binnenkort beschikbaar*) games toe die Steam gratis noemt. Geen demo's. Sinds 1.4.5 blijven ze in de cache en verschijnen pas als ze uit zijn.

## Gratis games bij andere winkels (2.6.4)

Kijkt wat Epic, GOG en Prime Gaming weggeven en laat het je weten. Aanmelden bij deze winkels is niet nodig en er wordt niets voor je opgehaald: de knop opent de winkelpagina, de rest doe je zelf. Voor Prime is een betaald Amazon Prime-lidmaatschap nodig, en Amazon noemt geen einddatum.

- **Eén lijst voor drie winkels:** *Gratis pakketten → Epic, GOG, Prime* toont wat Epic, GOG en Prime Gaming nu weggeven, tot wanneer, en wat is aangekondigd. Eén klik opent de winkelpagina.
- **Meldt het op tijd:** nieuwe gratis games worden gemeld op de pc, op de telefoon en desgewenst op Discord en dergelijke. Onder ‘Geavanceerd’ kun je een herinnering voor het einde en aangekondigde games toevoegen. Wat je afvinkt, wordt nooit meer genoemd.
- **Geen aanmelding, niets ophalen:** de app leest alleen openbare pagina's. De game haal je zelf; de app is de vriend die ‘gratis pizza!’ roept, maar hem niet thuisbezorgt.
- **Eerlijk over Prime:** Amazon noemt alleen de begindag, nooit het einde, dus staat er ‘einde niet genoemd’. Voor Prime-games is een betaald Amazon Prime-lidmaatschap nodig.
