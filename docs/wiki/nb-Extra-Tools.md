# Ekstra verktøy

I tillegg til idling har programmet med seg en liten verktøykasse. Det meste ligger under **⚙ Innstillinger** eller på fanen **🎁 Gratispakker**.

## 🃏 Samlekort (0.7.1)
Idler spill som fortsatt har kort å gi, og kontrollerer merkesiden din hvert 20. minutt (`cards_check_minutes`). 4 spill samtidig som standard (`cards_parallel`). Trenger innloggingen for Gratispakker.

1.6.1: **Samle kort i din rekkefølge:** sju rekkefølger (færrest kort igjen, minst spilt, tilfeldig …) og en valgfri oppvarming som først kjører mange spill side om side til kortene deres kan falle.

### Alle åpne samlekort i én omgang, med en melding når et kort har kommet (3.0.4)

- **Det ene etter det andre:** knappen «Samlekort» ved siden av spilletidslisten går gjennom alle spill som fortsatt har kort. Spill under 3 timer varmes opp sammen først, så kjører hvert alene til sitt siste kort, lukkes, og det neste starter. Med flere spill samtidig gir Steam nesten ingen kort.
- **Du ser når et kort er der:** hvert spill viser hvor mange kort som er igjen, og omtrent når det neste kommer. En liste tar vare på det som er kommet, med navn og tid, og telefonen din får en melding: for hvert kort, for hvert ferdige spill, bare til slutt, eller aldri. Telefonappen har en side for det som også starter og stopper runden.
- **Spilletid og prestasjoner venter imens** og fortsetter så av seg selv, så de samler ingen timer i den tiden. Vil du ikke det, slår du av «Sett Spilletid og Prestasjoner på pause imens»; da kommer kortene langsommere.
- **Dine egne tall blir:** hadde du endret antall spill eller oppvarmingen før, er «Mine egne tall» valgt. Alle andre får «I én runde (anbefales)» i stedet for fire spill samtidig.

### Kortvakt (3.3.1)

- Et nytt spill har ofte med seg samlekort, og ingen samler dem før noen trykker på start. Kortvakten leser merkesiden din med noen timers mellomrom og starter innsamlingen selv. Den trenger nettinnloggingen (sessionid og steamLoginSecure). Hvis du stopper den for hånd, får de spillene være i fred til det kommer flere kort.
- **Av til du vil ha den:** velg hvor ofte den ser etter, om den samler eller bare sier fra, om alle åpne kort teller eller bare nye, hvor mange som må vente, og om spilletid som kjører, går først.
- Kort trenger mer enn to timers spilletid, og det gjør slutt på retten til refusjon. Med refusjonsvernet på venter vakten; starter du for hånd, tas alltid alle spill med.
- **Også på Android og iPhone:** siden for samlekort sier når PC-en så etter sist, når den ser etter igjen, og hvorfor den venter. Alle innstillinger finnes der også.

## 🛒 Lager og marked (1.6.1)
- **Lager og marked** (ved siden av samlekortene): alle Steam-gjenstandene dine med det billigste tilbudet, hva du får etter Steams gebyrer, verdien i edelstener, og om salg eller edelstener gir mest. Merker viser hvilke kort som mangler, og hva de koster. Dine egne annonser sammenlignes med det billigste tilbudet.
- **Kort som mangler, hos bytteboten:** merkelisten viser hvilke manglende kort boten til SteamCardExchange har på lager. Åpne et sett, og hvert kort som mangler, viser lageret sitt og prisen i kreditter. Det vises og lenkes bare, appen sender aldri et byttetilbud. Én forespørsel dekker alle spill og beholdes i 6 timer. Den kjører bare når du ber om det, uten innlogging eller kontodata. Filter, grenser og automatisk oppslag kan stilles inn (`market_trade_*`). (1.9.1)
- **Salg bare etter ditt ja:** det er slått av til du tillater det. Så ser du den nøyaktige listen med priser og bekrefter den, og Steam spør en gang til i sin egen telefonapp. Ett eksemplar av hver gjenstand og alle foliekort blir, dyre gjenstander legges bare ut én om gangen, det er en daglig grense, og et salg der svaret gikk tapt, gjentas aldri.
- **Kan stilles inn:** prisregel, laveste pris, pauser, grenser og mer (`market_*`, `cards_order`, `cards_warmup_*` i `config.json`). Testet med eksempeldata, ikke ennå med et virkelig salg på Steam.

### Mer for kort og marked (1.8.9)
- **Høyeste kjøpsordre:** lageret viser hva noen ville betalt for en gjenstand akkurat nå. *Selg til kjøpsordrer* selger med en gang til den prisen, men bare fra en andel av det billigste tilbudet som du bestemmer (standard 70 %).
- **Nye priser for dine egne annonser:** programmet regner ut nye priser etter prisregelen din og viser gammel og ny side om side. Bare det du bekrefter, endres. Du bestemmer hvor langt en pris får falle, fra hvilken alder og fra hvilken forskjell den røres.
- **Booster-pakker:** en ny fane viser for hvilke spill du kan lage pakker, hvor mange edelstener de koster, og om det lønner seg. Lag og åpne pakker rett der, etter en forhåndsvisning og ditt ja. Fordi ingen av delene kan angres, er begge av til du tillater dem.
- **Bare testet med eksempeldata:** ingenting av dette er prøvd på en virkelig Steam-konto ennå. Begynn med én billig gjenstand.
- **«Ikke logget inn» selv om du er det:** Steam gir ut en egen innlogging for fellesskapssidene sine. Programmet henter den nå selv gjennom innloggingsvinduet; før sendte det butikkens innlogging, som Steam avviser der. Kortinnsamlingen og antallet gratisgjenstander under salg i arrangementshjelperen hadde samme årsak. Har programmet ikke noe lagret innloggingsvindu ennå, logg inn én gang til.

### Lageret som egen side (1.9.3)
- **Alt i én liste:** den nye siden *Lager* i hovedvinduet viser alle Steam-lagrene dine sammen: kort, bakgrunner, uttrykksikoner, booster-pakker og gjenstandene fra spillene dine. Hver med verdien sin etter Steams gebyrer, som liste eller summert per spill, med filtre for spill, type, tilstand og pris.
- **Rydd ut alt sammen:** *Selg alt som vises* legger ut alt filteret ditt etterlater. Før det ser du hver gjenstand, antallet og hva du får etter gebyrene; uten ditt ja selges ingenting. Avhengig av kontoen vil Steam så ha hver annonse bekreftet i telefonappen sin. Programmet sier fra om det, men kan ikke gjøre det for deg.
- **Favoritter forblir trygge:** *Beskytt / frigi* hindrer at en gjenstand selges, gjøres om til edelstener eller åpnes. *Selg aldri gjenstander fra dette spillet* utelater et helt spill. Gjenstander over en pris du velger (standard 2), legges bare ut én om gangen.
- **Egne regler:** laveste pris, eksemplarer som blir, typer, daglige grenser, pauser, kolonner og dobbeltklikk stilles inn rett på siden. Markedsvinduet beholder sine egne, mer forsiktige regler. Listen kan lagres som CSV-fil.
- **Bare testet med eksempeldata:** ingenting av dette er prøvd på en virkelig Steam-konto ennå. Begynn med én billig gjenstand.

### Prishistorikken til hele markedet (2.4.4)
- **«Prishistorikk for hele markedet» (av som standard):** laster inn hva hver av omtrent 460 000 gjenstander har kostet siden den har eksistert: dine egne gjenstander først, sakte og uten innloggingen din. Det tar omtrent seks til sju uker med kjøretid og omtrent en halv gigabyte; programmet regner ut begge deler før det starter. Det fortsetter etter hver omstart, kan settes på pause og venter mens lageret ditt eller markedslisten lastes inn. Omfang, rekkefølge, tidsrom, tempo og størrelse er valg.
- **«Hvor ofte det oppdateres»:** dine egne gjenstander (daglig) og hele markedet (hver 7. dag, før 30) har nå hvert sitt intervall, fra daglig til årlig eller bare for hånd. Før hele markedet lastes inn hver dag, advarer programmet deg med tall: omtrent 14 GB nedlasting i måneden.
- **Lastet inn én gang, fortsatt gratis:** etter det legger hver oppdatering av markedslisten til den nye prisen. Markedsvisningen har en kolonne for 30 dager, og en graf åpnes uten å spørre Steam igjen.

### Bytt samlekort du har til overs, med venner (2.6.5)
- **«Kortbytter» i lageret:** appen sammenligner kortene du har til overs, med de offentlige lagrene til vennene dine og lister opp bytter én mot én, alltid samme spill og samme type. Du kan legge til andre med byttelenken deres.
- **Den bare ser:** appen sender, godtar eller bekrefter aldri et tilbud. Den viser den nøyaktige listen og åpner Steams bytteside i nettleseren din; du setter sammen tilbudet, sender det og bekrefter det selv. En melding til chatten er klar til å kopieres.
- **«Bytt kort» i innstillingene:** hva hver av dere kan få, hvor mange eksemplarer som blir, foliekort, ferdige merker, prisgrense, utelatte spill og pausen mellom to lagre. I et smalt vindu viser lageret nå en liste i stedet for avkuttede faner.

### En følgeliste med prisalarm for Steam-markedet (2.6.1)
- **«Følgeliste» i lageret:** sett gjenstander på den med et høyreklikk, fra lageret ditt eller hele markedet, eller med lenken til en markedsside. For hver velger du en laveste og en høyeste ønskepris, en økning eller et fall i prosent, tidsrommet og et eget intervall.
- **Den sier bare fra:** alarmen kjøper eller selger aldri noe og spør Steam uten innloggingen din. Den ringer én gang, er klar igjen når prisen har gått tilbake, og kommer til PC-en og telefonen. I stilletiden venter den til den er over.
- **«Prisalarm» i innstillingene:** hvor ofte den kontrollerer, hvilken pris som gjelder, hvor mange kontroller på rad som trengs, påminnelser, stilletid og pausen mellom to spørsmål. Under tung belastning går den saktere av seg selv.

### Lageret husker alt (2.3.8)
- **Innhold og priser blir:** siden Lager åpnes med en gang med det den sist visste, til og med frakoblet eller uten innlogging. Gamle priser blir grå i stedet for å forsvinne. Ingenting selges noen gang etter en gammel pris; Steam spørres først igjen.
- **«Prishistorikk»:** høyreklikk på en gjenstand for grafen dens med solgte stykker, en kolonne for trenden over 30 dager og eksport som CSV. «Verdi over tid» viser hva lageret ditt var verdt dag for dag.
- **«Hele markedet» (av som standard):** legger omtrent 460 000 gjenstander med pris og tilbud i hurtigbufferen og gjør dem søkbare. Det spør sakte og uten innloggingen din, husker hvor det var, og kan settes på pause. Alle grenser er valg.

### En loggbok for lageret (2.4.0)
- **Hver gjenstand har en historikk (av som standard):** når den er slått på, noterer hver lesing av lageret med dato og klokkeslett hva som er nytt, borte, flere, færre, dyrere eller billigere. Et spill der Steam ikke gir ut lageret, teller ikke som borte. Tiden før den slås på, kan ikke tas igjen.
- **«Historikk»:** en ny visning lister opp alle endringer; «Hva som var der en dag» viser hva du eide en hvilken som helst dag, og hva det var verdt da. Høyreklikk på en gjenstand og velg «Antall og pris over tid» for graf, liste og CSV-eksport.
- **Du velger hvor lenge:** 3, 7, 14 eller 30 dager, 3 eller 6 måneder, 1 år, alt eller ditt eget antall dager; for alle gjenstander eller for en enkelt. En kortere tid spør før eldre oppføringer slettes. Lageret kan leses av seg selv hver 24. time, så ingen dag går tapt.
- **Grafer** over priser og verdi tilbyr nå også 3, 7 og 14 dager og 6 måneder.

### Selg hele lageret i ditt eget tempo (3.2.5)

- **Du bestemmer tempoet:** før et salg starter, spør forhåndsvisningen hvor ofte en gjenstand legges ut: hvert 5., 10., 15., 30. eller 60. sekund, eller et hvilket som helst tall fra 2 sekunder til 1 time (10 som standard). Den viser med en gang hvor lenge alt tar, og når det er ferdig.
- **Så Steam Guard henger med:** hvis du vil, ta en lengre pause etter et antall gjenstander, vent mens for mange annonser fortsatt er ubekreftet, og velg rekkefølgen (som i listen, dyreste eller billigste først, spill for spill). Å bekrefte er fortsatt din jobb, i Steam-appen.
- **Pause når som helst:** en linje viser hva som er lagt ut, når neste gjenstand følger, og hvor lenge det fortsatt tar. Du kan ta pause, fortsette, stoppe eller endre tempoet midt i. Det som allerede er lagt ut, blir liggende ute.
- **Android og iPhone:** mens PC-en selger, viser startsiden det samme med pause, stopp og tempo. Telefonen starter aldri et salg og bekrefter aldri noe.

## 🧩 Kjøp kort som mangler (3.2.7)
Regner ut hvor mange av hvert kort du fortsatt trenger til merkenivået du har valgt, og åpner Steams side med de riktige tallene fylt ut. Du trykker selv på knappen der; programmet kjøper aldri noe.

- **Riktig antall av hvert kort:** til et merke på nivå 5 trenger du fem av hvert. Med 5 av 10 kort får du fem av hvert som mangler, og fire av hvert du allerede har. Ekstra eksemplarer og nivåene merket ditt allerede har, trekkes fra.
- **Ett sett eller mange på én gang:** velg sett for hånd eller ta forslaget, for eksempel bare sett du har begynt på, bare spill med et visst antall timer, bare så mange sett, eller bare opp til et budsjett. Sett med ett veldig dyrt kort kan utelates.
- Kontroller prisene hos Steam og trykk på knappen der. Steam legger inn kjøpsordrer og trenger nok penger i Steam-lommeboken din. Kort du kjøper, kan ikke selges eller byttes på en uke. Kjøpsordrer som fortsatt er åpne, telles ikke med her.
- **Her finner du det:** knappen «Kjøp kort som mangler» i lageret, blant gratisverktøyene og i vinduet *Lager, merker og marked*. «I kurven hos Steam» åpner Steams side med alt fylt ut; får det ikke plass på én side, følger sidene etter hverandre.
- **Også på Android og iPhone:** «Kjøp kort som mangler» i statistikken og på siden for samlekort. PC-en regner, telefonen åpner Steams side i nettleseren sin, der du må være logget inn.
- **Alle, ikke bare de ti første:** PC-en leser nå litt etter litt prisene på alle sett som passer, enten telefonen er åpen eller ikke. Den spør sakte nok for Steam, så en lang liste tar noen timer. Etter en omstart fortsetter den der den slapp. (3.9.8)
- **En gammel pris blir stående, med dato:** før forsvant den etter seks timer og ble «ukjent pris» igjen. Kurven fylles fortsatt aldri etter gamle priser; PC-en spør Steam på nytt først. (3.9.8)
- **Du ser hvor langt den er:** PC og telefon viser for eksempel «120 av 507» og sier hvorfor en pris fortsatt mangler. (3.9.8)
- **Først det som er påbegynt:** listen viser nå bare hva det neste merket i hvert sett mangler, så 22 kort per sett blir en håndfull. Utregningen opp til valgt merkenivå er ett trykk unna. (4.0.1)
- **Sorter som du vil:** færrest manglende kort, billigst, mest spilt eller etter navn, nå også på telefonen. (4.0.1)
- **Hva det gir:** siden sier hvor mange merker, og omtrent hvor mye penger, det neste Steam-nivået krever, og hvor mange XP alle åpne sett gir til sammen. Komplette sett og kort som fortsatt kan falle gratis, telles for seg. (4.0.1)

## 🏅 Steam-nivået ditt og den billigste veien opp (3.3.5)

- **Hvor du står:** vinduet «Steam-nivå» på fanen Gratispakker viser nivået ditt, XP-en din og hvor mye som mangler. Det sier også hvor XP-en din kommer fra, og hva et høyere nivå gir deg: mer plass på vennelisten, en ny utstilling hvert tiende nivå og booster-pakker oftere.
- **Den billigste veien oppover:** velg det neste nivået, den neste hele tieren eller et eget nivå. Programmet velger merkene der de manglende kortene koster minst, setter først dem du kan lage gratis med kort du allerede har, og legger sammen prisen.
- **Dine regler:** en prisgrense for ett merkenivå og en for alt til sammen, hvor høyt et merke får gå, med eller uten foliekort. Spill som fortsatt slipper kort til deg, er utelatt hvis du ikke vil ha dem med.
- **Ingenting kjøpes av seg selv:** Steams egen side åpnes med de manglende kortene, og der trykker du på knappen. Før neste kjøp leses det settet på nytt, så ingenting kjøpes to ganger.
- **Også på Android og iPhone:** siden «Steam-nivå» i biblioteket viser nivå, mål og liste. Telefoner som får styre PC-en, kan få den til å spørre Steam igjen og se etter billigere sett. På PC-en velger du hvilke telefoner som ser det.
- Det trenger Steam Web API-nøkkelen din og en offentlig profil, og for veien med kort innloggingen din på Steams nettsted. Hvis du vil, ser programmet etter jevnlig og sier fra om hvert nytt nivå; det er av til du slår det på.
- **Ikke lenger en tom liste uten et ord (3.7.5):** har veien til neste nivå ingenting å by på, sier dataprogrammet og telefonappen nå hvorfor og hva som hjelper, for eksempel fordi merkene dine er fullført, eller fordi spill fortsatt gir gratis kort. Bygger Steam om siden igjen, sier de det også.

## 🩺 Steam-sjekken merker når Steam endrer noe (3.3.7)

- **Hva den gjør:** Steam bygger noen ganger om sidene sine uten å si et ord, og da forblir en liste i dette programmet tom. Vinduet «Steam-sjekk» på fanen Gratispakker stiller Steam de 26 spørsmålene programmet ellers også stiller, og viser for hvert om svaret er som ventet, og hva som trenger det.
- **Den sier hva som virkelig er galt:** har Steam endret noe, er innloggingen din gått ut, godtas ikke Web API-nøkkelen din, er profilen din privat, eller er Steam nede et øyeblikk? Hver linje har en forklaring i enkle ord, og hva du kan gjøre.
- **En rapport å kopiere:** én knapp kopierer resultatet som tekst, så en reparasjon kan begynne på rett sted. Den inneholder ingen nøkkel, ikke noe kontonavn og ingenting fra svarene dine.
- **Av seg selv, hvis du vil:** programmet ser etter jevnlig og sier fra når Steam svarer annerledes, og igjen når det virker. Det sier bare fra når et nytt blikk finner det samme, så et kort hikk forblir stille. Dette er av til du slår det på.
- **Også på Android og iPhone:** siden «Steam-sjekk» i biblioteket viser hver linje, med det som trenger et blikk, først. Telefoner som får styre PC-en, kan starte en sjekk. På PC-en velger du hvilke telefoner som ser den.
- Den bare leser: ingenting kjøpes, selges eller endres. Spørsmål som trenger nøkkelen eller innloggingen din, utelates når den mangler, og du kan velge bort hvert enkelt.

## 💖 Ønskeliste og tilbudsalarm (0.7.5)
*Ønskeliste …* på fanen Gratispakker: ønskelisten din med dagens priser, rabatter og når salget slutter. **Tilbudsalarmen** kontrollerer hver N. time (`wishlist_check_hours`) og skriver en logglinje når et spill når minsterabatten din (`wishlist_min_discount`, standard 50 %) eller prisgrensen (`wishlist_max_price`). Hver pris meldes én gang.

### Ønskepriser for ønskelisten din (3.3.3)

- **Si din egen pris:** hvert spill på ønskelisten kan få sin egen pris, en minsterabatt eller «bare til laveste pris». Når det er oppfylt, hører du om det. Alle andre spill følger de generelle reglene dine, og enkeltspill kan gjøres stille.
- **Er det virkelig billig?** Listen viser den laveste prisen ved siden av dagens pris. Med din egen gratis IsThereAnyDeal-nøkkel er det den laveste prisen Steam noen gang har tatt; uten den bruker programmet prisene det har sett selv.
- **Meldt én gang, og i tide:** en melding på PC-en, på telefonen og, hvis du vil, på Discord og lignende, hvert tilbud én gang. Hvis du vil, får du også en påminnelse noen timer før et tilbud slutter. Til nå var det bare en linje i loggen. Programmet kjøper aldri noe.
- **Også på Android og iPhone:** siden «Ønskeliste og tilbudsalarm» i biblioteket viser priser, laveste priser og når et tilbud slutter, med søk og filtre. Telefoner som får styre PC-en, kan sette ønskepriser der. På PC-en velger du hvilke telefoner som ser listen, og telefonen beholder ingenting.

## 📅 Lanseringskalender (2.8.1)
Viser når spillene på Steam-ønskelisten din kommer ut, og sier fra før det skjer. Steam nevner en nøyaktig dag for noen spill og bare en måned, et kvartal eller et år for andre; de står under måneden, for kalenderen finner aldri på en dag. Ingen innlogging trengs, men ønskelisten må være offentlig eller en Web API-nøkkel lagt inn.

- **Ønskelisten din som kalender:** *Gratispakker → Lanseringskalender* viser hvert spill på dagen det kommer ut, med bildet, måned for måned eller som liste med nedtelling. Ett klikk åpner butikksiden.
- **Sier fra i tide:** du får en melding dagen før, når et spill er ute, når en dato kunngjøres, og når den flyttes. På PC-en, på telefonen og, hvis du vil, på Discord og lignende. Enkeltspill kan gjøres stille.
- **Finner aldri på en dag:** oppgir Steam bare en måned, et kvartal eller et år, står spillet under måneden i stedet for på en oppdiktet dag.
- **Ta den med:** alle nøyaktige dager kan lagres som kalenderfil for Google Kalender, Outlook eller telefonen. Ingen innlogging trengs, men ønskelisten må være offentlig eller en Web API-nøkkel skrevet inn.

## 📰 Nytt om spillene dine (3.2.4)
Oppdateringsnotater og nyheter fra dem som lager spillene dine, slik Steam publiserer dem. Ingen innlogging og ingen nøkkel trengs. Steam spørres spill for spill: ofte for det du spiller, sjelden for resten.

- **Én liste for alle spillene dine:** knappen «Nytt om spillene dine» på siden *Statistikk* viser oppdateringsnotater og kunngjøringer for spillene du eier, de nyeste først. Bare oppdateringsnotater, bare uleste, bare spill med stjerne, eller et søk. Du leser teksten rett i appen, på ditt språk der utviklerne har oversatt den. Et høyreklikk på et spill som kjører, åpner nyhetene for akkurat det.
- **Sier fra når du vil ha det:** gi favorittspillene dine en stjerne, så får du en melding når noe nytt dukker opp, på PC-en, på telefonen og, hvis du vil, på Discord og lignende. Flere innlegg samles i én melding.
- **Skånsomt mot Steam:** ingen innlogging og ingen nøkkel. Appen spør spill for spill, høyst 240 ganger i timen: ofte for det du spiller, sjelden for resten. Med et stort bibliotek tar det en dag eller to før hvert spill er spurt én gang. Hvor ofte og for hvilke spill kan stilles inn.
- **Android og iPhone:** den samme listen åpnes fra siden *Bibliotek* i appen, og hver spillside leder til sine egne nyheter. Det du leser på én enhet, er lest på alle.

## 🔑 Løs inn nøkler (0.7.4)
Lim inn mange Steam-nøkler på én gang; programmet løser dem inn én etter én og respekterer Steams grense. Resultatlisten (`keys_redeemed.json`) lagrer nøkler bare **maskert**.

## 💾 Spillagringer (0.7.8)
Lister opp hvert spill med lagringer fra Steam Cloud på denne PC-en. Sikkerhetskopier valgte eller alle spill som ZIP, behold de N nyeste per spill (`savegame_keep`), gjenopprett en hvilken som helst sikkerhetskopi. Før hver gjenoppretting sikkerhetskopieres de gjeldende filene først. Slik flytter du lagringer til en annen PC: kopier mappen med sikkerhetskopiene, velg den der, gjenopprett.

**Lagringssteder utenom Steam Cloud (1.3.9):** med Ludusavi-databasen (åpen liste, lastes ned ved behov, hurtigbufres, oppdateres hver uke gjennom ETag) finner vinduet også lagringer i AppData, Dokumenter, spillmappen og registeret. Hvert sted lagres flyttbart (`<winAppData>/…`), så en gjenoppretting virker på en annen PC. Valg: hvilke spill, steder for lagringer/konfigurasjon, andre systemer, Proton, registeret, sikkerhetsbremser, flere spillmapper – enkel visning pluss «Avansert». Lisens: Ludusavi Manifest MIT, data PCGamingWiki CC BY-NC-SA 3.0.

**Redigering av spillagringer (1.4.1):** *✏ Rediger lagring…* åpner lagringsfilene til det valgte spillet og endrer enkelte verdier: JSON, INI/CFG, XML, plist, SQLite, Unity PlayerPrefs i registeret og lagringer pakket med gzip/zlib i sitt eget format, alt annet som heks (søk etter tall og tekst, endre byte). Bare endrede verdier skrives, resten blir byte for byte. Før hver lagring kopieres filen til `savegames/editor/<AppID>/` (*Angre* henter den tilbake); har spillet endret filen i mellomtiden, skrives ingenting. Lukk spillet først. 22 valg (`save_editor_*`).

**Ny hovedfane *💾 Spillagringer* (1.4.7):** hvert spill i biblioteket ditt i én liste, med lagringene som ble funnet på denne PC-en, ved siden av (Steam Cloud-mapper og Ludusavi-stedene): kilde, filer, størrelse, siste endring og sikkerhetskopiene som er laget så langt. Søk etter navn eller AppID, vis alle spill, bare dem med lagringer eller bare dem uten, og sorter etter navn, siste endring, størrelse eller AppID – uansett hva som idler. *✏ Rediger lagring…*, *💾 Sikkerhetskopier nå*, *📂 Åpne mappen* og *Vis steder* virker på det valgte spillet; *📄 Åpne hvilken som helst fil…* åpner en lagring søket ikke fant. Før lå redigeringen av spillagringer fire klikk ned under *Innstillinger → Ekstra → Spillagringer*. *✏ Rediger lagring…* åpner redigeringen for det spillet med en gang, *🗂 Spillagringer …* åpner vinduet for sikkerhetskopier med spillet allerede valgt. Søk automatisk når fanen åpnes, vis også lagringer fra spill som ikke er i biblioteket, vis sikkerhetskopier, og hva et dobbeltklikk gjør (rediger, vis steder, åpne mappen, sikkerhetskopier). Lagres i `config.json` (`savetab_*`).

**Spillagringer i klartekst, juksemeny og modder (1.5.7):**
- **Penger i stedet for kaudervelsk:** penger, erfaring, kjeks eller kuler vises som vanlige verdier med hurtigknapper (+1 000 000, ×10, Maks) og ferdige juks som «reparer alt» eller «alle ferdigheter». De første spillene: Euro Truck Simulator 2, American Truck Simulator, Cookie Clicker, Geometry Dash, Buckshot Roulette, Farming Simulator 17.
- **🎮 Juks og klartekst:** denne nye knappen i fanen Spillagringer viser også kodene, konsollkommandoene og startalternativene spillene selv har (GTA IV, Skyrim, Fallout 4, Half-Life 2 …, 20 spill i alt) og setter en ferdig lagring på plass (Tomb Raider 2013, Just Cause 2).
- **Modder fra deres eget GitHub-repositorium:** installert, oppdatert og fjernet med ett klikk, først Buckshot Mod Menu. Et installasjonsprogram startes bare når kontrollsummen stemmer med den GitHub oppgir.
- **Bare frakoblet:** nettspill og spill med antijuks forblir låst. Hver lagring sikkerhetskopieres før en endring og leses på nytt etterpå. Lastebilverdiene er kontrollert med virkelige lagringer, men ikke ennå inne i spillet mens det kjører. Valg: `cheats_*` i `config.json`, egne spillbeskrivelser også.

**Lagringer fra spill som ikke er fra Steam, tryggere lagringer i registeret (2.5.5):**
- **Spill som ikke er fra Steam:** fanen *Spillagringer* finner nå også lagringer fra spill du har lagt til i Steam selv, og fra spill i mapper du oppgir. Den slår dem opp i Ludusavi-databasen (omtrent 2 700 spill som ikke er på Steam, pluss dem som også finnes andre steder).
- **Egne spill:** for alt ingen liste kjenner, skriver du inn et navn og velger mappene eller filene. Sikkerhetskopiering og gjenoppretting virker som for alle andre spill. Hele disker og mapper som Dokumenter avvises.
- **Registerlagringer gjenopprettes trygt:** før en gjenoppretting sikkerhetskopieres nå også de nåværende registernøklene, og spørsmålet lister opp nøklene. Bare nøkler databasen tilordner dette spillet, skrives; alt annet i en sikkerhetskopi holdes utenfor. Er én del av en sikkerhetskopi ødelagt, endres ingenting i det hele tatt.
- **Ikke flere halve verdier:** Unity-spill lagrer noen tall i en uvanlig form som sikkerhetskopier før kuttet i to. De beholdes nå byte for byte. Nye valg: også nøkler for alle brukere, behold nyere verdier eller gjenopprett nøyaktig, størrelsesgrense. Registerlagringer fra spill som kjører gjennom Proton på Linux, dekkes ikke ennå.

### Spillagringer som sikkerhetskopieres av seg selv (3.3.4)

- **Spill, slutt, lagret:** når du slutter å spille et spill, kopierer programmet lagringene. Det sammenligner dem med den siste sikkerhetskopien først, så ingenting kopieres to ganger når ingenting er endret.
- **Det rydder etter seg:** fem automatiske sikkerhetskopier per spill blir, eller så mange du vil. Du kan også sette en alder og en grense for plassen de tar. Den nyeste blir alltid, og sikkerhetskopier du har laget for hånd, slettes aldri av dette.
- **Dine regler:** alle spill, bare noen, eller alle unntatt noen. Hvis du vil, sikkerhetskopierer det også når et spill starter, eller med noen minutters mellomrom mens du spiller. Knappen «Sikkerhetskopier det som er endret» gjør det med en gang for alle spill. Du hører om det bare når noe går galt, etter hver sikkerhetskopi, eller aldri.
- **Også på Android og iPhone:** siden «Spillagringer» i biblioteket viser hvilke spill som har sikkerhetskopier, fra når og hvor store. Telefoner som får styre PC-en, kan starte en sikkerhetskopi der. Ingen fil går noen gang til telefonen, og sikkerhetskopier legges bare tilbake på PC-en.
- Det virker mens programmet kjører, for spill du starter gjennom Steam. På en Mac sier ikke Steam hvilket spill som kjører, så der virker bare knappen. Det er av til du slår det på i innstillingene.

## 💽 Diskplass og installasjoner (0.7.6)
Hver Steam-biblioteksmappe med ledig plass, hvert installerte spill etter størrelse og når det sist ble spilt, *Åpne mappen*, *Avinstaller i Steam*. **Rester** (shaderbuffer, Workshop-filer, avbrutte nedlastinger fra spill som er borte) går bare til **papirkurven** – de slettes aldri for godt, og aldri en spillmappe.

### Hvilke spill som kan vike når en disk er full (3.4.0)

- **Å idle er ikke å spille:** Steam skriver «sist spilt: i dag» på hvert spill som er idlet. Programmet trekker sin egen idling fra først, så du ser hva du virkelig ikke har rørt på årevis.
- **Bare så mange som trengs:** du sier hvor mange GB som skal være ledige. Programmet merker akkurat nok spill til det, store du ikke har spilt på lenge først, og teller det Steam glemte å slette, før det.
- **Steam gjør avinstalleringen:** du velger, Steam spør en gang til for hvert spill. Listen viser hvilke spill som har en sikkerhetskopi av lagringen, og én knapp lager dem som mangler, først. Du kan idle et spill uten å installere det.
- **Dine regler:** advar under et antall GB eller en andel av disken; foreslå de største, de lengst uspilte eller de minst spilte først; nylig spilte, nye og ofte spilte spill blir; enkeltspill og disker kan utelates for godt.
- **Også på Android og iPhone:** siden «Frigjør plass» i biblioteket viser hver disk og den samme listen. Telefoner som får styre PC-en, kan beskytte et spill. Ingenting kan avinstalleres fra telefonen.
- Listen er i vinduet «Installasjon og diskplass» på fanen «Frigjør plass». Meldingen om en nesten full disk er av til du slår den på, under «Frigjør plass på fulle disker» i innstillingene. Bare idling dette programmet har skrevet ned, kan trekkes fra.

## 🗂 Rydd i samlingene (0.8.0, valgfritt)
Bygger ekstra Steam-samlinger etter regler du krysser av: sjanger, spilletidsgrupper, installert, gratis lisenser, 100 % prestasjoner. **Som standard skjer ingenting.** Dine egne samlinger røres aldri – programmet skriver bare samlinger med sitt eget navneprefiks (`SIA · `). Steam må være lukket; først lages en sikkerhetskopi, og *Gjenopprett sikkerhetskopi* angrer det.

### Samlinger som fylles av seg selv etter regler (1.5.3)
- **«Alle demoer», «alle med 100 % prestasjoner», «alt med vurdering 90 % eller bedre»:** i *🏷 Rydd i samlingene …* holder hver regel én Steam-samling fylt – eller én per sjanger, hovedmerkelapp, vurdering, type, utgivelsesår eller utvikler.
- **Maler og regelredigering:** 16 ferdige regler under *Fra mal*, eller dine egne av 28 betingelser (type, sjanger, merkelapper, vurdering, prestasjoner, spilletid, pris, Steam Deck, egne samlinger …), kombinert med «alle» eller «minst én». Minste størrelse, «bare de 20 beste» og unntak ligger under *Avansert*; antallet spill som passer, vises i sanntid.
- **Ingenting uten forhåndsvisning og sikkerhetskopi:** forhåndsvisningen navngir hvert spill som kommer inn (＋) eller går ut (−), bare endrede samlinger skrives, og sikkerhetskopien sammenlignes med originalen først. Mens butikkdata mangler, er skriving låst. Dine egne samlinger røres aldri.
- **I samlingsreglene (1.9.0):** gjennomspillingstid, hvor stor del av den du har spilt, dager siden du sist spilte, og ProtonDB er nye betingelser, så «Steam Deck verifisert og under 10 timer» er én regel. Nye maler er blant annet *Mestret* (100 % prestasjoner og spilt lenger enn en gjennomspilling tar) og *Forlatt* (begynt, ikke fullført og urørt i månedsvis). ProtonDB spørres om ett spill om gangen og bare for spill som består alle andre betingelser. Svarene beholdes. Så lenge en vurdering mangler, er skriving av samlinger sperret, så ikke noe spill faller ut ved en feil. Gjennomspillingstider kommer fra IGDB med din egen gratis nøkkel eller fra tider du har skrevet inn.

## 🧹 Steam-rester
Fjerner tomme `shadercache`-mapper og foreldreløse registernøkler fra avinstallerte spill (på som standard, `cleanup_steam_leftovers`). Knappene *Rydd Steam-rester nå* og *Start Steam på nytt*.

## 👥 Steam-kontoer (1.5.9)
- **Ett klikk i stedet for innlogging:** *Innstillinger → Steam-kontoer* viser kontoene Steam på denne PC-en allerede husker. Programmet stopper det som kjører, lukker Steam, setter den andre kontoen og starter Steam igjen. Passord leses, spørres etter eller lagres aldri.
- **Hver konto beholder sitt eget:** ferdige spill, historikk for Gratispakker, innstillinger for spilletid og prestasjoner, utelukkelser, Web API-nøkkel og butikkinnlogging hører til én konto og kommer tilbake når du kommer tilbake. Du velger hva som holdes fra hverandre. Bytter det ene programmet, følger det andre etter.
- **Ingenting går tapt:** de to Steam-innstillingene sikkerhetskopieres før hvert bytte og legges tilbake hvis noe går galt, et bytte avbrutt av et krasj fullføres ved neste start, og etterpå kontrollerer programmet hvem som virkelig logget inn.
- **Etter byttet** starter ingenting som standard; hvis du vil, det som kjørte før, eller det som sist kjørte på den kontoen. Under *Avansert*: ventetider, antall sikkerhetskopier, frakoblet modus, start Steam minimert, vis innloggingsnavn (`account_*` i `config.json`).
- Legg til en konto: velg «Bytt konto» i Steam (ikke «Logg ut»), logg inn én gang og kryss av for «Husk meg».

## 🎪 Steam-arrangementer (1.6.2)
- **Hva som foregår, og hva som fortsatt er åpent:** *Innstillinger → Steam-arrangementer* viser det nåværende Steam-salget, hvor mange av gratisgjenstandene du allerede har, hva som er gjort i dag, og datoene for de kommende salgene, festivalene og Next Fest.
- **En påminnelse først:** som standard sier programmet bare fra, på denne PC-en og på telefonen, og hver melding kommer én gang. Tillater du det, går det gjennom oppdagelseskøen din hver dag, men bare mens salget gir noe for det, og med en pause etter hvert spill. Det tar også dagens gratis klistremerke hvis salget har et.
- **Aldri penger, poeng eller stemmer:** ingenting kjøpes, ingen poeng brukes, og stemmen i Steam-prisene forblir din. Spill fra køen teller som sett etterpå. Endrer Steam noe, sier programmet det og stopper i stedet for å gjette.
- **Mange valg** under *Avansert*: hvilken kø, hvor mange per dag, pause, tid på dagen, hvilke meldinger, hvor mange dager før (`event_*` i `config.json`). Begge programmene deler fremdriften, så ingenting gjøres to ganger. Kontrollert med et simulert Steam; stegene som krever innlogging, har ikke kjørt på en virkelig konto ennå.
- Telefonen trenger appversjon 1.6.2 og viser meldingen på språket til PC-programmet. Hjelperen kjører i vinduene til begge programmene, ikke i servermodus.

## 📸 Skjermbilder og Workshop-filer i ett vindu (1.6.3)
- **Hvert skjermbilde på denne PC-en:** sortert etter spill, med forhåndsvisning, søk, filtre og størrelse. Spillnavnene kommer fra PC-en din, så det virker frakoblet også.
- **Sletting med sikkerhetsnett:** Steam må være lukket, programmet spør først, og hvert bilde går i en sikkerhetskopi som ZIP. Ett klikk henter alt tilbake, også oppføringen i Steams liste.
- **Eksporter og legg til:** lagre bilder som ZIP eller mappe med leselige navn, eller legg dine egne PNG- og JPG-bilder inn i Steams skjermbildeliste. Programmet laster ikke opp eller publiserer noe, det gjør du selv i Steam.
- **Workshop:** hver nedlastet gjenstand med navn, størrelse og tilstand: oppdatert, nyere versjon venter, mangler, fjernet fra Workshop. Rester etter spill som ikke lenger er installert, går i papirkurven etter et spørsmål.
- **Valg:** `shots_*` og `workshop_*` i `config.json`. Så langt bare testet med oppdiktede Steam-mapper, ikke med en virkelig.

### Skjermbilder som kopieres til din egen mappe av seg selv (3.3.8)

- **Trykk F12, spill videre, finn det igjen:** Steam gjemmer skjermbilder i mapper med tall som navn. Når du slutter å spille, legger programmet en kopi av hvert nytt i mappen din, med et leselig navn som «Half-Life 2 2026-12-28 21-04-10.jpg» og én mappe per spill.
- **En sikkerhetskopi i skyen på kjøpet:** velg en mappe som Proton Drive, OneDrive eller en annen tjeneste holder synkronisert, så havner bildene der også. Programmet selv laster ikke opp noe.
- **Originalene dine blir som de er:** Steams mappe blir bare lest, og i mappen din slettes eller erstattes ingenting noen gang. Et bilde som allerede er der, kopieres ikke to ganger, og en kopi du kaster, kommer ikke tilbake.
- **Dine regler:** alle spill, bare noen, eller alle unntatt noen; sortert etter spill, år eller måned; også bildene du allerede har, eller bare nye. Programmet lar det være plass på disken, 1000 MB hvis du ikke velger noe annet, og sier bare fra når noe går galt.
- **Også på Android og iPhone:** siden «Skjermbilder» i biblioteket viser hvor mange bilder hvert spill har, og hvor mange som har en kopi. Telefoner som får styre PC-en, kan få nye kopiert. Små forhåndsvisninger på telefonen er av til du tillater dem på PC-en, fordi skjermbilder kan vise chatter eller navn.
- Det virker mens programmet kjører, og er av til du slår det på, under «Kopier skjermbilder automatisk» i innstillingene eller i vinduet «Bilder og Workshop». Bilder fra skjulte spill er utelatt hvis du ikke vil ha dem.

## 🖼️ Bilder fra hele Steam-butikken på forhånd (1.7.4)
- **Hele butikken på disken din:** et valg i Innstillinger laster inn bildene fra alle butikksider på Steam i én fil. Butikksøket og Gratispakker viser så bildene sine med en gang, også uten internett. Av som standard.
- **Du kjenner størrelsen før du starter:** programmet laster inn noen virkelige bilder og forteller hvor mye plass og tid resten trenger. Målt i desember 2026 for hele butikken: omtrent 12 GB i normal størrelse, 3 GB liten, 25 GB stor, flere timer i bakgrunnen.
- **Ditt valg:** hele butikken, bare biblioteket ditt eller bare ønskelisten din; spill, DLC-er, demoer og mer; bildestørrelse, mappe, grense i GB, hastighet og tid på dagen (`spic_*`). Det tar pause mens du spiller selv.
- **Stopp og fortsett:** ta pause når som helst, etter en omstart fortsetter det der det stoppet. Begge programmene deler filen og laster aldri inn samme bilde to ganger. Sletting spør alltid først.
- **Mer minne til bilder:** 256 MB i stedet for 64, opptil 8 GB (`qt_pic_memory_mb`).

## 🗃️ Året i tilbakeblikk (1.9.8)
- **Personalmappen til PC-en din:** knappen *Året i tilbakeblikk* på statistikksiden åpner en mappe med fem sider: Stemplingskort, Skift, Oppgaver, Utmerkelser, Attest. Hver side kan lagres som et bilde.
- **Bare det som er bevist:** den teller registrerte kjøringer og opplåsingstidene fra Steam, anslår ingenting og sier fra hvilken dag det finnes data. Ved den første starten leser den eldre kjøringer fra programmets egen logg. Med flere Steam-kontoer lar den være, fordi loggen ikke sier hvem kjøringen tilhørte.
- **Begge programmene skriver det ned:** hvilket spill som kjørte når, og når en gratispakke ble løst inn, beholdes nå for godt i én liten fil per år i datamappen (`play_history_2026.json`). Den blir på datamaskinen din.
- **Seks valg:** for eksempel antall spill på listen, skjulte spillnavn eller nøkterne setninger i stedet for glimtet i øyet.

**Steam Replay (2.6.8)**

- **En sjette side, «Steam Replay»:** året i tilbakeblikk viser nå også det Steam selv har telt: timer, spill, prestasjoner, dager på rad, timer per måned og de mest spilte spillene, ved siden av det appen har registrert.
- **Ingenting er anslått:** Steam teller fra 1. januar til 14. desember på alle enhetene dine, appen bare det den har startet på denne PC-en. Siden sier det. Gir ikke Steam noen tall, forteller den hvorfor, og en knapp åpner Replay på Steams egen side.
- **En ærlig merknad:** lesingen er testet med ekte offentlige Replay-sider. En privat Replay trenger Steam-innloggingen eller Web API-nøkkelen din; det er til nå bare testet med en simulert Steam.

## 🏆 Et troféskap med de sjeldneste prestasjonene dine (3.4.3)

- **De sjeldneste først:** Steam viser bare spill for spill hvor sjelden en prestasjon er. «Troféskap» samler de opplåste prestasjonene fra hele biblioteket i én liste, med andelen av spillerne som har hver av dem.
- **Poeng:** jo sjeldnere, desto flere: 1 poeng for det alle har, 100 poeng ved 1 %, 1000 poeng ved 0,1 % og nedover. Du ser også hvor mange du har opptil 1 %, 5 %, 10 %, 25 % og 100 %.
- **Tre lister:** prestasjonene, spillene med poengene sine og den sjeldneste, og det som er lagt til i det siste. Du kan søke i dem og lagre dem som CSV-tabell.
- **Uten dette programmets hjelp, hvis du vil:** bryteren «Bare spill uten hjelp fra dette programmet» utelater hvert spill der prestasjonsmodusen har kjørt. Det som er igjen, har du virkelig gjort deg fortjent til.
- **En melding for en sjelden, hvis du vil:** du velger fra hvor mange prosent, og om det gjelder alle spill eller bare dem uten hjelp. Den er av til du slår den på.
- **Også på Android og iPhone:** siden «Troféskap» i biblioteket viser de samme listene og bryteren. Telefonen lagrer ingenting av det.
- Du åpner det med knappen «Troféskap» på siden «Statistikk». Det trenger Web API-nøkkelen din, og «Spilldetaljer» må være offentlig på Steam. Et stort bibliotek spørres bit for bit med pauser; senere gjelder det bare spill med nye prestasjoner. Enkeltspill og dem med tusenvis av prestasjoner kan utelates.

## 📚 Arbeid deg gjennom skambunken din (3.4.4)

- **Hva som fortsatt venter:** «Skambunken» sorterer hele biblioteket ditt i disse gruppene: Aldri rørt, Spiller nå, Blitt liggende, Gjennomspilt, Mestret, Gitt opp, Slutter aldri.
- **Bare det du virkelig har spilt, teller:** idling trekkes fra, og prestasjoner låst opp av dette programmet teller ikke. Et spill med 100 % som ingen noen gang har spilt, blir i bunken.
- **Hva du bør fullføre nå:** spillene i den rekkefølgen du velger, hvert med tiden som er igjen. Du ser også hvor mange timer hele bunken tar, og når den er borte i ditt eget tempo.
- **Ditt ord gjelder:** du kan sette tilstanden og gjennomspillingstiden til et spill for hånd, utelate enkeltspill og lagre listene som CSV-tabell.
- **Meldinger bare hvis du vil:** når du har fullført et spill, og én gang i uken eller måneden hvordan det går med bunken. Begge er av til du slår dem på.
- **Også på Android og iPhone:** siden «Skambunken» i biblioteket viser de samme listene. En telefon som får styre, kan også sette tilstanden til et spill. Telefonen lagrer ingenting av det.
- Du åpner den med knappen «Skambunken» på siden «Statistikk». Steam spørres ikke om noe for den. Gjennomspillingstidene kommer fra IGDB med din egen gratisnøkkel, eller fra deg; uten dem viser den fortsatt det du aldri har rørt.

## 📥 Steams nedlastinger med ett blikk (3.4.6)

- **Hva som lastes ned, hva som venter, og hvorfor:** «Steam-nedlastinger» viser hvert spill som ikke er oppdatert, med hvor langt det er kommet, hastigheten og tiden som er igjen, og har en liste over det som er blitt ferdig.
- **Idling sperrer ikke lenger oppdateringene dine:** hvis du ikke tillater det i Steam, laster det ikke ned mens et spill kjører, og for Steam er et idlet spill et som kjører. Med «Idlingen gjør plass for nedlastinger» tar spilletid, prestasjoner og samlekort pause til alt er lastet ned, og fortsetter så av seg selv. Det er av til du slår det på; knappen «Gjør plass nå» gjør det én gang.
- **PC-en holder seg våken for det:** den går ikke i hvilemodus før Steam er ferdig. Hva som skjer etterpå, bestemmer du under «PC-ens hvile»; hvis du vil, kan nedlastinger alene også slå den av.
- **Meldinger bare hvis du vil:** for hvert ferdige spill eller én gang når alt er der, og når Steam holder en nedlasting tilbake.
- **Også på Android og iPhone:** siden «Steam-nedlastinger» i biblioteket viser det samme. En telefon som får styre, kan la idlingen gjøre plass eller fortsette. Telefonen lagrer ingenting av det.
- Du åpner den med knappen «Steam-nedlastinger» på siden «Statistikk». Steams filer blir bare lest, innstillingene endres aldri, og Steam spørres ikke om noe på nett for det. Hvor tett den følger med, avhenger av hvor ofte Steam skriver disse filene.

## 🪦 Se hvilke av spillene dine som ikke lenger kan kjøpes (3.4.7)

- **Hva som er forsvunnet fra butikken:** «Ikke lenger til salgs» viser spillene i biblioteket ditt som Steam ikke lenger selger, i tre grupper: Selges ikke lenger, Butikksiden er borte, Ikke i landet ditt. Du beholder dem og kan spille videre.
- **Siden når:** Steam sier ikke når et spill forsvant. Derfor ser programmet selv etter én gang om dagen og noterer dagen. For alt som var borte før det første blikket, sier listen «Før» den dagen.
- **Ingen falsk alarm:** et spill teller først når det fortsatt mangler ved et nytt blikk 12 timer senere. Påstår butikken at de fleste spillene dine er borte på én gang, noteres ingenting.
- **Meldinger bare hvis du vil:** når et spill forsvinner, eller også når et kommer tilbake. Ønskelisten din kan også overvåkes, for det som forsvinner der, kan ikke lenger kjøpes hos Steam. Begge er av til du slår dem på.
- **Også på Android og iPhone:** siden «Ikke lenger til salgs» i biblioteket viser den samme listen. Telefonen lagrer ingenting av den.
- Du åpner den med knappen «Ikke lenger til salgs» på siden «Statistikk». Den tar ett spørsmål til Steam per 200 spill, uten nøkkel eller innlogging. Demoer, testversjoner og verktøy er utelatt hvis du ikke vil se dem. Listen kan lagres som CSV-tabell.

## 🧩 Se hvilke DLC-er spillene dine mangler, og hva de koster (3.4.9)

- **Hva som mangler:** «DLC-er til spillene dine» viser DLC-ene til spillene dine som ikke er på kontoen din, med dagens pris, rabatten og dagen tilbudet slutter. Du kan bytte mellom: Alle som mangler, På tilbud, Gratis, Nye, Spill.
- **Hvor komplett hvert spill er:** spillene viser hvor mange av DLC-ene du har, og hva de manglende koster til sammen, i dag og uten rabattene.
- **Det gjetter ikke:** hva du eier, står i Steams lisensliste på denne PC-en. Mangler den, sier siden det i stedet for å kalle alt manglende.
- **Meldinger bare hvis du vil:** når det kommer en ny DLC til et av spillene dine, eller når en er på tilbud, fra en rabatt og opp til en pris du velger. Hvert tilbud meldes én gang. Av til du slår det på.
- **Også på Android og iPhone:** siden «DLC-er til spillene dine» i biblioteket viser de samme listene. Telefonen lagrer ingenting av det.
- Du åpner den med knappen «DLC-er til spillene dine» på siden «Statistikk». Den tar ett spørsmål til Steam per 200 spill og per 200 DLC-er, uten nøkkel eller innlogging. Programmet kjøper aldri noe: et dobbeltklikk åpner bare butikksiden. Listene kan lagres som CSV-tabell.

## 🚀 Se, endre og hent tilbake startalternativene til alle spillene dine (3.5.0)

- **Alle i én liste:** Steam gjemmer startalternativer som `-novid` i egenskapene til hvert enkelt spill. «Startalternativer» viser dem for hele biblioteket, med søk og som CSV-tabell.
- **Endres bare mens Steam er lukket:** Steam skriver selv filen sin når det avsluttes, og ville angret hver endring. Derfor venter en endring og skrives så snart Steam er lukket. Programmet lukker aldri Steam for det, og det lager en kopi av filen først.
- **Ingenting går tapt lenger:** startalternativer ligger ikke i Steam Cloud. Forsvinner de på denne PC-en, for eksempel etter en ny installasjon av Steam, legger «Hent tilbake det som gikk tapt» dem tilbake. Programmet noterer hver endring med dagen sin.
- **Mange spill på én gang:** velg flere spill for å legge til noe, ta bort noe eller bruke din egen mal. Det som ser ut som en glipp, merkes: et åpent anførselstegn, et ord to ganger, et manglende `%command%`.
- **På Android og iPhone, bare til å lese:** et startalternativ kan starte et hvilket som helst program, så ingen telefon kan endre ett. Passord og nøkler i dem sladdes før PC-en sender dem.
- Du åpner den med knappen «Startalternativer» på siden «Statistikk». Steam spørres ikke om noe, alt skjer i én fil på denne PC-en.

## 👥 Hvor mange som spiller spillene dine akkurat nå (3.5.2)

- **Et blikk inn i hver lobby:** «Spillertall» viser for hele biblioteket hvor mange som har hvert spill i gang i dette øyeblikket, med søk, filter og som CSV-tabell.
- **Fra stappfullt til øde:** hvert spill sier hvor levende det er. Spill uten en eneste sjel er merket, og det er også dem der den idlende PC-en din er hele fellesskapet. Teller ikke Steam et spill, sier det det i stedet for å vise en null.
- **Hva som er vanlig:** Steam oppgir bare det nåværende tallet. Programmet noterer derfor det beste tallet for hver dag og viser etter tre dager om flere eller færre spiller enn vanlig, og det høyeste tallet det har sett.
- **Når et spill våkner eller sovner:** hvis du vil, får du en melding, på PC-en, telefonen eller Discord. Det teller først når et nytt blikk noen timer senere sier det samme, for klokken fire om morgenen er hvert spill stille. Av til du slår det på.
- **På Android og iPhone:** den samme listen med søk og filter, også i demoen. Skjulte spill holdes utenfor.
- Du åpner den med knappen «Spillertall» på siden «Statistikk». Verken nøkkel eller innlogging trengs. Steam svarer for ett spill per spørsmål, så et stort bibliotek spørres i små porsjoner spredt over dagen; hvor ofte og hvor raskt bestemmer du.

## ☁️ Se spillagringene i din Steam Cloud og kopier dem til PC-en (3.5.3)

- **Et blikk inn i skyen:** «Spillagringer i Steam Cloud» viser for hvilke spill Steam har filer fra deg, hvor mange og hvor store, også for spill som ikke er installert. Med søk, filter og som CSV-tabell, og for hvert spill listen over filene.
- **Kopier hjemme:** én knapp legger kopier i en mappe på PC-en din, hvert spill i sin egen. Etter det hentes bare nye og endrede filer. Hvis du vil, gjør programmet det av seg selv; det er av til du slår det på.
- **Eldre versjoner blir:** når en spillagring endres, beholdes de tidligere kopiene dine, som standard tre av hver fil. Det som forsvinner fra skyen, blir på PC-en din.
- **Det bare leser:** ingenting i skyen endres, slettes eller lastes opp. Blir disken for full, stopper kopieringen i tide og sier fra.
- **På Android og iPhone:** den samme listen med søk og filter, også i demoen, og en knapp som får PC-en til å kopiere ett spill eller alle. Kopiene havner alltid på PC-en, og telefonen ser ingen filnavn.
- Du åpner den med knappen «Spillagringer i Steam Cloud» på siden «Statistikk». Den bruker nettinnloggingen du allerede har satt opp for gratispakkene. Å se koster ett spørsmål til Steam; å kopiere koster ett til for hvert spill med noe nytt.

## 📌 Dine egne notater, vurderinger og tilstander for hvert spill (3.5.5)

- **Hvor var jeg igjen?** «Spillnotater» har et notat for hvert spill: hvor du stoppet, hva som kommer nå, hvilken dør du aldri bør åpne igjen. Med søk i navn og tekster, filtre, festede spill øverst og som CSV-tabell.
- **Din vurdering, din dom:** fem stjerner med halve, 1 til 10 eller 1 til 100; du kan bytte skala når som helst, og ingenting går tapt. På samme sted sier du om et spill er ferdig, satt på vent eller droppet, og «Skambunken» vet det med en gang. En liste viser hva du ble ferdig med, men aldri vurderte.
- **En påminnelse i rett øyeblikk:** hvis du vil, dukker notatet opp når du starter et spill, og til slutt blir du spurt hvor du stoppet. Idlede spill teller ikke. Av til du slår det på.
- **Privat:** notatene blir i programmets mappe. Steam ser dem aldri, de skrives ikke i loggen, og meldinger til telefonen sier bare at det finnes et notat, ikke hva som står i det.
- **På Android og iPhone:** les, skriv, vurder og fest på sofaen, også i demoen. Er notatet endret på PC-en i mellomtiden, overskrives ingenting; du får beskjed i stedet. Telefonen beholder ingen kopi, og du bestemmer hvilke telefoner som får se notatene.
- Du åpner den med knappen «Spillnotater» på siden «Statistikk», eller med «Notat og vurdering» i menyen til et spill. Påminnelser må vite hvilket spill som kjører; der Steam ikke sier det, virker notatene likevel.

## 🛍️ Spillene dine fra andre butikker, sammenlignet med Steam (3.5.6)

- **Hvor eier jeg hva?** «Spill fra andre butikker» viser hva du eier hos Epic, GOG og Amazon, lest fra Epic Games Launcher, GOG Galaxy, Heroic og Amazon Games. Har du koblet Xbox, Ubisoft eller andre kontoer til GOG Galaxy, er spillene deres også med. Med søk, filtre, timene dine og som CSV-tabell.
- **Ikke kjøp det to ganger:** listen merker hva du også har på Steam, og hva som er på Steam-ønskelisten din selv om du allerede eier det et annet sted.
- **Ærlig om navn:** sammenligningen går etter navn. Er bare utgaven annerledes, som «Ultimate Edition», står det «sannsynligvis», og remastere forblir egne spill. Deler to spill bare et navn, avslutter et høyreklikk sammenligningen.
- **En melding hvis du vil:** når du eier et spill to ganger, eller når du allerede eier et ønske et annet sted. Av til du slår den på.
- **På Android og iPhone:** den samme listen med søk og filtre, også i demoen. Mapper sendes aldri, skjulte spill holdes utenfor, og du bestemmer hvilke telefoner som får se den.
- Du åpner den med knappen «Spill fra andre butikker» på siden «Statistikk». Bare filer som launcherne har på denne PC-en, leses: ingen innlogging, ikke noe internett, og ingenting endres der. En launcher som ikke er installert, hoppes ganske enkelt over.

## 🤝 Programmer som starter og slutter med spillene dine (3.5.8)

- **Hjelperne dine blir med:** OBS, Discord, et moddprogram eller ditt eget skript starter av seg selv når du begynner å spille, og lukkes igjen når du er ferdig. Etter spillet er det en kort ventetid, så et krasj ikke tar alt med seg.
- **Egen plan for hvert program:** for alle spill, alle unntatt noen, eller bare bestemte; sammen med spillet eller etter det (fint for en sikkerhetskopi); med forsinkelse, startalternativer, egen mappe og minimert (Windows).
- **Det lukker høflig:** la stå åpent, be om å lukke, eller lukk med makt om nødvendig. Et program som allerede kjørte fra før, lukkes aldri.
- **Bare virkelig spilling teller:** spill som bare idles, starter ingenting.
- **På Android og iPhone:** du ser hvilke programmer som er åpne, og hva som skjedde sist, også i demoen, og kan slå hvert av dem på eller av. En telefon kan verken legge til eller starte et program, og den ser aldri en fil eller mappe.
- Du åpner den med knappen «Programmer til spillene dine» på siden «Statistikk»; «Start med dette spillet» i menyen til et spill tilordner ett raskt. Et program som ber om administratorrettigheter, startes ikke; det står i historikken.

## 🧩 Hold øye med og lagre Workshop-moddene dine (3.5.9)

- **Se hva moddene dine driver med:** «Workshop-modder» viser hver modd fra Steam Workshop på denne PC-en: hvilken som har en oppdatering, hvilken som er endret siden du sist spilte, og hvilken som er forsvunnet fra Workshop. Med søk, filtre, størrelse og som CSV-tabell.
- **Behold det som ville gått tapt:** når en opphavsperson sletter en modd, fjerner Steam den før eller senere fra PC-en din også. Hvis du vil, kopierer programmet moddene dine til en mappe du velger, før det skjer: alle, bare dem til bestemte spill, eller bare dem som nettopp er forsvunnet.
- **Veien tilbake etter en dårlig oppdatering:** behold opptil 20 eldre versjoner av hver modd, til den dagen en oppdatering ødelegger spillagringen din.
- **Ingen falsk alarm:** en forsvunnet modd meldes først etter et nytt blikk, og påstår Steam at flere modder, og med dem alle du har, forsvant på én gang, tror ikke programmet på det. Meldinger om forsvunne modder eller oppdateringer er av til du slår dem på.
- **På Android og iPhone:** den samme listen med søk og filtre, også i demoen. Du kan starte et nytt blikk eller en kopi derfra; filene blir alltid på PC-en, og mapper sendes aldri.
- Du åpner den med knappen «Workshop-modder» på siden «Statistikk». Ingen nøkkel og ingen innlogging trengs. Programmet kopierer bare det Steam allerede har lastet ned, og endrer ingenting i Steams mapper.

## 📔 En dagbok over det du virkelig har spilt (3.4.1)

- **Uten idlingen:** Steam legger sammen spilling og idling, så timene der sier lite her. Dagboken noterer hvert spill som kjører uten at dette programmet har startet det, med begynnelsen og slutten.
- **De virkelige timene dine, fra første dag:** listen «Ekte timer i biblioteket» trekker idlingen dette programmet kjenner til, fra timene hos Steam, for hvert spill og for hele biblioteket.
- **Fire lister og et diagram:** spill, dager, økter og ekte timer, for i dag, 7 dager, 30 dager, et år eller alt, ved siden av den samme tiden før. Du kan søke i dem og lagre dem som CSV-tabell.
- **Dine regler:** økter som er for korte, eller så lange at du glemte å lukke spillet, teller ikke; korte pauser hører til økten; en natt med spilling kan høre til kvelden før; enkeltspill holdes utenfor. Du kan slette økter eller la gamle bli glemt.
- **Meldinger, hvis du vil:** en påminnelse om en pause, et ord når dagsgrensen din er nådd, og en oppsummering hver uke eller måned. De er av til du slår dem på.
- **Også på Android og iPhone:** siden «Spilldagbok» i biblioteket viser de samme listene. Telefonen beholder ingenting av det og kan ikke slette noe.
- Du åpner den med knappen «Spilldagbok» på siden «Statistikk»; valgene står under «Spilldagbok» i innstillingene. Økter noteres på Windows og Linux mens programmet kjører. På en Mac sier ikke Steam hvilket spill som kjører, så der virker bare de ekte timene. Idling fra før programmet førte notater er ikke kjent og teller som spilt.

## 👥 Sammenlign med venner (3.1.2)
Spilletiden din ved siden av Steam-vennenes: alle timer, de siste to ukene og hvert spill dere har felles. Appen ser bare det Steam viser til alle; lukkede profiler står som private. Det den leser, blir på denne PC-en.

- **Tre visninger:** «Venner» viser alle etter timer, med plassen din og hvem som er rett foran og bak deg. «Én venn» setter deg ved siden av én person, spill for spill. «Spill for spill» viser plassen din blant alle venner som eier det samme spillet.
- **Samme regel for alle:** dine egne timer spørres på samme måte som vennenes, så ingen får forsprang. Mens spill kjører, fortsetter timene dine å vokse i listen.
- **Her finner du det:** knappen «Sammenlign med venner» på siden *Statistikk*. Appen spør om én venn etter den andre, høyst én gang om dagen hvis du ikke vil ha det før. Enkeltpersoner kan utelates, enkeltspill også.

## 🏅 Sammenlign prestasjoner (3.2.6)
Prestasjonene dine ved siden av Steam-vennenes: alt samlet, venn for venn og spill for spill, ned til hver enkelt prestasjon. Appen ser bare det Steam viser til alle. Det den leser, blir liggende på denne PC-en; utover det kan bare de sammenkoblede telefonene dine vise det.

- **Tre visninger:** «Venner» rangerer alle etter opplåste prestasjoner, spill på 100 % eller gjennomsnittlig fullføring. «Én venn» setter deg ved siden av én person, spill for spill, og kan vise bare spillene der en av dere har flere. «Spill for spill» viser plassen din i hvert spill og hvem som har flest.
- **Helt ned til den enkelte prestasjonen:** dobbeltklikk på et spill for å se hver prestasjon, hva som skal til, hvor sjelden den er i hele verden, og siden når hver av dere har den. Det bare vennen din har, kommer først. Tekstene til skjulte prestasjoner forblir skjult hvis du ikke vil se dem.
- **Skånsomt mot Steam:** ett spørsmål dekker opptil 100 spill, og senere spørres bare spill med ny spilletid på nytt, høyst hver tredje dag hvis du ikke vil ha det før. Pause, antall venner og alder kan stilles inn.
- **Her finner du det:** knappen «Sammenlign prestasjoner» på siden *Statistikk*. Venner og spill du har utelatt fra timesammenligningen, er utelatt her også.
- **På Android og iPhone også:** «Sammenlign prestasjoner» på statistikksiden i appen og på siden til hvert spill: topplisten, én venn og hver prestasjon i et spill med datoen. Du bestemmer på PC-en hvilke telefoner som får se det (`remote_friend_achievements`): som for timene, alle, dem med «Styre», bare administratortelefoner eller ingen. Det er kryptert underveis, og telefonen lagrer ingenting av det.

## 🎲 En spillkveld med Steam-vennene dine (3.6.7)

- **Hva kan vi alle spille i kveld?** Kryss av for hvem som er med, så viser «Spillkveld» flerspillerspillene til hele gruppen: hvem som har dem, hvor mange timer dere har til sammen, anmeldelsene og prisen. Lagre gruppen, så er ett klikk nok neste gang.
- **Ikke bare det alle har:** spill med Remote Play Together trenger ett eneste eksemplar for dere alle. Gratisspill og spill som bare én av dere mangler, står også i listen, med hvem som mangler dem, og hva de koster. Programmet kjøper aldri noe.
- **Skreddersydd for kvelden:** på nett, samarbeid, mot hverandre, i samme sofa eller i lokalnettet; nytt for alle eller kjent for alle; etter timer, anmeldelser, navn eller pris. Blir dere likevel ikke enige, avgjør loddtrekningen, og listen går til chatten deres som tekst.
- **Det gjettes ikke på noen:** den som skjuler spillene sine på Steam, nevnes, men telles ikke. Butikken spørres om spill, aldri om personer. Steam sier ikke hvor mange som får plass i et spill, så se på butikksiden før dere alle installerer det.
- **På Android og iPhone:** de samme gruppene, filtrene og loddtrekningen, også i demoen. Du bestemmer på PC-en hvilke telefoner som får se det (`remote_night`): som for timene, alle, dem med «Styre», bare administratortelefoner eller ingen. Navnene reiser kryptert, og telefonen lagrer ingen av dem.
- Du åpner den med knappen «Spillkveld» på siden «Statistikk». Den bruker din gratis Steam Web API-nøkkel. Personer og spill du har utelatt fra sammenligningen med venner, holdes utenfor her også.

## 🔎 Butikksøk (1.4.9)
Egen hovedfane etter **📊 Statistikk**: søker gjennom hele den hurtigbufrede Steam-katalogen (~200 000 apper) uten nett. Filtrer etter type, pris, rabatt, prestasjoner, vurdering, utgivelsesdato, plattformer, Steam Deck, merkelapper, kategorier, utvikler og utgiver – eller skriv en søkelinje som `trophies>=5000 price<=2`. **Skjul spill du eier** er på som standard. Forvalg: *over 5000 prestasjoner*, *billigste spill for antallet spill* (ekte betalte spill, ingen gratisspill, sortert etter pris), *godt vurdert og billig* og flere; lagre dine egne. Kolonner, sortering og grensen for antall treff ligger i *visningsvalgene*; eksporter som CSV. Første gang henter katalogen de ekstra feltene én gang (omtrent 25 minutter i bakgrunnen).

**I butikksøket (1.9.0):** to nye kolonner, *Gjennomspillingstid* og *ProtonDB* (hvor godt et spill kjører på Linux og Steam Deck). Begge kan sorteres, filtreres i skjemaet og skrives i søkelinjen, for eksempel `deck:verified beat<=10` eller `proton:gold`. Knappen *Last inn gjennomspillingstider og ProtonDB* spør for spillene i det gjeldende søket.

- **Pakker ved siden av Spill i butikksøket:** hver bunt og pakke på Steam (omtrent 49 500) med antallet spill, hvor mange av dem som er nye for deg, og prisen per nytt spill. Ferdige søk som *Billigst per spill* eller *Alt opptil 1 €*, filtre og sortering følger med. Den første innlastingen tar omtrent ti minutter, deretter er listen der med en gang. (2.1.1)
- **Merk og samle:** kryss av for spill og pakker i begge listene, for eksempel alle til 49 cent, så legger *Legg i handlevognen* dem i Steam-handlevognen din sammen. Før det ser du listen med dagens priser. Det du eier, og det som allerede ligger i handlevognen eller i en merket pakke, utelates.
- **Programmet betaler aldri:** det fyller bare handlevognen. Kjøpet fullfører du selv på Steams side.
- **En ærlig merknad:** innlasting av pakker og priser er testet med det virkelige Steam. Å fylle handlevognen til en innlogget konto er så langt bare testet med et simulert Steam.

- **Pakkekatalog:** valgene for hurtigbufferen har en ny blokk under Steam-katalogen. *Hurtigbufre hele pakkekatalogen* spør Steam om hvert pakkenummer som finnes, og tar vare på svarene i `steam_cache.db`: navn, pris, innhold og rabatt for alt i butikken, pluss det Steam røper om pakker utenfor butikken. Om mange av dem sier Steam bare at de finnes. (2.1.9)
- **I ditt tempo:** du starter, setter på pause og oppdaterer den uavhengig av alt annet. Den første runden tar omtrent fem til seks timer; etter en pause eller en omstart fortsetter den på samme sted. Den er av til du slår den på, og du velger hvor mye som lastes inn.
- **Holder seg fersk av seg selv:** pakker som står i Steams liste over endringer, spørres på nytt i løpet av minutter. I tillegg er det korte runder etter regelen i hurtigbuffertabellen og en fullstendig hver 30. dag. Å oppdatere sletter aldri noe.
- **Pakkesøket er med:** mens katalogen er på, bruker pakkesøket listen dens og laster ikke lenger inn sin egen.

## 🔎 Søk i hver kolonne (0.5.9)
Hver tabell har et søkefelt per kolonne: tekst, `!word` (uten), `>20`, `<5`, `5..10`, `a | b` (eller).

## Nytt til Discord, Telegram og mer (2.6.0)

Alt er av til du slår det på, og du bruker dine egne kontoer; det finnes ingen felles tjeneste imellom. Discord og Telegram kan lese det som sendes dit. Adresser og tokener lagres kryptert og dukker aldri opp i loggen.

- **Fire steder til for nyhetene:** Discord, Telegram, Home Assistant og hvilken som helst egen webhook (n8n, Node-RED, Slack …). Ferdige spill, stopp, gratispakker, Steam-arrangementer, internettbrudd og morgenrapporten går dit, også uten telefon.
- **Alle bruker sin egen tilgang:** det er ingen felles tjeneste imellom, og alt er av til du slår det på. Adresser og tokener lagres kryptert og sladdes i loggen.
- **Hvert sted har sine egne regler:** hvilke meldinger, med eller uten navn på spill, stille eller ikke. Stilletid, samling og en daglig grense gjelder for alle. Home Assistant og din egen adresse kan også få et jevnlig livstegn.
- **Test før du stoler på det:** hvert sted har en testknapp og sier med enkle ord hva som er galt. Telegram-chatten finnes med et trykk på en knapp. Henger én tjeneste, fortsetter de andre og spillene.

### Discord

1. I Discord: høyreklikk på kanalen din → Edit Channel → Integrations → Webhooks → New Webhook.
2. Kopier adressen til webhooken og lim den inn ovenfor.
3. Send en test, og slå det så på.

### Telegram

1. I Telegram skriver du /newbot til @BotFather, velger et navn og limer inn tokenet ovenfor.
2. Åpne den nye boten din, trykk på Start og skriv hva som helst til den.
3. Trykk på «Finn chatten min», send en test, og slå det så på.

### Home Assistant

1. I Home Assistant åpner du profilen din → Security → lag et langlivet tilgangstoken og lim det inn ovenfor. Veien «webhook» trenger ikke noe token, bare ID-en til webhook-utløseren.
2. Send en test, og slå det så på.
Som hendelse (steam_idle_message) eller webhook kan automatiseringene dine reagere på type, tittel og tekst.

### Din egen adresse (webhook)

For alt annet som tar imot en webhook, for eksempel n8n, Node-RED, Slack, Mattermost eller ditt eget skript. Utenfor hjemmenettverket ditt må adressen begynne med https.

## 🌐 En nettleserutvidelse som viser på Steams sider hvor langt et spill er kommet her (2.7.8)

- **En boks på siden til spillet:** i butikken, i fellesskapet og ved samlekortene ser du timer, mål, prestasjoner og om spillet kjører. Ett klikk starter eller stopper det. Står det på gratislisten din, sier boksen det.
- **Små merker på bilder:** i søket, i lister og på startsiden bærer hvert spill i biblioteket ditt timene sine. ▶ = kjører, ✓ = målet nådd.
- **Pris og laveste pris (3.2.3):** på butikksiden til et spill du ikke eier ennå, viser boksen dagens pris, den laveste prisen noensinne med dagen sin, og hvor langt fra hverandre de er. Ved den laveste prisen blir den grønn. Det krever din egen gratis IsThereAnyDeal-nøkkel i prisinnstillingene til programmet.
- **Uten nøkkel:** boksen viser den laveste prisen programmet selv har sett, og siden når det har fulgt med. Den påstår ikke at dette var den laveste noensinne.
- **Kan stilles inn:** slå den av i programmet eller i utvidelsen, vis den også for spill du eier, og velg hvor nær den laveste prisen boksen blir grønn.
- **Hva ting er verdt (3.6.4):** i markedssøket og i lageret ditt viser et lite skilt på hver gjenstand hva du ville fått for den etter gebyrer, og hvor mange du har. Verdiene kommer fra det programmet allerede vet, så en full side koster ikke Steam ett spørsmål. «≈» merker en omtrentlig verdi fra listen over hele markedet.
- **Gjenstanden du har siden til åpen:** pris, hva du får etter gebyrer, hvor mange du eier, endringen over 30 dager og et år, spennet det siste året og salgene de siste 24 timene.
- **Lageret ditt:** lagersiden viser hvor mange gjenstander du har, og hva de innbringer etter gebyrer.
- **Merker:** på siden til et merke henter et klikk hva de manglende kortene til neste nivå og til det høyeste nivået koster. Den neste knappen åpner Steams egen kjøpsside med de kortene.
- **Bare å se på:** utvidelsen kjøper, selger eller bekrefter aldri noe, det gjør du på Steam. Hver del kan slås av, og du velger hvilket beløp merkene viser, og fra hvilket beløp de dukker opp.
- **Ikonet i nettleseren:** det viser hvor mange spill som kjører. Klikk på det for å se dem, for å stoppe enkelte og for å starte eller stoppe spilletid.
- **Slik får du den:** Innstillinger → Nettleserutvidelse → «Sett opp utvidelsen» viser de tre trinnene. Den virker i Chrome, Edge, Brave, Opera, Vivaldi og Firefox. Utvidelsen er ikke i butikkene til nettleserne ennå, så du laster den inn fra en mappe; etter en oppdatering av programmet fornyer den seg selv. Firefox glemmer den når den lukkes.
- **Privat:** den snakker bare med programmet på samme PC, med sin egen nøkkel. Den ser verken passord eller Steam-innloggingen din og kan ikke låse opp prestasjoner. Hvis du vil, får den bare se.

## 🔤 Velg skriften din: 60 følger med, over 1800 til ved behov (3.6.1)

- **Hver del sin egen skrift:** under «Utseende» → «Skrifter» velger du hva tekst, overskrifter, lister og kode skrives med. Vinduet endrer seg med en gang, og ett klikk henter tilbake den vanlige skriften.
- **En liste som takler tusener:** hvert navn er skrevet med sin egen skrift, til og med før du laster den ned. Søk og filtrer etter type, opphav og skriftsystem, og prøv din egen setning i hvilken som helst størrelse.
- **Last bare ned det du liker:** 60 familier følger med programmet. Over 1 800 gratis fra Google Fonts kan lastes ned én om gangen med «Last ned», alltid kontrollert og med lisensen sin.
- **Din egen samling:** med «Egne mapper» viser du programmet skriftmappene dine. De leses bare, ingenting i dem endres eller kopieres.
- **Ingen tomme firkanter:** det en skrift ikke kan skrive, som arabisk, hindi eller japansk, skrives av en annen som passer. For 19 skriftsystemer følger små Noto-skrifter med i tilfelle systemet ditt ikke har noen.

## 🎲 Skriftterningen: en annen skrift med noen minutters, timers, dagers, ukers eller måneders mellomrom (3.6.6)

- **En overraskelse etter timeplanen:** med «Bytt skrift tilfeldig» under «Skrifter» trekker vinduet en ny skrift hvert 20. minutt, hver 3. dag eller én gang i måneden, som du vil. Det er av til du slår det på.
- **Dine regler:** velg hvilke skrifter som er med (de medfølgende, favoritter, de på denne PC-en eller alle), hvilke typer, og om alt endres, bare overskriftene, eller hver del for seg. Ingen skrift kommer to ganger før alle har hatt sin tur.
- **Alltid en vei tilbake:** «Hent tilbake skriften min» i merknaden, i menyen i systemstatusfeltet eller Ctrl+Shift+F henter tilbake din egen skrift med en gang. De knappene er alltid skrevet med den vanlige skriften, selv om terningen slo hieroglyfer.
- **Den er ikke i veien:** bare skrifter som kan skrive språket ditt, er med, ingenting lastes ned fra internett, og et bytte venter mens du skriver, ruller eller svarer på et spørsmål. Idlingen merker ingenting av det.
- **Prøv skrifter med din egen tekst:** under «Skrifter» kan testteksten din vises i hver rad i listen («I listen også»), med ferdige prøver for bokstaver og tvillinger som 0 og O. Merk de beste med en stjerne.
- **Egne sider:** innstillingene slutter nå med «Skrifter» og, under den, «Språk». Språk hentes og fjernes rett der, uten et vindu til, og dialekter får sin egen liste.
