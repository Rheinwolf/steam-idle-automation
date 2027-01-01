# Gratispakker 🎁

Steam gir jevnlig bort spill, DLC-er og verktøy gratis («gratis lisenser»). Programmet finner dem og legger dem til på kontoen din – som en samler som går gjennom butikken og tar med seg hver gratisprøve.

## Innlogging

Innløsning krever en innlogging i Steam-butikken (informasjonskapslene `sessionid` + `steamLoginSecure`).

1. Fanen 🎁 → **🌐 Steam-innlogging**. Et lite nettleservindu (Edge/Chrome/Brave) åpnes.
2. Logg inn som vanlig (med Steam Guard). Vinduet lukkes av seg selv.
3. Informasjonskapslene lagres i `config.json`, kryptert med AES-256-GCM på hvert system (siden 1.3.6; før lå de i Windows' legitimasjonsbehandling), aldri i klartekst. *Husk meg* fornyer dem hver 24. time i bakgrunnen.
4. **Siden 1.2.7** overlever innloggingen også oppdateringer og omstarter: når programmet starter uten informasjonskapsler, leser det dem fra mininettleseren i bakgrunnen (den har sin egen Steam-innlogging). Å lukke innloggingsvinduet teller som *avbrutt*.
5. **Fornyet i tide:** opptil tre timer før Steam-innloggingen går ut, henter programmet en fersk i bakgrunnen, uten å avbryte Gratispakker. Kryss av for *Husk meg* én gang når du logger inn. Det lille nettleservinduet lukkes nå ordentlig, så innloggingen virkelig beholdes. **Bare Gratispakker venter:** må du likevel logge inn igjen, kjører spilletid og prestasjoner videre. Etter innloggingen fortsetter Gratispakker med den samme pakken. Ingen melding holder hele programmet opp lenger. (2.0.0)

## Søk og filtre

- Typer: spill, demoer (av som standard), DLC, programvare, lydspor, modder.
- Bare med prestasjoner (på), bare med samlekort, søkeord.
- **Bare gaver** (`free_only_promos`): bare tidsbegrensede tilbud på -100 %, ingen gratisspill.
- **Bare ønskelisten**, hopp over ignorerte apper, hopp over det du eier.
- Lim inn en liste med SubID-er fra **SteamDB**.

### Finfilter for Gratispakker (1.5.1)

- **Filtrer etter vurdering, merkelapper og språk:** Gratispakker kan snevres inn med minste vurdering (andel positive anmeldelser, minste antall anmeldelser), ønskede og uønskede merkelapper, og språk, hvis du vil bare med full tale. For DLC-er og demoer uten egne anmeldelser teller vurderingen til hovedspillet. Ingenting kastes: løsne på filteret, så er titlene tilbake med en gang.
- **Spilltester er en egen type:** slått av som standard. Åpne spilltester blir du med i direkte, lukkede søkes det bare om hvis du tillater det. De teller ikke mot Steams aktiveringsgrense.
- **Innløsningen tar pause mens du spiller:** når et spill kjører som programmet ikke har startet, venter innløsningen og fortsetter når du lukker det, hvis du vil først etter noen ekstra minutter. På som standard.
- **Etter oppdateringen:** katalogen spør Steam én gang om språkene til alle titler (omtrent 25 minutter i bakgrunnen). Alle valg står i `config.json` (`free_*`).

### Nye gratispakker direkte fra Steam (1.8.4)

- **Minutter i stedet for neste søk:** Steam har en offentlig liste over alt som endres i butikken. Programmet leser den nå hvert femte minutt, og en ny gratispakke går foran i køen i Gratispakker, foran de tusenvis som allerede venter. Til nå dukket den først opp når hele listen ble gjennomsøkt på nytt.
- **Ingen innlogging:** listen leses anonymt, uten kontoen, navnet eller passordet ditt. Bare innløsningen krever Steam-innloggingen din, som før.
- **Gratis, men ikke ute ennå:** slike pakker huskes og legges til når de er gitt ut. Det som ble gått glipp av mens programmet var lukket, tas igjen ved neste start.
- **Steam-katalogen holder seg også fersk:** den samme listen navngir hvert spill, hver DLC og hver demo som nettopp er endret. Er Steam-katalogen slått på, slår programmet dem opp i butikken og skriver svarene rett i hurtigbufferen: pris, rabatt, utgivelsesdato, anmeldelser, nye titler. Den vanlige oppdateringen av katalogen er fortsatt på for det Steams liste ikke lenger dekker.
- **Du bestemmer:** ni valg i den nye boksen *Direkte fra Steam* i Gratispakker: hvor ofte, hva som går foran, hva som meldes, om funn løses inn med en gang også mens Gratispakker ikke kjører (av som standard), og hvor lenge alt huskes.

### Hvert spill tar med seg sine gratis DLC-er (2.4.6)

- **Spillet først, DLC-ene rett bak:** hver gang et spill legges til, spør programmet Steam hvilke av DLC-ene som er gratis, og setter dem neste i køen. Da er hovedspillet allerede der, og «krever hovedspillet» skjer ikke lenger med dem.
- **Spill du allerede har:** de gjennomgås i bakgrunnen, og på nytt etter 14 dager. Det som finnes, står i listen med antall prestasjoner. Alt som koster penger, lukes ut.
- **Gratis, men bare gjennom Steam:** noen gratis DLC-er har ingen pakke på nettet, så bare selve Steam kan legge dem til. Listen beholder dem under *Hoppet over*, et høyreklikk åpner dem i Steam, og hvis du ber om det, gjør programmet det av seg selv.
- **Ditt valg:** ni valg i den nye boksen *Gratis DLC-er til spillene dine*: hvilke spill, hva som kommer først, hva som legges til uten *Start*, meldinger og hvor ofte det skal ses etter på nytt.

### «19 ikke lastet inn ennå», selv om alt var der (2.4.7)

- **Telt riktig:** pakker fra sanntidsstrømmen og gratis DLC-er var i listen, men ikke i tallet *lastet inn*. Derfor ba siden om pakker ingen klikk kunne laste inn. Nå teller alt i listen, og noe mangler bare mens søket virkelig er uferdig.
- ***Last inn ALT* svarer:** mens pakker ble lagt til eller programmet ventet på Steam, viste et klikk på den ingenting i det hele tatt. Nå forteller en kort melding resultatet.

### Vinduet sto stille selv om bare bakgrunnen var opptatt (2.5.3)

- **Gratispakker:** siden leste Steams lange liste over pakker om og om igjen i selve vinduet. Nå skjer dette i bakgrunnen, og bare når Steam har endret listen.
- **Lager og statistikk:** priser etter gebyrer regnes ut én gang per pris i stedet for én gang per linje. Statistikken telles ved siden av vinduet.
- **Ingen spill går tapt under en oppdatering:** hadde Windows eller et ryddeverktøy tømt den midlertidige mappen, kunne enkelte spill ikke overleveres til den nye versjonen. Mappen opprettes nå ganske enkelt igjen.
- **Loggen navngir synderen:** svarer ikke vinduet på mer enn 1,5 sekunder, noterer loggen også hvilken annen del av programmet som var opptatt.

## Kontroller før innløsning (0.6.2)

Programmet spør Steam hva du allerede eier, hva som står på ønskelisten og ignoreringslisten din, og hopper over pakker Steam ville avslått uansett (DLC uten hovedspill, ingen butikkside). Det sparer tid og aktiveringer.

**DLC, lydspor og modder (0.9.2):** hovedspillet kommer fra Steams butikkdata eller, for modder fra fellesskapet, fra butikksiden. Steam avslår en slik pakke uten hovedspillet med en tom HTTP 500; programmet kontrollerer da butikken, hopper over pakken for godt (*krever hovedspillet …*) og regner det ikke som et tegn på ventetid.

**Fra katalogen** (1.2.0): med *Hurtigbufre hele Steam-katalogen* på kommer hovedspillet og kontrollen av betalt/gratis først fra katalogen, og gratis apper fra katalogen som du ikke eier ennå (0 € med en pakke, gratis å spille), legges til i listen.

**Gratispakker: gratis hovedspill, betalte spill, knapp for nytt forsøk (0.9.3):**

- **Gratis hovedspill først:** når en DLC krever et hovedspill som selv er gratis (free to play eller en gave med -100 %), legger programmet til hovedspillet først og så DLC-en, i stedet for å hoppe over DLC-en for godt. Noen free-to-play-spill (f.eks. *Simutrans*) kan bare legges til i Steam-klienten – da sier DLC-en det, og høyreklikk › *Legg til hovedspillet i Steam (klienten)* åpner Steams installasjonsvindu (bare lukk det, spillet blir i biblioteket ditt).
- **Hopp kommer tilbake av seg selv:** DLC-er som venter på et hovedspill, går tilbake til *Åpne* så snart du eier hovedspillet.
- **Betalte spill prøves ikke lenger:** Steams «gratis»-søk fører også opp spill med gratishelg eller prøveperiode (f.eks. *Battlefield 6* til 17,49 €). De hoppes nå over som *Koster penger* før programmet i det hele tatt ser etter en lisens.
- **Knappen for nytt forsøk er rettet:** *Prøv dem igjen ▾* åpner en meny: alle pakker som er hoppet over (bortsett fra dem du allerede eier, og dem du har hoppet over for hånd), eller én type hopp, hver med antallet sitt. Før tok den bare tilbake «avslåtte» pakker, så den så ut til å ikke gjøre noe. Hopp med «Koster penger» kontrolleres igjen etter en uke.

**Prøv beskyttede prestasjoner igjen, en ordentlig ny innlasting av Gratispakker, radmerking (0.9.4):**

- **🔄 Last inn på nytt begynner virkelig fra null:** en kort dialog spør hva som skal tømmes: søkebufferen (liste, totaltall, prestasjonstall), hurtigbufferen for appdetaljer (priser, hovedspill), automatiske hopp (koster penger, hovedspill mangler, ingen gratispakke …) og, hvis du vil, dine egne manuelle hopp. Valget huskes. Titler som allerede er lagt til, blir alltid. Tellerne begynner på 0 og vokser igjen mens hele butikken gjennomsøkes. *⚡ Last inn ALT* beholder derimot alt og fortsetter bare der det forrige søket stoppet.
- **Radmerkingen forsvinner:** et klikk hvor som helst utenfor en liste (over den, på en knapp, i en annen liste) eller på en tom del av listen fjerner nå den merkede raden. Å velge noe fra en høyreklikkmeny beholder den.

**Tellere under søket, vinduer på rett skjerm (0.9.7):**

- **Tellere mens søket kjører:** *Lastet inn / I alt* viser Steams totaltall med en *~* til hver side er lastet inn (Steam anslår det bare), og *åpne* teller bare titler som allerede er lastet inn – det samme tallet som fanen *Åpne*, f.eks. *10 530 åpne · ~13 104 ikke lastet inn ennå*. Før telte titler som ikke var lastet inn ennå, som åpne (23 634 i stedet for 10 530). Fremdriftslinjen lyder *Lastet inn: 11 600 / ~24 704*.
- **Vinduer åpnes på riktig skjerm:** ekstra vinduer (dialogen for ny innlasting, historikk, opprydding i lisenser …) og meldingsbokser åpnes midt over programvinduet, på samme skjerm. Før plasserte Windows dem øverst til venstre på hovedskjermen – med programmet i fullskjerm på en annen skjerm så det ut som et krasj.

**En tydelig årsak i stedet for «ingen gratis SubID» (0.9.8):**

- **Tydelige årsaker i stedet for «ingen gratis SubID»:** har en butikkside ingenting å legge til, sier listen nå hvorfor: *koster penger (17,49€, -75%)* for spill som bare er på rabatt eller har gratishelg, *tidlig tilgang uten kjøpsmulighet – selges ikke lenger til nye spillere*, *fjernet fra salg*, *ikke utgitt ennå (kommer snart)*, *gratis å spille bare gjennom Steam-klienten* eller *ingen kjøpsmulighet på butikksiden – tatt ned eller ikke til salgs i regionen din*. Betalte titler havner i gruppen *koster penger* og kontrolleres igjen etter en uke.
- Oppføringer som ble hoppet over før, beholder den gamle teksten til du bruker *Prøv dem igjen*.

**Tidlig tilgang, lukkede spilltester, Steam avgjør grensen (1.0.0):**

- **Tidlig tilgang gjenkjennes nå:** 0.9.8 skrev fortsatt «ingen gratis SubID» for Idle Medieval Tavern. Årsaken: hver butikkside på Steam har en stilregel som nevner kjøpsboksen, også når siden slett ikke har noen kjøpsboks, og kontrollen tok den for en. Bare en ekte kjøpsboks teller nå, så listen sier *Tidlig tilgang uten kjøpsmulighet – selges ikke lenger til nye spillere*. Når `/api/appdetails` ikke vet noe om en app (spill tatt ut av salg), leses også selve butikksiden i stedet for «ingen butikkside for kontoen din».
- **Lukkede spilltester:** Gridiron, NightSpawn og lignende sider tilbyr bare *Be om tilgang* – listen sier nå *lukket spilltest – bare gjennom «Be om tilgang» på butikksiden*.
- **Steam bestemmer grensen, ikke telleren vår:** den egne telleren (omtrent 30 per 90 minutter) gjetter bare på Steams grense; å legge til for hånd og den andre appen kan få den til å løpe foran (den viste 32/30 mens det fortsatt gikk an å legge til for hånd). Når den sier «full», prøves den neste pakken likevel: godtar Steam den, er det Steam som bestemmer fra da av, til det selv melder grensen; først da begynner ventetiden.

**Innløsningsrekkefølge = listerekkefølge (1.0.3):**

- **Den synlige toppen tas først:** med *Butikkskanning: nyeste* og listen sortert etter prestasjoner tok innløseren de nyeste titlene (ofte uten et kjent antall prestasjoner, altså langt nede i listen), mens toppen av listen aldri flyttet seg. Nå tar den pakker nøyaktig i den rekkefølgen listen viser: tittelen øverst kontrolleres, legges til og forlater listen *Åpne*, så rykker den neste opp.

**Innloggingsside mens du er logget inn = aktiveringsgrense (1.0.5):**

- **Ikke flere falske «økten er utløpt»:** etter omtrent 30 innløsninger på noen minutter svarte Steam på de neste ved å sende dem til innloggingssiden sin – mens selve innloggingen var i orden (kontrollen sa *logget inn* hver gang). Appen tok det for en utløpt økt, fornyet den om og om igjen og ba til slutt om nye informasjonskapsler. Nå kontrollerer den innloggingen: logget inn, men likevel sendt til innloggingssiden = Steams grense for aktiveringer, så den vanlige ventetiden begynner, og økten får være i fred.

## Steams grense

Steam tillater omtrent **30 aktiveringer per 90 minutter** (glidende vindu). Programmet teller dem selv (`free_window_limit` / `free_window_minutes`, kan stilles inn) og venter i ventetiden (standard 91 minutter) i stedet for å hamre løs på Steam.

## Feil forklart

Hvert svar fra Steam (alle 84 resultatkodene for kjøp) vises med vanlige ord, i grupper (grense, eies allerede, regionssperre, …). **HTTP 403 med gyldig innlogging** = denne pakken er sperret, den hoppes over. Hvis en pakke blir avslått, avgjør tilfeldige andre saken (`free_random_checks`, 2 som standard): Hvis en går gjennom, hoppes den avslåtte pakken over, ellers tar programmet pause. Høyreklikk › *Hopp over* / *Prøv igjen* for hånd.

**Ikke noe internett (0.8.9):** kan Steam ikke nås i det hele tatt, regnes det ikke som et avslag. Programmet viser *ikke noe internett*, venter til forbindelsen er tilbake, og prøver så den samme pakken igjen. Brudd utløser derfor aldri ventetid eller et automatisk hopp.

## Bare innløsning (siden 1.0.5)

*Start* løser bare inn pakker. Med den endeløse løkken (`pipeline_loop`) på hentes de neste pakkene automatisk etter ventetiden. Prestasjoner og Spilletid startes hver for seg på sine egne faner; den tidligere automatiske kjeden (last inn biblioteket på nytt → prestasjoner → spilletid) ble fjernet i 1.0.5.

## Vakt (0.6.9)

Ser hver N. time etter nye gaver (`free_watch_hours`, 0 = av) og løser dem inn (eller bare melder dem).

## Rydd i gratislisenser (0.7.0)

Lister opp gratis lisenser på kontoen din med type (spill, demo, DLC, programvare) og prestasjoner. Fjern dem du ikke vil ha (f.eks. alle demoer). **Spill med prestasjoner er beskyttet** som standard.

**Hvorfor viste Gratispakker plutselig ~29 000 oppføringer i stedet for ~24 700?** Opptil 1.4.4 la hele Steam-katalogen til omtrent 4600 annonserte, men ikke utgitte spill (*Kommer snart*) som Steam kaller gratis. Ingen demoer ble lagt til. Siden 1.4.5 blir de i hurtigbufferen og dukker først opp når de er utgitt.

## Gratisspill i andre butikker (2.6.4)

Ser på hva Epic, GOG og Prime Gaming gir bort, og sier fra til deg. Du trenger ikke logge inn i disse butikkene, og ingenting løses inn for deg: knappen åpner butikksiden, resten er opp til deg. Prime krever et betalt Amazon Prime-medlemskap, og Amazon oppgir ingen sluttdato.

- **Én liste for tre butikker:** *Gratispakker → Epic, GOG, Prime* viser hva Epic, GOG og Prime Gaming gir bort akkurat nå, til når, og hva som er kunngjort. Ett klikk åpner butikksiden.
- **Sier fra i tide:** nye gratisspill meldes på PC-en, på telefonen og, hvis du vil, på Discord og lignende. Under «Avansert» kan du legge til en påminnelse før slutten og kunngjorte spill. Det du krysser av, nevnes aldri igjen.
- **Ingen innlogging, ingen innløsning:** appen leser bare butikkenes offentlige sider. Å hente spillet er fortsatt din jobb; tenk på den som vennen som roper «gratis pizza», men ikke bærer den hjem for deg.
- **Ærlig om Prime:** Amazon oppgir bare dagen et spill begynner, aldri slutten, så listen sier «slutten er ikke oppgitt». Prime-spill krever et betalt Amazon Prime-medlemskap.
