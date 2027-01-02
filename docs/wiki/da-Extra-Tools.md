# Ekstra værktøjer

Ud over at idle har programmet en lille værktøjskasse med. Det meste af den er i **⚙ Indstillinger** eller på fanen **🎁 Gratispakker**.

## 🃏 Byttekort (0.7.1)
Idler spil, der stadig har kort tilbage, og tjekker din emblemside hvert 20. minut (`cards_check_minutes`). 4 spil på én gang som standard (`cards_parallel`). Kræver login til Gratispakker.

1.6.1: **Farm kort i din rækkefølge:** syv rækkefølger (færrest drops, mindst spillet, tilfældigt …) og en valgfri opvarmning, der først kører mange spil side om side, indtil deres kort kan falde.

### Alle åbne byttekort i ét hug, med en besked, når et kort er kommet (3.0.4)

- **Det ene efter det andet:** Knappen »Byttekort« ved siden af spilletidslisten arbejder sig gennem alle spil, der stadig har kort. Spil under 3 timer varmer først op sammen, derefter kører hvert alene til sit sidste kort, lukkes, og det næste starter. Med flere spil på én gang giver Steam næsten ingen kort.
- **Du ser, når et kort er der:** Hvert spil viser, hvor mange kort der er tilbage, og cirka hvornår det næste kommer. En liste husker, hvad der er kommet, med navn og klokkeslæt, og din telefon får en besked: for hvert kort, for hvert færdigt spil, kun til sidst eller aldrig. Telefonappen har en side til det, som også starter og stopper det.
- **Spilletid og præstationer venter imens** og fortsætter så af sig selv, så de samler ingen timer i den tid. Hvis du ikke vil det, så slå »Sæt Spilletid og Præstationer på pause imens« fra; så kommer kortene langsommere.
- **Dine egne tal bliver:** Hvis du før har ændret antallet af spil eller opvarmningen, er »Mine egne tal« valgt. Alle andre får »I ét hug (anbefales)« i stedet for fire spil på én gang.

### Kortvagt (3.3.1)

- Et nyt spil har ofte byttekort med, og ingen henter dem, før nogen trykker på start. Kortvagten læser din emblemside med få timers mellemrum og starter selv hentningen. Den kræver web-login (sessionid og steamLoginSecure). Hvis du stopper den manuelt, får de spil lov at hvile, til der kommer flere kort.
- **Slået fra, til du vil have den:** Vælg, hvor ofte den kigger, om den samler ind eller kun siger til, om alle åbne kort tæller eller kun nye, hvor mange der skal vente, og om kørende spilletid kommer først.
- Kort kræver mere end to timers spilletid, og det gør en ende på retten til refundering. Med refunderingsbeskyttelsen slået til venter vagten; manuel start tager altid alle spil.
- **Også på Android og iPhone:** Byttekortsiden siger, hvornår pc'en sidst kiggede, hvornår den kigger igen, og hvorfor den venter. Alle indstillinger er der også.

## 🛒 Lager og marked (1.6.1)
- **Lager og marked** (ved siden af byttekortene): alle dine Steam-genstande med det billigste tilbud, hvad du får efter Steams gebyrer, deres værdi i ædelsten, og om salg eller ædelsten giver mest. Emblemer viser, hvilke kort der mangler, og hvad de koster. Dine egne annoncer sammenlignes med det billigste tilbud.
- **Manglende kort hos byttebotten:** Emblemlisten viser, hvilke manglende kort botten hos SteamCardExchange har på lager. Åbn et sæt, og hvert manglende kort viser sin beholdning og pris i kreditter. Det vises og linkes kun, appen sender aldrig et byttetilbud. Én forespørgsel dækker alle spil og gemmes i 6 timer. Den kører kun, når du beder om det, uden login eller kontodata. Filter, grænser og automatisk opslag kan indstilles (`market_trade_*`). (1.9.1)
- **Salg kun efter dit ja:** Det er slået fra, indtil du tillader det. Så ser du den nøjagtige liste med priser og bekræfter den, og Steam spørger en gang til i sin egen telefonapp. Ét eksemplar af hver genstand og alle foliekort bliver, dyre genstande udbydes kun én ad gangen, der er en daglig grænse, og et salg, hvis svar gik tabt, gentages aldrig.
- **Kan indstilles:** prisregel, laveste pris, pauser, grænser og mere (`market_*`, `cards_order`, `cards_warmup_*` i `config.json`). Afprøvet med eksempeldata, endnu ikke med et rigtigt salg på Steam.

### Mere til kort og marked (1.8.9)
- **Højeste købsordre:** Lageret viser, hvad nogen vil betale for en genstand lige nu. *Sælg til købsordrer …* sælger straks til den pris, men kun fra en andel af det billigste tilbud, som du angiver (standard 70 %).
- **Nye priser til dine egne annoncer:** Programmet beregner nye priser efter din prisregel og viser gammel og ny side om side. Kun det, du bekræfter, ændres. Du bestemmer, hvor langt en pris må falde, og fra hvilken alder og hvilken forskel den røres.
- **Boosterpakker:** En ny fane viser, til hvilke spil du kan lave pakker, hvor mange ædelsten de koster, og om det kan betale sig. Lav og åbn pakker direkte dér, efter en forhåndsvisning og dit ja. Fordi ingen af delene kan fortrydes, er begge slået fra, indtil du tillader dem.
- **Kun afprøvet med eksempeldata:** Intet af dette er endnu prøvet på en rigtig Steam-konto. Begynd med én billig genstand.
- **»Ikke logget på«, selvom du er det:** Steam udsteder et særskilt login til sine fællesskabssider. Programmet henter det nu selv gennem sit loginvindue; før sendte det butikkens login, som Steam afviser dér. Kortfarming og antallet af gratis udsalgsgenstande i begivenhedshjælperen havde den samme årsag. Hvis programmet endnu ikke har et gemt loginvindue, så log på én gang til.

### Lageret som en side for sig selv (1.9.3)
- **Alt i én liste:** Den nye side *Lager* i hovedvinduet viser alle dine Steam-lagre samlet: kort, baggrunde, humørikoner, boosterpakker og genstandene fra dine spil. Hver med sin værdi efter Steams gebyrer, som liste eller lagt sammen pr. spil, med filtre for spil, slags, tilstand og pris.
- **Ryd det hele ud:** *Sælg alt, der vises …* udbyder det, dit filter lader være tilbage. Før det ser du hver genstand, antallet af stykker, og hvad du får efter gebyrerne; uden dit ja sælges intet. Afhængigt af kontoen vil Steam derefter have hver annonce bekræftet i sin telefonapp. Programmet siger det til dig, men kan ikke gøre det for dig.
- **Favoritter er i sikkerhed:** *Beskyt / ophæv beskyttelse* hindrer, at en genstand sælges, laves til ædelsten eller åbnes. *Sælg aldrig genstande fra dette spil* udelader et helt spil. Genstande over en pris, du angiver (standard 2), udbydes kun én ad gangen.
- **Egne regler:** Laveste pris, eksemplarer, der bliver, slags, daglige grænser, pauser, kolonner og dobbeltklik indstilles direkte på siden. Markedsvinduet beholder sine egne, mere forsigtige regler. Listen kan gemmes som CSV-fil.
- **Kun afprøvet med eksempeldata:** Intet af dette er endnu prøvet på en rigtig Steam-konto. Begynd med én billig genstand.

### Hele markedets prishistorik (2.4.4)
- **»Prishistorik for hele markedet« (slået fra som standard):** Indlæser, hvad hver af cirka 460.000 genstande har kostet, siden den kom til: dine egne genstande først, langsomt og uden dit login. Det tager omkring seks til syv ugers køretid og cirka en halv gigabyte; programmet beregner begge dele, før det starter. Det fortsætter efter hver genstart, kan sættes på pause og venter, mens dit lager eller markedslisten indlæses. Omfang, rækkefølge, tidsrum, tempo og størrelse er valgmuligheder.
- **»Hvor ofte der opdateres«:** Dine egne genstande (dagligt) og hele markedet (hver 7. dag, før 30) har nu hver sit interval, fra dagligt til årligt eller kun manuelt. Før hele markedet indlæses hver dag, advarer programmet dig med tal: cirka 14 GB download om måneden.
- **Indlæst én gang, fortsat gratis:** Derefter tilføjer hver opdatering af markedslisten den nye pris. Markedsvisningen har en 30-dages kolonne, og et diagram åbner uden at spørge Steam igen.

### Byt overskydende byttekort med venner (2.6.5)
- **»Kortbytte« i lageret:** Appen sammenligner dine overskydende kort med dine venners offentlige lagre og viser bytter én mod én, altid samme spil og samme slags. Du kan tilføje andre personer med deres byttelink.
- **Den kigger kun:** Appen sender, accepterer eller bekræfter aldrig et tilbud. Den viser den nøjagtige liste og åbner Steams bytteside i din browser; du sætter selv tilbuddet sammen, sender det og bekræfter det. En besked til chatten er klar til at kopiere.
- **»Byt kort« i indstillingerne:** hvad hver af jer må få, hvor mange eksemplarer der bliver, foliekort, færdige emblemer, prisgrænse, oversprungne spil og pausen mellem to lagre. I et smalt vindue viser lageret nu en liste i stedet for afskårne faner.

### En huskeliste med prisalarm til Steams marked (2.6.1)
- **»Huskeliste« i lageret:** Læg genstande på den med et højreklik, fra dit lager eller hele markedet, eller med linket til en markedsside. For hver enkelt vælger du en laveste og en højeste ønskepris, en stigning eller et fald i procent, tidsrummet og dens eget interval.
- **Den giver kun besked:** Alarmen køber eller sælger aldrig noget og spørger Steam uden dit login. Den ringer én gang, er klar igen, når prisen er gået tilbage, og kommer til pc'en og telefonen. I stilletiden venter den, til den er forbi.
- **»Prisalarm« i indstillingerne:** hvor ofte den tjekker, hvilken pris der tæller, hvor mange tjek i træk der skal til, påmindelser, stilletid og pausen mellem to spørgsmål. Under stor belastning sætter den selv farten ned.

### Lageret husker alt (2.3.8)
- **Indhold og priser bliver:** Siden Lager åbner straks med det, den sidst vidste, selv offline eller uden login. Gamle priser bliver grå i stedet for at forsvinde. Intet sælges nogensinde til en gammel pris; Steam spørges først igen.
- **»Prishistorik«:** Højreklik på en genstand for at se dens diagram med solgte stykker, en kolonne med 30-dages tendens og eksport som CSV. »Værdi over tid« viser, hvad dit lager var værd dag for dag.
- **»Hele markedet« (slået fra som standard):** Lægger cirka 460.000 genstande med pris og tilbud i cachen og gør dem søgbare. Det spørger langsomt og uden dit login, husker sit sted og kan sættes på pause. Alle grænser er valgmuligheder.

### En logbog til lageret (2.4.0)
- **Hver genstand har en historik (slået fra som standard):** Når den er slået til, noterer hver læsning af lageret med dato og klokkeslæt, hvad der er nyt, væk, flere, færre, dyrere eller billigere. Et spil, hvis lager Steam ikke udleverer, tæller ikke som væk. Tiden, før den slås til, kan ikke indhentes.
- **»Historik«:** En ny visning viser alle ændringer; »Hvad der var der på en dag« viser, hvad du ejede på en hvilken som helst dag, og hvad det var værd dengang. Højreklik på en genstand, og vælg »Antal og pris over tid« for at få dens diagram, liste og CSV-eksport.
- **Du vælger hvor længe:** 3, 7, 14 eller 30 dage, 3 eller 6 måneder, 1 år, alt eller dit eget antal dage; for alle genstande eller for en enkelt. En kortere tid spørger, før ældre poster slettes. Lageret kan læses af sig selv hver 24. time, så ingen dag misses.
- **Diagrammer** over priser og værdi tilbyder nu også 3, 7 og 14 dage og 6 måneder.

### Sælg hele lageret i dit eget tempo (3.2.5)

- **Du bestemmer tempoet:** Før et salg starter, spørger forhåndsvisningen, hvor ofte en genstand sættes til salg: hvert 5., 10., 15., 30. eller 60. sekund eller et vilkårligt tal fra 2 sekunder til 1 time (10 som standard). Den viser med det samme, hvor lang tid det hele tager, og hvornår det er færdigt.
- **Så Steam Guard kan følge med:** Hvis du vil, kan du holde en længere pause efter et antal genstande, vente, mens for mange annoncer stadig er ubekræftede, og vælge rækkefølgen (som på listen, dyreste eller billigste først, spil for spil). Bekræftelsen er fortsat din, i Steam-appen.
- **Pause når som helst:** En bjælke viser, hvad der er sat til salg, hvornår den næste genstand følger, og hvor længe det stadig varer. Du kan holde pause, fortsætte, stoppe eller ændre tempoet midt i det hele. Det, der allerede er sat til salg, forbliver til salg.
- **Android og iPhone:** Mens pc'en sælger, viser startsiden det samme med pause, stop og tempo. Telefonen starter aldrig et salg og bekræfter aldrig et.

## 🧩 Køb manglende kort (3.2.7)
Regner ud, hvor mange af hvert kort du stadig mangler op til det emblemniveau, du har valgt, og åbner Steams side med de rigtige antal udfyldt. Du trykker selv på knappen der; programmet køber aldrig noget.

- **Det rigtige antal af hvert kort:** Til et emblem på niveau 5 skal du bruge fem af hvert. Med 5 af 10 kort får du fem af hvert manglende og fire af hvert, du allerede har. Ekstra eksemplarer og de niveauer, dit emblem allerede har, trækkes fra.
- **Ét sæt eller mange på én gang:** Vælg sæt selv, eller tag forslaget, for eksempel kun sæt, du er begyndt på, kun spil med et bestemt antal timer, kun så mange sæt eller kun op til et budget. Sæt med ét meget dyrt kort kan udelades.
- Tjek priserne hos Steam, og tryk på knappen der. Steam afgiver købsordrer og kræver penge nok i din Steam-tegnebog. Kort, du køber, kan ikke sælges eller byttes i en uge. Købsordrer, der stadig er åbne, medregnes ikke her.
- **Her finder du det:** knappen »Køb manglende kort« i lageret, blandt de gratis værktøjer og i vinduet *Lager, emblemer og marked*. »I kurven hos Steam« åbner Steams side med alt udfyldt; hvis det ikke kan være på én side, følger siderne efter hinanden.
- **Også på Android og iPhone:** »Køb manglende kort« i statistikken og på siden med byttekort. Pc'en regner, telefonen åbner Steams side i sin browser, hvor du skal være logget på.
- **Alle, ikke kun de første ti:** pc’en læser nu lidt efter lidt priserne på alle sæt, der passer, uanset om telefonen er åben. Den spørger langsomt nok til Steam, så en lang liste tager nogle timer. Efter en genstart fortsætter den, hvor den slap. (3.9.8)
- **En gammel pris bliver stående med dato:** før forsvandt den efter seks timer og blev til „pris ukendt“ igen. Kurven fyldes stadig aldrig efter gamle priser; pc’en spørger først Steam igen. (3.9.8)
- **Du kan se, hvor langt den er:** pc og telefon viser for eksempel „120 af 507“ og siger, hvorfor en pris stadig mangler. (3.9.8)
- **Først det, der er påbegyndt:** listen viser nu kun, hvad der mangler til det næste emblem i hvert sæt, så 22 kort pr. sæt bliver til en håndfuld. Beregningen op til det valgte emblemniveau er ét tryk væk. (4.0.1)
- **Sortér, som du vil:** færrest manglende kort, billigst, mest spillet eller efter navn, nu også på telefonen. (4.0.1)
- **Hvad det giver:** siden siger, hvor mange emblemer og cirka hvor mange penge det næste Steam-niveau kræver, og hvor mange XP alle åbne sæt giver tilsammen. Komplette sæt og kort, der stadig kan falde gratis, tælles for sig. (4.0.1)

## 🏅 Dit Steam-niveau og den billigste vej op (3.3.5)

- **Hvor du står:** Vinduet »Steam-niveau« på fanen Gratispakker viser dit niveau, dine XP, og hvor mange der mangler. Det siger også, hvor dine XP kommer fra, og hvad et højere niveau giver dig: mere plads på vennelisten, et nyt udstillingsvindue for hvert tiende niveau og boosterpakker oftere.
- **Den billigste vej op:** Vælg det næste niveau, den næste hele tier eller et niveau, du selv bestemmer. Programmet vælger de emblemer, hvis manglende kort koster mindst, sætter dem først, du kan fremstille gratis med kort, du allerede har, og lægger prisen sammen.
- **Dine regler:** en prisgrænse for ét emblemniveau og en for det hele tilsammen, hvor højt et emblem må komme, med eller uden foliekort. Spil, der stadig giver dig kort, udelades, medmindre du vil have dem med.
- **Intet købes af sig selv:** Steams egen side åbner med de manglende kort, og du trykker på knappen dér. Før det næste køb læses det sæt igen, så intet købes to gange.
- **Også på Android og iPhone:** Siden »Steam-niveau« i biblioteket viser niveau, mål og liste. Telefoner, der må styre pc'en, kan få den til at spørge Steam igen og lede efter billigere sæt. På pc'en vælger du, hvilke telefoner der ser det.
- Det kræver din Steam Web API-nøgle og en offentlig profil, og til vejen med kort dit login på Steams websted. Hvis du vil, kigger programmet regelmæssigt og fortæller om hvert nyt niveau; det er slået fra, indtil du slår det til.
- **Ikke flere tomme lister uden et ord (3.7.5):** Hvis vejen til næste niveau intet har at tilbyde, siger pc-appen og telefonappen nu hvorfor, og hvad der hjælper, for eksempel fordi dine emblemer er færdige, eller fordi spil stadig giver gratis kort. Hvis Steam bygger siden om igen, siger de også det.

## 🩺 Steam-tjekket opdager, når Steam ændrer noget (3.3.7)

- **Hvad det gør:** Steam bygger somme tider sine sider om uden at sige et ord, og så forbliver en liste i dette program tom. Vinduet »Steam-tjek« på fanen Gratispakker stiller Steam de 26 spørgsmål, som programmet ellers også stiller, og viser for hvert, om svaret er som forventet, og hvad der har brug for det.
- **Det siger, hvad der virkelig er galt:** Har Steam ændret noget, er dit login udløbet, accepteres din Web API-nøgle ikke, er din profil privat, eller er Steam nede et øjeblik? Hver linje har en forklaring med almindelige ord, og hvad du kan gøre.
- **En rapport til at kopiere:** Én knap kopierer resultatet som tekst, så en reparation kan begynde det rigtige sted. Den indeholder ingen nøgle, intet kontonavn og intet fra dine svar.
- **Af sig selv, hvis du vil:** Programmet kigger regelmæssigt og siger til, når Steam svarer anderledes, og igen, når det virker. Det siger kun noget, når et kig mere finder det samme, så et kort hik forbliver stille. Dette er slået fra, indtil du slår det til.
- **Også på Android og iPhone:** Siden »Steam-tjek« i biblioteket viser hver linje, med det først, der trænger til et blik. Telefoner, der må styre pc'en, kan starte et tjek. På pc'en vælger du, hvilke telefoner der ser det.
- Det læser kun: Intet købes, sælges eller ændres. Spørgsmål, der kræver din nøgle eller dit login, udelades, når der ikke er nogen, og du kan fravælge hvert enkelt.

## 💖 Ønskeliste og tilbudsalarm (0.7.5)
*Ønskeliste …* på fanen Gratispakker: din ønskeliste med dagens priser, rabatter, og hvornår udsalget slutter. **Tilbudsalarmen** tjekker hver N. time (`wishlist_check_hours`) og skriver en loglinje, når et spil når din mindsterabat (`wishlist_min_discount`, standard 50 %) eller prisgrænse (`wishlist_max_price`). Hver pris meldes én gang.

### Ønskepriser til din ønskeliste (3.3.3)

- **Sig din pris:** Hvert spil på din ønskeliste kan få sin egen pris, en minimumsrabat eller »kun til sin laveste pris«. Når det er opfyldt, hører du om det. Alle andre spil følger dine generelle regler, og enkelte spil kan gøres tavse.
- **Er det virkelig billigt?** Listen viser den laveste pris ved siden af dagens pris. Med din egen gratis IsThereAnyDeal-nøgle er det den laveste pris, Steam nogensinde har taget; uden en bruger programmet de priser, det selv har set.
- **Sagt én gang og i tide:** en besked på pc'en, på telefonen og, hvis du vil, på Discord og lignende, hvert tilbud én gang. Hvis du ønsker det, får du også en påmindelse nogle timer, før et tilbud slutter. Hidtil var der kun en linje i loggen. Programmet køber aldrig noget.
- **Også på Android og iPhone:** Siden »Ønskeliste og tilbudsalarm« i biblioteket viser priser, laveste priser, og hvornår et tilbud slutter, med søgning og filtre. Telefoner, der må styre pc'en, kan angive ønskepriser dér. På pc'en vælger du, hvilke telefoner der ser listen, og telefonen beholder intet.

## 📅 Udgivelseskalender (2.8.1)
Viser, hvornår spillene på din Steam-ønskeliste udkommer, og siger det, før det sker. For nogle spil nævner Steam en præcis dag, for andre kun en måned, et kvartal eller et år; de står under måneden, for kalenderen opfinder aldrig en dag. Login er ikke nødvendigt, men ønskelisten skal være offentlig, eller en Web API-nøgle skal være angivet.

- **Din ønskeliste som kalender:** *Gratispakker → Udgivelseskalender* viser hvert spil på den dag, det udkommer, med billede, måned for måned eller som liste med nedtælling. Ét klik åbner butikssiden.
- **Siger til i tide:** Du får en besked dagen før, når et spil er udkommet, når en dato bliver offentliggjort, og når den flyttes. På pc'en, på telefonen og, hvis du vil, på Discord og lignende. Enkelte spil kan gøres tavse.
- **Opfinder aldrig en dag:** Hvis Steam kun nævner en måned, et kvartal eller et år, står spillet under måneden i stedet for på en opdigtet dag.
- **Tag den med:** Alle præcise dage kan gemmes som kalenderfil til Google Kalender, Outlook eller telefonen. Der kræves intet login, men ønskelisten skal være offentlig, eller der skal være angivet en Web API-nøgle.

## 📰 Nyheder om dine spil (3.2.4)
Patchnoter og nyheder fra dem, der har lavet dine spil, som Steam offentliggør dem. Der kræves hverken login eller nøgle. Steam spørges spil for spil: ofte om det, du spiller, sjældent om resten.

- **Én liste til alle dine spil:** Knappen »Nyheder om dine spil« på siden *Statistik* viser patchnoter og meddelelser for de spil, du ejer, nyeste først. Kun patchnoter, kun ulæste, kun spil med en stjerne eller en søgning. Du læser teksten direkte i appen, på dit sprog, hvor skaberne har oversat den. Et højreklik på et kørende spil åbner dets egne nyheder.
- **Siger til, når du vil have det:** Giv dine yndlingsspil en stjerne, så får du en besked, når der kommer noget nyt, på pc'en, på telefonen og, hvis du vil, på Discord og lignende. Flere opslag samles i én besked.
- **Skånsomt mod Steam:** intet login og ingen nøgle. Appen spørger spil for spil, højst 240 gange i timen: ofte til det, du spiller, sjældent til resten. Med et stort bibliotek går der en dag eller to, før der er spurgt til hvert spil én gang. Hvor ofte og for hvilke spil kan indstilles.
- **Android og iPhone:** Den samme liste åbnes fra appens side *Bibliotek*, og hver spilside fører til sine egne nyheder. Det, du læser på én enhed, er læst på dem alle.

## 🔑 Indløs nøgler (0.7.4)
Indsæt mange Steam-nøgler på én gang; programmet indløser dem én ad gangen og overholder Steams grænse. Resultatlisten (`keys_redeemed.json`) gemmer kun nøgler **maskeret**.

## 💾 Gemte spil (0.7.8)
Viser hvert spil med gemte spil i Steam Cloud på denne pc. Sikkerhedskopiér udvalgte eller alle spil som ZIP, behold de nyeste N pr. spil (`savegame_keep`), gendan en hvilken som helst sikkerhedskopi. Før hver gendannelse sikkerhedskopieres de nuværende filer først. For at flytte gemte spil til en anden pc: kopiér mappen med sikkerhedskopier, vælg den dér, gendan.

**Gemmesteder ud over Steam Cloud (1.3.9):** Med Ludusavi-databasen (åbent manifest, downloades efter behov, gemmes i cachen, opdateres hver uge via ETag) finder vinduet også gemte spil i AppData, Dokumenter, spilmappen og registreringsdatabasen. Hvert sted gemmes flytbart (`<winAppData>/…`), så en gendannelse virker på en anden pc. Valgmuligheder: hvilke spil, steder for gemte spil/konfiguration, andre systemer, Proton, registreringsdatabase, sikkerhedsbremser, flere spilmapper – enkel visning plus »Avanceret«. Licens: Ludusavi Manifest MIT, data PCGamingWiki CC BY-NC-SA 3.0.

**Editor til gemte spil (1.4.1):** *✏ Rediger gemt spil …* åbner det valgte spils gemte filer og ændrer enkelte værdier: JSON, INI/CFG, XML, plist, SQLite, Unity PlayerPrefs i registreringsdatabasen og gemte spil pakket med gzip/zlib i deres eget format, alt andet som hex (søg efter tal og tekst, ret bytes). Kun ændrede værdier skrives, resten forbliver byte for byte. Før hver lagring kopieres filen til `savegames/editor/<AppID>/` (*Fortryd* henter den tilbage); hvis spillet har ændret filen i mellemtiden, skrives intet. Luk spillet først. 22 valgmuligheder (`save_editor_*`).

**Ny hovedfane *💾 Gemte spil* (1.4.7):** Hvert spil i dit bibliotek på én liste med de gemte spil, der er fundet på denne pc, ved siden af (Steam Cloud-mapper og stederne fra Ludusavi): kilde, filer, størrelse, seneste ændring og de sikkerhedskopier, der er lavet indtil nu. Søg efter navn eller AppID, vis alle spil, kun dem med gemte spil eller kun dem uden, og sortér efter navn, seneste ændring, størrelse eller AppID – uanset hvad der idler. *✏ Rediger gemt spil …*, *💾 Sikkerhedskopiér nu*, *📂 Åbn mappe* og *Vis steder* virker på det valgte spil; *📄 Åbn en vilkårlig fil …* åbner et gemt spil, som søgningen ikke fandt. Før lå editoren til gemte spil fire klik dybt under *Indstillinger → Ekstra → Gemte spil*. *✏ Rediger gemt spil …* åbner editoren for det spil med det samme, *🗂 Gemte spil …* åbner sikkerhedskopivinduet med spillet allerede valgt. Søg automatisk, når fanen åbnes, vis også gemte spil fra spil, der ikke er i biblioteket, vis sikkerhedskopier, og hvad et dobbeltklik gør (rediger, vis steder, åbn mappe, sikkerhedskopiér). Gemmes i `config.json` (`savetab_*`).

**Gemte spil med almindelige ord, snydemenu og mods (1.5.7):**
- **Penge i stedet for volapyk:** Penge, erfaring, småkager eller kugler vises som almindelige værdier med hurtigknapper (+1.000.000, ×10, maks.) og færdige snydekoder som »reparér alt« eller »alle færdigheder«. De første spil: Euro Truck Simulator 2, American Truck Simulator, Cookie Clicker, Geometry Dash, Buckshot Roulette, Farming Simulator 17.
- **🎮 Snydekoder og klartekst:** Denne nye knap i fanen Gemte spil viser også de koder, konsolkommandoer og startparametre, spillene selv har (GTA IV, Skyrim, Fallout 4, Half-Life 2 …, 20 spil i alt), og lægger et gennemført gemt spil på plads (Tomb Raider 2013, Just Cause 2).
- **Mods fra deres eget GitHub-repository:** installeret, opdateret og fjernet med ét klik, først Buckshot Mod Menu. Et installationsprogram startes kun, når dets kontrolsum passer med den, GitHub oplyser.
- **Kun offline:** Onlinespil og spil med anti-cheat forbliver låst. Hvert gemt spil sikkerhedskopieres før en ændring og læses igen bagefter. Lastbilværdierne er kontrolleret med rigtige gemte spil, men endnu ikke inde i det kørende spil. Valgmuligheder: `cheats_*` i `config.json`, egne spilbeskrivelser inklusive.

**Gemte spil fra spil, der ikke er fra Steam, sikrere gemte data i registreringsdatabasen (2.5.5):**
- **Spil, der ikke er fra Steam:** Fanen *Gemte spil* finder nu også gemte spil fra spil, du selv har føjet til Steam, og fra spil i mapper, du angiver. Den slår dem op i Ludusavi-databasen (cirka 2.700 spil, der ikke er på Steam, plus dem, der også findes andre steder).
- **Egne spil:** Til alt, hvad ingen liste kender, indtaster du et navn og vælger mapperne eller filerne. Sikkerhedskopiering og gendannelse virker som for ethvert andet spil. Hele drev og mapper som Dokumenter afvises.
- **Gemte spil i registreringsdatabasen gendannes sikkert:** Før en gendannelse sikkerhedskopieres de nuværende registreringsnøgler nu også, og spørgsmålet viser nøglerne. Kun nøgler, som databasen tildeler dette spil, skrives; alt andet i en sikkerhedskopi bliver udenfor. Hvis én del af en sikkerhedskopi er i stykker, ændres slet intet.
- **Ingen halve værdier mere:** Unity-spil gemmer nogle tal i en usædvanlig form, som sikkerhedskopier før skar midt over. De gemmes nu byte for byte. Nye valgmuligheder: også nøgler for alle brugere, behold nyere værdier eller gendan nøjagtigt, størrelsesgrænse. Gemte spil i registreringsdatabasen fra spil, der kører gennem Proton på Linux, er endnu ikke dækket.

### Gemte spil sikkerhedskopieres af sig selv (3.3.4)

- **Spil, stop, gemt:** Når du holder op med at spille et spil, kopierer programmet dets gemte spil. Det sammenligner dem først med den seneste sikkerhedskopi, så intet kopieres to gange, når intet har ændret sig.
- **Det rydder op efter sig selv:** Fem automatiske sikkerhedskopier pr. spil bliver, eller så mange, du vil. Du kan også angive en alder og en grænse for den plads, de fylder. Den nyeste bliver altid, og sikkerhedskopier, du selv har lavet, slettes aldrig af dette.
- **Dine regler:** alle spil, kun nogle eller alle undtagen nogle. Hvis du vil, sikkerhedskopierer det også, når et spil starter, eller hvert par minutter, mens du spiller. Knappen »Sikkerhedskopiér det, der er ændret« gør det på én gang for alle spil. Du hører kun om det, når noget går galt, efter hver sikkerhedskopi eller aldrig.
- **Også på Android og iPhone:** Siden »Gemte spil« i biblioteket viser, hvilke spil der har sikkerhedskopier, hvornår de er fra, og hvor store de er. Telefoner, der må styre pc'en, kan starte en sikkerhedskopiering dér. Ingen fil kommer nogensinde til telefonen, og sikkerhedskopier lægges kun tilbage på pc'en.
- Det virker, mens programmet kører, for spil, du starter gennem Steam. På en Mac siger Steam ikke, hvilket spil der kører, så dér virker kun knappen. Det er slået fra, indtil du slår det til i indstillingerne.

## 💽 Diskplads og installationer (0.7.6)
Hver Steam-biblioteksmappe med ledig plads, hvert installeret spil efter størrelse og dato for sidst spillet, *Åbn mappe*, *Afinstaller i Steam*. **Rester** (shadercache, Workshop-filer, afbrudte downloads af spil, der er væk) ryger kun i **papirkurven** – aldrig slettet for altid, aldrig en spilmappe.

### Hvilke spil der kan ryge, når et drev er fuldt (3.4.0)

- **Idling er ikke at spille:** Steam skriver »sidst spillet: i dag« på hvert spil, der blev idlet. Programmet trækker først sin egen idling fra, så du ser, hvad du virkelig ikke har rørt i årevis.
- **Kun så mange som nødvendigt:** Du siger, hvor mange GB der skal være ledige. Programmet markerer lige nok spil til det, store, du ikke har spillet længe, først, og regner før det med, hvad Steam glemte at slette.
- **Steam står for afinstallationen:** Du vælger, Steam spørger en gang til for hvert spil. Listen viser, hvilke spil der har en sikkerhedskopi af gemte spil, og én knap laver først de manglende. Du kan idle et spil uden at installere det.
- **Dine regler:** advar under et antal GB eller en andel af drevet; foreslå de største, de længst uspillede eller de mindst spillede først; nyligt spillede, nye og ofte spillede spil bliver; enkelte spil og drev kan udelades for altid.
- **Også på Android og iPhone:** Siden »Skaf plads« i biblioteket viser hvert drev og den samme liste. Telefoner, der må styre pc'en, kan beskytte et spil. Intet kan afinstalleres fra telefonen.
- Listen er i vinduet »Installation og diskplads« på fanen »Skaf plads«. Beskeden om et næsten fuldt drev er slået fra, indtil du slår den til, under »Skaf plads på fulde drev« i indstillingerne. Kun idling, som dette program har skrevet ned, kan trækkes fra.

## 🗂 Ryd op i samlinger (0.8.0, valgfrit)
Bygger ekstra Steam-samlinger efter regler, du sætter hak ved: genre, spilletidsgrupper, installeret, gratis licenser, 100 % præstationer. **Der sker intet som standard.** Dine egne samlinger røres aldrig – programmet skriver kun samlinger med sit eget navnepræfiks (`SIA · `). Steam skal være lukket; først laves en sikkerhedskopi, *Gendan sikkerhedskopi* fortryder det.

### Samlinger, der fylder sig selv efter regler (1.5.3)
- **»Alle demoer«, »alle med 100 % præstationer«, »alt bedømt til 90 % eller bedre«:** I *🏷 Ryd op i samlinger …* holder hver regel én Steam-samling fyldt – eller én pr. genre, hovedtag, bedømmelse, type, udgivelsesår eller udvikler.
- **Skabeloner og regeleditor:** 16 færdige regler under *Fra skabelon*, eller dine egne ud fra 28 betingelser (type, genre, tags, bedømmelse, præstationer, spilletid, pris, Steam Deck, egne samlinger …), kombineret med »alle« eller »mindst én«. Mindste størrelse, »kun de 20 bedste« og undtagelser er under *Avanceret*; antallet af spil, der passer, vises live.
- **Intet uden forhåndsvisning og sikkerhedskopi:** Forhåndsvisningen nævner hvert spil, der kommer ind (＋) eller ryger ud (−), kun ændrede samlinger skrives, og sikkerhedskopien sammenlignes først med originalen. Mens butiksdata mangler, er skrivning låst. Dine egne samlinger røres aldrig.
- **I samlingsreglerne (1.9.0):** Gennemspilningstid, hvor stor en del af den du har spillet, dage siden du sidst spillede, og ProtonDB er nye betingelser, så »Steam Deck-verificeret og under 10 timer« er én regel. Nye skabeloner omfatter *Mestret* (100 % præstationer og spillet længere, end en gennemspilning tager) og *Opgivet* (startet, ikke gennemført og urørt i måneder). ProtonDB spørges om ét spil ad gangen og kun for spil, der opfylder alle andre betingelser. Svarene gemmes. Så længe en bedømmelse mangler, er skrivning af samlinger spærret, så intet spil ryger ud ved en fejl. Gennemspilningstider kommer fra IGDB med din egen gratis nøgle eller fra tider, du selv har skrevet ind.

## 🧹 Steam-rester
Fjerner tomme `shadercache`-mapper og forældreløse registreringsnøgler fra afinstallerede spil (slået til som standard, `cleanup_steam_leftovers`). Knapperne *Ryd op i Steam-rester nu* og *Genstart Steam*.

## 👥 Steam-konti (1.5.9)
- **Ét klik i stedet for at logge på:** *Indstillinger → Steam-konti* viser de konti, som Steam på denne pc allerede husker. Programmet stopper det, der kører, lukker Steam, indstiller den anden konto og starter Steam igen. Adgangskoder læses, spørges der om eller gemmes aldrig.
- **Hver konto beholder sine egne ting:** Færdige spil, historikken for Gratispakker, indstillinger for spilletid og præstationer, udelukkelser, Web API-nøgle og butikslogin hører til én konto og kommer tilbage, når du vender tilbage. Du vælger, hvad der holdes adskilt. Hvis det ene program skifter, følger det andet med.
- **Intet går tabt:** De to Steam-indstillinger sikkerhedskopieres før hvert skift og lægges tilbage, hvis noget slår fejl, et skift, der blev afbrudt af et nedbrud, afsluttes ved næste start, og bagefter kontrollerer programmet, hvem der virkelig loggede på.
- **Efter skiftet** starter intet som standard; hvis du vil, det, der kørte før, eller det, der sidst kørte på den konto. Under *Avanceret*: ventetider, antal sikkerhedskopier, offlinetilstand, start Steam minimeret, vis loginnavne (`account_*` i `config.json`).
- Tilføj en konto: Vælg »Skift konto« i Steam (ikke »Log af«), log på én gang, og sæt hak ved »Husk mig«.

## 🎪 Steam-begivenheder (1.6.2)
- **Hvad der foregår, og hvad der stadig er åbent:** *Indstillinger → Steam-begivenheder* viser det aktuelle Steam-udsalg, hvor mange af dets gratis genstande du allerede har, hvad der er gjort i dag, og datoerne for de kommende udsalg, festivaler og Next Fest.
- **Først en påmindelse:** Som standard giver programmet dig kun besked, på denne pc og på telefonen, og hver besked kommer én gang. Hvis du tillader det, går det gennem din opdagelseskø hver dag, men kun mens udsalget giver noget for det, og med en pause efter hvert spil. Det tager også dagens gratis klistermærke, hvis udsalget har et.
- **Aldrig penge, point eller stemmer:** Intet købes, ingen point bruges, og stemmen i Steam Awards er fortsat din. Spil fra køen tæller bagefter som set. Hvis Steam ændrer noget, siger programmet det og stopper i stedet for at gætte.
- **Mange valgmuligheder** under *Avanceret*: hvilken kø, hvor mange om dagen, pause, tid på dagen, hvilke beskeder, hvor mange dage før (`event_*` i `config.json`). Begge programmer deler fremskridtet, så intet gøres to gange. Kontrolleret med et simuleret Steam; de trin, der kræver login, har endnu ikke kørt på en rigtig konto.
- Telefonen kræver appversion 1.6.2 og viser beskeden på pc-programmets sprog. Hjælperen kører i begge programmers vinduer, ikke i servertilstand.

## 📸 Skærmbilleder og Workshop-filer i ét vindue (1.6.3)
- **Hvert skærmbillede på denne pc:** sorteret efter spil, med forhåndsvisning, søgning, filtre og størrelse. Spilnavnene kommer fra din pc, så det virker også offline.
- **Sletning med sikkerhedsnet:** Steam skal være lukket, programmet spørger først, og hvert billede kommer i en ZIP-sikkerhedskopi. Ét klik bringer det hele tilbage, også posten i Steams liste.
- **Eksportér og tilføj:** Gem billeder som ZIP eller mappe med læselige navne, eller læg dine egne PNG- og JPG-billeder i Steams skærmbilledliste. Intet uploades eller offentliggøres af programmet, det gør du selv i Steam.
- **Workshop:** hvert downloadet element med navn, størrelse og tilstand: opdateret, nyere version venter, mangler, fjernet fra Workshop. Rester af spil, der ikke længere er installeret, ryger i papirkurven efter et spørgsmål.
- **Valgmuligheder:** `shots_*` og `workshop_*` i `config.json`. Hidtil kun afprøvet med opdigtede Steam-mapper, ikke med en rigtig.

### Skærmbilleder kopieres af sig selv til din egen mappe (3.3.8)

- **Tryk på F12, spil videre, find det igen:** Steam gemmer skærmbilleder væk i mapper med tal som navne. Når du holder op med at spille, lægger programmet en kopi af hvert nyt i din mappe, med et læsbart navn som »Half-Life 2 2026-12-28 21-04-10.jpg« og én mappe pr. spil.
- **En sikkerhedskopi i din sky undervejs:** Vælg en mappe, som Proton Drive, OneDrive eller en anden tjeneste synkroniserer, så havner billederne også dér. Programmet selv uploader intet.
- **Dine originaler forbliver, som de er:** Steams mappe læses kun, og i din mappe slettes eller erstattes aldrig noget. Et billede, der allerede er der, kopieres ikke to gange, og en kopi, du smider ud, kommer ikke tilbage.
- **Dine regler:** alle spil, kun nogle eller alle undtagen nogle; sorteret efter spil, år eller måned; også de billeder, du allerede har, eller kun nye. Programmet lader plads være på drevet, 1000 MB, medmindre du vælger andet, og siger kun noget, når noget går galt.
- **Også på Android og iPhone:** Siden »Skærmbilleder« i biblioteket viser, hvor mange billeder hvert spil har, og hvor mange der har en kopi. Telefoner, der må styre pc'en, kan få nye kopieret. Små forhåndsvisninger på telefonen er slået fra, indtil du tillader dem på pc'en, fordi skærmbilleder kan vise chats eller navne.
- Det virker, mens programmet kører, og er slået fra, indtil du slår det til, under »Kopiér skærmbilleder automatisk« i indstillingerne eller i vinduet »Billeder og Workshop«. Billeder af skjulte spil udelades, medmindre du vil have dem med.

## 🖼️ Billeder fra hele Steam-butikken på forhånd (1.7.4)
- **Hele butikken på din disk:** En valgmulighed i Indstillinger indlæser billederne fra alle Steams butikssider i én fil. Butikssøgning og Gratispakker viser så deres billeder med det samme, selv uden internet. Slået fra som standard.
- **Du kender størrelsen, før du starter:** Programmet indlæser nogle få rigtige billeder og siger, hvor meget plads og tid resten kræver. Målt i december 2026 for hele butikken: cirka 12 GB i normal størrelse, 3 GB i lille, 25 GB i stor, flere timer i baggrunden.
- **Dit valg:** hele butikken, kun dit bibliotek eller kun din ønskeliste; spil, DLC'er, demoer og mere; billedstørrelse, mappe, grænse i GB, hastighed og tid på dagen (`spic_*`). Det holder pause, mens du selv spiller.
- **Stop og fortsæt:** Sæt på pause når som helst, efter en genstart fortsætter det, hvor det slap. Begge programmer deler filen og indlæser aldrig det samme billede to gange. Før sletning spørges der altid.
- **Mere hukommelse til billeder:** 256 MB i stedet for 64, op til 8 GB (`qt_pic_memory_mb`).

## 🗃️ Årets tilbageblik (1.9.8)
- **Din pc's personalemappe:** Knappen *Årets tilbageblik* på statistiksiden åbner en mappe med fem sider: stempelkort, vagter, opgaver, hædersbevisninger, udtalelse. Hver side kan gemmes som billede.
- **Kun det, der er bevist:** Det tæller registrerede kørsler og oplåsningstiderne fra Steam, anslår intet og siger, fra hvilken dag der er data. Ved den første start læser det ældre kørsler fra programmets egen log. Med flere Steam-konti udelader det dem, fordi loggen ikke siger, hvis kørsel det var.
- **Begge programmer skriver det ned:** Hvilket spil der kørte hvornår, og hvornår en gratispakke blev hentet, gemmes nu for altid i én lille fil pr. år i datamappen (`play_history_2026.json`). Den bliver på din computer.
- **Seks valgmuligheder:** for eksempel antallet af spil på listen, skjulte spilnavne eller almindelige sætninger i stedet for glimtet i øjet.

**Steam Replay (2.6.8)**

- **En sjette side, »Steam Replay«:** Årets tilbageblik viser nu også, hvad Steam selv har talt: timer, spil, præstationer, dage i træk, timer pr. måned og de mest spillede spil, ved siden af det, appen har registreret.
- **Intet er anslået:** Steam tæller fra 1. januar til 14. december på alle dine enheder, appen kun det, den startede på denne pc. Siden siger det. Hvis Steam ingen tal giver, fortæller den dig hvorfor, og en knap åbner Replay på Steams egen side.
- **Ærlig bemærkning:** Læsningen er afprøvet med rigtige offentlige Replays. Et privat Replay kræver dit Steam-login eller din Web API-nøgle; det er hidtil kun afprøvet med et simuleret Steam.

## 🏆 Et trofæskab med dine sjældneste præstationer (3.4.3)

- **De sjældneste først:** Steam viser kun spil for spil, hvor sjælden en præstation er. »Trofæskab« samler hele dit biblioteks oplåste præstationer i én liste, med den andel af spillerne, der har hver enkelt.
- **Point:** Jo sjældnere, desto flere: 1 point for det, alle har, 100 point ved 1 %, 1000 point ved 0,1 % og derunder. Du ser også, hvor mange du har op til 1 %, 5 %, 10 %, 25 % og 100 %.
- **Tre lister:** præstationerne, spillene med deres point og deres sjældneste, og hvad der er kommet til for nylig. Du kan søge i dem og gemme dem som CSV-tabel.
- **Uden dette programs hjælp, hvis du vil:** Kontakten »Kun spil uden dette programs hjælp« udelader hvert spil, hvor præstationstilstanden har kørt. Det, der er tilbage, har du virkelig fortjent.
- **En besked om en sjælden, hvis du vil:** Du vælger fra hvor mange procent, og om det gælder alle spil eller kun dem uden hjælp. Det er slået fra, indtil du slår det til.
- **Også på Android og iPhone:** Siden »Trofæskab« i biblioteket viser de samme lister og kontakten. Telefonen gemmer intet af det.
- Du åbner det med knappen »Trofæskab« på siden »Statistik«. Det kræver din Web API-nøgle, og »Spildetaljer« skal være offentlige på Steam. Et stort bibliotek spørges lidt efter lidt med pauser; senere kun spil med nye præstationer. Enkelte spil og dem med tusindvis af præstationer kan udelades.

## 📚 Arbejd dig gennem skammens bunke (3.4.4)

- **Hvad der stadig venter:** »Skammens bunke« sorterer hele dit bibliotek i disse grupper: Aldrig rørt, I gang, Ladt liggende, Gennemført, Mestret, Opgivet, Slutter aldrig.
- **Kun det, du virkelig har spillet, tæller:** Idling trækkes fra, og præstationer, som dette program har låst op, tæller ikke. Et spil med 100 %, som ingen nogensinde har spillet, bliver på bunken.
- **Hvad du skal gennemføre som det næste:** spillene i den rækkefølge, du vælger, hver med resttiden. Du ser også, hvor mange timer hele bunken tager, og hvornår den er væk i dit eget tempo.
- **Dit ord tæller:** Du kan selv angive et spils tilstand og gennemspilningstid, udelade enkelte spil og gemme listerne som CSV-tabel.
- **Beskeder kun, hvis du vil:** når du har gennemført et spil, og én gang om ugen eller måneden, hvordan det går med bunken. Begge dele er slået fra, indtil du slår dem til.
- **Også på Android og iPhone:** Siden »Skammens bunke« i biblioteket viser de samme lister. En telefon, der må styre, kan også angive et spils tilstand. Telefonen gemmer intet af det.
- Du åbner det med knappen »Skammens bunke« på siden »Statistik«. Steam spørges ikke om noget. Gennemspilningstiderne kommer fra IGDB med din egen gratis nøgle eller fra dig; uden dem viser det stadig, hvad du aldrig har rørt.

## 📥 Steams downloads på ét blik (3.4.6)

- **Hvad der indlæses, hvad der venter og hvorfor:** »Steam-downloads« viser hvert spil, der ikke er opdateret, med hvor langt det er, hastigheden og resttiden, og fører en liste over det, der blev færdigt.
- **Idling blokerer ikke længere dine opdateringer:** Medmindre du tillader det i Steam, downloader det ikke, mens et spil kører, og for Steam er et idlet spil et kørende. Med »Idlingen gør plads til downloads« holder spilletid, præstationer og byttekort pause, til alt er indlæst, og fortsætter så af sig selv. Det er slået fra, indtil du slår det til; knappen »Gør plads nu« gør det én gang.
- **Pc'en holder sig vågen til det:** Den går ikke i slumre, før Steam er færdig. Hvad der sker bagefter, bestemmer du under »Pc'ens slumre«; hvis du vil, kan downloads alene også slukke den.
- **Beskeder kun, hvis du vil:** for hvert færdigt spil eller én gang, når alt er der, og når Steam holder en download tilbage.
- **Også på Android og iPhone:** Siden »Steam-downloads« i biblioteket viser det samme. En telefon, der må styre, kan lade idlingen gøre plads eller fortsætte. Telefonen gemmer intet af det.
- Du åbner det med knappen »Steam-downloads« på siden »Statistik«. Steams filer læses kun, dets indstillinger ændres aldrig, og Steam spørges ikke om noget online. Hvor tæt det følger med, afhænger af, hvor ofte Steam skriver de filer.

## 🪦 Se, hvilke af dine spil der ikke længere kan købes (3.4.7)

- **Hvad der er forsvundet fra butikken:** »Ikke længere til salg« viser de spil i dit bibliotek, som Steam ikke længere sælger, i tre grupper: Sælges ikke længere, Butikssiden er væk, Ikke i dit land. Du beholder dem og kan spille videre.
- **Siden hvornår:** Steam siger ikke, hvornår et spil forsvandt. Derfor kigger programmet selv én gang om dagen og noterer dagen. Ved alt det, der var væk før det første kig, skriver listen »før« den dag.
- **Ingen falsk alarm:** Et spil tæller først, når det stadig mangler ved et kig mere 12 timer senere. Hvis butikken påstår, at de fleste af dine spil er væk på én gang, noteres intet.
- **Beskeder kun, hvis du vil:** når et spil forsvinder, eller også når et kommer tilbage. Der kan også holdes øje med din ønskeliste, for det, der forsvinder dér, kan ikke længere købes hos Steam. Begge dele er slået fra, indtil du slår dem til.
- **Også på Android og iPhone:** Siden »Ikke længere til salg« i biblioteket viser den samme liste. Telefonen gemmer intet af det.
- Du åbner det med knappen »Ikke længere til salg« på siden »Statistik«. Det koster ét spørgsmål til Steam for hver 200 spil, uden nøgle eller login. Demoer, testversioner og værktøjer udelades, medmindre du vil se dem. Listen kan gemmes som CSV-tabel.

## 🧩 Se, hvilke DLC'er dine spil mangler, og hvad de koster (3.4.9)

- **Hvad der mangler:** »DLC'er til dine spil« viser de DLC'er til dine spil, der ikke er på din konto, med dagens pris, rabatten og den dag, udsalget slutter. Du kan skifte mellem: Alle manglende, På tilbud, Gratis, Nye, Spil.
- **Hvor komplet hvert spil er:** Spillene viser, hvor mange af deres DLC'er du har, og hvad de manglende koster tilsammen, i dag og uden rabatterne.
- **Det gætter ikke:** Det, du ejer, står i Steams liste over licenser på denne pc. Hvis den mangler, siger siden det i stedet for at kalde alt for manglende.
- **Beskeder kun, hvis du vil:** når der udkommer et nyt DLC til et af dine spil, eller når et er på tilbud, fra en rabat og op til en pris, du vælger. Hvert tilbud fortælles én gang. Slået fra, indtil du slår det til.
- **Også på Android og iPhone:** Siden »DLC'er til dine spil« i biblioteket viser de samme lister. Telefonen gemmer intet af det.
- Du åbner det med knappen »DLC'er til dine spil« på siden »Statistik«. Det koster ét spørgsmål til Steam for hver 200 spil og hver 200 DLC'er, uden nøgle eller login. Programmet køber aldrig noget: Et dobbeltklik åbner kun butikssiden. Listerne kan gemmes som CSV-tabel.

## 🚀 Se, ændr og få alle dine spils startparametre tilbage (3.5.0)

- **Alt i én liste:** Steam gemmer startparametre som `-novid` væk i hvert enkelt spils egenskaber. »Startparametre« viser dem for hele dit bibliotek, med søgning og som CSV-tabel.
- **Ændres kun, mens Steam er lukket:** Steam skriver selv sin fil, når det afsluttes, og ville fortryde hver ændring. Derfor venter en ændring og skrives, så snart Steam er lukket. Programmet lukker aldrig Steam for det, og det laver først en kopi af filen.
- **Intet går tabt mere:** Startparametre er ikke i Steam Cloud. Hvis de forsvinder på denne pc, for eksempel efter en ny installation af Steam, lægger »Hent det tabte tilbage« dem tilbage. Programmet noterer hver ændring med dagen.
- **Mange spil på én gang:** Vælg flere spil for at tilføje noget, tage noget ud eller bruge din egen skabelon. Det, der ligner en smutter, markeres: et åbent anførselstegn, et ord to gange, et manglende `%command%`.
- **På Android og iPhone kun til læsning:** En startparameter kan starte et hvilket som helst program, så ingen telefon kan ændre en. Adgangskoder og nøgler i dem sværtes over, før pc'en sender dem.
- Du åbner det med knappen »Startparametre« på siden »Statistik«. Steam spørges ikke om noget, alt sker i én fil på denne pc.

## 👥 Hvor mange der spiller dine spil lige nu (3.5.2)

- **Et kig ind i hver lobby:** »Spillertal« viser for hele dit bibliotek, hvor mange der har hvert spil kørende i dette øjeblik, med søgning, filter og som CSV-tabel.
- **Fra stuvende fuldt til øde:** Hvert spil siger, hvor levende det er. Spil uden en eneste sjæl er markeret, og det samme er dem, hvor din idlende pc er hele fællesskabet. Hvis Steam ikke tæller et spil, står der det i stedet for et nul.
- **Hvad der er sædvanligt:** Steam fortæller kun det aktuelle tal. Derfor noterer programmet hver dags bedste tal og viser efter tre dage, om der spiller flere eller færre end sædvanligt, og det højeste tal, det har set.
- **Når et spil vågner eller falder i søvn:** Hvis du vil, får du en besked, på pc'en, telefonen eller Discord. Det tæller kun, når et kig mere nogle timer senere siger det samme, for klokken fire om morgenen er hvert spil stille. Slået fra, medmindre du slår det til.
- **På Android og iPhone:** den samme liste med søgning og filter, også i demoen. Skjulte spil holdes ude.
- Du åbner det med knappen »Spillertal« på siden »Statistik«. Der kræves hverken en nøgle eller et login. Steam svarer for ét spil pr. spørgsmål, så et stort bibliotek spørges i små portioner fordelt over dagen; hvor ofte og hvor hurtigt bestemmer du.

## ☁️ Se de gemte spil i din Steam Cloud, og kopiér dem til din pc (3.5.3)

- **Et kig ind i skyen:** »Gemte spil i Steam Cloud« viser, til hvilke spil Steam opbevarer dine filer, hvor mange og hvor store, også for spil, der ikke er installeret. Med søgning, filter og som CSV-tabel, og for hvert spil listen over dets filer.
- **Kopier derhjemme:** Én knap lægger kopier i en mappe på din pc, hvert spil i sin egen. Derefter hentes kun nye og ændrede filer. Hvis du vil, gør programmet det af sig selv; det er slået fra, medmindre du slår det til.
- **Ældre versioner bliver:** Når et gemt spil ændrer sig, beholdes dine tidligere kopier, som standard tre af hver fil. Det, der forsvinder fra skyen, bliver på din pc.
- **Det læser kun:** Intet i skyen ændres, slettes eller uploades. Hvis drevet bliver for fuldt, stopper kopieringen i tide og siger det til dig.
- **På Android og iPhone:** den samme liste med søgning og filter, også i demoen, og en knap, der får pc'en til at kopiere ét spil eller dem alle. Kopierne lander altid på pc'en, og telefonen ser ingen filnavne.
- Du åbner det med knappen »Gemte spil i Steam Cloud« på siden »Statistik«. Det bruger det weblogin, du allerede har sat op til gratispakkerne. At kigge koster ét spørgsmål til Steam; at kopiere koster ét mere for hvert spil med noget nyt.

## 📌 Dine egne noter, bedømmelser og tilstande til hvert spil (3.5.5)

- **Hvor var det nu, jeg var?** »Spilnoter« gemmer en note til hvert spil: hvor du stoppede, hvad der kommer så, hvilken dør du aldrig skal åbne igen. Med en søgning gennem navne og tekster, filtre, fastgjorte spil øverst og som CSV-tabel.
- **Din bedømmelse, din dom:** fem stjerner med halve, 1 til 10 eller 1 til 100; du kan når som helst skifte skala, og intet går tabt. Samme sted siger du, om et spil er gennemført, på pause eller opgivet, og »Skammens bunke« ved det med det samme. En liste viser, hvad du har gennemført, men aldrig bedømt.
- **En påmindelse i rette øjeblik:** Hvis du vil, vises noten, når du starter et spil, og til sidst bliver du spurgt, hvor du stoppede. Idlede spil tæller ikke. Slået fra, medmindre du slår det til.
- **Privat:** Noterne bliver i programmets mappe. Steam ser dem aldrig, de skrives ikke i loggen, og beskeder til telefonen siger kun, at der er en note, ikke hvad der står i den.
- **På Android og iPhone:** læs, skriv, bedøm og fastgør på sofaen, også i demoen. Hvis noten imens blev ændret på pc'en, overskrives intet; du får det i stedet at vide. Telefonen beholder ingen kopi, og du bestemmer, hvilke telefoner der må se noterne.
- Du åbner det med knappen »Spilnoter« på siden »Statistik« eller med »Note og bedømmelse …« i et spils menu. Påmindelser skal vide, hvilket spil der kører; hvor Steam ikke siger det, virker noterne alligevel.

## 🛍️ Dine spil fra andre butikker, sammenlignet med Steam (3.5.6)

- **Hvor ejer jeg hvad?** »Spil fra andre butikker« viser, hvad du ejer hos Epic, GOG og Amazon, læst fra Epic Games Launcher, GOG Galaxy, Heroic og Amazon Games. Hvis du har tilknyttet Xbox, Ubisoft eller andre konti i GOG Galaxy, er deres spil også med. Med søgning, filtre, dine timer og som CSV-tabel.
- **Køb det ikke to gange:** Listen markerer, hvad du også har på Steam, og hvad der er på din Steam-ønskeliste, selvom du allerede ejer det et andet sted.
- **Ærlig om navne:** Sammenligningen går efter navne. Hvis kun udgaven er forskellig, såsom »Ultimate Edition«, står der »sandsynligvis«, og remasters forbliver egne spil. Hvis to spil kun deler navn, afslutter et højreklik sammenligningen.
- **En besked, hvis du vil:** når du ejer et spil to gange, eller når du allerede ejer et ønske et andet sted. Slået fra, medmindre du slår det til.
- **På Android og iPhone:** den samme liste med søgning og filtre, også i demoen. Mapper sendes aldrig, skjulte spil holdes ude, og du bestemmer, hvilke telefoner der må se det.
- Du åbner det med knappen »Spil fra andre butikker« på siden »Statistik«. Kun filer, som launcherne har liggende på denne pc, læses: intet login, intet internet, og intet ændres dér. En launcher, der ikke er installeret, springes bare over.

## 🤝 Programmer, der starter og slutter med dine spil (3.5.8)

- **Dine hjælpere kommer med:** OBS, Discord, en modmanager eller dit eget script starter af sig selv, når du begynder at spille, og lukker igen, når du er færdig. Efter spillet er der en kort ventetid, så et nedbrud ikke river alt med sig.
- **En egen plan til hvert program:** til alle spil, alle undtagen nogle eller kun bestemte; sammen med spillet eller efter det (godt til en sikkerhedskopi); med forsinkelse, startparametre, egen mappe og minimeret (Windows).
- **Det lukker høfligt:** lad stå åbent, bed om at lukke eller luk med magt, hvis det er nødvendigt. Et program, der allerede kørte i forvejen, lukkes aldrig.
- **Kun rigtigt spil tæller:** Spil, der bare idles, starter intet.
- **På Android og iPhone:** Du ser, hvilke programmer der er åbne, og hvad der skete sidst, også i demoen, og kan slå hvert enkelt til eller fra. En telefon kan hverken tilføje eller starte et program, og den ser aldrig en fil eller mappe.
- Du åbner det med knappen »Programmer til dine spil« på siden »Statistik«; »Start med dette spil« i et spils menu tildeler hurtigt et. Et program, der beder om administratorrettigheder, startes ikke; historikken siger det.

## 🧩 Hold øje med dine Workshop-mods, og gem dem (3.5.9)

- **Se, hvad dine mods har gang i:** »Workshop-mods« viser hver mod fra Steam Workshop på denne pc: hvilken der har en opdatering, hvilken der er ændret, siden du sidst spillede, og hvilken der er forsvundet fra Workshop. Med søgning, filtre, størrelse og som CSV-tabel.
- **Behold det, der ville gå tabt:** Når en forfatter sletter en mod, fjerner Steam den før eller siden også fra din pc. Efter ønske kopierer programmet først dine mods til en mappe, du vælger: alle, kun dem til bestemte spil eller kun dem, der lige er forsvundet.
- **Vejen tilbage efter en dårlig opdatering:** Behold op til 20 ældre versioner af hver mod til den dag, hvor en opdatering ødelægger dit gemte spil.
- **Ingen falsk alarm:** En forsvundet mod meldes først efter et kig mere, og hvis Steam påstår, at flere mods, og dermed alle, du har, forsvandt på én gang, tror programmet ikke på det. Beskeder om forsvundne mods eller opdateringer er slået fra, medmindre du slår dem til.
- **På Android og iPhone:** den samme liste med søgning og filtre, også i demoen. Du kan starte et nyt kig eller en kopi derfra; filerne bliver altid på pc'en, og mapper sendes aldrig.
- Du åbner det med knappen »Workshop-mods« på siden »Statistik«. Der kræves ingen nøgle og intet login. Programmet kopierer kun det, Steam allerede har downloadet, og ændrer intet i Steams mapper.

## 📔 En dagbog over det, du virkelig har spillet (3.4.1)

- **Uden idlingen:** Steam lægger spil og idling sammen, så dets timer siger ikke meget her. Dagbogen noterer hvert spil, der kører, uden at dette program har startet det, med begyndelse og slutning.
- **Dine rigtige timer, fra første dag:** Listen »Bibliotekets rigtige timer« trækker den idling, dette program kender til, fra Steams timer, for hvert spil og for hele dit bibliotek.
- **Fire lister og et diagram:** spil, dage, omgange og rigtige timer, for i dag, 7 dage, 30 dage, et år eller det hele, ved siden af det samme tidsrum før. Du kan søge i dem og gemme dem som CSV-tabel.
- **Dine regler:** Omgange, der er for korte, eller så lange, at du glemte at lukke spillet, tæller ikke; korte pauser hører med til omgangen; en nat med spil kan høre til aftenen før; enkelte spil holdes ude. Du kan slette omgange eller få gamle glemt.
- **Beskeder, hvis du vil:** en påmindelse om en pause, et ord, når din grænse for dagen er nået, og en opsummering hver uge eller måned. De er slået fra, indtil du slår dem til.
- **Også på Android og iPhone:** Siden »Spildagbog« i biblioteket viser de samme lister. Telefonen beholder intet af det og kan ikke slette noget.
- Du åbner det med knappen »Spildagbog« på siden »Statistik«; valgmulighederne er under »Spildagbog« i indstillingerne. Omgange noteres på Windows og Linux, mens programmet kører. På en Mac siger Steam ikke, hvilket spil der kører, så dér virker kun de rigtige timer. Idling fra tiden, før programmet førte noter, er ukendt og tæller som spillet.

## 👥 Sammenlign med venner (3.1.2)
Din spilletid ved siden af dine Steam-venners: alle timer, de seneste to uger og hvert spil, I har til fælles. Appen ser kun det, Steam viser alle; lukkede profiler står som private. Det, den læser, bliver på denne pc.

- **Tre visninger:** »Venner« viser alle efter timer, med din plads, og hvem der er lige foran og lige bag dig. »Én ven« stiller dig ved siden af én person, spil for spil. »Spil for spil« viser din plads blandt alle venner, der ejer det samme spil.
- **Den samme regel for alle:** Der spørges til dine egne timer på samme måde som til dine venners, så ingen får et forspring. Mens spil kører, vokser dine timer videre i listen.
- **Her finder du det:** knappen »Sammenlign med venner« på siden *Statistik*. Appen spørger til den ene ven efter den anden, højst én gang om dagen, medmindre du vil have det før. Enkelte personer kan udelades, enkelte spil ligeså.

## 🏅 Sammenlign præstationer (3.2.6)
Dine præstationer ved siden af dine Steam-venners: samlet, ven for ven og spil for spil, helt ned til den enkelte præstation. Appen ser kun det, Steam viser til alle. Det, den læser, bliver på denne pc; derudover kan kun dine parrede telefoner vise det.

- **Tre visninger:** »Venner« rangerer alle efter oplåste præstationer, spil på 100 % eller gennemsnitlig fuldførelse. »Én ven« stiller dig ved siden af én person, spil for spil, og kan vise kun de spil, hvor en af jer har flere. »Spil for spil« viser din plads i hvert spil, og hvem der har flest.
- **Helt ned til den enkelte præstation:** Dobbeltklik på et spil for at se hver præstation, hvad man skal gøre for den, hvor sjælden den er på verdensplan, og siden hvornår hver af jer har den. Det, kun din ven har, kommer først. Tekster til skjulte præstationer forbliver skjult, medmindre du vil se dem.
- **Skånsomt mod Steam:** Ét spørgsmål dækker op til 100 spil, og senere spørges kun spil med ny spilletid igen, højst hver tredje dag, medmindre du vil have det før. Pause, antal venner og alder kan indstilles.
- **Her finder du det:** knappen »Sammenlign præstationer« på siden *Statistik*. Venner og spil, du har udeladt af timesammenligningen, udelades også her.
- **Også på Android og iPhone:** »Sammenlign præstationer« på appens statistikside og på hvert spils side: ranglisten, én ven og hver præstation i et spil med datoen. Du bestemmer på pc'en, hvilke telefoner der må se det (`remote_friend_achievements`): som ved timerne, alle, dem med »Styre«, kun administratortelefoner eller ingen. Det er krypteret undervejs, og telefonen gemmer intet af det.

## 🎲 En spilaften med dine Steam-venner (3.6.7)

- **Hvad kan vi alle spille i aften?** Sæt flueben ved dem, der er med, så viser »Spilaften« hele gruppens multiplayerspil: hvem der har dem, hvor mange timer I har tilsammen, anmeldelserne og prisen. Gem gruppen, så er ét klik nok næste gang.
- **Ikke kun det, alle har:** Spil med Remote Play Together kræver kun ét eksemplar til jer alle. Gratis spil og spil, som kun én af jer mangler, er også på listen, med hvem der mangler dem, og hvad de koster. Programmet køber aldrig noget.
- **Skåret til jeres aften:** online, samarbejde, mod hinanden, på én sofa eller i det lokale netværk; nyt for alle eller kendt af alle; efter timer, anmeldelser, navn eller pris. Hvis I stadig ikke kan blive enige, afgør lodtrækningen det, og listen kommer i jeres chat som tekst.
- **Ingen gættes:** Den, der skjuler sine spil på Steam, nævnes, men tælles ikke med. Butikken spørges om spil, aldrig om personer. Steam siger ikke, hvor mange der kan være med i et spil, så kig på butikssiden, før I alle installerer det.
- **På Android og iPhone:** de samme grupper, filtre og lodtrækning, også i demoen. Du bestemmer på pc'en, hvilke telefoner der må se det (`remote_night`): som ved timerne, alle, dem med »Styre«, kun administratortelefoner eller ingen. Navnene rejser krypteret, og telefonen gemmer intet af det.
- Du åbner det med knappen »Spilaften« på siden »Statistik«. Det bruger din gratis Steam Web API-nøgle. Personer og spil, du har udeladt af sammenligningen med venner, holdes også ude her.

## 🔎 Butikssøgning (1.4.9)
Egen hovedfane efter **📊 Statistik**: gennemsøger hele Steam-kataloget i cachen (~200.000 apps) offline. Filtrér efter type, pris, rabat, præstationer, anmeldelsesscore, udgivelsesdato, platforme, Steam Deck, tags, kategorier, udvikler og udgiver – eller skriv en søgelinje som `trophies>=5000 price<=2`. **Skjul ejede spil** er slået til som standard. Forudindstillinger: *5000+ præstationer*, *billigste spil til spilantallet* (rigtige betalte spil, intet free-to-play, sorteret efter pris), *godt bedømt og billigt* og flere; gem dine egne. Kolonner, sortering og resultatgrænse er i *Visningsindstillinger*; eksportér som CSV. Første gang henter kataloget de ekstra felter én gang (cirka 25 minutter i baggrunden).

**I butikssøgningen (1.9.0):** to nye kolonner, *Gennemspilningstid* og *ProtonDB* (hvor godt et spil kører på Linux og Steam Deck). Begge kan sorteres, filtreres i formularen og skrives i søgelinjen, for eksempel `deck:verified beat<=10` eller `proton:gold`. Knappen *Indlæs gennemspilningstider og ProtonDB* spørger for spillene i den aktuelle søgning.

- **Pakker ved siden af Spil i butikssøgningen:** Hvert bundt og hver pakke på Steam (cirka 49.500) med antallet af spil, hvor mange af dem der er nye for dig, og prisen pr. nyt spil. Færdige søgninger som *Billigst pr. spil* eller *Alt op til 1 €*, filtre og sortering inkluderet. Den første indlæsning tager cirka ti minutter, derefter er listen der med det samme. (2.1.1)
- **Markér og saml:** Sæt hak ved spil og pakker i begge lister, for eksempel alle dem til 49 cent, så lægger *Læg i kurven…* dem samlet i din Steam-kurv. Før det ser du listen med dagens priser. Det, du ejer, det, der allerede er i kurven, eller som er i en markeret pakke, udelades.
- **Programmet betaler aldrig:** Det fylder kun kurven. Du gennemfører selv købet på Steams side.
- **Ærlig bemærkning:** Indlæsning af pakker og priser er afprøvet med det rigtige Steam. At fylde kurven på en konto, der er logget på, er hidtil kun afprøvet med et simuleret Steam.

- **Pakkekatalog:** Cacheindstillingerne har en ny blok under Steam-kataloget. *Gem hele pakkekataloget i cachen* spørger Steam om hvert pakkenummer, der findes, og gemmer svarene i `steam_cache.db`: navn, pris, indhold og rabat for alt i butikken, plus hvad Steam røber om pakker uden for butikken. Om mange af dem siger Steam kun, at de findes. (2.1.9)
- **I dit tempo:** Du starter, pauser og opdaterer det adskilt fra alt andet. Den første gennemgang tager cirka fem til seks timer; efter en pause eller en genstart fortsætter den samme sted. Det er slået fra, indtil du slår det til, og du vælger, hvor meget der indlæses.
- **Holder sig selv frisk:** Pakker, som Steams ændringsliste nævner, spørges der til igen inden for minutter. Derudover er der korte gennemgange efter reglen i cachetabellen og en fuld hver 30. dag. En opdatering sletter aldrig noget.
- **Pakkesøgning inkluderet:** Mens kataloget er slået til, bruger pakkesøgningen dets liste og indlæser ikke længere sin egen.

## 🔎 Søg i hver kolonne (0.5.9)
Hver tabel har et søgefelt pr. kolonne: tekst, `!word` (uden), `>20`, `<5`, `5..10`, `a | b` (eller).

## Nyheder til Discord, Telegram og mere (2.6.0)

Alt er slået fra, til du slår det til, og du bruger dine egne konti; der er ingen fælles tjeneste imellem. Discord og Telegram kan læse, hvad der sendes dér. Adresser og tokens gemmes krypteret og står aldrig i loggen.

- **Fire steder mere til nyhederne:** Discord, Telegram, Home Assistant og enhver webhook, du selv har (n8n, Node-RED, Slack …). Færdige spil, stop, gratispakker, Steam-begivenheder, internetafbrydelser og morgenrapporten går dertil, også uden en telefon.
- **Alle bruger deres egen adgang:** Der er ingen fælles tjeneste imellem, og alt er slået fra, indtil du slår det til. Adresser og tokens gemmes krypteret og sværtes over i loggen.
- **Hvert sted har sine egne regler:** hvilke beskeder, med eller uden navne på spil, tavst eller ej. Stilletid, samling og en daglig grænse gælder for alle. Home Assistant og din egen adresse kan også få et regelmæssigt livstegn.
- **Test, før du stoler på det:** Hvert sted har en testknap og siger med almindelige ord, hvad der er galt. Telegram-chatten findes med et tryk på en knap. Hvis én tjeneste hænger, fortsætter de andre og spillene.

### Discord

1. I Discord: højreklik på din kanal → Rediger kanal → Integrationer → Webhooks → Ny webhook.
2. Kopiér webhookens URL, og indsæt den ovenfor.
3. Send en test, og slå det så til.

### Telegram

1. Skriv /newbot til @BotFather i Telegram, vælg et navn, og indsæt tokenet ovenfor.
2. Åbn din nye bot, tryk på Start, og skriv hvad som helst til den.
3. Tryk på »Find min chat«, send en test, og slå det så til.

### Home Assistant

1. Åbn din profil → Sikkerhed i Home Assistant → opret et langtidsholdbart adgangstoken, og indsæt det ovenfor. Vejen »webhook« kræver intet token, kun id'et på webhook-udløseren.
2. Send en test, og slå det så til.
Som hændelse (steam_idle_message) eller webhook kan dine automatiseringer reagere på slags, titel og tekst.

### Din egen adresse (webhook)

Til alt andet, der tager imod en webhook, f.eks. n8n, Node-RED, Slack, Mattermost eller dit eget script. Uden for dit hjemmenetværk skal adressen begynde med https.

## 🌐 En browserudvidelse, der viser på Steams sider, hvor langt et spil er her (2.7.8)

- **En boks på spillets side:** I butikken, i fællesskabet og ved byttekortene ser du timer, mål, præstationer, og om spillet kører. Ét klik starter eller stopper det. Hvis det er på din gratisliste, siger boksen det.
- **Små skilte på billeder:** I søgningen, på lister og på startsiden bærer hvert spil fra dit bibliotek sine timer. ▶ = kører, ✓ = målet nået.
- **Pris og laveste pris (3.2.3):** På butikssiden for et spil, du ikke ejer endnu, viser feltet dagens pris, den laveste pris nogensinde med dens dag, og hvor langt de er fra hinanden. Ved den laveste pris bliver det grønt. Det kræver din egen gratis IsThereAnyDeal-nøgle i programmets prisindstillinger.
- **Uden nøgle:** Boksen viser den laveste pris, programmet selv har set, og siden hvornår det har holdt øje. Den påstår ikke, at det var den laveste nogensinde.
- **Kan indstilles:** Slå det fra i programmet eller i udvidelsen, vis det også for spil, du ejer, og vælg, hvor tæt på den laveste pris boksen bliver grøn.
- **Hvad ting er værd (3.6.4):** I markedssøgningen og på dit lager viser et lille skilt på hver genstand, hvad du ville få for den efter gebyrer, og hvor mange du har. Værdierne kommer fra det, programmet allerede ved, så en fuld side koster ikke Steam et eneste spørgsmål. »≈« mærker en omtrentlig værdi fra listen over hele markedet.
- **Genstanden, hvis side er åben:** pris, hvad du får efter gebyrer, hvor mange du ejer, ændringen over 30 dage og et år, det seneste års spænd og salgene i de seneste 24 timer.
- **Dit lager:** Lagersiden viser, hvor mange genstande du har, og hvad de indbringer efter gebyrer.
- **Emblemer:** På et emblems side henter et klik, hvad de manglende kort til det næste og til det højeste niveau koster. Den næste knap åbner Steams egen købsside med de kort.
- **Kigger kun:** Udvidelsen køber, sælger eller bekræfter aldrig noget, det gør du på Steam. Hver del kan slås fra, og du vælger, hvilket beløb skiltene viser, og fra hvilket beløb de vises.
- **Ikonet i browseren:** Det viser, hvor mange spil der kører. Klik på det for at se dem, stoppe enkelte og starte eller stoppe spilletiden.
- **Sådan får du den:** Indstillinger → Browserudvidelse → »Konfigurer udvidelsen« viser de tre trin. Den virker i Chrome, Edge, Brave, Opera, Vivaldi og Firefox. Udvidelsen er endnu ikke i browsernes butikker, så du indlæser den fra en mappe; efter en opdatering af programmet fornyer den sig selv. Firefox glemmer den, når den lukker.
- **Privat:** Den taler kun med programmet på den samme pc, med sin egen nøgle. Den ser hverken adgangskoder eller dit Steam-login og kan ikke låse præstationer op. Hvis du vil, må den kun kigge.

## 🔤 Vælg din skrifttype: 60 følger med, over 1.800 flere efter behov (3.6.1)

- **Hver del sin egen skrifttype:** Under »Udseende« → »Skrifttyper« vælger du, hvad tekst, overskrifter, lister og kode skrives med. Vinduet skifter med det samme, og ét klik bringer den sædvanlige skrifttype tilbage.
- **En liste, der klarer tusinder:** Hvert navn er skrevet med sin egen skrifttype, selv før du henter den. Søg og filtrér efter type, oprindelse og skriftsystem, og prøv din egen sætning i enhver størrelse.
- **Hent kun det, du kan lide:** 60 familier følger med programmet. Over 1.800 gratis fra Google Fonts kan hentes én ad gangen med »Hent«, altid kontrolleret og med deres licens.
- **Din egen samling:** Med »Egne mapper« viser du programmet dine skrifttypemapper. De læses kun, intet i dem ændres eller kopieres.
- **Ingen tomme kasser:** Det, en skrifttype ikke kan skrive, såsom arabisk, hindi eller japansk, skrives med en anden, der passer. Til 19 skriftsystemer følger små Noto-skrifttyper med, hvis dit system ingen har.

## 🎲 Skrifttypeterningen: en anden skrifttype hver få minutter, timer, dage, uger eller måneder (3.6.6)

- **En overraskelse efter tidsplan:** Med »Skift skrifttype tilfældigt« under »Skrifttyper« trækker vinduet en ny skrifttype hvert 20. minut, hver 3. dag eller én gang om måneden, som du vil. Det er slået fra, indtil du slår det til.
- **Dine regler:** Vælg, hvilke skrifttyper der er med (medfølgende, favoritter, dem på denne pc eller alle), hvilke slags, og om alt skifter, kun overskrifterne eller hver del for sig. Ingen skrifttype kommer to gange, før alle har været på tur.
- **Altid en vej tilbage:** »Giv mig min skrifttype tilbage« i noten, i bakkemenuen eller Ctrl+Shift+F bringer straks din egen skrifttype tilbage. De knapper er altid skrevet med den sædvanlige skrifttype, selv hvis terningen slog hieroglyffer.
- **Den er ikke i vejen:** Kun skrifttyper, der kan skrive dit sprog, er med, intet hentes fra internettet, og et skift venter, mens du skriver, ruller eller svarer på et spørgsmål. Idlingen mærker intet til det.
- **Prøv skrifttyper med din egen tekst:** Under »Skrifttyper« kan din prøvetekst vises i hver række på listen (»Også på listen«), med færdige prøver til bogstaver og tegn, der ligner hinanden, som 0 og O. Markér de bedste med en stjerne.
- **Deres egne sider:** Indstillingerne slutter nu med »Skrifttyper« og derunder »Sprog«. Sprog hentes og fjernes direkte dér, uden endnu et vindue, og dialekter får deres egen liste.
