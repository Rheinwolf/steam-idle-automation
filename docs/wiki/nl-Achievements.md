# Prestaties 🏆

> Prestaties staan **standaard uit**. Ze ontgrendelen is jouw keuze – veel spelers zien het als valsspelen op je eigen profiel, en sommige games reageren erop.

## Modi

- **Alleen prestaties:** het programma loopt games met prestaties af en ontgrendelt ze, zonder speeltijd te idlen (sessie van 5 seconden per game).
- **Prestatieoverzicht per game** (0.6.7): rechtsklik op een game › *Prestaties …* toont elke prestatie met haar ontgrendelpercentage. Ontgrendel of **vergrendel opnieuw** losse prestaties.
- **Natuurlijk ontgrendelen** (0.6.8): de meest voorkomende prestaties eerst (wereldwijd percentage), met een willekeurige pauze – lijkt op echt spelen in plaats van 50 trofeeën in één seconde.

## Instellingen

| Instelling | Betekenis |
|---|---|
| Tegelijk (`achievements_max_parallel`) | los van speeltijd, standaard 1 |
| Maximaal per game (`achievements_max`) | `0` = alle |
| Pauze ertussen (`achievements_delay_seconds`) | seconden tussen twee prestaties |
| Willekeurig tot (`achievements_delay_max_seconds`) | bij natuurlijk ontgrendelen: willekeurige pauze tussen beide waarden |
| Natuurlijke volgorde (`achievements_natural`) | veelvoorkomende eerst |
| Volgorde (`achievements_order`) | voortgang, meeste/minste prestaties, meeste open, naam, willekeurig |

## Ontgrendeltempo als bij echt spelen (1.5.4)

Voor de Achievements-modus: volgorde en pauzes volgen een echte speelbeurt in plaats van een vast aantal seconden. Elk spel blijft al die tijd open en houdt zijn plek bezet. Bedoeld voor singleplayer-achievements op je eigen account; de uitsluitlijst (multiplayer- en anti-cheatspellen) blijft gelden.

- **Volgorde en pauzes uit de wereldwijde ontgrendelpercentages:** eerst de gewone achievements, en hoe zeldzamer de volgende, hoe langer de pauze. Jij kiest de uren per game of de gemiddelde minuten per achievement.
- **Of zoals het openbare profiel van een vriend:** dezelfde volgorde en pauzes als bij diens ontgrendeltijden, sneller als je wilt. Achievements die de vriend niet heeft en games die het profiel niet toont, volgen de wereldwijde percentages of blijven vergrendeld – jouw keuze.
- **Standaard uit, elke waarde instelbaar:** nieuwe groep *Ontgrendeltempo (als een speelbeurt)* in de instellingen met willekeurige afwijking, kortste en langste pauze en live voorbeeld (`ach_pace_*` in `config.json`). De uitsluitingslijst blijft gelden, een gestopte run gaat later verder en Steam toont zoals altijd de echte ontgrendeldatum.

## Ontgrendeltempo volgens echte profielen (2.5.4)

- **Meerdere profielen:** Tot vijf openbare profielen kunnen als sjabloon dienen. De app neemt het eerste dat past of het profiel met de meeste achievements. Profielen die privé zijn, te weinig tijdstippen hebben of de meeste achievements op hetzelfde moment kregen, slaat hij over.
- **Past bij jouw tijd:** Neem volgorde en pauzes over of alleen de volgorde, en rek het hele sjabloon uit of kort het in tot de uren die je wilt. Achievements die het profiel mist, kunnen ertussen komen waar hun wereldwijde percentage past. Op verzoek wordt 's nachts niets ontgrendeld.
- **Voorbeeld per spel:** “Temposjabloon” bij de achievements van een spel toont volgorde, pauze en verwachte tijd voordat er iets gebeurt. Elk spel kan een eigen profiel hebben.
- **Weinig wordt bewaard:** Alleen de namen van achievements en de seconden ertussen, geen naam, geen SteamID, geen datum. Een gepauzeerd spel gaat verder met hetzelfde sjabloon, ook offline (30 dagen, instelbaar, te verwijderen op de cachepagina).

## Verloren 100 %: voltooide games die nieuwe achievements kregen (3.2.0)

Een ontwikkelaar voegt achievements toe aan een game die je allang af had, en de game zakt stilletjes onder de 100 %. Het programma onthoudt je perfecte games, vergelijkt ze met Steam en waarschuwt je. Met een Web API-sleutel wordt Steam zelf gevraagd; zonder sleutel worden alleen de bestanden van de Steam-client op deze pc gelezen en valt een wijziging soms pas laat op.

- **Het programma houdt je perfecte games in de gaten:** voegt een ontwikkelaar achievements toe aan een game die je allang af had, of worden er teruggezet, dan zakt die stilletjes onder de 100 %. Nu krijg je een melding, en een lijst toont welke game het was, wanneer het gebeurde en hoeveel achievements er ontbreken.
- **Terug naar 100 %:** je kiest of de achievementsmodus zulke games meteen oppakt, een paar dagen wacht of ze aan jou overlaat. Een knop in de lijst geeft één game of allemaal door, na een vraag.
- **Opgelost:** de achievementsmodus keek nooit meer naar een game die één keer af was, dus latere achievements bleven voor altijd vergrendeld.
- **Alles instelbaar:** hoe vaak wordt gekeken, wat wordt gemeld en vanaf hoeveel nieuwe achievements, games uit de Steam-familie, meldingen op de pc en de telefoon.
- **Android en iPhone:** dezelfde lijst met dezelfde knoppen, op de achievementspagina en op de eerste pagina zodra er een game openstaat.

## Snelste 100 %, gidsen zoeken en achievements door de tijd (1.6.5)

- **Welke game is bijna klaar?** *Snelste 100 % …* in het overzicht en in de statistieken sorteert je onafgemaakte games op wat er nog in de weg staat, op basis van de wereldwijde ontgrendelpercentages van de achievements die je nog mist. Inspanning is een puntenaantal om games te vergelijken, geen aantal uren.
- **Een gids voor elke achievement:** *Gids zoeken* opent een zoekopdracht naar precies deze achievement, op Steam, Google, DuckDuckGo, Bing, YouTube of een eigen adres.
- **Achievements door de tijd:** een staafdiagram in de statistieken toont je ontgrendelingen per dag, week, maand of jaar, met de beste dag en dagen op rij. Met een API-sleutel komen de tijden van Steam, zonder sleutel uit de bestanden van de Steam-client op deze pc. Alle opties staan in de instellingen (`ach_fast_*`, `ach_guide_*`, `ach_chart_*`).

## Lijsten

Tabbladen **Alle / Open / Klaar / Gecontroleerd / Overgeslagen**. *Gecontroleerd* zijn games waar niets ontgrendeld kon worden (bijv. door de server beschermde prestaties).

- **Beschermde opnieuw proberen:** de Prestaties-tabbladen hebben een nieuwe knop *🔁 Beschermde opnieuw proberen (n)*, net als *Overgeslagen opnieuw proberen* bij Free Packages. Hij stuurt elke titel uit *Gecontroleerd* terug naar *Open*, en de volgende Prestaties-ronde controleert hem opnieuw tegen de huidige lijst van Steam. Prestaties die Steam als beschermd markeert (alleen de server) kan nog steeds geen enkele tool vrijspelen – opnieuw proberen helpt als een spel is bijgewerkt of er eerder iets misging. (0.9.4) Sinds 0.9.6 verschijnt de knop *🔁 Opnieuw proberen ▾* alleen op het tabblad *Gecontroleerd*, met ruimte en zonder getal; het menu biedt alle beschermde titels, één titel gaat via rechtsklik.
- **Geen licentie:** Na een gratis weekend, een terugbetaling of een lening blijft het spel in de lijst, maar Steam start het niet meer. Zulke spellen gelden als gecontroleerd in plaats van in elke ronde te mislukken, en komen vanzelf terug zodra je ze bezit. (1.7.5)
- **De run gaat verder:** Steam ontgrendelt geen achievements van een DLC die niet op je account staat, en toch klopte het programma op elke deur. Nu vraagt het Steam eerst, laat ze weg, vinkt het spel af zodra de rest klaar is en geeft de plek aan het volgende. Door de ontwikkelaar gearchiveerde achievements worden ook overgeslagen. (2.4.5)
- **‘Ontbrekende DLC's’:** een knop boven de achievementlijst toont elke DLC met het spel, het aantal achievements en de prijs. Een gratis DLC opent met één klik in Steam; het programma koopt of haalt nooit iets vanzelf. (2.4.5)
- **Komt vanzelf terug:** zodra de DLC op het account staat, 10 minuten nadat je hem in Steam hebt geopend of na 7 dagen, is het spel weer open. Alles is instelbaar en uit te zetten. (2.4.5)
- **Geen pauze na een weigering:** weigert Steam een achievement, dan wacht het programma niet meer voor het volgende. (2.4.5)
- **Regelnummers:** het nummer helemaal links toont de plaats in de lijst zoals die nu te zien is. Het is alleen houvast bij het scrollen en sorteert niets; de volgorde komt uit het menu. Uit te zetten in de instellingen. (1.7.6)

## Beschermde prestaties

Sommige games houden prestaties op hun eigen servers. Het programma leest Steams schema (`appcache/stats/UserGameStatsSchema_<id>.bin`) en slaat ze over in plaats van het steeds opnieuw te proberen. Games die Steam weigert (bijv. een init-fout) worden voor de huidige run overgeslagen.

## Aantallen vooraf

Met een API-key zie je *ontgrendeld / totaal* voor elke game direct, en games op 100 % worden automatisch overgeslagen. Zonder key tonen alleen games in Steams cache aantallen.

**Twee prestatietellingen** (1.0.9): *Hele bibliotheek* telt elke prestatie van elk spel dat je bezit. *Zoals het Steam-profiel* laat spellen weg die in de winkel als "Steam is learning about this game" gemarkeerd zijn – Steam telt die niet mee in de prestatievitrine en bij voltooide spellen. Elke telling zet je aan of uit in de Instellingen naast *Natuurlijk ontgrendelen*. De eerste controle leest één winkelpagina per 2 seconden en wordt daarna onthouden (`profile_features_cache.json`). Spellen zonder winkelpagina kunnen niet gecontroleerd worden en tellen mee. Sinds 1.1.3 tonen de instellingen hoe ver deze controle is (*x van y games gecontroleerd*), en *Controle opnieuw starten …* verwijdert de cache volledig en controleert alle games opnieuw.

**Hele Steam-catalogus** (1.1.9): met *Hele Steam-catalogus cachen* controleert de app niet alleen je bibliotheek, maar elke app op Steam – je eigen spellen eerst, dan de rest. Nieuwe spellen zijn dan al bekend als ze binnenkomen. *Catalogus bijwerken* vraagt alleen nieuwe en gewijzigde apps op (ook vanzelf één keer per dag), *Catalogus opnieuw opbouwen …* verwijdert `steam_catalog.json` en `profile_features_cache.json` en begint bij nul. De eerste volledige ronde duurt ongeveer twee dagen op de achtergrond. Vereist Web API-sleutel en SteamID64.

**Alles in de catalogus** (1.2.0): de catalogus bewaart ook de winkelgegevens van elke app – soort (game, demo, DLC, mod, software, soundtrack …), prijs, korting en of hij prestaties of ruilkaarten heeft. Aantallen en de profielcontrole worden alleen gevraagd voor apps met prestaties. *Catalogusstatistiek …* toont de totalen.

**Steam-profielcontrole omvat weer de hele catalogus (aantallen eerst, 429 remt af)** (1.2.8): games met *Steam-prestaties* in de winkel worden ook gecontroleerd zolang hun precieze aantal nog ontbreekt, en de controle neemt de hele catalogus op zodra de aantallen er zijn, zonder op de winkeldetails te wachten.

**Prestatiepotentieel** (1.2.0): het tabblad Prestaties toont nu ook hoeveel prestaties je zou hebben als elk free package ingewisseld en elke prestatie ontgrendeld is (*Potentieel …*: jouw prestaties, de free packages die je nog niet hebt, hun prestaties, het totaal, wat nog openstaat en de free packages met de meeste prestaties). Apps die je al hebt tellen één keer.

**Tabel: wat er op heel Steam mogelijk is** (2.2.1): **Alles in één oogopslag:** een kleine tabel op het tabblad Prestaties heeft drie rijen: *Bibliotheek*, *Met alle gratis pakketten* en *Alle spellen op Steam*. Elke rij toont de spellen, hun prestaties, wat je al hebt en onder *Telt voor Steam* het deel dat op je profiel verschijnt. Elke rij bevat de rij erboven. **Geen verzonnen getallen:** de laatste rij heeft de Steam-catalogus in de cache nodig; tot dan staat dat er in plaats van een nul. Zolang er spellen niet gecontroleerd zijn, betekent *≥* "minstens". Spellen die niet meer te koop zijn tellen niet mee, en een opmerking zegt om hoeveel prestaties het gaat. **Instelbaar:** de knop *Tabel* klapt de tabel in; kolommen, niet meer verkochte spellen en demo's zijn in de instellingen om te schakelen. In een laag venster gaat de lijst voor, een klik op de knop toont de tabel toch.

## Statistieken- & prestatie-editor (1.3.7)

Rechtsklik op een game → *Statistieken bewerken (waarden wijzigen) …* opent alle statistieken van de game: naam, huidige waarde, standaardwaarde en de grenzen die de game stelt. Tik op een rij, typ een nieuwe waarde (`1 000`, `1,5` en `1.5` werken) en druk op *Opslaan*. Voordat er iets naar Steam gaat, controleert het programma de regels van de game: onder het minimum, boven het maximum of lager dan voorheen bij een statistiek die alleen mag stijgen wordt geblokkeerd; een grotere sprong dan de game per opslag toestaat of een zeer grote wijziging geeft een waarschuwing. 🔒 markeert beschermde statistieken (alleen de server van de game mag ze wijzigen), ⌀ gemiddelden (alleen-lezen).

Voor elke opslag gaan de oude waarden naar `stats_backups/<AppID>/` in de gegevensmap; *Back-up …* zet ze terug. *Alles resetten …* (eerst inschakelen in de instellingen) zet elke statistiek terug, desgewenst ook elke prestatie – Steam kan dat niet ongedaan maken. Alle opties staan onder *Instellingen → Statistieken- & prestatie-editor*; zie de [instellingenreferentie](nl-Settings-Reference).

## Sets met achievements en doelen (2.5.9)

- **Tabblad “Sets”:** Rechtsklik op een spel → achievements → “Sets”. Elke update, DLC of klasse die Steam als set toont, krijgt een eigen rij met een balk, wat nog ontbreekt en wat onbereikbaar is.
- **Een doel per set:** 50%, een getal of 0 om een set dicht te laten. “Tot het doel ontgrendelen” ontgrendelt precies zoveel, standaard de meest voorkomende eerst.
- **De automatische modus houdt zich eraan:** Zijn alle sets op hun doel, dan wordt het spel afgevinkt en gaat de plek naar het volgende. Een nieuw doel opent het weer.
- **Ook met de hand:** Achievements van een ontbrekende DLC en gearchiveerde krijgen een 🧩 en worden overgeslagen als je zelf ontgrendelt, zoals de automatische modus al deed.
- **Een eerlijk resultaat:** Na het opslaan kijkt het programma nog eens en zegt hoeveel Steam er oversloeg, weigerde of terugdraaide.
