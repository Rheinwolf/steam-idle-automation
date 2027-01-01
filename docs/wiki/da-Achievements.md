# Præstationer 🏆

> Præstationer er **slået fra som standard**. Det er din beslutning at låse dem op – mange spillere regner det for snyd i deres egen profil, og nogle spil reagerer på det.

## Tilstande

- **Kun præstationer:** Programmet går spil med præstationer igennem og låser dem op uden at idle spilletid (en omgang på 5 sekunder pr. spil).
- **Præstationsvisning pr. spil** (0.6.7): Højreklik på et spil › *Præstationer …* viser hver præstation med dens oplåsningsprocent. Lås enkelte præstationer op eller **lås dem igen**.
- **Naturlig oplåsning** (0.6.8): de mest almindelige præstationer først (efter oplåsningsprocenten på verdensplan) med en tilfældig pause imellem – ligner rigtigt spil i stedet for 50 trofæer på ét sekund.

## Indstillinger

| Indstilling | Betydning |
|---|---|
| Spil på én gang (`achievements_max_parallel`) | adskilt fra Spilletid, standard 1 |
| Maksimum pr. spil (`achievements_max`) | `0` = alle |
| Pause imellem (`achievements_delay_seconds`) | sekunder mellem to præstationer |
| Tilfældigt op til (`achievements_delay_max_seconds`) | ved naturlig oplåsning: tilfældig pause mellem de to værdier |
| Naturlig rækkefølge (`achievements_natural`) | de almindelige først |
| Rækkefølge (`achievements_order`) | fremskridt, flest/færrest præstationer, flest åbne, navn, tilfældigt |

## Oplåsningstempo som en gennemspilning (1.5.4)

Til tilstanden Præstationer: Rækkefølge og pauser følger en rigtig gennemspilning i stedet for et fast antal sekunder. Hvert spil er åbent i hele sin tid og beholder sin plads. Beregnet til singleplayer-præstationer på din egen konto; udelukkelseslisten (multiplayer- og anti-cheat-spil) gælder stadig.

- **Rækkefølge og pauser ud fra oplåsningsprocenterne på verdensplan:** almindelige præstationer først, og jo sjældnere den næste er, desto længere er pausen. Du indstiller timerne pr. spil eller de gennemsnitlige minutter pr. præstation.
- **Eller som en vens offentlige profil:** den samme rækkefølge og de samme pauser som i vennens oplåsningstider, hurtigere, hvis du vil. Præstationer, vennen ikke har, og spil, profilen ikke viser, følger procenterne på verdensplan eller forbliver låst – dit valg.
- **Slået fra som standard, hver værdi kan indstilles:** ny indstillingsgruppe *Oplåsningstempo (som en gennemspilning)* med tilfældig variation, korteste og længste pause og en live forhåndsvisning (`ach_pace_*` i `config.json`). Udelukkelseslisten gælder stadig, en stoppet kørsel fortsætter senere, og Steam viser som altid den rigtige oplåsningsdato.

## Oplåsningstempo efter rigtige profiler (2.5.4)

- **Flere profiler:** Op til fem offentlige profiler kan tjene som skabelon. Appen tager den første, der passer, eller den med flest præstationer. Den går forbi profiler, der er private, har for få oplåsningstidspunkter eller fik de fleste præstationer i samme øjeblik.
- **Passer til din tid:** Overtag rækkefølge og pauser eller kun rækkefølgen, og stræk eller skrump hele skabelonen til de timer, du vil have. Præstationer, som profilen mangler, kan lægges ind imellem, hvor deres andel på verdensplan passer. Efter ønske låses intet op om natten.
- **Forhåndsvisning pr. spil:** »Temposkabelon« i et spils præstationer viser rækkefølge, pause og forventet tid, før der sker noget. Hvert spil kan have sin egen profil.
- **Kun lidt gemmes:** kun præstationernes navne og sekunderne mellem dem, intet navn, intet SteamID, ingen dato. Et spil på pause fortsætter med den samme skabelon, også offline (30 dage, kan indstilles, kan slettes på cachesiden).

## Tabte 100 %: færdige spil, der fik nye præstationer (3.2.0)

En udvikler føjer præstationer til et spil, du gjorde færdigt for længe siden, og spillet falder stille og roligt under 100 %. Programmet husker dine perfekte spil, sammenligner dem med Steam og fortæller dig, når det sker. Med en Web API-nøgle spørges Steam selv; uden en læses kun Steam-klientens filer på denne pc, så nogle ændringer dukker sent op.

- **Programmet holder øje med dine perfekte spil:** Når en udvikler føjer præstationer til et spil, du gjorde færdigt for længe siden, eller nulstiller nogle, falder spillet stille under 100 %. Nu får du en besked, og en liste viser, hvilket spil det var, hvornår det skete, og hvor mange præstationer der mangler.
- **Tilbage til 100 %:** Du vælger, om præstationstilstanden tager sådanne spil med det samme, venter nogle dage eller overlader dem til dig. En knap i listen giver ét spil eller dem alle videre, efter et spørgsmål.
- **Rettet:** Et spil, der engang blev færdigt, blev aldrig tjekket igen af præstationstilstanden, så senere præstationer forblev låst for evigt.
- **Alt kan indstilles:** hvor ofte der kigges, hvad der meldes og fra hvor mange nye præstationer, spil fra Steam-familien, beskeder på pc'en og telefonen.
- **Android og iPhone:** den samme liste med de samme knapper, på siden Præstationer og på den første side, så snart et spil er åbent.

## Hurtigste 100 %, søgning efter vejledninger og præstationer over tid (1.6.5)

- **Hvilket spil er næsten færdigt?** *Hurtigste 100 %* i oversigten og i statistikken rangordner dine ufærdige spil efter, hvor meget der stadig står i vejen, ud fra oplåsningsprocenterne på verdensplan for de præstationer, du stadig mangler. Indsatsen er et antal point til at sammenligne spil, ikke et antal timer.
- **En vejledning til hver præstation:** *Søg efter en vejledning* åbner en søgning efter præcis denne præstation på Steam, Google, DuckDuckGo, Bing, YouTube eller en adresse, du selv vælger.
- **Præstationer over tid:** Et søjlediagram i statistikken viser dine oplåsninger pr. dag, uge, måned eller år, med bedste dag og dage i træk. Med en API-nøgle kommer tiderne fra Steam, uden en fra Steam-klientens filer på denne pc. Hver valgmulighed er i indstillingerne (`ach_fast_*`, `ach_guide_*`, `ach_chart_*`).

## Lister

Fanerne **Alle / Åbne / Færdige / Tjekket / Sprunget over**. *Tjekket* er spil, hvor intet kunne låses op (f.eks. serverbeskyttede præstationer).

- **Prøv beskyttede igen:** Fanerne i Præstationer har en ny knap *🔁 Prøv beskyttede igen (n)*, ligesom *Prøv oversprungne igen* i Gratispakker. Den sender hver titel fra *Tjekket* tilbage til *Åbne*, og den næste præstationskørsel tjekker den igen mod Steams aktuelle liste. Præstationer, som Steam mærker som beskyttede (kun på serveren), kan stadig ikke låses op af noget værktøj – et nyt forsøg hjælper, når et spil er opdateret, eller noget mislykkedes før. (0.9.4) Siden 0.9.6 vises knappen *🔁 Prøv igen ▾* kun på fanen *Tjekket*, adskilt og uden tal; dens menu tilbyder alle beskyttede titler, og en enkelt titel prøves igen med et højreklik.
- **Ingen licens:** Efter en gratis weekend, en refundering eller et lån bliver spillet på listen, men Steam starter det ikke længere. Sådanne spil regnes som tjekket i stedet for at mislykkes i hver kørsel og kommer tilbage af sig selv, når du ejer dem. (1.7.5)
- **Kørslen går videre:** Steam låser ikke præstationer op fra en DLC, der ikke er på din konto, og programmet bankede på hos hver af dem alligevel. Nu spørger det Steam først, udelader dem, hakker spillet af, når alt andet er færdigt, og giver dets plads til det næste. Præstationer, som udvikleren har arkiveret, udelades også. (2.4.5)
- **»Manglende DLC'er«:** En knap over præstationslisten viser hver sådan DLC med dens spil, antallet af præstationer og prisen. En gratis DLC åbner i Steam med ét klik; programmet køber eller tilføjer aldrig noget selv. (2.4.5)
- **Kommer tilbage af sig selv:** Når DLC'en er på kontoen, 10 minutter efter at du åbnede den i Steam, eller efter 7 dage, er spillet åbent igen. Alt dette kan justeres eller slås fra. (2.4.5)
- **Ingen pause efter et afslag:** Hvis Steam afviser en præstation, venter programmet ikke længere før den næste. (2.4.5)
- **Rækkenumre:** Tallet længst til venstre viser pladsen på listen, som den vises lige nu. Det er kun en hjælp ved rulning og sorterer intet; rækkefølgen kommer fra menuen. Kan slås fra i indstillingerne. (1.7.6)

## Beskyttede præstationer

Nogle spil opbevarer præstationer på deres servere. Programmet læser Steams skema (`appcache/stats/UserGameStatsSchema_<id>.bin`) og springer dem over i stedet for at prøve igen og igen. Spil, som Steam afviser (f.eks. en startfejl), springes over i den aktuelle kørsel.

## Tal på forhånd

Med en API-nøgle ser du *låst op / i alt* for hvert spil på én gang, og spil på 100 % springes automatisk over. Uden en nøgle viser kun de spil tal, som Steam allerede har i cachen.

**To præstationstal** (1.0.9): *Hele biblioteket* tæller hver præstation i hvert spil, du ejer. *Som Steam-profilen* udelader spil, der er mærket »Steam lærer om dette spil« i butikken – dem tæller Steam ikke med i profilens præstationsudstilling og gennemførte spil. Slå hver af dem til eller fra i Indstillinger ved siden af *Lås naturligt op*. Det første tjek læser én butiksside hvert 2. sekund og huskes derefter (`profile_features_cache.json`). Spil, der ikke længere har en butiksside, kan ikke tjekkes og tælles med. Siden 1.1.3 viser indstillingerne, hvor langt dette tjek er (*x af y spil tjekket*), og *Start kontrol forfra …* sletter cachen helt og tjekker hvert spil igen. Siden 1.1.3 læses hvert spils butiksside; »mere end 100 præstationer« eller byttekort beviser ikke, at et spil tæller.

**Hele Steam-kataloget** (1.1.9): Når *Gem hele Steam-kataloget i cachen* er slået til, tjekker appen ikke kun dit bibliotek, men hver app på Steam – dine egne spil først, så resten. Nye spil er dermed allerede kendt, når de kommer. *Opdater katalog* spørger kun om nye og ændrede apps (også én gang om dagen af sig selv), *Genopbyg katalog …* sletter `steam_catalog.json` og `profile_features_cache.json` og begynder fra nul. Den første fulde kørsel tager cirka to dage i baggrunden. Kræver din Web API-nøgle og dit SteamID64.

**Alt i kataloget** (1.2.0): Kataloget gemmer også butiksdata for hver app – type (spil, demo, DLC, mod, software, soundtrack …), pris, rabat, og om den har præstationer eller byttekort. Præstationstal og kontrollen af Steam-profilen hentes kun for apps med præstationer. *Katalogstatistik …* viser de samlede tal.

**Kontrollen af Steam-profilen dækker hele kataloget igen (tallene først, 429 sænker tempoet)** (1.2.8): Spil, som butikken mærker med *Steam-præstationer*, tjekkes, også mens deres præcise antal stadig er ukendt, og kontrollen tager hele kataloget med, så snart tallene er på plads, i stedet for at vente på butiksdataene.

**Præstationspotentiale** (1.2.0): Fanen Præstationer viser nu også, hvor mange præstationer du kunne have med hver gratispakke indløst og hver præstation i den låst op (*Potentiale …*: dine præstationer, de gratispakker, du endnu ikke ejer, deres præstationer, det samlede antal, hvad der stadig er åbent, og gratispakkerne med flest præstationer). Apps, du allerede ejer, tælles én gang.

**Tabel: hvad der er muligt på hele Steam** (2.2.1): **Alt på ét blik:** En lille tabel på fanen Præstationer har tre rækker: *Bibliotek*, *Med alle gratispakker* og *Alle spil på Steam*. Hver viser spillene, deres præstationer, hvad du allerede har, og under *Tæller for Steam* den del, der ses på din profil. Hver række indeholder den over sig. **Ingen opdigtede tal:** Den sidste række kræver Steam-kataloget i cachen; indtil da siger den det i stedet for at vise et nul. Så længe der er spil, der ikke er tjekket, betyder *≥* »mindst«. Spil, der ikke længere sælges, udelades, og en note siger, hvor mange præstationer det er. **Kan indstilles:** Knappen *Tabel* folder den væk, og kolonner, spil, der ikke længere sælges, og demoer kan skiftes i indstillingerne. I et lavt vindue kommer listen først, et klik på knappen viser tabellen alligevel.

## Statistik- og præstationseditor (1.3.7)

Højreklik på et spil → *Rediger statistik (ændre værdier) …* åbner hver statistik i spillet: navn, aktuel værdi, standard og de grænser, spillet sætter. Tryk på en række, skriv en ny værdi (`1 000`, `1,5` og `1.5` virker alle), og tryk på *Gem*. Før noget går til Steam, kontrollerer programmet spillets regler: Under minimum, over maksimum eller lavere end før ved en statistik, der kun må stige, bliver spærret; et større spring, end spillet tillader pr. lagring, eller en meget stor ændring viser en advarsel. 🔒 mærker beskyttede statistikker (kun spillets server må ændre dem), ⌀ gennemsnit (kun læsning).

Før hver lagring går de gamle værdier i `stats_backups/<AppID>/` i datamappen; *Sikkerhedskopi …* lægger dem tilbage. *Nulstil alt …* (slå det først til i indstillingerne) nulstiller hver statistik, og valgfrit også hver præstation – det kan Steam ikke fortryde. Alle valgmuligheder er i *Indstillinger → Statistik- og præstationseditor*; se [indstillingsoversigten](da-Settings-Reference).

## Præstationssæt med mål (2.5.9)

- **Fanen »Sæt«:** højreklik på et spil → præstationer → »Sæt«. Hver opdatering, DLC eller klasse, som Steam fører som et sæt, får sin egen række med en bjælke, hvad der stadig mangler, og hvad der er uden for rækkevidde.
- **Et mål pr. sæt:** 50 %, et almindeligt tal eller 0 for at lade et sæt være. »Lås op til målet« låser nøjagtig så meget op, som standard de mest almindelige først.
- **Kørslen holder sig til det:** Når hvert sæt er ved sit mål, hakkes spillet af, og dets plads går til det næste. Et nyt mål åbner det igen.
- **Også manuelt:** Præstationer fra en manglende DLC og arkiverede er mærket 🧩 og udelades, når du selv låser dem op, som kørslen allerede gjorde.
- **Et ærligt resultat:** Programmet kigger igen efter at have gemt og siger, hvor mange Steam udelod, afviste eller tog tilbage.
