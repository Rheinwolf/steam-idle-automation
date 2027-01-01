# Spilletid ⏱

## Spilletid bygges av blokker, på en egen side (3.1.7)

En plan består av blokker som kjører etter hverandre. Hver blokk sier hvilke spill, hvor lenge og i hvilken rekkefølge.

- **Hvilke spill?** Alle spill / Betalte spill / Gratisspill
- **Hvor lenge?** Fast: til hvert spill har … timer / Tilfeldig: hvert spill sine egne timer fra … til … / Hvert spill … timer, uansett hva det har / Til prisen per time er lav nok / Pris per time, spill uten pris fast / Så lenge det tar å fullføre spillet / Bare noen minutter, så ingen forblir «aldri spilt» / Til jeg stopper det
- **Og deretter?** Neste blokk først når alle er ferdige / Neste blokk bruker ledige plasser med en gang

- **Blokker i stedet for en lang liste med innstillinger:** hva som kjører, hvor lenge og i hvilken rekkefølge, stilles nå inn på selve siden Spilletid. En plan består av blokker som kjører etter hverandre, for eksempel: først betalte spill opp til 36 til 384 timer, deretter hvert gratisspill opp til 10 timer. Du kan ha flere planer og bytte mellom dem.
- **Tilfeldige timer som ser ekte ut:** hvert spill får sitt eget mål mellom to tall du velger, fra 1 minutt til 1 million timer. Et lite nevralt nettverk som har lært av ekte spilletider, triller terningen: de fleste spill holder seg nær den nedre enden, noen få blir favoritter. Det kjenner også den vanlige spilletiden for 4623 spill. Alt er inne i programmet, ingenting spørres på internett.
- **Ny rekkefølge:** mest fremdrift først, regnet i prosent av målet.
- **Innstillingene dine flytter med av seg selv:** den første starten gjør dem om til en plan som gjør det samme som før. Den gamle filen blir liggende ved siden av som `config.before-plans.json`. Hver Steam-konto har sine egne terninger.
- **Android og iPhone:** de samme blokkene åpnes fra siden Spilletid i appen.

## Skjul enkeltspill i hver liste (3.2.2)

- **Ute av syne:** høyreklikk på et spill og velg «Skjul spillet». Det forsvinner fra listene, og i noen sekunder bringer ett klikk det tilbake. En linje under listen sier hvor mange spill som er skjult, og åpner en side der du skjuler eller viser mange på én gang.
- **Det kjører videre:** et skjult spill idler fortsatt og teller fortsatt i summene. Det er forskjellen fra utelukkelseslisten, som stopper et spill, men fortsetter å vise det.
- **Ditt valg:** skjul bare noen steder (spilletid og prestasjoner; statistikk, rapporter og verktøy; lagringer, skjermbilder og Workshop; telefon, stemme og KI), vis et skjult spill mens det kjører, la skjulte spill være helt i fred, eller ta dem ut av summene. Hver Steam-konto har sine egne skjulte spill.
- **Android og iPhone:** trykk på et spill, så «Skjul spillet». Siden *Lister* viser hvor mange som er skjult, og bringer tilbake ett eller alle.

## Slik virker det

For hvert spill starter programmet en liten, usynlig hjelpeprosess. Hjelperen sier til Steam «jeg er spill 12345» gjennom Steams eget bibliotek – Steam viser spillet som *kjører* og teller spilletid. Det ekte spillet startes aldri, ingenting lastes ned, spillet trenger ikke engang å være installert.

Som en jakke på en stol på kafé: plassen regnes som opptatt, selv om ingen spiser.

## Hvilke spill kjører?

Køen inneholder hele biblioteket ditt – kjøpte spill, gratis lisenser, installerte apper/verktøy og AppID-er du la til for hånd – **minus**:

- spill som allerede har nådd **spilletidsmålet**,
- spill på **utelukkelseslisten** (antijuks/flerspiller som standard),
- spill som fortsatt kan **refunderes** (refusjonsvern, se nedenfor),
- spill du hoppet over med høyreklikk.

- **Faner over spilletidslisten:** *Alle*, *Åpne*, *Ferdig* og *Hoppet over*, hver med antallet spill, akkurat som Prestasjoner og Gratispakker.
- **Alltid i sanntid:** et spill som når målet sitt, flytter fra *Åpne* til *Ferdig* av seg selv. Den valgte rekkefølgen blir, og Spilletid og Prestasjoner husker hver sin fane.

## Mål og grenser

| Innstilling | Betydning |
|---|---|
| Spilletidsmål (`skip_above_hours`) | hvert spill kjører til det har så mange timer (pluss ~6 minutter for sikkerhets skyld), og stopper så. `0` = ikke noe mål |
| Timer per spill (`hours_per_game`) | øvre grense for én kjøring, `0` = ingen grense |
| Spill samtidig (`max_parallel`) | 1–32, standard 30 |
| Rekkefølge (`playtime_order`) | færrest timer igjen først (standard), flest igjen, navn A–Å / Å–A, tilfeldig |
| Målmodus (`target_mode`) | `hours` = ett fast mål, `price` = per spill til **prisen per time** når et mål (siden 0.8.3) |

**Pris per time (0.8.3):** et spill som kostet 0,49 €, kjører til 0,49 € ÷ timer rundes av til 0,00 € → 98 t. En øvre grense (`price_max_hours`) hindrer at dyre spill trenger tusenvis av timer. Priskilder: vanlig Steam-pris, gjeldende pris, laveste pris noensinne (IsThereAnyDeal, egen gratis nøkkel) eller dine egne priser (høyreklikk › *Sett min egen pris*, eller CSV-import).

**Kombinert (1.0.8):** `target_mode` = `combo` idler spill med en pris til målet for pris per time, og alt uten pris (gratisspill, apper, verktøy) til det faste spilletidsmålet. Med spilletidsmål 0 kjører bare spill med en pris.

**Idle så lenge som folk trenger for å fullføre spillet (1.6.4, `target_mode` = `beat`):** hvert spill kjører til det har den tiden folk trenger for å fullføre det: historien, historien med ekstra eller 100 %. En prosentandel, ekstra timer og en nedre og øvre grense justerer den. Fra IGDB, spilldatabasen til Twitch, med din egen gratis nøkkel, eller fra deg: høyreklikk på et spill eller importer en CSV-fil. Dine egne tider vinner alltid. HowLongToBeat lar ikke programmer lese tidene sine, så høyreklikkmenyen åpner bare søket der i nettleseren.

**Endring i sanntid (1.0.8):** alle fire måltypene (fast spilletid, endeløs med begge verdiene 0, pris per time, kombinert) kan byttes mens Spilletid kjører; programmet spør først og starter så bare på nytt de spillene som kjører og får en annen gjenværende tid.

## Delte plasser (spilletid + prestasjoner) (1.6.6)

Spilletid fyller hver plass. Når spill med nye prestasjoner venter, tar så mange spilletidsspill som trengs pause, prestasjonene låses opp, og plassen går tilbake. Begge modusene må kjøre.

- **Av som standard, alt kan stilles inn:** antall plasser, hvilket spill som gjør plass (som standard det lengst fra målet sitt), fra hvor mange ventende spill, beskyttelse av nesten ferdige spill, hvor snart plassen går tilbake, og en ekstra grense for langsomme opplåsinger. Flere prestasjonsspill samtidig låner like mange plasser. Spill på pause fortsetter først (`slot_share*` i `config.json`).
- Idles spillet som venter, allerede selv, bruker det sin egen plass.
- Alle 32 plassene er tatt: et spill du selv starter, får ingen spilletid. Senk tallet eller slå på pausen mens du spiller.

### Det riktige spillet gjør plass for Prestasjoner (2.2.7)

- **Et nesten ferdig spill venter ikke lenger:** mens Spilletid låner bort plasser til Prestasjoner, er det nå alltid spillet lengst fra målet sitt som tar pause. Etter en omstart, for eksempel for en oppdatering, kunne et spill med noen få minutter igjen vente mens et med mange timer igjen kjørte videre. Nå bytter de to plass, og spillet på pause fortsetter først så snart en plass er ledig. Spill du har startet for hånd, beholder plassen sin.
- **Standarden for alle:** *Lengst fra målet sitt* er standard for spillet som gjør plass, også for nye installasjoner. Har du valgt et annet spill eller en annen rekkefølge i innstillingene, blir det som det er, og ingenting bytter plass.

## Spillelister og bare betalte spill (2.0.8)

En spilleliste har plass til 32 favoritter. Én knapp starter dem, og de kjører til du stopper dem. Steam teller ikke mer enn 32 spill samtidig.

- **Spillelister:** legg opptil 32 favorittspill i en liste med navn, trykk på én knapp, så kjører de til du stopper dem. Så mange lister du vil; et høyreklikk på et spill legger det til i en.
- **Bare betalte spill:** da tar Spilletid bare spill som har en pris, på Steam eller skrevet inn av deg. Gratisspill, titler uten pris og spill lånt fra familien holdes utenfor.
- **Ditt valg:** i stedet for å kjøre til du stopper dem, kan en liste også gå opp til et antall timer per spill. Rekkefølge, spill samtidig og utelukkelseslisten kan stilles inn for hver liste. Du kan bytte mens spill kjører.
- **Hva som kjører:** *Hele biblioteket* / *Bare betalte spill* / *Spillelister* → *Rediger spillelister …* → *Start dette nå*
- **Hvor lenge:**
  - til du stopper det
  - til hvert spill har X t
  - X t per spill, så stopp
  - målet fra innstillingene
- **Kjør også spill fra utelukkelseslisten:** Forsiktig: den listen inneholder nettspill med antijuks, som Counter-Strike 2. De holdes utenfor hvis du ikke vil ha det annerledes.

## Gratisspill og betalte spill idles etter hverandre, og du velger den første listen (3.0.3)

- **To tabeller, den ene over den andre:** under «Hva som kjører» finnes nå «Gratisspill først, deretter betalte spill» og «Betalte spill først, deretter gratisspill». Hver type har sin egen tabell, de blandes aldri. Den nederste starter først når den øverste er ferdig. Rekkefølgen du valgte, for eksempel nærmest målet først, gjelder inne i hver tabell.
- **Bare én type:** «Bare gratisspill» er nytt, ved siden av «Bare betalte spill».
- **Spill hvert spill i noen minutter:** ingen spill forblir «Aldri spilt». Hvert kjører til det har 5 minutter, så starter det neste. Du velger minuttene selv (1 til 600) under Innstillinger → Spilletid, og det virker for gratisspill eller betalte spill alene eller den ene typen etter den andre.
- **Listen du vil ha, med en gang:** Innstillinger → Generelt → «Første liste i en visning» bestemmer hvilken fane som er valgt når du bytter til Spilletid, Prestasjoner eller Gratispakker. Den begynner med «Alle», velg «Åpne», så slipper du å klikke deg over igjen. Hver visning kan være forskjellig, og telefonappen følger med.
- **Dine egne regler:** velg hvor spill uten pris og spill lånt fra familien hører hjemme, og om den nederste tabellen får bruke plasser den øverste lar stå tomme. Linjen mellom tabellene kan dras.

## Hva spiller jeg i dag? (2.8.0)

Terningen velger noe fra ditt eget bibliotek, så du for én gangs skyld kan spille i stedet for bare å idle. Du bestemmer hva som kan komme opp.

- **Terningen avgjør:** den nye knappen på siden Spilletid trekker ett til seks spill tilfeldig og viser bilde, egne timer, gjennomspillingstid og anmeldelser. Derfra spiller eller installerer du, åpner butikksiden, idler spillet eller legger det på en spilleliste. «Aldri mer» holder et spill ute for godt.
- **Bare virkelig spilling teller:** tiden dette programmet har idlet, trekkes fra. Derfor teller et spill med 100 idlede timer som du aldri har sett, fortsatt som «aldri ordentlig spilt».
- **Du jukser med terningen:** nye, påbegynte eller glemte spill, alene eller sammen, sjanger, gjennomspillingstid, anmeldelser, installert eller ikke. Under «Avansert» finner du hva som kommer oftere, hvor lenge et forslag ikke gjentas, og egne betingelser som i reglene for samlinger.
- **Godt å vite:** gjennomspillingstider trenger din egen gratis IGDB-nøkkel. Spill som mangler detaljer, er bare med når du ber om det. Bare idling registrert av dette programmet kan trekkes fra, ikke idling fra andre verktøy.

## Selvdestruksjonsmodus (2.6.6)

- **Hele biblioteket på én gang, på ordentlig:** *Spilletid → Hva som kjører → Selvdestruksjonsmodus*, eller den røde knappen på den første siden i telefonappen. En ildrød advarsel viser hvor mange spill det er for deg, og «Start» er låst i minst 120 sekunder, på PC-en og på telefonen. PC-en måler tiden selv.
- **En logg som overlever krasjet:** hver linje går rett på disken: hvert spill som starter, pluss minne, prosessor og handles hvert sekund. Etter et krasj viser appen hvor lenge PC-en din overlevde, hvor mange spill som kjørte, og hvilket som var det siste.
- **Sikkerhetsnettet:** før starten kopierer appen innstillinger, lister og databaser. «Stopp alt» virker alltid, også fra telefonen. Modusen starter eller fortsetter aldri av seg selv etter et krasj, en omstart eller en oppdatering, og den låser ikke opp noen prestasjoner.
- Dette er ingen simulering. Spilletiden din blir kanskje lagret, men PC-en kan fryse eller krasje med blåskjerm. Lagre alt og lukk alle andre programmer FØR du starter. Det er kjent at Steam teller 32 spill samtidig. Om det teller flere, er ikke bevist. Spill du har utelukket, lånt eller fortsatt kunne refundere, holdes utenfor.

### Selvdestruksjonsmodus: installerte spill på ordentlig, og ingen telefon får starte den (3.0.2)

- **Nå også på ordentlig:** under «Type selvdestruksjon» velger du hva som starter: «Hele biblioteket idler» (som før), «Alle installerte spill på ordentlig» eller «Begge: de installerte på ordentlig, resten idler». Ekte spill åpnes med vinduer, grafikk og lyd. Å stoppe lukker dem, med makt om nødvendig: fremdrift som ikke er lagret, er borte.
- **Ingen telefon får starte den, ikke engang en administratortelefon:** slik er det fra starten. I stedet for den røde advarselen viser telefonen en grønn side: «Puh, flaks! Du kan ikke starte denne modusen på avstand. PC-en din lever videre.» Bare PC-en kan tillate det, med «Telefoner får starte denne modusen». Å stoppe virker alltid.
- **Tillater du det, advarer begge:** den røde advarselen på telefonen er som før. PC-en viser den også, med navnet på telefonen, tidtakeren og en «Desarmer»-knapp.
- «På ordentlig» betyr: Steam starter spillet som om du hadde klikket på Spill. Programmer, verktøy og spill som fortsatt trenger en oppdatering, holdes utenfor, og det gjør også alt som beskyttelsene stenger ute. Spill som kjører gjennom en annen launcher, må du kanskje lukke selv.

## Du starter selv et spill nummer 33 (1.9.9)

- **Du starter selv et spill nummer 33:** Steam teller høyst 32 spill samtidig. Bruker idlingen alle og du starter et til, sier et Windows-varsel, telefonappen og loggen nå fra, fordi ditt eget spill kanskje ikke får spilletid.
- **Gjør plass (valgfritt):** hvis du vil, trekker idlespillet lengst fra målet sitt seg til side. Det beholder timene sine og fortsetter så snart du lukker spillet ditt. Hvilket spill som går, fra hvor mange spill, hvor snart og hvor ofte du får beskjed: alt kan stilles inn.
- Steam teller høyst 32 spill samtidig, så ditt eget spill får kanskje ingen spilletid. Windows kan holde meldinger tilbake mens et spill kjører i fullskjerm; da finner du dem i varslingssenteret.
- «Ta pause mens jeg selv spiller et spill» er på: da tar alle idlede spill uansett pause.

### Det blir ved 32 spill når du starter et selv (2.1.7)

- **Plass av seg selv:** starter du et spill mens alle 32 plassene er opptatt, trekker idlespillet lengst fra målet sitt seg nå til side av seg selv, som regel i løpet av noen sekunder. Spillet ditt og idlespillene er 32 til sammen igjen, og listen viser det. Når du lukker spillet ditt, fortsetter idlespillet med timene sine. Er «Pause mens jeg spiller et spill selv» på, tar alle idlespill pause som før.
- **Innstillingene dine flytter med:** til nå sa programmet bare fra, hvis du ikke hadde endret det. Ved den første starten byttes hver installasjon til å gjøre plass, én gang. Foretrekker du bare meldingen, velg *Bare si fra* i innstillingene; det valget blir så stående.
- **Ingen 33 etter en oppdatering:** etter en omstart for en oppdatering ga Spilletid plassen til et prestasjonsspill som fortsatt kjørte, til et annet spill, så 33 kjørte en stund. Spill som fortsetter gjennom en oppdatering, beholder nå plassene sine.

## Spill fra Steam-familien (1.6.9)

- **Se hvem som eier spillet:** spill Steam-familien låner deg, vises nå i biblioteket med eieren. En tabell viser hvem som eier, deler og låner hvor mye, og hvilke av spillene dine familien ikke kan spille, og hvorfor.
- **Å idle lånte spill er av som standard:** et lånt spill som kjører, opptar et eksemplar i familien. Når det er slått på, lar programmet være spill som andre har spilt de siste 14 dagene, hvis ikke et eksemplar er ledig. Dager, eksemplarer, spill samtidig og medlemmer som skal utelates, kan stilles inn, og prestasjoner har sin egen bryter (`family_*` i `config.json`).
- **Endret oppførsel:** lånte spill du hadde installert, pleide å kjøre med i det stille. De venter nå til du tillater det. Å starte et enkelt spill for hånd virker alltid.
- **Leser bare:** programmet inviterer ingen, fjerner ingen og godkjenner ingenting. Det trenger Steam-innloggingen, og Steam sier ikke hvem som spiller akkurat nå. Så langt bare testet med etterlignede svar, ikke med en virkelig familie.
- Prestasjoner og spilletid teller for din konto, ikke for eierens. La flerspillerspill med antijuks være i fred: en utestengelse for juks rammer også eieren.
- Eksemplarer teller: hvis familien eier flere eksemplarer enn andre nylig har spilt, er ett ledig, og spillet kan kjøre.

## Mens det kjører

- Listen viser hvert spill med *timer nå / mål*, gjenværende tid og status (kjører, venter, ferdig).
- **Automatisk oppdatering** (standard hvert 3. minutt) laster biblioteket inn på nytt, så nylig innløste spill blir med automatisk.
- **Beredskap:** når alt er ferdig, venter kjøringen på nye spill i stedet for å avslutte (`watch_for_new_games`).
- **Pause mens du spiller** (0.7.2): starter du et ekte spill selv, tar idlingen pause og fortsetter etterpå.
- **Spilling på en annen enhet** (1.5.2): Idlingen tar pause når et spill kjører på din Steam Deck, bærbare PC eller PC nummer to og fortsetter to minutter etter at du lukker det. Spill dette programmet idler selv, teller aldri, selv om Steam også viser dem som «spiller nå».
- **Høyreklikk** på et spill: start bare dette, hopp over, åpne butikksiden, kopier AppID-en, sett en egen pris.

## Snubletråd: overvåk spilletiden (1.9.4)

- **Merker det av seg selv:** hvert 10. minutt spør appen Steam om sine egne timer. Den sier fra når ingenting er lagt til på to timer selv om spill kjører, når enkeltspill utelates, eller når appen og Steam er mer enn 3 timer fra hverandre. Meldingen går til loggen, PC-en og telefonen, og en faren over følger.
- **Knapt noen falske alarmer:** Steam melder ofte sent. Derfor teller bare virkelig kjøretid, en alarm krever flere kontroller på rad, en pause, en PC i hvilemodus eller manglende svar fra Steam starter ventingen på nytt, og appen lærer hvor sent Steam pleier å være.
- **Du velger:** alle grensene ligger i innstillingene under «Snubletråd». Steam Web API-nøkkelen trengs; lånte familiespill kan ikke kontrolleres.

### Snubletråd: hvor mye som mangler, hvorfor, og hvordan det rettes (2.8.6)

- **Ikke mer «noe er galt»:** snubletråden navngir hvert spill som er berørt, med timene i appen, timene hos Steam, avviket mellom dem og tiden siden Steam sluttet å telle. Under står den sannsynlige årsaken, for eksempel et internettbrudd med klokkeslettene, på PC-en og på telefonen.
- **Reparer med ett trykk:** «Start spillet på nytt» avslutter spillet, starter det igjen og tar igjen tiden som mangler. Med «Reparer av seg selv» gjør appen det alene, høyst to ganger per spill; så sier den hva annet som hjelper. Begge kan slås av, og siden viser hva som ble reparert, og om Steam teller igjen.
- **Tidligere alarm:** en oppdatering av appen starter ikke lenger ventingen helt forfra. For et spill som allerede er avsluttet, er 30 manglende minutter nok til en alarm i stedet for tre timer. Begge grensene står i innstillingene.

## Internettbrudd: fortsett å kjøre, sammenlign etterpå (2.5.1)

- **Holder hodet kaldt:** når internett faller ut, merker appen det i stedet for å klage. Spill og prestasjoner kjører videre, bare Gratispakker venter. Én gang i minuttet (kan stilles inn, 1–60) ser den om internett er tilbake.
- **Sjekkliste etterpå:** når PC-en er på nett igjen, sammenligner appen med Steam om spilletid og prestasjoner kom frem, og tar igjen det som mangler. Den måler i stedet for å love: Valve dokumenterer at prestasjoner sendes senere, men sier ingenting om spilletid.
- **Oppslagstavle på telefonen:** neste gang du åpner telefonappen, ligger det én gang en tavle over den: hvor lenge PC-en var borte, hva som kjørte videre, og hva som kom frem. En melding forteller deg når PC-en er tilbake, og hvordan sammenligningen endte.
- **Falsk alarm er borte:** under et brudd tok appen sin egen testforbindelse for et spill du hadde startet («Spacewar»), og startet et annet spill på nytt hvert minutt.

### Kryss av for internettbrudd, slå dem opp senere og se alle IP-adresser (2.8.5)

- **Kvittert ut betyr borte:** merknaden om et brudd har en knapp «Merk som lest». Etter det forsvinner den fra oversikten, på PC-en og på hver telefon. Før ble den stående en hel dag.
- **Historikk over bruddene:** PC-en skriver ned når internett var borte, hvor lenge, og om alt kom frem til Steam etterpå. PC og telefon viser det under «Internett og IP-adresser», med antallet, den samlede tiden og det lengste. Hvor lenge det beholdes, om korte brudd teller, og om det i det hele tatt skrives ned, bestemmer du (*Innstillinger → Hurtigbuffer*).
- **Hvilken enhet som har hvilken IP:** den samme siden viser adressene til PC-en og telefonene dine: hjemmenettverk, mobilnett, VPN, og adressen internett ser, med landet. Et trykk kopierer en. Adressen på internett kommer fra Cloudflare; du kan slå det av.

## Beskyttelse

- **Refusjonsvern** (0.6.3): spill kjøpt for mindre enn 14 dager siden **og** spilt mindre enn 2 timer får være i fred, så idlingen koster deg aldri retten til refusjon.
- **Utelukkelsesliste:** spill med antijuks startes aldri.
- Steam tillater 32 spill samtidig per konto; programmet går aldri over det.

## PC-ens hvile (2.7.9)

PC-en sovner ikke av seg selv mens noe kjører. Når alt er ferdig, kan den gå og legge seg hvis du vil.

- **Ikke mer duppende hode:** så lenge spilletid, prestasjoner, gratispakker eller samlekort kjører, sovner ikke PC-en av seg selv. Skjermen får fortsatt slå seg av, og i det øyeblikket arbeidet slutter, får PC-en sove som vanlig. På batteri er dette av.
- **Et salg teller også (3.2.8):** mens lageret ditt legges ut på markedet, sovner heller ikke PC-en eller slår seg av.
- **Og så lyset av, hvis du vil:** når alt er ferdig, kan PC-en gå i hvilemodus, i dvale eller slå seg av. Av som standard (*Innstillinger → PC-ens hvile*), og etter én gang slår det seg av igjen hvis du ikke vil ha det hver gang.
- **Ingenting går tapt:** først må ingen røre mus og tastatur på 10 minutter, så teller et vindu foran alt annet ned fra 2 minutter: avbryt, senere eller nå. Ingen programmer tvinges noen gang til å lukke; er noe ikke lagret, spør Windows, og PC-en blir på.
- **Hensynsfullt:** det venter mens du spiller, mens et annet program holder PC-en våken (film, nedlasting) og, hvis du vil, i bestemte timer. Kjøringer du har stoppet selv, teller ikke som ferdige. «Stopp alt» på telefonen avbryter det også.
- **Godt å vite:** å lukke lokket eller velge hvilemodus selv virker alltid. På Linux virker avslåing bare på GNOME og KDE, fordi andre skrivebord ikke spør åpne programmer først; macOS har ingen dvale.

## Usynlig for venner (3.2.9)

- Mens spill idles, viser Steam deg som frakoblet for vennene dine. Etterpå kommer den gamle statusen tilbake. Det endrer ingenting på profilen din: timene og de nylig spilte spillene er fortsatt synlige der, slik personverninnstillingene dine tillater.
- **Skjult før det første spillet starter:** statusen din endres først, så følger spillene. Etter det siste spillet kommer den gamle statusen tilbake, også hvis programmet krasjet eller ble lukket i mellomtiden.
- **Av til du slår det på:** *Innstillinger → Usynlig for venner*. Du velger usynlig eller frakoblet, statusen etterpå, for hvilke moduser og mellom hvilke klokkeslett. En status du endrer selv, blir stående.
- «Som før» virker bare hvis Steam forteller programmet statusen din. Gjør det ikke det, skjules ingenting, og det står i loggen. En fast status virker alltid.
- **Også på Android og iPhone:** sidene for spilletid og prestasjoner viser om du er skjult, og «Vis meg nå» eller «Skjul meg igjen» endrer det for denne kjøringen. Alle innstillinger finnes på telefonen også.
- Ellers venter det første spillet høyst 12 sekunder og starter selv om Steam ikke spiller med. (*Start spill først når jeg er skjult*)

## Betalte priser (3.3.0)

- Leser din egen kjøpshistorikk fra Steam, så prisen per time regnes med det du virkelig betalte. Den trenger nettinnloggingen (sessionid og steamLoginSecure). Programmet leser bare: det kjøper eller returnerer aldri noe, og listen blir værende på denne PC-en.
- **Prisen per time regner endelig med pengene dine:** velg «Hva jeg virkelig betalte (kjøpshistorikk)» som priskilde, så bruker målet og statistikken det du betalte på salget, i stedet for full pris. Kjenner ikke programmet igjen et navn, sier du det én gang hvilket spill det er.
- Steam viser bare summen av en handlekurv. Programmet fordeler den og merker slike priser som et anslag (≈).
- **Refusjoner i sikte:** Steam tar tilbake et spill innen 14 dager og med under 2 timer spilletid. Listen viser den siste dagen, og programmet sier fra før den er over, eller når et slikt spill er blitt mye billigere. Du bestemmer og klikker selv i Steam.
- **Også på Android og iPhone:** siden «Betalte priser» i biblioteket viser summer, kjøp og frister, med søk og filtre. Bare administratortelefoner ser den hvis du ikke velger noe annet på PC-en, og telefonen beholder ingenting.

## Hva idling koster i strøm (3.0.9)

- **Et klart beløp i stedet for en følelse:** statistikksiden på PC-en og siden *Spilletid* på telefonen viser hva idling koster i dag, på 7 dager, denne måneden, i år og til sammen. Timer som allerede er registrert, teller også. Mange spill samtidig er fortsatt én PC, så effekten telles bare én gang.
- **Et anslag, og merket som det:** programmet kan ikke måle strømforbruket. Det begynner med typiske verdier (60 W, 0,373 € per kWh) og sier det til du skriver inn dine egne. Endrer du en verdi, regnes fortiden på nytt.
- **Hvis PC-en er på uansett:** da teller bare de få ekstra wattene idlingen trekker, alltid eller på timene og dagene du velger. En annen pris for nattariff er mulig, og 30 valutaer.

## Én knapp stopper alt (1.9.7)

- **Stopp alt:** avslutter alt arbeid som kjører, med ett klikk: spill, prestasjoner, Gratispakker, samlekort, søk og nedlastinger. Programmet blir åpent, og automatiske starter hviler til du starter noe selv.
- **Stopp alt og avslutt:** avslutter alt ordentlig, lagrer og lukker så programmet for godt, med alt i bakgrunnen. I motsetning til X-en flytter det seg aldri bare ned ved siden av klokken.
- **Ditt valg:** hva som stoppes, om det spør først, hvor lenge automatiske starter hviler, og hvor mye tid spill får til å lukke. Begge knappene er også i menyen til ikonet ved siden av klokken.

## 🏆 Ranglistejeger (1.9.5)

- **Samlet spilletid med nedtelling i sanntid:** statistikksiden legger sammen timene i hele biblioteket ditt, frakoblet, og teller ned på sekundet til neste mål: 10 000, 20 000, 50 000 … eller ett for hver 2000 timer, som du vil. Nedtellingen beveger seg bare mens spill kjører.
- **Ditt virkelige tempo:** programmet måler hvor mange timer om dagen som virkelig kommer sammen, i stedet for å regne med 32 spill døgnet rundt. Nås spilletidsmålet ditt før det neste målet, sier det fra. En rangtittel følger med, fra «Nykommer» til «Klokkenes herre».
- **Plassen din på Steam Ladder (2.1.2):** med din egen Steam Ladder-nøkkel ser du også plasseringen din i verden, regionen og landet, og hvem du tar igjen neste gang, og når. Uten nøkkel virker alt annet like godt. Nøkkelen kommer fra kontoen din på steamladder.com, lagres kryptert og går ingen andre steder. Av seg selv spør programmet hvert 10. minutt (kan stilles inn, 3.0.0), oftere bare med knappen, og lenker til steamladder.com ved siden av tallene.
- **Ranglistejeger: hver neste plass, også langt under topp 100 (2.9.2):** Fremdrift hver dag: appen husker plassen din på Steam Ladder hver gang den ser etter. Ved siden av land, region og hele verden ser du hvor mange plasser du har vunnet siden dagen før (eller en uke, en måned, det aller første blikket). De neste plassene: en tabell viser plassene rett over din, hvor mange timer de krever, og omtrent når du er der. Steg, antall rader og sammenligning kan stilles inn, helt ned til hver eneste plass. Tall i stedet for navn: Steam Ladder forteller appen bare navnene på de 100 beste. Timene for plassene under er anslått i begynnelsen og følger den virkelige klatringen din etter omtrent en dag. For at plassen din virkelig skal flytte seg, ber appen Steam Ladder om å lese profilen din på nytt før den ser etter, høyst hver 4. time; det kan slås av.
- **En liten fest når den samlede spilletiden din når et mål, på PC-en og på telefonen (3.0.7):** 20 000 timer skjer bare én gang: når den samlede spilletiden din når et mål, sier PC-en og telefonappen fra. Hvert mål feires nøyaktig én gang, også etter en omstart. Passerte du det opptil 7 dager før denne oppdateringen, tas festen igjen. Den er ikke i veien: et lite varsel med knappen «Vis bildet», ikke noe mer. Det venter mens du spiller selv, og om natten til morgenen. Et bilde å dele: timene dine, dagene uten pause, datoen og antall spill, bredt, kvadratisk eller stående. På PC-en lagrer eller kopierer du det, på telefonen deler du det. Det blir på enheten din til du gjør det. Alle nådde mål samles under Nådde mål. Dine mål: 20 000 timer er bare begynnelsen. Under Innstillinger → Ranglistejeger → Fest ved et mål skriver du inn så mange du vil, også med navn, eller feirer målene fra nedtellingen. Konfetti, stilletid, farger og hva som er på bildet, kan også stilles inn.
- **Spør Steam Ladder igjen med ett trykk, på telefonen og på PC-en (3.0.0):** En knapp rett ved tallene: «Spør Steam Ladder på nytt» er på telefonen under Timer til sammen og i PC-vinduet under plassene dine. Telefonen gir det videre til PC-en, nøkkelen blir der. Land, region og hele verden på én gang: hvert 10. minutt laster PC-en inn alle tre. Du bytter mellom dem ved de neste plassene, uten et nytt spørsmål. Nye timer til faste tider: klokken 0, 4, 8, 12, 16 og 20 ber appen Steam Ladder om å lese profilen din på nytt. Sier den nei, prøver appen igjen hvert minutt. Den første gangen venter på den neste av disse tidene. Begge mellomrommene kan stilles inn. Grensen i sikte: nederst ser du hvor mange av de 1000 forespørslene i timen denne appen har brukt, og fra når Steam Ladder kan lese nye timer. Appen teller sine egne forespørsler, fordi Steam Ladder ikke sier det. Etter «for mange forespørsler» tar den en times pause.
- **Innhentingskalkulator for spilletidsranglisten til et spill (3.0.8):** Når går du forbi hvem: skriv inn timene til andre spillere, flere på én gang hvis du vil. Appen viser hvor lenge det tar, og på hvilken dag du er foran: hvis de slutter, hvis de fortsetter som før, og hvis de lar det kjøre døgnet rundt. Dine egne timer står der allerede. En lenke i stedet for å skrive: lim inn lenken til en offentlig Steam-profil, så henter PC-en timene og tempoet fra de siste to ukene fra Steam selv. For timer du har skrevet inn, regner appen ut tempoet så snart du skriver dem inn igjen en dag senere. Den sier også «aldri»: et spill teller høyst 24 timer i døgnet, så ingen som lar det kjøre døgnet rundt, kan tas igjen. Appen advarer deg også når spilletidsmålet ditt ville stoppet spillet før det. Her finner du det: høyreklikk på et spill i spilletidslisten → «Ta igjen på topplisten …», eller knappen «Innhentingskalkulator» på statistikksiden. Telefonen viser resultatet på siden til spillet. Appen leser ikke topplistene for enkeltspill på steamladder.com; en lenke åpner dem.
- **Ranglistejeger: plasser og timer i én liste, og tallkortene øverst (3.0.1):** Én liste i stedet for to: de neste plassene og målene i timer står i én liste, sortert etter timer. Hver rad viser plassen og timene ved siden av hverandre. For et mål som 20 000 t ser du også hvilken plass det fører til (≈ = anslått). Lettere å lese bortover: annenhver rad er skyggelagt, og raden under musen skiller seg ut. Innstillinger → Ranglistejeger → Skyggelegg listen over plasser og mål tilbyr rader, kolonner, begge eller ingen. Oversikten først: kortene med titler, samlet spilletid, kontoverdi og prestasjoner står nå over ranglistejegeren. Det kan slås av (Vis tallkortene over ranglistejegeren). Bedre anslag: en rask eller langsom klatring forvrenger ikke lenger plassene nær topp 100, og hver rad bruker tempoet som vises over listen.

### Sammenlign bare betalte spill, timer i sanntid på iPhone (2.4.9)

- **To summer under hverandre:** ranglistejegeren viser nå en tabell med hele biblioteket og med bare de betalte spillene: timer, spill, hva som kjører, tempo og neste mål. Begge teller hvert sekund.
- **Én bryter for alt:** overskriften, nedtellingen og måltabellen bytter mellom *Alt* og *Bare betalte spill*. Om spill som ikke lenger selges, teller som betalte, bestemmer du.
- **(2.7.3) Ny visning av summen: «Steam teller».** Den utelater spillene Steam fortsatt lærer om, på PC-en og i telefonappene, med sin egen nedtelling og egne mål. Trykk på en linje på telefonen for å bytte.
- **(2.7.6) Samlet spilletid med opptil 20 desimaler:** fra og med den fjerde deles den opp i timer, minutter, sekunder, millisekunder og så videre ned til attosekunder. Den teller i sanntid, på PC-en og i telefonappene.
- **Ærlig om spøken:** Steam teller bare minutter, programmet teller videre derfra. Klokken der slutter ved nanosekunder. De tre trinnene under er ren underholdning, og det sier innstillingen også.
- **(2.8.4) Nedtelling uten fliser:** tiden til det neste målet skrives nå som den samlede spilletiden, som én enkel linje: 3 dager · 21 t · 47 min · 49 s. Hele området er mer kompakt.
- **(2.8.4) To mål på én gang:** ved siden av det neste målet løper en annen nedtelling mot et fjernt ett, 100 000 timer hvis du ikke endrer det (*Innstillinger → Ranglistejeger → Et annet mål ved siden av, i timer*, 0 = av). I et smalt vindu står de to under hverandre.
- **(2.8.4) Summen i dager:** under den samlede spilletiden står det «= 730,4 dager totalt». Det er den samme tiden regnet om, ikke noe å legge til. Hvis du vil, deles den opp i dager, timer, minutter og sekunder, eller slås av (*Regn den totale spilletiden om til dager under den*).
- **iPhone-appen:** de samlede timene viser to desimaler og teller i sanntid, med den samme bryteren for betalte spill.

## Anslått tid (ETA)

Programmet lærer hvor fort det virkelig arbeider, og når PC-en din vanligvis er på. Sluttiden er en virkelig dato. Hold musen over ETA-kortet for å se hvordan den ble regnet ut.

**Samlet ETA (alle moduser)** (1.0.7): stripen øverst på Oversikt slår sammen Gratispakker, Prestasjoner og Spilletid. De kjører side om side, så totalen er øyeblikket den langsomste modusen – *flaskehalsen* – er ferdig, ikke summen. Innløste spill låses opp først og idles etterpå; Prestasjoner og Spilletid deler Steams 32 plasser. Når ingenting kjører, viser den på forhånd trinnene i Gratispakker du har krysset av.
