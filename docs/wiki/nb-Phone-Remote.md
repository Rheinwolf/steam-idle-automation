# Telefonfjernkontroll 📱

Styr PC-programmet fra telefonen – ingen sky, ingen konto. Telefonen snakker direkte med PC-en din.

## To veier

| | Nettleserside | Telefonapp |
|---|---|---|
| Installer | ingenting – åpne siden, *Legg til på Hjem-skjermen* | Android `.apk` / iPhone `.ipa` fra utgivelsen |
| Flere PC-er | nei | ja |
| Varsler i bakgrunnen | begrenset | ja |

## Slå den på (PC)

*Innstillinger → Telefonfjernkontroll* (2.8.9)

**1. Slå på**

Se og styr dette programmet fra telefonen. Tre trinn, så er du ferdig.

**2. Hvor vil du bruke telefonen?**

- **Bare hjemme:** Telefon og PC er i samme Wi-Fi. Det er ingenting annet å sette opp.
- **Hjemme og på farten:** Hjemme går alt videre over Wi-Fi-et ditt. På farten kommer din egen gratis Cloudflare-postkasse i tillegg. Du kobler til telefonen bare én gang, og den bytter mellom de to av seg selv.

## Koble til (telefon)

### Bare hjemme

1. Telefonen må være i samme Wi-Fi som denne PC-en.  
2. Åpne telefonappen, trykk på «Legg til PC» og skann denne QR-koden. Uten appen: skann den med kameraet og åpne lenken i nettleseren.  
3. Spør Windows om brannmuren, klikker du på «Tillat tilgang».  
Det gjør du bare én gang per telefon.  

### Hjemme og på farten

1. Åpne telefonappen. Det spiller ingen rolle hvor du er, mobildata og VPN går fint.  
2. Trykk på «Legg til PC» og skann denne QR-koden.  
Én gang per telefon er nok. Deretter bytter den av seg selv: Wi-Fi-en din hjemme, postkassen din på farten.  
Ikke vis koden til noen andre, for den slipper inn en telefon.  

## Installer appen

- **Android:** last ned `SteamIdleAutomation-vX.Y.Z-Android.apk`, åpne den, tillat *Installer ukjente apper* én gang. Oppdateringer installeres over den gamle versjonen.
- **iPhone:** last ned `…-iOS-unsigned.ipa`, installer med [Sideloadly](https://sideloadly.io/) og din gratis Apple-ID. Apple lar slike apper kjøre i 7 dager; Sideloadly fornyer dem mens det kjører på PC-en.

## Hva du kan gjøre

Oversikt med fremdrift og gjenværende tid; start/stopp Spilletid, Prestasjoner og Gratispakker; lister med søk; start enkelte spill; endre spill samtidig; les loggen; få varsler (mål nådd, pakker lagt til, kjøring ferdig). Prestasjoner starter først etter en bekreftelse på telefonen.

**Frakoblingsalarm:** kan en PC ikke nås på 30 minutter (15–240, angis per PC), varsler telefonen deg én gang, og igjen når den er tilbake.

## Sikkerhet

- **Av som standard.**
- Hver forespørsel trenger tilkoblingskoden; 10 feil koder låser den adressen i ett minutt. *Ny kode* kobler fra hver telefon.
- **Kryptert (0.7.7):** HTTPS med et sertifikat PC-en lager selv. QR-koden bærer fingeravtrykket, så appen godtar bare *din* PC (låsing til sertifikatet) – ingen på samme Wi-Fi kan lytte med. Siden 0.8.2 lages sertifikatet med det velprøvde biblioteket `cryptography`/OpenSSL.
- **Nytt sertifikat:** aldri / ved hver start (standard) / hver X. dag eller uke. Sammenkoblede telefoner overtar det av seg selv.
- En nettleser advarer én gang per sertifikat (selvlaget) – det er som forventet.

## Forblir sammenkoblet (1.2.2)

- Tilkoblingskode, tilkoblingspassord, Steam API-nøkkel, IsThereAnyDeal-nøkkel og KI-nøkkel lagres **kryptert** i `config.json` (Windows DPAPI – bare Windows-kontoen din på denne PC-en kan åpne dem). Verdier i klartekst fra eldre versjoner krypteres ved første start. Etter en omstart av appen eller PC-en kobler telefonen seg ganske enkelt til igjen.
- Telefonappen har tilkoblingene sine i telefonens sikre lager (Keystore / nøkkelringen).
- **Ny IP-adresse?** Appen spør hjemmenettverket etter PC-en sin (med en ID laget av tilkoblingspassordet) og tar den nye adressen av seg selv. iPhone: apper installert utenom App Store får ikke sende dette søket – skriv inn den nye adressen én gang.

## Engangskoder (1.2.2)

- Appen sender ikke lenger den faste koden, men en **8-sifret engangskode** (TOTP, RFC 6238, HMAC-SHA256) som skifter hvert 30. sekund og lages av tilkoblingspassordet. En kode noen snapper opp, er verdiløs et halvt minutt senere.
- En ny tilkobling får et tilfeldig **passord på 128 tegn**. *🔑 Passord for engangskoder …* lager et nytt eller tar ditt eget (16–128 synlige tegn). Endrer du det, kobles hver telefon fra – skann QR-koden på nytt.
- Klokkene på telefonen og PC-en kan avvike litt; appen retter det av seg selv. Nettlesersiden bruker fortsatt tilkoblingskoden.

## Appinnstillinger (1.2.2)

Tannhjulet i appen: **Startskjerm** – automatisk (rett til PC-en når bare én vises), alltid oversikten, PC-en som ble åpnet sist, eller én fast PC. **Viste PC-er** – skjul PC-er du ikke bruker; de forblir sammenkoblet.

## Telefonapp: rett til hoved-PC-en (2.2.4)

- **Oversikten kan slås av:** er den slått av, åpnes appen alltid med hoved-PC-en din, og pilen øverst til venstre er borte. De andre PC-ene og «Legg til PC» er da i fanen Innstillinger. Du finner det øverst i appinnstillingene, under *Startskjerm*, og der velges hoved-PC-en også.
- **Veien vises:** under navnet på PC-en ser du nå hvordan telefonen er koblet til: hjemmenettverk, Tailscale eller Cloudflare.

## Telefonapp: ping og endringslogg (2.2.6)

- **Pingknapp:** på oversikten, under kortene. Trykk på den, vent, så vises millisekundene for hele turen fra telefonen til PC-en og tilbake, sammen med veien den tok. Et trykk på kortet viser de siste målingene, hva som måles, og valgene.
- **Endringslogg i appen:** trykk på appversjonen i innstillingene: hver versjon, den nyeste først, på ditt språk, med søk og merker for versjonen på telefonen og på PC-en. En kopi blir på telefonen, så den kan leses uten internett også.

## Telefonapp: pinghistorikk (2.3.3)

- **Hver ping beholdes:** PC-en skriver hver måling i hurtigbufferdatabasen sin, og telefonen laster inn historikken derfra, for en dag, en uke eller alt. En ny telefon eller en app som er installert på nytt, viser de gamle målingene med en gang. På PC-en kan du slå det av eller velge hvor lenge ping beholdes.
- **To retninger:** fra telefon til PC måler telefonen, fra PC til telefon måler PC-en. Begge er tur-retur, fordi en tid én vei ville krevd to klokker som er enige på millisekundet.

## Telefonapp: loggen som en miniterminal (2.4.8)

- **Laster inn som i en hackerfilm:** åpne *Logg*, så suser den virkelige loggen fra PC-en gjennom linje for linje. Hver statuslinje er målt: veien til PC-en, krypteringen, hvor raskt PC-en svarte, og hvor mange av linjene som er der, som tall og i prosent.
- **Følger med i sanntid:** nye linjer dukker opp nederst av seg selv. Rull opp for å lese i fred, og ett trykk bringer deg tilbake til den nyeste linjen. Hele loggen kan kopieres. Etter en omstart av programmet viser PC-en også de siste linjene fra før.
- **Ikke lenger «tom» ved en feil:** siden sa «Loggen er tom» også mens den fortsatt lastet inn, eller når PC-en ikke svarte. Nå sier den hva som skjer, og hvorfor. På iPhone fyller bakgrunnen også hele bredden igjen.
- **Alt kan stilles inn:** hastighet (eller ingen forestilling i det hele tatt), én gang per besøk eller hver gang, grønt, ravgult, hvitt eller appens farge, antall linjer, skriftstørrelse og linjebryting.

### Loggen på telefonen er direkte og så lang du vil (2.7.4)

- **I sanntid:** en ny linje står på telefonen i det øyeblikket PC-en skriver den, også på farten gjennom Cloudflare-postkassen din. Til nå kom hele pakker med linjer med noen sekunders mellomrom.
- **Så mange linjer du vil:** velg 100, 200, 500, 1000, 2000, 5000 eller alt i loggfilen, helt øverst på loggsiden. Alt suser gjennom, og selv en enorm fil er raskt på skjermen.
- **Hele loggfilen:** telefonen viser nå det PC-en skriver i loggfilen sin, ikke bare linjene i programvinduet. Du kan bytte tilbake, og du kan velge direkte, hvert 3., 5. eller 15. sekund, eller bare for hånd.
- **Hva den trenger:** PC og telefonapp fra denne versjonen av. Med en eldre PC ser siden etter nye linjer hvert 3. sekund.

### Loggen bryter ikke lenger av under innlastingen (2.8.3)

- **Alt kommer virkelig frem:** med «Alle» kunne loggen stoppe etter noen tusen linjer, fordi ett eneste tapt svar avsluttet hele innlastingen. På mobildata, gjennom en VPN eller Cloudflare-postkassen din skjer det lett. Nå spør appen igjen av seg selv og fortsetter på nøyaktig samme linje, uten at noe mangler eller kommer to ganger.
- **Den tilpasser seg linjen:** bitene vokser på en rask forbindelse og krymper på en dårlig. Blir forbindelsen borte lenger, blir alt som er lastet inn så langt, og loggen fortsetter av seg selv så snart den er tilbake, eller med «Fortsett innlastingen». Bare telefonappen må være ny for dette.

## Si til PC-en hva den skal gjøre: talekommandoer i telefonappen (3.1.1)

- **Si det eller skriv det:** en mikrofonknapp på oversikten åpner siden. «Start Portal 2», «Stopp alt» og «12 spill samtidig» virker, og PC-en finner spillet selv om navnet bare ble halvveis forstått.
- **Først vist, så utført:** du ser hva som ble hørt, og hva PC-en ville gjort, og bare trykket ditt utfører det. Hvis du vil, kjører det etter 3 sekunder eller spør bare når det er usikkert. Å låse opp prestasjoner krever alltid sitt eget trykk.
- **Ingen ny tjeneste, ingen kostnader:** talegjenkjenningen på telefonen lytter, og PC-en din forstår setningen, på 34 språk. Android-appen får ikke tilgang til mikrofonen; iPhonen spør én gang.
- **iPhone: også med Siri og Snarveier:** «Kommando til GAMING-PC» spør etter setningen, gjentar hva den forsto, og gjør det så.

## Android-app: bygd opp på nytt fra grunnen av med Pixel-utseende (2.5.0)

- **Googles egne byggeklosser:** Android-appen bruker nå Googles nyeste design, Material 3 Expressive: fargene fra bakgrunnsbildet ditt, store tall, fremdriftsbølger i bevegelse og ekte spillomslag. Den ser ut og beveger seg som appene på en Pixel-telefon.
- **Alt er der igjen:** hver side, melding og innstilling er med, pluss de samlede timene i sanntid med to desimaler og en flis til hurtiginnstillingene. Nedlastingen krymper fra 58 MB til under 4 MB.
- **Koble til én gang til:** installer den over den gamle appen og skann QR-koden til PC-en din igjen. Appen minner deg på det. Ingenting endres på PC-en. Android 17 spør også om appen får snakke med enheter i hjemmenettverket ditt.
- **To ekte apper:** begge telefonappene er nå skrevet i språket til telefonen sin, den felles Flutter-koden er borte. Den ekstra iPhone-filen for iOS eldre enn 17 slutter derfor med v2.4.9.

## Året i tilbakeblikk er nå på telefonen også (2.7.7)

- **Personalmappen til PC-en din, til å sveipe gjennom:** omslag, stemplingskort, skift, oppgaver, utmerkelser og attest, med de samme tallene som i dataprogrammet. Stempelet smeller ned her også, og du kan kjenne det.
- **Med Steam Replay:** Steams egne tall står ved siden av PC-ens. PC-en spør Steam, så innloggingen din blir på PC-en.
- **Her finner du det:** på siden «Bibliotek» hele året, og rundt nyttår rett på den første siden i telefonappen. Du kan også se tilbake på tidligere år.
- **Valgene dine på PC-en gjelder her:** skjulte navn, den nøkterne attesten og siden med Steam Replay følger med. PC og telefonapp trenger denne versjonen eller en nyere.

## Infotavle etter et internettbrudd (2.5.1)

- **Oppslagstavle på telefonen:** neste gang du åpner telefonappen, ligger det én gang en tavle over den: hvor lenge PC-en var borte, hva som kjørte videre, og hva som kom frem. En melding forteller deg når PC-en er tilbake, og hvordan sammenligningen endte.

### Kryss av for internettbrudd, slå dem opp senere og se alle IP-adresser (2.8.5)

- **Kvittert ut betyr borte:** merknaden om et brudd har en knapp «Merk som lest». Etter det forsvinner den fra oversikten, på PC-en og på hver telefon. Før ble den stående en hel dag.
- **Historikk over bruddene:** PC-en skriver ned når internett var borte, hvor lenge, og om alt kom frem til Steam etterpå. PC og telefon viser det under «Internett og IP-adresser», med antallet, den samlede tiden og det lengste. Hvor lenge det beholdes, om korte brudd teller, og om det i det hele tatt skrives ned, bestemmer du (*Innstillinger → Hurtigbuffer*).
- **Hvilken enhet som har hvilken IP:** den samme siden viser adressene til PC-en og telefonene dine: hjemmenettverk, mobilnett, VPN, og adressen internett ser, med landet. Et trykk kopierer en. Adressen på internett kommer fra Cloudflare; du kan slå det av.
- **Cloudflare forblir Cloudflare:** telefonappen sa noen ganger «Hjemmenettverk» selv om den var tilkoblet gjennom Cloudflare. Den tok «ikke kjent ennå» for «hjemme». Nå viser den veien det siste svaret virkelig tok, og ingenting så lenge det ikke var noe.

### Snubletråd: hvor mye som mangler, hvorfor, og hvordan det rettes (2.8.6)

- **Ikke mer «noe er galt»:** snubletråden navngir hvert spill som er berørt, med timene i appen, timene hos Steam, avviket mellom dem og tiden siden Steam sluttet å telle. Under står den sannsynlige årsaken, for eksempel et internettbrudd med klokkeslettene, på PC-en og på telefonen.
- **Reparer med ett trykk:** «Start spillet på nytt» avslutter spillet, starter det igjen og tar igjen tiden som mangler. Med «Reparer av seg selv» gjør appen det alene, høyst to ganger per spill; så sier den hva annet som hjelper. Begge kan slås av, og siden viser hva som ble reparert, og om Steam teller igjen.
- **Tidligere alarm:** en oppdatering av appen starter ikke lenger ventingen helt forfra. For et spill som allerede er avsluttet, er 30 manglende minutter nok til en alarm i stedet for tre timer. Begge grensene står i innstillingene.

## Android-appen oppdaterer seg selv (2.5.2)

- **Oppdaterer seg selv (Android):** appen ser etter en ny versjon på GitHub, laster den ned og installerer den. Tillat den én gang å installere apper; fra Android 12 spør den så ikke lenger. Eldre telefoner viser spørsmålet fra Android hver gang. Knappen for å gjøre det med en gang er øverst i «Hva er nytt».
- **Som du vil:** installer av seg selv, last ned og spør, bare si fra eller av. Under «Avansert»: hvor ofte den ser etter, bare på Wi-Fi, når den får installere, bare under lading.
- **Kontrollert før den installerer:** appen sammenligner filens kontrollsum med GitHubs og signaturen med sin egen. En fil som ikke stemmer, slettes.
- **iPhone:** Apple lar ikke en app som er installert fra en datamaskin, erstatte seg selv. Appen sier fra når det er en ny versjon, og leder til filen.

## Android-app: tilbake til en eldre versjon, og et nytt navn (2.7.5)

- **Tilbake til en eldre versjon:** åpne en eldre versjon i endringsloggen til Android-appen og trykk på «Nedgrader til …». En advarsel sier hva som kan gå galt, og hva du mister. «Fortsett» er låst i 10 sekunder. Appen kontrollerer filen fra GitHub før den bruker den.
- **Fra v2.7.5 blir alt:** disse versjonene erstatter hverandre i begge retninger, med de sammenkoblede PC-ene, innstillingene og meldingene dine. Appen skriver ned innstillingene dine først og fyller inn det den gamle versjonen droppet, når du kommer tilbake.
- **Eldre enn v2.7.5:** Android tillater det bare etter en avinstallering, og den sletter de sammenkoblede PC-ene, innstillingene og meldingene på telefonen. Appen legger den kontrollerte filen i «Nedlastinger» og viser de tre stegene som er igjen. Ingenting endres på PC-en.
- **Automatiske oppdateringer etterpå:** som standard sier appen bare fra om nye versjoner, så den ikke klatrer opp igjen av seg selv. Det velger du under *Appinnstillinger → Appoppdateringer → Avansert*.
- **Nytt navn:** telefonappen heter nå *SIA: Remote Control* på Android og iPhone, kort *SIA Remote* under ikonet. SIA står for Steam Idle Automation. De sammenkoblede PC-ene dine blir. Veien tilbake finnes ikke på iPhone, fordi Apple ikke tillater den.

## Android: en widget til startskjermen (3.1.0)

- **PC-en din på startskjermen:** widgeten viser fremdrift, gjenstående tid og spillene som kjører, med omslagene sine, som fylles med farge jo nærmere målet de kommer. Den tilpasser seg størrelsen, fra en smal stripe til en hel liste. Et trykk åpner den passende siden eller spillet, én knapp spør på nytt, en annen starter eller stopper. Widgeten kan bare stoppe prestasjoner, fordi appen spør før den låser opp noen.
- **Hver widget med egne innstillinger:** hvilken PC, spilletid, prestasjoner, Gratispakker eller alt på et blikk, lys eller mørk, gjennomsiktighet, tekststørrelse, antall og rekkefølge på spillene og mye mer. Legg den til i appens innstillinger eller ved å holde på et ledig sted på startskjermen; fra Android 12 holder du på widgeten for å endre den.
- **Skånsom mot batteriet, også på farten:** den spør hvert 30. minutt (kan stilles inn, eller bare ved trykk), tar pause ved lavt batteri og virker også gjennom Cloudflare-postkassen din. Mens appen eller «Meld med en gang» er på, lytter den ganske enkelt med. Kan ikke PC-en nås, blir de siste tallene stående med klokkeslettet. I demoen viser den bare den oppdiktede PC-en.
- **Android: «Vis spillomslag» kan slås av:** da laster verken appen eller widgeten inn bilder fra Steam. Personvernerklæringen lovet allerede denne bryteren, men til nå hadde bare iPhone-appen den.

## iPhone: widgeten tar igjen Android (3.1.3)

- **Stor utgave, gjenstående tid og knapper:** widgeten finnes nå også i stor, og i ekstra stor på iPad, med en liste over spillene som kjører, der omslagene fylles med farge. Den viser den gjenstående tiden. Én knapp spør på nytt, en annen starter eller stopper, begge uten å åpne appen. Prestasjoner kan bare stoppes der, fordi appen spør før den låser opp noen.
- **Hver widget med egne innstillinger:** hold på den og velg «Rediger widget». Hvilken PC, hvilket område eller alt på et blikk, lys eller mørk, farge, tekststørrelse, antall og rekkefølge på spillene, hvor ofte den spør, og mye mer.
- **Den spør PC-en av seg selv:** hvert 30. minutt hvis du ikke velger noe annet, også gjennom Cloudflare-postkassen din. I strømsparingsmodus tar den pause. Kan ikke PC-en nås, blir de siste tallene stående med klokkeslettet.
- **En tom widget sier hvorfor:** et trykk leder til en ny side i appen med grunnen, veiledning og en forhåndsvisning. iPhone-filen navngir nå skuffen appen og widgetene deler, så AltStore og SideStore kan sette den opp. Med Sideloadly og en gratis Apple-ID vil widgeten trolig fortsatt forbli tom.

## Telefoninnstillingene i ny rekkefølge, lik overalt fra begynnelsen (3.1.5)

- **Alle PC-innstillinger på ett sted:** helt nederst på PC-ens side i telefonappen er det nå en oppføring «Alle PC-innstillinger». Den har også designsiden til PC-en, og mange knapper virker derfra også, for eksempel en ny kontroll eller en testmelding. Det som bare virker på PC-en, som å skrive inn nøkler, logge inn og slette, står der med navn i stedet for bare å mangle.
- **De samme innstillingene overalt, på fra starten:** rett over velger du om og hva som deles. PC-en din og telefonene blir nå enige av seg selv. Telefonen sier det én gang, og ett trykk angrer det og henter tilbake dens egne innstillinger. Den som har sagt nei før, får være i fred.
- **Ny bryter på PC-en:** «Ta med telefoner i synkroniseringen» i innstillingene for telefonfjernkontrollen, på fra starten. Telefoner som ikke får endre innstillinger, er utelatt.
- **Deles fortsatt aldri:** design, farger og alt som er hemmelig. Det en telefon kunne stenge seg selv ute med, endres fortsatt bare på PC-en.

## Android- og iPhone-appene på like fot (3.1.4)

- **Android, uten å åpne appen:** den direkte fremdriften kan begrenses til spilletid, prestasjoner eller gratispakker, stopper alt med én knapp og viser en nedtelling til neste spill som blir ferdig. Et langt trykk på appikonet tilbyr status, spilletid, gratispakker og stopp.
- **Android, i appen:** start og stopp et spill rett fra listen, del butikksiden, filtrer prestasjonene og se når du låste dem opp. Nye innstillinger: hvor ofte tallene oppdateres, et spørsmål før stopp, vibrasjon, og skjult forhåndsvisning i appveksleren (Android 13 og nyere).
- **iPhone:** lister laster videre av seg selv når du når slutten. Sperrer iOS kameraet eller varslene, sier appen det nå og leder til riktig innstilling i stedet for å vise et svart bilde eller ingenting.
- **I takt:** disse innstillingene reiser nå mellom Android og iPhone, også hvilke timer topplisten teller. Farger og design forblir egne på hver enhet. Det bare ett system tillater, blir der, for eksempel at Android oppdaterer seg selv.

## En Lagre-knapp i stedet for å endre alt med en gang (3.1.6)

- **Lagre-knapp:** innstillinger som bygger listen over det som kjører, på nytt (minutter per spill, mål, rekkefølge, utelukkelser og mer), venter nå til du trykker på «Lagre». Lagringen stopper alle spill som kjører, og starter igjen med de nye innstillingene. Tiden de har kjørt, teller.
- **Android og iPhone:** de samme innstillingene har den samme knappen der. Flere endringer går til PC-en samlet.

## Sammenlign prestasjoner (3.2.6)

- **På Android og iPhone også:** «Sammenlign prestasjoner» på statistikksiden i appen og på siden til hvert spill: topplisten, én venn og hver prestasjon i et spill med datoen. Du bestemmer på PC-en hvilke telefoner som får se det (`remote_friend_achievements`): som for timene, alle, dem med «Styre», bare administratortelefoner eller ingen. Det er kryptert underveis, og telefonen lagrer ingenting av det.

## Hele telefonappen i sanntid (3.7.1)

- **Det som skjer på PC-en, er på telefonen med en gang:** hver side som viser noe fra PC-en din, følger med av seg selv, opptil én gang i sekundet. Det gjelder oversikten, listene, statistikken, nedlastingene og alle de andre. Til nå spurte hver side på nytt med noen sekunders mellomrom.
- **Bare det som er endret, reiser:** PC-en venter til noe er annerledes, og sender så bare den delen. Mens ingenting skjer, sendes nesten ingenting.
- **Gratis på farten også:** gjennom Cloudflare-postkassen din holder appen nå én linje åpen mens du ser på den. Cloudflare regner tjue meldinger på den som én forespørsel. PC-en teller også med: etter mange timer på én dag sender den sjeldnere, hvert 5. og senere hvert 30. sekund, så gratisgrensen holder.
- **Sett opp postkassen én gang til:** den åpne linjen trenger den nye versjonen. PC-en sier fra, det tar noen få klikk, og ingen telefon må kobles til på nytt. Til da spør appen med noen sekunders mellomrom på farten, som før.
- **Android og iPhone:** begge appene kan det. I appens innstillinger tilbyr «Oppdater i sanntid» valgene «Alltid», «Bare på den direkte veien» og «Av». Det er ikke prøvd på en virkelig iPhone ennå.

## En spillkveld med Steam-vennene dine (3.6.7)

- **På Android og iPhone:** de samme gruppene, filtrene og loddtrekningen, også i demoen. Du bestemmer på PC-en hvilke telefoner som får se det (`remote_night`): som for timene, alle, dem med «Styre», bare administratortelefoner eller ingen. Navnene reiser kryptert, og telefonen lagrer ingen av dem.
- Navnene på vennene dine og hvilke spill de har, går da fra denne PC-en til telefonen, alltid over den krypterte linjen. Steam viser begge deler til alle uansett, og telefonen lagrer ingenting av det.

## Sammenlign spilletiden din med venner på telefonen også (3.2.1)

- **Android og iPhone:** sammenligningen med Steam-vennene dine åpnes nå fra statistikksiden i appen: plassen din, hvem som er rett over og under deg, alle i rekkefølge, og hvert spill ved siden av vennen som har spilt det mest. Alle timer eller de siste to ukene, med søk.
- **Én venn:** trykk på et navn for å se hvert spill dere begge eier, side om side, alle eller bare dem der en av dere leder. «Les på nytt» spør Steam igjen, gjennom PC-en.
- **Navnene blir i dine hender:** de går bare til sammenkoblede telefoner og bare over den krypterte linjen, og telefonen lagrer ingenting av det. Hvilke telefoner som får se dem, stilles inn på PC-en: alle, dem med «Styre», bare administratortelefoner eller ingen (`remote_friends`).

## Begge tidene på telefonen: for spillene du har nå, og med alle gratispakker (3.7.2)

- **Halvveis, ærlig fortalt:** mens Gratispakker kjører, viser siden Spilletid på telefonen to tider, hver med sin prosent, både for Android og iPhone: til spillene du har nå, er ferdige, og til alt er ferdig som Gratispakker fortsatt bringer. Under står det hvor mange pakker som fortsatt kommer, og når alt skal være ferdig. Nettlesersiden viser det også.
- **Ett anslag for alle:** dataprogrammet, telefonene og nettlesersiden regner nå med de samme tallene. Til nå visste ikke telefonene at Gratispakker stadig legger til spill, eller at prestasjoner tar plasser fra spilletiden.

## Steam-innlogging med telefonen virker igjen, med en advarsel før den går ut (3.7.3)

- **Steam vil se det med egne øyne:** Steam-appen godtar ikke lenger en innloggingslenke som en annen app åpner, den insisterer på å skanne. Derfor viser PC-en nå QR-koden stort foran alt annet, og telefonappen leder til Steams skanner, både på Android og iPhone. Er Steam-appen på en annen enhet, kan telefonen vise koden selv.
- **Advart før lysene slukkes:** kan ikke innloggingen fornye seg selv lenger, for eksempel etter et nytt Windows, sier PC-en og telefonen fra mens den fortsatt virker, med timene som er igjen. Til nå stoppet den ganske enkelt en dag senere. Begge kan slås av.

## Spilletid bygges av blokker, på en egen side (3.1.7)

- **Blokker i stedet for en lang liste med innstillinger:** hva som kjører, hvor lenge og i hvilken rekkefølge, stilles nå inn på selve siden Spilletid. En plan består av blokker som kjører etter hverandre, for eksempel: først betalte spill opp til 36 til 384 timer, deretter hvert gratisspill opp til 10 timer. Du kan ha flere planer og bytte mellom dem.
- **Android og iPhone:** de samme blokkene åpnes fra siden Spilletid i appen.

## Kortvakt (3.3.1)

- **Også på Android og iPhone:** siden for samlekort sier når PC-en så etter sist, når den ser etter igjen, og hvorfor den venter. Alle innstillinger finnes der også.

## Overvåk og ta vare på Workshop-moddene dine (3.5.9)

- **På Android og iPhone:** den samme listen med søk og filtre, også i demoen. Du kan starte et nytt blikk eller en kopi derfra; filene blir alltid på PC-en, og mapper sendes aldri.
- Telefoner ser moddene med tilstand og størrelse, aldri en mappe på denne PC-en. Kopier havner alltid på PC-en. Skjulte spill forblir skjult.

## Programmer som starter og slutter sammen med spillene dine (3.5.8)

- **På Android og iPhone:** du ser hvilke programmer som er åpne, og hva som skjedde sist, også i demoen, og kan slå hvert av dem på eller av. En telefon kan verken legge til eller starte et program, og den ser aldri en fil eller mappe.
- Telefonen ser navnene på programmene, om de er åpne, og hva som skjedde sist, aldri en fil eller mappe. Telefoner som får styre, kan slå et program på eller av. De kan verken legge til eller starte et.

## Spillene dine fra andre butikker, sammenlignet med Steam (3.5.6)

- **På Android og iPhone:** den samme listen med søk og filtre, også i demoen. Mapper sendes aldri, skjulte spill holdes utenfor, og du bestemmer hvilke telefoner som får se den.
- Telefonen får navnene, butikkene, om et spill er installert, timene dine og treffet på Steam. Den får aldri en mappe. Skjulte spill holdes utenfor.

## Egne notater, vurderinger og tilstander for hvert spill (3.5.5)

- **På Android og iPhone:** les, skriv, vurder og fest på sofaen, også i demoen. Er notatet endret på PC-en i mellomtiden, overskrives ingenting; du får beskjed i stedet. Telefonen beholder ingen kopi, og du bestemmer hvilke telefoner som får se notatene.
- Telefonen får alt du har skrevet, vurderingene dine, tilstandene og timene dine, alltid kryptert. Den beholder ingenting av det. Telefoner som får styre, kan også skrive. Skjulte spill holdes utenfor.

## Se spillagringene i Steam Cloud og kopier dem til PC-en din (3.5.3)

- **På Android og iPhone:** den samme listen med søk og filter, også i demoen, og en knapp som får PC-en til å kopiere ett spill eller alle. Kopiene havner alltid på PC-en, og telefonen ser ingen filnavn.
- Telefoner ser spillene med antall og størrelse på filene, aldri filnavn eller innhold. Kopiene går alltid til PC-en. Skjulte spill holdes utenfor.

## Hvor mange som spiller spillene dine akkurat nå (3.5.2)

- **På Android og iPhone:** den samme listen med søk og filter, også i demoen. Skjulte spill holdes utenfor.
- Telefonen får navnene på spillene dine, hvor mange som spiller dem, og dine egne timer. Skjulte spill holdes utenfor.

## Se, endre og hent tilbake startalternativene for alle spillene dine (3.5.0)

- **På Android og iPhone, bare til å lese:** et startalternativ kan starte et hvilket som helst program, så ingen telefon kan endre ett. Passord og nøkler i dem sladdes før PC-en sender dem.
- Bare til å lese: startalternativer kan starte hvilket som helst program, så de endres bare på PC-en. Passord og nøkler i dem er sladdet, skjulte spill holdes utenfor.

## Se hvilke DLC-er spillene dine mangler, og hva de koster (3.4.9)

- **Også på Android og iPhone:** siden «DLC-er til spillene dine» i biblioteket viser de samme listene. Telefonen lagrer ingenting av det.
- Telefonen får navn og pris på DLC-ene som mangler, og hvor mange DLC-er du har til hvert spill. Skjulte spill holdes utenfor.

## Se hvilke av spillene dine som ikke lenger kan kjøpes (3.4.7)

- **Også på Android og iPhone:** siden «Ikke lenger til salgs» i biblioteket viser den samme listen. Telefonen lagrer ingenting av den.
- Telefonen får navnene på disse spillene, siden når de er borte, og timene dine i dem, om du vil også dem fra ønskelisten. Skjulte spill holdes utenfor.

## Steams nedlastinger på et blikk (3.4.6)

- **Også på Android og iPhone:** siden «Steam-nedlastinger» i biblioteket viser det samme. En telefon som får styre, kan la idlingen gjøre plass eller fortsette. Telefonen lagrer ingenting av det.
- Telefonen får navn og størrelse på det Steam laster ned og har lastet ned, hastigheten, og om idlingen gjør plass. Ingen mapper. En telefon som får styre, kan la idlingen gjøre plass eller fortsette.

## Arbeid deg gjennom skambunken din (3.4.4)

- **Også på Android og iPhone:** siden «Skambunken» i biblioteket viser de samme listene. En telefon som får styre, kan også sette tilstanden til et spill. Telefonen lagrer ingenting av det.
- Telefonen får navnene på spillene dine med tilstanden deres, dine egne timer, gjennomspillingstiden og når du sist virkelig spilte. Den kan også sette tilstanden til et spill.

## Et troféskap med de sjeldneste prestasjonene dine (3.4.3)

- **Også på Android og iPhone:** siden «Troféskap» i biblioteket viser de samme listene og bryteren. Telefonen lagrer ingenting av det.
- Telefonen får navnene på de sjeldneste prestasjonene dine med spillene deres, poengene og summene. Skjulte spill holdes utenfor.

## En dagbok over det du virkelig har spilt (3.4.1)

- **Også på Android og iPhone:** siden «Spilldagbok» i biblioteket viser de samme listene. Telefonen beholder ingenting av det og kan ikke slette noe.
- Telefonen får vite når du spilte hvilket spill og hvor lenge, og de ekte timene i biblioteket ditt. Ingenting kan endres eller slettes fra telefonen.

## Hvilke spill som kan vike når en disk er full (3.4.0)

- **Også på Android og iPhone:** siden «Frigjør plass» i biblioteket viser hver disk og den samme listen. Telefoner som får styre PC-en, kan beskytte et spill. Ingenting kan avinstalleres fra telefonen.
- Telefonen får kortnavnet på hver disk, den ledige plassen på den, og navnet, størrelsen, egne timer, siste spilling og alderen på spillagringskopien for hvert spill. Ingen mapper. Ingenting kan avinstalleres fra telefonen.

## Skjermbilder som kopieres til din egen mappe av seg selv (3.3.8)

- **Også på Android og iPhone:** siden «Skjermbilder» i biblioteket viser hvor mange bilder hvert spill har, og hvor mange som har en kopi. Telefoner som får styre PC-en, kan få nye kopiert. Små forhåndsvisninger på telefonen er av til du tillater dem på PC-en, fordi skjermbilder kan vise chatter eller navn.
- Bare navnene på spillene, antall, datoer og størrelser går til de telefonene. En telefon som får styre, kan også få nye bilder kopiert.
- Av til du slår det på, fordi skjermbilder kan vise chatter eller navn. Bare Steams lille forhåndsvisning sendes, omtrent 200 piksler bred, over den krypterte linjen, og bare når du åpner et spill i appen. Telefonen lagrer den ikke.

## Steam-sjekken merker når Steam endrer noe (3.3.7)

- **Også på Android og iPhone:** siden «Steam-sjekk» i biblioteket viser hver linje, med det som trenger et blikk, først. Telefoner som får styre PC-en, kan starte en sjekk. På PC-en velger du hvilke telefoner som ser den.
- Siden viser bare hvilke svar som er som ventet, aldri hva som står i dem.

## Steam-nivået ditt og den billigste veien oppover (3.3.5)

- **Også på Android og iPhone:** siden «Steam-nivå» i biblioteket viser nivå, mål og liste. Telefoner som får styre PC-en, kan få den til å spørre Steam igjen og se etter billigere sett. På PC-en velger du hvilke telefoner som ser det.
- Nivået ditt, XP-en din og merkene på den billigste veien går til de telefonene. En telefon som får styre, kan også få PC-en til å spørre Steam igjen.

## Spillagringer som sikkerhetskopieres av seg selv (3.3.4)

- **Også på Android og iPhone:** siden «Spillagringer» i biblioteket viser hvilke spill som har sikkerhetskopier, fra når og hvor store. Telefoner som får styre PC-en, kan starte en sikkerhetskopi der. Ingen fil går noen gang til telefonen, og sikkerhetskopier legges bare tilbake på PC-en.
- Bare navnene på spillene og dato og størrelse på sikkerhetskopiene går til de telefonene, aldri en fil. En telefon som får styre, kan også starte en sikkerhetskopiering.

## Ønskepriser for ønskelisten din (3.3.3)

- **Også på Android og iPhone:** siden «Ønskeliste og tilbudsalarm» i biblioteket viser priser, laveste priser og når et tilbud slutter, med søk og filtre. Telefoner som får styre PC-en, kan sette ønskepriser der. På PC-en velger du hvilke telefoner som ser listen, og telefonen beholder ingenting.
- Listen, prisene og ønskene dine går da fra denne PC-en til de telefonene, bare over den krypterte linjen. For å endre et ønske trengs en telefon som får styre.

## Kjøp kort som mangler (3.2.7)

- **Også på Android og iPhone:** «Kjøp kort som mangler» i statistikken og på siden for samlekort. PC-en regner, telefonen åpner Steams side i nettleseren sin, der du må være logget inn.
- Kontroller prisene hos Steam og trykk på knappen der. Steam legger inn kjøpsordrer og trenger nok penger i Steam-lommeboken din. Kort du kjøper, kan ikke selges eller byttes på en uke. Kjøpsordrer som fortsatt er åpne, telles ikke med her.
- **Alle, ikke bare de ti første:** PC-en leser nå litt etter litt prisene på alle sett som passer, enten telefonen er åpen eller ikke. Den spør sakte nok for Steam, så en lang liste tar noen timer. Etter en omstart fortsetter den der den slapp. (3.9.8)
- **En gammel pris blir stående, med dato:** før forsvant den etter seks timer og ble «ukjent pris» igjen. Kurven fylles fortsatt aldri etter gamle priser; PC-en spør Steam på nytt først. (3.9.8)
- **Du ser hvor langt den er:** PC og telefon viser for eksempel «120 av 507» og sier hvorfor en pris fortsatt mangler. (3.9.8)
- **Først det som er påbegynt:** listen viser nå bare hva det neste merket i hvert sett mangler, så 22 kort per sett blir en håndfull. Utregningen opp til valgt merkenivå er ett trykk unna. (4.0.1)
- **Sorter som du vil:** færrest manglende kort, billigst, mest spilt eller etter navn, nå også på telefonen. (4.0.1)
- **Hva det gir:** siden sier hvor mange merker, og omtrent hvor mye penger, det neste Steam-nivået krever, og hvor mange XP alle åpne sett gir til sammen. Komplette sett og kort som fortsatt kan falle gratis, telles for seg. (4.0.1)

## Usynlig for venner (3.2.9)

- **Også på Android og iPhone:** sidene for spilletid og prestasjoner viser om du er skjult, og «Vis meg nå» eller «Skjul meg igjen» endrer det for denne kjøringen. Alle innstillinger finnes på telefonen også.
- Mens spill idles, viser Steam deg som frakoblet for vennene dine. Etterpå kommer den gamle statusen tilbake. Det endrer ingenting på profilen din: timene og de nylig spilte spillene er fortsatt synlige der, slik personverninnstillingene dine tillater.

## Betalte priser (3.3.0)

- **Også på Android og iPhone:** siden «Betalte priser» i biblioteket viser summer, kjøp og frister, med søk og filtre. Bare administratortelefoner ser den hvis du ikke velger noe annet på PC-en, og telefonen beholder ingenting.
- Hva du kjøpte og hva det kostet, går da fra denne PC-en til de telefonene, bare over den krypterte linjen. Ingen betalingsdata leses eller sendes.

## Selg hele lageret i ditt eget tempo (3.2.5)

- **Android og iPhone:** mens PC-en selger, viser startsiden det samme med pause, stopp og tempo. Telefonen starter aldri et salg og bekrefter aldri noe.
- **Så Steam Guard henger med:** hvis du vil, ta en lengre pause etter et antall gjenstander, vent mens for mange annonser fortsatt er ubekreftet, og velg rekkefølgen (som i listen, dyreste eller billigste først, spill for spill). Å bekrefte er fortsatt din jobb, i Steam-appen.

## Skjul enkeltspill i hver liste (3.2.2)

- **Android og iPhone:** trykk på et spill, så «Skjul spillet». Siden *Lister* viser hvor mange som er skjult, og bringer tilbake ett eller alle.
- **Det kjører videre:** et skjult spill idler fortsatt og teller fortsatt i summene. Det er forskjellen fra utelukkelseslisten, som stopper et spill, men fortsetter å vise det.

## Android-appen: prøv den uten PC (2.9.0)

- **Demo:** *Prøv demoen* på den tomme startsiden (eller nederst i appinnstillingene) åpner en oppdiktet PC med oppdiktede spill. Hver side kan åpnes og brukes, ingenting sendes. iPhone-appen har hatt det en stund.
- **Hva appen gjør, på ett sted:** nederst i appinnstillingene finner du nå hva appen er til for, hva Steams regler sier om det, personvernerklæringen og kildekoden.
- **Klar for Google Play:** hver utgivelse inneholder nå også filen til butikken (`Google-Play.aab`). Appen i den har ingen egen oppdaterer, fordi Google Play gjør det der. Appen fra GitHub oppdaterer seg selv som før.
- **I demoen ser du bare demoen:** mens den er åpen, handler varslene, den faste meldingen, flisen og widgetene bare om den oppdiktede PC-en. Den virkelige PC-en din idler videre, men telefonen melder ikke om den. Når du forlater demoen, er den tilbake av seg selv, og tiden i demoen teller ikke som et brudd. Lar du demoen stå åpen og legger bort telefonen, melder PC-en din seg igjen etter omtrent en time. (2.9.9)
- **Android: «Direkte fremdrift» forsvinner med en gang:** fremdriften i statuslinjen ble før stående i opptil fire minutter etter at du slo den av, fordi telefonen fortsatt ventet på et svar fra PC-en. Nå forsvinner den straks og blir borte, også etter at varslene er slått av og på igjen. Den lille stille meldingen hører til «Meld med en gang»; Android krever den mens linjen er åpen. (2.9.9)

## Administrer telefoner: hver telefon med sin egen nøkkel og egne rettigheter (2.5.7)

- **Hver telefon for seg:** *Innstillinger → Telefonfjernkontroll* viser alle sammenkoblede telefoner med navn, enhet, når de sist ble sett, og over hvilken vei. Hver kan få nytt navn og logges av alene, de andre forblir sammenkoblet.
- **Rettigheter:** Bare se, Styre eller Administrator for hver telefon. Bare en administratortelefon får administrere de andre. PC-en kontrollerer rettighetene ved hver eneste forespørsel; appen skjuler bare det som ikke er tillatt.
- **Logget av betyr ute, på farten også:** hver telefon har nå sin egen nøkkel til PC-en og til Cloudflare-postkassen. Til nå stengte ikke en ny kode postkassen for gamle telefoner. PC-en ber deg sette opp en eldre postkasse én gang til; telefonene merker ingenting av det.
- **Ingen ny tilkobling:** telefoner som allerede er sammenkoblet, fortsetter som før og henter nøkkelen sin av seg selv med den nye appen. En telefon som er logget av, sier det vennlig og tilbyr å koble til igjen.
- **Uten vinduet også:** `steam-idle phones` gjør det samme på kommandolinjen, og en administratortelefon gjør det i telefonappen.

## Innstillingene i programmet på telefonen (2.9.8)

- **Nesten hver bryter, hvert tall og hvert valg i PC-programmet er nå på telefonen:** under *Innstillinger → Programinnstillinger*, med de samme sidene som i vinduet. Det du endrer, gjelder på PC-en med en gang, hjemme og på farten.
- **Finn i stedet for å bla:** ett søk går gjennom alle sider. Hver innstilling viser hva den gjør, og hva som anbefales, og ett trykk henter anbefalingen tilbake.
- **Du bestemmer hvem som får:** telefoner med «Bare se» bare ser. *Telefoner med «Styre» får endre programmets innstillinger* kan slås av. Sider om tilgang, innlogginger og andre tjenester krever alltid en administratortelefon.
- **Fortsatt bare på PC-en:** tabeller, innlogginger, knapper, designet og et par ting som kunne stenge deg ute. Passord og nøkler reiser aldri, telefonen ser bare om et er lagret. Mer følger steg for steg.

## Navn på denne enheten (2.7.3)

- **Ingen navnløs «iPhone» lenger:** PC-en viser nå den nøyaktige modellen av seg selv, for eksempel «iPhone 17 Pro». Telefoner som allerede er sammenkoblet, melder det neste gang de når PC-en, ingen trenger å koble til på nytt.
- **Navnet fra iPhone-innstillingene:** Apple skjuler det for apper. Snarveier-appen får lese det og gi det videre: *Innstillinger → Navn på denne enheten* i telefonappen viser de fire stegene. Med en automatisering holder det seg oppdatert av seg selv.
- **Eller et eget navn:** på samme sted kan du skrive inn et, eller alltid vise modellen. Et navn gitt på PC-en går først.

### Android-telefoner viser modellen sin (2.8.7)

- **«Galaxy S24 Ultra» i stedet for «SM-S928B»:** i listen over telefoner vises en Android-telefon nå av seg selv med modellnavnet den selges under. Appen har med seg over 12 000 telefoner og nettbrett fra Googles offentlige enhetsliste, ingenting slås opp på nett.
- **Du bestemmer:** *Appinnstillinger → Navn på denne enheten* tilbyr modellen (anbefales), navnet fra Android-innstillingene eller et eget. Et navn gitt på PC-en går først.
- **Produsenten foran, hvis du vil:** en ny bryter gjør «Pixel 8» til «Google Pixel 8» og «iPhone 17 Pro» til «Apple iPhone 17 Pro». Den finnes på Android og på iPhone, og er av i begynnelsen.
- **Ingen ny tilkobling:** telefoner som allerede er sammenkoblet, melder det neste gang de når PC-en. Fra nå av melder de også et nytt navn eller en ny Android-versjon.
- **iPhone: produsentbryteren godt synlig:** «Vis produsenten foran modellen» er nå rett i *Appinnstillinger*, ikke bare bak «Navn på denne enheten». Bruker telefonen sitt eget navn, sier bryteren at den ikke endrer noe for øyeblikket. Det sier Android også. (2.9.3)

## Meldingsapp mellom PC og telefoner, ende-til-ende-kryptert (2.5.8)

- **Skriv til hverandre:** den nye siden *Meldingsapp* sender meldinger fra PC-en til en telefon og tilbake. Med flere telefoner finnes det samtaler mellom to og grupper, også fra telefon til telefon. Hjemme over Wi-Fi, på farten over din egen Cloudflare-postkasse.
- **Ende-til-ende-kryptert:** enheten som sender, forsegler hver melding, og bare mottakerne kan åpne den. Verken Cloudflare eller, mellom to telefoner, PC-en i midten kan lese den. Gamle nøkler kastes jevnlig, og en telefon som er logget av, får ingen nye meldinger.
- **Topphemmelig:** dekk til meldinger til noen trykker på dem, la dem ødelegge seg selv etter lesing, sammenlign et sikkerhetsnummer på 60 sifre, eller ødelegg alt med én knapp.
- **Du bestemmer:** hva et varsel røper, om andre ser at du har lest noe, hvor lenge meldinger blir, og hvor ofte nøklene byttes. I appen sier «Hva som er beskyttet» hva som er trygt, og hva som ikke er det.

**Hva som er beskyttet**

- Hver melding forsegles på enheten som sender, og kan bare åpnes på dem som mottar (HPKE med X25519 og AES-256, signert med Ed25519). Verken Cloudflare eller, mellom to telefoner, PC-en i midten kan lese den.
- PC-en ser hvem som skriver til hvem og når, og omtrent hvor mye. Cloudflare ser bare at noe passerer.
- Brevnøkler byttes ut jevnlig og kastes. Det noen tar opp i dag, kan ikke åpnes lenger noen uker senere, ikke engang med en stjålet enhet.
- Ikke beskyttet: en ulåst eller infisert enhet, skjermbilder, noen som titter deg over skulderen. Til du har sammenlignet sikkerhetsnummeret, godtas den første nøkkelen på tillit. Fremtidige kvantedatamaskiner kan kanskje åpne brev som er tatt opp.
- Med samme innstillinger på alle enheter forteller de som er med, hverandre om innstillingene sine, forseglet som alle meldinger. Ingen er med uten et ja på selve enheten. Den som er med, kan også endre innstillinger for de andre, for eksempel når gamle meldinger slettes.
- Ingen uavhengig ekspert har kontrollert denne meldingsappen. Til ekte avfyringskoder bør du fortsatt bruke den røde telefonen.

**Meldingsapp: de samme innstillingene på alle enheter (2.9.5)**

- **Én bryter, og alle enheter er enige:** slå på «Samme innstillinger på alle enheter» i innstillingene til meldingsappen. Endre noe på én enhet, for eksempel hvor lenge meldinger blir, så endres det på PC-en og på hver telefon som er med, både for samtaler mellom to og for grupper.
- **Spurt én gang, så aldri mer:** hver av de andre enhetene viser spørsmålet én gang, og ingenting endres der før du sier ja. Etter det går det av seg selv, også på farten. En enhet som var av, tar det igjen neste gang den er på nett.
- **Grupper også:** du kan gi en gruppe nytt navn og endre hvem som er med i den, fra hver enhet som er med, ikke bare fra den som laget den.
- **Du bestemmer hva som deles:** under «Hva denne enheten deler med de andre» kan hver enhet beholde enkelte innstillinger for seg selv, eller melde seg ut igjen når som helst. Innstillingene reiser forseglet som hver melding. Alle enheter trenger denne versjonen.

**De samme innstillingene på alle enheter, ikke bare i meldingsappen (2.9.7)**

- **Én endring, og den gjelder overalt:** «Samme innstillinger på alle enheter» har nå sin egen side i innstillingene på PC-en og telefonene. I tillegg til meldingsappen dekker den hva du får varsler om, loggen, pingen, endringsloggen, oppdateringer, veien til PC-en og mer. PC-en blir med på de innstillingene den har felles med telefonene.
- **Det som blir på hver enhet:** design, farger, tekststørrelser, innlogginger, nøkler og mapper deles aldri. Under «Delt fra de andre innstillingene» kan hver enhet også utelate hele temaer.
- **Allerede slått på?** Da spør hver enhet én gang til om de andre innstillingene får være med. Til du sier ja, deles bare meldingsappen. Alle enheter trenger denne versjonen.

## iPhone-app med Liquid Glass (1.4.2)

- Siden 1.4.2 er iPhone-appen bygget for iPhone (SwiftUI). På **iOS 26** tegnes den i Apples *Liquid Glass*; på iOS 17–18 i frostet glass. Installer `…-iOS-unsigned.ipa` med Sideloadly som før – de sammenkoblede PC-ene dine blir.
- **Innstillinger → Design** velger utseendet (automatisk, Liquid Glass, frostet glass, massive kort), klart eller vanlig glass, aksentfarge, bakgrunn (nordlys, fargeovergang, spillomslag, ensfarget), mørkt/lyst og vibrasjon. **Avansert** folder ut hjørneradius, avstander, sammensmelting, fanelinje og statuslinje (iOS 26), omslag, ring eller stolpe, oppdateringsintervall, loggstørrelse, *spør før stopp*. Anbefalte verdier er merket.
- App-ikonet følger Hjem-skjermen: lyst, mørkt, tonet, og på iOS 26 klart eller tonet glass. iPhoner eldre enn iOS 17 kan bruke den klassiske Flutter-utgaven (`…-iOS-Flutter-classic.ipa` i All-Files-ZIP-en til v2.4.9, den siste).

## iPhone-appen med hver detalj og et nytt design (2.0.5)

- **Hvert kort kan åpnes:** spilletid, prestasjoner, Gratispakker, bibliotek, samlede timer, snubletråd og Steam-arrangementer har nå hver sin egen side. Det har hvert spill også, med pris, gjennomspillingstid, ProtonDB og prestasjonene. Hemmelige forblir dekket til du trykker på dem. Android-appen har de samme sidene.
- **Nytt utseende for iOS 27:** omslag fylles med farge nedenfra til målet er nådd, store tall sier på et blikk hva som skjer, og kort og knapper er Liquid Glass. Eldre iPhone-er fra iOS 17 får matt glass.
- **Også utenfor appen:** liveaktivitet på låseskjermen og i Dynamic Island, widgeter, brytere i Kontrollsenter, Siri og Snarveier, og vibrasjon. Alt kan slås av eller stilles inn i innstillingene.
- **En ærlig merknad:** installert med Sideloadly vil widgetene trolig bare vise et hint i stedet for tall, fordi den usignerte filen mangler Apples tillatelse til en felles mappe. Så langt har ekstrafunksjonene bare kjørt i Apples simulator, ikke på en virkelig iPhone.

## iPhone-appen: navn, demo og AltStore (2.0.6)

- **Nytt navn på iPhone:** appen heter nå *Idle Remote*. Den er ikke et offisielt produkt fra Valve. PC-programmet og Android-appen beholder navnene sine, og de sammenkoblede PC-ene dine blir.
- **Prøv den uten PC:** *Prøv demoen* på startskjermen eller under *Om* åpner hver side med en oppdiktet PC og oppdiktede spill. Et banner sier det, ingenting går til Steam, og ett sekund teller som ett minutt.
- **TestFlight og AltStore PAL er forberedt, men ikke åpne ennå.** De krever en betalt Apple-konto og at Apple kontrollerer hver versjon. Installer til da med Sideloadly som før. AltStore PAL er bare tilgjengelig i EU, Japan og Brasil.

## Varsler – rett fra telefonappen (2.3.7)

- **Android: med en gang, uten en app til:** telefonappen har sin egen linje til PC-en, hjemme direkte og på farten gjennom din egen postkasse. Android viser en liten stille melding for det, som du kan skjule. Du velger hva som meldes.
- **iPhone: forberedt, ikke ferdig:** ekte push krever en betalt Apple-utviklerkonto og en nøkkel i din egen Cloudflare-postkasse. Til da bestemmer iOS når appen får se etter, så en melding kan komme sent.
- **Testknapp:** på PC-en og i telefonappen. Appen ntfy blir som en annen vei, men trengs ikke lenger.
- **Hvis du bruker postkassen:** sett den opp én gang til på PC-en, så kommer meldinger med en gang på farten også. Telefonene forblir sammenkoblet.

**Mobilappen forteller om nye versjoner (4.0.2)**

- **Telefonen sier fra når det er en ny versjon:** varselet oppgir versjonen og forteller på én linje hva som er nytt, på appens språk. Et trykk åpner endringsloggen.
- **Ingen ny flom:** den første versjonen meldes med en gang, og alt som følger i løpet av seks timer, kommer samlet i ett varsel. Én gang om dagen eller hver for seg går også, eller ikke i det hele tatt.
- **Android og iPhone:** begge appene kan det. Uten Apples push bestemmer iOS når en iPhone får se etter, så der kan varselet komme flere timer senere. Appen sier det ved siden av bryteren.
- **PC-en din finner versjonen:** skrivebordsappen gir den videre så snart filene er klare, også hvis den nettopp har oppdatert seg selv. Da må søket etter oppdateringer være slått på der.

**Varsler: én melding i stedet for 29, og ryddigere innstillinger (2.9.6)**

- **Én melding i stedet for 29:** nye gratispakker og ferdige spill samles og kommer sammen, for eksempel «29 nye gratispakker er her 💸», med de første navnene under. Pakker som programmet legger til av seg selv så snart de dukker opp, telles nå også med.
- **Først hva, så når:** varselsiden i telefonappen spør nå i denne rekkefølgen hva du vil høre om, og når: så snart det er ro, med et fast mellomrom, én gang om dagen eller med en gang. «Når» gjelder for alle telefoner til denne PC-en og kan endres på telefonen og på PC-en.
- **For venner av spam:** hver pakke som sin egen melding finnes fortsatt, som «Med en gang, hver eneste (mange meldinger)». Det er bare ikke standarden lenger.
- **ntfy er flyttet bakerst:** den ekstra appen er foldet sammen og bedre forklart. På Android trenger ingen den, telefonappen sier fra selv. Den hjelper bare på iPhone hvis meldinger må komme med en gang.

## Push til telefonen (1.8.8)

Når telefonen også når telefonappen er lukket eller du er borte fra hjemmet. Gratisappen ntfy viser meldingene. De går gjennom serveren dens, som kan lese dem og ser internettadressen til denne PC-en.

1. Installer gratisappen ntfy på telefonen (App Store eller Google Play).
2. Trykk på + der og skriv inn kanalnavnet nedenfor.
3. Send en test.

- **Slik virker det:** Apple tillater ikke push for apper installert med Sideloadly, derfor tar gratisappen *ntfy* (iPhone og Android) imot meldingene. Slå det på, skriv inn den private kanalen i ntfy én gang, send en test.
- **Alarm når PC-en blir stille:** fryser PC-en eller mister strømmen eller internett, ringer telefonen etter 30 minutter (kan stilles inn). Alarmen ligger klar på serveren, og PC-en skyver den foran seg så lenge den lever.
- **Fra telefonen også:** telefonappene har en ny del som slår på push, viser og kopierer kanalen og sender en test.
- **Du bestemmer:** av som standard, fordi meldingene går gjennom ntfy-serveren. Hva som meldes, stilletid, samling, viktighet, en daglig grense, egen server og mer kan stilles inn, også i servermodus uten vindu.
- ntfy.sh tillater et begrenset antall meldinger per internettadresse og dag. Bak en VPN deler du dem med fremmede. Med en gratis ntfy-konto og tokenet dens har du din egen kvote.

## God morgen-rapport (1.9.6)

En kort melding hver morgen: hvor mange timer som har kommet til siden forrige rapport, nye gratisspill, prestasjoner og feil. Det som går til telefonen din gjennom en fremmed push-server, inneholder bare tall, hvis du ikke tillater spillnavn der.

- **Hver morgen på telefonen:** hvor mange timer som er kommet til siden forrige rapport og for hvilke spill, nye gratisspill, prestasjoner, feil og hva som kjører akkurat nå. Rapporten kommer i telefonappen, og også gjennom ntfy hvis pushmeldinger er slått på.
- **Ingenting telles to ganger:** programmet husker et bilde av biblioteket ditt og sammenligner det neste morgen. Stopp, pauser og oppdateringer imellom endrer ingenting.
- **Lite forlater hjemmet ditt:** det som går gjennom ntfy-serveren, inneholder bare tall. Navn på spill går dit bare hvis du slår det på selv.
- **Du bestemmer:** tid og dager, hva som er med, hvor mange navn, hvor sent den fortsatt får komme når PC-en var av, ingen melding når ingenting har skjedd. En knapp viser rapporten når som helst.

## Steam-innlogging med telefonen (2.0.3)

Når Gratispakker trenger en ny innlogging, starter ett trykk i telefonappen den. PC-en viser en QR-kode, du skanner den med den offisielle Steam-appen og godkjenner der. Ikke noe passord går gjennom dette programmet. Trenger den krypterte telefonfjernkontrollen.

- **Begynn på telefonen, skann på PC-en:** når Steam-innloggingen er utløpt, viser telefonappen hvilken PC som spør. Ett trykk, og den PC-en viser en QR-kode, du skanner og godkjenner den i den offisielle Steam-appen, og Gratispakker fortsetter der det stoppet.
- **Passordet ditt blir hos Steam:** det går aldri gjennom dette programmet. Lenken reiser bare over den krypterte forbindelsen til telefonen din, aldri gjennom ntfy og aldri inn i loggen. Godkjenn bare når du nettopp har trykket selv.
- **Fornyer seg selv:** PC-en oppbevarer den godkjente innloggingen kryptert med AES-256 og fornyer den uten nettleser. Du kan slå det av, og også stille inn meldingen til telefonen, ventetiden og navnet Steam viser.
- **En ærlig merknad:** å be Steam om lenken er testet på ordentlig. Alt etter godkjenningen er så langt bare testet med et simulert Steam.

## Steam Deck (1.9.2)

En plugin for [Decky Loader](https://decky.xyz/) viser idlestatusen i spillmodus. Decken ser bare på og gir kommandoer; selve idlingen skjer fortsatt på PC-en.

1. **Skaff Decky:** installer Decky Loader i skrivebordsmodus, hvis du ikke har det ennå.
2. **Last ned pluginen:** fortsatt i skrivebordsmodus laster du ned `SteamIdleAutomation-vX.Y.Z-Steam-Deck.zip` fra utgivelsen. Ikke pakk den ut.
3. **Installer:** tilbake i spillmodus trykker du på knappen **…** → Decky (støpselikonet) → tannhjulet. Slå på *Developer mode* under *General*, og velg så *Developer → Install Plugin from ZIP File → Browse*.
4. **Koble til:** slå på telefonfjernkontrollen på PC-en. I pluginen velger du *Søk i hjemmenettverket* eller skriver inn adressen, sammenligner fingeravtrykket med det på PC-en og skriver inn koden på 8 tegn.

- **Viser:** spilletid, prestasjoner og gratispakker med fremdrift og gjenværende tid, spillene som kjører nå, og hvorfor noe er på pause. En prikk på ikonet viser det med ett blikk: grønn = kjører, gul = venter, grå = av, rød = PC-en kan ikke nås.
- **Meldinger:** mål nådd, alt ferdig, pakker lagt til, stoppet; mer under *Innstillinger*, flere valg under *Avansert*.
- **Sikkerhet:** samme kryptering, sertifikatkontroll og engangskoder som telefonappen. Tilkoblingen lagres på Decken i en fil bare brukeren av Decken kan lese; selve filen er ikke kryptert. *Ny kode* eller et nytt passord på PC-en stenger en mistet Deck ute.
- **Oppdateringer:** Decky oppdaterer ikke plugins fra en ZIP-fil av seg selv. Installer den nye ZIP-filen på samme måte; tilkoblingen din blir.
- **En ærlig merknad:** foreløpig testet uten en ekte Steam Deck. Kontrollerfokus, skjermtastaturet og hvilemodus er de mest sannsynlige stedene for overraskelser.

## På farten

### Telefonfjernkontroll på farten (uten VPN) (2.1.6)

Nå denne PC-en hvor som helst fra. Telefon og PC møtes ved en postkasse i din egen gratis Cloudflare-konto. Cloudflare bærer bare forseglede brev: de er kryptert, og bare denne PC-en og de sammenkoblede telefonene dine har nøkkelen.

1. Lag en gratis konto hos Cloudflare (eller bruk den du har).
2. Åpne tokensiden. Alt er allerede fylt ut: «Continue to summary», så «Create Token», og kopier det.
3. Lim det inn her og sett opp. Programmet bruker tokenet én gang og tar ikke vare på det.
4. Koble så telefonen til med QR-koden. Én gang er nok, for både hjemme og på farten.

- **Nå PC-en din fra hvor som helst:** telefon og PC møtes ved en liten postkasse i din egen gratis Cloudflare-konto. Sett den opp én gang med noen få klikk i Innstillinger, gruppen Telefonfjernkontroll. Telefonappene lærer veien av seg selv neste gang du åpner dem hjemme, uten en ny QR-kode. Hjemme snakker de fortsatt direkte med PC-en.
- **Ingen leser med:** hver melding forsegles med AES-256 før den forlater PC-en eller telefonen. Cloudflare bærer bare lukkede konvolutter. Ingen port åpnes i ruteren din, og du bestemmer om telefonen får styre, logge inn på Steam og se loggen på farten, eller bare se.
- **Testet på en virkelig iPhone:** veien gjennom Cloudflare virker på mobildata, selv med PC og telefon i hver sin VPN (Proton VPN). En VPN kan være på, på begge enhetene.
- **Ett kort i stedet for to:** Wi-Fi hjemme og Cloudflare på farten står nå sammen, med enklere forklaringer. Når postkassen er satt opp, forsvinner stegene for oppsettet.
- **Adressen blir:** adressen i QR-koden huskes. En annen brukes først når du bekrefter den. Telefoner som allerede er sammenkoblet, er ikke berørt.
- **Hvilken vei bruker den?** Kortet viser om telefonen din er koblet til over Wi-Fi, Tailscale eller Cloudflare akkurat nå, eller når den var der sist. I alle tre PC-vinduene.
- Dette lar du vanligvis være som det er. En annen adresse trengs bare for Tailscale eller et annet nettverk, og programmet spør før den endres. Cloudflare er ikke i denne listen, fordi telefonen finner den veien av seg selv. (2.2.3)

### Koble til en telefon hvor som helst fra (2.7.2)

- **Ikke noe hjemmenettverk nødvendig:** *Innstillinger → Telefonfjernkontroll → Hjemme og på farten* viser en QR-kode. Skann den med telefonappen, over mobildata, på et annet Wi-Fi eller med VPN på. Til nå måtte en telefon ha vært i samme Wi-Fi én gang.
- **En invitasjon, ikke en hovednøkkel:** QR-koden slipper inn én telefon, i 10 minutter, og kan ikke noe annet. Begge tallene kan stilles inn. Den felles tilkoblingskoden er ikke i den. Telefonen får sin egen nøkkel med en gang, så du kan gi den rettigheter og logge den av som alle andre.
- **VPN-en blir nevnt ved navn:** når PC-en ikke svarer og en VPN er på, sier telefonappen det nå og forteller hva som hjelper, i stedet for bare «kan ikke nås».
- **Hva den trenger:** postkassen i din egen Cloudflare-konto. PC-en sier fra hvis din er for gammel og må settes opp én gang til.

### En telefon kan slippe inn en annen telefon (2.8.8)

- **Ingen trenger å være ved PC-en:** en telefon som er administrator, viser en QR-kode under *Administrer telefoner → Koble til en telefon til*. Den andre telefonen skanner den, eller du sender den som lenke. Det virker fra hvor som helst, gjennom din egen Cloudflare-postkasse.
- **Du bestemmer hva den nye får gjøre:** bare se eller styre, hvor lenge QR-koden gjelder, og hvor mange telefoner den slipper inn. Den gjør aldri noen til administrator; det gjør du etterpå i listen. Mister telefonen som inviterer, administratorrettighetene, er QR-koden ugyldig med en gang.
- **Hva den trenger:** denne versjonen på PC-en og på administratortelefonen, og postkassen. Den nye telefonen trenger versjon 2.7.2 eller nyere.

### Telefonliste: hvor gammel er sikkerhetsoppdateringen i Android? (2.9.4)

- **Den virkelige alderen til en Android-telefon:** Pixel-telefoner sier bare «Android 17», også etter store oppdateringer. Listen over sammenkoblede telefoner på PC-en viser nå også datoen for sikkerhetsoppdateringen. Telefonappen sender den bare til PC-en din, og igjen etter hver oppdatering.
- **Telefoner på etterskudd skiller seg ut:** er oppdateringen mer enn 90 dager gammel, vises en ⚠ ved siden av. Du kan velge antall dager («Merk sikkerhetsoppdateringer som er eldre enn så mange dager») eller slå av datoen («Vis datoen for sikkerhetsoppdateringen til Android-telefoner»), begge under *Telefonfjernkontroll → Avansert*. Appen på telefonen trenger også denne versjonen.

### Den andre måten: Tailscale (VPN)

Installer [Tailscale](https://tailscale.com/) på PC og telefon og bruk adressen merket *Tailscale* (100.x.x.x). Ikke åpne en port i ruteren din.

**Proton VPN og lignende hjelper ikke her:** de leder telefonen til internett, ikke til dine egne enheter, og Android kjører bare én VPN om gangen. Tailscale (gratis til privat bruk) kobler dine egne enheter sammen direkte og kryptert.

Utviklere: API-et er beskrevet i [`docs/REMOTE_API.md`](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/REMOTE_API.md).

## En liten fest når den samlede spilletiden din når et mål, på PC-en og på telefonen (3.0.7)

- **20 000 timer skjer bare én gang:** når den samlede spilletiden din når et mål, sier PC-en og telefonappen fra. Hvert mål feires nøyaktig én gang, også etter en omstart. Passerte du det opptil 7 dager før denne oppdateringen, tas festen igjen.
- **Den er ikke i veien:** et lite varsel med knappen «Vis bildet», ikke noe mer. Det venter mens du spiller selv, og om natten til morgenen.
- **Et bilde å dele:** timene dine, dagene uten pause, datoen og antall spill, bredt, kvadratisk eller stående. På PC-en lagrer eller kopierer du det, på telefonen deler du det. Det blir på enheten din til du gjør det. Alle nådde mål samles under *Nådde mål*.
