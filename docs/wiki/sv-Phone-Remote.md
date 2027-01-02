# Telefonfjärrkontroll 📱

Styr datorprogrammet från telefonen – inget moln, inget konto. Telefonen talar direkt med din dator.

## Två sätt

| | Webbsida | Telefonapp |
|---|---|---|
| Installera | ingenting – öppna sidan, *Lägg till på startskärmen* | Android `.apk` / iPhone `.ipa` från releasen |
| Flera datorer | nej | ja |
| Aviseringar i bakgrunden | begränsat | ja |

## Slå på det (dator)

*Inställningar → Telefonfjärrkontroll* (2.8.9)

**1. Slå på**

Se och styr det här programmet från telefonen. Tre steg, sedan är du klar.

**2. Var vill du använda telefonen?**

- **Bara hemma:** Telefon och dator är på samma wifi. Inget mer behöver ställas in.
- **Hemma och på språng:** Hemma går allt fortfarande via ditt wifi. På språng tillkommer din egen kostnadsfria Cloudflare-brevlåda. Du kopplar telefonen bara en gång, och den växlar mellan de två av sig själv.

## Koppla (telefon)

### Bara hemma

1. Telefonen måste vara på samma wifi som den här datorn.  
2. Öppna telefonappen, tryck på ”Lägg till dator” och skanna den här QR-koden. Utan appen: skanna den med kameran och öppna länken i webbläsaren.  
3. Om Windows frågar om brandväggen, klicka på ”Tillåt åtkomst”.  
Det gör du bara en gång per telefon.  

### Hemma och på språng

1. Öppna telefonappen. Det spelar ingen roll var du är, mobildata och VPN går bra.  
2. Tryck på ”Lägg till dator” och skanna den här QR-koden.  
En gång per telefon räcker. Därefter växlar den av sig själv: ditt wifi hemma, din brevlåda på språng.  
Visa inte koden för någon annan, för den släpper in en telefon.  

## Installera appen

- **Android:** hämta `SteamIdleAutomation-vX.Y.Z-Android.apk`, öppna den och tillåt *Installera okända appar* en gång. Uppdateringar installeras över den gamla versionen.
- **iPhone:** hämta `…-iOS-unsigned.ipa` och installera med [Sideloadly](https://sideloadly.io/) och ditt kostnadsfria Apple-ID. Apple låter sådana appar köras i 7 dagar; Sideloadly förnyar dem så länge det körs på datorn.

## Vad du kan göra

Översikt med framsteg och tid kvar; starta/stoppa Speltid, Prestationer och Free Packages; listor med sökning; starta enskilda spel; ändra antalet spel samtidigt; läsa loggen; få aviseringar (mål nått, paket tillagda, körning klar). Prestationer startar först efter en bekräftelse på telefonen.

**Alarm när datorn är borta:** om en dator inte kan nås på 30 minuter (15–240, ställs in per dator) meddelar telefonen dig en gång, och en gång till när den är tillbaka.

## Säkerhet

- **Av som standard.**
- Varje begäran behöver kopplingskoden; 10 felaktiga koder låser den adressen i en minut. *Ny kod* kopplar bort alla telefoner.
- **Krypterat (0.7.7):** HTTPS med ett certifikat som datorn gör själv. QR-koden innehåller dess fingeravtryck, så appen godtar bara *din* dator (pinning) – ingen på samma wifi kan lyssna. Sedan 0.8.2 görs certifikatet med det beprövade biblioteket `cryptography`/OpenSSL.
- **Nytt certifikat:** aldrig / vid varje start (standard) / var X:e dag eller vecka. Kopplade telefoner tar över det av sig själva.
- En webbläsare varnar en gång per certifikat (egengjort) – det är väntat.

## Förblir kopplad (1.2.2)

- Kopplingskod, kopplingslösenord, Steam API-nyckel, IsThereAnyDeal-nyckel och AI-nyckel sparas **krypterade** i `config.json` (Windows DPAPI – bara ditt Windows-konto på den här datorn kan öppna dem). Värden i klartext från äldre versioner krypteras vid första starten. Efter en omstart av appen eller datorn ansluter telefonen helt enkelt igen.
- Telefonappen har sina kopplingar i telefonens säkra lagring (Keystore / nyckelringen).
- **Ny IP-adress?** Appen frågar hemnätverket efter sin dator (med ett ID som görs av kopplingslösenordet) och tar över den nya adressen själv. iPhone: appar som installerats vid sidan av App Store får kanske inte skicka den här sökningen – skriv då in den nya adressen en gång.

## Engångskoder (1.2.2)

- Appen skickar inte längre den fasta koden utan en **8-siffrig engångskod** (TOTP, RFC 6238, HMAC-SHA256) som byts var 30:e sekund och görs av kopplingslösenordet. En kod som någon snappar upp är värdelös en halv minut senare.
- En ny koppling får ett slumpat **lösenord på 128 tecken**. *🔑 Lösenord för engångskoder …* gör ett nytt eller tar ditt eget (16–128 synliga tecken). Byter du det kopplas alla telefoner bort – skanna QR-koden igen.
- Telefonens och datorns klockor får skilja sig lite; appen rättar det själv. Webbsidan använder fortfarande kopplingskoden.

## Appinställningar (1.2.2)

Kugghjulet i appen: **Startskärm** – automatisk (direkt till datorn när bara en visas), alltid översikten, den dator som öppnades senast eller en fast dator. **Visade datorer** – dölj datorer du inte använder; de förblir kopplade.

## Telefonappen: direkt till huvuddatorn (2.2.4)

- **Översikten går att stänga av:** Avstängd öppnas appen alltid med din huvuddator, och pilen högst upp till vänster är borta. Dina andra datorer och ”Lägg till dator” finns då i fliken Inställningar. Du hittar det högst upp i appens inställningar, under *Startskärm*, och huvuddatorn väljs också där.
- **Vägen visas:** Under datorns namn ser du nu hur telefonen är ansluten: hemnätverk, Tailscale eller Cloudflare.

## Telefonappen: ping och ändringslogg (2.2.6)

- **Pingknapp:** På översikten, under korten. Tryck på den, vänta, så visas millisekunderna för hela resan från telefonen till datorn och tillbaka, tillsammans med vägen den tog. Ett tryck på kortet visar de senaste mätningarna, vad som mäts och alternativen.
- **Ändringsloggen i appen:** Tryck på appversionen i inställningarna: varje version, nyast först, på ditt språk, med sökning och märken för versionen i telefonen och på datorn. En kopia stannar i telefonen, så den går också att läsa utan internet.

## Telefonappen: pinghistorik (2.3.3)

- **Varje ping sparas:** Datorn skriver varje mätning i sin cachedatabas, och telefonen hämtar historiken därifrån, för en dag, en vecka eller allt. En ny telefon eller en ominstallerad app visar de gamla mätningarna direkt. På datorn kan du stänga av det eller ställa in hur länge pingar sparas.
- **Två riktningar:** Telefon till dator mäts av telefonen, dator till telefon av datorn. Båda är tur och retur, eftersom en enkel väg skulle kräva två klockor som är överens på millisekunden.

## Telefonappen: loggen som en miniterminal (2.4.8)

- **Läser in som i en hackerfilm:** Öppna *Logg*, så rusar datorns riktiga logg förbi rad för rad. Varje statusrad är uppmätt: vägen till datorn, krypteringen, hur snabbt datorn svarade, och hur många av raderna som är på plats, som tal och i procent.
- **Förblir live:** Nya rader dyker upp längst ned av sig själva. Rulla upp för att läsa i lugn och ro, och ett tryck tar dig tillbaka till den nyaste raden. Hela loggen går att kopiera. Efter en omstart av programmet visar datorn också de sista raderna från tiden innan.
- **Inget ”tom” av misstag längre:** Sidan sade ”Loggen är tom” även medan den ännu lästes in eller datorn inte svarade. Nu säger den vad som pågår och varför. På iPhone fyller bakgrunden också hela bredden igen.
- **Allt går att ställa in:** Hastighet (eller ingen show alls), en gång per besök eller varje gång, grönt, bärnsten, vitt eller appens färg, antal rader, teckenstorlek och radbrytning.

### Loggen i telefonen är live och så lång du vill (2.7.4)

- **I realtid:** en ny rad står i telefonen i samma ögonblick som datorn skriver den, även på språng via din Cloudflare-brevlåda. Hittills kom hela packar med rader med några sekunders mellanrum.
- **Så många rader du vill:** välj 100, 200, 500, 1000, 2000, 5000 eller allt i loggfilen, direkt högst upp på loggsidan. Allt rusar förbi, och även en jättestor fil är snabbt på skärmen.
- **Hela loggfilen:** telefonen visar nu det som datorn skriver i sin loggfil, inte bara raderna i programfönstret. Du kan växla tillbaka, och du kan välja live, var 3:e, 5:e eller 15:e sekund, eller bara för hand.
- **Vad det kräver:** dator och telefonapp från den här versionen. Med en äldre dator letar sidan efter nya rader var 3:e sekund.

### Loggen bryts inte längre av under inläsningen (2.8.3)

- **Allt kommer verkligen fram:** med ”Alla” kunde loggen stanna efter några tusen rader, eftersom ett enda förlorat svar avslutade hela inläsningen. På mobildata, via en VPN eller din Cloudflare-brevlåda händer det lätt. Nu frågar appen igen av sig själv och fortsätter på exakt samma rad, utan att något saknas eller kommer dubbelt.
- **Den anpassar sig efter linjen:** bitarna växer på en snabb anslutning och krymper på en dålig. Är anslutningen borta längre stannar allt som redan lästs in, och loggen fortsätter av sig själv så snart den är tillbaka, eller med ”Fortsätt läsa in”. Bara telefonappen behöver vara ny för det här.

## Säg åt datorn vad den ska göra: röstkommandon i telefonappen (3.1.1)

- **Säg det eller skriv det:** en mikrofonknapp på översikten öppnar sidan. ”Starta Portal 2”, ”Stoppa allt” och ”12 spel samtidigt” fungerar, och datorn hittar spelet även om namnet bara uppfattades till hälften.
- **Visas först, körs sedan:** du ser vad som hördes och vad datorn skulle göra, och först ditt tryck kör det. Om du vill körs det efter 3 sekunder eller frågar bara vid osäkerhet. Att låsa upp prestationer kräver alltid ett eget tryck.
- **Ingen ny tjänst, inga kostnader:** telefonens taligenkänning lyssnar, din dator förstår meningen, på 38 språk. Android-appen får ingen åtkomst till mikrofonen; iPhonen frågar en gång.
- **iPhone: även med Siri och Genvägar:** ”Kommando till GAMING-PC” frågar efter meningen, upprepar vad den förstod och gör det sedan.

## Android-appen: byggd på nytt från grunden i Pixel-utseende (2.5.0)

- **Googles egna byggklossar:** Android-appen använder nu Googles nyaste formspråk, Material 3 Expressive: färgerna från din bakgrundsbild, stora siffror, rörliga förloppsvågor och riktiga spelomslag. Den ser ut och rör sig som apparna på en Pixel-telefon.
- **Allt finns kvar:** Varje sida, meddelande och inställning följde med, plus de totala timmarna live med två decimaler och en ruta för snabbinställningarna. Hämtningen krymper från 58 MB till under 4 MB.
- **Koppla en gång till:** Installera den över den gamla appen och skanna datorns QR-kod igen. Appen påminner dig. På datorn ändras inget. Android 17 frågar också om appen får tala med enheter i ditt hemnätverk.
- **Två riktiga appar:** Båda telefonapparna är nu skrivna i sin telefons eget språk, den gemensamma Flutter-koden är borta. Den extra iPhone-filen för iOS äldre än 17 slutar därför med v2.4.9.

## Årsöversikten finns nu även i telefonen (2.7.7)

- **Datorns personalakt att svepa igenom:** omslag, stämpelkort, skift, uppgifter, utmärkelser och arbetsintyg, med samma siffror som i datorappen. Stämpeln dunkar ned här också, och det känns.
- **Med Steam Replay:** Steams egna siffror står bredvid din dators. Datorn frågar Steam, så inloggningen stannar på datorn.
- **Var det finns:** på sidan ”Bibliotek” året runt, och kring nyår direkt på telefonappens första sida. Du kan också se tillbaka på tidigare år.
- **Dina val på datorn gäller här:** dolda namn, det sakliga intyget och sidan med Steam Replay tas över. Dator och telefonapp behöver den här versionen eller en nyare.

## Informationstavla efter ett internetavbrott (2.5.1)

- **Infotavla i telefonen:** Nästa gång du öppnar telefonappen ligger en tavla över den en gång: hur länge datorn var borta, vad som fortsatte köra och vad som kom fram. Ett meddelande säger till när datorn är tillbaka och hur jämförelsen slutade.

### Bocka av internetavbrott, slå upp dem senare och se alla IP-adresser (2.8.5)

- **Avbockat betyder borta:** notisen om ett avbrott har en knapp ”Markera som läst”. Därefter försvinner den från översikten, på datorn och i varje telefon. Förut stannade den en hel dag.
- **Avbrottens historik:** datorn skriver upp när internet var borta, hur länge, och om allt kom fram till Steam efteråt. Dator och telefon visar det under ”Internet och IP-adresser”, med antalet, den totala tiden och det längsta. Hur länge det sparas, om korta avbrott räknas och om det skrivs alls bestämmer du (*Inställningar → Cache*).
- **Vilken enhet som har vilken IP:** samma sida listar datorns och telefonernas adresser: hemnätverk, mobilnät, VPN, och adressen som internet ser med dess land. Ett tryck kopierar en. Adressen på internet kommer från Cloudflare; det kan du stänga av.
- **Cloudflare förblir Cloudflare:** telefonappen sade ibland ”hemnätverk” fast den var ansluten via Cloudflare. Den tog ”inte känt än” för ”hemma”. Nu visar den vägen som det senaste svaret verkligen tog, och ingenting så länge det inte fanns något.

### Snubbeltråd: hur mycket som saknas, varför, och hur det rättas till (2.8.6)

- **Inget mer ”något är fel”:** snubbeltråden nämner varje spel som är drabbat, med timmarna i appen, timmarna hos Steam, avvikelsen mellan dem och sedan när Steam inte längre räknar. Under står den troliga orsaken, till exempel ett internetavbrott med sina klockslag, på datorn och i telefonen.
- **Reparera med ett tryck:** ”Starta om spelet” avslutar spelet, startar det igen och tar igen den saknade tiden. Med ”Reparera av sig självt” gör appen det ensam, högst två gånger per spel; sedan säger den vad mer som hjälper. Båda går att stänga av, och sidan visar vad som reparerats och om Steam räknar igen.
- **Tidigare larm:** en uppdatering av appen börjar inte längre om hela väntan. För ett spel som redan har avslutats räcker 30 saknade minuter för ett larm i stället för tre timmar. Båda gränserna finns i inställningarna.

## Android-appen uppdaterar sig själv (2.5.2)

- **Uppdaterar av sig själv (Android):** Appen letar efter en ny version på GitHub, hämtar den och installerar den. Tillåt den en gång att installera appar; från Android 12 frågar den sedan inte mer. Äldre telefoner visar Androids fråga varje gång. Knappen för att göra det direkt finns överst i ”Vad är nytt”.
- **Som du vill ha det:** Installera av sig självt, hämta och fråga, säg bara till eller av. Under ”Avancerat”: hur ofta den letar, bara på wifi, när den får installera, bara under laddning.
- **Kontrollerad innan den installeras:** Appen jämför filens kontrollsumma med GitHubs och dess signatur med sin egen. En fil som inte stämmer raderas.
- **iPhone:** Apple låter inte en app som installerats från en dator ersätta sig själv. Appen säger till när det finns en ny version och leder till filen.

## Android-appen: tillbaka till en äldre version, och ett nytt namn (2.7.5)

- **Tillbaka till en äldre version:** öppna en äldre version i Android-appens ändringslogg och tryck på ”Nedgradera till …”. En varning säger vad som kan gå fel och vad du förlorar. ”Fortsätt” förblir låst i 10 sekunder. Appen kontrollerar filen från GitHub innan den använder den.
- **Från v2.7.5 stannar allt:** de versionerna ersätter varandra åt båda hållen, med dina kopplade datorer, inställningar och meddelanden. Appen skriver först upp dina inställningar och fyller i det som den gamla versionen tappade när du kommer tillbaka.
- **Äldre än v2.7.5:** Android tillåter det bara efter en avinstallation, och den raderar de kopplade datorerna, inställningarna och meddelandena i telefonen. Appen lägger den kontrollerade filen i ”Nedladdningar” och visar de tre återstående stegen. På datorn ändras inget.
- **Automatiska uppdateringar efteråt:** som standard säger appen då bara till om nya versioner, så den klättrar inte upp igen av sig själv. Du väljer det under *Appinställningar → Appuppdateringar → Avancerat*.
- **Nytt namn:** telefonappen heter nu *SIA: Remote Control* i Android och på iPhone, kort *SIA Remote* under ikonen. SIA står för Steam Idle Automation. Dina kopplade datorer stannar. Vägen tillbaka finns inte på iPhone, eftersom Apple inte tillåter den.

## Android: en widget för startskärmen (3.1.0)

- **Din dator på startskärmen:** widgeten visar framsteg, tid kvar och spelen som körs med sina omslag, som fylls med färg ju närmare målet de kommer. Den anpassar sig efter sin storlek, från en smal remsa till en hel lista. Ett tryck öppnar den passande sidan eller spelet, en knapp frågar igen, en annan startar eller stoppar. Widgeten kan bara stoppa prestationer, eftersom appen frågar innan den låser upp några.
- **Varje widget med egna inställningar:** vilken dator, speltid, prestationer, Free Packages eller allt i en överblick, ljus eller mörk, genomskinlighet, textstorlek, antal spel och deras ordning och mycket mer. Lägg till den i appens inställningar eller genom att hålla på en ledig plats på startskärmen; från Android 12 håller du på widgeten för att ändra den.
- **Skonsam mot batteriet, även hemifrån:** den frågar var 30:e minut (inställbart, eller bara vid tryck), pausar vid lågt batteri och fungerar också via din Cloudflare-brevlåda. Medan appen eller ”Meddela direkt” är på lyssnar den helt enkelt med. Går datorn inte att nå stannar de senaste siffrorna med sitt klockslag. I demon visar den bara den påhittade datorn.
- **Android: ”Visa spelbilder” går att stänga av:** då hämtar varken appen eller widgeten bilder från Steam. Integritetspolicyn lovade redan det här reglaget, men hittills hade bara iPhone-appen det.

## iPhone: widgeten hinner i kapp Android (3.1.3)

- **Stor version, tid kvar och knappar:** widgeten finns nu också i stort format, och extra stort på iPad, med en lista över spelen som körs vars omslag fylls med färg. Den visar tiden kvar. En knapp frågar igen, en annan startar eller stoppar, båda utan att öppna appen. Prestationer går bara att stoppa där, eftersom appen frågar innan den låser upp några.
- **Varje widget med egna inställningar:** håll på den och välj ”Redigera widget”. Vilken dator, vilket område eller allt i en överblick, ljus eller mörk, färg, textstorlek, antal spel och deras ordning, hur ofta den frågar och mycket mer.
- **Den frågar datorn av sig själv:** var 30:e minut om du inte väljer något annat, även via din Cloudflare-brevlåda. I strömsparläge pausar den. Går datorn inte att nå stannar de senaste siffrorna med sitt klockslag.
- **En tom widget säger varför:** ett tryck leder till en ny sida i appen med orsaken, instruktioner och en förhandsvisning. iPhone-filen namnger nu lådan som app och widgetar delar, så att AltStore och SideStore kan ställa in den. Med Sideloadly och ett kostnadsfritt Apple-ID förblir widgeten troligen ändå tom.

## Telefoninställningarna i ny ordning, från början likadana överallt (3.1.5)

- **Alla datorns inställningar på ett ställe:** allra längst ned på datorns sida i telefonappen finns nu posten ”Alla datorns inställningar”. Den innehåller även datorns sida för utseendet, och många knappar fungerar därifrån också, till exempel en ny kontroll eller ett testmeddelande. Det som bara går på datorn, som att ange nycklar, logga in och radera, nämns där vid namn i stället för att bara saknas.
- **Samma inställningar överallt, på från början:** precis ovanför väljer du om och vad som delas. Din dator och dess telefoner är nu överens av sig själva. Telefonen säger det en gång, och ett tryck ångrar det och tar tillbaka dess egna inställningar. Den som sagt nej tidigare lämnas i fred.
- **Nytt reglage på datorn:** ”Ta med telefoner i synkningen” i telefonfjärrkontrollens inställningar, på från början. Telefoner som inte får ändra inställningar utelämnas.
- **Delas fortfarande aldrig:** utseende, färger och allt hemligt. Det som en telefon kan låsa ut sig själv med ändras fortfarande bara på datorn.

## Android- och iPhone-apparna på lika villkor (3.1.4)

- **Android, utan att öppna appen:** framstegen live går att begränsa till speltid, prestationer eller gratispaket, stoppar allt med en knapp och visar en nedräkning till nästa spel som blir klart. Håller du på appikonen erbjuder den status, speltid, gratispaket och stopp.
- **Android, i appen:** starta och stoppa ett spel direkt från listan, dela dess butikssida, filtrera dess prestationer och se när du låste upp dem. Nya inställningar: hur ofta siffrorna uppdateras, en fråga före stopp, vibration och en dold förhandsvisning i appväxlaren (Android 13 och senare).
- **iPhone:** listor läses in vidare av sig själva när du når slutet. Blockerar iOS kameran eller aviseringarna säger appen nu det och leder till rätt inställning i stället för att visa en svart bild eller ingenting.
- **I takt:** de här inställningarna reser nu mellan Android och iPhone, inklusive vilka timmar rankningen räknar. Färger och utseende är fortfarande skilda på varje enhet. Det som bara ett system tillåter stannar där, till exempel att Android-appen uppdaterar sig själv.

## En Spara-knapp i stället för att ändra allt direkt (3.1.6)

- **Spara-knapp:** inställningar som bygger om körlistan (minuter per spel, mål, ordning, undantag med mera) väntar nu tills du trycker på ”Spara”. När du sparar stoppas alla spel som körs och startas igen med de nya inställningarna. Tiden de kördes räknas.
- **Android och iPhone:** samma inställningar har samma knapp där. Flera ändringar går till datorn tillsammans.

## Jämför prestationer (3.2.6)

- **Även i Android och iPhone:** ”Jämför prestationer” på appens statistiksida och på varje spels sida: rankningen, en vän och varje prestation i ett spel med datum. Du bestämmer på datorn vilka telefoner som får se det (`remote_friend_achievements`): som för timmarna, alla, de med ”Styra”, bara administratörstelefoner eller inga. Det är krypterat på vägen, och telefonen sparar inget av det.

## Hela telefonappen i realtid (3.7.1)

- **Det som händer på datorn syns direkt i telefonen:** varje sida som visar något från din dator följer med av sig själv, upp till en gång i sekunden. Det gäller översikten, listorna, statistiken, hämtningarna och alla andra. Hittills frågade varje sida om igen med några sekunders mellanrum.
- **Bara det som har ändrats reser:** datorn väntar tills något är annorlunda och skickar då bara den delen. Medan inget händer skickas nästan inget.
- **Kostnadsfritt även på språng:** via din Cloudflare-brevlåda håller appen nu en linje öppen medan du tittar på den. Cloudflare räknar tjugo meddelanden på den som en förfrågan. Datorn räknar också med: efter många timmar på en dag skickar den mer sällan, var 5:e och senare var 30:e sekund, så att den kostnadsfria gränsen räcker.
- **Ställ in din brevlåda en gång till:** den öppna linjen behöver dess nya version. Datorn säger till, det tar några klick, och ingen telefon behöver kopplas om. Till dess frågar appen med några sekunders mellanrum på språng, som förut.
- **Android och iPhone:** båda apparna klarar det. I appens inställningar erbjuder ”Uppdatera i realtid” valen ”Alltid”, ”Bara på den direkta vägen” och ”Av”. Det har inte provats på en riktig iPhone än.

## En spelkväll med dina Steam-vänner (3.6.7)

- **I Android och iPhone:** samma grupper, filter och lottdragning, även i demon. Du bestämmer på datorn vilka telefoner som får se det (`remote_night`): som för timmarna, alla, de med ”Styra”, bara administratörstelefoner eller inga. Namnen reser krypterat, och telefonen sparar inget av det.
- Dina vänners namn och vilka spel de har går då från den här datorn till telefonen, alltid via den krypterade linjen. Steam visar ändå båda för alla, och telefonen sparar inget av det.

## Jämför speltiden med vänner även i telefonen (3.2.1)

- **Android och iPhone:** jämförelsen med dina Steam-vänner öppnas nu från appens statistiksida: din plats, vem som ligger strax över och under dig, alla i ordning, och varje spel bredvid den vän som spelat det mest. Alla timmar eller de senaste två veckorna, med sökning.
- **En vän:** tryck på ett namn för att se varje spel ni båda äger sida vid sida, alla eller bara dem där en av er leder. ”Läs igen” frågar Steam på nytt, via datorn.
- **Namnen stannar i dina händer:** de går bara till kopplade telefoner och bara via den krypterade linjen, och telefonen sparar inget av det. Vilka telefoner som får se dem ställs in på datorn: alla, de med ”Styra”, bara administratörstelefoner eller inga (`remote_friends`).

## Båda tiderna i telefonen: för spelen du har nu, och med alla gratispaket (3.7.2)

- **Halvtid, ärligt redovisad:** medan Free Packages körs visar sidan Speltid i telefonen två tider, var och en med sin procentsats, i Android och iPhone likadant: tills spelen du har nu är klara, och tills allt är klart som Free Packages fortfarande för med sig. Under står hur många paket som återstår och när allt bör vara färdigt. Webbläsarsidan visar det också.
- **En uppskattning för alla:** datorappen, telefonerna och webbläsarsidan räknar nu med samma siffror. Hittills visste telefonerna inte att Free Packages hela tiden lägger till spel, eller att prestationer tar platser från speltiden.

## Steam-inloggning med telefonen fungerar igen, med en varning innan den går ut (3.7.3)

- **Steam vill se det med egna ögon:** Steam-appen godtar inte längre en inloggningslänk som en annan app öppnar, den insisterar på att skanna. Därför visar datorn nu QR-koden stor framför allt annat, och telefonappen leder till Steams skanner, i Android och iPhone likadant. Finns Steam-appen på en andra enhet kan telefonen visa koden själv.
- **Varnad innan det blir mörkt:** om inloggningen inte längre kan förnya sig, till exempel efter ett nytt Windows, säger datorn och telefonen till medan den fortfarande fungerar, med timmarna som återstår. Hittills slutade den helt enkelt en dag senare. Båda går att stänga av.

## Speltiden byggs av block, på en egen sida (3.1.7)

- **Block i stället för en lång lista med inställningar:** vad som körs, hur länge och i vilken ordning ställs nu in på själva sidan Speltid. En plan består av block som körs efter varandra, till exempel: först köpta spel upp till 36 till 384 timmar, sedan varje gratisspel upp till 10 timmar. Du kan ha flera planer och växla mellan dem.
- **Android och iPhone:** samma block öppnas från appens sida Speltid.

## Kortvakt (3.3.1)

- **Även i Android och iPhone:** sidan för samlarkort säger när datorn senast tittade, när den tittar igen och varför den väntar. Alla inställningar finns där också.

## Bevaka och spara dina Workshop-moddar (3.5.9)

- **I Android och iPhone:** samma lista med sökning och filter, även i demon. Du kan starta en ny titt eller en kopiering därifrån; filerna stannar alltid på datorn, och mappar skickas aldrig.
- Telefoner ser moddarna med läge och storlek, aldrig en mapp på den här datorn. Kopior hamnar alltid på datorn. Dolda spel förblir dolda.

## Program som startar och slutar med dina spel (3.5.8)

- **I Android och iPhone:** du ser vilka program som är öppna och vad som hände senast, även i demon, och kan slå på eller av vart och ett. En telefon kan varken lägga till eller starta ett program, och den ser aldrig en fil eller mapp.
- Telefonen ser programmens namn, om de är öppna och vad som hände senast, aldrig en fil eller mapp. Telefoner som får styra kan slå på eller av ett program. De kan varken lägga till eller starta något.

## Dina spel från andra butiker, jämförda med Steam (3.5.6)

- **I Android och iPhone:** samma lista med sökning och filter, även i demon. Mappar skickas aldrig, dolda spel hålls utanför, och du bestämmer vilka telefoner som får se den.
- Telefonen får namnen, butikerna, om ett spel är installerat, dina timmar och träffen mot Steam. Den får aldrig en mapp. Dolda spel hålls utanför.

## Egna anteckningar, betyg och lägen för varje spel (3.5.5)

- **I Android och iPhone:** läs, skriv, betygsätt och fäst från soffan, även i demon. Har anteckningen ändrats på datorn under tiden skrivs inget över; du får veta det i stället. Telefonen behåller ingen kopia, och du bestämmer vilka telefoner som får se anteckningarna.
- Telefonen får allt du har skrivit, dina betyg, lägena och dina timmar, alltid krypterat. Den sparar inget av det. Telefoner som får styra kan också skriva. Dolda spel utelämnas.

## Se sparfilerna i ditt Steam Cloud och kopiera dem till datorn (3.5.3)

- **I Android och iPhone:** samma lista med sökning och filter, även i demon, och en knapp som får datorn att kopiera ett spel eller alla. Kopiorna hamnar alltid på datorn, och telefonen ser inga filnamn.
- Telefoner ser spelen med antalet filer och deras storlek, aldrig filnamn eller innehåll. Kopiorna hamnar alltid på datorn. Dolda spel hålls utanför.

## Hur många som spelar dina spel just nu (3.5.2)

- **I Android och iPhone:** samma lista med sökning och filter, även i demon. Dolda spel hålls utanför.
- Telefonen får namnen på dina spel, hur många som spelar dem och dina egna timmar. Dolda spel utelämnas.

## Se, ändra och få tillbaka startalternativen för alla dina spel (3.5.0)

- **I Android och iPhone, bara för läsning:** ett startalternativ kan starta vilket program som helst, så ingen telefon kan ändra något. Lösenord och nycklar i dem täcks över innan datorn skickar dem.
- Bara för läsning: startalternativ kan starta vilket program som helst, så de ändras bara på datorn. Lösenord och nycklar i dem svärtas över, dolda spel utelämnas.

## Se vilka DLC dina spel saknar och vad de kostar (3.4.9)

- **Även i Android och iPhone:** sidan ”DLC till dina spel” i biblioteket visar samma listor. Telefonen sparar inget av det.
- Telefonen får namn och priser på de DLC som saknas och hur många DLC du har till varje spel. Dolda spel hålls utanför.

## Se vilka av dina spel som inte längre går att köpa (3.4.7)

- **Även i Android och iPhone:** sidan ”Inte längre till salu” i biblioteket visar samma lista. Telefonen sparar inget av den.
- Telefonen får namnen på de här spelen, sedan när de är borta och dina timmar i dem, på begäran även dem på din önskelista. Dolda spel utelämnas.

## Steams hämtningar i en överblick (3.4.6)

- **Även i Android och iPhone:** sidan ”Steam-hämtningar” i biblioteket visar samma sak. En telefon som får styra kan låta idlandet lämna plats eller fortsätta. Telefonen sparar inget av det.
- Telefonen får namn och storlek på det som Steam hämtar och har hämtat, hastigheten och om idlandet lämnar plats. Inga mappar. En telefon som får styra kan låta idlandet lämna plats eller fortsätta.

## Beta av din skamhög (3.4.4)

- **Även i Android och iPhone:** sidan ”Skamhögen” i biblioteket visar samma listor. En telefon som får styra kan också ställa in ett spels läge. Telefonen sparar inget av det.
- Telefonen får namnen på dina spel med deras läge, dina egna timmar, genomspelningstiden och när du senast verkligen spelade. Den kan också ange ett spels läge.

## Ett troféskåp med dina mest sällsynta prestationer (3.4.3)

- **Även i Android och iPhone:** sidan ”Troféskåp” i biblioteket visar samma listor och reglaget. Telefonen sparar inget av det.
- Telefonen får namnen på dina mest sällsynta prestationer med deras spel, poängen och summorna. Dolda spel hålls utanför.

## En dagbok över vad du verkligen har spelat (3.4.1)

- **Även i Android och iPhone:** sidan ”Speldagbok” i biblioteket visar samma listor. Telefonen behåller inget av det och kan inte radera något.
- Telefonen får veta när du spelade vilket spel och hur länge, samt de riktiga timmarna i ditt bibliotek. Ingenting kan ändras eller raderas från telefonen.

## Vilka spel som kan tas bort när en enhet är full (3.4.0)

- **Även i Android och iPhone:** sidan ”Frigör utrymme” i biblioteket visar varje enhet och samma lista. Telefoner som får styra datorn kan skydda ett spel. Inget går att avinstallera från telefonen.
- Telefonen får varje enhets korta namn, dess lediga utrymme och för varje spel namn, storlek, egna timmar, senaste spelande och säkerhetskopians ålder. Inga mappar. Inget kan avinstalleras från telefonen.

## Skärmbilder kopieras till din egen mapp av sig själva (3.3.8)

- **Även i Android och iPhone:** sidan ”Skärmbilder” i biblioteket visar hur många bilder varje spel har och hur många som har en kopia. Telefoner som får styra datorn kan låta nya kopieras. Små förhandsvisningar i telefonen är avstängda tills du tillåter dem på datorn, eftersom skärmbilder kan visa chattar eller namn.
- Bara spelens namn, antal, datum och storlekar går till de telefonerna. En telefon som får styra kan även låta kopiera nya bilder.
- Av tills du slår på det, eftersom skärmbilder kan visa chattar eller namn. Bara Steams lilla förhandsbild skickas, ungefär 200 pixlar bred, via den krypterade linjen, och bara när du öppnar ett spel i appen. Telefonen sparar den inte.

## Steam-kontrollen märker när Steam ändrar något (3.3.7)

- **Även i Android och iPhone:** sidan ”Steam-kontroll” i biblioteket visar varje rad, med det som behöver en titt först. Telefoner som får styra datorn kan starta en kontroll. På datorn väljer du vilka telefoner som ser den.
- Sidan visar bara vilka svar som är som väntat, aldrig vad som står i dem.

## Din Steam-nivå och den billigaste vägen uppåt (3.3.5)

- **Även i Android och iPhone:** sidan ”Steam-nivå” i biblioteket visar nivå, mål och lista. Telefoner som får styra datorn kan låta den fråga Steam igen och leta efter billigare set. På datorn väljer du vilka telefoner som ser den.
- Din nivå, dina XP och den billigaste vägens märken går till de telefonerna. En telefon som får styra kan även låta datorn fråga Steam igen.

## Sparfiler säkerhetskopieras av sig själva (3.3.4)

- **Även i Android och iPhone:** sidan ”Sparfiler” i biblioteket visar vilka spel som har säkerhetskopior, från när och hur stora. Telefoner som får styra datorn kan starta en säkerhetskopia där. Ingen fil hamnar någonsin i telefonen, och säkerhetskopior läggs tillbaka bara på datorn.
- Bara spelens namn och säkerhetskopiornas datum och storlek går till de telefonerna, aldrig en fil. En telefon som får styra kan även starta en säkerhetskopiering.

## Önskepriser för din önskelista (3.3.3)

- **Även i Android och iPhone:** sidan ”Önskelista och realarm” i biblioteket visar priser, lägsta priser och när ett erbjudande slutar, med sökning och filter. Telefoner som får styra datorn kan ange önskepriser där. På datorn väljer du vilka telefoner som ser listan, och telefonen behåller inget.
- Listan, dess priser och dina önskningar går då från den här datorn till de telefonerna, bara via den krypterade linjen. Att ändra en önskning kräver en telefon som får styra.

## Köp kort som saknas (3.2.7)

- **Även i Android och iPhone:** ”Köp kort som saknas” i statistiken och på sidan för samlarkorten. Datorn räknar, telefonen öppnar Steams sida i sin webbläsare, där du måste vara inloggad.
- Kontrollera priserna hos Steam och tryck på knappen där. Steam lägger köporder och behöver tillräckligt med pengar i din Steam-plånbok. Kort du köper kan inte säljas eller bytas på en vecka. Köporder som fortfarande är öppna räknas inte med här.
- **Alla, inte bara de tio första:** datorn läser nu steg för steg priserna för alla set som passar, oavsett om telefonen är öppen. Den frågar tillräckligt långsamt för Steam, så en lång lista tar några timmar. Efter en omstart fortsätter den där den slutade. (3.9.8)
- **Ett gammalt pris syns kvar, med datum:** tidigare försvann det efter sex timmar och blev ”priset okänt” igen. Korgen fylls fortfarande aldrig efter gamla priser; datorn frågar Steam igen först. (3.9.8)
- **Du ser hur långt den har kommit:** dator och telefon visar till exempel ”120 av 507” och säger varför ett pris fortfarande saknas. (3.9.8)
- **Först det som är påbörjat:** listan visar nu bara vad nästa märke i varje set saknar, så 22 kort per set blir en handfull. Uträkningen upp till vald märkesnivå är ett tryck bort. (4.0.1)
- **Sortera som du vill:** minst antal saknade kort, billigast, mest spelat eller efter namn, nu även i telefonen. (4.0.1)
- **Vad det ger:** sidan säger hur många märken, och ungefär hur mycket pengar, nästa Steam-nivå kräver och hur många XP alla öppna set ger tillsammans. Kompletta set och kort som fortfarande kan falla gratis räknas för sig. (4.0.1)

## Osynlig för vänner (3.2.9)

- **Även i Android och iPhone:** sidorna för speltid och prestationer visar om du är dold, och ”Visa mig nu” eller ”Dölj mig igen” ändrar det för den här omgången. Alla inställningar finns också i telefonen.
- Medan spel idlas visar Steam dig som offline för dina vänner. Därefter kommer din gamla status tillbaka. Det ändrar ingenting i din profil: timmarna och de nyligen spelade spelen syns fortfarande där, så som dina sekretessinställningar tillåter.

## Betalda priser (3.3.0)

- **Även i Android och iPhone:** sidan ”Betalda priser” i biblioteket visar summor, köp och tidsgränser, med sökning och filter. Bara administratörstelefoner ser den om du inte väljer något annat på datorn, och telefonen behåller inget.
- Vad du köpte och vad det kostade går då från den här datorn till de telefonerna, bara via den krypterade linjen. Inga betalningsuppgifter läses eller skickas.

## Sälj hela förrådet i din egen takt (3.2.5)

- **Android och iPhone:** medan datorn säljer visar startsidan samma sak med paus, stopp och takt. Telefonen startar aldrig en försäljning och bekräftar aldrig en.
- **Så att Steam Guard hinner med:** om du vill, ta en längre paus efter ett antal föremål, vänta medan för många annonser ännu är obekräftade, och välj ordningen (som i listan, dyrast eller billigast först, spel för spel). Bekräftandet sköter du själv, i Steam-appen.

## Dölj enskilda spel i varje lista (3.2.2)

- **Android och iPhone:** tryck på ett spel och sedan på ”Dölj spelet”. Sidan *Listor* visar hur många som är dolda och tar tillbaka ett eller alla.
- **Det fortsätter köra:** ett dolt spel idlar ändå och räknas ändå i summorna. Det är skillnaden mot undantagslistan, som stoppar ett spel men fortsätter visa det.

## Android-appen: prova den utan dator (2.9.0)

- **Demo:** *Prova demon* på den tomma startsidan (eller längst ned i appens inställningar) öppnar en påhittad dator med påhittade spel. Varje sida går att öppna och använda, inget skickas. iPhone-appen har haft det ett tag.
- **Vad appen gör, på ett ställe:** Längst ned i appens inställningar hittar du nu vad appen är till för, vad Steams regler säger om det, integritetspolicyn och källkoden.
- **Redo för Google Play:** Varje release innehåller nu också filen för butiken (`Google-Play.aab`). Appen i den har ingen egen uppdaterare, eftersom Google Play sköter det där. Appen från GitHub uppdaterar sig själv som förut.
- **I demon ser du bara demon:** medan den är öppen handlar aviseringarna, det fasta meddelandet, snabbinställningsrutan och widgetarna bara om den påhittade datorn. Din riktiga dator fortsätter idla, men telefonen rapporterar inte om den. När du lämnar demon är den tillbaka av sig själv, och tiden i demon räknas inte som ett avbrott. Lämnar du demon öppen och lägger undan telefonen hör datorn av sig igen efter ungefär en timme. (2.9.9)
- **Android: ”Framsteg live” försvinner direkt:** framstegen i statusfältet kunde bli kvar i upp till fyra minuter efter att du stängt av dem, eftersom telefonen ännu väntade på ett svar från datorn. Nu försvinner de genast och håller sig borta, även efter att aviseringarna stängts av och slagits på. Det lilla tysta meddelandet hör till ”Meddela direkt”; Android kräver det medan linjen är öppen. (2.9.9)

## Hantera telefoner: varje telefon med egen nyckel och egna rättigheter (2.5.7)

- **Varje telefon för sig:** *Inställningar → Telefonfjärrkontroll* listar alla kopplade telefoner med namn, enhet, när de senast sågs och via vilken väg. Var och en går att döpa om och logga ut ensam, de andra förblir kopplade.
- **Rättigheter:** Bara titta, Styra eller Administratör för varje telefon. Bara en administratörstelefon får hantera de andra. Datorn kontrollerar rättigheterna vid varje enskild förfrågan; appen döljer bara det som inte är tillåtet.
- **Utloggad betyder ute, även på språng:** Varje telefon har nu en egen nyckel till datorn och till Cloudflare-brevlådan. Hittills stängde en ny kod inte brevlådan för gamla telefoner. Datorn ber dig ställa in en äldre brevlåda en gång till; telefonerna märker inget av det.
- **Ingen ny koppling:** Telefoner som redan är kopplade fortsätter som förut och hämtar sin nyckel av sig själva med den nya appen. En telefon som loggats ut säger det vänligt och erbjuder att koppla igen.
- **Även utan fönstret:** `steam-idle phones` gör samma sak på kommandoraden, och en administratörstelefon gör det i telefonappen.

## Programmets inställningar i telefonen (2.9.8)

- **Nästan varje reglage, tal och val i datorprogrammet finns nu i telefonen:** under *Inställningar → Programinställningar*, med samma sidor som i fönstret. Det du ändrar gäller direkt på datorn, hemma och på språng.
- **Hitta i stället för att rulla:** en sökning går igenom alla sidor. Varje inställning visar vad den gör och vad som rekommenderas, och ett tryck tar tillbaka rekommendationen.
- **Du bestämmer vem som får:** telefoner med ”Bara titta” tittar bara. *Telefoner med ”Styra” får ändra programmets inställningar* går att stänga av. Sidor om åtkomst, inloggningar och andra tjänster kräver alltid en administratörstelefon.
- **Fortfarande bara på datorn:** tabeller, inloggningar, knappar, utseendet och några saker som kan låsa ut dig. Lösenord och nycklar reser aldrig, telefonen ser bara om det finns ett sparat. Mer följer steg för steg.

## Den här enhetens namn (2.7.3)

- **Inga fler namnlösa ”iPhone”:** datorn visar nu den exakta modellen av sig själv, till exempel ”iPhone 17 Pro”. Telefoner som redan är kopplade rapporterar den nästa gång de når datorn, ingen behöver koppla om.
- **Namnet från iPhone-inställningarna:** Apple döljer det för appar. Appen Genvägar får läsa det och lämna över det: *Inställningar → Den här enhetens namn* i telefonappen visar de fyra stegen. Med en automatisering håller det sig aktuellt av sig självt.
- **Eller ett eget namn:** på samma ställe kan du skriva in ett, eller alltid visa modellen. Ett namn som angetts på datorn går före.

### Android-telefoner visar sin modell (2.8.7)

- **”Galaxy S24 Ultra” i stället för ”SM-S928B”:** i telefonlistan visas en Android-telefon nu av sig själv under modellnamnet den säljs som. Appen har med sig fler än 12 000 telefoner och surfplattor från Googles offentliga enhetslista, inget slås upp online.
- **Du bestämmer:** *Appinställningar → Den här enhetens namn* erbjuder modellen (rekommenderas), namnet från Android-inställningarna eller ett eget. Ett namn som angetts på datorn går före.
- **Tillverkaren först om du vill:** ett nytt reglage gör ”Pixel 8” till ”Google Pixel 8” och ”iPhone 17 Pro” till ”Apple iPhone 17 Pro”. Det finns i Android och på iPhone, och är avstängt först.
- **Ingen ny koppling:** telefoner som redan är kopplade rapporterar det nästa gång de når datorn. Från och med nu rapporterar de också ett nytt namn eller en ny Android-version.
- **iPhone: tillverkarreglaget väl synligt:** ”Visa tillverkaren före modellen” finns nu direkt i *Appinställningar*, inte bara bakom ”Den här enhetens namn”. När telefonen går under sitt eget namn säger reglaget att det inte ändrar något just nu. Android säger det också. (2.9.3)

## Messenger mellan dator och telefoner, krypterad hela vägen (2.5.8)

- **Skriv till varandra:** Den nya sidan *Messenger* skickar meddelanden från datorn till en telefon och tillbaka. Med flera telefoner finns enskilda chattar och grupper, även från telefon till telefon. Hemma via wifi, på språng via din egen Cloudflare-brevlåda.
- **Krypterad hela vägen:** Den avsändande enheten förseglar varje meddelande, och bara de mottagande kan öppna det. Varken Cloudflare eller, mellan två telefoner, datorn i mitten kan läsa det. Gamla nycklar kastas regelbundet, och en telefon som loggats ut får inga nya meddelanden.
- **Topphemligt:** Täck över meddelanden tills någon trycker på dem, låt dem förstöra sig själva efter läsning, jämför ett säkerhetsnummer med 60 siffror, eller förstör allt med en knapp.
- **Du bestämmer:** Vad en avisering avslöjar, om andra ser att du har läst något, hur länge meddelanden stannar och hur ofta nycklarna byts. I appen säger ”Vad som är skyddat” vad som är säkert och vad som inte är det.

**Vad som skyddas**

- Varje meddelande förseglas på enheten som skickar och öppnas bara på dem som tar emot (HPKE med X25519 och AES-256, signerat med Ed25519). Varken Cloudflare kan läsa det eller, mellan två telefoner, datorn i mitten.
- Datorn ser vem som skriver till vem och när, och ungefär hur mycket. Cloudflare ser bara att något passerar.
- Brevnycklar byts regelbundet och kastas. Det någon spelar in i dag går inte att öppna om några veckor, inte ens med en stulen enhet.
- Inte skyddat: en olåst eller smittad enhet, skärmbilder, någon som tittar över axeln. Tills du jämför säkerhetsnumret tas den första nyckeln på förtroende. Framtida kvantdatorer skulle kunna öppna inspelade brev.
- Med samma inställningar på alla enheter berättar de som är med sina inställningar för varandra, förseglade som varje meddelande. Ingen är med utan ett ja på själva enheten. Den som är med kan också ändra inställningar för de andra, till exempel när gamla meddelanden raderas.
- Ingen utomstående expert har granskat Messenger. För riktiga avfyrningskoder ber vi dig fortsätta använda den röda telefonen.

**Messenger: samma inställningar på alla enheter (2.9.5)**

- **Ett reglage, och alla enheter är överens:** slå på ”Samma inställningar på alla enheter” i messengerns inställningar. Ändrar du något på en enhet, till exempel hur länge meddelanden stannar, ändras det på datorn och på varje telefon som är med, i enskilda chattar och grupper likadant.
- **Frågar en gång, sedan aldrig mer:** varje annan enhet visar frågan en gång, och inget ändras där innan du säger ja. Därefter går det av sig självt, även på språng. En enhet som var avstängd hinner i kapp nästa gång den är online.
- **Grupper också:** du kan byta namn på en grupp och ändra vilka som är med från varje enhet som deltar, inte bara från den som skapade den.
- **Du bestämmer vad som delas:** under ”Vad den här enheten delar med de andra” kan varje enhet behålla enskilda inställningar för sig själv, eller lämna igen när som helst. Inställningarna reser förseglade som varje meddelande. Alla enheter behöver den här versionen.

**Samma inställningar på alla enheter, inte bara i messengern (2.9.7)**

- **En ändring, och den gäller överallt:** ”Samma inställningar på alla enheter” har nu en egen sida i datorns och telefonernas inställningar. Förutom messengern omfattar den vad du får aviseringar om, loggen, pingen, ändringsloggen, uppdateringar, vägen till datorn med mera. Datorn är med i de inställningar som den har gemensamt med telefonerna.
- **Vad som stannar på varje enhet:** utseende, färger, textstorlekar, inloggningar, nycklar och mappar delas aldrig. Under ”Delas från de övriga inställningarna” kan varje enhet också utelämna hela ämnen.
- **Redan påslaget?** Då frågar varje enhet en gång till om de andra inställningarna får vara med. Tills du säger ja delas bara messengern. Alla enheter behöver den här versionen.

## iPhone-app med Liquid Glass (1.4.2)

- Sedan 1.4.2 är iPhone-appen inbyggd (SwiftUI). På **iOS 26** ritas den i Apples *Liquid Glass*; på iOS 17–18 i frostat glas. Installera `…-iOS-unsigned.ipa` med Sideloadly som tidigare – dina kopplade datorer stannar.
- **Inställningar → Design** väljer utseendet (automatiskt, Liquid Glass, frostat glas, hela kort), klart eller vanligt glas, accentfärg, bakgrund (norrsken, övertoning, spelomslag, enfärgad), mörkt/ljust och vibration. **Avancerat** fäller ut hörnradie, avstånd, omformning, flikfält och statusfält (iOS 26), omslag, ring eller stapel, uppdateringsintervall, loggens storlek och *fråga före stopp*. Rekommenderade värden är markerade.
- Appikonen följer hemskärmen: ljus, mörk, tonad och på iOS 26 klart eller tonat glas. iPhones äldre än iOS 17 kan använda den klassiska Flutter-versionen (`…-iOS-Flutter-classic.ipa` i All-Files ZIP för v2.4.9, den sista).

## iPhone-appen med varje detalj och ett nytt utseende (2.0.5)

- **Varje kort öppnas:** speltid, prestationer, Free Packages, bibliotek, totala timmar, snubbeltråd och Steam-evenemang har nu var sin egen sida. Det har varje spel också, med pris, genomspelningstid, ProtonDB och dess prestationer. Hemliga förblir övertäckta tills du trycker på dem. Android-appen har samma sidor.
- **Nytt utseende för iOS 27:** omslag fylls med färg nedifrån tills målet är nått, stora siffror säger med en blick vad som pågår, och kort och knappar är Liquid Glass. Äldre iPhone-telefoner från iOS 17 får frostat glas.
- **Även utanför appen:** liveaktivitet på låsskärmen och i Dynamic Island, widgetar, reglage i Kontrollcenter, Siri och Genvägar, och vibration. Allt går att stänga av eller anpassa i inställningarna.
- **Ärlig anmärkning:** installerade med Sideloadly visar widgetarna troligen bara ett tips i stället för siffror, eftersom den osignerade filen saknar Apples tillåtelse för en delad mapp. Hittills har tillbehören bara körts i Apples simulator, inte på en riktig iPhone.

## iPhone-appen: namn, demo och AltStore (2.0.6)

- **Nytt namn på iPhone:** appen heter nu *Idle Remote*. Den är ingen officiell produkt från Valve. Datorprogrammet och Android-appen behåller sina namn, och dina kopplade datorer stannar.
- **Prova den utan dator:** *Prova demon* på startskärmen eller under *Om* öppnar varje sida med en påhittad dator och påhittade spel. En banderoll säger det, inget går till Steam, och en sekund räknas som en minut.
- **TestFlight och AltStore PAL är förberedda, men inte öppna än.** De kräver ett betalt Apple-konto och Apples granskning av varje version. Till dess installerar du med Sideloadly som förut. AltStore PAL finns bara i EU, Japan och Brasilien.

## Aviseringar – direkt från telefonappen (2.3.7)

- **Android: direkt, utan en andra app:** Telefonappen håller en egen linje till datorn, hemma direkt och på språng via din egen brevlåda. Android visar ett litet tyst meddelande för den, som du kan dölja. Du väljer vad som meddelas.
- **iPhone: förberett, inte klart:** Riktig push kräver ett betalt Apple-utvecklarkonto och en nyckel i din egen Cloudflare-brevlåda. Till dess avgör iOS när appen får titta, så ett meddelande kan bli sent.
- **Testknapp:** På datorn och i telefonappen. Appen ntfy finns kvar som en annan väg, men behövs inte längre.
- **Om du använder brevlådan:** Ställ in den en gång till på datorn, sedan kommer meddelanden direkt även på språng. Telefonerna förblir kopplade.

**Mobilappen berättar om nya versioner (4.0.2)**

- **Telefonen säger till när det finns en ny version:** aviseringen anger versionen och säger på en rad vad som är nytt, på appens språk. Ett tryck öppnar ändringsloggen.
- **Ingen ny flod:** den första versionen meddelas direkt, allt som följer inom sex timmar kommer tillsammans i en enda avisering. En gång om dagen eller var och en för sig går också, eller inte alls.
- **Android och iPhone:** båda apparna kan det. Utan Apples push bestämmer iOS när en iPhone får titta, så där kan aviseringen komma flera timmar senare. Appen säger det intill reglaget.
- **Din dator hittar versionen:** skrivbordsappen skickar den vidare så snart filerna är klara, även om den just har uppdaterat sig själv. För det måste sökningen efter uppdateringar vara på där.

**Aviseringar: ett meddelande i stället för 29, och prydligare inställningar (2.9.6)**

- **Ett meddelande i stället för 29:** nya gratispaket och klara spel samlas och kommer tillsammans, som ”29 nya gratispaket är här 💸”, med de första namnen under. Paket som programmet lägger till av sig självt så fort de dyker upp räknas nu också.
- **Först vad, sedan när:** telefonappens aviseringssida frågar nu i den här ordningen vad du vill höra om och när: så snart det är lugnt, med fast mellanrum, en gång om dagen eller direkt. Valet ”när” gäller alla telefoner för den här datorn och går att ändra i telefonen och på datorn.
- **För vänner av spam:** varje paket som ett eget meddelande finns kvar, som ”Direkt, vart och ett (många meddelanden)”. Det är bara inte standard längre.
- **ntfy har flyttat längst bak:** den extra appen är hopfälld och bättre förklarad. I Android behöver ingen den, telefonappen meddelar av sig själv. Den hjälper bara på iPhone om meddelanden måste komma direkt.

## Push till telefonen (1.8.8)

Når telefonen även när telefonappen är stängd eller du är hemifrån. Gratisappen ntfy visar meddelandena. De passerar dess server, som kan läsa dem och ser den här datorns internetadress.

1. Installera gratisappen ntfy på telefonen (App Store eller Google Play).
2. Tryck på + där och skriv in kanalnamnet nedan.
3. Skicka ett test.

- **Så fungerar det:** Apple tillåter ingen push för appar installerade med Sideloadly, så den kostnadsfria appen *ntfy* (iPhone och Android) tar emot meddelandena. Slå på det, ange den privata kanalen i ntfy en gång, skicka ett test.
- **Larm när datorn tystnar:** om datorn hänger sig eller blir utan ström eller internet ringer telefonen efter 30 minuter (inställbart). Larmet ligger redo på servern, och datorn skjuter upp det så länge den lever.
- **Även från telefonen:** telefonapparna har en ny del som slår på push, visar och kopierar kanalen och skickar ett test.
- **Du bestämmer:** av som standard, eftersom meddelandena passerar ntfy-servern. Vad som rapporteras, tysta timmar, samling, vikt, en dagsgräns, en egen server och mer går att ställa in, även i serverläget utan fönster.
- ntfy.sh tillåter ett begränsat antal meddelanden per internetadress och dag. Bakom ett VPN delar du dem med främlingar. Med ett gratis ntfy-konto och dess token har du en egen kvot.

## God morgon-rapport (1.9.6)

Ett kort meddelande varje morgon: hur många timmar som kom in sedan den förra rapporten, nya gratisspel, prestationer och fel. Det som går till din telefon via en främmande pushserver innehåller bara siffror, om du inte tillåter spelnamn där.

- **Varje morgon i telefonen:** hur många timmar som kommit in sedan den senaste rapporten och för vilka spel, nya gratisspel, prestationer, fel och vad som körs just nu. Rapporten kommer i telefonappen, och även via ntfy om pushmeddelanden är påslagna.
- **Inget räknas dubbelt:** programmet minns en bild av ditt bibliotek och jämför den nästa morgon. Stopp, pauser och uppdateringar däremellan ändrar inget.
- **Lite lämnar ditt hem:** det som passerar ntfy-servern innehåller bara siffror. Namn på spel går dit bara om du själv slår på det.
- **Du bestämmer:** tid och dagar, vad som står i den, hur många namn, hur sent den ännu får komma när datorn var av, inget meddelande när inget har hänt. En knapp visar rapporten när som helst.

## Steam-inloggning med telefonen (2.0.3)

När Free Packages behöver en ny inloggning startar ett tryck i telefonappen den. Datorn visar en QR-kod, du skannar den med den officiella Steam-appen och godkänner där. Inget lösenord passerar det här programmet. Kräver den krypterade telefonfjärrkontrollen.

- **Starta på telefonen, skanna vid datorn:** när Steams inloggning har gått ut visar telefonappen vilken dator som frågar. Ett tryck och den datorn visar en QR-kod, du skannar och godkänner den i den officiella Steam-appen, och Free Packages fortsätter där det stannade.
- **Ditt lösenord stannar hos Steam:** det passerar aldrig det här programmet. Länken reser bara via den krypterade anslutningen till din telefon, aldrig genom ntfy och aldrig in i loggen. Godkänn bara när du just själv har tryckt.
- **Förnyar sig själv:** datorn sparar den godkända inloggningen krypterad med AES-256 och förnyar den utan webbläsare. Du kan stänga av det, och även ställa in meddelandet till telefonen, väntetiden och namnet som Steam visar.
- **Ärlig anmärkning:** att be Steam om länken testades på riktigt. Allt efter godkännandet har hittills bara testats med ett simulerat Steam.

## Steam Deck (1.9.2)

Ett insticksprogram för [Decky Loader](https://decky.xyz/) visar idlingsläget i spelläget. Din Deck tittar bara och ger kommandon; själva idlandet sker fortfarande på datorn.

1. **Skaffa Decky:** installera Decky Loader i skrivbordsläget, om du inte redan har det.
2. **Hämta insticksprogrammet:** hämta `SteamIdleAutomation-vX.Y.Z-Steam-Deck.zip` från releasen, fortfarande i skrivbordsläget. Packa inte upp den.
3. **Installera:** tillbaka i spelläget, tryck på knappen **…** → Decky (kontaktikonen) → kugghjulet. Slå på *Developer mode* under *General* och välj sedan *Developer → Install Plugin from ZIP File → Browse*.
4. **Koppla:** slå på telefonfjärrkontrollen på datorn. Välj *Sök i hemnätverket* i insticksprogrammet eller skriv adressen, jämför fingeravtrycket med det på datorn och skriv koden på 8 tecken.

- **Visar:** speltid, prestationer och Free Packages med framsteg och tid kvar, spelen som körs nu och varför något är pausat. En prick på ikonen visar det med en blick: grön = körs, gul = väntar, grå = av, röd = datorn kan inte nås.
- **Meddelanden:** mål nått, allt färdigt, paket tillagda, stoppat; mer under *Inställningar*, fler val under *Avancerat*.
- **Säkerhet:** samma kryptering, certifikatkontroll och engångskoder som telefonappen. Kopplingen sparas på din Deck i en fil som bara Deckens användare kan läsa; själva filen är inte krypterad. *Ny kod* eller ett nytt lösenord på datorn stänger ute en borttappad Deck.
- **Uppdateringar:** Decky uppdaterar inte själv insticksprogram från en ZIP-fil. Installera den nya ZIP-filen på samma sätt; din koppling stannar.
- **Ärlig anmärkning:** hittills testat utan en riktig Steam Deck. Handkontrollens fokus, skärmtangentbordet och vänteläget är de troligaste platserna för överraskningar.

## På språng

### Telefonfjärrkontroll på språng (utan VPN) (2.1.6)

Nå den här datorn var du än är. Telefon och dator möts vid en brevlåda i ditt eget kostnadsfria Cloudflare-konto. Cloudflare bär bara förseglade brev: de är krypterade, och bara den här datorn och dina kopplade telefoner har nyckeln.

1. Skapa ett kostnadsfritt konto hos Cloudflare (eller använd det du har).
2. Öppna token-sidan. Allt är redan ifyllt: ”Continue to summary”, sedan ”Create Token”, och kopiera den.
3. Klistra in den här och ställ in. Programmet använder token en gång och behåller den inte.
4. Koppla sedan telefonen med QR-koden. En gång räcker, för både hemma och på språng.

- **Nå datorn var du än är:** telefon och dator möts vid en liten brevlåda i ditt eget kostnadsfria Cloudflare-konto. Ställ in den en gång med några klick i Inställningar, gruppen Telefonfjärrkontroll. Telefonapparna lär sig vägen av sig själva nästa gång du öppnar dem hemma, utan en ny QR-kod. Hemma fortsätter de tala direkt med datorn.
- **Ingen läser med:** varje meddelande förseglas med AES-256 innan det lämnar datorn eller telefonen. Cloudflare bär bara stängda kuvert. Ingen port öppnas i din router, och du bestämmer om telefonen på språng får styra, logga in på Steam och se loggen, eller bara titta.
- **Testat på en riktig iPhone:** vägen via Cloudflare fungerar på mobildata, även med dator och telefon i varsin egen VPN (Proton VPN). En VPN får vara på, på båda enheterna.
- **Ett kort i stället för två:** Wifi hemma och Cloudflare på språng står nu tillsammans, med enklare förklaringar. När brevlådan är inställd försvinner stegen för den.
- **Adressen stannar:** adressen i QR-koden sparas. En annan används först när du har bekräftat den. Telefoner som redan är kopplade påverkas inte.
- **Vilken väg använder den?** Kortet visar om telefonen är ansluten via wifi, Tailscale eller Cloudflare just nu, eller när den senast var där. I alla tre datorfönstren.
- Normalt låter du det här vara. En annan adress behövs bara för Tailscale eller ett andra nätverk, och programmet frågar innan den ändras. Cloudflare finns inte i listan eftersom telefonen hittar den vägen av sig själv. (2.2.3)

### Koppla en telefon var du än är (2.7.2)

- **Inget hemnätverk behövs:** *Inställningar → Telefonfjärrkontroll → Hemma och på språng* visar en QR-kod. Skanna den med telefonappen, över mobildata, på ett annat wifi eller med VPN på. Hittills måste en telefon ha varit på samma wifi en gång.
- **En inbjudan, ingen huvudnyckel:** QR-koden släpper in en telefon, i 10 minuter, och kan inget annat. Båda talen går att ställa in. Den gemensamma kopplingskoden finns inte i den. Telefonen får genast en egen nyckel, så du kan ge den rättigheter och logga ut den som alla andra.
- **VPN:en nämns vid namn:** när datorn inte svarar och en VPN är på säger telefonappen nu det och berättar vad som hjälper, i stället för bara ”går inte att nå”.
- **Vad det kräver:** brevlådan i ditt eget Cloudflare-konto. Datorn säger till om din är för gammal och måste ställas in en gång till.

### En telefon kan släppa in en annan telefon (2.8.8)

- **Ingen behöver sitta vid datorn:** en telefon som är administratör visar en QR-kod under *Hantera telefoner → Koppla en telefon till*. Den andra telefonen skannar den, eller så skickar du den som länk. Det fungerar var som helst, via din egen Cloudflare-brevlåda.
- **Du bestämmer vad den nya får:** bara titta eller styra, hur länge QR-koden gäller och hur många telefoner den släpper in. Den skapar aldrig en administratör; det gör du efteråt i listan. Förlorar den inbjudande telefonen sina administratörsrättigheter blir dess QR-kod genast ogiltig.
- **Vad det kräver:** den här versionen på datorn och på administratörstelefonen, och brevlådan. Den nya telefonen behöver version 2.7.2 eller senare.

### Telefonlistan: hur gammal är Androids säkerhetsuppdatering? (2.9.4)

- **En Android-telefons verkliga ålder:** Pixel-telefoner säger alltid bara ”Android 17”, även efter stora uppdateringar. Listan över kopplade telefoner på datorn visar nu också säkerhetsuppdateringens datum. Telefonappen skickar det bara till din dator, och igen efter varje uppdatering.
- **Sena telefoner sticker ut:** är uppdateringen äldre än 90 dagar visas ett ⚠ bredvid. Du kan ställa in antalet dagar (”Märk säkerhetsuppdateringar äldre än så här många dagar”) eller stänga av datumet (”Visa säkerhetsuppdateringens datum för Android-telefoner”), båda under *Telefonfjärrkontroll → Avancerat*. Appen i telefonen behöver också den här versionen.

### Det andra sättet: Tailscale (VPN)

Installera [Tailscale](https://tailscale.com/) på dator och telefon och använd adressen märkt *Tailscale* (100.x.x.x). Öppna ingen port i routern.

**Proton VPN och liknande hjälper inte här:** de leder telefonen ut på internet, inte till dina egna enheter, och Android kör bara ett VPN åt gången. Tailscale (kostnadsfritt för privat bruk) förbinder dina egna enheter direkt och krypterat.

Utvecklare: API:et beskrivs i [`docs/REMOTE_API.md`](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/REMOTE_API.md).

## En liten fest när din totala speltid når ett mål, på datorn och i telefonen (3.0.7)

- **20 000 timmar händer bara en gång:** när din totala speltid når ett mål säger datorn och telefonappen till. Varje mål firas exakt en gång, även efter en omstart. Passerade du det upp till 7 dagar före den här uppdateringen tas festen igen.
- **Den är inte i vägen:** en liten notis med knappen ”Visa bilden”, inget mer. Den väntar medan du själv spelar, och om natten till morgonen.
- **En bild att dela:** dina timmar, dagarna utan paus, datumet och antalet spel, bred, kvadratisk eller på höjden. På datorn sparar eller kopierar du den, i telefonen delar du den. Den stannar på din enhet tills du gör det. Alla uppnådda mål sparas under *Uppnådda mål*.
