# Prestasjoner 🏆

> Prestasjoner er **av som standard**. Å låse dem opp er din avgjørelse – mange spillere ser på det som juks i sin egen profil, og noen spill reagerer på det.

## Moduser

- **Bare prestasjoner:** programmet går gjennom spill med prestasjoner og låser dem opp, uten å idle spilletid (en økt på 5 sekunder per spill).
- **Prestasjonsvisning per spill** (0.6.7): høyreklikk på et spill › *Prestasjoner …* viser hver prestasjon med opplåsingsandelen. Lås opp eller **lås igjen** enkelte prestasjoner.
- **Naturlig opplåsing** (0.6.8): de vanligste prestasjonene først (etter opplåsingsandel i hele verden) med en tilfeldig pause mellom dem – ser ut som ekte spilling i stedet for 50 trofeer på ett sekund.

## Innstillinger

| Innstilling | Betydning |
|---|---|
| Spill samtidig (`achievements_max_parallel`) | atskilt fra spilletiden, standard 1 |
| Høyst per spill (`achievements_max`) | `0` = alle |
| Pause mellom (`achievements_delay_seconds`) | sekunder mellom to prestasjoner |
| Tilfeldig opptil (`achievements_delay_max_seconds`) | med naturlig opplåsing: tilfeldig pause mellom de to verdiene |
| Naturlig rekkefølge (`achievements_natural`) | vanlige først |
| Rekkefølge (`achievements_order`) | fremdrift, flest/færrest prestasjoner, flest åpne, navn, tilfeldig |

## Opplåsingstempo som en gjennomspilling (1.5.4)

For prestasjonsmodusen: rekkefølge og pauser følger en virkelig gjennomspilling i stedet for et fast antall sekunder. Hvert spill er åpent i hele sin tid og beholder plassen. Ment for prestasjoner for én spiller på din egen konto; utelukkelseslisten (flerspillerspill og spill med antijuks) gjelder fortsatt.

- **Rekkefølge og pauser fra verdensandelene:** vanlige prestasjoner først, og jo sjeldnere den neste er, desto lengre er pausen. Du velger timene per spill eller de gjennomsnittlige minuttene per prestasjon.
- **Eller som en venns offentlige profil:** samme rekkefølge og pauser som i vennens opplåsingstider, raskere hvis du vil. Prestasjoner vennen ikke har, og spill profilen ikke viser, følger verdensandelene eller forblir låst – det velger du.
- **Av som standard, hver verdi kan stilles inn:** ny gruppe i innstillingene *Opplåsingstempo (som en gjennomspilling)* med tilfeldig variasjon, korteste og lengste pause og en forhåndsvisning i sanntid (`ach_pace_*` i `config.json`). Utelukkelseslisten gjelder fortsatt, en stoppet kjøring fortsetter senere, og Steam viser den virkelige opplåsingsdatoen som alltid.

## Opplåsingstempo etter ekte profiler (2.5.4)

- **Flere profiler:** opptil fem offentlige profiler kan brukes som mal. Appen tar den første som passer, eller den med flest prestasjoner. Den hopper over profiler som er private, har for få opplåsingstider eller fikk de fleste prestasjonene i samme øyeblikk.
- **Passer til tiden din:** ta rekkefølge og pauser eller bare rekkefølgen, og strekk eller krymp hele malen til timene du vil ha. Prestasjoner profilen mangler, kan komme imellom, der verdensandelen deres passer. Hvis du vil, låses ingenting opp om natten.
- **Forhåndsvisning per spill:** «Tempomal» i prestasjonene til et spill viser rekkefølge, pause og forventet tid før noe skjer. Hvert spill kan ha sin egen profil.
- **Lite beholdes:** bare navnene på prestasjonene og sekundene mellom dem, ikke noe navn, ingen SteamID, ingen dato. Et spill på pause fortsetter med den samme malen, også frakoblet (30 dager, kan stilles inn, kan slettes på siden for hurtigbufferen).

## Tapte 100 %: fullførte spill som fikk nye prestasjoner (3.2.0)

En utvikler legger til prestasjoner i et spill du fullførte for lenge siden, og spillet faller stille under 100 %. Programmet husker de perfekte spillene dine, sammenligner dem med Steam og sier fra når det skjer. Med en Web API-nøkkel spørres Steam selv; uten den leses bare filene til Steam-klienten på denne PC-en, så noen endringer dukker opp sent.

- **Programmet overvåker de perfekte spillene dine:** når en utvikler legger til prestasjoner i et spill du ble ferdig med for lenge siden, eller nullstiller noen, faller spillet i stillhet under 100 %. Nå får du en melding, og en liste viser hvilket spill det var, når det skjedde, og hvor mange prestasjoner som mangler.
- **Tilbake til 100 %:** du velger om prestasjonsmodusen tar slike spill med en gang, venter noen dager eller overlater dem til deg. En knapp i listen overleverer ett spill eller alle, etter et spørsmål.
- **Rettet:** et spill som var ferdig én gang, ble aldri sett på igjen av prestasjonsmodusen, så senere prestasjoner forble låst for alltid.
- **Alt kan stilles inn:** hvor ofte den ser etter, hva som meldes og fra hvor mange nye prestasjoner, spill fra Steam-familien, meldinger på PC-en og telefonen.
- **Android og iPhone:** den samme listen med de samme knappene, på siden Prestasjoner og på den første siden så snart et spill er åpent.

## Raskeste 100 %, søk etter veiledning og prestasjoner over tid (1.6.5)

- **Hvilket spill er nesten ferdig?** *Raskeste 100 % …* i oversikten og i statistikken rangerer de uferdige spillene dine etter hvor mye som fortsatt står i veien, ut fra verdensandelene for prestasjonene du mangler. Innsats er et antall poeng til å sammenligne spill med, ikke et antall timer.
- **En veiledning for hver prestasjon:** *Søk etter en veiledning* åpner et søk etter nettopp denne prestasjonen, på Steam, Google, DuckDuckGo, Bing, YouTube eller en egen adresse.
- **Prestasjoner over tid:** et stolpediagram i statistikken viser opplåsingene dine per dag, uke, måned eller år, med beste dag og dager på rad. Med en API-nøkkel kommer tidene fra Steam, uten fra filene til Steam-klienten på denne PC-en. Hvert valg står i innstillingene (`ach_fast_*`, `ach_guide_*`, `ach_chart_*`).

## Lister

Fanene **Alle / Åpne / Ferdig / Kontrollert / Hoppet over**. *Kontrollert* er spill der ingenting kunne låses opp (f.eks. serverbeskyttede prestasjoner).

- **Prøv beskyttede igjen:** fanene i Prestasjoner har en ny knapp *🔁 Prøv beskyttede igjen (n)*, som *Prøv dem igjen* i Gratispakker. Den sender hver tittel fra *Kontrollert* tilbake til *Åpne*, og neste prestasjonskjøring kontrollerer den på nytt mot Steams gjeldende liste. Prestasjoner Steam merker som beskyttet (bare på serveren), kan fortsatt ikke låses opp av noe verktøy – et nytt forsøk hjelper når et spill ble oppdatert eller noe mislyktes før. (0.9.4) Siden 0.9.6 vises knappen *🔁 Prøv igjen ▾* bare på fanen *Kontrollert*, atskilt og uten tall; menyen tilbyr alle beskyttede titler, og en enkelt tittel prøves igjen med et høyreklikk.
- **Ingen lisens:** etter en gratishelg, en refusjon eller et lån blir spillet i listen, men Steam starter det ikke lenger. Slike spill teller som kontrollert i stedet for å mislykkes i hver kjøring, og kommer tilbake av seg selv så snart du eier dem. (1.7.5)
- **Kjøringen går videre:** Steam låser ikke opp prestasjoner fra en DLC som ikke er på kontoen din, og programmet banket på hos hver av dem likevel. Nå spør det Steam først, utelater dem, krysser av spillet når alt annet er gjort, og gir plassen til det neste. Prestasjoner utvikleren har arkivert, utelates også. (2.4.5)
- **«DLC-er som mangler»:** en knapp over prestasjonslisten viser hver slik DLC med spillet, antallet prestasjoner og prisen. En gratis en åpnes i Steam med ett klikk; programmet kjøper eller legger aldri til noe av seg selv. (2.4.5)
- **Kommer tilbake av seg selv:** når DLC-en er på kontoen, 10 minutter etter at du åpnet den i Steam, eller etter 7 dager, er spillet åpent igjen. Alt dette kan stilles inn eller slås av. (2.4.5)
- **Ingen pause etter et avslag:** avslår Steam en prestasjon, venter programmet ikke lenger før den neste. (2.4.5)
- **Radnumre:** tallet helt til venstre viser plassen i listen slik den vises akkurat nå. Det er bare en rettesnor mens du ruller, og sorterer ingenting; rekkefølgen kommer fra menyen. Kan slås av i innstillingene. (1.7.6)

## Beskyttede prestasjoner

Noen spill har prestasjonene på sine egne servere. Programmet leser Steams skjema (`appcache/stats/UserGameStatsSchema_<id>.bin`) og hopper over dem i stedet for å prøve igjen og igjen. Spill Steam avslår (f.eks. en oppstartsfeil), hoppes over i den gjeldende kjøringen.

## Antall på forhånd

Med en API-nøkkel ser du *låst opp / totalt* for hvert spill på én gang, og spill på 100 % hoppes over automatisk. Uten nøkkel viser bare spill Steam allerede har i hurtigbufferen, et antall.

**To prestasjonstall** (1.0.9): *Hele biblioteket* teller hver prestasjon i hvert spill du eier. *Som Steam-profilen* utelater spill med merket «Steam lærer om dette spillet» i butikken – Steam teller ikke dem i profilens prestasjonsutstilling og fullførte spill. Slå hver av dem på eller av i innstillingene ved siden av *Naturlig opplåsing*. Den første kontrollen leser én butikkside hvert 2. sekund og huskes deretter (`profile_features_cache.json`). Spill som ikke lenger har noen butikkside, kan ikke kontrolleres og regnes med. Siden 1.1.3 viser innstillingene hvor langt denne kontrollen er kommet (*x av y spill kontrollert*), og *Start kontrollen på nytt …* sletter hurtigbufferen helt og kontrollerer hvert spill igjen. Siden 1.1.3 leses butikksiden til hvert spill; «mer enn 100 prestasjoner» eller samlekort beviser ikke at et spill teller.

**Hele Steam-katalogen** (1.1.9): med *Hurtigbufre hele Steam-katalogen* på kontrollerer appen ikke bare biblioteket ditt, men hver app på Steam – dine egne spill først, så resten. Nye spill er da allerede kjent når de kommer. *Oppdater katalogen* spør bare etter nye og endrede apper (også av seg selv én gang om dagen), *Bygg katalogen på nytt …* sletter `steam_catalog.json` og `profile_features_cache.json` og begynner fra null. Den første fulle kjøringen tar omtrent to dager i bakgrunnen. Trenger Web API-nøkkelen og SteamID64-en din.

**Alt i katalogen** (1.2.0): katalogen tar også vare på butikkdetaljene til hver app – type (spill, demo, DLC, modd, programvare, lydspor …), pris, rabatt og om den har prestasjoner eller samlekort. Prestasjonstall og kontrollen for Steam-profilen spørres bare for apper med prestasjoner. *Katalogstatistikk …* viser summene.

**Kontrollen for Steam-profilen dekker hele katalogen igjen (antallene først, 429 senker farten)** (1.2.8): spill butikken merker med *Steam-prestasjoner*, kontrolleres selv om det nøyaktige antallet fortsatt er ukjent, og kontrollen tar inn hele katalogen så snart antallene er der, i stedet for å vente på butikkdetaljene.

**Prestasjonspotensial** (1.2.0): fanen Prestasjoner viser nå også hvor mange prestasjoner du kunne hatt med hver gratispakke innløst og hver prestasjon i den låst opp (*Potensial …*: prestasjonene dine, gratispakkene du ikke eier ennå, prestasjonene deres, summen, hva som fortsatt er åpent, og gratispakkene med flest prestasjoner). Apper du allerede eier, telles én gang.

**Tabell: hva som er mulig på hele Steam** (2.2.1): **Alt med ett blikk:** en liten tabell på fanen Prestasjoner har tre rader: *Bibliotek*, *Med alle gratispakker* og *Alle spill på Steam*. Hver av dem viser spillene, prestasjonene deres, hva du allerede har, og under *Steam teller* den delen som vises på profilen din. Hver rad inneholder den over. **Ingen oppdiktede tall:** den siste raden trenger den hurtigbufrede Steam-katalogen; til den er der, sier den det i stedet for å vise en null. Så lenge noen spill ikke er kontrollert, betyr *≥* «minst». Spill som ikke lenger selges, utelates, og en merknad sier hvor mange prestasjoner det er. **Kan stilles inn:** knappen *Tabell* folder den bort, og kolonner, spill som ikke lenger selges, og demoer kan slås av og på i innstillingene. I et lavt vindu kommer listen først, men et klikk på knappen viser tabellen likevel.

## Redigering av statistikk og prestasjoner (1.3.7)

Høyreklikk på et spill → *Rediger statistikk (endre verdier) …* åpner hver statistikk i spillet: navn, gjeldende verdi, standard og grensene spillet setter. Trykk på en rad, skriv en ny verdi (`1 000`, `1,5` og `1.5` virker alle) og trykk på *Lagre*. Før noe sendes til Steam, kontrollerer programmet reglene til spillet: under minimum, over maksimum eller lavere enn før for en statistikk som bare kan øke, blokkeres; et større hopp enn spillet tillater per lagring, eller en svært stor endring viser en advarsel. 🔒 merker beskyttet statistikk (bare serveren til spillet kan endre den), ⌀ gjennomsnitt (kan bare leses).

Før hver lagring legges de gamle verdiene i `stats_backups/<AppID>/` i datamappen; *Sikkerhetskopi …* legger dem tilbake. *Nullstill alt …* (slå det på i innstillingene først) nullstiller hver statistikk, valgfritt også hver prestasjon – Steam kan ikke angre det. Hvert valg ligger under *Innstillinger → Redigering av statistikk og prestasjoner*; se [oversikten over innstillingene](nb-Settings-Reference).

## Prestasjonssett med mål (2.5.9)

- **Fanen «Sett»:** høyreklikk på et spill → prestasjoner → «Sett». Hver oppdatering, DLC eller klasse Steam fører opp som et sett, får sin egen rad med en stolpe, det som gjenstår, og det som er utenfor rekkevidde.
- **Et mål per sett:** 50 %, et vanlig tall eller 0 for å la et sett være i fred. «Lås opp til målet» låser opp nøyaktig så mye, som standard de vanligste først.
- **Kjøringen holder seg til det:** når hvert sett er ved målet sitt, krysses spillet av, og plassen går til det neste. Et nytt mål åpner det igjen.
- **For hånd også:** prestasjoner fra en DLC som mangler, og arkiverte er merket 🧩 og utelates når du låser dem opp selv, slik kjøringen allerede gjorde.
- **Et ærlig resultat:** programmet ser etter på nytt etter lagringen og sier hvor mange Steam utelot, avslo eller tok tilbake.
