# Telefonfjernbetjening 📱

Styr pc-programmet fra din telefon – ingen sky, ingen konto. Telefonen taler direkte med din pc.

## To måder

| | Browserside | Telefonapp |
|---|---|---|
| Installer | intet – åbn siden, *Føj til hjemmeskærm* | Android `.apk` / iPhone `.ipa` fra udgivelsen |
| Flere pc'er | nej | ja |
| Notifikationer i baggrunden | begrænset | ja |

## Slå det til (pc)

*Indstillinger → Telefonfjernbetjening* (2.8.9)

**1. Slå til**

Se og styr dette program fra din telefon. Tre trin, så er du færdig.

**2. Hvor vil du bruge din telefon?**

- **Kun derhjemme:** Telefon og pc er på samme wi-fi. Der er ikke mere at sætte op.
- **Derhjemme og på farten:** Derhjemme kører alt fortsat over dit wi-fi. På farten kommer din egen gratis Cloudflare-postkasse til. Du parrer kun telefonen én gang, og den skifter selv mellem de to.

## Par (telefon)

### Kun derhjemme

1. Telefonen skal være på samme wi-fi som denne pc.  
2. Åbn telefonappen, tryk på »Tilføj pc«, og scan denne QR-kode. Uden appen: Scan den med kameraet, og åbn linket i browseren.  
3. Hvis Windows spørger om firewallen, så klik på »Tillad adgang«.  
Det gør du kun én gang pr. telefon.  

### Derhjemme og på farten

1. Åbn telefonappen. Det er lige meget, hvor du er, mobildata og en VPN er helt fint.  
2. Tryk på »Tilføj pc«, og scan denne QR-kode.  
Én gang pr. telefon er nok. Derefter skifter den af sig selv: dit wi-fi derhjemme, din postkasse på farten.  
Vis ikke koden til andre, for den lukker en telefon ind.  

## Installér appen

- **Android:** Download `SteamIdleAutomation-vX.Y.Z-Android.apk`, åbn den, og tillad *Installer ukendte apps* én gang. Opdateringer installeres oven på den gamle version.
- **iPhone:** Download `…-iOS-unsigned.ipa`, og installér den med [Sideloadly](https://sideloadly.io/) og dit gratis Apple-id. Apple lader sådanne apps køre i 7 dage; Sideloadly fornyer dem, mens det kører på pc'en.

## Hvad du kan

Oversigt med fremskridt og resttid; start/stop Spilletid, Præstationer og Gratispakker; lister med søgning; start enkelte spil; skift antallet af spil på én gang; læs loggen; få notifikationer (mål nået, pakker tilføjet, kørsel færdig). Præstationer starter først efter en bekræftelse på telefonen.

**Offline-alarm:** Hvis en pc ikke kan nås i 30 minutter (15–240, indstilles pr. pc), giver telefonen dig besked én gang, og igen, når den er tilbage.

## Sikkerhed

- **Slået fra som standard.**
- Hver forespørgsel kræver parringskoden; 10 forkerte koder spærrer den adresse i et minut. *Ny kode* afbryder alle telefoner.
- **Krypteret (0.7.7):** HTTPS med et certifikat, som pc'en selv laver. QR-koden bærer dets fingeraftryk, så appen kun accepterer *din* pc (pinning) – ingen på samme wi-fi kan lytte med. Siden 0.8.2 laves certifikatet med det gennemprøvede bibliotek `cryptography`/OpenSSL.
- **Nyt certifikat:** aldrig / ved hver start (standard) / hver X dage eller uger. Parrede telefoner overtager det af sig selv.
- En browser advarer én gang pr. certifikat (hjemmelavet) – det er forventet.

## Forbliver parret (1.2.2)

- Parringskode, parringsadgangskode, Steam API-nøgle, IsThereAnyDeal-nøgle og AI-nøgle gemmes **krypteret** i `config.json` (Windows DPAPI – kun din Windows-konto på denne pc kan åbne dem). Værdier i klartekst fra ældre versioner krypteres ved den første start. Efter en genstart af appen eller pc'en forbinder telefonen bare igen.
- Telefonappen opbevarer sine parringer i telefonens sikre lager (Keystore / nøglering).
- **Ny IP-adresse?** Appen spørger hjemmenetværket efter sin pc (med et id lavet af parringsadgangskoden) og overtager selv den nye adresse. iPhone: Sideloadede apps må måske ikke sende denne søgning – skriv den nye adresse én gang.

## Engangskoder (1.2.2)

- Appen sender ikke længere den faste kode, men en **8-cifret engangskode** (TOTP, RFC 6238, HMAC-SHA256), der skifter hvert 30. sekund og laves af parringsadgangskoden. En kode, nogen opsnapper, er værdiløs et halvt minut senere.
- En ny parring får en tilfældig **adgangskode på 128 tegn**. *🔑 Adgangskode til engangskoder …* laver en ny eller tager din egen (16–128 synlige tegn). Når den ændres, afbrydes alle telefoner – scan QR-koden igen.
- Telefonens og pc'ens ure må gerne afvige lidt; appen retter det selv. Browsersiden bruger fortsat parringskoden.

## Appindstillinger (1.2.2)

Tandhjulet i appen: **Startskærm** – automatisk (direkte til pc'en, når kun én vises), altid oversigten, den senest åbnede pc eller én fast pc. **Viste pc'er** – skjul pc'er, du ikke bruger; de forbliver parret.

## Telefonapp: direkte til hoved-pc'en (2.2.4)

- **Oversigten kan slås fra:** Er den slået fra, åbner appen altid med din hoved-pc, og pilen øverst til venstre er væk. Dine andre pc'er og »Tilføj pc« er så i fanen Indstillinger. Du finder det øverst i appindstillingerne, under *Startskærm*, og hoved-pc'en vælges også dér.
- **Vejen vises:** Under pc'ens navn ser du nu, hvordan telefonen er forbundet: hjemmenetværk, Tailscale eller Cloudflare.

## Telefonapp: ping og ændringslog (2.2.6)

- **Pingknap:** på oversigten, under kortene. Tryk på den, og vent, så vises millisekunderne for hele turen fra telefonen til pc'en og tilbage sammen med den vej, den tog. Et tryk på kortet viser de seneste målinger, hvad der måles, og valgmulighederne.
- **Ændringslog i appen:** Tryk på appens version i indstillingerne: hver version, nyeste først, på dit sprog, med søgning og mærker ved versionen på telefonen og på pc'en. En kopi bliver på telefonen, så den også kan læses uden internet.

## Telefonapp: pinghistorik (2.3.3)

- **Hvert ping gemmes:** Pc'en skriver hver måling i sin cachedatabase, og telefonen henter historikken derfra, for en dag, en uge eller det hele. En ny telefon eller en geninstalleret app viser de gamle målinger med det samme. På pc'en kan du slå det fra eller indstille, hvor længe ping gemmes.
- **To retninger:** Telefon til pc måles af telefonen, pc til telefon af pc'en. Begge er tur-retur, fordi en enkeltvejstid ville kræve to ure, der er enige på millisekundet.

## Telefonapp: loggen som en miniterminal (2.4.8)

- **Indlæsning som i en hackerfilm:** Åbn *Log*, så suser pc'ens rigtige log igennem linje for linje. Hver statuslinje er målt: vejen til pc'en, krypteringen, hvor hurtigt pc'en svarede, og hvor mange af linjerne der er kommet, som tal og i procent.
- **Forbliver live:** Nye linjer dukker selv op nederst. Rul op for at læse i fred, så bringer ét tryk dig tilbage til den nyeste linje. Hele loggen kan kopieres. Efter en genstart af programmet viser pc'en også de sidste linjer fra før.
- **Ikke mere »tom« ved en fejl:** Siden sagde »Loggen er tom«, også mens den stadig indlæste, eller pc'en ikke svarede. Nu siger den, hvad der foregår og hvorfor. På iPhone fylder baggrunden også hele bredden igen.
- **Alt kan indstilles:** hastighed (eller slet intet show), én gang pr. besøg eller hver gang, grøn, rav, hvid eller appens farve, antal linjer, skriftstørrelse og linjeombrydning.

### Loggen på telefonen er live og så lang, som du vil (2.7.4)

- **I realtid:** En ny linje står på telefonen i samme øjeblik, pc'en skriver den, også på farten gennem din Cloudflare-postkasse. Hidtil kom hele bundter af linjer med få sekunders mellemrum.
- **Så mange linjer, du vil:** Vælg 100, 200, 500, 1000, 2000, 5000 eller alt i logfilen, helt øverst på logsiden. Alt suser igennem, og selv en enorm fil er hurtigt på skærmen.
- **Hele logfilen:** Telefonen viser nu det, pc'en skriver i sin logfil, ikke kun linjerne i programvinduet. Du kan skifte tilbage, og du kan vælge live, hvert 3., 5. eller 15. sekund eller kun manuelt.
- **Hvad det kræver:** pc- og telefonapp fra denne version. Med en ældre pc kigger siden efter nye linjer hvert 3. sekund.

### Loggen afbrydes ikke længere under indlæsningen (2.8.3)

- **Alt når virkelig frem:** Med »Alle« kunne loggen stoppe efter et par tusind linjer, fordi et enkelt tabt svar afsluttede hele indlæsningen. På mobildata, gennem en VPN eller din Cloudflare-postkasse sker det let. Nu spørger appen selv igen og fortsætter ved præcis den samme linje, uden at noget mangler, og uden at noget kommer to gange.
- **Den tilpasser sig forbindelsen:** Bidderne vokser på en hurtig forbindelse og skrumper på en dårlig. Hvis forbindelsen er væk i længere tid, bliver alt det, der er indlæst indtil nu, og loggen fortsætter af sig selv, så snart den er tilbage, eller med »Fortsæt indlæsningen«. Kun telefonappen skal være ny til dette.

## Fortæl din pc, hvad den skal gøre: stemmekommandoer i telefonappen (3.1.1)

- **Sig det, eller skriv det:** En mikrofonknap på oversigten åbner siden. »Start Portal 2«, »Stop alt« og »12 spil på samme tid« virker, og pc'en finder spillet, selvom navnet kun blev halvt forstået.
- **Først vist, så kørt:** Du ser, hvad der blev hørt, og hvad pc'en ville gøre, og først dit tryk kører det. Hvis du vil, kører det efter 3 sekunder eller spørger kun ved tvivl. Oplåsning af præstationer kræver altid sit eget tryk.
- **Ingen ny tjeneste, ingen omkostninger:** Telefonens talegenkendelse lytter, din pc forstår sætningen, på 34 sprog. Android-appen får ingen adgang til mikrofonen; iPhonen spørger én gang.
- **iPhone: også med Siri og Genveje:** »Kommando til GAMING-PC« spørger efter sætningen, gentager, hvad den forstod, og gør det så.

## Android-app: genopbygget fra bunden i Pixel-look (2.5.0)

- **Googles egne byggeklodser:** Android-appen bruger nu Googles nyeste design, Material 3 Expressive: farverne fra din baggrund, store tal, bølgende fremskridtslinjer og rigtige spilcovere. Den ser ud og bevæger sig som appene på en Pixel-telefon.
- **Alt er der igen:** Hver side, besked og indstilling er kommet med, plus de samlede timer live med to decimaler og en flise til hurtigindstillingerne. Downloaden skrumper fra 58 MB til under 4 MB.
- **Par én gang til:** Installer den oven på den gamle app, og scan din pc's QR-kode igen. Appen minder dig om det. Intet ændres på pc'en. Android 17 spørger også, om appen må tale med enheder på dit hjemmenetværk.
- **To rigtige apps:** Begge telefonapps er nu skrevet i deres telefons eget sprog, den fælles Flutter-kode er væk. Den ekstra iPhone-fil til iOS ældre end 17 slutter derfor med v2.4.9.

## Årets tilbageblik er nu også på telefonen (2.7.7)

- **Din pc's personalemappe til at swipe igennem:** forside, stempelkort, vagter, opgaver, udmærkelser og udtalelse, med de samme tal som i pc-appen. Stemplet falder også her, og du kan mærke det.
- **Med Steam Replay:** Steams egne tal står ved siden af din pc's. Pc'en spørger Steam, så dit login bliver på pc'en.
- **Her finder du det:** på siden »Bibliotek« hele året, og omkring nytår direkte på telefonappens første side. Du kan også se tilbage på tidligere år.
- **Dine valg på pc'en gælder her:** Skjulte navne, den nøgterne udtalelse og siden med Steam Replay overtages. Pc og telefonapp skal have denne version eller en nyere.

## Infotavle efter en internetafbrydelse (2.5.1)

- **Infotavle på telefonen:** Næste gang du åbner telefonappen, ligger en tavle over den én gang: hvor længe pc'en var væk, hvad der kørte videre, og hvad der nåede frem. En besked siger til, når pc'en er tilbage, og hvordan sammenligningen endte.

### Kvittér for internetafbrydelser, slå dem op senere, og se alle IP-adresser (2.8.5)

- **Kvitteret betyder væk:** Sedlen om en afbrydelse har knappen »Markér som læst«. Derefter forsvinder den fra oversigten, på pc'en og på hver telefon. Før blev den stående en hel dag.
- **Historik over afbrydelserne:** Pc'en skriver ned, hvornår internettet var væk, hvor længe, og om alt nåede frem til Steam bagefter. Pc og telefon viser det under »Internet og IP-adresser«, med antallet, den samlede tid og den længste. Hvor længe den gemmes, om korte afbrydelser tæller, og om den overhovedet skrives, bestemmer du (*Indstillinger → Cache*).
- **Hvilken enhed har hvilken IP:** Den samme side viser pc'ens og dine telefoners adresser: hjemmenetværk, mobilnet, VPN og den adresse, internettet ser, med dens land. Et tryk kopierer en. Adressen på internettet kommer fra Cloudflare; det kan du slå fra.
- **Cloudflare forbliver Cloudflare:** Telefonappen sagde somme tider »hjemmenetværk«, selvom den var forbundet gennem Cloudflare. Den tog »ikke kendt endnu« for »derhjemme«. Nu viser den den vej, det seneste svar virkelig tog, og ingenting, så længe der ikke var noget.

### Snubletråd: hvor meget der mangler, hvorfor, og hvordan det løses (2.8.6)

- **Ikke længere »noget er galt«:** Snubletråden nævner hvert spil, der er berørt, med timerne i appen, timerne hos Steam, forskellen mellem dem, og siden hvornår Steam ikke længere tæller. Nedenunder står den sandsynlige årsag, for eksempel en internetafbrydelse med dens klokkeslæt, på pc'en og på telefonen.
- **Reparation med ét tryk:** »Genstart spillet« afslutter spillet, starter det igen og indhenter den manglende tid. Med »Reparér af sig selv« gør appen det alene, højst to gange pr. spil; derefter siger den, hvad der ellers hjælper. Begge dele kan slås fra, og siden viser, hvad der blev repareret, og om Steam tæller igen.
- **Tidligere alarm:** En opdatering af appen starter ikke længere ventetiden forfra. For et spil, der allerede er slut, er 30 manglende minutter nok til en alarm i stedet for tre timer. Begge grænser er i indstillingerne.

## Android-appen opdaterer sig selv (2.5.2)

- **Opdaterer af sig selv (Android):** Appen leder efter en ny version på GitHub, downloader den og installerer den. Tillad den én gang at installere apps; fra Android 12 spørger den derefter ikke længere. Ældre telefoner viser Androids spørgsmål hver gang. Knappen til at gøre det med det samme er øverst i »Hvad er nyt«.
- **Som du vil have det:** installer af sig selv, download og spørg, giv kun besked eller fra. Under »Avanceret«: hvor ofte den kigger, kun på wi-fi, hvornår den må installere, kun under opladning.
- **Tjekket, før den installerer:** Appen sammenligner filens kontrolsum med GitHubs og dens signatur med sin egen. En fil, der ikke passer, slettes.
- **iPhone:** Apple lader ikke en app, der er installeret fra en computer, erstatte sig selv. Appen siger til, når der er en ny version, og fører til filen.

## Android-app: tilbage til en ældre version og et nyt navn (2.7.5)

- **Tilbage til en ældre version:** Åbn en ældre version i Android-appens ændringslog, og tryk på »Nedgrader til …«. En advarsel siger, hvad der kan gå galt, og hvad du mister. »Fortsæt« er låst i 10 sekunder. Appen tjekker filen fra GitHub, før den bruger den.
- **Fra v2.7.5 bliver alt:** Disse versioner erstatter hinanden i begge retninger, med dine parrede pc'er, indstillinger og beskeder. Appen skriver først dine indstillinger ned og udfylder det, den gamle version tabte, når du vender tilbage.
- **Ældre end v2.7.5:** Android tillader det kun efter en afinstallation, og den sletter de parrede pc'er, indstillinger og beskeder på telefonen. Appen lægger den tjekkede fil i »Downloads« og viser de tre resterende trin. Intet ændres på pc'en.
- **Automatiske opdateringer bagefter:** Som standard fortæller appen kun om nye versioner, så den ikke af sig selv klatrer op igen. Du vælger det under *Appindstillinger → Appopdateringer → Avanceret*.
- **Nyt navn:** Telefonappen hedder nu *SIA: Remote Control* på Android og iPhone, kort *SIA Remote* under ikonet. SIA står for Steam Idle Automation. Dine parrede pc'er bliver. Vejen tilbage findes ikke på iPhone, fordi Apple ikke tillader det.

## Android: en widget til hjemmeskærmen (3.1.0)

- **Din pc på hjemmeskærmen:** Widgetten viser fremskridt, resttid og de kørende spil med deres covere, som fyldes med farve, jo tættere de kommer på målet. Den tilpasser sig sin størrelse, fra en smal stribe til en hel liste. Et tryk åbner den passende side eller spillet, én knap spørger igen, en anden starter eller stopper. Widgetten kan kun stoppe præstationer, fordi appen spørger, før den låser nogen op.
- **Hver widget med sine egne indstillinger:** hvilken pc, spilletid, præstationer, Gratispakker eller alt på et øjeblik, lys eller mørk, gennemsigtighed, tekststørrelse, antal og rækkefølge af spillene og meget mere. Tilføj den i appindstillingerne eller ved at holde en ledig plads på hjemmeskærmen nede; fra Android 12 kan du holde widgetten nede for at ændre den.
- **Skånsom mod batteriet, også væk hjemmefra:** Den spørger hvert 30. minut (kan indstilles, eller kun ved tryk), holder pause ved lavt batteri og virker også gennem din Cloudflare-postkasse. Mens appen eller »Meld med det samme« er slået til, lytter den bare med. Hvis pc'en ikke kan nås, bliver de seneste tal stående med deres klokkeslæt. I demoen viser den kun den opdigtede pc.
- **Android: »Vis spilcovere« kan slås fra:** Så indlæser hverken appen eller widgetten billeder fra Steam. Privatlivspolitikken lovede allerede denne kontakt, men hidtil havde kun iPhone-appen den.

## iPhone: Widgetten indhenter Android (3.1.3)

- **Stor udgave, resttid og knapper:** Widgetten findes nu også som stor, og som ekstra stor på iPad, med en liste over de kørende spil, hvis covere fyldes med farve. Den viser resttiden. Én knap spørger igen, en anden starter eller stopper, begge uden at åbne appen. Præstationer kan kun stoppes dér, fordi appen spørger, før den låser nogen op.
- **Hver widget med sine egne indstillinger:** Hold den nede, og vælg »Rediger widget«. Hvilken pc, hvilket område eller alt på et øjeblik, lys eller mørk, farve, tekststørrelse, antal og rækkefølge af spillene, hvor ofte den spørger og meget mere.
- **Den spørger selv pc'en:** hvert 30. minut, medmindre du vælger andet, også gennem din Cloudflare-postkasse. I Strømbesparelse holder den pause. Hvis pc'en ikke kan nås, bliver de seneste tal stående med deres klokkeslæt.
- **En tom widget siger hvorfor:** Et tryk fører til en ny side i appen med årsagen, en vejledning og en forhåndsvisning. iPhone-filen nævner nu den skuffe, som app og widgets deles om, så AltStore og SideStore kan sætte den op. Med Sideloadly og et gratis Apple-id forbliver widgetten nok stadig tom.

## Telefonens indstillinger i en ny rækkefølge, den samme overalt fra starten (3.1.5)

- **Alle pc-indstillinger på ét sted:** Helt nederst på pc'ens side i telefonappen er der nu et punkt »Alle pc-indstillinger«. Det rummer også pc'ens designside, og mange knapper virker også derfra, for eksempel et nyt tjek eller en testbesked. Det, der kun virker på pc'en, såsom at indtaste nøgler, logge på og slette, står dér med navn i stedet for bare at mangle.
- **De samme indstillinger overalt, slået til fra starten:** Lige over det vælger du, om og hvad der deles. Din pc og dens telefoner bliver nu enige af sig selv. Telefonen siger det én gang, og ét tryk fortryder det og henter dens egne indstillinger tilbage. Den, der før sagde nej, får lov at være i fred.
- **Ny kontakt på pc'en:** »Tag telefoner med i synkroniseringen« i telefonfjernbetjeningens indstillinger, slået til fra starten. Telefoner, der ikke må ændre indstillinger, holdes ude.
- **Deles stadig aldrig:** design, farver og alt hemmeligt. Det, en telefon kunne låse sig selv ude med, ændres fortsat kun på pc'en.

## Android- og iPhone-appene på lige fod (3.1.4)

- **Android, uden at åbne appen:** Live-fremskridtet kan begrænses til spilletid, præstationer eller gratispakker, stopper alt med én knap og viser en nedtælling til det næste spil, der bliver færdigt. Hold appikonet nede for status, spilletid, gratispakker og stop.
- **Android, i appen:** Start og stop et spil direkte fra listen, del dets butiksside, filtrer dets præstationer, og se, hvornår du låste dem op. Nye indstillinger: hvor ofte tallene opdateres, et spørgsmål før stop, vibration og en skjult forhåndsvisning i appskifteren (Android 13 og nyere).
- **iPhone:** Lister indlæser selv mere, når du når enden. Hvis iOS blokerer kameraet eller notifikationerne, siger appen det nu og fører til den rigtige indstilling i stedet for at vise et sort billede eller ingenting.
- **I takt:** Disse indstillinger rejser nu mellem Android og iPhone, også hvilke timer ranglisten tæller. Farver og design forbliver adskilt på hver enhed. Det, kun ét system tillader, bliver dér, for eksempel at Android-appen opdaterer sig selv.

## En Gem-knap i stedet for at ændre alt på én gang (3.1.6)

- **Gem-knap:** Indstillinger, der bygger den kørende liste op på ny (minutter pr. spil, mål, rækkefølge, udelukkelser og mere), venter nu, til du trykker på »Gem«. Når du gemmer, stoppes alle kørende spil og starter igen med de nye indstillinger. Den tid, de kørte, tæller.
- **Android og iPhone:** De samme indstillinger har den samme knap dér. Flere ændringer sendes samlet til pc'en.

## Sammenlign præstationer (3.2.6)

- **Også på Android og iPhone:** »Sammenlign præstationer« på appens statistikside og på hvert spils side: ranglisten, én ven og hver præstation i et spil med datoen. Du bestemmer på pc'en, hvilke telefoner der må se det (`remote_friend_achievements`): som ved timerne, alle, dem med »Styre«, kun administratortelefoner eller ingen. Det er krypteret undervejs, og telefonen gemmer intet af det.

## Hele telefonappen i realtid (3.7.1)

- **Det, der sker på pc'en, er på telefonen med det samme:** Hver side, der viser noget fra din pc, følger selv med, op til én gang i sekundet. Det gælder oversigten, listerne, statistikken, downloads og alle de andre. Hidtil spurgte hver side igen med få sekunders mellemrum.
- **Kun det, der har ændret sig, rejser:** Pc'en venter, til noget er anderledes, og sender så kun den del. Mens intet sker, sendes næsten intet.
- **Også gratis på farten:** Gennem din Cloudflare-postkasse holder appen nu én linje åben, mens du kigger på den. Cloudflare regner tyve beskeder på den som én forespørgsel. Pc'en tæller også med: Efter mange timer på én dag sender den sjældnere, hvert 5. og senere hvert 30. sekund, så den gratis grænse holder.
- **Sæt din postkasse op én gang til:** Den åbne linje kræver dens nye version. Pc'en siger det til dig, det tager et par klik, og ingen telefon skal parres igen. Indtil da spørger appen med få sekunders mellemrum på farten, som før.
- **Android og iPhone:** Begge apps kan det. I appens indstillinger tilbyder »Opdateringer i realtid« valgene »Altid«, »Kun ad den direkte vej« og »Fra«. Det er endnu ikke prøvet på en rigtig iPhone.

## En spilaften med dine Steam-venner (3.6.7)

- **På Android og iPhone:** de samme grupper, filtre og lodtrækning, også i demoen. Du bestemmer på pc'en, hvilke telefoner der må se det (`remote_night`): som ved timerne, alle, dem med »Styre«, kun administratortelefoner eller ingen. Navnene rejser krypteret, og telefonen gemmer intet af det.
- Navnene på dine venner, og hvilke spil de har, går så fra denne pc til telefonen, altid over den krypterede linje. Steam viser alligevel begge dele til alle, og telefonen gemmer intet af det.

## Sammenlign din spilletid med venner, også på telefonen (3.2.1)

- **Android og iPhone:** Sammenligningen med dine Steam-venner åbnes nu fra appens statistikside: din plads, hvem der er lige over og under dig, alle i rækkefølge, og hvert spil ved siden af den ven, der har spillet det mest. Alle timer eller de seneste to uger, med søgning.
- **Én ven:** Tryk på et navn for at se hvert spil, I begge ejer, side om side, dem alle eller kun dem, hvor en af jer er foran. »Læs igen« spørger Steam på ny, gennem pc'en.
- **Navne forbliver i dine hænder:** De går kun til parrede telefoner og kun over den krypterede linje, og telefonen gemmer intet af det. Hvilke telefoner der må se dem, indstilles på pc'en: alle, dem med »Styre«, kun administratortelefoner eller ingen (`remote_friends`).

## Begge tider på telefonen: for de spil, du har nu, og med alle gratispakker (3.7.2)

- **Halvleg, fortalt ærligt:** Mens Gratispakker kører, viser siden Spilletid på telefonen to tider, hver med sin procentdel, ens på Android og iPhone: indtil de spil, du har nu, er færdige, og indtil alt det, Gratispakker stadig bringer, er færdigt. Nedenunder står, hvor mange pakker der stadig er på vej, og hvornår det hele burde være færdigt. Browsersiden viser det også.
- **Ét skøn for alle:** Pc-appen, telefonerne og browsersiden regner nu med de samme tal. Hidtil vidste telefonerne ikke, at Gratispakker bliver ved med at tilføje spil, eller at præstationer tager pladser fra spilletiden.

## Steam-login med telefonen virker igen, med en advarsel, før det udløber (3.7.3)

- **Steam vil se det med egne øjne:** Steam-appen accepterer ikke længere et loginlink, som en anden app åbner, den insisterer på at scanne. Derfor viser pc'en nu QR-koden stort foran alt andet, og telefonappen fører til Steams scanner, både på Android og iPhone. Hvis Steam-appen er på en anden enhed, kan telefonen selv vise koden.
- **Advaret, før lyset går ud:** Hvis login ikke længere kan forny sig selv, for eksempel efter et nyt Windows, siger pc'en og telefonen det, mens det stadig virker, med de timer, der er tilbage. Hidtil stoppede det bare en dag senere. Begge dele kan slås fra.

## Spilletid bygges af blokke på sin egen side (3.1.7)

- **Blokke i stedet for en lang liste med indstillinger:** Hvad der kører, hvor længe og i hvilken rækkefølge, indstilles nu på selve siden Spilletid. En plan består af blokke, der kører efter hinanden, for eksempel: først betalte spil op til 36 til 384 timer, derefter hvert gratis spil op til 10 timer. Du kan have flere planer og skifte mellem dem.
- **Android og iPhone:** De samme blokke åbnes fra appens side Spilletid.

## Kortvagt (3.3.1)

- **Også på Android og iPhone:** Byttekortsiden siger, hvornår pc'en sidst kiggede, hvornår den kigger igen, og hvorfor den venter. Alle indstillinger er der også.

## Hold øje med og gem dine Workshop-mods (3.5.9)

- **På Android og iPhone:** den samme liste med søgning og filtre, også i demoen. Du kan starte et nyt kig eller en kopi derfra; filerne bliver altid på pc'en, og mapper sendes aldrig.
- Telefoner ser modsene med tilstand og størrelse, aldrig en mappe på denne pc. Kopier havner altid på pc'en. Skjulte spil forbliver skjult.

## Programmer, der starter og slutter sammen med dine spil (3.5.8)

- **På Android og iPhone:** Du ser, hvilke programmer der er åbne, og hvad der skete sidst, også i demoen, og kan slå hvert enkelt til eller fra. En telefon kan hverken tilføje eller starte et program, og den ser aldrig en fil eller mappe.
- Telefonen ser navnene på programmerne, om de er åbne, og hvad der skete sidst, aldrig en fil eller mappe. Telefoner, der må styre, kan slå et program til eller fra. De kan hverken tilføje eller starte et.

## Dine spil fra andre butikker, sammenlignet med Steam (3.5.6)

- **På Android og iPhone:** den samme liste med søgning og filtre, også i demoen. Mapper sendes aldrig, skjulte spil holdes ude, og du bestemmer, hvilke telefoner der må se det.
- Telefonen får navnene, butikkerne, om et spil er installeret, dine timer og sammenligningen med Steam. Den får aldrig en mappe. Skjulte spil holdes ude.

## Dine egne noter, bedømmelser og tilstande til hvert spil (3.5.5)

- **På Android og iPhone:** læs, skriv, bedøm og fastgør på sofaen, også i demoen. Hvis noten imens blev ændret på pc'en, overskrives intet; du får det i stedet at vide. Telefonen beholder ingen kopi, og du bestemmer, hvilke telefoner der må se noterne.
- Telefonen får alt, hvad du har skrevet, dine bedømmelser, tilstandene og dine timer, altid krypteret. Den gemmer intet af det. Telefoner, der må styre, kan også skrive. Skjulte spil holdes udenfor.

## Se de gemte spil i din Steam Cloud, og kopiér dem til din pc (3.5.3)

- **På Android og iPhone:** den samme liste med søgning og filter, også i demoen, og en knap, der får pc'en til at kopiere ét spil eller dem alle. Kopierne lander altid på pc'en, og telefonen ser ingen filnavne.
- Telefoner ser spillene med antal og størrelse på deres filer, aldrig filnavne eller indhold. Kopierne går altid til pc'en. Skjulte spil holdes udenfor.

## Hvor mange der spiller dine spil lige nu (3.5.2)

- **På Android og iPhone:** den samme liste med søgning og filter, også i demoen. Skjulte spil holdes ude.
- Telefonen får navnene på dine spil, hvor mange der spiller dem, og dine egne timer. Skjulte spil holdes udenfor.

## Se, ændr og få alle dine spils startparametre tilbage (3.5.0)

- **På Android og iPhone kun til læsning:** En startparameter kan starte et hvilket som helst program, så ingen telefon kan ændre en. Adgangskoder og nøgler i dem sværtes over, før pc'en sender dem.
- Kun til at læse: Startparametre kan starte ethvert program, så de ændres kun på pc'en. Adgangskoder og nøgler i dem er overstreget, skjulte spil holdes udenfor.

## Se, hvilke DLC'er dine spil mangler, og hvad de koster (3.4.9)

- **Også på Android og iPhone:** Siden »DLC'er til dine spil« i biblioteket viser de samme lister. Telefonen gemmer intet af det.
- Telefonen får navne og priser på de manglende DLC'er, og hvor mange DLC'er du har til hvert spil. Skjulte spil holdes udenfor.

## Se, hvilke af dine spil der ikke længere kan købes (3.4.7)

- **Også på Android og iPhone:** Siden »Ikke længere til salg« i biblioteket viser den samme liste. Telefonen gemmer intet af det.
- Telefonen får navnene på disse spil, hvor længe de har været væk, og dine timer i dem, efter ønske også dem på din ønskeliste. Skjulte spil holdes udenfor.

## Steams downloads på et øjeblik (3.4.6)

- **Også på Android og iPhone:** Siden »Steam-downloads« i biblioteket viser det samme. En telefon, der må styre, kan lade idlingen gøre plads eller fortsætte. Telefonen gemmer intet af det.
- Telefonen får navne og størrelser på det, Steam henter og har hentet, hastigheden, og om idlingen gør plads. Ingen mapper. En telefon, der må styre, kan lade idlingen gøre plads eller fortsætte.

## Arbejd dig gennem din skammens bunke (3.4.4)

- **Også på Android og iPhone:** Siden »Skammens bunke« i biblioteket viser de samme lister. En telefon, der må styre, kan også angive et spils tilstand. Telefonen gemmer intet af det.
- Telefonen får navnene på dine spil med deres tilstand, dine egne timer, gennemspilningstiden, og hvornår du sidst virkelig spillede. Den kan også sætte et spils tilstand.

## Et trofæskab med dine sjældneste præstationer (3.4.3)

- **Også på Android og iPhone:** Siden »Trofæskab« i biblioteket viser de samme lister og kontakten. Telefonen gemmer intet af det.
- Telefonen får navnene på dine sjældneste præstationer med deres spil, pointene og summerne. Skjulte spil holdes ude.

## En dagbog over det, du virkelig spillede (3.4.1)

- **Også på Android og iPhone:** Siden »Spildagbog« i biblioteket viser de samme lister. Telefonen beholder intet af det og kan ikke slette noget.
- Telefonen får, hvornår du spillede hvilket spil og hvor længe, og de rigtige timer i dit bibliotek. Intet kan ændres eller slettes fra telefonen.

## Hvilke spil der kan ryge, når et drev er fuldt (3.4.0)

- **Også på Android og iPhone:** Siden »Skaf plads« i biblioteket viser hvert drev og den samme liste. Telefoner, der må styre pc'en, kan beskytte et spil. Intet kan afinstalleres fra telefonen.
- Telefonen får hvert drevs korte navn, dets ledige plads samt hvert spils navn, størrelse, egne timer, seneste spil og alderen på sikkerhedskopien af de gemte spil. Ingen mapper. Intet kan afinstalleres fra telefonen.

## Skærmbilleder kopieres af sig selv til din egen mappe (3.3.8)

- **Også på Android og iPhone:** Siden »Skærmbilleder« i biblioteket viser, hvor mange billeder hvert spil har, og hvor mange der har en kopi. Telefoner, der må styre pc'en, kan få nye kopieret. Små forhåndsvisninger på telefonen er slået fra, indtil du tillader dem på pc'en, fordi skærmbilleder kan vise chats eller navne.
- Kun spillenes navne, tal, datoer og størrelser går til de telefoner. En telefon, der må styre, kan også få nye billeder kopieret.
- Slået fra, til du slår det til, fordi skærmbilleder kan vise chats eller navne. Kun Steams lille forhåndsvisning sendes, cirka 200 pixels bred, over den krypterede linje, og kun når du åbner et spil i appen. Telefonen gemmer den ikke.

## Steam-tjekket opdager, når Steam ændrer noget (3.3.7)

- **Også på Android og iPhone:** Siden »Steam-tjek« i biblioteket viser hver linje, med det først, der trænger til et blik. Telefoner, der må styre pc'en, kan starte et tjek. På pc'en vælger du, hvilke telefoner der ser det.
- Siden viser kun, hvilke svar der er som forventet, aldrig hvad der står i dem.

## Dit Steam-niveau og den billigste vej op (3.3.5)

- **Også på Android og iPhone:** Siden »Steam-niveau« i biblioteket viser niveau, mål og liste. Telefoner, der må styre pc'en, kan få den til at spørge Steam igen og lede efter billigere sæt. På pc'en vælger du, hvilke telefoner der ser det.
- Dit niveau, dine XP og emblemerne på den billigste vej går til de telefoner. En telefon, der må styre, kan også få pc'en til at spørge Steam igen.

## Gemte spil sikkerhedskopieres af sig selv (3.3.4)

- **Også på Android og iPhone:** Siden »Gemte spil« i biblioteket viser, hvilke spil der har sikkerhedskopier, hvornår de er fra, og hvor store de er. Telefoner, der må styre pc'en, kan starte en sikkerhedskopiering dér. Ingen fil kommer nogensinde til telefonen, og sikkerhedskopier lægges kun tilbage på pc'en.
- Kun spillenes navne og sikkerhedskopiernes dato og størrelse går til de telefoner, aldrig en fil. En telefon, der må styre, kan også starte en sikkerhedskopiering.

## Ønskepriser til din ønskeliste (3.3.3)

- **Også på Android og iPhone:** Siden »Ønskeliste og tilbudsalarm« i biblioteket viser priser, laveste priser, og hvornår et tilbud slutter, med søgning og filtre. Telefoner, der må styre pc'en, kan angive ønskepriser dér. På pc'en vælger du, hvilke telefoner der ser listen, og telefonen beholder intet.
- Listen, dens priser og dine ønsker går så fra denne pc til de telefoner, kun over den krypterede linje. At ændre et ønske kræver en telefon, der må styre.

## Køb manglende kort (3.2.7)

- **Også på Android og iPhone:** »Køb manglende kort« i statistikken og på siden med byttekort. Pc'en regner, telefonen åbner Steams side i sin browser, hvor du skal være logget på.
- Tjek priserne hos Steam, og tryk på knappen der. Steam afgiver købsordrer og kræver penge nok i din Steam-tegnebog. Kort, du køber, kan ikke sælges eller byttes i en uge. Købsordrer, der stadig er åbne, medregnes ikke her.
- **Alle, ikke kun de første ti:** pc’en læser nu lidt efter lidt priserne på alle sæt, der passer, uanset om telefonen er åben. Den spørger langsomt nok til Steam, så en lang liste tager nogle timer. Efter en genstart fortsætter den, hvor den slap. (3.9.8)
- **En gammel pris bliver stående med dato:** før forsvandt den efter seks timer og blev til „pris ukendt“ igen. Kurven fyldes stadig aldrig efter gamle priser; pc’en spørger først Steam igen. (3.9.8)
- **Du kan se, hvor langt den er:** pc og telefon viser for eksempel „120 af 507“ og siger, hvorfor en pris stadig mangler. (3.9.8)
- **Først det, der er påbegyndt:** listen viser nu kun, hvad der mangler til det næste emblem i hvert sæt, så 22 kort pr. sæt bliver til en håndfuld. Beregningen op til det valgte emblemniveau er ét tryk væk. (4.0.1)
- **Sortér, som du vil:** færrest manglende kort, billigst, mest spillet eller efter navn, nu også på telefonen. (4.0.1)
- **Hvad det giver:** siden siger, hvor mange emblemer og cirka hvor mange penge det næste Steam-niveau kræver, og hvor mange XP alle åbne sæt giver tilsammen. Komplette sæt og kort, der stadig kan falde gratis, tælles for sig. (4.0.1)

## Usynlig for venner (3.2.9)

- **Også på Android og iPhone:** Siderne for spilletid og præstationer viser, om du er skjult, og »Vis mig nu« eller »Skjul mig igen« ændrer det for denne kørsel. Alle indstillinger er også på telefonen.
- Mens spil idler, viser Steam dig som offline for dine venner. Bagefter kommer din gamle status tilbage. Det ændrer intet ved din profil: Timerne og de senest spillede spil er stadig synlige dér, alt efter dine privatlivsindstillinger.

## Betalte priser (3.3.0)

- **Også på Android og iPhone:** Siden »Betalte priser« i biblioteket viser beløb, køb og frister, med søgning og filtre. Kun administratortelefoner ser den, medmindre du vælger andet på pc'en, og telefonen beholder intet.
- Hvad du har købt, og hvad det kostede, sendes så fra denne pc til de telefoner, kun over den krypterede forbindelse. Ingen betalingsdata læses eller sendes.

## Sælg hele lageret i dit eget tempo (3.2.5)

- **Android og iPhone:** Mens pc'en sælger, viser startsiden det samme med pause, stop og tempo. Telefonen starter aldrig et salg og bekræfter aldrig et.
- **Så Steam Guard kan følge med:** Hvis du vil, kan du holde en længere pause efter et antal genstande, vente, mens for mange annoncer stadig er ubekræftede, og vælge rækkefølgen (som på listen, dyreste eller billigste først, spil for spil). Bekræftelsen er fortsat din, i Steam-appen.

## Skjul enkelte spil i hver liste (3.2.2)

- **Android og iPhone:** Tryk på et spil, derefter på »Skjul spil«. Siden *Lister* viser, hvor mange der er skjult, og henter et eller alle tilbage.
- **Det kører videre:** Et skjult spil idler stadig og tæller stadig med i de samlede tal. Det er forskellen til udelukkelseslisten, som stopper et spil, men bliver ved med at vise det.

## Android-app: prøv den uden en pc (2.9.0)

- **Demo:** *Prøv demoen* på den tomme startside (eller nederst i appindstillingerne) åbner en opdigtet pc med opdigtede spil. Hver side kan åbnes og bruges, intet sendes. iPhone-appen har haft det et stykke tid.
- **Hvad appen gør, på ét sted:** Nederst i appindstillingerne finder du nu, hvad appen er til, hvad Steams regler siger om den, privatlivspolitikken og kildekoden.
- **Klar til Google Play:** Hver udgivelse indeholder nu også filen til butikken (`Google-Play.aab`). Appen i den har ingen egen opdatering, fordi Google Play klarer det dér. Appen fra GitHub opdaterer fortsat sig selv.
- **I demoen ser du kun demoen:** Mens den er åben, handler notifikationerne, den faste besked, flisen og widgetsene kun om den opdigtede pc. Din rigtige pc idler videre, men telefonen melder ikke om den. Når du forlader demoen, er den tilbage af sig selv, og tiden i demoen tæller ikke som en afbrydelse. Hvis du lader demoen stå åben og lægger telefonen væk, melder din pc sig igen efter cirka en time. (2.9.9)
- **Android: »Fremskridt live« slukkes med det samme:** Fremskridtet i statuslinjen blev før stående i op til fire minutter, efter at du slog det fra, fordi telefonen stadig ventede på et svar fra pc'en. Nu forsvinder det med det samme og bliver væk, også når notifikationerne slås fra og til igen. Den lille tavse besked hører til »Meld med det samme«; Android kræver den, mens linjen er åben. (2.9.9)

## Administrer telefoner: hver telefon med sin egen nøgle og egne rettigheder (2.5.7)

- **Hver telefon for sig:** *Indstillinger → Telefonfjernbetjening* viser alle parrede telefoner med navn, enhed, hvornår de sidst blev set, og ad hvilken vej. Hver enkelt kan omdøbes og logges af alene, de andre forbliver parret.
- **Rettigheder:** Kun kigge, Styre eller Administrator for hver telefon. Kun en administratortelefon må administrere de andre. Pc'en tjekker rettighederne ved hver eneste forespørgsel; appen skjuler blot det, der ikke er tilladt.
- **Logget af betyder ude, også på farten:** Hver telefon har nu sin egen nøgle til pc'en og til Cloudflare-postkassen. Hidtil lukkede en ny kode ikke postkassen for gamle telefoner. Pc'en beder dig sætte en ældre postkasse op én gang til; telefonerne mærker intet til det.
- **Ingen ny parring:** Telefoner, der allerede er parret, fortsætter som før og henter selv deres nøgle med den nye app. En telefon, der er logget af, siger det venligt og tilbyder at parre igen.
- **Også uden vindue:** `steam-idle phones` gør det samme på kommandolinjen, og en administratortelefon gør det i telefonappen.

## Programmets indstillinger på telefonen (2.9.8)

- **Næsten hver kontakt, hvert tal og hvert valg i pc-programmet er nu på telefonen:** under *Indstillinger → Programindstillinger*, med de samme sider som i vinduet. Det, du ændrer, gælder på pc'en med det samme, derhjemme og på farten.
- **Find i stedet for at rulle:** Én søgning går gennem alle sider. Hver indstilling viser, hvad den gør, og hvad der anbefales, og ét tryk henter anbefalingen tilbage.
- **Du bestemmer, hvem der må:** Telefoner med »Kun kigge« kigger bare. *Telefoner med »Styre« må ændre programmets indstillinger* kan slås fra. Sider om adgang, logins og andre tjenester kræver altid en administratortelefon.
- **Stadig kun på pc'en:** tabeller, logins, knapper, designet og nogle få ting, der kunne låse dig ude. Adgangskoder og nøgler rejser aldrig, telefonen ser kun, om der er gemt en. Mere følger skridt for skridt.

## Denne enheds navn (2.7.3)

- **Slut med den navnløse »iPhone«:** Pc'en viser nu selv den præcise model, for eksempel »iPhone 17 Pro«. Telefoner, der allerede er parret, melder det, næste gang de når pc'en, ingen skal parre igen.
- **Navnet fra iPhone-indstillingerne:** Apple skjuler det for apps. Appen Genveje må læse det og give det videre: *Indstillinger → Denne enheds navn* i telefonappen viser de fire trin. Med en automatisering holder det sig selv opdateret.
- **Eller dit eget navn:** Samme sted kan du skrive et eller altid vise modellen. Et navn givet på pc'en går forud.

### Android-telefoner viser deres model (2.8.7)

- **»Galaxy S24 Ultra« i stedet for »SM-S928B«:** I listen over telefoner vises en Android-telefon nu af sig selv under det modelnavn, den sælges som. Appen har mere end 12.000 telefoner og tablets med fra Googles offentlige enhedsliste, intet slås op online.
- **Du bestemmer:** *Appindstillinger → Denne enheds navn* tilbyder modellen (anbefales), navnet fra Android-indstillingerne eller et, du selv finder på. Et navn givet på pc'en går forud.
- **Producenten foran, hvis du vil:** En ny kontakt gør »Pixel 8« til »Google Pixel 8« og »iPhone 17 Pro« til »Apple iPhone 17 Pro«. Den findes på Android og på iPhone og er slået fra i starten.
- **Ingen ny parring:** Telefoner, der allerede er parret, melder det, næste gang de når pc'en. Fra nu af melder de også et nyt navn eller en ny Android-version.
- **iPhone: producentkontakten er synlig:** »Vis producenten før modellen« er nu direkte i *Appindstillinger*, ikke kun bag »Denne enheds navn«. Når din telefon går under sit eget navn, siger kontakten, at den ikke ændrer noget lige nu. Det siger Android også. (2.9.3)

## Messenger mellem pc og telefoner, end-to-end-krypteret (2.5.8)

- **Skriv til hinanden:** Den nye side *Messenger* sender beskeder fra pc'en til en telefon og tilbage. Med flere telefoner er der enkeltchats og grupper, også fra telefon til telefon. Derhjemme over wi-fi, på farten over din egen Cloudflare-postkasse.
- **End-to-end-krypteret:** Den afsendende enhed forsegler hver besked, og kun de modtagende kan åbne den. Hverken Cloudflare eller, mellem to telefoner, pc'en i midten kan læse den. Gamle nøgler smides jævnligt ud, og en telefon, der er logget af, får ingen nye beskeder.
- **Tophemmeligt:** Dæk beskeder til, indtil nogen trykker på dem, lad dem destruere sig selv efter læsning, sammenlign et sikkerhedsnummer på 60 cifre, eller destruér alt med én knap.
- **Du bestemmer:** hvad en notifikation røber, om andre ser, at du har læst noget, hvor længe beskeder bliver, og hvor ofte nøglerne skifter. I appen siger »Hvad der er beskyttet«, hvad der er sikkert, og hvad der ikke er.

**Hvad der er beskyttet**

- Hver besked forsegles på den afsendende enhed og åbnes kun på de modtagende (HPKE med X25519 og AES-256, signeret med Ed25519). Hverken Cloudflare eller, mellem to telefoner, pc'en i midten kan læse den.
- Pc'en ser, hvem der skriver til hvem og hvornår, og cirka hvor meget. Cloudflare ser kun, at der passerer noget.
- Brevnøgler udskiftes regelmæssigt og smides væk. Det, som nogen optager i dag, kan ikke længere åbnes et par uger senere, heller ikke med en stjålet enhed.
- Ikke beskyttet: en ulåst eller inficeret enhed, skærmbilleder, nogen, der kigger dig over skulderen. Indtil du sammenligner sikkerhedsnummeret, tages den første nøgle på tillid. Fremtidige kvantecomputere kunne åbne optagede breve.
- Med samme indstillinger på alle enheder fortæller de enheder, der er med, hinanden deres indstillinger, forseglet som enhver besked. Ingen er med uden et ja på selve enheden. Den, der er med, kan også ændre indstillinger for de andre, for eksempel hvornår gamle beskeder slettes.
- Ingen ekstern ekspert har kontrolleret denne messenger. Til rigtige affyringskoder bedes du fortsat bruge den røde telefon.

**Messenger: de samme indstillinger på alle enheder (2.9.5)**

- **Én kontakt, og alle enheder er enige:** Slå »Samme indstillinger på alle enheder« til i messengerens indstillinger. Ændr noget på én enhed, for eksempel hvor længe beskeder bliver, så ændres det på pc'en og på hver telefon, der er med, både i chats mellem to og i grupper.
- **Spurgt én gang, så aldrig igen:** Hver anden enhed viser spørgsmålet én gang, og intet ændres dér, før du siger ja. Derefter kører det af sig selv, også på farten. En enhed, der var slukket, indhenter det, næste gang den er online.
- **Også grupper:** Du kan omdøbe en gruppe og ændre, hvem der er i den, fra hver enhed, der er med, ikke kun fra den, der oprettede den.
- **Du bestemmer, hvad der deles:** Under »Det, denne enhed deler med de andre« kan hver enhed beholde enkelte indstillinger for sig selv eller når som helst melde sig ud igen. Indstillingerne rejser forseglet som hver besked. Alle enheder skal have denne version.

**De samme indstillinger på alle enheder, ikke kun i messengeren (2.9.7)**

- **Én ændring, og den gælder overalt:** »Samme indstillinger på alle enheder« har nu sin egen side i pc'ens og telefonernes indstillinger. Ud over messengeren dækker den, hvad du får besked om, loggen, pinget, ændringsloggen, opdateringer, vejen til pc'en og mere. Pc'en er med for de indstillinger, den har til fælles med telefonerne.
- **Det, der bliver på hver enhed:** Design, farver, tekststørrelser, logins, nøgler og mapper deles aldrig. Under »Delt fra de øvrige indstillinger« kan hver enhed også udelade hele emner.
- **Allerede slået til?** Så spørger hver enhed én gang til, om de øvrige indstillinger må være med. Indtil du siger ja, deles kun messengeren. Alle enheder skal have denne version.

## iPhone-app med Liquid Glass (1.4.2)

- Siden 1.4.2 er iPhone-appen native (SwiftUI). På **iOS 26** tegnes den i Apples *Liquid Glass*; på iOS 17–18 i matteret glas. Installér `…-iOS-unsigned.ipa` med Sideloadly som før – dine parrede pc'er bliver.
- **Indstillinger → Design** vælger udseendet (automatisk, Liquid Glass, matteret glas, ensfarvede kort), klart eller almindeligt glas, accentfarve, baggrund (nordlys, farveforløb, spilcover, ensfarvet), mørk/lys og vibration. **Avanceret** folder hjørneradius, afstand, morphing, fanelinje og statuslinje (iOS 26), covers, ring eller bjælke, opdateringsinterval, logstørrelse og *spørg, før der stoppes* ud. Anbefalede værdier er mærket.
- App-ikonet følger hjemmeskærmen: lyst, mørkt, tonet og på iOS 26 klart eller tonet glas. iPhones ældre end iOS 17 kan bruge den klassiske Flutter-udgave (`…-iOS-Flutter-classic.ipa` i All-Files-ZIP'en til v2.4.9, den sidste).

## iPhone-app med hver detalje og et nyt design (2.0.5)

- **Hvert kort åbner:** Spilletid, præstationer, Gratispakker, bibliotek, samlede timer, snubletråd og Steam-begivenheder har nu hver deres egen side. Det har hvert spil også, med pris, gennemspilningstid, ProtonDB og dets præstationer. Hemmelige forbliver dækket til, indtil du trykker på dem. Android-appen har de samme sider.
- **Nyt look til iOS 27:** Covere fyldes med farve nedefra, til målet er nået, store tal siger på et øjeblik, hvad der foregår, og kort og knapper er Liquid Glass. Ældre iPhones fra iOS 17 får matteret glas.
- **Også uden for appen:** Live Activity på låseskærmen og i Dynamic Island, widgets, kontakter i Kontrolcenter, Siri og Genveje samt vibration. Alt kan slås fra eller tilpasses i indstillingerne.
- **Ærlig bemærkning:** Installeret med Sideloadly viser widgetsene sandsynligvis kun et tip i stedet for tal, fordi den usignerede fil mangler Apples tilladelse til en fælles mappe. Hidtil har ekstrafunktionerne kun kørt i Apples simulator, ikke på en rigtig iPhone.

## iPhone-app: navn, demo og AltStore (2.0.6)

- **Nyt navn på iPhone:** Appen hedder nu *Idle Remote*. Den er ikke et officielt produkt fra Valve. Pc-programmet og Android-appen beholder deres navne, og dine parrede pc'er bliver.
- **Prøv den uden en pc:** *Prøv demoen* på startskærmen eller under *Om* åbner hver side med en opdigtet pc og opdigtede spil. Et banner siger det, intet går til Steam, og ét sekund tæller som ét minut.
- **TestFlight og AltStore PAL er forberedt, men ikke åbne endnu.** De kræver en betalt Apple-konto og Apples kontrol af hver version. Indtil da installerer du med Sideloadly som før. AltStore PAL findes kun i EU, Japan og Brasilien.

## Notifikationer direkte fra telefonappen (2.3.7)

- **Android: med det samme, uden en ekstra app:** Telefonappen holder sin egen linje til pc'en, derhjemme direkte og på farten gennem din egen postkasse. Android viser en lille tavs besked for den, som du kan skjule. Du vælger, hvad der meldes.
- **iPhone: forberedt, ikke færdigt:** Rigtig push kræver en betalt Apple-udviklerkonto og en nøgle i din egen Cloudflare-postkasse. Indtil da bestemmer iOS, hvornår appen må kigge, så en besked kan komme for sent.
- **Testknap:** på pc'en og i telefonappen. Appen ntfy er stadig en anden vej, men er ikke længere nødvendig.
- **Hvis du bruger postkassen:** Sæt den op én gang til på pc'en, så kommer beskeder med det samme også på farten. Telefonerne forbliver parret.

**Mobilappen fortæller om nye versioner (4.0.2)**

- **Din telefon siger til, når der er en ny version:** beskeden nævner versionen og fortæller på én linje, hvad der er nyt, på appens sprog. Et tryk åbner ændringsloggen.
- **Ingen ny strøm af beskeder:** den første version meldes med det samme, og alt, der følger inden for seks timer, kommer samlet i én besked. Én gang om dagen eller hver for sig er også muligt, eller slet ikke.
- **Android og iPhone:** begge apps kan det. Uden Apples push bestemmer iOS, hvornår en iPhone må kigge, så dér kan beskeden komme flere timer senere. Det siger appen lige ved kontakten.
- **Din pc finder versionen:** skrivebordsappen giver den videre, så snart filerne er klar, også hvis den lige har opdateret sig selv. Derfor skal søgningen efter opdateringer være slået til dér.

**Notifikationer: én besked i stedet for 29 og mere ordnede indstillinger (2.9.6)**

- **Én besked i stedet for 29:** Nye gratispakker og færdige spil samles og kommer sammen, for eksempel »29 nye gratispakker er her 💸«, med de første navne nedenunder. Pakker, som programmet selv tilføjer, så snart de dukker op, tælles nu også med.
- **Først hvad, så hvornår:** Telefonappens notifikationsside spørger nu i denne rækkefølge, hvad du vil høre om og hvornår: så snart der er ro, med et fast interval, én gang om dagen eller med det samme. »Hvornår« gælder for alle denne pc's telefoner og kan ændres på telefonen og på pc'en.
- **For venner af spam:** Hver pakke som sin egen besked findes stadig, som »Med det samme, hver eneste (mange beskeder)«. Det er bare ikke længere standarden.
- **ntfy er rykket bagud:** Den ekstra app er foldet sammen og forklaret bedre. På Android har ingen brug for den, telefonappen melder selv. Den hjælper kun på iPhone, hvis beskeder skal komme med det samme.

## Push til telefonen (1.8.8)

Når telefonen, også når telefonappen er lukket, eller du ikke er hjemme. Den gratis app ntfy viser beskederne. De går gennem dens server, som kan læse dem og ser denne pc's internetadresse.

1. Installér den gratis app ntfy på telefonen (App Store eller Google Play).
2. Tryk på + dér, og skriv kanalnavnet herunder.
3. Send en test.

- **Sådan virker det:** Apple tillader ikke push til apps, der er installeret med Sideloadly, så gratisappen *ntfy* (iPhone og Android) modtager beskederne. Slå det til, indtast den private kanal i ntfy én gang, og send en test.
- **Alarm, når pc'en bliver tavs:** Hvis pc'en fryser eller mister strøm eller internet, ringer telefonen efter 30 minutter (kan indstilles). Alarmen ligger klar på serveren, og pc'en bliver ved med at skubbe den, så længe den lever.
- **Også fra telefonen:** Telefonappene har et nyt afsnit, der slår push til, viser og kopierer kanalen og sender en test.
- **Du bestemmer:** slået fra som standard, fordi beskederne går gennem ntfy-serveren. Hvad der meldes, stilletid, samling, vigtighed, en daglig grænse, en egen server og mere kan indstilles, også i servertilstanden uden vindue.
- ntfy.sh tillader et begrænset antal beskeder pr. internetadresse og dag. Bag en VPN deler du dem med fremmede. Med en gratis ntfy-konto og dens token har du din egen kvote.

## Godmorgenrapport (1.9.6)

En kort besked hver morgen: hvor mange timer der er kommet til siden sidste rapport, nye gratis spil, præstationer og fejl. Det, der sendes til din telefon gennem en fremmed push-server, indeholder kun tal, medmindre du tillader spilnavne dér.

- **Hver morgen på din telefon:** hvor mange timer der er kommet til siden den seneste rapport og for hvilke spil, nye gratis spil, præstationer, fejl, og hvad der kører lige nu. Rapporten kommer i telefonappen og også gennem ntfy, hvis push-beskeder er slået til.
- **Intet tælles to gange:** Programmet husker et billede af dit bibliotek og sammenligner det næste morgen. Stop, pauser og opdateringer imellem ændrer intet.
- **Kun lidt forlader dit hjem:** Det, der går gennem ntfy-serveren, indeholder kun tal. Navne på spil kommer kun dertil, hvis du selv slår det til.
- **Du bestemmer:** klokkeslæt og dage, hvad der er i den, hvor mange navne, hvor sent den stadig må komme, når pc'en var slukket, ingen besked, når intet er sket. En knap viser rapporten når som helst.

## Steam-login med telefonen (2.0.3)

Når Gratispakker har brug for et nyt login, starter ét tryk i telefonappen det. Pc'en viser en QR-kode, du scanner den med den officielle Steam-app og godkender dér. Ingen adgangskode går gennem dette program. Kræver den krypterede telefonfjernbetjening.

- **Start på telefonen, scan ved pc'en:** Når Steam-loginet er udløbet, viser telefonappen, hvilken pc der spørger. Ét tryk, og den pc viser en QR-kode, du scanner og godkender den i den officielle Steam-app, og Gratispakker fortsætter, hvor det stoppede.
- **Din adgangskode bliver hos Steam:** Den passerer aldrig gennem dette program. Linket rejser kun over den krypterede forbindelse til din telefon, aldrig gennem ntfy og aldrig ind i loggen. Godkend kun, når du selv lige har trykket.
- **Fornyer sig selv:** Pc'en gemmer det godkendte login krypteret med AES-256 og fornyer det uden en browser. Det kan du slå fra, og du kan også indstille beskeden til telefonen, ventetiden og det navn, Steam viser.
- **Ærlig bemærkning:** At bede Steam om linket er afprøvet på rigtigt. Alt efter godkendelsen er hidtil kun afprøvet med et simuleret Steam.

## Steam Deck (1.9.2)

Et plugin til [Decky Loader](https://decky.xyz/) viser idle-status i spiltilstand. Deck'et ser kun på og giver kommandoer; selve idlingen sker stadig på pc'en.

1. **Hent Decky:** Installér Decky Loader i skrivebordstilstand, hvis du ikke har det endnu.
2. **Hent pluginet:** Stadig i skrivebordstilstand downloader du `SteamIdleAutomation-vX.Y.Z-Steam-Deck.zip` fra udgivelsen. Pak den ikke ud.
3. **Installér:** Tilbage i spiltilstand trykker du på knappen **…** → Decky (stikikonet) → tandhjulet. Slå *Developer mode* til under *General*, og vælg så *Developer → Install Plugin from ZIP File → Browse*.
4. **Par:** Slå telefonfjernbetjeningen til på pc'en. Vælg *Søg i hjemmenetværket* i pluginet, eller skriv adressen, sammenlign fingeraftrykket med det på pc'en, og skriv koden på 8 tegn.

- **Viser:** spilletid, præstationer og Gratispakker med fremskridt og resttid, de spil, der kører nu, og hvorfor noget er på pause. En prik på ikonet viser det på ét blik: grøn = kører, gul = venter, grå = fra, rød = pc'en kan ikke nås.
- **Beskeder:** mål nået, alt færdigt, pakker tilføjet, stoppet; flere under *Indstillinger*, yderligere valgmuligheder under *Avanceret*.
- **Sikkerhed:** samme kryptering, certifikatkontrol og engangskoder som telefonappen. Parringen gemmes på Deck'et i en fil, som kun Deck'ets bruger kan læse; selve filen er ikke krypteret. *Ny kode* eller en ny adgangskode på pc'en låser et tabt Deck ude.
- **Opdateringer:** Decky opdaterer ikke plugins fra en ZIP-fil af sig selv. Installér den nye ZIP på samme måde; din parring bliver.
- **Ærlig bemærkning:** Hidtil afprøvet uden et rigtigt Steam Deck. Controllerens fokus, skærmtastaturet og standby er de mest sandsynlige steder for overraskelser.

## På farten

### Telefonfjernbetjening på farten (uden VPN) (2.1.6)

Nå denne pc hvor som helst fra. Telefon og pc mødes ved en postkasse i din egen gratis Cloudflare-konto. Cloudflare bærer kun forseglede breve: De er krypteret, og kun denne pc og dine parrede telefoner har nøglen.

1. Opret en gratis konto hos Cloudflare (eller brug den, du har).
2. Åbn tokensiden. Alt er allerede udfyldt: »Continue to summary«, så »Create Token«, og kopiér det.
3. Indsæt det her, og sæt op. Programmet bruger tokenet én gang og gemmer det ikke.
4. Par så din telefon med QR-koden. Én gang er nok, til derhjemme og på farten.

- **Nå din pc hvor som helst fra:** Telefon og pc mødes ved en lille postkasse på din egen gratis Cloudflare-konto. Sæt den op én gang med et par klik i Indstillinger, gruppen Telefonfjernbetjening. Telefonappene lærer selv vejen, næste gang du åbner dem derhjemme, uden en ny QR-kode. Derhjemme taler de fortsat direkte med pc'en.
- **Ingen læser med:** Hver besked forsegles med AES-256, før den forlader pc'en eller telefonen. Cloudflare bærer kun lukkede kuverter. Ingen port åbnes i din router, og du bestemmer, om telefonen på farten må styre, logge på Steam og se loggen eller kun kigge.
- **Afprøvet på en rigtig iPhone:** Vejen gennem Cloudflare virker på mobildata, selv med pc og telefon i hver deres VPN (Proton VPN). En VPN må gerne være slået til, på begge enheder.
- **Ét kort i stedet for to:** Wi-fi derhjemme og Cloudflare på farten står nu sammen, med enklere forklaringer. Når postkassen er sat op, forsvinder dens opsætningstrin.
- **Adressen bliver:** Adressen i QR-koden huskes. En anden bruges først, når du bekræfter den. Telefoner, der allerede er parret, er ikke berørt.
- **Hvilken vej bruger den?** Kortet viser, om din telefon er forbundet via wi-fi, Tailscale eller Cloudflare lige nu, eller hvornår den sidst var der. I alle tre pc-vinduer.
- Normalt lader du dette være, som det er. En anden adresse er kun nødvendig til Tailscale eller et ekstra netværk, og programmet spørger, før den ændres. Cloudflare er ikke på listen, fordi telefonen selv finder den vej. (2.2.3)

### Par en telefon hvor som helst fra (2.7.2)

- **Intet hjemmenetværk nødvendigt:** *Indstillinger → Telefonfjernbetjening → Derhjemme og på farten* viser en QR-kode. Scan den med telefonappen, over mobildata, på et andet wi-fi eller med en VPN slået til. Indtil nu skulle en telefon være på samme wi-fi én gang.
- **En invitation, ikke en hovednøgle:** QR-koden lukker én telefon ind, i 10 minutter, og kan ikke andet. Begge tal kan indstilles. Den fælles parringskode er ikke i den. Telefonen får med det samme sin egen nøgle, så du kan give den rettigheder og logge den af som enhver anden.
- **VPN'en nævnes ved navn:** Når pc'en ikke svarer, og en VPN er slået til, siger telefonappen det nu og fortæller, hvad der hjælper, i stedet for kun »kan ikke nås«.
- **Hvad det kræver:** postkassen på din egen Cloudflare-konto. Pc'en siger til, hvis din er for gammel og skal sættes op én gang til.

### En telefon kan tage en anden telefon med (2.8.8)

- **Ingen behøver at være ved pc'en:** En telefon, der er administrator, viser en QR-kode under *Administrer telefoner → Par en telefon mere*. Den anden telefon scanner den, eller du sender den som link. Det virker overalt, gennem din egen Cloudflare-postkasse.
- **Du bestemmer, hvad den nye må:** kun kigge eller styre, hvor længe QR-koden gælder, og hvor mange telefoner den lukker ind. Den gør aldrig nogen til administrator; det gør du bagefter i listen. Hvis den inviterende telefon mister sine administratorrettigheder, er dens QR-kode ugyldig med det samme.
- **Hvad det kræver:** denne version på pc'en og på administratortelefonen, samt postkassen. Den nye telefon skal have version 2.7.2 eller nyere.

### Telefonliste: Hvor gammel er Androids sikkerhedsopdatering? (2.9.4)

- **En Android-telefons rigtige alder:** Pixel-telefoner siger altid bare »Android 17«, også efter store opdateringer. Listen over parrede telefoner på pc'en viser nu også datoen for sikkerhedsopdateringen. Telefonappen sender den kun til din pc, og igen efter hver opdatering.
- **Forsinkede telefoner skiller sig ud:** Hvis opdateringen er mere end 90 dage gammel, vises et ⚠ ved siden af den. Du kan indstille antallet af dage (»Markér sikkerhedsopdateringer, der er ældre end så mange dage«) eller slå datoen fra (»Vis datoen for sikkerhedsopdateringen på Android-telefoner«), begge under *Telefonfjernbetjening → Avanceret*. Appen på telefonen skal også have denne version.

### Den anden vej: Tailscale (VPN)

Installér [Tailscale](https://tailscale.com/) på pc og telefon, og brug adressen mærket *Tailscale* (100.x.x.x). Åbn ikke en port i din router.

**Proton VPN & co. hjælper ikke her:** De fører din telefon til internettet, ikke til dine egne enheder, og Android kører kun én VPN ad gangen. Tailscale (gratis til privat brug) forbinder dine egne enheder direkte og krypteret.

Udviklere: API'et er beskrevet i [`docs/REMOTE_API.md`](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/REMOTE_API.md).

## En lille fest, når din samlede spilletid når et mål, på pc'en og på telefonen (3.0.7)

- **20.000 timer sker kun én gang:** Når din samlede spilletid når et mål, siger pc'en og telefonappen det. Hvert mål fejres præcis én gang, også efter en genstart. Hvis du passerede det op til 7 dage før denne opdatering, indhentes festen.
- **Den er ikke i vejen:** en lille seddel med knappen »Vis billede«, ikke mere. Den venter, mens du selv spiller, og om natten til morgenen.
- **Et billede til at dele:** dine timer, dagene uden pause, datoen og antallet af spil, bredt, kvadratisk eller højt. På pc'en gemmer eller kopierer du det, på telefonen deler du det. Det bliver på din enhed, til du gør det. Alle nåede mål opbevares under *Nåede mål*.
