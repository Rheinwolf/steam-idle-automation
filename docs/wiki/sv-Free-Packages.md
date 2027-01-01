# Free Packages 🎁

Steam delar regelbundet ut spel, DLC och verktyg gratis (”gratislicenser”). Programmet hittar dem och lägger till dem på ditt konto – som en samlare som går genom butiken och plockar upp varje gratisprov.

## Inloggning

Inlösning kräver en inloggning i Steams butik (kakorna `sessionid` + `steamLoginSecure`).

1. Fliken 🎁 → **🌐 Steam-inloggning**. Ett litet webbläsarfönster (Edge/Chrome/Brave) öppnas.
2. Logga in som vanligt (inklusive Steam Guard). Fönstret stängs av sig självt.
3. Kakorna sparas i `config.json`, krypterade med AES-256-GCM på alla system (sedan 1.3.6; tidigare låg de i Autentiseringshanteraren på Windows), aldrig i klartext. *Kom ihåg mig* förnyar dem var 24:e timme i bakgrunden.
4. **Sedan 1.2.7** överlever inloggningen också uppdateringar och omstarter: när programmet startar utan kakor läser det dem från miniwebbläsaren i bakgrunden (den har en egen Steam-inloggning). Stänger du inloggningsfönstret räknas det som *avbrutet*.
5. **Förnyad i tid:** upp till tre timmar innan Steam-inloggningen går ut hämtar programmet en ny i bakgrunden, utan att avbryta Free Packages. Kryssa för det i *Kom ihåg mig* en gång när du loggar in. Det lilla webbläsarfönstret stängs nu ordentligt, så inloggningen verkligen sparas. **Bara Free Packages väntar:** måste du ändå logga in igen fortsätter speltid och prestationer att köra. Efter inloggningen fortsätter Free Packages med samma paket. Inget meddelande håller längre upp hela programmet. (2.0.0)

## Sökning och filter

- Typer: spel, demon (av som standard), DLC, program, soundtrack, moddar.
- Bara med prestationer (på), bara med samlarkort, sökord.
- **Bara utdelningar** (`free_only_promos`): bara tidsbegränsade erbjudanden med -100 %, inga free-to-play.
- **Bara önskelistan**, hoppa över ignorerade appar, hoppa över det du redan äger.
- Klistra in en lista med SubID från **SteamDB**.

### Finfilter för Free Packages (1.5.1)

- **Filtrera efter betyg, taggar och språk:** Free Packages går att begränsa med lägsta betyg (andel positiva recensioner, minsta antal recensioner), önskade och oönskade taggar, och språk, om du vill bara med fullt ljud. För DLC och demon utan egna recensioner räknas grundspelets betyg. Inget kastas bort: lätta på filtret så är titlarna genast tillbaka.
- **Speltester är en egen typ:** avstängda som standard. Öppna speltester går du med i direkt, stängda begärs bara om du tillåter det. De räknas inte mot Steams aktiveringsgräns.
- **Inlösningen pausar medan du spelar:** när ett spel körs som programmet inte har startat väntar inlösningen och fortsätter när du stänger det, om du vill först efter några extra minuter. På som standard.
- **Efter uppdateringen:** katalogen frågar Steam en gång om språken för alla titlar (omkring 25 minuter i bakgrunden). Alla alternativ finns i `config.json` (`free_*`).

### Nya gratispaket direkt från Steam (1.8.4)

- **Minuter i stället för nästa sökning:** Steam för en offentlig lista över allt som ändras i butiken. Programmet läser den nu var femte minut, och ett nytt gratispaket ställs längst fram i kön i Free Packages, före de tusentals som redan väntar. Hittills dök det upp först när hela listan söktes igenom på nytt.
- **Ingen inloggning:** listan läses anonymt, utan ditt konto, namn eller lösenord. Bara inlösningen behöver din Steam-inloggning, som förut.
- **Gratis, men inte ute än:** sådana paket noteras och läggs till när de har släppts. Det som missades medan programmet var stängt tas igen vid nästa start.
- **Steam-katalogen håller sig också färsk:** samma lista nämner varje spel, DLC och demo som just har ändrats. Med Steam-katalogen påslagen slår programmet upp dem i butiken och skriver svaren direkt i cachen: pris, rabatt, släppdatum, recensioner, nya titlar. Den vanliga kataloguppdateringen är kvar för det Steams lista inte längre täcker.
- **Du bestämmer:** nio alternativ i den nya rutan *Direkt från Steam* i Free Packages: hur ofta, vad som ställs längst fram, vad som meddelas, om fynd löses in direkt även medan Free Packages inte körs (av som standard), och hur länge allt sparas.

### Varje spel tar med sig sina gratis-DLC (2.4.6)

- **Spelet först, DLC precis efter:** Varje gång ett spel läggs till frågar programmet Steam vilka av dess DLC som är gratis och ställer dem näst på tur. Så grundspelet finns redan, och ”behöver grundspelet” händer dem inte längre.
- **Spel du redan har:** De gås igenom i bakgrunden, och igen efter 14 dagar. Det som hittas står i listan med sitt antal prestationer. Allt som kostar pengar sorteras bort.
- **Gratis, men bara via Steam:** Vissa gratis-DLC har inget paket på webben, så bara Steam självt kan lägga till dem. Listan har dem under *Överhoppade*, ett högerklick öppnar dem i Steam, och på begäran gör programmet det av sig självt.
- **Ditt val:** Nio alternativ i den nya rutan *Gratis-DLC till dina spel*: vilka spel, vad som ställs längst fram, vad som läggs till utan *Starta*, meddelanden och hur ofta det tittas igen.

### ”19 inte hämtade än”, fast allt fanns där (2.4.7)

- **Räknat rätt:** Paket från liveflödet och gratis-DLC fanns i listan, men inte i talet för *hämtade*. Så sidan bad om paket som inget klick kunde hämta. Nu räknas allt i listan, och något saknas bara medan sökningen verkligen är ofärdig.
- ***Hämta ALLA* svarar:** Medan paket lades till eller programmet väntade på Steam visade ett klick på den ingenting alls. Nu berättar ett kort meddelande resultatet.

### Fönstret stod still fast bara bakgrunden var upptagen (2.5.3)

- **Free Packages:** Sidan läste Steams långa paketlista om och om igen i själva fönstret. Nu sker det i bakgrunden, och bara när Steam har ändrat listan.
- **Förråd och statistik:** Priser efter avgifter räknas ut en gång per pris i stället för en gång per rad. Statistiken räknas vid sidan av fönstret.
- **Inget spel förlorat under en uppdatering:** Hade Windows eller ett städverktyg tömt den tillfälliga mappen kunde enskilda spel inte lämnas över till den nya versionen. Mappen skapas nu helt enkelt på nytt.
- **Loggen nämner den skyldige:** Svarar fönstret inte på mer än 1,5 sekunder antecknar loggen också vilken annan del av programmet som var upptagen.

## Kontroller före inlösning (0.6.2)

Programmet frågar Steam vad du redan äger och vad som står på din önskelista och ignoreringslista, och hoppar över paket som Steam ändå skulle neka (DLC utan grundspel, ingen butikssida). Det sparar tid och aktiveringar.

**DLC, soundtrack och moddar (0.9.2):** grundspelet hämtas från Steams butiksdata eller, för moddar från communityn, från butikssidan. Steam nekar ett sådant paket utan grundspelet med ett tomt HTTP 500; programmet kontrollerar då butiken, hoppar över paketet för gott (*behöver grundspelet …*) och räknar det inte som ett tecken på väntetid.

**Från katalogen** (1.2.0): när *Cacha hela Steam-katalogen* är på kommer grundspelet och kontrollen av gratis eller betalt först från katalogen, och gratisappar från katalogen som du ännu inte äger (0 € med paket, free-to-play) läggs till i listan.

**Free Packages: gratis grundspel, betalspel, knapp för nytt försök (0.9.3):**

- **Gratis grundspel först:** när ett DLC behöver ett grundspel som självt är gratis (gratis att spela eller en utdelning med -100 %) lägger programmet till grundspelet först och sedan DLC:t, i stället för att hoppa över DLC:t för gott. Vissa gratisspel (t.ex. *Simutrans*) går bara att lägga till i Steam-klienten – då säger DLC:t det, och högerklick › *Lägg till grundspelet i Steam (klienten)* öppnar Steams installationsfönster (stäng det bara, spelet stannar i ditt bibliotek).
- **Överhoppade kommer tillbaka av sig själva:** DLC som väntar på ett grundspel går tillbaka till *Öppna* så snart du äger grundspelet.
- **Betalspel provas inte längre:** Steams ”gratis”-sökning listar också spel i en gratishelg eller provperiod (t.ex. *Battlefield 6* för 17,49 €). De hoppas nu över som *Kostar pengar* innan programmet ens letar efter en licens.
- **Försök igen-knappen rättad:** *Försök överhoppade igen ▾* öppnar en meny: alla överhoppade paket (utom redan ägda och för hand överhoppade) eller en sort av överhopp, var och en med sitt antal. Förut tog den bara tillbaka ”avvisade” paket, så den verkade inte göra något. Överhopp med ”Kostar pengar” kontrolleras igen efter en vecka.

**Försök igen med skyddade prestationer, läs in Free Packages på riktigt, markerad rad (0.9.4):**

- **🔄 Läs in igen börjar verkligen från noll:** en kort dialog frågar vad som ska tömmas: sökcachen (lista, summa, prestationsantal), cachen för appuppgifter (priser, grundspel), automatiska överhopp (kostar pengar, grundspelet saknas, inget gratispaket …) och, om du vill, dina egna överhopp för hand. Valet sparas. Titlar som redan lagts till stannar alltid. Räknarna börjar på 0 och växer igen medan hela butiken söks igenom. *⚡ Läs in ALLA* däremot behåller allt och fortsätter bara där den senaste sökningen slutade.
- **Radmarkeringen försvinner:** ett klick någonstans utanför en lista (ovanför den, på en knapp, i en annan lista) eller på en tom del av listan tar nu bort den markerade raden. Att välja något ur en högerklicksmeny behåller den.

**Räknare under sökningen, fönster på rätt bildskärm (0.9.7):**

- **Räknare medan sökningen pågår:** *Inlästa / Totalt* visar Steams summa med ett *~* tills varje sida är inläst (Steam uppskattar den bara), och *öppna* räknar bara titlar som redan är inlästa – samma tal som fliken *Öppna*, t.ex. *10 530 öppna · ~13 104 inte inlästa än*. Förut räknades titlar som inte var inlästa som öppna (23 634 i stället för 10 530). Förloppsraden lyder *Inlästa: 11 600 / ~24 704*.
- **Fönster öppnas på rätt skärm:** extra fönster (dialogen för ny inläsning, historik, licensstädning …) och meddelanderutor öppnas centrerade över programfönstret, på samma skärm. Förut lade Windows dem längst upp till vänster på huvudskärmen – med programmet i helskärm på en andra skärm såg det ut som en krasch.

**Ett tydligt skäl i stället för ”inget gratis SubID” (0.9.8):**

- **Tydliga skäl i stället för ”inget gratis SubID”:** när en butikssida inte har något att lägga till säger listan nu varför: *kostar pengar (17,49€, -75%)* för spel som bara är nedsatta eller har en gratishelg, *Early Access utan köpalternativ – säljs inte längre till nya spelare*, *borttaget från försäljning*, *inte släppt än (kommer snart)*, *gratis att spela bara via Steam-klienten* eller *inget köpalternativ på butikssidan – avlistat eller säljs inte i din region*. Betaltitlar hamnar i gruppen *kostar pengar* och kontrolleras igen efter en vecka.
- Poster som hoppades över tidigare behåller sin gamla text tills du använder *Försök med överhoppade igen*.

**Early Access, stängda speltester, Steam avgör gränsen (1.0.0):**

- **Early Access känns igen nu:** 0.9.8 skrev fortfarande ”inget gratis SubID” för Idle Medieval Tavern. Orsaken: varje Steam-butikssida bär en stilregel som nämner köprutan, även när sidan inte har någon köpruta alls, och kontrollen tog den för en. Bara en verklig köpruta räknas nu, så listan säger *Early Access utan köpalternativ – säljs inte längre till nya spelare*. När `/api/appdetails` inte vet något om en app (borttagna spel) läses också själva butikssidan i stället för ”ingen butikssida för ditt konto”.
- **Stängda speltester:** Gridiron, NightSpawn och liknande sidor erbjuder bara *Begär åtkomst* – listan säger nu *stängt speltest – bara via ”Begär åtkomst” på butikssidan*.
- **Steam bestämmer om gränsen, inte vår räknare:** den egna räknaren (omkring 30 per 90 minuter) gissar bara Steams gräns; tillägg för hand och den andra appen kan få den att springa före (den visade 32/30 medan det ännu gick att lägga till för hand). När den säger ”full” provas nästa paket ändå: godtar Steam det bestämmer Steam därefter tills Steam självt rapporterar gränsen; först då börjar väntetiden.

**Inlösningsordning = listans ordning (1.0.3):**

- **Det synliga överst tas först:** med *Butikssökning: nyaste* och listan sorterad efter prestationer tog inlösaren de nyaste titlarna (ofta utan känt prestationsantal, alltså långt ned i listan) medan toppen av listan aldrig rörde sig. Den tar nu paketen exakt i den ordning listan visar: titeln överst kontrolleras, läggs till och lämnar listan *Öppna*, sedan flyttar nästa upp.

**Inloggningssida trots inloggning = aktiveringsgräns (1.0.5):**

- **Inget falskt ”sessionen har gått ut” längre:** efter omkring 30 inlösningar på några minuter svarade Steam på de följande genom att skicka dem till sin inloggningssida – medan själva inloggningen var bra (kontrollen sade *inloggad* varje gång). Appen tog det för en utgången session, förnyade den om och om igen och bad till slut om nya kakor. Nu kontrollerar den inloggningen: inloggad men ändå skickad till inloggningssidan = Steams aktiveringsgräns, så den normala väntetiden börjar och sessionen lämnas i fred.

## Steams gräns

Steam tillåter omkring **30 aktiveringar per 90 minuter** (glidande fönster). Programmet räknar dem själv (`free_window_limit` / `free_window_minutes`, går att ställa in) och väntar under väntetiden (91 minuter som standard) i stället för att hamra på Steam.

## Felen förklarade

Varje svar från Steam (alla 84 resultatkoder för köp) visas i klarspråk och i grupper (gräns, ägs redan, regionlås …). **HTTP 403 med giltig inloggning** = det här paketet är spärrat, det hoppas över. Nekas ett paket avgör slumpvisa andra (`free_random_checks`, 2 som standard): går ett igenom hoppas det nekade paketet över, annars pausar programmet. För hand: högerklicka › *Hoppa över* / *Försök igen*.

**Inget internet (0.8.9):** går det inte att nå Steam alls räknas det inte som ett nekande. Programmet visar *inget internet*, väntar tills anslutningen är tillbaka och försöker sedan med samma paket igen. Avbrott utlöser därför aldrig en väntetid eller en automatisk överhoppning.

## Bara inlösning (sedan 1.0.5)

*Starta* löser bara in paket. Är den ändlösa slingan (`pipeline_loop`) på hämtas nästa paket automatiskt efter väntetiden. Prestationer och Speltid startas för sig på sina egna flikar; den tidigare automatiska kedjan (läs in biblioteket igen → prestationer → speltid) togs bort i 1.0.5.

## Väktare (0.6.9)

Letar var N:e timme efter nya utdelningar (`free_watch_hours`, 0 = av) och löser in dem (eller bara meddelar dem).

## Städa gratislicenser (0.7.0)

Listar gratislicenserna på ditt konto med typ (spel, demo, DLC, program) och prestationer. Ta bort dem du inte vill ha (till exempel alla demon). **Spel med prestationer är skyddade** som standard.

**Varför visade Free Packages plötsligt ~29 000 poster i stället för ~24 700?** Till och med 1.4.4 lade katalogen över hela Steam till omkring 4 600 aviserade men ännu inte släppta spel (*Kommer snart*) som Steam kallar gratis. Inga demon lades till. Sedan 1.4.5 stannar de i cachen och visas först när de är släppta.

## Gratisspel i andra butiker (2.6.4)

Tittar på vad Epic, GOG och Prime Gaming delar ut och säger till. Ingen inloggning i de butikerna behövs, och inget löses in åt dig: knappen öppnar butikssidan, resten är ditt. Prime kräver ett betalt Amazon Prime-medlemskap, och Amazon anger inget slutdatum.

- **En lista för tre butiker:** *Free Packages → Epic, GOG, Prime* visar vad Epic, GOG och Prime Gaming delar ut just nu, till när, och vad som har aviserats. Ett klick öppnar butikssidan.
- **Säger till i tid:** Nya gratisspel meddelas på datorn, i telefonen och, om du vill, på Discord och liknande. Under ”Avancerat” kan du lägga till en påminnelse före slutet och aviserade spel. Det du bockar av nämns aldrig igen.
- **Ingen inloggning, ingen inlösning:** Appen läser bara butikernas offentliga sidor. Att hämta spelet är fortfarande ditt jobb; se den som vännen som ropar ”gratis pizza” men inte bär hem den åt dig.
- **Ärlig om Prime:** Amazon nämner bara dagen då ett spel börjar, aldrig slutet, därför står det ”slutet anges inte” i listan. Prime-spel kräver ett betalt Amazon Prime-medlemskap.
