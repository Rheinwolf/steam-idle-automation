# Speltid ⏱

## Speltiden byggs av block, på en egen sida (3.1.7)

En plan består av block som körs efter varandra. Varje block säger vilka spel, hur länge och i vilken ordning.

- **Vilka spel?** Alla spel / Köpta spel / Gratisspel
- **Hur länge?** Fast: tills varje spel har … timmar / Slumpvis: varje spel sina egna timmar från … till … / Varje spel … timmar, oavsett vad det har / Tills priset per timme är lågt nog / Pris per timme, spel utan pris fast / Så länge det tar att spela klart spelet / Bara några minuter, så att inget förblir ”aldrig spelat” / Tills jag stoppar det
- **Och sedan?** Nästa block först när alla är klara / Nästa block använder lediga platser direkt

- **Block i stället för en lång lista med inställningar:** vad som körs, hur länge och i vilken ordning ställs nu in på själva sidan Speltid. En plan består av block som körs efter varandra, till exempel: först köpta spel upp till 36 till 384 timmar, sedan varje gratisspel upp till 10 timmar. Du kan ha flera planer och växla mellan dem.
- **Slumpvisa timmar som ser äkta ut:** varje spel får ett eget mål mellan två tal som du väljer, från 1 minut till 1 miljon timmar. Ett litet neuralt nätverk som har lärt sig av riktiga speltider slår tärningen: de flesta spel stannar nära den nedre gränsen, några få blir favoriter. Det känner också till den vanliga speltiden för 4 623 spel. Allt finns i programmet, inget frågas på internet.
- **Ny ordning:** störst framsteg först, räknat i procent av målet.
- **Dina inställningar flyttar med av sig själva:** den första starten gör om dem till en plan som gör samma sak som förut. Den gamla filen ligger kvar bredvid som `config.before-plans.json`. Varje Steam-konto har sin egen tärning.
- **Android och iPhone:** samma block öppnas från appens sida Speltid.

## Dölj enskilda spel i varje lista (3.2.2)

- **Ur sikte:** högerklicka på ett spel och välj ”Dölj spelet”. Det försvinner ur listorna, och i några sekunder tar ett klick tillbaka det. En rad under listan säger hur många spel som är dolda och öppnar en sida där du döljer eller visar många på en gång.
- **Det fortsätter köra:** ett dolt spel idlar ändå och räknas ändå i summorna. Det är skillnaden mot undantagslistan, som stoppar ett spel men fortsätter visa det.
- **Ditt val:** dölj bara på vissa ställen (speltid och prestationer; statistik, rapporter och verktyg; sparfiler, skärmbilder och Workshop; telefon, röst och AI), visa ett dolt spel medan det körs, lämna dolda spel helt i fred, eller ta bort dem ur summorna. Varje Steam-konto har sina egna dolda spel.
- **Android och iPhone:** tryck på ett spel och sedan på ”Dölj spelet”. Sidan *Listor* visar hur många som är dolda och tar tillbaka ett eller alla.

## Så fungerar det

För varje spel startar programmet en liten osynlig hjälpprocess. Hjälparen säger till Steam ”jag är spel 12345” genom Steams eget bibliotek – Steam visar spelet som *igång* och räknar speltid. Det riktiga spelet startas aldrig, ingenting hämtas, spelet behöver inte ens vara installerat.

Som en jacka på en stol på ett kafé: platsen räknas som upptagen, fast ingen äter.

## Vilka spel körs?

Kön innehåller hela ditt bibliotek – köpta spel, gratislicenser, installerade appar/verktyg och AppID du lagt till för hand – **minus**:

- spel som redan har nått **målspeltiden**,
- spel på **undantagslistan** (anti-cheat/multiplayer som standard),
- spel som fortfarande kan **återbetalas** (återbetalningsskydd, se nedan),
- spel som du hoppat över med högerklick.

- **Flikar ovanför speltidslistan:** *Alla*, *Öppna*, *Klara* och *Överhoppade*, var och en med sitt antal spel, precis som i Prestationer och Free Packages.
- **Alltid aktuellt:** ett spel som når sitt mål flyttar av sig självt från *Öppna* till *Klara*. Den valda ordningen stannar, och Speltid och Prestationer minns var sin flik.

## Mål och gränser

| Inställning | Betydelse |
|---|---|
| Målspeltid (`skip_above_hours`) | varje spel körs tills det har så här många timmar (plus ~6 minuter säkerhet) och stannar sedan. `0` = inget mål |
| Timmar per spel (`hours_per_game`) | övre gräns för en körning, `0` = ingen gräns |
| Spel samtidigt (`max_parallel`) | 1–32, standard 30 |
| Ordning (`playtime_order`) | minst timmar kvar först (standard), mest kvar, namn A–Ö / Ö–A, slumpvis |
| Målläge (`target_mode`) | `hours` = ett fast mål, `price` = per spel tills dess **pris per timme** når ett mål (sedan 0.8.3) |

**Pris per timme (0.8.3):** ett spel som kostade 0,49 € körs tills 0,49 € ÷ timmar avrundas till 0,00 € → 98 h. En övre gräns (`price_max_hours`) hindrar dyra spel från att behöva tusentals timmar. Priskällor: normalt Steam-pris, aktuellt pris, lägsta pris någonsin (IsThereAnyDeal, egen kostnadsfri nyckel) eller dina egna priser (högerklicka › *Ange eget pris*, eller CSV-import).

**Kombinerat (1.0.8):** `target_mode` = `combo` idlar spel med pris till målet för pris per timme och allt utan pris (gratisspel, appar, verktyg) till den fasta målspeltiden. Med målspeltid 0 körs bara spel med pris.

**Idla så länge som folk behöver för att spela klart spelet (1.6.4, `target_mode` = `beat`):** varje spel körs tills det har den tid folk behöver för att spela klart det: berättelsen, berättelsen med extrainnehåll eller 100 %. En procentsats, extra timmar och en undre och en övre gräns justerar den. Från IGDB, Twitchs speldatabas, med din egen kostnadsfria nyckel, eller från dig: högerklicka på ett spel eller importera en CSV-fil. Dina egna tider vinner alltid. HowLongToBeat låter inte program läsa sina tider, så högerklicksmenyn öppnar bara dess sökning i webbläsaren.

**Ändra under drift (1.0.8):** alla fyra måltyper (fast speltid, ändlöst med båda värdena 0, pris per timme, kombinerat) kan bytas medan Speltid körs; programmet frågar först och startar sedan bara om de spel vars återstående tid ändras.

## Delade platser (speltid + prestationer) (1.6.6)

Speltid fyller varje plats. När spel med nya prestationer väntar pausar så många speltidsspel som behövs, prestationerna låses upp och platsen lämnas tillbaka. Båda lägena måste köras.

- **Av som standard, allt går att ställa in:** antalet platser, vilket spel som lämnar plats (som standard det längst från sitt mål), från hur många väntande spel, skydd för nästan klara spel, hur snart platsen går tillbaka och en extra gräns för långsamma upplåsningar. Flera prestationsspel samtidigt lånar lika många platser. Pausade spel fortsätter först (`slot_share*` i `config.json`).
- Om spelet som väntar själv idlar använder det sin egen plats.
- Alla 32 platser är upptagna: ett spel du själv startar registrerar ingen speltid. Sänk antalet eller slå på pausen medan du spelar.

### Rätt spel lämnar plats för Prestationer (2.2.7)

- **Ett nästan klart spel väntar inte längre:** medan Speltid lånar ut platser till Prestationer är det nu alltid spelet längst från sitt mål som pausar. Efter en omstart, till exempel för en uppdatering, kunde ett spel med några minuter kvar vänta medan ett med många timmar kvar fortsatte köra. Nu byter de två plats, och det pausade spelet fortsätter först så snart en plats är ledig. Spel du har startat för hand behåller sin plats.
- **Standard för alla:** *Längst från sitt mål* är standard för spelet som lämnar plats, även för nya installationer. Har du valt ett annat spel eller en annan ordning i inställningarna förblir det som det är, och inget byts.

## Spellistor och bara köpta spel (2.0.8)

En spellista rymmer upp till 32 favoriter. En knapp startar dem, och de körs tills du stoppar dem. Steam räknar inte fler än 32 spel samtidigt.

- **Spellistor:** lägg upp till 32 favoritspel i en lista med namn, tryck på en knapp, så körs de tills du stoppar dem. Så många listor du vill; ett högerklick på ett spel lägger det i en.
- **Bara köpta spel:** Speltid tar då bara spel som har ett pris, på Steam eller angett av dig. Gratisspel, titlar utan pris och spel lånade från familjen hålls utanför.
- **Ditt val:** i stället för att köras tills du stoppar dem kan en lista också gå upp till ett antal timmar per spel. Ordning, spel samtidigt och undantagslistan går att ställa in för varje lista. Du kan växla medan spel körs.
- **Vad som körs:** *Hela biblioteket* / *Bara köpta spel* / *Spellistor* → *Redigera spellistor …* → *Starta det här nu*
- **Hur länge:**
  - tills du stoppar det
  - tills varje spel har X h
  - X h per spel, sedan stopp
  - målet från inställningarna
- **Kör även spel från undantagslistan:** Försiktigt: den listan innehåller onlinespel med fuskskydd, till exempel Counter-Strike 2. De hålls utanför om du inte vill ha det annorlunda.

## Gratisspel och köpta spel idlas efter varandra, och du väljer den första listan (3.0.3)

- **Två tabeller, den ena ovanför den andra:** under ”Vad som körs” finns nu ”Gratisspel först, sedan köpta spel” och ”Köpta spel först, sedan gratisspel”. Varje sort har en egen tabell, de blandas aldrig. Den nedre startar först när den övre är igenom. Ordningen du har valt, till exempel närmast målet först, gäller inom varje tabell.
- **Bara en sort:** ”Bara gratisspel” är nytt, bredvid ”Bara köpta spel”.
- **Spela varje spel några minuter:** inget spel förblir ”aldrig spelat”. Vart och ett körs tills det har 5 minuter, sedan startar nästa. Minuterna ställer du in själv (1 till 600) under Inställningar → Speltid, och det fungerar för enbart gratisspel eller köpta spel, eller den ena sorten efter den andra.
- **Listan du vill ha direkt:** Inställningar → Allmänt → ”En vys första lista” avgör vilken flik som är vald när du växlar till Speltid, Prestationer eller Free Packages. Den börjar med ”Alla”, välj ”Öppna” så behöver du aldrig klicka dig dit igen. Varje vy kan skilja sig, och telefonappen följer med.
- **Dina egna regler:** välj var spel utan pris och spel lånade från familjen hör hemma, och om den nedre tabellen får använda platser som den övre lämnar tomma. Gränsen mellan tabellerna går att dra.

## Vad ska jag spela i dag? (2.8.0)

Tärningen väljer något ur ditt eget bibliotek, så att du får spela för en gångs skull i stället för att bara idla. Du bestämmer vad som får komma upp.

- **Tärningen avgör:** den nya knappen på sidan Speltid drar ett till sex spel på måfå och visar bild, egna timmar, genomspelningstid och recensioner. Därifrån spelar eller installerar du, öppnar butikssidan, idlar spelet eller lägger det i en spellista. ”Aldrig mer” håller ett spel utanför för gott.
- **Bara riktigt spelande räknas:** tiden som programmet har idlat dras av. Ett spel med 100 idlade timmar som du aldrig har sett räknas alltså fortfarande som ”aldrig riktigt spelat”.
- **Du riggar tärningen:** nya, påbörjade eller bortglömda spel, ensamma eller tillsammans, genre, genomspelningstid, recensioner, installerat eller inte. Under ”Avancerat” finns vad som kommer upp oftare, hur länge ett förslag inte upprepas, och egna villkor som i samlingsreglerna.
- **Bra att veta:** genomspelningstider kräver din egen kostnadsfria IGDB-nyckel. Spel vars uppgifter saknas är bara med på begäran. Bara idlande som det här programmet har registrerat kan dras av, inte andra verktygs.

## Självförstöringsläge (2.6.6)

- **Hela biblioteket på en gång, på riktigt:** *Speltid → Vad som körs → Självförstöringsläge*, eller den röda knappen på telefonappens första sida. En eldröd varning visar hur många spel det är för dig, och ”Starta” förblir låst i minst 120 sekunder, på datorn och i telefonen. Datorn mäter tiden själv.
- **En logg som överlever kraschen:** Varje rad går direkt till disken: varje spel som startar, plus minne, processor och handtag varje sekund. Efter en krasch visar appen hur länge datorn överlevde, hur många spel som kördes och vilket som var det sista.
- **Skyddsnätet:** Före starten kopierar appen inställningar, listor och databaser. ”Stoppa allt” fungerar alltid, även från telefonen. Läget startar eller fortsätter aldrig av sig självt efter en krasch, en omstart eller en uppdatering, och det låser inte upp några prestationer.
- Det här är ingen simulering. Din speltid kan komma att sparas, men datorn kan frysa eller krascha med en blå skärm. Spara allt och stäng alla andra program INNAN du startar. Steam räknar bevisligen 32 spel samtidigt. Om det räknar fler är obevisat. Spel som du har undantagit, lånat eller fortfarande kan få återbetalda hålls utanför.

### Självförstöringsläge: installerade spel på riktigt, och ingen telefon får starta det (3.0.2)

- **Nu också på riktigt:** under ”Typ av självförstöring” väljer du vad som startar: ”Hela biblioteket idlar” (som förut), ”Alla installerade spel på riktigt” eller ”Båda: installerade på riktigt, resten idlar”. Riktiga spel öppnas med fönster, grafik och ljud. Stoppet stänger dem, med våld om det behövs: framsteg som inte är sparade är borta.
- **Ingen telefon får starta det, inte ens en administratörstelefon:** så är det från början. I stället för den röda varningen visar telefonen en grön sida: ”Puh, vilken tur! Du kan inte starta det här läget på avstånd. Din dator lever vidare.” Bara datorn kan tillåta det, med ”Telefoner får starta det här läget”. Att stoppa fungerar alltid.
- **Om du tillåter det varnar båda:** den röda varningen i telefonen är som den var. Datorn visar den också, med telefonens namn, timern och en knapp ”Desarmera”.
- ”På riktigt” betyder: Steam startar spelet som om du hade klickat på Spela. Program, verktyg och spel som fortfarande behöver en uppdatering hålls utanför, liksom allt som skydden håller borta. Spel som körs via en annan startare kan du behöva stänga själv.

## Du startar själv ett 33:e spel (1.9.9)

- **Du startar själv ett 33:e spel:** Steam räknar högst 32 spel samtidigt. Använder idlandet alla och du startar ett till säger nu en Windows-avisering, telefonappen och loggen till, eftersom ditt eget spel kanske inte får någon speltid.
- **Lämna plats (tillval):** om du vill kliver det idlande spelet längst från sitt mål åt sidan. Det behåller sina timmar och fortsätter så snart du stänger ditt spel. Vilket spel som går, från hur många spel, hur snart och hur ofta du får veta det: allt går att ställa in.
- Steam räknar högst 32 spel samtidigt, så ditt eget spel får kanske ingen speltid. Windows kan hålla tillbaka meddelanden medan ett spel körs i helskärm; då hittar du dem i meddelandecentret.
- ”Pausa medan jag själv spelar ett spel” är på: då pausas alla idlade spel ändå.

### Det stannar vid 32 spel när du själv startar ett (2.1.7)

- **Plats av sig självt:** startar du ett spel medan alla 32 platser är upptagna kliver det idlande spelet längst från sitt mål nu åt sidan av sig självt, oftast inom några sekunder. Ditt spel och de idlande spelen blir tillsammans 32 igen, och listan visar det. När du stänger ditt spel fortsätter det idlande med sina timmar. Är ”Pausa medan jag själv spelar ett spel” på pausar alla idlande spel som förut.
- **Dina inställningar följer med:** hittills sade programmet bara till, om du inte hade ändrat det. Vid den första starten ställs varje installation om till att lämna plats, en gång. Föredrar du bara meddelandet väljer du *Säg bara till* i inställningarna; det valet stannar sedan.
- **Inga 33 efter en uppdatering:** efter en omstart för en uppdatering gav Speltid platsen för ett prestationsspel som ännu kördes till ett annat spel, så 33 kördes ett tag. Spel som fortsätter genom en uppdatering behåller nu sina platser.

## Spel från Steam-familjen (1.6.9)

- **Se vems spel det är:** spel som din Steam-familj lånar ut till dig syns nu i biblioteket med sin ägare. En tabell visar vem som äger, delar och lånar hur mycket, och vilka av dina spel familjen inte kan spela och varför.
- **Att idla lånade spel är av som standard:** ett lånat spel som körs upptar ett exemplar i familjen. När det är påslaget lämnar programmet spel i fred som andra har spelat de senaste 14 dagarna, om inte ett exemplar är ledigt. Dagar, exemplar, spel samtidigt och medlemmar att utelämna går att ställa in, och prestationer har sin egen brytare (`family_*` i `config.json`).
- **Ändrat beteende:** lånade spel som du hade installerat kördes förut med obemärkt. De väntar nu tills du tillåter det. Att starta ett enskilt spel för hand fungerar alltid.
- **Bara läsning:** programmet bjuder inte in någon, tar inte bort någon och godkänner inget. Det behöver Steam-inloggningen, och Steam säger inte vem som spelar just nu. Hittills bara testat med efterbildade svar, inte med en riktig familj.
- Prestationer och speltid räknas på ditt konto, inte på ägarens. Låt flerspelarspel med antifusk vara i fred: en avstängning för fusk drabbar även ägaren.
- Exemplaren räknas: om familjen äger fler exemplar än antalet andra som nyligen spelat är ett ledigt och spelet får köras.

## Medan det körs

- Listan visar varje spel med *timmar nu / mål*, tid kvar och läge (körs, väntar, klart).
- **Automatisk uppdatering** (var 3:e minut som standard) läser in biblioteket igen, så nyinlösta spel kommer med automatiskt.
- **Vänteläge:** när allt är klart väntar körningen på nya spel i stället för att sluta (`watch_for_new_games`).
- **Pausa medan du spelar** (0.7.2): startar du själv ett riktigt spel pausar idlandet och fortsätter efteråt.
- **Spelar på en annan enhet** (1.5.2): Idlandet pausar när ett spel körs på din Steam Deck, laptop eller andra dator och fortsätter två minuter efter att du stängt det. Spel som programmet självt idlar räknas aldrig, fast Steam visar också dem som ”spelar”.
- **Högerklicka** på ett spel: starta bara det här, hoppa över, öppna butikssidan, kopiera AppID, ange ett eget pris.

## Snubbeltråd: bevaka speltiden (1.9.4)

- **Märker det av sig själv:** var 10:e minut frågar appen Steam om sina egna timmar. Den säger till när inget läggs till på två timmar trots att spel körs, när enskilda spel utelämnas, eller när appen och Steam skiljer sig med mer än 3 timmar. Meddelandet går till loggen, datorn och telefonen, och ett ”faran över” följer.
- **Knappt några falsklarm:** Steam rapporterar ofta sent. Därför räknas bara verklig körtid, ett larm kräver flera kontroller i rad, en paus, en sovande dator eller uteblivna svar från Steam börjar om väntan, och appen lär sig hur sen Steam brukar vara.
- **Ditt val:** alla gränser finns i inställningarna under ”Snubbeltråd”. Steam Web API-nyckeln behövs; lånade familjespel går inte att kontrollera.

### Snubbeltråd: hur mycket som saknas, varför, och hur det rättas till (2.8.6)

- **Inget mer ”något är fel”:** snubbeltråden nämner varje spel som är drabbat, med timmarna i appen, timmarna hos Steam, avvikelsen mellan dem och sedan när Steam inte längre räknar. Under står den troliga orsaken, till exempel ett internetavbrott med sina klockslag, på datorn och i telefonen.
- **Reparera med ett tryck:** ”Starta om spelet” avslutar spelet, startar det igen och tar igen den saknade tiden. Med ”Reparera av sig självt” gör appen det ensam, högst två gånger per spel; sedan säger den vad mer som hjälper. Båda går att stänga av, och sidan visar vad som reparerats och om Steam räknar igen.
- **Tidigare larm:** en uppdatering av appen börjar inte längre om hela väntan. För ett spel som redan har avslutats räcker 30 saknade minuter för ett larm i stället för tre timmar. Båda gränserna finns i inställningarna.

## Internetavbrott: kör vidare, jämför efteråt (2.5.1)

- **Håller sig lugn:** När internet försvinner märker appen det i stället för att klaga. Spel och prestationer fortsätter köra, bara Free Packages väntar. En gång i minuten (inställbart, 1–60) tittar den om internet är tillbaka.
- **Kontrollista efteråt:** När datorn är online igen jämför appen med Steam om speltid och prestationer kom fram, och tar igen det som saknas. Den mäter i stället för att lova: Valve dokumenterar att prestationer skickas senare, men säger inget om speltiden.
- **Infotavla i telefonen:** Nästa gång du öppnar telefonappen ligger en tavla över den en gång: hur länge datorn var borta, vad som fortsatte köra och vad som kom fram. Ett meddelande säger till när datorn är tillbaka och hur jämförelsen slutade.
- **Falsklarmet borta:** Under ett avbrott tog appen sin egen testanslutning för ett spel som du hade startat (”Spacewar”) och startade om ett annat spel varje minut.

### Bocka av internetavbrott, slå upp dem senare och se alla IP-adresser (2.8.5)

- **Avbockat betyder borta:** notisen om ett avbrott har en knapp ”Markera som läst”. Därefter försvinner den från översikten, på datorn och i varje telefon. Förut stannade den en hel dag.
- **Avbrottens historik:** datorn skriver upp när internet var borta, hur länge, och om allt kom fram till Steam efteråt. Dator och telefon visar det under ”Internet och IP-adresser”, med antalet, den totala tiden och det längsta. Hur länge det sparas, om korta avbrott räknas och om det skrivs alls bestämmer du (*Inställningar → Cache*).
- **Vilken enhet som har vilken IP:** samma sida listar datorns och telefonernas adresser: hemnätverk, mobilnät, VPN, och adressen som internet ser med dess land. Ett tryck kopierar en. Adressen på internet kommer från Cloudflare; det kan du stänga av.

## Skydd

- **Återbetalningsskydd** (0.6.3): spel som köpts för mindre än 14 dagar sedan **och** spelats mindre än 2 timmar lämnas i fred, så att idlandet aldrig kostar dig rätten till återbetalning.
- **Undantagslista:** spel med anti-cheat startas aldrig.
- Steam tillåter 32 spel samtidigt per konto; programmet går aldrig över det.

## Datorns sömn (2.7.9)

Datorn somnar inte av sig själv medan något körs. När allt är färdigt kan den gå och lägga sig om du vill.

- **Ingen mer slummer:** så länge speltid, prestationer, gratispaket eller samlarkort körs somnar inte datorn av sig själv. Skärmen får ändå släckas, och i samma ögonblick som arbetet slutar får datorn sova som vanligt. På batteri är det här av.
- **En försäljning räknas också (3.2.8):** medan ditt förråd läggs ut på marknaden somnar datorn inte och stänger inte heller av sig.
- **Och sedan släckt, på begäran:** när allt är klart kan datorn gå i strömsparläge, i viloläge eller stängas av. Avstängt från början (*Inställningar → Datorns sömn*), och efter en gång stänger det av sig självt igen om du inte vill ha det varje gång.
- **Inget går förlorat:** först får ingen röra mus och tangentbord på 10 minuter, sedan räknar ett fönster framför allt annat ned från 2 minuter: avbryt, senare eller nu. Inget program tvingas någonsin att stänga; är något osparat frågar Windows och datorn förblir på.
- **Hänsynsfull:** den väntar medan du spelar, medan ett annat program håller datorn vaken (film, hämtning) och, om du vill, under vissa timmar. Körningar du själv har stoppat räknas inte som klara. ”Stoppa allt” i telefonen avbryter det också.
- **Bra att veta:** att stänga locket eller själv välja strömsparläge fungerar alltid. I Linux fungerar avstängning bara i GNOME och KDE, eftersom andra skrivbordsmiljöer inte frågar öppna program först; macOS har inget viloläge.

## Osynlig för vänner (3.2.9)

- Medan spel idlas visar Steam dig som offline för dina vänner. Därefter kommer din gamla status tillbaka. Det ändrar ingenting i din profil: timmarna och de nyligen spelade spelen syns fortfarande där, så som dina sekretessinställningar tillåter.
- **Dold innan det första spelet startar:** din status ändras först, spelen följer. Efter det sista spelet kommer din gamla status tillbaka, även om programmet kraschade eller stängdes däremellan.
- **Avstängt tills du slår på det:** *Inställningar → Osynlig för vänner*. Du väljer osynlig eller offline, statusen efteråt, för vilka lägen och mellan vilka klockslag. En status du själv ändrar får stå kvar.
- ”Som tidigare” fungerar bara om Steam berättar din status för programmet. Gör det inte det döljs ingenting, och loggen säger det. En fast status fungerar alltid.
- **Även i Android och iPhone:** sidorna för speltid och prestationer visar om du är dold, och ”Visa mig nu” eller ”Dölj mig igen” ändrar det för den här omgången. Alla inställningar finns också i telefonen.
- Annars väntar det första spelet högst 12 sekunder och startar även om Steam inte är med på noterna. (*Starta spel först när jag är dold*)

## Betalda priser (3.3.0)

- Läser din egen köphistorik från Steam, så att priset per timme räknas med vad du verkligen betalade. Det behöver webbinloggningen (sessionid och steamLoginSecure). Programmet läser bara: det köper eller återlämnar aldrig något, och listan stannar på den här datorn.
- **Priset per timme räknar äntligen med dina pengar:** välj ”Vad jag verkligen betalade (köphistorik)” som priskälla, så använder målet och statistiken det du betalade på rean i stället för fullpriset. Känner programmet inte igen ett namn säger du en gång vilket spel det är.
- Steam visar bara totalsumman för en kundvagn. Programmet delar upp den och märker sådana priser som en uppskattning (≈).
- **Återbetalningar i sikte:** Steam tar tillbaka ett spel inom 14 dagar och med mindre än 2 timmars speltid. Listan visar sista dagen, och programmet säger till innan den är förbi eller när ett sådant spel har blivit mycket billigare. Du bestämmer och klickar själv i Steam.
- **Även i Android och iPhone:** sidan ”Betalda priser” i biblioteket visar summor, köp och tidsgränser, med sökning och filter. Bara administratörstelefoner ser den om du inte väljer något annat på datorn, och telefonen behåller inget.

## Vad idlandet kostar i el (3.0.9)

- **Ett enkelt belopp i stället för en känsla:** statistiksidan på datorn och sidan *Speltid* i telefonen visar vad idlandet kostar i dag, på 7 dagar, den här månaden, i år och totalt. Timmar som redan är registrerade räknas också. Många spel samtidigt är ändå en enda dator, så dess effekt räknas bara en gång.
- **En uppskattning, och märkt som en:** programmet kan inte mäta elförbrukningen. Det börjar med typiska värden (60 W, 0,373 € per kWh) och säger det tills du anger dina egna. Ändrar du ett värde räknas det förflutna om.
- **Om datorn ändå är på:** då räknas bara de få extra watten för idlandet, alltid eller på de timmar och dagar du väljer. Ett andra pris för nattaxan är möjligt, och 30 valutor.

## En knapp stoppar allt (1.9.7)

- **Stoppa allt:** avslutar allt pågående arbete med ett klick: spel, prestationer, Free Packages, samlarkort, sökningar och hämtningar. Programmet förblir öppet, och automatiska starter vilar tills du själv startar något.
- **Stoppa allt och avsluta:** avslutar allt snyggt, sparar och stänger sedan programmet på riktigt, med allt i bakgrunden. Till skillnad från krysset flyttar det aldrig bara till platsen bredvid klockan.
- **Ditt val:** vad som stoppas, om det frågar först, hur länge automatiska starter vilar och hur lång tid spelen får på sig att stänga. Båda knapparna finns också i menyn till ikonen bredvid klockan.

## 🏆 Rankningsjägare (1.9.5)

- **Total speltid med nedräkning live:** statistiksidan lägger ihop hela bibliotekets timmar, offline, och räknar ned på sekunden till nästa mål: 10 000, 20 000, 50 000 … eller ett var 2 000:e timme, som du vill. Nedräkningen rör sig bara medan spel körs.
- **Din verkliga takt:** programmet mäter hur många timmar som verkligen samlas per dag i stället för att anta 32 spel dygnet runt. Nås ditt speltidsmål före nästa etappmål säger det så. En ranktitel följer med, från ”Nykomling” till ”Klockornas herre”.
- **Din plats på Steam Ladder (2.1.2):** med din egen Steam Ladder-nyckel ser du också din rankning i världen, regionen och landet, och vem du går om härnäst och när. Utan nyckel fungerar allt annat precis likadant. Nyckeln kommer från ditt konto på steamladder.com, sparas krypterad och går ingen annanstans. Av sig självt frågar programmet var 10:e minut (går att ställa in, 3.0.0), oftare bara med knappen, och länkar till steamladder.com bredvid siffrorna.
- **Rankningsjägaren: varje nästa plats, även långt under topp 100 (2.9.2):** Framsteg varje dag: appen minns din plats på Steam Ladder vid varje titt. Bredvid land, region och värld ser du hur många platser du har vunnit sedan dagen innan (eller en vecka, en månad, den allra första titten). De nästa platserna: en tabell visar platserna precis ovanför din, hur många timmar de kräver och ungefär när du är där. Steg, antal rader och jämförelse går att ställa in, ända ned till varje enskild plats. Siffror i stället för namn: Steam Ladder säger bara appen namnen på de 100 bästa. Timmarna för platserna under uppskattas först och följer din verkliga klättring efter ungefär en dag. För att din plats verkligen ska röra sig ber appen Steam Ladder att läsa din profil igen före en titt, högst var 4:e timme; det går att stänga av.
- **En liten fest när din totala speltid når ett mål, på datorn och i telefonen (3.0.7):** 20 000 timmar händer bara en gång: när din totala speltid når ett mål säger datorn och telefonappen till. Varje mål firas exakt en gång, även efter en omstart. Passerade du det upp till 7 dagar före den här uppdateringen tas festen igen. Den är inte i vägen: en liten notis med knappen ”Visa bilden”, inget mer. Den väntar medan du själv spelar, och om natten till morgonen. En bild att dela: dina timmar, dagarna utan paus, datumet och antalet spel, bred, kvadratisk eller på höjden. På datorn sparar eller kopierar du den, i telefonen delar du den. Den stannar på din enhet tills du gör det. Alla uppnådda mål sparas under Uppnådda mål. Dina mål: 20 000 timmar är bara början. Under Inställningar → Rankningsjägare → Fest vid ett mål anger du så många du vill, även med namn, eller firar målen från nedräkningen. Konfetti, tysta timmar, färger och vad som står på bilden går också att ställa in.
- **Fråga Steam Ladder igen med ett tryck, i telefonen och på datorn (3.0.0):** En knapp precis vid siffrorna: ”Fråga Steam Ladder igen” finns i telefonen under Timmar totalt och i datorfönstret under dina platser. Telefonen lämnar det till datorn, nyckeln stannar där. Land, region och värld på en gång: var 10:e minut hämtar datorn alla tre. Du växlar mellan dem vid de nästa platserna, utan en ny fråga. Nya timmar på fasta tider: klockan 0, 4, 8, 12, 16 och 20 ber appen Steam Ladder att läsa din profil igen. Nekar den försöker appen igen varje minut. Den första gången väntar på nästa av de tiderna. Båda intervallen går att ställa in. Gränsen i sikte: längst ned ser du hur många av de 1 000 förfrågningarna i timmen appen har använt, och från när Steam Ladder kan läsa nya timmar. Appen räknar sina egna förfrågningar, eftersom Steam Ladder inte berättar det. Efter ”för många förfrågningar” pausar den i en timme.
- **Ikappräknare för speltidsrankningen i ett spel (3.0.8):** När går du om vem: skriv in andra spelares timmar, flera på en gång om du vill. Appen visar hur lång tid det tar och vilken dag du ligger före: om de slutar, om de fortsätter som förut, och om de kör det dygnet runt. Dina egna timmar finns redan där. En länk i stället för att skriva: klistra in länken till en offentlig Steam-profil, så hämtar datorn timmarna och takten för de senaste två veckorna från Steam självt. För inskrivna timmar räknar appen ut takten så snart du skriver in dem igen en dag senare. Den säger också ”aldrig”: ett spel räknar högst 24 timmar per dag, så ingen som kör det dygnet runt går att komma ikapp. Appen varnar också när din målspeltid skulle stoppa spelet innan dess. Var det finns: högerklicka på ett spel i speltidslistan → ”Kom ikapp i topplistan …”, eller knappen ”Ikappräknare” på statistiksidan. Telefonen visar resultatet på spelets sida. Appen läser inte rankningarna för enskilda spel på steamladder.com; en länk öppnar dem.
- **Rankningsjägaren: platser och timmar i en lista, och sifferkorten överst (3.0.1):** En lista i stället för två: de nästa platserna och målen i timmar står i en lista, sorterade efter timmar. Varje rad visar platsen och timmarna bredvid varandra. För ett mål som 20 000 h ser du också vilken plats det leder till (≈ = uppskattat). Lättare att läsa på tvären: varannan rad är skuggad, och raden under musen framträder. Inställningar → Rankningsjägare → Skugga listan över platser och etappmål erbjuder rader, kolumner, båda eller inget. Överblicken först: korten med titlar, total speltid, kontovärde och prestationer står nu ovanför rankningsjägaren. Det går att stänga av (Visa sifferkorten ovanför rankningsjägaren). Bättre uppskattning: en snabb eller långsam klättring förvränger inte längre platserna nära topp 100, och varje rad använder takten som visas ovanför listan.

### Jämför bara betalspel, timmar i realtid på iPhone (2.4.9)

- **Två summor under varandra:** Rankningsjägaren visar nu en tabell med hela ditt bibliotek och med bara de köpta spelen: timmar, spel, vad som körs, takt och nästa mål. Båda räknar varje sekund.
- **Ett reglage för allt:** Rubriken, nedräkningen och måltabellen växlar mellan *Allt* och *Bara köpta spel*. Om spel som inte längre säljs räknas som köpta bestämmer du.
- **(2.7.3) Ny vy av totalen: ”Steam räknar”.** Den utelämnar spelen som Steam fortfarande lär sig om, på datorn och i telefonapparna, med egen nedräkning och egna mål. Tryck på en rad på telefonen för att byta.
- **(2.7.6) Total speltid med upp till 20 decimaler:** från och med den fjärde delas den upp i timmar, minuter, sekunder, millisekunder och så vidare ner till attosekunder. Den räknar i realtid, på datorn och i telefonapparna.
- **Ärlig om skämtet:** Steam räknar bara minuter, programmet räknar vidare därifrån. Dess klocka slutar vid nanosekunder. De tre stegen under det är ren show, och inställningen säger det.
- **(2.8.4) Nedräkning utan brickor:** tiden till nästa mål skrivs nu som den totala speltiden, på en enda enkel rad: 3 dagar · 21 h · 47 min · 49 s. Hela området är mer kompakt.
- **(2.8.4) Två mål samtidigt:** bredvid nästa mål går en andra nedräkning till ett avlägset, 100 000 timmar om du inte ändrar det (*Inställningar → Rankningsjägare → Ett andra mål bredvid, i timmar*, 0 = av). I ett smalt fönster står de två under varandra.
- **(2.8.4) Totalen i dagar:** under den totala speltiden läser du ”= 730,4 dagar totalt”. Det är samma tid omräknad, inget att lägga till. Om du vill delas den upp i dagar, timmar, minuter och sekunder, eller stängs av (*Räkna om den totala speltiden till dagar under den*).
- **iPhone-appen:** De totala timmarna visar två decimaler och räknar live, med samma reglage för köpta spel.

## Beräknad tid (ETA)

Programmet lär sig hur snabbt det verkligen arbetar och när datorn brukar vara på. Sluttiden är ett riktigt datum. Håll muspekaren över ETA-kortet för att se hur den räknades ut.

**Total tid kvar (alla lägen)** (1.0.7): remsan överst i Översikt slår ihop Free Packages, Prestationer och Speltid. De körs sida vid sida, så totalen är ögonblicket då det långsammaste läget – *flaskhalsen* – är klart, inte summan. Inlösta spel låses upp först och idlas sedan; Prestationer och Speltid delar på Steams 32 platser. När inget körs förhandsvisar den de steg i Free Packages som du kryssat i.
