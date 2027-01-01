# Gratispakker 🎁

Steam forærer jævnligt spil, DLC'er og værktøjer væk (»gratis licenser«). Programmet finder dem og tilføjer dem til din konto – som en samler, der går gennem butikken og tager hver eneste gratis smagsprøve med.

## Login

Hentning kræver et login til Steam-butikken (cookies `sessionid` + `steamLoginSecure`).

1. Fanen 🎁 → **🌐 Steam-login**. Et lille browservindue (Edge/Chrome/Brave) åbner.
2. Log på som normalt (inklusive Steam Guard). Vinduet lukker af sig selv.
3. Cookies gemmes i `config.json`, krypteret med AES-256-GCM på alle systemer (siden 1.3.6; før gemte Windows dem i Legitimationsadministration), aldrig i klartekst. *Husk mig* fornyer dem hver 24. time i baggrunden.
4. **Siden 1.2.7** overlever loginet også opdateringer og genstarter: Når programmet starter uden cookies, læser det dem fra minibrowseren i baggrunden (den beholder sit eget Steam-login). At lukke loginvinduet regnes som *annulleret*.
5. **Fornyet i tide:** Op til tre timer før Steam-login udløber, henter programmet et frisk i baggrunden, uden at afbryde Gratispakker. Sæt til det én gang hak ved *Husk mig*, når du logger på. Det lille browservindue lukkes nu ordentligt, så login virkelig gemmes. **Kun Gratispakker venter:** Hvis du alligevel skal logge på igen, kører spilletid og præstationer videre. Efter login fortsætter Gratispakker med den samme pakke. Ingen besked holder længere hele programmet op. (2.0.0)

## Søgning og filtre

- Typer: spil, demoer (slået fra som standard), DLC, software, soundtracks, mods.
- Kun med præstationer (slået til), kun med byttekort, søgeord.
- **Kun gaver** (`free_only_promos`): kun tidsbegrænsede tilbud med -100 %, intet free-to-play.
- **Kun ønskeliste**, spring ignorerede apps over, spring det over, du ejer.
- Indsæt en liste med SubID'er fra **SteamDB**.

### Finfilter til Gratispakker (1.5.1)

- **Filtrér efter bedømmelse, tags og sprog:** Gratispakker kan indsnævres efter mindste bedømmelse (andel af positive anmeldelser, mindste antal anmeldelser), ønskede og uønskede tags og sprog, hvis du vil kun med fuld tale. For DLC'er og demoer uden egne anmeldelser tæller basisspillets bedømmelse. Intet smides væk: Løsn filteret, og titlerne er straks tilbage.
- **Playtests er en type for sig:** slået fra som standard. Åbne playtests tilmeldes direkte, lukkede anmodes der kun om, hvis du tillader det. De tæller ikke med i Steams aktiveringsgrænse.
- **Hentningen holder pause, mens du spiller:** Når et spil kører, som programmet ikke har startet, venter hentningen og fortsætter, når du lukker det, hvis du vil først efter nogle ekstra minutter. Slået til som standard.
- **Efter opdateringen:** Kataloget spørger Steam én gang om sprogene for alle titler (cirka 25 minutter i baggrunden). Alle valgmuligheder er i `config.json` (`free_*`).

### Nye gratispakker live fra Steam (1.8.4)

- **Minutter i stedet for næste søgning:** Steam fører en offentlig liste over alt, der ændrer sig i butikken. Programmet læser den nu hvert femte minut, og en ny gratispakke kommer forrest i køen i Gratispakker, før de tusinder, der allerede venter. Hidtil dukkede den først op, når hele listen blev gennemsøgt igen.
- **Intet login:** Listen læses anonymt, uden din konto, dit navn eller din adgangskode. Kun hentning kræver dit Steam-login, som før.
- **Gratis, men ikke udkommet endnu:** Sådanne pakker huskes og tilføjes, når de er udkommet. Det, der blev misset, mens programmet var lukket, indhentes ved næste start.
- **Steam-kataloget holder sig også frisk:** Den samme liste nævner hvert spil, DLC og hver demo, der lige er ændret. Når Steam-kataloget er slået til, slår programmet dem op i butikken og skriver svarene direkte i cachen: pris, rabat, udgivelsesdato, anmeldelser, nye titler. Den regelmæssige katalogopdatering fortsætter for det, Steams liste ikke længere dækker.
- **Du bestemmer:** ni valgmuligheder i den nye boks *Live fra Steam* i Gratispakker: hvor ofte, hvad der kommer forrest, hvad der meldes, om fund hentes med det samme, selv når Gratispakker ikke kører (slået fra som standard), og hvor længe alt huskes.

### Hvert spil tager sine gratis DLC'er med (2.4.6)

- **Spillet først, DLC'er lige bagefter:** Hver gang et spil tilføjes, spørger programmet Steam, hvilke af dets DLC'er der er gratis, og sætter dem som de næste i køen. Så er basisspillet der allerede, og »kræver basisspillet« sker ikke længere for dem.
- **Spil, du allerede har:** De gennemgås i baggrunden og igen efter 14 dage. Det, der findes, står på listen med sit antal præstationer. Alt, der koster penge, droppes.
- **Gratis, men kun via Steam:** Nogle gratis DLC'er har ingen pakke på nettet, så kun Steam selv kan tilføje dem. Listen har dem under *Sprunget over*, et højreklik åbner dem i Steam, og efter ønske gør programmet det selv.
- **Dit valg:** ni valgmuligheder i den nye boks *Gratis DLC'er til dine spil*: hvilke spil, hvad der kommer forrest, hvad der tilføjes uden *Start*, beskeder, og hvor ofte der kigges igen.

### »19 ikke indlæst endnu«, selvom alt var der (2.4.7)

- **Talt rigtigt:** Pakker fra livestrømmen og gratis DLC'er var på listen, men ikke i tallet *Hentet*. Så siden bad om pakker, som intet klik kunne hente. Nu tæller alt på listen, og noget mangler kun, mens søgningen virkelig ikke er færdig.
- ***Indlæs ALLE* svarer:** Mens pakker blev tilføjet, eller programmet ventede på Steam, viste et klik på den slet intet. Nu fortæller en kort besked resultatet.

### Vinduet stod stille, selvom kun baggrunden havde travlt (2.5.3)

- **Gratispakker:** Siden læste Steams lange pakkeliste igen og igen i selve vinduet. Nu sker det i baggrunden og kun, når Steam har ændret listen.
- **Lager og statistik:** Priser efter gebyrer beregnes én gang pr. pris i stedet for én gang pr. linje. Statistikken tælles ved siden af vinduet.
- **Intet spil tabt under en opdatering:** Hvis Windows eller et oprydningsværktøj havde tømt den midlertidige mappe, kunne enkelte spil ikke overdrages til den nye version. Mappen oprettes nu blot igen.
- **Loggen nævner synderen:** Hvis vinduet ikke svarer i mere end 1,5 sekunder, noterer loggen også, hvilken anden del af programmet der havde travlt.

## Kontrol før hentning (0.6.2)

Programmet spørger Steam, hvad du allerede ejer, og hvad der er på din ønskeliste og ignoreringsliste, og springer pakker over, som Steam alligevel ville afvise (DLC uden basisspil, ingen butiksside). Det sparer tid og aktiveringer.

**DLC, soundtracks og mods (0.9.2):** Basisspillet kommer fra Steams butiksdata eller, ved mods fra fællesskabet, fra butikssiden. Steam afviser sådan en pakke uden dens basisspil med et tomt HTTP 500; programmet slår så op i butikken, springer pakken over for altid (*kræver basisspillet …*) og tæller det ikke som tegn på ventetid.

**Fra kataloget** (1.2.0): Når *Gem hele Steam-kataloget i cachen* er slået til, kommer basisspillet og kontrollen af betalt/gratis først fra kataloget, og gratis apps fra kataloget, som du ikke ejer endnu (0 € med en pakke, free to play), føjes til listen.

**Gratispakker: gratis basisspil, betalte spil, knap til nyt forsøg (0.9.3):**

- **Gratis basisspil først:** Når en DLC kræver et basisspil, der selv er gratis (free-to-play eller foræret væk med -100 %), tilføjer programmet først basisspillet og derefter DLC'en i stedet for at springe DLC'en over for altid. Nogle free-to-play-spil (f.eks. *Simutrans*) kan kun tilføjes i Steam-klienten – så siger DLC'en det, og højreklik › *Tilføj basisspillet i Steam (klient)* åbner Steams installationsvindue (bare luk det, spillet bliver i dit bibliotek).
- **Spring kommer tilbage af sig selv:** DLC'er, der venter på et basisspil, går tilbage til *Åbne*, så snart du ejer basisspillet.
- **Betalte spil forsøges ikke længere:** Steams »gratis«-søgning viser også spil i en gratis weekend eller prøveperiode (f.eks. *Battlefield 6* til 17,49 €). De springes nu over som *Koster penge*, før programmet overhovedet leder efter en licens.
- **Knappen til at prøve igen er rettet:** *Prøv oversprungne igen ▾* åbner en menu: alle oversprungne pakker (undtagen dem, du allerede ejer, og dem, du selv har sprunget over) eller én slags spring, hver med sit antal. Før tog den kun »afviste« pakker tilbage, så den så ikke ud til at gøre noget. Spring med »koster penge« tjekkes igen efter en uge.

**Prøv beskyttede præstationer igen, en rigtig genindlæsning af Gratispakker, fremhævede rækker (0.9.4):**

- **🔄 Genindlæs starter virkelig fra nul:** En kort dialog spørger, hvad der skal slettes: søgecachen (liste, samlet tal, præstationstal), App-detaljer-cachen (priser, basisspil), automatiske spring (koster penge, basisspil mangler, ingen gratispakke …) og, hvis du vil, dine egne manuelle spring. Valget huskes. Titler, der allerede er tilføjet, bliver altid. Tællerne begynder ved 0 og vokser igen, mens hele butikken gennemsøges. *⚡ Indlæs ALLE* beholder derimod alt og fortsætter kun, hvor den seneste søgning stoppede.
- **Rækkemarkeringen forsvinder:** Et klik et vilkårligt sted uden for en liste (over den, på en knap, i en anden liste) eller på en tom del af listen fjerner nu den markerede række. Når du vælger et punkt i en højrekliksmenu, bliver den.

**Tællere under søgningen, vinduer på den rigtige skærm (0.9.7):**

- **Tællere, mens søgningen kører:** *Indlæst / i alt* viser Steams samlede tal med et *~*, til hver side er indlæst (Steam anslår det kun), og *åbne* tæller kun titler, der allerede er indlæst – det samme tal som fanen *Åbne*, f.eks. *10.530 åbne · ~13.104 ikke indlæst endnu*. Før talte titler, der endnu ikke var indlæst, som åbne (23.634 i stedet for 10.530). Fremskridtslinjen lyder *Indlæst: 11.600 / ~24.704*.
- **Vinduer åbner på den rigtige skærm:** Ekstra vinduer (genindlæsningsdialog, historik, licensoprydning …) og meddelelsesbokse åbner centreret over programvinduet, på samme skærm. Før satte Windows dem øverst til venstre på hovedskærmen – med programmet i fuld skærm på en anden skærm lignede det et nedbrud.

**En klar grund i stedet for »no free SubID« (0.9.8):**

- **Klare grunde i stedet for »no free SubID«:** Når en butiksside intet har at tilføje, siger listen nu hvorfor: *koster penge (17,49€, -75%)* ved spil, der kun er på tilbud eller i en gratis weekend, *Early Access uden købsmulighed – sælges ikke længere til nye spillere*, *taget ud af salg*, *ikke udgivet endnu (kommer snart)*, *kun free to play gennem Steam-klienten* eller *ingen købsmulighed på butikssiden – afnoteret eller ikke solgt i din region*. Betalte titler havner i gruppen *koster penge* og tjekkes igen efter en uge.
- Poster, der er sprunget over tidligere, beholder deres gamle tekst, indtil du bruger *Prøv oversprungne igen*.

**Early Access, lukkede playtests, Steam afgør grænsen (1.0.0):**

- **Early Access genkendes nu:** 0.9.8 skrev stadig »intet gratis SubID« for Idle Medieval Tavern. Årsagen: Hver Steam-butiksside har en stilregel, der nævner købsboksen, selv når siden slet ikke har nogen købsboks, og tjekket tog den for en. Kun en rigtig købsboks tæller nu, så listen siger *Early Access uden købsmulighed – sælges ikke længere til nye spillere*. Når `/api/appdetails` intet ved om en app (afnoterede spil), læses selve butikssiden også i stedet for »ingen butiksside for din konto«.
- **Lukkede playtests:** Gridiron, NightSpawn og lignende sider tilbyder kun *Anmod om adgang* – listen siger nu *lukket playtest – kun via »Anmod om adgang« på butikssiden*.
- **Steam bestemmer over grænsen, ikke vores tæller:** Den egen tæller (cirka 30 pr. 90 minutter) gætter kun på Steams grænse; manuelle tilføjelser og den anden app kan få den til at løbe i forvejen (den viste 32/30, mens det stadig virkede at tilføje manuelt). Når den siger »fuldt«, prøves den næste pakke alligevel: Hvis Steam accepterer den, bestemmer Steam fra da af, til det selv melder grænsen; først da starter ventetiden.

**Hentningens rækkefølge = listens rækkefølge (1.0.3):**

- **Den synlige top tages først:** Med *Butiksscanning: nyeste* og listen sorteret efter præstationer tog programmet de nyeste titler (ofte uden et kendt antal præstationer, altså langt nede på listen), mens toppen af listen aldrig rykkede sig. Det tager nu pakkerne præcis i den rækkefølge, listen viser: Titlen øverst tjekkes, tilføjes og forlader listen *Åbne*, så rykker den næste op.

**Loginside, mens du er logget på = aktiveringsgrænse (1.0.5):**

- **Ingen falsk »session udløbet« mere:** Efter cirka 30 hentninger på få minutter besvarede Steam de næste ved at sende dem til sin loginside – mens selve login var i orden (tjekket sagde *logget på* hver gang). Appen tog det for en udløbet session, fornyede den igen og igen og bad til sidst om nye cookies. Nu kontrollerer den login: logget på, men alligevel sendt til loginsiden = Steams aktiveringsgrænse, så den normale ventetid starter, og sessionen lades i fred.

## Steams grænse

Steam tillader cirka **30 aktiveringer pr. 90 minutter** (rullende vindue). Programmet tæller dem selv (`free_window_limit` / `free_window_minutes`, kan indstilles) og venter i ventetiden (standard 91 minutter) i stedet for at hamre løs på Steam.

## Fejl forklaret

Hvert svar fra Steam (alle 84 resultatkoder for køb) vises med almindelige ord, i grupper (grænse, ejes allerede, regionsspærring, …). **HTTP 403 med et gyldigt login** = denne pakke er spærret, den springes over. Hvis en pakke afvises, afgør tilfældige andre sagen (`free_random_checks`, 2 som standard): Hvis en går igennem, springes den afviste pakke over, ellers holder programmet pause. Højreklik › *Spring over* / *Prøv igen* i hånden.

**Intet internet (0.8.9):** Hvis Steam slet ikke kan nås, tæller det ikke som et afslag. Programmet viser *Intet internet*, venter, til forbindelsen er tilbage, og prøver så den samme pakke igen. Udfald udløser derfor aldrig en ventetid eller en automatisk overspringning.

## Kun hentning (siden 1.0.5)

*Start* henter kun pakker. Når den endeløse løkke (`pipeline_loop`) er slået til, hentes de næste pakker automatisk efter ventetiden. Præstationer og Spilletid startes hver for sig på deres egne faner; den tidligere automatiske kæde (genindlæs bibliotek → præstationer → spilletid) blev fjernet i 1.0.5.

## Vagt (0.6.9)

Tjekker hver N. time for nye gaver (`free_watch_hours`, 0 = fra) og henter dem (eller melder dem kun).

## Ryd op i gratis licenser (0.7.0)

Viser gratis licenser på din konto med type (spil, demo, DLC, software) og præstationer. Fjern dem, du ikke vil have (f.eks. alle demoer). **Spil med præstationer er beskyttet** som standard.

**Hvorfor viste Gratispakker pludselig ~29.000 poster i stedet for ~24.700?** Til og med 1.4.4 tilføjede kataloget over hele Steam cirka 4.600 annoncerede, men ikke udgivne (*Coming soon*) spil, som Steam kalder gratis. Der blev ikke tilføjet demoer. Siden 1.4.5 bliver de i cachen og dukker først op, når de er udgivet.

## Gratis spil i andre butikker (2.6.4)

Kigger efter, hvad Epic, GOG og Prime Gaming forærer væk, og fortæller dig det. Du behøver ikke logge på i disse butikker, og intet hentes for dig: Knappen åbner butikssiden, resten er op til dig. Prime kræver et betalt Amazon Prime-medlemskab, og Amazon oplyser ingen slutdato.

- **Én liste til tre butikker:** *Gratispakker → Epic, GOG, Prime* viser, hvad Epic, GOG og Prime Gaming forærer væk lige nu, indtil hvornår, og hvad der er annonceret. Ét klik åbner butikssiden.
- **Siger til i tide:** Nye gratis spil meldes på pc'en, på telefonen og, hvis du vil, på Discord og lignende. Under »Avanceret« kan du tilføje en påmindelse før slutningen og annoncerede spil. Det, du kvitterer for, nævnes aldrig igen.
- **Intet login, ingen hentning:** Appen læser kun butikkernes offentlige sider. At hente spillet er stadig dit job; tænk på den som vennen, der råber »gratis pizza«, men ikke bærer den hjem til dig.
- **Ærlig om Prime:** Amazon nævner kun den dag, et spil begynder, aldrig slutningen, så listen siger »slutdato ikke oplyst«. Prime-spil kræver et betalt Amazon Prime-medlemskab.
