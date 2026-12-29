# Speeltijd ⏱

## Speeltijd bestaat uit blokken, op een eigen pagina (3.1.7)

Een plan bestaat uit blokken die na elkaar draaien. Elk blok zegt welke games, hoe lang en in welke volgorde.

- **Welke games?** Alle games / Betaalde games / Gratis games
- **Hoe lang?** Vast: tot elke game … uur heeft / Willekeurig: elke game eigen uren van … tot … / Elke game … uur, wat hij ook al heeft / Tot de prijs per uur laag genoeg is / Prijs per uur, vast voor games zonder prijs / Zo lang als uitspelen duurt / Kort spelen, zodat geen game “nooit gespeeld” blijft / Tot ik stop
- **En daarna?** Volgend blok pas als alles klaar is / Volgend blok gebruikt vrije plaatsen meteen

- **Blokken in plaats van een lange lijst instellingen:** wat er draait, hoe lang en in welke volgorde stel je nu in op de speeltijdpagina zelf. Een plan bestaat uit blokken die na elkaar draaien, bijvoorbeeld: eerst betaalde games tot 36 à 384 uur, daarna alle gratis games tot 10 uur. Je kunt meerdere plannen bewaren en ertussen wisselen.
- **Willekeurige uren die echt lijken:** elke game krijgt een eigen doel tussen twee getallen die je kiest, van 1 minuut tot 1 miljoen uur. Een klein neuraal netwerk dat van echte speeltijden heeft geleerd, gooit de dobbelstenen: de meeste games blijven dicht bij de ondergrens, een paar worden favorieten. Het kent ook de gebruikelijke speeltijd van 4.623 games. Alles zit in het programma, er wordt niets op internet gevraagd.
- **Nieuwe volgorde:** meeste voortgang eerst, in procent van het doel.
- **Je instellingen verhuizen vanzelf:** de eerste start maakt er een plan van dat hetzelfde doet als voorheen. Het oude bestand blijft ernaast staan als `config.before-plans.json`. Elk Steam-account gooit zijn eigen dobbelstenen.
- **Android en iPhone:** dezelfde blokken open je daar op de speeltijdpagina van de app.

## Losse games in alle lijsten verbergen (3.2.2)

- **Uit het zicht:** klik met rechts op een game en kies ‘Game verbergen’. Hij verdwijnt uit de lijsten en een paar seconden lang haalt één klik hem terug. Een regel onder de lijst zegt hoeveel games verborgen zijn en opent een pagina waar je er veel tegelijk verbergt of toont.
- **Hij blijft draaien:** een verborgen game draait nog steeds en telt nog mee in de totalen. Dat is het verschil met de uitsluitlijst, die een game stopt maar hem wel blijft tonen.
- **Jij kiest:** alleen op sommige plekken verbergen (speeltijd en prestaties; statistieken, rapporten en hulpmiddelen; savegames, screenshots en Workshop; telefoon, spraak en AI), een verborgen game tonen zolang die draait, verborgen games helemaal met rust laten of ze uit de totalen halen. Elk Steam-account heeft eigen verborgen games.
- **Android en iPhone:** tik op een game en dan op ‘Game verbergen’. De pagina *Lijsten* toont hoeveel er verborgen zijn en haalt er één of alle terug.

## Hoe het werkt

Voor elke game start het programma een klein onzichtbaar hulpproces. Dat zegt via Steams eigen bibliotheek tegen Steam „ik ben game 12345” – Steam toont de game als *actief* en telt speeltijd. De echte game wordt nooit gestart, er wordt niets gedownload, de game hoeft niet eens geïnstalleerd te zijn.

Als een jas op een stoel in een café: de plek telt als bezet, ook al eet er niemand.

## Welke games lopen?

De wachtrij bevat je hele bibliotheek – gekochte games, gratis licenties, geïnstalleerde apps/tools en handmatig toegevoegde AppID's – **min**:

- games die de **doel-speeltijd** al hebben gehaald,
- games op de **uitsluitingslijst** (standaard anti-cheat/multiplayer),
- games die nog **terugbetaald** kunnen worden (terugbetalingsbescherming, zie hieronder),
- games die je met rechtsklik hebt overgeslagen.

- **Tabbladen boven de speeltijdlijst:** *Alle*, *Open*, *Klaar* en *Overgeslagen*, elk met het aantal games, net als bij Achievements en Free Packages.
- **Altijd live:** een game die zijn doel bereikt, gaat vanzelf van *Open* naar *Klaar*. De gekozen volgorde blijft, en Speeltijd en Achievements onthouden elk hun eigen tabblad.

## Doel en grenzen

| Instelling | Betekenis |
|---|---|
| Doel-speeltijd (`skip_above_hours`) | elke game loopt tot hij zoveel uur heeft (plus ~6 minuten marge) en stopt dan. `0` = geen doel |
| Uren per game (`hours_per_game`) | bovengrens voor één run, `0` = geen |
| Tegelijk (`max_parallel`) | 1–32, standaard 30 |
| Volgorde (`playtime_order`) | minste resterende uren eerst (standaard), meeste, naam A–Z / Z–A, willekeurig |
| Doelmodus (`target_mode`) | `hours` = één vast doel, `price` = per game tot de **prijs per uur** een doel bereikt (sinds 0.8.3) |

**Prijs per uur (0.8.3):** een game van € 0,49 loopt tot € 0,49 ÷ uren afgerond € 0,00 is → 98 u. Een bovengrens (`price_max_hours`) voorkomt dat dure games duizenden uren nodig hebben. Prijsbronnen: normale Steam-prijs, huidige prijs, laagste prijs ooit (IsThereAnyDeal, eigen gratis key) of je eigen prijzen (rechtsklik › *Mijn prijs instellen*, of CSV-import).

**Gecombineerd (1.0.8):** `target_mode` = `combo` idlet games met een prijs tot het prijs-per-uur-doel en alles zonder prijs (gratis games, apps, tools) tot de vaste doelspeeltijd. Met doelspeeltijd 0 draaien alleen games met een prijs.

**Idlen zo lang als nodig is om het spel uit te spelen (1.6.4, `target_mode` = `beat`):** Elk spel draait tot het de tijd heeft die je nodig hebt om het uit te spelen: verhaal, verhaal met extra's of 100 %. Een percentage, extra uren en een onder- en bovengrens passen dit aan. Van IGDB, de gamedatabase van Twitch, met je eigen gratis sleutel, of van jou: rechtsklik op een spel of importeer een CSV-bestand. Eigen tijden winnen altijd. HowLongToBeat laat programma's zijn tijden niet uitlezen, dus het rechtsklikmenu opent alleen de zoekpagina in de browser.

**Live wijzigen (1.0.8):** alle vier doelsoorten (vaste speeltijd, eindeloos met beide waarden 0, prijs per uur, gecombineerd) zijn te wisselen terwijl Playtime loopt; het programma vraagt eerst en herstart alleen lopende games waarvan de resttijd verandert.

## Gedeelde plekken (speeltijd + achievements) (1.6.6)

Speeltijd vult alle plekken. Wachten er spellen met nieuwe achievements, dan pauzeren er zoveel speeltijdspellen als nodig, worden de achievements ontgrendeld en gaat de plek terug. Beide modi moeten actief zijn.

- **Standaard uit, alles instelbaar:** aantal plekken, welk spel plaatsmaakt (standaard het verst van zijn doel), vanaf hoeveel wachtende spellen, bescherming voor bijna voltooide spellen, hoe snel de plek teruggaat en een eigen grens voor langzaam ontgrendelen. Meerdere achievement-spellen tegelijk lenen evenveel plekken. Gepauzeerde spellen gaan als eerste verder (`slot_share*` in `config.json`).
- Draait het wachtende spel zelf al, dan gebruikt het zijn eigen plek.
- Alle 32 plekken zijn bezet: een spel dat je zelf start, telt geen speeltijd. Verlaag het aantal of zet de pauze tijdens het spelen aan.

### Het juiste spel maakt plaats voor prestaties (2.2.7)

- **Een bijna klaar spel wacht niet meer:** zolang Speeltijd plaatsen uitleent aan prestaties, pauzeert nu altijd het spel dat het verst van zijn doel is. Na een herstart, bijvoorbeeld voor een update, kon een spel met nog een paar minuten wachten terwijl een spel met nog vele uren bleef draaien. Nu wisselen die twee van plaats, en het gepauzeerde spel gaat als eerste verder zodra er een plaats vrij is. Spellen die je met de hand hebt gestart, houden hun plaats.
- **De standaard voor iedereen:** *Het verst van zijn doel* is de standaard voor het spel dat plaatsmaakt, ook bij nieuwe installaties. Heb je in de instellingen een ander spel of een andere volgorde gekozen, dan blijft dat zo en wordt er niets gewisseld.

## Playlists en alleen betaalde games (2.0.8)

In een playlist passen tot 32 favoriete games. Eén knop start ze en ze draaien tot je ze stopt. Steam telt niet meer dan 32 games tegelijk.

- **Playlists:** zet maximaal 32 favoriete games in een lijst met een eigen naam, druk op één knop en ze draaien tot je ze stopt. Zoveel lijsten als je wilt; met een rechtsklik op een game voeg je die toe.
- **Alleen betaalde games:** de speeltijd neemt dan alleen games met een prijs, op Steam of door jou ingevuld. Gratis games, titels zonder prijs en uit de familie geleende games blijven buiten.
- **Jij beslist:** in plaats van te draaien tot je stopt, kan een lijst ook tot een aantal uren per game gaan. Volgorde, games tegelijk en de uitsluitlijst stel je per lijst in. Wisselen kan ook terwijl er games draaien.
- **Wat draait:** *Hele bibliotheek* / *Alleen betaalde games* / *Playlists* → *Playlists bewerken …* → *Nu starten*
- **Hoe lang:**
  - tot je stopt
  - tot elke game X u heeft
  - X u per game, dan stoppen
  - doel uit de instellingen
- **Ook games van de uitsluitingslijst draaien:** Let op: op die lijst staan onlinegames met anti-cheat, zoals Counter-Strike 2. Ze blijven weg tenzij je het anders wilt.

## Gratis en betaalde games na elkaar, en jij kiest de eerste lijst (3.0.3)

- **Twee tabellen boven elkaar:** onder “Wat draait” staan nu “Eerst gratis games, daarna betaalde” en “Eerst betaalde games, daarna gratis”. Elke soort heeft een eigen tabel, ze worden nooit gemengd. De onderste begint pas als de bovenste klaar is. De gekozen volgorde, bijvoorbeeld het dichtst bij het doel eerst, geldt binnen elke tabel.
- **Maar één soort:** “Alleen gratis games” is nieuw, naast “Alleen betaalde games”.
- **Elke game kort spelen:** geen game blijft “nooit gespeeld”. Elke game draait tot ze 5 minuten heeft, dan is de volgende aan de beurt. De minuten stel je zelf in (1 tot 600) onder Instellingen → Speeltijd, en het kan ook alleen voor gratis of betaalde games of de ene soort na de andere.
- **Meteen de juiste lijst:** Instellingen → Algemeen → “Eerste lijst van een weergave” bepaalt welk tabblad geselecteerd is als je naar speeltijd, prestaties of gratis pakketten gaat. Standaard is dat “Alle”, met “Open” hoef je nooit meer te wisselen. Elke weergave mag afwijken en de telefoonapp doet mee.
- **Je eigen regels:** kies waar games zonder prijs en uit de familie geleende games horen, en of de onderste tabel plekken mag gebruiken die de bovenste vrijlaat. De lijn tussen de tabellen kun je verslepen.

## Wat speel ik vandaag? (2.8.0)

De dobbelsteen kiest iets uit je eigen bibliotheek, zodat je ook eens speelt in plaats van alleen te idlen. Jij bepaalt wat er mag vallen.

- **De dobbelsteen beslist:** de nieuwe knop op de pagina Speeltijd trekt willekeurig één tot zes games en toont afbeelding, eigen uren, speelduur en recensies. Van daaruit speel of installeer je, open je de winkelpagina, idle je de game of zet je hem op een playlist. “Nooit meer” houdt een game voorgoed weg.
- **Alleen echt spelen telt:** de tijd die dit programma heeft geïdled wordt afgetrokken. Een game met 100 idle-uren die je nooit hebt gezien, blijft dus “nooit echt gespeeld”.
- **Jij verzwaart de dobbelsteen:** nieuwe, begonnen of vergeten games, alleen of samen, genre, speelduur, recensies, geïnstalleerd of niet. Onder “Geavanceerd” staan wat vaker valt, hoe lang een voorstel niet terugkomt en eigen voorwaarden zoals bij de verzamelingsregels.
- **Goed om te weten:** speelduren vragen je eigen gratis IGDB-sleutel. Games met ontbrekende gegevens doen alleen op verzoek mee. Alleen idle-sessies die dit programma heeft vastgelegd kunnen worden afgetrokken, niet die van andere tools.

## Zelfvernietigingsmodus (2.6.6)

- **De hele bibliotheek in één keer, en wel echt:** *Speeltijd → Wat draait → Zelfvernietigingsmodus*, of de rode knop op de eerste pagina van de telefoon-app. Een vuurrode waarschuwing toont hoeveel games dat bij jou zijn, en “Starten” blijft minstens 120 seconden vergrendeld, op de pc en op de telefoon. De pc meet de tijd zelf.
- **Een logboek dat de crash overleeft:** elke regel gaat meteen naar de schijf: elke gestarte game, en elke seconde geheugen, processor en handles. Na een crash toont de app hoelang je pc het volhield, hoeveel games er liepen en welke de laatste was.
- **Het vangnet:** vóór de start kopieert de app instellingen, lijsten en databases. “Alles stoppen” werkt altijd, ook vanaf de telefoon. De modus start nooit vanzelf en gaat nooit vanzelf verder na een crash, herstart of update, en ontgrendelt geen achievements.
- Dit is geen simulatie. Je speeltijd wordt misschien opgeslagen, maar de pc kan vastlopen of crashen met een blauw scherm. Sla alles op en sluit alle andere programma's VOORDAT je start. Bekend is dat Steam 32 games tegelijk telt. Of het er meer telt, is niet bewezen. Uitgesloten, geleende en nog terug te betalen games doen niet mee.

### Zelfvernietigingsmodus: geïnstalleerde games echt, en geen telefoon mag hem starten (3.0.2)

- **Nu ook echt:** bij “Soort zelfvernietiging” kies je wat er start: “De hele bibliotheek in idle” (zoals voorheen), “Alle geïnstalleerde games, echt” of “Allebei: geïnstalleerde echt, de rest in idle”. Echte games openen met vensters, beeld en geluid. Bij het stoppen worden ze gesloten, zo nodig met geweld: niet-opgeslagen voortgang is weg.
- **Geen telefoon mag hem starten, ook geen beheerderstelefoon:** zo staat het standaard. In plaats van de rode waarschuwing toont de telefoon een groene pagina: “Oef, geluk gehad! Je kunt deze modus niet op afstand starten. Je pc leeft verder.” Alleen de pc kan het toestaan, met “Telefoons mogen deze modus starten”. Stoppen werkt altijd.
- **Sta je het toe, dan waarschuwen beide:** de rode waarschuwing op de telefoon blijft zoals hij was. Ook de pc toont hem, met de naam van de telefoon, de timer en een knop “Onschadelijk maken”.
- "Echt" betekent: Steam start de game alsof je op Spelen klikte. Programma's, tools, games die nog een update nodig hebben en alles wat de beveiligingen weren, doen niet mee. Games via een andere launcher moet je misschien zelf sluiten.

## Je start zelf een 33e spel (1.9.9)

- **Je start zelf een 33e spel:** Steam telt hooguit 32 spellen tegelijk. Gebruikt het idlen ze allemaal en start je er nog een, dan melden een Windows-melding, de telefoon-app en het logboek dat nu, want je eigen spel krijgt misschien geen speeltijd.
- **Plaats maken (optioneel):** als je wilt, maakt het idle-spel dat het verst van zijn doel is plaats. Het houdt zijn uren en gaat verder zodra je je spel sluit. Welk spel weggaat, vanaf hoeveel spellen, hoe snel en hoe vaak je het hoort: alles is instelbaar.
- Steam telt hooguit 32 spellen tegelijk, dus je eigen spel krijgt misschien geen speeltijd. Bij spellen op volledig scherm kan Windows meldingen achterhouden; je vindt ze dan in het meldingencentrum.
- 'Pauzeren als ik zelf een game speel' staat aan: dan pauzeren sowieso alle idle-spellen.

### Het blijven 32 spellen als je er zelf een start (2.1.7)

- **Vanzelf plaats:** start je een spel terwijl alle 32 plaatsen bezet zijn, dan maakt het idle-spel dat het verst van zijn doel is nu vanzelf plaats, meestal binnen een paar seconden. Jouw spel en de idle-spellen zijn samen weer 32, en de lijst laat het zien. Sluit je je spel, dan gaat het idle-spel verder met zijn uren. Staat 'Pauzeren als ik zelf een game speel' aan, dan pauzeren zoals voorheen alle idle-spellen.
- **Je instelling gaat mee:** tot nu toe meldde het programma het alleen, tenzij je dat had veranderd. Bij de eerste start gaat elke installatie één keer over op plaats maken. Wil je alleen de melding, kies dan *Alleen melden* in de instellingen; die keuze blijft daarna staan.
- **Geen 33 na een update:** na de herstart voor een update gaf speeltijd de plaats van een nog lopend achievement-spel aan een ander spel, zodat er een tijdje 33 liepen. Spellen die tijdens een update doorlopen, houden nu hun plaats.

## Spellen van de Steam-familie (1.6.9)

- **Zien van wie een spel is:** spellen die je Steam-familie je uitleent, staan nu met hun eigenaar in de bibliotheek. Een tabel toont wie hoeveel bezit, deelt en leent, en welke van jouw spellen de familie niet kan spelen en waarom.
- **Geleende spellen idlen staat standaard uit:** een draaiend geleend spel houdt een exemplaar van de familie bezet. Eenmaal ingeschakeld laat het programma spellen met rust die anderen in de laatste 14 dagen speelden, tenzij er een exemplaar vrij is. Dagen, exemplaren, spellen tegelijk en uitgezonderde leden zijn instelbaar, en achievements hebben een eigen schakelaar (`family_*` in `config.json`).
- **Gewijzigd gedrag:** geïnstalleerde geleende spellen draaiden tot nu toe ongemerkt mee. Nu wachten ze tot jij het toestaat. Eén spel met de hand starten kan altijd.
- **Alleen lezen:** het programma nodigt niemand uit, verwijdert niemand en keurt niets goed. Het heeft de Steam-login nodig, en Steam vertelt niet wie er nu speelt. Tot nu toe alleen getest met nagemaakte antwoorden, niet met een echte familie.
- Achievements en speeltijd tellen voor jouw account, niet voor de eigenaar. Laat multiplayerspellen met anti-cheat met rust: een ban raakt ook de eigenaar.
- Het gaat om exemplaren: heeft de familie er meer dan anderen onlangs gebruikten, dan is er een vrij en mag het spel draaien.

## Terwijl het loopt

- De lijst toont elke game met *uren nu / doel*, resterende tijd en status (actief, wachtend, klaar).
- **Automatisch vernieuwen** (standaard elke 3 minuten) laadt de bibliotheek opnieuw; nieuw geclaimde games komen er vanzelf bij.
- **Stand-by:** als alles klaar is, wacht het programma op nieuwe games in plaats van te stoppen (`watch_for_new_games`).
- **Pauze als je zelf speelt** (0.7.2): start je zelf een echte game, dan pauzeert het idlen en gaat daarna verder.
- **Spelen op een ander apparaat** (1.5.2): Het idlen pauzeert als er een game draait op je Steam Deck, laptop of tweede pc en gaat twee minuten na het afsluiten verder. Games die dit programma zelf idlet tellen nooit mee, ook al toont Steam ze als „speelt nu”.
- **Rechtsklik** op een game: alleen deze starten, overslaan, winkelpagina openen, AppID kopiëren, eigen prijs instellen.

## Struikeldraad: speeltijd bewaken (1.9.4)

- **Merkt het zelf:** elke 10 minuten vraagt de app Steam naar de eigen uren. De app meldt zich als er twee uur lang niets bijkomt terwijl er spellen draaien, als losse spellen niets krijgen of als app en Steam meer dan 3 uur verschillen. De melding komt in het logboek, op de pc en op de telefoon, daarna volgt het sein veilig.
- **Nauwelijks vals alarm:** Steam meldt vaak laat. Daarom telt alleen echte looptijd, zijn er meerdere opvallende controles op rij nodig, begint het wachten opnieuw na een pauze, een slapende pc of uitblijvende antwoorden van Steam, en leert de app hoe laat Steam meestal is.
- **Jouw keuze:** alle grenzen staan in de instellingen onder ‘Struikeldraad’. De Steam Web API-sleutel is nodig; geleende familiespellen kunnen niet worden gecontroleerd.

### Struikeldraad: hoeveel er ontbreekt, waarom, en wat helpt (2.8.6)

- **Geen “er klopt iets niet” meer:** de struikeldraad noemt elk getroffen spel, met de uren in de app, de uren bij Steam, het verschil ertussen en het moment sinds wanneer Steam niet meer telt. Daaronder staat de waarschijnlijke oorzaak, bijvoorbeeld een internetstoring met tijden, op de pc en op de telefoon.
- **Repareren met één tik:** “Spel herstarten” sluit het spel af, start het opnieuw en haalt de ontbrekende tijd in. Met “Vanzelf repareren” doet de app dat alleen, hooguit twee keer per spel; daarna zegt ze wat er nog meer helpt. Beide kun je uitzetten, en de pagina toont wat er gerepareerd is en of Steam weer telt.
- **Eerder alarm:** een update van de app laat het wachten niet meer opnieuw beginnen. Bij een al beëindigd spel zijn 30 ontbrekende minuten genoeg voor een melding in plaats van drie uur. Beide grenzen staan in de instellingen.

## Internetstoring: doordraaien, daarna vergelijken (2.5.1)

- **Blijft rustig:** Valt het internet uit, dan merkt de app dat in plaats van te klagen. Spellen en prestaties gaan door, alleen Free Packages wacht. Eén keer per minuut (instelbaar, 1–60) kijkt hij of het internet terug is.
- **Controlelijst achteraf:** Zodra de pc weer online is, vergelijkt de app met Steam of speeltijd en prestaties zijn aangekomen en haalt in wat ontbreekt. Hij meet in plaats van te beloven: Valve documenteert dat prestaties later worden verstuurd, maar zegt niets over speeltijd.
- **Infobord op de telefoon:** De volgende keer dat je de telefoon-app opent, ligt er één keer een bord overheen: hoe lang de pc weg was, wat doorliep en wat is aangekomen. Een melding vertelt wanneer de pc terug is en hoe de vergelijking afliep.
- **Vals alarm weg:** Tijdens een storing zag de app zijn eigen testverbinding aan voor een spel dat jij had gestart (“Spacewar”) en herstartte hij elke minuut een ander spel.

### Internetstoringen afvinken, later terugkijken en alle IP-adressen zien (2.8.5)

- **Afgevinkt is weg:** de melding over een storing heeft een knop “Markeren als gelezen”. Daarna verdwijnt ze uit het overzicht, op de pc en op elke telefoon. Eerst bleef ze een hele dag staan.
- **Geschiedenis van de storingen:** de pc schrijft op wanneer het internet weg was, hoelang, en of daarna alles bij Steam aankwam. Pc en telefoon tonen het onder “Internet en IP-adressen”, met het aantal, de totale duur en de langste. Hoelang het bewaard blijft, of korte storingen meetellen en of er iets wordt opgeslagen, bepaal jij (*Instellingen → Cache*).
- **Welk apparaat heeft welk IP:** dezelfde pagina noemt de adressen van de pc en van je telefoons: thuisnetwerk, mobiel netwerk, VPN en het adres dat het internet ziet, met het land. Tikken kopieert. Het adres op het internet komt van Cloudflare; dat kan uit.

## Bescherming

- **Terugbetalingsbescherming** (0.6.3): games die minder dan 14 dagen geleden zijn gekocht **en** minder dan 2 uur gespeeld, blijven onaangeroerd – idlen kost je nooit je recht op terugbetaling.
- **Uitsluitingslijst:** anti-cheat-games worden nooit gestart.
- Steam staat 32 games tegelijk per account toe; het programma gaat daar nooit overheen.

## Slaapstand pc (2.7.9)

De pc valt niet vanzelf in slaap zolang er iets draait. Is alles klaar, dan gaat hij op verzoek slapen.

- **Geen knikkebollen meer:** zolang speeltijd, prestaties, gratis pakketten of kaarten draaien, valt de pc niet vanzelf in slaap. Het scherm mag wel uit, en zodra het werk stopt mag de pc gewoon slapen. Op de accu staat dit uit.
- **Een verkoop telt ook (3.2.8):** zolang je inventaris op de markt wordt gezet, valt de pc ook niet in slaap en gaat hij niet uit.
- **En daarna op verzoek het licht uit:** is alles klaar, dan kan de pc in de slaapstand, in de sluimerstand of uit. Standaard uit (*Instellingen → Slaapstand pc*); na één keer schakelt het zichzelf weer uit, tenzij je het elke keer wilt.
- **Er gaat niets verloren:** eerst mag 10 minuten lang niemand muis en toetsenbord aanraken, dan telt een venster vóór alles 2 minuten af: annuleren, later of nu. Geen programma wordt geforceerd gesloten; is er iets niet opgeslagen, dan vraagt Windows het en blijft de pc aan.
- **Attent:** hij wacht terwijl je speelt, terwijl een ander programma de pc wakker houdt (film, download) en desgewenst op bepaalde uren. Wat je zelf stopte, telt niet als klaar. “Alles stoppen” op de telefoon annuleert het ook.
- **Goed om te weten:** het deksel dichtdoen of zelf de slaapstand kiezen werkt altijd. Op Linux werkt afsluiten alleen met GNOME en KDE, omdat andere bureaubladen open programma’s niet eerst vragen; macOS kent geen sluimerstand.

## Onzichtbaar voor vrienden (3.2.9)

- Terwijl er spellen draaien, toont Steam je als offline aan je vrienden. Daarna komt je oude status terug. Aan je profiel verandert niets: de uren en recent gespeelde spellen blijven daar zichtbaar, volgens je privacy-instellingen.
- **Verborgen voordat het eerste spel start:** eerst verandert je status, dan volgen de spellen. Na het laatste spel komt je oude status terug, ook als het programma tussendoor is vastgelopen of afgesloten.
- **Uit totdat je het aanzet:** *Instellingen → Onzichtbaar voor vrienden*. Je kiest onzichtbaar of offline, de status daarna, voor welke modi en tussen welke uren. Een status die je zelf wijzigt, blijft staan.
- ‘Zoals eerst’ werkt alleen als Steam het programma je status vertelt. Zo niet, dan wordt niets verborgen en staat dat in het logboek. Een vaste status werkt altijd.
- **Ook op Android en iPhone:** de pagina's voor speeltijd en achievements laten zien of je verborgen bent, en ‘Nu tonen’ of ‘Weer verbergen’ verandert dat voor deze sessie. Alle instellingen staan ook op de telefoon.
- Anders wacht het eerste spel hooguit 12 seconden en start het ook als Steam niet meewerkt. (*Spellen pas starten als ik verborgen ben*)

## Betaalde prijzen (3.3.0)

- Leest je eigen aankoopgeschiedenis bij Steam, zodat de prijs per uur rekent met wat je echt hebt betaald. Daarvoor is de weblogin nodig (sessionid en steamLoginSecure). Het programma leest alleen: het koopt niets, geeft niets terug, en de lijst blijft op deze pc.
- **De prijs per uur rekent eindelijk met jouw geld:** kies “Wat ik echt betaalde (aankoopgeschiedenis)” als prijsbron, en het doel en de statistieken gebruiken wat je in de uitverkoop betaalde in plaats van de volle prijs. Herkent het programma een naam niet, dan vertel je het één keer welk spel het is.
- Steam toont van een winkelwagen alleen het totaal. Het programma verdeelt het en markeert zulke prijzen als schatting (≈).
- **Terugbetalingen in beeld:** Steam neemt een spel terug binnen 14 dagen en met minder dan 2 uur speeltijd. De lijst toont de laatste dag, en het programma waarschuwt voordat die voorbij is of als zo'n spel veel goedkoper is geworden. Jij beslist en klikt zelf in Steam.
- **Ook op Android en iPhone:** de pagina “Betaalde prijzen” in de bibliotheek toont totalen, aankopen en termijnen, met zoeken en filters. Alleen beheerderstelefoons zien die zolang je op de pc niets anders kiest, en de telefoon bewaart niets.

## Wat idlen aan stroom kost (3.0.9)

- **Een gewoon bedrag in plaats van een gevoel:** de statistiekpagina op de pc en de pagina voor speeltijd op de telefoon tonen wat idlen vandaag, in 7 dagen, deze maand, dit jaar en in totaal kost. Al vastgelegde uren tellen mee. Veel games tegelijk blijven één pc, dus zijn stroom telt maar één keer.
- **Een schatting, en dat staat er ook:** het programma kan het verbruik niet meten. Het begint met typische waarden (60 W, 0,373 € per kWh) en zegt dat erbij tot je je eigen invult. Verander je een waarde, dan wordt het verleden opnieuw berekend.
- **Als de pc toch al aan staat:** dan tellen alleen de paar extra watts van het idlen, altijd of op de uren en dagen die je kiest. Een tweede prijs voor nachtstroom kan ook, en er zijn 30 valuta's.

## Eén knop stopt alles (1.9.7)

- **Alles stoppen:** beëindigt met één klik al het lopende werk: spellen, prestaties, Free Packages, ruilkaarten, zoekacties en downloads. Het programma blijft open en automatische starts rusten tot je zelf iets start.
- **Alles stoppen en afsluiten:** beëindigt alles netjes, slaat op en sluit daarna het programma echt af, met alles op de achtergrond. Anders dan het kruisje verdwijnt het nooit alleen maar naast de klok.
- **Jouw keuze:** wat er stopt, of er eerst wordt gevraagd, hoe lang automatische starts rusten en hoeveel tijd spellen krijgen om te sluiten. Beide knoppen staan ook in het menu van het pictogram naast de klok.

## 🏆 Ranglijstjager (1.9.5)

- **Totale speeltijd met live aftellen:** de statistiekpagina telt offline de uren van je hele bibliotheek op en telt op de seconde af tot het volgende doel: 10.000, 20.000, 50.000 … of elke 2.000 uur een, net wat je wilt. Het aftellen loopt alleen zolang er games draaien.
- **Je echte tempo:** het programma meet hoeveel uur er per dag echt bij komt in plaats van uit te gaan van 32 games dag en nacht. Is je speeltijddoel al vóór de volgende mijlpaal bereikt, dan zegt het dat. Er hoort ook een rangtitel bij, van “Nieuwkomer” tot “Heer der klokken”.
- **Je plaats op Steam Ladder (2.1.2):** met je eigen Steam Ladder-sleutel zie je ook je plaats in de wereld, de regio en het land, en wie je als volgende inhaalt en wanneer. Zonder sleutel werkt al het andere precies zo. De sleutel komt uit je account op steamladder.com, wordt versleuteld opgeslagen en gaat nergens anders heen. Uit zichzelf vraagt het programma elke 10 minuten (instelbaar, 3.0.0), vaker alleen met de knop, en naast de cijfers staat een link naar steamladder.com.
- **Ranglijstjager: elke volgende plaats, ook ver onder de top 100 (2.9.2):** Elke dag vooruitgang: de app onthoudt bij elke blik je plaats op Steam Ladder. Naast land, regio en wereld zie je hoeveel plaatsen je hebt gewonnen sinds de vorige dag (of een week, een maand, de allereerste blik). De volgende plaatsen: een tabel toont de plaatsen direct boven je, hoeveel uren ze kosten en wanneer je er ongeveer bent. Stappen, aantal rijen en vergelijking zijn instelbaar, tot elke afzonderlijke plaats. Nummers in plaats van namen: Steam Ladder geeft de app alleen de namen van de beste 100. De uren voor de plaatsen daaronder zijn eerst geschat en volgen na ongeveer een dag je echte klim. Zodat je plaats echt beweegt, vraagt de app Steam Ladder vóór een blik je profiel opnieuw te lezen, hooguit elke 4 uur; dat kun je uitzetten.
- **Een klein feestje als je totale speeltijd een doel bereikt, op de pc en op de telefoon (3.0.7):** 20.000 uur bereik je maar één keer: als je totale speeltijd een doel bereikt, melden de pc en de telefoon-app het. Elk doel wordt precies één keer gevierd, ook na een herstart. Was het tot 7 dagen voor deze update al bereikt, dan wordt het feestje ingehaald. Het stoort niet: een kleine melding met de knop “Afbeelding tonen”, meer niet. Ze wacht zolang je zelf speelt, en 's nachts tot de ochtend. Een afbeelding om te delen: je uren, de dagen achter elkaar, de datum en het aantal games, breed, vierkant of staand. Op de pc bewaar of kopieer je haar, op de telefoon deel je haar. Tot dan blijft ze op je apparaat. Alle bereikte doelen staan onder Bereikte doelen. Jouw doelen: 20.000 uur is pas het begin. Onder Instellingen → Ranglijstjager → Feestje bij een doel vul je er zoveel in als je wilt, ook met naam, of vier je de etappes van het aftellen. Confetti, stille uren, kleuren en de inhoud van de afbeelding zijn ook instelbaar.
- **Steam Ladder met één tik opnieuw opvragen, op de telefoon en op de pc (3.0.0):** Een knop direct bij de cijfers: “Steam Ladder opnieuw vragen” staat op de telefoon onder Totale uren en in het pc-venster onder je plaatsen. De telefoon geeft de opdracht door aan de pc, de sleutel blijft daar. Land, regio en wereld tegelijk: elke 10 minuten laadt de pc alle drie. Bij de volgende plaatsen wissel je ertussen, zonder nieuw verzoek. Nieuwe uren op vaste tijden: om 0, 4, 8, 12, 16 en 20 uur vraagt de app Steam Ladder je profiel opnieuw te lezen. Weigert het, dan probeert de app het elke minuut opnieuw. De eerste keer wacht op de volgende van deze tijden. Beide intervallen zijn instelbaar. De limiet in beeld: onderaan zie je hoeveel van de 1.000 verzoeken per uur deze app heeft gebruikt en vanaf wanneer Steam Ladder nieuwe uren kan lezen. De app telt haar eigen verzoeken, omdat Steam Ladder het niet meldt. Na “te veel verzoeken” pauzeert ze een uur.
- **Inhaalcalculator voor de speeltijdranglijst van een game (3.0.8):** Wanneer haal je wie in: vul de uren van andere spelers in, gerust meerdere tegelijk. De app toont hoelang het duurt en op welke dag je voor ligt: als de ander stopt, als hij zo doorgaat en als hij 24/7 draait. Je eigen uren staan er al. Een link in plaats van typen: plak de link naar een openbaar Steam-profiel, dan haalt de pc de uren en het tempo van de laatste twee weken rechtstreeks bij Steam op. Bij getypte uren berekent de app het tempo zodra je ze een dag later nog eens invult. Hij zegt ook “nooit”: een game telt hoogstens 24 uur per dag, dus wie dag en nacht draait, is niet in te halen. De app waarschuwt ook als je doelspeeltijd de game eerder zou stoppen. Waar je hem vindt: klik met rechts op een game in de speeltijdlijst → “Inhalen op de ranglijst …”, of de knop “Inhaalcalculator” op de statistiekpagina. De telefoon toont het resultaat op de pagina van de game. De app leest de ranglijsten per game op steamladder.com niet uit; een link opent ze.
- **Ranglijstjager: plaatsen en uren in één lijst, cijferkaarten bovenaan (3.0.1):** Eén lijst in plaats van twee: de volgende plaatsen en de doelen in uren staan in één lijst, gesorteerd op uren. Elke rij toont plaats en uren naast elkaar. Bij een doel als 20.000 h zie je ook naar welke plaats het leidt (≈ = geschat). Makkelijker tot rechts te lezen: om de andere rij is gekleurd en de rij onder de muis valt op. Instellingen → Ranglijstjager → Lijst met plaatsen en doelen afwisselend kleuren biedt rijen, kolommen, beide of niets. Eerst het overzicht: de kaarten met titels, totale speeltijd, accountwaarde en achievements staan nu boven de ranglijstjager. Dat kan uit (Cijferkaarten boven de ranglijstjager tonen). Betere schatting: een snelle of trage klim vertekent de plaatsen vlak onder de top 100 niet meer, en elke rij gebruikt het tempo dat boven de lijst staat.

### Alleen betaalde games vergelijken, uren live op de iPhone (2.4.9)

- **Twee totalen onder elkaar:** De ranglijstjager toont een tabel met de hele bibliotheek en met alleen de betaalde games: uren, games, wat er nu loopt, tempo en het volgende doel. Beide tellen elke seconde mee.
- **Eén schakelaar voor alles:** Het grote getal, de afteller en de tabel met doelen wisselen tussen *Alles* en *Alleen betaalde games*. Jij beslist of games die niet meer verkocht worden als betaald tellen.
- **(2.7.3) Nieuwe weergave van de totale speeltijd: “Telt voor Steam”.** Die laat de spellen weg die Steam nog leert kennen, op de pc en in de telefoon-apps, met een eigen aftelling en eigen doelen. Op de telefoon wisselt u door op een regel te tikken.
- **(2.7.6) Totale speeltijd met tot 20 decimalen:** vanaf de vierde wordt die opgesplitst in uren, minuten, seconden, milliseconden enzovoort tot de attoseconde. Hij telt live, op de pc en in de telefoon-apps.
- **Eerlijk over de grap:** Steam telt alleen minuten, vanaf daar telt het programma verder. De klok daarvan eindigt bij nanoseconden. De drie stappen daaronder zijn pure show, en dat staat ook bij de instelling.
- **(2.8.4) Aftellen zonder tegels:** de tijd tot de volgende etappe staat er nu net zo als de totale speeltijd, als één eenvoudige regel: 3 dagen · 21 h · 47 min · 49 s. Het hele gedeelte is compacter.
- **(2.8.4) Twee doelen tegelijk:** naast de volgende etappe loopt een tweede aftelling naar een ver doel, 100.000 uur als je niets anders kiest (*Instellingen → Ranglijstjager → Tweede doel ernaast, in uren*, 0 = uit). In een smal venster staan ze onder elkaar.
- **(2.8.4) Het totaal in dagen:** onder de totale speeltijd staat “= 730,4 dagen in totaal”. Dat is dezelfde tijd omgerekend, niets om op te tellen. Als je wilt wordt die opgesplitst in dagen, uren, minuten en seconden, of uitgezet (*Totale speeltijd eronder in dagen omrekenen*).
- **iPhone-app:** Het totaal aantal uren heeft twee decimalen en telt live mee, met dezelfde schakelaar voor betaalde games.

## Geschatte tijd (ETA)

Het programma leert hoe snel het echt werkt en wanneer je pc meestal aanstaat. De eindtijd is een echte datum. Beweeg de muis over de ETA-kaart om de berekening te zien.

**Totale resterende tijd (alle modi)** (1.0.7): de balk bovenaan het overzicht combineert Free Packages, Prestaties en Speeltijd. Ze draaien naast elkaar, dus het totaal is het moment waarop de traagste modus – de *bottleneck* – klaar is, niet de som. Opgehaalde spellen worden eerst ontgrendeld en daarna geïdled; Prestaties en Speeltijd delen de 32 plaatsen van Steam. Draait er nog niets, dan toont hij een voorbeeld van de aangevinkte Free Packages-stappen.
