# Extra verktyg

Utöver idlandet har programmet en liten verktygslåda. Det mesta finns i **⚙ Inställningar** eller på fliken **🎁 Free Packages**.

## 🃏 Samlarkort (0.7.1)
Idlar spel som ännu har kort kvar och kontrollerar din märkessida var 20:e minut (`cards_check_minutes`). 4 spel samtidigt som standard (`cards_parallel`). Kräver Free Packages-inloggningen.

1.6.1: **Samla kort i din ordning:** sju ordningar (minst kort kvar, minst spelat, slumpvis …) och en valfri uppvärmning som först kör många spel sida vid sida tills deras kort kan falla.

### Alla öppna samlarkort i en runda, med ett meddelande när ett kort har kommit (3.0.4)

- **Ett efter ett:** knappen ”Samlarkort” bredvid speltidslistan går igenom alla spel som fortfarande har kort. Spel under 3 timmar värms först upp tillsammans, sedan körs vart och ett ensamt till sitt sista kort, stängs, och nästa startar. Med flera spel samtidigt ger Steam knappt några kort.
- **Du ser när ett kort är framme:** varje spel visar hur många kort som är kvar och ungefär när nästa kommer. En lista sparar det som har kommit, med namn och tid, och telefonen får ett meddelande: för varje kort, för varje färdigt spel, bara på slutet, eller aldrig. Telefonappen har en sida för det som också startar och stoppar rundan.
- **Speltid och prestationer väntar under tiden** och fortsätter sedan av sig själva, så de samlar inga timmar då. Vill du inte det stänger du av ”Pausa Speltid och Prestationer under tiden”; korten kommer då långsammare.
- **Dina egna siffror stannar:** hade du tidigare ändrat antalet spel eller uppvärmningen är ”Mina egna siffror” valt. Alla andra får ”I en enda runda (rekommenderas)” i stället för fyra spel samtidigt.

### Kortvakt (3.3.1)

- Ett nytt spel har ofta samlarkort med sig, och ingen samlar in dem förrän någon trycker på start. Kortvakten läser din märkessida med några timmars mellanrum och startar insamlingen själv. Den behöver webbinloggningen (sessionid och steamLoginSecure). Stoppar du den för hand får de spelen vara i fred tills det kommer fler kort.
- **Avstängd tills du vill ha den:** välj hur ofta den tittar, om den samlar in eller bara säger till, om alla öppna kort räknas eller bara nya, hur många som måste vänta och om pågående speltid går före.
- Kort kräver mer än två timmars speltid, och då upphör rätten till återbetalning. Med återbetalningsskyddet på väntar vakten; att starta för hand tar alltid med alla spel.
- **Även i Android och iPhone:** sidan för samlarkort säger när datorn senast tittade, när den tittar igen och varför den väntar. Alla inställningar finns där också.

## 🛒 Förråd och marknad (1.6.1)
- **Förråd och marknad** (bredvid samlarkorten): alla dina Steam-föremål med det billigaste erbjudandet, vad du får efter Steams avgifter, deras värde i ädelstenar och om försäljning eller ädelstenar ger mer. Märkena visar vilka kort som saknas och vad de kostar. Dina egna annonser jämförs med det billigaste erbjudandet.
- **Saknade kort hos bytesboten:** märkeslistan visar vilka saknade kort som SteamCardExchanges bot har i lager. Öppna ett set, så visar varje saknat kort lager och pris i krediter. Det visas och länkas bara, appen skickar aldrig något byteserbjudande. en förfrågan täcker alla spel och sparas i 6 timmar. Den körs bara när du ber om det, utan inloggning eller kontouppgifter. Filter, gränser och automatisk kontroll går att ställa in (`market_trade_*`). (1.9.1)
- **Försäljning bara efter ditt ja:** den är avstängd tills du tillåter den. Då ser du den exakta listan med priser och bekräftar den, och Steam frågar en gång till i sin egen telefonapp. Ett exemplar av varje föremål och alla foliekort stannar, dyra föremål bjuds bara ut ett i taget, det finns en dagsgräns, och en försäljning vars svar gick förlorat upprepas aldrig.
- **Går att ställa in:** prisregel, lägsta pris, pauser, gränser och mer (`market_*`, `cards_order`, `cards_warmup_*` i `config.json`). Testat med exempeldata, inte än med en riktig försäljning på Steam.

### Mer för kort och marknad (1.8.9)
- **Högsta köporder:** förrådet visar vad någon skulle betala för ett föremål just nu. *Sälj till köporder* säljer direkt till det priset, men bara från en andel av det billigaste erbjudandet som du anger (standard 70 %).
- **Nya priser för dina egna annonser:** programmet räknar ut nya priser enligt din prisregel och visar gammalt och nytt sida vid sida. Bara det du bekräftar ändras. Du ställer in hur långt ett pris får falla, från vilken ålder och från vilken skillnad det rörs.
- **Boosterpaket:** en ny flik visar för vilka spel du kan göra paket, hur många ädelstenar de kostar och om det lönar sig. Gör och öppna paket direkt där, efter en förhandsvisning och ditt ja. Eftersom inget av det går att ångra är båda av tills du tillåter dem.
- **Bara testat med exempeldata:** inget av det här har provats på ett riktigt Steam-konto än. Börja med ett billigt föremål.
- **”Inte inloggad” fast du är det:** Steam utfärdar en egen inloggning för sina community-sidor. Programmet hämtar den nu av sig självt genom sitt inloggningsfönster; förut skickade det butikens inloggning, som Steam avvisar där. Kortinsamlingen och räkningen av gratisföremål i evenemangshjälpen hade samma orsak. Har programmet inget sparat inloggningsfönster än loggar du in en gång till.

### Förråd som en egen sida (1.9.3)
- **Allt i en lista:** den nya sidan *Förråd* i huvudfönstret visar alla dina Steam-förråd tillsammans: kort, bakgrunder, uttryckssymboler, boosterpaket och föremålen från dina spel. Vart och ett med sitt värde efter Steams avgifter, som lista eller summerat per spel, med filter för spel, sort, tillstånd och pris.
- **Rensa ut allt:** *Sälj allt som visas* bjuder ut det ditt filter lämnar kvar. Innan dess ser du varje föremål, antalet och vad du får efter avgifterna; utan ditt ja säljs inget. Beroende på kontot vill Steam sedan få varje annons bekräftad i sin telefonapp. Programmet säger det, men kan inte göra det åt dig.
- **Favoriter är säkra:** *Skydda / ta bort skyddet* hindrar att ett föremål säljs, görs om till ädelstenar eller öppnas. *Sälj aldrig föremål från det här spelet* utelämnar ett helt spel. Föremål över ett pris du anger (standard 2) bjuds bara ut ett i taget.
- **Egna regler:** lägsta pris, exemplar som stannar, sorter, dagsgränser, pauser, kolumner och dubbelklick ställs in direkt på sidan. Marknadsfönstret behåller sina egna, försiktigare regler. Listan går att spara som CSV-fil.
- **Bara testat med exempeldata:** inget av det här har provats på ett riktigt Steam-konto än. Börja med ett billigt föremål.

### Hela marknadens prishistorik (2.4.4)
- **”Hela marknadens prishistorik” (av som standard):** Hämtar vad vart och ett av omkring 460 000 föremål har kostat sedan det funnits: dina egna först, långsamt och utan din inloggning. Det tar ungefär sex till sju veckors körtid och omkring en halv gigabyte; programmet räknar ut båda innan det startar. Det fortsätter efter varje omstart, går att pausa och väntar medan ditt förråd eller marknadslistan läses in. Omfattning, ordning, tidsspann, takt och storlek är alternativ.
- **”Hur ofta det uppdateras”:** Dina egna föremål (dagligen) och hela marknaden (var 7:e dag, förut 30) har nu var sitt intervall, från dagligen till årligen eller bara för hand. Innan hela marknaden hämtas varje dag varnar programmet dig med tal: omkring 14 GB hämtning i månaden.
- **Hämtat en gång, fortsatt gratis:** Därefter lägger varje uppdatering av marknadslistan till det nya priset. Marknadsvyn har en kolumn för 30 dagar, och ett diagram öppnas utan att Steam tillfrågas igen.

### Byt extra samlarkort med vänner (2.6.5)
- **”Kortbyten” i förrådet:** Appen jämför dina överflödiga kort med dina vänners offentliga förråd och listar byten ett mot ett, alltid samma spel och samma sort. Du kan lägga till andra personer med deras byteslänk.
- **Den tittar bara:** Appen skickar, godtar eller bekräftar aldrig ett erbjudande. Den visar den exakta listan och öppnar Steams bytessida i din webbläsare; du sätter ihop erbjudandet, skickar och bekräftar det själv. Ett meddelande till chatten finns redo att kopiera.
- **”Byt kort” i inställningarna:** Vad var och en av er får, hur många exemplar som stannar, foliekort, färdiga märken, prisgräns, överhoppade spel och pausen mellan två förråd. I ett smalt fönster visar förrådet nu en lista i stället för avklippta flikar.

### En bevakningslista med prisalarm för Steam-marknaden (2.6.1)
- **”Bevakningslista” i förrådet:** Lägg föremål på den med ett högerklick, från ditt förråd eller hela marknaden, eller med länken till en marknadssida. För vart och ett väljer du ett lägsta och ett högsta önskepris, en uppgång eller nedgång i procent, tidsspannet och ett eget intervall.
- **Det säger bara till:** Alarmet köper eller säljer aldrig något och frågar Steam utan din inloggning. Det ringer en gång, är redo igen när priset har gått tillbaka, och kommer till datorn och telefonen. Under de tysta timmarna väntar det tills de är över.
- **”Prisalarm” i inställningarna:** Hur ofta det kontrollerar, vilket pris som räknas, hur många kontroller i rad som krävs, påminnelser, tysta timmar och pausen mellan två frågor. Vid hög belastning saktar det ner av sig självt.

### Förrådet minns allt (2.3.8)
- **Innehåll och priser stannar:** Förrådssidan öppnas direkt med det den senast visste, även offline eller utan inloggning. Gamla priser blir grå i stället för att försvinna. Inget säljs någonsin till ett gammalt pris; Steam tillfrågas igen först.
- **”Prishistorik”:** Högerklicka på ett föremål för dess diagram med sålda exemplar, en trendkolumn för 30 dagar och export som CSV. ”Värde över tid” visar vad ditt förråd var värt dag för dag.
- **”Hela marknaden” (av som standard):** Lägger omkring 460 000 föremål med pris och erbjudanden i cachen och gör dem sökbara. Den frågar långsamt och utan din inloggning, minns sitt ställe och går att pausa. Alla gränser är alternativ.

### En loggbok för förrådet (2.4.0)
- **Varje föremål har en historik (av som standard):** När den är påslagen antecknar varje läsning av förrådet med datum och tid vad som är nytt, borta, fler, färre, dyrare eller billigare. Ett spel vars förråd Steam inte lämnar ut räknas inte som borta. Tiden innan den slås på går inte att ta igen.
- **”Historik”:** En ny vy listar alla ändringar; ”Vad som fanns en viss dag” visar vad du ägde en viss dag och vad det då var värt. Högerklicka på ett föremål och välj ”Antal och pris över tid” för dess diagram, lista och CSV-export.
- **Du väljer hur länge:** 3, 7, 14 eller 30 dagar, 3 eller 6 månader, 1 år, allt, eller ett eget antal dagar; för alla föremål eller för ett enda. En kortare tid frågar innan äldre poster raderas. Förrådet kan läsas av sig självt var 24:e timme, så ingen dag missas.
- **Diagram** över priser och värde erbjuder nu också 3, 7 och 14 dagar och 6 månader.

### Sälj hela förrådet i din egen takt (3.2.5)

- **Du bestämmer takten:** innan en försäljning startar frågar förhandsvisningen hur ofta ett föremål läggs ut: var 5:e, 10:e, 15:e, 30:e eller 60:e sekund, eller valfritt tal från 2 sekunder till 1 timme (10 som standard). Den visar direkt hur lång tid allt tar och när det är klart.
- **Så att Steam Guard hinner med:** om du vill, ta en längre paus efter ett antal föremål, vänta medan för många annonser ännu är obekräftade, och välj ordningen (som i listan, dyrast eller billigast först, spel för spel). Bekräftandet sköter du själv, i Steam-appen.
- **Pausa när som helst:** en indikator visar vad som är utlagt, när nästa föremål följer och hur lång tid det fortfarande tar. Du kan pausa, fortsätta, stoppa eller ändra takten mitt i. Det som redan är utlagt förblir utlagt.
- **Android och iPhone:** medan datorn säljer visar startsidan samma sak med paus, stopp och takt. Telefonen startar aldrig en försäljning och bekräftar aldrig en.

## 🧩 Köp saknade kort (3.2.7)
Räknar ut hur många av varje kort du fortfarande behöver upp till den märkesnivå du valt och öppnar Steams sida med rätt antal ifyllt. Du trycker på knappen där själv; programmet köper aldrig något.

- **Rätt antal av varje kort:** för ett märke på nivå 5 behöver du fem av varje. Med 5 av 10 kort får du fem av varje som saknas och fyra av varje du redan har. Extra exemplar och nivåerna som ditt märke redan har dras av.
- **Ett set eller många på en gång:** välj set för hand eller ta förslaget, till exempel bara set du har påbörjat, bara spel med ett visst antal timmar, bara så många set, eller bara upp till en budget. Set med ett mycket dyrt kort går att utelämna.
- Kontrollera priserna hos Steam och tryck på knappen där. Steam lägger köporder och behöver tillräckligt med pengar i din Steam-plånbok. Kort du köper kan inte säljas eller bytas på en vecka. Köporder som fortfarande är öppna räknas inte med här.
- **Var det finns:** knappen ”Köp kort som saknas” i förrådet, bland de fria verktygen och i fönstret *Förråd, märken och marknad*. ”I korgen hos Steam” öppnar Steams sida med allt ifyllt; får det inte plats på en sida följer sidorna efter varandra.
- **Även i Android och iPhone:** ”Köp kort som saknas” i statistiken och på sidan för samlarkorten. Datorn räknar, telefonen öppnar Steams sida i sin webbläsare, där du måste vara inloggad.
- **Alla, inte bara de tio första:** datorn läser nu steg för steg priserna för alla set som passar, oavsett om telefonen är öppen. Den frågar tillräckligt långsamt för Steam, så en lång lista tar några timmar. Efter en omstart fortsätter den där den slutade. (3.9.8)
- **Ett gammalt pris syns kvar, med datum:** tidigare försvann det efter sex timmar och blev ”priset okänt” igen. Korgen fylls fortfarande aldrig efter gamla priser; datorn frågar Steam igen först. (3.9.8)
- **Du ser hur långt den har kommit:** dator och telefon visar till exempel ”120 av 507” och säger varför ett pris fortfarande saknas. (3.9.8)
- **Först det som är påbörjat:** listan visar nu bara vad nästa märke i varje set saknar, så 22 kort per set blir en handfull. Uträkningen upp till vald märkesnivå är ett tryck bort. (4.0.1)
- **Sortera som du vill:** minst antal saknade kort, billigast, mest spelat eller efter namn, nu även i telefonen. (4.0.1)
- **Vad det ger:** sidan säger hur många märken, och ungefär hur mycket pengar, nästa Steam-nivå kräver och hur många XP alla öppna set ger tillsammans. Kompletta set och kort som fortfarande kan falla gratis räknas för sig. (4.0.1)

## 🏅 Din Steam-nivå och den billigaste vägen uppåt (3.3.5)

- **Var du står:** fönstret ”Steam-nivå” på fliken Free Packages visar din nivå, dina XP och hur många som saknas. Det säger också varifrån dina XP kommer och vad en högre nivå ger dig: mer plats i vänlistan, en ny monter var tionde nivå och boosterpaket oftare.
- **Den billigaste vägen uppåt:** välj nästa nivå, nästa hela tiotal eller en egen nivå. Programmet väljer märkena vars saknade kort kostar minst, sätter dem först som du kan göra gratis med kort du redan har, och räknar ihop priset.
- **Dina regler:** en prisgräns för en märkesnivå och en för allt tillsammans, hur högt ett märke får gå, med eller utan foliekort. Spel som fortfarande ger dig kort utelämnas om du inte vill ha med dem.
- **Inget köps av sig självt:** Steams egen sida öppnas med de saknade korten, och du trycker på knappen där. Före nästa köp läses setet igen, så inget köps dubbelt.
- **Även i Android och iPhone:** sidan ”Steam-nivå” i biblioteket visar nivå, mål och lista. Telefoner som får styra datorn kan låta den fråga Steam igen och leta efter billigare set. På datorn väljer du vilka telefoner som ser den.
- Det behöver din Steam Web API-nyckel och en offentlig profil, och för vägen med kort din inloggning på Steams webbplats. Om du vill tittar programmet regelbundet och berättar om varje ny nivå; det är avstängt tills du slår på det.
- **Ingen tom lista utan ett ord längre (3.7.5):** om vägen till nästa nivå inte erbjuder något säger datorappen och telefonappen nu varför och vad som hjälper, till exempel för att dina märken är färdiga eller för att spel ännu ger gratis kort. Om Steam bygger om sidan igen säger de det också.

## 🩺 Steam-kontrollen märker när Steam ändrar något (3.3.7)

- **Vad den gör:** Steam bygger ibland om sina sidor utan att säga ett ord, och då förblir en lista i det här programmet tom. Fönstret ”Steam-kontroll” på fliken Free Packages ställer de 26 frågor till Steam som programmet annars också ställer, och visar för var och en om svaret är som väntat och vad som behöver det.
- **Den säger vad som verkligen är fel:** Har Steam ändrat något, har din inloggning gått ut, godtas inte din Web API-nyckel, är din profil privat, eller ligger Steam nere en stund? Varje rad har en förklaring med enkla ord, och vad du kan göra.
- **En rapport att kopiera:** en knapp kopierar resultatet som text, så att en reparation kan börja på rätt ställe. Den innehåller ingen nyckel, inget kontonamn och inget ur dina svar.
- **Av sig själv om du vill:** programmet tittar regelbundet och säger till när Steam svarar annorlunda, och igen när det fungerar. Det hör bara av sig när en andra titt visar samma sak, så en kort hicka passerar tyst. Det är avstängt tills du slår på det.
- **Även i Android och iPhone:** sidan ”Steam-kontroll” i biblioteket visar varje rad, med det som behöver en titt först. Telefoner som får styra datorn kan starta en kontroll. På datorn väljer du vilka telefoner som ser den.
- Den läser bara: inget köps, säljs eller ändras. Frågor som behöver din nyckel eller din inloggning utelämnas när det inte finns någon, och du kan välja bort var och en.

## 💖 Önskelista och rea-alarm (0.7.5)
*Önskelista …* på fliken Free Packages: din önskelista med dagens priser, rabatter och när rean slutar. **Rea-alarmet** kontrollerar var N:e timme (`wishlist_check_hours`) och skriver en loggrad när ett spel når din lägsta rabatt (`wishlist_min_discount`, standard 50 %) eller prisgräns (`wishlist_max_price`). Varje pris rapporteras en gång.

### Önskepriser för din önskelista (3.3.3)

- **Säg ditt pris:** varje spel på din önskelista kan få ett eget pris, en minsta rabatt eller ”bara till sitt lägsta pris”. När det uppfylls får du veta det. Alla andra spel följer dina allmänna regler, och enskilda spel går att tysta.
- **Är det verkligen billigt?** Listan visar det lägsta priset bredvid dagens pris. Med din egen kostnadsfria IsThereAnyDeal-nyckel är det det lägsta pris Steam någonsin begärt; utan en använder programmet priserna det själv har sett.
- **Sagt en gång, och i tid:** ett meddelande på datorn, i telefonen och, om du vill, på Discord och liknande, varje erbjudande en gång. Om du vill får du också en påminnelse några timmar innan ett erbjudande slutar. Hittills fanns bara en rad i loggen. Programmet köper aldrig något.
- **Även i Android och iPhone:** sidan ”Önskelista och realarm” i biblioteket visar priser, lägsta priser och när ett erbjudande slutar, med sökning och filter. Telefoner som får styra datorn kan ange önskepriser där. På datorn väljer du vilka telefoner som ser listan, och telefonen behåller inget.

## 📅 Släppkalender (2.8.1)
Visar när spelen på din Steam-önskelista släpps och säger till innan det händer. För vissa spel anger Steam en exakt dag, för andra bara en månad, ett kvartal eller ett år; de står under månaden, eftersom kalendern aldrig hittar på en dag. Ingen inloggning behövs, men önskelistan måste vara offentlig eller en Web API-nyckel angiven.

- **Din önskelista som kalender:** *Free Packages → Släppkalender* visar varje spel på dagen det kommer ut, med bild, månad för månad eller som lista med nedräkning. Ett klick öppnar butikssidan.
- **Säger till i tid:** du får ett meddelande dagen innan, när ett spel är ute, när ett datum tillkännages och när det flyttas. På datorn, i telefonen och, om du vill, på Discord och liknande. Enskilda spel går att tysta.
- **Hittar aldrig på en dag:** nämner Steam bara en månad, ett kvartal eller ett år står spelet under månaden i stället för på en påhittad dag.
- **Ta den med dig:** alla exakta dagar går att spara som kalenderfil för Google Kalender, Outlook eller telefonen. Ingen inloggning behövs, men önskelistan måste vara offentlig eller en Web API-nyckel angiven.

## 📰 Nyheter om dina spel (3.2.4)
Uppdateringsinformation och nyheter från dem som gör dina spel, så som Steam publicerar dem. Ingen inloggning och ingen nyckel behövs. Steam tillfrågas spel för spel: ofta för det du spelar, sällan för resten.

- **En lista för alla dina spel:** knappen ”Nyheter om dina spel” på sidan *Statistik* visar uppdateringsinformation och tillkännagivanden för spelen du äger, nyast först. Bara uppdateringsinformation, bara olästa, bara spel med stjärna, eller en sökning. Du läser texten direkt i appen, på ditt språk där tillverkarna har översatt den. Ett högerklick på ett spel som körs öppnar dess egna nyheter.
- **Säger till när du vill det:** ge dina favoritspel en stjärna, så får du ett meddelande när något nytt dyker upp, på datorn, i telefonen och, om du vill, på Discord och liknande. Flera inlägg samlas i ett meddelande.
- **Skonsamt mot Steam:** ingen inloggning och ingen nyckel. Appen frågar spel för spel, högst 240 gånger i timmen: ofta för det du spelar, sällan för resten. Med ett stort bibliotek tar det en dag eller två tills varje spel har tillfrågats en gång. Hur ofta och för vilka spel går att ställa in.
- **Android och iPhone:** samma lista öppnas från appens sida *Bibliotek*, och varje spelsida leder till sina egna nyheter. Det du läser på en enhet är läst på alla.

## 🔑 Lös in nycklar (0.7.4)
Klistra in många Steam-nycklar på en gång; programmet löser in dem en efter en och respekterar Steams gräns. Resultatlistan (`keys_redeemed.json`) sparar nycklar bara **maskerade**.

## 💾 Sparfiler (0.7.8)
Listar varje spel med sparfiler i Steam Cloud på den här datorn. Säkerhetskopiera valda eller alla spel som ZIP, behåll de N nyaste per spel (`savegame_keep`), återställ valfri säkerhetskopia. Före varje återställning säkerhetskopieras de aktuella filerna först. För att flytta sparfiler till en annan dator: kopiera mappen med säkerhetskopior, välj den där, återställ.

**Sparplatser utanför Steam Cloud (1.3.9):** med Ludusavi-databasen (öppet manifest, hämtas vid behov, cachas, uppdateras varje vecka via ETag) hittar fönstret också sparfiler i AppData, Dokument, spelmappen och registret. Varje plats sparas portabelt (`<winAppData>/…`), så en återställning fungerar på en annan dator. Val: vilka spel, spar-/konfigurationsplatser, andra system, Proton, registret, säkerhetsspärrar, fler spelmappar – enkel vy plus ”Avancerat”. Licens: Ludusavi Manifest MIT, data PCGamingWiki CC BY-NC-SA 3.0.

**Sparfilsredigerare (1.4.1):** *✏ Redigera sparfil…* öppnar det valda spelets sparfiler och ändrar enskilda värden: JSON, INI/CFG, XML, plist, SQLite, Unity PlayerPrefs i registret och sparfiler packade med gzip/zlib i sitt eget format, allt annat som hex (sök efter tal och text, ändra byte). Bara ändrade värden skrivs, resten stannar byte för byte. Före varje sparning kopieras filen till `savegames/editor/<AppID>/` (*Ångra* tar tillbaka den); om spelet har ändrat filen under tiden skrivs inget. Stäng spelet först. 22 val (`save_editor_*`).

**Ny huvudflik *💾 Sparfiler* (1.4.7):** varje spel i ditt bibliotek i en lista, med de sparfiler som hittats på den här datorn bredvid (Steam Cloud-mappar och Ludusavi-platserna): källa, filer, storlek, senaste ändring och säkerhetskopiorna hittills. Sök på namn eller AppID, visa alla spel, bara de med sparfiler eller bara de utan, och sortera efter namn, senaste ändring, storlek eller AppID – oavsett vad som idlas. *✏ Redigera sparfil…*, *💾 Säkerhetskopiera nu*, *📂 Öppna mappen* och *Visa platser* gäller det valda spelet; *📄 Öppna valfri fil…* öppnar en sparfil som sökningen inte hittade. Förut låg sparfilsredigeraren fyra klick djupt under *Inställningar → Extramaterial → Sparfiler*. *✏ Redigera sparfil…* öppnar redigeraren för det spelet direkt, *🗂 Sparfiler …* öppnar fönstret för säkerhetskopior med spelet redan valt. sök automatiskt när fliken öppnas, lista också sparfiler för spel som inte finns i biblioteket, visa säkerhetskopior, och vad ett dubbelklick gör (redigera, visa platser, öppna mappen, säkerhetskopiera). Sparas i `config.json` (`savetab_*`).

**Sparfiler i klartext, fuskmeny och moddar (1.5.7):**
- **Pengar i stället för rappakalja:** pengar, erfarenhet, kakor eller klot visas som vanliga värden med snabbknappar (+1 000 000, ×10, Max) och färdiga fusk som ”reparera allt” eller ”alla färdigheter”. Första spelen: Euro Truck Simulator 2, American Truck Simulator, Cookie Clicker, Geometry Dash, Buckshot Roulette, Farming Simulator 17.
- **🎮 Fusk och klartext:** den här nya knappen i fliken Sparfiler listar också koderna, konsolkommandona och startalternativen som spelen själva har (GTA IV, Skyrim, Fallout 4, Half-Life 2 …, totalt 20 spel) och lägger en färdig sparfil på plats (Tomb Raider 2013, Just Cause 2).
- **Moddar från deras eget GitHub-arkiv:** installeras, uppdateras och tas bort med ett klick, först Buckshot Mod Menu. Ett installationsprogram startas bara när dess kontrollsumma stämmer med den som GitHub uppger.
- **Bara offline:** onlinespel och spel med fuskskydd förblir låsta. Varje sparfil säkerhetskopieras före en ändring och läses igen efteråt. Lastbilsvärdena kontrollerades med riktiga sparfiler, men inte än i det pågående spelet. Alternativ: `cheats_*` i `config.json`, egna spelbeskrivningar inräknade.

**Sparfiler för spel som inte kommer från Steam, säkrare sparfiler i registret (2.5.5):**
- **Spel utanför Steam:** Fliken *Sparfiler* hittar nu också sparfiler för spel som du själv lagt till i Steam och för spel i mappar du anger. Den slår upp dem i Ludusavi-databasen (omkring 2 700 spel som inte finns på Steam, plus de som även finns på andra ställen).
- **Egna spel:** För allt som ingen lista känner till anger du ett namn och väljer mapparna eller filerna. Säkerhetskopiering och återställning fungerar som för varje annat spel. Hela enheter och mappar som Dokument avvisas.
- **Registersparningar återställs säkert:** Före en återställning säkerhetskopieras nu också de aktuella registernycklarna, och frågan listar nycklarna. Bara nycklar som databasen tilldelar det här spelet skrivs; allt annat i en säkerhetskopia hålls utanför. Är en del av en säkerhetskopia trasig ändras inget alls.
- **Inga halva värden längre:** Unity-spel lagrar vissa tal i en ovanlig form som säkerhetskopior förut klippte mitt itu. De sparas nu byte för byte. Nya alternativ: även nycklar för alla användare, behåll nyare värden eller återställ exakt, storleksgräns. Registersparningar för spel som körs genom Proton på Linux omfattas inte än.

### Sparfiler säkerhetskopieras av sig själva (3.3.4)

- **Spela, sluta, säkrat:** när du slutar spela ett spel kopierar programmet dess sparfiler. Det jämför dem först med den senaste säkerhetskopian, så inget kopieras dubbelt när inget har ändrats.
- **Det städar efter sig:** fem automatiska säkerhetskopior per spel stannar, eller så många du vill. Du kan också sätta en ålder och en gräns för utrymmet de tar. Den nyaste stannar alltid, och säkerhetskopior du gjort för hand raderas aldrig av det här.
- **Dina regler:** alla spel, bara några, eller alla utom några. Om du vill säkerhetskopierar det också när ett spel startar eller med några minuters mellanrum medan du spelar. Knappen ”Säkerhetskopiera det som har ändrats” gör det direkt för alla spel. Du hör bara av det när något går fel, efter varje säkerhetskopia, eller aldrig.
- **Även i Android och iPhone:** sidan ”Sparfiler” i biblioteket visar vilka spel som har säkerhetskopior, från när och hur stora. Telefoner som får styra datorn kan starta en säkerhetskopia där. Ingen fil hamnar någonsin i telefonen, och säkerhetskopior läggs tillbaka bara på datorn.
- Det fungerar medan programmet körs, för spel du startar via Steam. På en Mac säger Steam inte vilket spel som körs, så där fungerar bara knappen. Det är avstängt tills du slår på det i inställningarna.

## 💽 Diskutrymme och installationer (0.7.6)
Varje Steam-biblioteksmapp med ledigt utrymme, varje installerat spel efter storlek och datum för senaste spel, *Öppna mappen*, *Avinstallera i Steam*. **Rester** (shadercache, Workshop-filer, övergivna hämtningar för spel som är borta) hamnar bara i **papperskorgen** – raderas aldrig för gott, och aldrig en spelmapp.

### Vilka spel som kan tas bort när en enhet är full (3.4.0)

- **Att idla är inte att spela:** Steam skriver ”senast spelat: i dag” på varje spel som idlats. Programmet drar först av sitt eget idlande, så att du ser vad du verkligen inte har rört på flera år.
- **Bara så många som behövs:** du säger hur många GB som ska vara lediga. Programmet markerar precis så många spel att det räcker, först stora som du inte har spelat på länge, och räknar före det med sådant som Steam glömt att radera.
- **Steam sköter avinstallationen:** du väljer, Steam frågar en gång till för varje spel. Listan visar vilka spel som har en säkerhetskopia av sparfilerna, och en knapp gör först de som saknas. Du kan idla ett spel utan att installera det.
- **Dina regler:** varna under ett antal GB eller en andel av enheten; föreslå de största, de längst ospelade eller de minst spelade först; nyligen spelade, nya och ofta spelade spel stannar; enskilda spel och enheter går att utelämna för gott.
- **Även i Android och iPhone:** sidan ”Frigör utrymme” i biblioteket visar varje enhet och samma lista. Telefoner som får styra datorn kan skydda ett spel. Inget går att avinstallera från telefonen.
- Listan finns i fönstret ”Installation och diskutrymme” på fliken ”Frigör utrymme”. Meddelandet om en nästan full enhet är avstängt tills du slår på det, under ”Frigör utrymme på fulla enheter” i inställningarna. Bara idlande som programmet har skrivit upp kan dras av.

## 🗂 Ordna samlingar (0.8.0, valfritt)
Bygger extra Steam-samlingar efter regler som du kryssar i: genre, speltidsgrupper, installerade, gratislicenser, 100 % prestationer. **Inget händer som standard.** Dina egna samlingar rörs aldrig – programmet skriver bara samlingar med sitt eget namnprefix (`SIA · `). Steam måste vara stängt; en säkerhetskopia görs först, *Återställ säkerhetskopia* ångrar det.

### Samlingar som fyller sig själva efter regler (1.5.3)
- **”Alla demon”, ”alla med 100 % prestationer”, ”allt med betyget 90 % eller bättre”:** i *🏷 Ordna samlingar* håller varje regel en Steam-samling fylld – eller en per genre, huvudtagg, betyg, typ, släppår eller utvecklare.
- **Mallar och regelredigerare:** 16 färdiga regler under *Från mall*, eller dina egna av 28 villkor (typ, genre, taggar, betyg, prestationer, speltid, pris, Steam Deck, egna samlingar …), kombinerade med ”alla” eller ”minst ett”. Minsta storlek, ”bara de 20 bästa” och undantag finns under *Avancerat*; antalet matchande spel visas i realtid.
- **Inget utan förhandsvisning och säkerhetskopia:** förhandsvisningen nämner varje spel som kommer in (＋) eller går ut (−), bara ändrade samlingar skrivs, och säkerhetskopian jämförs först med originalet. Medan butiksdata saknas är skrivningen låst. Dina egna samlingar rörs aldrig.
- **I samlingsreglerna (1.9.0):** genomspelningstid, hur stor del av den du har spelat, dagar sedan du senast spelade och ProtonDB är nya villkor, så ”verifierat för Steam Deck och under 10 timmar” är en enda regel. Nya mallar är bland andra *Bemästrat* (100 % prestationer och spelat längre än en genomspelning tar) och *Övergivna* (påbörjade, inte färdiga och orörda i månader). ProtonDB tillfrågas om ett spel i taget och bara för spel som klarar alla andra villkor. Svaren sparas. Så länge ett betyg saknas är skrivningen av samlingar låst, så att inget spel faller bort av misstag. Genomspelningstider kommer från IGDB med din egen kostnadsfria nyckel eller från tider du skrivit in.

## 🧹 Steam-rester
Tar bort tomma `shadercache`-mappar och övergivna registernycklar för avinstallerade spel (på som standard, `cleanup_steam_leftovers`). Knapparna *Städa Steam-rester nu* och *Starta om Steam*.

## 👥 Steam-konton (1.5.9)
- **Ett klick i stället för inloggning:** *Inställningar → Steam-konton* listar kontona som Steam på den här datorn redan minns. Programmet stoppar det som körs, stänger Steam, ställer in det andra kontot och startar Steam igen. Lösenord läses, begärs eller sparas aldrig.
- **Varje konto behåller sitt:** klara spel, Free Packages-historik, inställningar för speltid och prestationer, undantag, Web API-nyckel och butiksinloggning hör till ett konto och kommer tillbaka när du återvänder. Du väljer vad som hålls isär. Växlar det ena programmet följer det andra med.
- **Inget går förlorat:** de två Steam-inställningarna säkerhetskopieras före varje växling och återställs om något misslyckas, en växling som avbröts av en krasch slutförs vid nästa start, och efteråt kontrollerar programmet vem som verkligen loggade in.
- **Efter växlingen** startar inget som standard; om du vill det som kördes innan eller det som senast kördes på det kontot. Under *Avancerat*: väntetider, antal säkerhetskopior, offlineläge, starta Steam minimerat, visa inloggningsnamn (`account_*` i `config.json`).
- Lägg till ett konto: välj ”Byt konto” i Steam (inte ”Logga ut”), logga in en gång och bocka för ”Kom ihåg mig”.

## 🎪 Steam-evenemang (1.6.2)
- **Vad som pågår och vad som ännu är öppet:** *Inställningar → Steam-evenemang* visar den aktuella Steam-rean, hur många av dess gratisföremål du redan har, vad som gjorts i dag och datumen för kommande reor, festivaler och Next Fest.
- **Först en påminnelse:** som standard säger programmet bara till, på den här datorn och i telefonen, och varje meddelande kommer en gång. Tillåter du det går det igenom din Discovery-kö varje dag, men bara medan rean ger något för det och med en paus efter varje spel. Det tar också dagens gratisklistermärke om rean har ett.
- **Aldrig pengar, poäng eller röster:** inget köps, inga poäng spenderas, och rösten i Steam Awards förblir din. Spel från kön räknas sedan som visade. Ändrar Steam något säger programmet det och stannar i stället för att gissa.
- **Många alternativ** under *Avancerat*: vilken kö, hur många per dag, paus, tid på dygnet, vilka meddelanden, hur många dagar innan (`event_*` i `config.json`). Båda programmen delar framstegen, så inget görs två gånger. Kontrollerat med ett simulerat Steam; stegen som kräver en inloggning har inte körts på ett riktigt konto än.
- Telefonen behöver appversion 1.6.2 och visar meddelandet på datorprogrammets språk. Hjälpen körs i båda programmens fönster, inte i serverläge.

## 📸 Skärmbilder och Workshop-filer i ett fönster (1.6.3)
- **Varje skärmbild på den här datorn:** sorterad per spel, med förhandsvisning, sökning, filter och storlek. Spelnamnen kommer från din dator, så det här fungerar också offline.
- **Radering med skyddsnät:** Steam måste vara stängt, programmet frågar först, och varje bild läggs i en ZIP-säkerhetskopia. Ett klick tar tillbaka allt, även posten i Steams lista.
- **Exportera och lägg till:** spara bilder som ZIP eller mapp med läsbara namn, eller lägg dina egna PNG- och JPG-bilder i Steams skärmbildslista. Programmet laddar inte upp eller publicerar något, det gör du själv i Steam.
- **Workshop:** varje hämtat objekt med namn, storlek och läge: aktuellt, nyare version väntar, saknas, borttaget från Workshop. Rester av spel som inte längre är installerade hamnar i papperskorgen efter en fråga.
- **Alternativ:** `shots_*` och `workshop_*` i `config.json`. Hittills bara testat med påhittade Steam-mappar, inte med en riktig.

### Skärmbilder kopieras till din egen mapp av sig själva (3.3.8)

- **Tryck F12, spela vidare, hitta den igen:** Steam gömmer skärmbilder i mappar med siffror som namn. När du slutar spela lägger programmet en kopia av varje ny i din mapp, med ett läsbart namn som ”Half-Life 2 2026-12-28 21-04-10.jpg” och en mapp per spel.
- **En säkerhetskopia i ditt moln på köpet:** välj en mapp som Proton Drive, OneDrive eller en annan tjänst håller i takt, så hamnar bilderna även där. Programmet självt laddar inte upp något.
- **Dina original förblir som de är:** Steams mapp läses bara, och i din mapp raderas eller ersätts aldrig något. En bild som redan finns där kopieras inte två gånger, och en kopia du kastar kommer inte tillbaka.
- **Dina regler:** alla spel, bara några, eller alla utom några; sorterade efter spel, år eller månad; även bilderna du redan har, eller bara nya. Programmet lämnar plats på enheten, 1000 MB om du inte väljer något annat, och hör bara av sig när något går fel.
- **Även i Android och iPhone:** sidan ”Skärmbilder” i biblioteket visar hur många bilder varje spel har och hur många som har en kopia. Telefoner som får styra datorn kan låta nya kopieras. Små förhandsvisningar i telefonen är avstängda tills du tillåter dem på datorn, eftersom skärmbilder kan visa chattar eller namn.
- Det fungerar medan programmet körs och är avstängt tills du slår på det, under ”Kopiera skärmbilder automatiskt” i inställningarna eller i fönstret ”Skärmbilder och Workshop”. Bilder från dolda spel utelämnas om du inte vill ha dem.

## 🖼️ Bilder från hela Steam-butiken i förväg (1.7.4)
- **Hela butiken på din disk:** ett alternativ i Inställningar hämtar bilderna från alla Steams butikssidor till en fil. Butikssökningen och Free Packages visar då sina bilder direkt, även utan internet. Av som standard.
- **Du vet storleken innan du startar:** programmet hämtar några riktiga bilder och säger hur mycket utrymme och tid resten behöver. Uppmätt i december 2026 för hela butiken: omkring 12 GB i normal storlek, 3 GB liten, 25 GB stor, flera timmar i bakgrunden.
- **Ditt val:** hela butiken, bara ditt bibliotek eller bara din önskelista; spel, DLC, demon och mer; bildstorlek, mapp, gräns i GB, hastighet och tid på dygnet (`spic_*`). Det pausar medan du själv spelar.
- **Stoppa och fortsätt:** pausa när som helst, efter en omstart fortsätter det där det slutade. Båda programmen delar filen och hämtar aldrig samma bild två gånger. Radering frågar alltid först.
- **Mer minne för bilder:** 256 MB i stället för 64, upp till 8 GB (`qt_pic_memory_mb`).

## 🗃️ Årsöversikt (1.9.8)
- **Din dators personalakt:** knappen *Årsöversikt* på statistiksidan öppnar en akt med fem sidor: stämpelkort, skift, arbetsuppgifter, utmärkelser, arbetsintyg. Varje sida går att spara som bild.
- **Bara det som är belagt:** den räknar antecknade körningar och upplåsningstiderna från Steam, uppskattar inget och säger från vilken dag det finns data. Vid första starten läser den äldre körningar ur programmets egen logg. Med flera Steam-konton utelämnar den det, eftersom loggen inte säger vems körning det var.
- **Båda programmen skriver upp det:** vilket spel som kördes när, och när ett gratispaket löstes in, sparas nu för gott i en liten fil per år i datamappen (`play_history_2026.json`). Den stannar på din dator.
- **Sex alternativ:** till exempel antalet spel på listan, dölja spelnamn, eller sakliga meningar i stället för glimten i ögat.

**Steam Replay (2.6.8)**

- **En sjätte sida, ”Steam Replay”:** Årsöversikten visar nu också vad Steam självt har räknat: timmar, spel, prestationer, dagar i rad, timmar per månad och de mest spelade spelen, bredvid det som appen har antecknat.
- **Inget uppskattat:** Steam räknar från 1 januari till 14 december på alla dina enheter, appen bara det den startat på den här datorn. Sidan säger det. Ger Steam inga tal säger den varför, och en knapp öppnar Replay på Steams egen sida.
- **Ärlig anmärkning:** Läsningen testades med riktiga offentliga Replays. En privat Replay kräver din Steam-inloggning eller din Web API-nyckel; det har hittills bara testats med ett simulerat Steam.

## 🏆 Ett troféskåp med dina mest sällsynta prestationer (3.4.3)

- **De mest sällsynta först:** Steam visar bara spel för spel hur sällsynt en prestation är. ”Troféskåp” samlar hela bibliotekets upplåsta prestationer i en lista, med andelen spelare som har var och en.
- **Poäng:** ju mer sällsynt, desto fler: 1 poäng för det alla har, 100 poäng vid 1 %, 1000 poäng vid 0,1 % och nedåt. Du ser också hur många du har upp till 1 %, 5 %, 10 %, 25 % och 100 %.
- **Tre listor:** prestationerna, spelen med sina poäng och sin mest sällsynta, och vad som kommit till på sistone. Du kan söka i dem och spara dem som CSV-tabell.
- **Utan det här programmets hjälp om du vill:** reglaget ”Bara spel utan det här programmets hjälp” utelämnar varje spel där prestationsläget har körts. Det som blir kvar har du verkligen förtjänat.
- **Ett meddelande för en sällsynt, om du vill:** du väljer från hur många procent, och om det gäller alla spel eller bara dem utan hjälp. Det är avstängt tills du slår på det.
- **Även i Android och iPhone:** sidan ”Troféskåp” i biblioteket visar samma listor och reglaget. Telefonen sparar inget av det.
- Du öppnar det med knappen ”Troféskåp” på sidan ”Statistik”. Det behöver din Web API-nyckel, och ”Speldetaljer” måste vara offentliga på Steam. Ett stort bibliotek tillfrågas bit för bit med pauser; senare bara spel med nya prestationer. Enskilda spel och de med tusentals prestationer går att utelämna.

## 📚 Beta av din skamhög (3.4.4)

- **Vad som fortfarande väntar:** ”Skamhögen” sorterar hela ditt bibliotek i de här grupperna: Aldrig rört, Spelar just nu, Lämnat liggande, Genomspelat, Bemästrat, Nedlagt, Tar aldrig slut.
- **Bara det du verkligen har spelat räknas:** idlandet dras av, och prestationer som det här programmet har låst upp räknas inte. Ett spel med 100 % som ingen någonsin spelade stannar i högen.
- **Vad du ska bli klar med härnäst:** spelen i den ordning du väljer, vart och ett med tiden kvar. Du ser också hur många timmar hela högen tar och när den är borta i din egen takt.
- **Ditt ord gäller:** du kan ställa in ett spels läge och genomspelningstid för hand, utelämna enskilda spel och spara listorna som CSV-tabell.
- **Meddelanden bara om du vill:** när du har blivit klar med ett spel, och en gång i veckan eller månaden hur det går med högen. Båda är avstängda tills du slår på dem.
- **Även i Android och iPhone:** sidan ”Skamhögen” i biblioteket visar samma listor. En telefon som får styra kan också ställa in ett spels läge. Telefonen sparar inget av det.
- Du öppnar det med knappen ”Skamhögen” på sidan ”Statistik”. Inget frågas hos Steam för det. Genomspelningstiderna kommer från IGDB med din egen kostnadsfria nyckel, eller från dig; utan dem visar det ändå vad du aldrig har rört.

## 📥 Steams hämtningar med en blick (3.4.6)

- **Vad som hämtas, vad som väntar och varför:** ”Steam-hämtningar” visar varje spel som inte är uppdaterat med hur långt det har kommit, hastigheten och tiden kvar, och för en lista över det som blivit klart.
- **Idlandet blockerar inte längre dina uppdateringar:** om du inte tillåter det i Steam hämtar det inget medan ett spel körs, och för Steam är ett idlat spel ett som körs. Med ”Idlandet lämnar plats för hämtningar” pausar speltid, prestationer och samlarkort tills allt är hämtat och fortsätter sedan av sig själva. Det är avstängt tills du slår på det; knappen ”Lämna plats nu” gör det en gång.
- **Datorn håller sig vaken för det:** den går inte i strömsparläge innan Steam är klart. Vad som händer sedan bestämmer du under ”Datorns sömn”; om du vill kan enbart hämtningar också stänga av den.
- **Meddelanden bara om du vill:** för varje färdigt spel eller en gång när allt är på plats, och när Steam håller tillbaka en hämtning.
- **Även i Android och iPhone:** sidan ”Steam-hämtningar” i biblioteket visar samma sak. En telefon som får styra kan låta idlandet lämna plats eller fortsätta. Telefonen sparar inget av det.
- Du öppnar det med knappen ”Steam-hämtningar” på sidan ”Statistik”. Steams filer läses bara, dess inställningar ändras aldrig, och inget frågas online hos Steam för det. Hur tätt det följer med beror på hur ofta Steam skriver de filerna.

## 🪦 Se vilka av dina spel som inte längre går att köpa (3.4.7)

- **Vad som har försvunnit ur butiken:** ”Inte längre till salu” listar spelen i ditt bibliotek som Steam inte längre säljer, i tre grupper: Säljs inte längre, Butikssidan borta, Inte i ditt land. Du behåller dem och kan fortsätta spela.
- **Sedan när:** Steam säger inte när ett spel försvann. Därför tittar programmet av sig självt en gång om dagen och noterar dagen. För allt som var borta före den första titten står det ”före” den dagen i listan.
- **Inget falsklarm:** ett spel räknas först när det fortfarande saknas vid en andra titt 12 timmar senare. Hävdar butiken att de flesta av dina spel är borta på en gång noteras inget.
- **Meddelanden bara om du vill:** när ett spel försvinner, eller även när ett kommer tillbaka. Din önskelista kan också bevakas, för det som försvinner där går inte längre att köpa av Steam. Båda är avstängda tills du slår på dem.
- **Även i Android och iPhone:** sidan ”Inte längre till salu” i biblioteket visar samma lista. Telefonen sparar inget av den.
- Du öppnar det med knappen ”Inte längre till salu” på sidan ”Statistik”. Det kostar en fråga till Steam för vart 200:e spel, utan nyckel och utan inloggning. Demon, testversioner och verktyg utelämnas om du inte vill se dem. Listan går att spara som CSV-tabell.

## 🧩 Se vilka DLC dina spel saknar och vad de kostar (3.4.9)

- **Vad som saknas:** ”DLC till dina spel” listar de DLC till dina spel som inte finns på ditt konto, med dagens pris, rabatten och dagen då rean slutar. Du kan växla mellan: Alla som saknas, På rea, Gratis, Nya, Spel.
- **Hur komplett varje spel är:** spelen visar hur många av sina DLC du har och vad de saknade kostar tillsammans, i dag och utan rabatterna.
- **Det gissar inte:** vad du äger står i Steams licenslista på den här datorn. Saknas den säger sidan det i stället för att kalla allt saknat.
- **Meddelanden bara om du vill:** när en ny DLC kommer till ett av dina spel, eller när en är på rea, från en rabatt och upp till ett pris som du väljer. Varje erbjudande meddelas en gång. Avstängt tills du slår på det.
- **Även i Android och iPhone:** sidan ”DLC till dina spel” i biblioteket visar samma listor. Telefonen sparar inget av det.
- Du öppnar det med knappen ”DLC till dina spel” på sidan ”Statistik”. Det kostar en fråga till Steam för vart 200:e spel och var 200:e DLC, utan nyckel och utan inloggning. Programmet köper aldrig något: ett dubbelklick öppnar bara butikssidan. Listorna går att spara som CSV-tabell.

## 🚀 Se, ändra och få tillbaka startalternativen för alla dina spel (3.5.0)

- **Allt i en lista:** Steam gömmer startalternativ som `-novid` i varje enskilt spels egenskaper. ”Startalternativ” visar dem för hela ditt bibliotek, med sökning och som CSV-tabell.
- **Ändras bara medan Steam är stängt:** Steam skriver själv sin fil när det avslutas och skulle göra varje ändring ogjord. Därför väntar en ändring och skrivs så snart Steam är stängt. Programmet stänger aldrig Steam för det, och det gör först en kopia av filen.
- **Inget går förlorat längre:** startalternativ finns inte i Steam Cloud. Försvinner de på den här datorn, till exempel efter en ny installation av Steam, lägger ”Ta tillbaka det som försvunnit” tillbaka dem. Programmet noterar varje ändring med dess dag.
- **Många spel på en gång:** välj flera spel för att lägga till något, ta bort något eller använda en egen mall. Det som ser ut som ett slarvfel märks ut: ett öppet citattecken, ett ord två gånger, ett saknat `%command%`.
- **I Android och iPhone, bara för läsning:** ett startalternativ kan starta vilket program som helst, så ingen telefon kan ändra något. Lösenord och nycklar i dem täcks över innan datorn skickar dem.
- Du öppnar det med knappen ”Startalternativ” på sidan ”Statistik”. Steam får ingen fråga, allt sker i en fil på den här datorn.

## 👥 Hur många som spelar dina spel just nu (3.5.2)

- **En titt in i varje lobby:** ”Spelarantal” visar för hela ditt bibliotek hur många som har varje spel igång i det här ögonblicket, med sökning, filter och som CSV-tabell.
- **Från trångt till öde:** varje spel säger hur levande det är. Spel utan en enda själ är utmärkta, och även de där din idlande dator är hela gemenskapen. Räknar Steam inte ett spel säger det så i stället för att visa en nolla.
- **Vad som är vanligt:** Steam säger alltid bara den aktuella siffran. Därför noterar programmet varje dags bästa siffra och visar efter tre dagar om fler eller färre än vanligt spelar, och den högsta siffra det har sett.
- **När ett spel vaknar eller somnar:** om du vill får du ett meddelande, på datorn, telefonen eller Discord. Det räknas först när en andra titt några timmar senare säger samma sak, för klockan fyra på morgonen är varje spel tyst. Avstängt tills du slår på det.
- **I Android och iPhone:** samma lista med sökning och filter, även i demon. Dolda spel hålls utanför.
- Du öppnar det med knappen ”Spelarantal” på sidan ”Statistik”. Varken nyckel eller inloggning behövs. Steam svarar för ett spel per fråga, så ett stort bibliotek tillfrågas i små portioner utspridda över dagen; hur ofta och hur snabbt bestämmer du.

## ☁️ Se sparfilerna i din Steam Cloud och kopiera dem till datorn (3.5.3)

- **En titt in i molnet:** ”Sparfiler i Steam Cloud” visar för vilka spel Steam har filer från dig, hur många och hur stora, även för spel som inte är installerade. Med sökning, filter och som CSV-tabell, och för varje spel listan över dess filer.
- **Kopior hemma:** en knapp lägger kopior i en mapp på datorn, varje spel i sin egen. Därefter hämtas bara nya och ändrade filer. Om du vill gör programmet det av sig självt; det är avstängt tills du slår på det.
- **Äldre versioner stannar:** när en sparfil ändras behålls dina tidigare kopior, tre av varje fil som standard. Det som försvinner ur molnet stannar på datorn.
- **Det bara läser:** inget i molnet ändras, raderas eller laddas upp. Blir enheten för full slutar kopieringen i tid och säger till.
- **I Android och iPhone:** samma lista med sökning och filter, även i demon, och en knapp som får datorn att kopiera ett spel eller alla. Kopiorna hamnar alltid på datorn, och telefonen ser inga filnamn.
- Du öppnar det med knappen ”Sparfiler i Steam Cloud” på sidan ”Statistik”. Det använder webbinloggningen som du redan ställt in för gratispaketen. Att titta kostar en fråga till Steam; att kopiera kostar en till för varje spel med något nytt.

## 📌 Dina egna anteckningar, betyg och lägen för varje spel (3.5.5)

- **Var var jag nu igen?** ”Spelanteckningar” har en anteckning för varje spel: var du slutade, vad som kommer härnäst, vilken dörr du aldrig mer bör öppna. Med sökning i namn och texter, filter, fästa spel överst och som CSV-tabell.
- **Ditt betyg, din dom:** fem stjärnor med halvor, 1 till 10 eller 1 till 100; du kan byta skala när som helst utan att något går förlorat. På samma ställe säger du om ett spel är klart, pausat eller nedlagt, och ”Skamhögen” vet det direkt. En lista visar vad du blev klar med men aldrig betygsatte.
- **En påminnelse i rätt ögonblick:** om du vill visas anteckningen när du startar ett spel, och på slutet får du frågan var du slutade. Idlade spel räknas inte. Avstängt tills du slår på det.
- **Privat:** anteckningarna stannar i programmets mapp. Steam ser dem aldrig, de skrivs inte i loggen, och meddelanden till telefonen säger bara att det finns en anteckning, inte vad som står i den.
- **I Android och iPhone:** läs, skriv, betygsätt och fäst från soffan, även i demon. Har anteckningen ändrats på datorn under tiden skrivs inget över; du får veta det i stället. Telefonen behåller ingen kopia, och du bestämmer vilka telefoner som får se anteckningarna.
- Du öppnar det med knappen ”Spelanteckningar” på sidan ”Statistik”, eller med ”Anteckning och betyg” i ett spels meny. Påminnelser måste veta vilket spel som körs; där Steam inte avslöjar det fungerar anteckningarna ändå.

## 🛍️ Dina spel från andra butiker, jämförda med Steam (3.5.6)

- **Var äger jag vad?** ”Spel från andra butiker” listar vad du äger hos Epic, GOG och Amazon, läst från Epic Games Launcher, GOG Galaxy, Heroic och Amazon Games. Har du länkat Xbox, Ubisoft eller andra konton i GOG Galaxy finns även de spelen med. Med sökning, filter, dina timmar och som CSV-tabell.
- **Köp det inte två gånger:** listan märker ut vad du också har på Steam och vad som står på din Steam-önskelista trots att du redan äger det någon annanstans.
- **Ärlig om namn:** jämförelsen går efter namn. Skiljer sig bara utgåvan, som ”Ultimate Edition”, står det ”troligen”, och remastrade versioner förblir egna spel. Delar två spel bara namn avslutar ett högerklick jämförelsen.
- **Ett meddelande om du vill:** när du äger ett spel dubbelt, eller redan äger ett önskat någon annanstans. Avstängt tills du slår på det.
- **I Android och iPhone:** samma lista med sökning och filter, även i demon. Mappar skickas aldrig, dolda spel hålls utanför, och du bestämmer vilka telefoner som får se den.
- Du öppnar det med knappen ”Spel från andra butiker” på sidan ”Statistik”. Bara filer som startarna har på den här datorn läses: ingen inloggning, inget internet, och inget ändras där. En startare som inte är installerad hoppas helt enkelt över.

## 🤝 Program som startar och slutar med dina spel (3.5.8)

- **Dina hjälpare följer med:** OBS, Discord, en moddhanterare eller ditt eget skript startar av sig själva när du börjar spela och stängs igen när du är klar. Efter spelet kommer en kort väntan, så att en krasch inte drar ned allt.
- **En egen plan för varje program:** för alla spel, alla utom några, eller bara vissa; tillsammans med spelet eller efter det (bra för en säkerhetskopia); med fördröjning, startalternativ, egen mapp och minimerat (Windows).
- **Det stänger artigt:** låt vara öppet, be det stänga, eller stäng med våld om det behövs. Ett program som redan kördes innan stängs aldrig.
- **Bara riktigt spelande räknas:** spel som bara idlas startar inget.
- **I Android och iPhone:** du ser vilka program som är öppna och vad som hände senast, även i demon, och kan slå på eller av vart och ett. En telefon kan varken lägga till eller starta ett program, och den ser aldrig en fil eller mapp.
- Du öppnar det med knappen ”Program för dina spel” på sidan ”Statistik”; ”Starta med det här spelet” i ett spels meny tilldelar ett snabbt. Ett program som begär administratörsrättigheter startas inte; historiken säger det.

## 🧩 Bevaka och säkra dina Workshop-moddar (3.5.9)

- **Se vad dina moddar har för sig:** ”Workshop-moddar” listar varje modd från Steam Workshop på den här datorn: vilken som har en uppdatering, vilken som ändrats sedan du spelade senast, och vilken som har försvunnit från Workshop. Med sökning, filter, storlek och som CSV-tabell.
- **Behåll det som annars går förlorat:** när en upphovsperson raderar en modd tar Steam förr eller senare bort den från din dator också. På begäran kopierar programmet först dina moddar till en mapp du väljer: alla, bara dem till vissa spel, eller bara dem som just har försvunnit.
- **Vägen tillbaka efter en dålig uppdatering:** behåll upp till 20 äldre versioner av varje modd, till dagen då en uppdatering förstör din sparfil.
- **Inget falsklarm:** en försvunnen modd rapporteras först efter en andra titt, och hävdar Steam att flera moddar, och därmed alla du har, försvann på en gång, tror programmet inte på det. Meddelanden om försvunna moddar eller uppdateringar är avstängda tills du slår på dem.
- **I Android och iPhone:** samma lista med sökning och filter, även i demon. Du kan starta en ny titt eller en kopiering därifrån; filerna stannar alltid på datorn, och mappar skickas aldrig.
- Du öppnar det med knappen ”Workshop-moddar” på sidan ”Statistik”. Ingen nyckel och ingen inloggning behövs. Programmet kopierar bara det som Steam redan har hämtat och ändrar inget i Steams mappar.

## 📔 En dagbok över vad du verkligen har spelat (3.4.1)

- **Utan idlandet:** Steam lägger ihop spelande och idlande, så dess timmar säger inte mycket här. Dagboken noterar varje spel som körs utan att det här programmet har startat det, med början och slut.
- **Dina riktiga timmar, från första dagen:** listan ”Bibliotekets riktiga timmar” drar av det idlande som programmet känner till från Steams timmar, för varje spel och för hela ditt bibliotek.
- **Fyra listor och ett diagram:** spel, dagar, spelpass och riktiga timmar, för i dag, 7 dagar, 30 dagar, ett år eller allt, bredvid samma tid innan. Du kan söka i dem och spara dem som CSV-tabell.
- **Dina regler:** spelpass som är för korta, eller så långa att du glömde stänga spelet, räknas inte; korta pauser hör till spelpasset; en natt av spelande kan höra till kvällen innan; enskilda spel hålls utanför. Du kan radera spelpass eller låta gamla glömmas.
- **Meddelanden om du vill:** en påminnelse om en paus, ett ord när dagens gräns är nådd, och en sammanfattning varje vecka eller månad. De är avstängda tills du slår på dem.
- **Även i Android och iPhone:** sidan ”Speldagbok” i biblioteket visar samma listor. Telefonen behåller inget av det och kan inte radera något.
- Du öppnar det med knappen ”Speldagbok” på sidan ”Statistik”; alternativen finns under ”Speldagbok” i inställningarna. Spelpass noteras i Windows och Linux medan programmet körs. På en Mac säger Steam inte vilket spel som körs, så där fungerar bara de riktiga timmarna. Idlande från tiden innan programmet förde anteckningar är inte känt och räknas som spelat.

## 👥 Jämför med vänner (3.1.2)
Din speltid bredvid dina Steam-vänners: alla timmar, de senaste två veckorna och varje spel ni har gemensamt. Appen ser bara det som Steam visar för alla; stängda profiler listas som privata. Det den läser stannar på den här datorn.

- **Tre vyer:** ”Vänner” listar alla efter timmar, med din plats och vem som ligger precis före och efter dig. ”En vän” ställer dig bredvid en person, spel för spel. ”Spel för spel” visar din plats bland alla vänner som äger samma spel.
- **Samma regel för alla:** dina egna timmar frågas på samma sätt som dina vänners, så ingen får försprång. Medan spel körs fortsätter dina timmar att växa i listan.
- **Var det finns:** knappen ”Jämför med vänner” på sidan *Statistik*. Appen frågar om en vän i taget, högst en gång om dagen om du inte vill ha det tidigare. Enskilda personer går att utelämna, och enskilda spel likaså.

## 🏅 Jämför prestationer (3.2.6)
Dina prestationer bredvid dina Steam-vänners: alla tillsammans, vän för vän och spel för spel, ända ner till den enskilda prestationen. Appen ser bara det som Steam visar för alla. Det den läser stannar på den här datorn; utöver det kan bara dina parkopplade telefoner visa det.

- **Tre vyer:** ”Vänner” rangordnar alla efter upplåsta prestationer, spel på 100 % eller genomsnittligt slutförande. ”En vän” ställer dig bredvid en person, spel för spel, och kan visa bara de spel där en av er har fler. ”Spel för spel” visar din plats i varje spel och vem som har flest.
- **Ända ned till den enskilda prestationen:** dubbelklicka på ett spel för att se varje prestation, vad som krävs för den, hur sällsynt den är i världen och sedan när var och en av er har den. Det som bara din vän har kommer först. Texter till dolda prestationer förblir dolda om du inte vill se dem.
- **Skonsamt mot Steam:** en fråga täcker upp till 100 spel, och senare tillfrågas bara spel med ny speltid igen, högst var tredje dag om du inte vill ha det tidigare. Paus, antal vänner och ålder går att ställa in.
- **Var det finns:** knappen ”Jämför prestationer” på sidan *Statistik*. Vänner och spel som du utelämnat ur timjämförelsen är utelämnade även här.
- **Även i Android och iPhone:** ”Jämför prestationer” på appens statistiksida och på varje spels sida: rankningen, en vän och varje prestation i ett spel med datum. Du bestämmer på datorn vilka telefoner som får se det (`remote_friend_achievements`): som för timmarna, alla, de med ”Styra”, bara administratörstelefoner eller inga. Det är krypterat på vägen, och telefonen sparar inget av det.

## 🎲 En spelkväll med dina Steam-vänner (3.6.7)

- **Vad kan vi alla spela i kväll?** Kryssa i vilka som är med, så visar ”Spelkväll” hela gruppens flerspelarspel: vem som har dem, hur många timmar ni har tillsammans, recensionerna och priset. Spara gruppen, så räcker ett klick nästa gång.
- **Inte bara det som alla har:** spel med Remote Play Together behöver ett enda exemplar för er alla. Gratisspel och spel som bara en av er saknar listas också, med vem som saknar dem och vad de kostar. Programmet köper aldrig något.
- **Skräddarsydd för er kväll:** online, samarbete, mot varandra, i samma soffa eller i det lokala nätverket; nytt för alla eller känt av alla; efter timmar, recensioner, namn eller pris. Kan ni ändå inte enas avgör lotten, och listan hamnar i er chatt som text.
- **Ingen gissas:** den som döljer sina spel på Steam nämns men räknas inte. Butiken tillfrågas om spel, aldrig om personer. Steam säger inte hur många som får plats i ett spel, så titta på butikssidan innan ni alla installerar det.
- **I Android och iPhone:** samma grupper, filter och lottdragning, även i demon. Du bestämmer på datorn vilka telefoner som får se det (`remote_night`): som för timmarna, alla, de med ”Styra”, bara administratörstelefoner eller inga. Namnen reser krypterat, och telefonen sparar inget av det.
- Du öppnar det med knappen ”Spelkväll” på sidan ”Statistik”. Det använder din kostnadsfria Steam Web API-nyckel. Personer och spel som du utelämnat ur jämförelsen med vänner är utelämnade även här.

## 🔎 Butikssökning (1.4.9)
Egen huvudflik efter **📊 Statistik**: söker i hela den cachade Steam-katalogen (~200 000 appar) utan internet. Filtrera efter typ, pris, rabatt, prestationer, recensionsbetyg, släppdatum, plattformar, Steam Deck, taggar, kategorier, utvecklare och utgivare – eller skriv en sökrad som `trophies>=5000 price<=2`. **Dölj ägda spel** är på som standard. Snabbval: *5000+ prestationer*, *billigaste spelen för antalet spel* (riktiga betalspel, inga gratis att spela, sorterade efter pris), *bra betyg och billigt* med flera; spara egna. Kolumner, sortering och resultatgräns finns i *Visningsalternativ*; exportera som CSV. Första gången hämtar katalogen de extra fälten en gång (omkring 25 minuter i bakgrunden).

**I butikssökningen (1.9.0):** två nya kolumner, *Genomspelningstid* och *ProtonDB* (hur bra ett spel fungerar på Linux och Steam Deck). Båda går att sortera, filtrera i formuläret och skriva i sökraden, till exempel `deck:verified beat<=10` eller `proton:gold`. Knappen *Läs in genomspelningstider och ProtonDB* frågar efter spelen i den aktuella sökningen.

- **Paket bredvid Spel i butikssökningen:** varje bunt och paket på Steam (omkring 49 500) med sitt antal spel, hur många av dem som är nya för dig och priset per nytt spel. Färdiga sökningar som *Billigast per spel* eller *Allt upp till 1 €*, filter och sortering ingår. Den första inläsningen tar omkring tio minuter, därefter finns listan där direkt. (2.1.1)
- **Markera och samla:** kryssa i spel och paket i båda listorna, till exempel alla för 49 cent, så lägger *Lägg i kundvagnen* dem tillsammans i din Steam-kundvagn. Innan dess ser du listan med dagens priser. Det du äger, det som redan ligger i kundvagnen eller i ett markerat paket utelämnas.
- **Programmet betalar aldrig:** det fyller bara kundvagnen. Du slutför själv köpet på Steams sida.
- **Ärlig anmärkning:** hämtningen av paket och priser testades med det riktiga Steam. Att fylla ett inloggat kontos kundvagn har hittills bara testats med ett simulerat Steam.

- **Paketkatalog:** cachealternativen har ett nytt block under Steam-katalogen. *Cacha hela paketkatalogen* frågar Steam om varje paketnummer som finns och sparar svaren i `steam_cache.db`: namn, pris, innehåll och rabatt för allt i butiken, plus vad Steam avslöjar om paket utanför butiken. Om många av dem säger Steam bara att de finns. (2.1.9)
- **I din takt:** du startar, pausar och uppdaterar den skilt från allt annat. Den första omgången tar omkring fem till sex timmar; efter en paus eller en omstart fortsätter den på samma ställe. Den är avstängd tills du slår på den, och du väljer hur mycket som hämtas.
- **Håller sig färsk av sig själv:** paket som Steams ändringslista nämner frågas om igen inom några minuter. Dessutom kommer korta omgångar enligt regeln i cachetabellen och en komplett var 30:e dag. En uppdatering raderar aldrig något.
- **Paketsökningen ingår:** medan katalogen är på använder paketsökningen dess lista och hämtar inte längre sin egen.

## 🔎 Sökning i varje kolumn (0.5.9)
Varje tabell har en sökruta per kolumn: text, `!word` (utan), `>20`, `<5`, `5..10`, `a | b` (eller).

## Nyheter till Discord, Telegram med flera (2.6.0)

Allt är av tills du slår på det, och du använder egna konton; det finns ingen gemensam tjänst däremellan. Discord och Telegram kan läsa det som skickas dit. Adresser och token sparas krypterade och syns aldrig i loggen.

- **Fyra ställen till för nyheterna:** Discord, Telegram, Home Assistant och valfri egen webhook (n8n, Node-RED, Slack …). Klara spel, stopp, gratispaket, Steam-evenemang, internetavbrott och morgonrapporten går dit, även utan telefon.
- **Alla använder sin egen åtkomst:** det finns ingen gemensam tjänst emellan, och allt är avstängt tills du slår på det. Adresser och tokens sparas krypterat och täcks över i loggen.
- **Varje ställe har sina egna regler:** vilka meddelanden, med eller utan spelnamn, tyst eller inte. Tysta timmar, samling och en daglig gräns gäller för alla. Home Assistant och din egen adress kan också få ett regelbundet livstecken.
- **Testa innan du litar:** varje ställe har en testknapp och säger med enkla ord vad som är fel. Telegram-chatten hittas med ett knapptryck. Hänger sig en tjänst går de andra och spelen vidare.

### Discord

1. I Discord: högerklicka på din kanal → Redigera kanal → Integrationer → Webhooks → Ny webhook.
2. Kopiera webhookens adress och klistra in den ovan.
3. Skicka ett test och slå sedan på det.

### Telegram

1. I Telegram skriver du /newbot till @BotFather, väljer ett namn och klistrar in token ovan.
2. Öppna din nya bot, tryck på Start och skriv vad som helst till den.
3. Tryck på ”Hitta min chatt”, skicka ett test och slå sedan på det.

### Home Assistant

1. I Home Assistant öppnar du din profil → Säkerhet → skapar en långlivad åtkomsttoken och klistrar in den ovan. Sättet ”webhook” kräver ingen token, bara webhook-utlösarens ID.
2. Skicka ett test och slå sedan på det.
Som händelse (steam_idle_message) eller webhook kan dina automationer reagera på typ, titel och text.

### Egen adress (webhook)

För allt annat som tar emot en webhook, till exempel n8n, Node-RED, Slack, Mattermost eller ett eget skript. Utanför ditt hemnätverk måste adressen börja med https.

## 🌐 Ett webbläsartillägg som på Steams sidor visar hur långt ett spel har kommit här (2.7.8)

- **En ruta på spelets sida:** i butiken, i communityn och vid samlarkorten ser du timmar, mål, prestationer och om spelet körs. Ett klick startar eller stoppar det. Finns det på din gratislista säger rutan det.
- **Små skyltar på bilder:** i sökningen, i listor och på startsidan bär varje spel i ditt bibliotek sina timmar. ▶ = körs, ✓ = målet nått.
- **Pris och lägsta pris (3.2.3):** på butikssidan för ett spel du ännu inte äger visar rutan dagens pris, det lägsta priset någonsin med dess dag och hur långt ifrån varandra de är. Vid det lägsta priset blir den grön. Det kräver din egen kostnadsfria IsThereAnyDeal-nyckel i programmets prisinställningar.
- **Utan nyckel:** rutan visar det lägsta pris programmet självt har sett, och sedan när det har bevakat. Den påstår inte att det var det lägsta någonsin.
- **Går att ställa in:** stäng av det i programmet eller i tillägget, visa det även för spel du äger, och välj hur nära det lägsta priset rutan blir grön.
- **Vad saker är värda (3.6.4):** i marknadssökningen och i ditt förråd visar en liten skylt på varje föremål vad du skulle få för det efter avgifter, och hur många du har. Värdena kommer från det programmet redan vet, så en full sida kostar Steam ingen fråga. ”≈” märker ett ungefärligt värde från listan över hela marknaden.
- **Föremålet vars sida är öppen:** pris, vad du får efter avgifter, hur många du äger, förändringen över 30 dagar och ett år, spannet det senaste året och försäljningarna det senaste dygnet.
- **Ditt förråd:** förrådssidan visar hur många föremål du har och vad de ger efter avgifter.
- **Märken:** på sidan för ett märke hämtar ett klick vad de saknade korten för nästa nivå och för den högsta nivån kostar. Nästa knapp öppnar Steams egen köpsida med de korten.
- **Bara titta:** tillägget köper, säljer eller bekräftar aldrig något, det gör du på Steam. Varje del går att stänga av, och du väljer vilket belopp skyltarna visar och från vilket belopp de dyker upp.
- **Ikonen i webbläsaren:** den visar hur många spel som körs. Klicka på den för att se dem, stoppa enskilda och starta eller stoppa speltid.
- **Så får du det:** Inställningar → Webbläsartillägg → ”Installera tillägget” visar de tre stegen. Det fungerar i Chrome, Edge, Brave, Opera, Vivaldi och Firefox. Tillägget finns inte i webbläsarnas butiker än, så du läser in det från en mapp; efter en uppdatering av programmet förnyar det sig självt. Firefox glömmer det när den stängs.
- **Privat:** det talar bara med programmet på samma dator, med sin egen nyckel. Det ser varken lösenord eller din Steam-inloggning och kan inte låsa upp prestationer. Om du vill får det bara titta.

## 🔤 Välj ditt typsnitt: 60 medföljer, över 1 800 till vid behov (3.6.1)

- **Varje del sitt eget typsnitt:** under ”Utseende” → ”Typsnitt” väljer du vad text, rubriker, listor och kod skrivs i. Fönstret ändras direkt, och ett klick tar tillbaka det vanliga typsnittet.
- **En lista som klarar tusentals:** varje namn är skrivet i sitt eget typsnitt, även innan du hämtar det. Sök och filtrera efter typ, ursprung och skrift, och prova din egen mening i valfri storlek.
- **Hämta bara det du gillar:** 60 familjer följer med programmet. Över 1 800 kostnadsfria från Google Fonts går att hämta en i taget med ”Hämta”, alltid kontrollerade och med sin licens.
- **Din egen samling:** med ”Egna mappar” visar du programmet dina typsnittsmappar. De läses bara, inget i dem ändras eller kopieras.
- **Inga tomma rutor:** det ett typsnitt inte kan skriva, som arabiska, hindi eller japanska, skrivs av ett annat som passar. För 19 skriftsystem följer små Noto-typsnitt med ifall ditt system saknar sådana.

## 🎲 Typsnittstärningen: ett annat typsnitt med några minuters, timmars, dagars, veckors eller månaders mellanrum (3.6.6)

- **En överraskning enligt schema:** med ”Byt typsnitt slumpvis” under ”Typsnitt” drar fönstret ett nytt typsnitt var 20:e minut, var 3:e dag eller en gång i månaden, som du vill. Det är avstängt tills du slår på det.
- **Dina regler:** välj vilka typsnitt som är med (medföljande, favoriter, de på den här datorn eller alla), vilka sorter, och om allt ändras, bara rubrikerna eller varje del för sig. Inget typsnitt kommer två gånger innan alla har haft sin tur.
- **Alltid en väg tillbaka:** ”Ta tillbaka mitt typsnitt” i meddelandet, i menyn bredvid klockan eller Ctrl+Skift+F tar genast tillbaka ditt eget typsnitt. De knapparna är alltid skrivna i det vanliga typsnittet, även om tärningen valde hieroglyfer.
- **Det är inte i vägen:** bara typsnitt som kan skriva ditt språk är med, inget hämtas från internet, och ett byte väntar medan du skriver, rullar eller svarar på en fråga. Idlandet märker inget av det.
- **Prova typsnitt med din egen text:** under ”Typsnitt” kan din provtext visas på varje rad i listan (”I listan också”), med färdiga exempel för bokstäver och förväxlingsbara tecken som 0 och O. Märk de bästa med en stjärna.
- **Egna sidor:** inställningarna slutar nu med ”Typsnitt” och under det ”Språk”. Språk hämtas och tas bort direkt där, utan ett annat fönster, och dialekter får en egen lista.
