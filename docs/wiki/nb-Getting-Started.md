# Kom i gang

## Den første starten i 4 trinn

1. **Start Steam** og logg inn.
2. **Start Steam Idle Automation.** Kontoen din finnes automatisk (`loginusers.vdf`), og biblioteket lastes inn fra Steams lokale hurtigbuffer – ingen API-nøkkel trengs.
3. **Test:** klikk **Test (2 min)**. I Steam-vennelisten din skal du nå se «Spiller Spacewar» (AppID 480, Valves gratis testspill). Gjør du det, virker alt.
4. **Start:** velg ⏱ **Spilletid** eller 🏆 **Prestasjoner** og klikk **▶ Start**.

Du kan lukke vinduet når som helst. Spill som kjører, stopper pent, og neste start fortsetter der du slapp.

## Oppsettveiviser: trinn for trinn gjennom de viktigste innstillingene (2.9.1)

- **Ved den første starten** stiller den ett spørsmål om gangen, i ni korte trinn: språk, Steam-konto, spilletid, utseende, telefon, KI, bilder og hva som skjer når vinduet lukkes. Gode forslag er allerede valgt eller merket «anbefales».
- **Ingenting er et må:** «Hopp over» lukker den når som helst, og alt kan endres senere i innstillingene. De som allerede bruker programmet, blir ikke forstyrret. Du finner den igjen når som helst i innstillingene under «Generelt».

## Fanene

| Fane | Hva som er der |
|---|---|
| 📊 Oversikt | listene for Spilletid og Prestasjoner, fremdrift, gjenværende tid, start/stopp |
| 🎁 Gratispakker | søk etter og løs inn gratispakker, ønskeliste, nøkler |
| ⚙ Innstillinger | alt som kan stilles inn, pluss verktøy (spillagringer, diskplass, samlinger …) |
| 📜 Logg | hva programmet gjør akkurat nå, loggfil, grenser for loggen |

## Med eller uten API-nøkkel?

| | uten nøkkel (lokalt) | med nøkkel *(anbefales)* |
|---|---|---|
| Installasjon | ingen | gratis nøkkel, 1 minutt |
| Privat profil | virker | *Spilldetaljer* må være offentlige |
| Spilletider | dem som er synkronisert på denne PC-en | nøyaktige spilletider i skyen fra alle PC-er |
| Prestasjonstall | bare spill Steam har i hurtigbufferen | hvert spill, på én gang |
| Idling / opplåsing | likt | likt |

**Slik får du en nøkkel:** åpne <https://steamcommunity.com/dev/apikey>, logg inn, skriv `localhost` som domene, kryss av i boksen, klikk **Register**. Kopier nøkkelen på 32 tegn til *Innstillinger → API-nøkkel*, klikk **Lagre**. Den 17-sifrede SteamID64-en din fylles inn av seg selv.

> 🔐 Behandle nøkkelen som et passord: legg den aldri ut i en chat eller et skjermbilde.

## Gode innstillinger å begynne med

- **Spilletidsmål:** hvor mange timer hvert spill skal nå (f.eks. 26). Spill som allerede er over det, hoppes over.
- **Spill samtidig:** opptil 30 (Steam tillater 32 per konto; programmet holder 2 ledige for deg).
- **Utelukkelsesliste:** la spillene med antijuks stå der.

Detaljer om hvert felt: [Oversikt over innstillingene](nb-Settings-Reference).

## Levende knute på oversikten (4.0.0)

- **Ett blikk viser hva som kjører:** hvert spill som kjører, er et lyspunkt som vandrer langs ståltrådene, oransje for timer og blått for prestasjoner. Et grønt punkt er på vei mens gratispakker legges til. Så lenge noe kjører, gynger selve knuten i rommet; kjører ingenting, står den stille som kaldt stål og bruker ingen regnekraft.
- **Nytt som lys:** hver ny prestasjon sender en blå lysring gjennom hele knuten, hver ny gratispakke en grønn.
- **Du velger:** i innstillingene under «Design» kan knuten bevege seg, stå stille eller være slått av. I et lite vindu flytter den inn i flisen «Kjører nå», så listen ikke mister en eneste rad.

## Det nye vinduet går jevnt (2.0.7)

- **Design og sider:** et nytt design fryser ikke lenger vinduet. Det du ser, endres med en gang, resten følger etter. Sider og menyer åpnes uten en langsom animasjon, og store grupper med innstillinger bygges opp bit for bit.
- **Løpelys:** en langsom komet glir nå jevnt i stedet for å rykke seg frem.
- **Lister:** alle spill som kjører, er grønne. Et klikk på et tomt sted fjerner merkingen, og merkingen blir på spillet sitt når listen blir kortere eller lengre. Enter åpner det merkede spillet, spillmenyen sier når en lisens mangler, og kopiering av en AppID bekreftes.
