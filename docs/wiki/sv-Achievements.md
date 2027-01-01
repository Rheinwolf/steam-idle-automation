# Prestationer 🏆

> Prestationer är **av som standard**. Att låsa upp dem är ditt beslut – många spelare ser det som fusk i den egna profilen, och några spel reagerar på det.

## Lägen

- **Bara prestationer:** programmet går igenom spel med prestationer och låser upp dem, utan att idla speltid (5 sekunders session per spel).
- **Prestationsvy per spel** (0.6.7): högerklicka på ett spel › *Prestationer …* visar varje prestation med hur många som har den. Lås upp eller **lås igen** enskilda prestationer.
- **Naturlig upplåsning** (0.6.8): de vanligaste prestationerna först (efter hur många i världen som har dem) med en slumpvis paus emellan – ser ut som verkligt spelande i stället för 50 troféer på en sekund.

## Inställningar

| Inställning | Betydelse |
|---|---|
| Spel samtidigt (`achievements_max_parallel`) | skilt från speltid, standard 1 |
| Högst per spel (`achievements_max`) | `0` = alla |
| Paus mellan (`achievements_delay_seconds`) | sekunder mellan två prestationer |
| Slumpvis upp till (`achievements_delay_max_seconds`) | med naturlig upplåsning: slumpvis paus mellan de två värdena |
| Naturlig ordning (`achievements_natural`) | vanliga först |
| Ordning (`achievements_order`) | framsteg, flest/minst antal prestationer, flest öppna, namn, slumpvis |

## Upplåsningstakt som i en genomspelning (1.5.4)

För prestationsläget: ordning och pauser följer en riktig genomspelning i stället för ett fast antal sekunder. Varje spel förblir öppet hela sin tid och behåller sin plats. Avsett för enspelarprestationer på ditt eget konto; undantagslistan (flerspelarspel och spel med fuskskydd) gäller fortfarande.

- **Ordning och pauser utifrån upplåsningsandelarna i världen:** vanliga prestationer först, och ju ovanligare nästa är, desto längre paus. Du anger timmarna per spel eller genomsnittliga minuter per prestation.
- **Eller som en väns offentliga profil:** samma ordning och pauser som i vännens upplåsningstider, snabbare om du vill. Prestationer som vännen saknar och spel som profilen inte visar följer andelarna i världen eller förblir låsta – ditt val.
- **Av som standard, varje värde går att ställa in:** ny inställningsgrupp *Upplåsningstakt (som en genomspelning)* med slumpvis variation, kortaste och längsta paus och en förhandsvisning live (`ach_pace_*` i `config.json`). Undantagslistan gäller fortfarande, en stoppad körning fortsätter senare, och Steam visar som alltid det verkliga upplåsningsdatumet.

## Upplåsningstakt efter verkliga profiler (2.5.4)

- **Flera profiler:** Upp till fem offentliga profiler kan tjäna som mall. Appen tar den första som passar eller den med flest prestationer. Den går förbi profiler som är privata, har för få upplåsningstider eller fick de flesta prestationerna i samma ögonblick.
- **Passar din tid:** Ta ordning och pauser eller bara ordningen, och sträck ut eller krymp hela mallen till de timmar du vill ha. Prestationer som profilen saknar kan komma emellan, där deras globala andel passar. På begäran låses inget upp om natten.
- **Förhandsvisning per spel:** ”Taktmall” i ett spels prestationer visar ordning, paus och väntad tid innan något händer. Varje spel kan ha sin egen profil.
- **Lite sparas:** Bara prestationernas namn och sekunderna mellan dem, inget namn, inget SteamID, inget datum. Ett pausat spel fortsätter med samma mall, även offline (30 dagar, inställbart, går att radera på cachesidan).

## Förlorade 100 %: färdiga spel som fått nya prestationer (3.2.0)

En utvecklare lägger till prestationer i ett spel du blev klar med för länge sedan, och spelet sjunker tyst under 100 %. Programmet minns dina perfekta spel, jämför dem med Steam och säger till när det händer. Med en Web API-nyckel tillfrågas Steam självt; utan läses bara Steam-klientens filer på den här datorn, så vissa ändringar dyker upp sent.

- **Programmet vakar över dina perfekta spel:** när en utvecklare lägger till prestationer i ett spel du blev klar med för länge sedan, eller nollställer några, sjunker spelet tyst under 100 %. Nu får du ett meddelande, och en lista visar vilket spel det var, när det hände och hur många prestationer som saknas.
- **Tillbaka till 100 %:** du väljer om prestationsläget tar sådana spel direkt, väntar några dagar eller lämnar dem åt dig. En knapp i listan lämnar över ett spel eller alla, efter en fråga.
- **Rättat:** ett spel som en gång var färdigt tittade prestationsläget aldrig på igen, så senare prestationer förblev låsta för alltid.
- **Allt går att ställa in:** hur ofta det tittar, vad som rapporteras och från hur många nya prestationer, spel från Steam-familjen, meddelanden på datorn och i telefonen.
- **Android och iPhone:** samma lista med samma knappar, på sidan för prestationer och på första sidan så snart ett spel är öppet.

## Snabbaste 100 %, guidesökning och prestationer över tid (1.6.5)

- **Vilket spel är nästan klart?** *Snabbaste 100 % …* på översikten och i statistiken rangordnar dina ofärdiga spel efter hur mycket som ännu står i vägen, utifrån upplåsningsandelarna i världen för prestationerna du saknar. Ansträngning är ett antal poäng för att jämföra spel, inte ett antal timmar.
- **En guide för varje prestation:** *Sök en guide* öppnar en sökning efter just den prestationen, på Steam, Google, DuckDuckGo, Bing, YouTube eller en egen adress.
- **Prestationer över tid:** ett stapeldiagram i statistiken visar dina upplåsningar per dag, vecka, månad eller år, med bästa dag och dagar i rad. Med en API-nyckel kommer tiderna från Steam, utan en från Steam-klientens filer på den här datorn. Varje alternativ finns i inställningarna (`ach_fast_*`, `ach_guide_*`, `ach_chart_*`).

## Listor

Flikarna **Alla / Öppna / Klara / Kontrollerade / Överhoppade**. *Kontrollerade* är spel där inget gick att låsa upp (t.ex. serverskyddade prestationer).

- **Försök med skyddade igen:** prestationsflikarna har en ny knapp *🔁 Försök med skyddade igen (n)*, som *Försök med överhoppade igen* i Free Packages. Den skickar varje titel från *Kontrollerade* tillbaka till *Öppna*, och nästa prestationskörning kontrollerar den igen mot Steams aktuella lista. Prestationer som Steam märker som skyddade (bara servern) går fortfarande inte att låsa upp med något verktyg – ett nytt försök hjälper när ett spel har uppdaterats eller något misslyckades förut. (0.9.4) Sedan 0.9.6 syns knappen *🔁 Försök igen ▾* bara på fliken *Kontrollerade*, avskild och utan siffra; dess meny erbjuder alla skyddade titlar, och en enskild titel provas igen med högerklick.
- **Ingen licens:** Efter en gratishelg, en återbetalning eller ett lån stannar spelet i listan, men Steam startar det inte längre. Sådana spel räknas som kontrollerade i stället för att misslyckas i varje körning, och kommer tillbaka av sig själva när du äger dem. (1.7.5)
- **Körningen går vidare:** Steam låser inte upp prestationer i ett DLC som inte finns på ditt konto, och programmet knackade ändå på vid var och en av dem. Nu frågar det Steam först, utelämnar dem, bockar av spelet när allt annat är klart och ger dess plats till nästa. Prestationer som utvecklaren har arkiverat utelämnas också. (2.4.5)
- **”DLC som saknas”:** En knapp ovanför prestationslistan visar varje sådant DLC med sitt spel, antalet prestationer och priset. Ett gratis DLC öppnas i Steam med ett klick; programmet köper eller lägger aldrig till något av sig självt. (2.4.5)
- **Kommer tillbaka av sig självt:** När DLC:t finns på kontot, 10 minuter efter att du öppnat det i Steam, eller efter 7 dagar, är spelet öppet igen. Allt detta går att ställa in eller stänga av. (2.4.5)
- **Ingen paus efter ett nej:** Om Steam nekar en prestation väntar programmet inte längre före nästa. (2.4.5)
- **Radnummer:** siffran längst till vänster visar platsen i listan så som den visas just nu. Den är bara en hjälp vid rullning och sorterar inget; ordningen kommer från menyn. Går att stänga av i inställningarna. (1.7.6)

## Skyddade prestationer

Några spel har sina prestationer på egna servrar. Programmet läser Steams schema (`appcache/stats/UserGameStatsSchema_<id>.bin`) och hoppar över dem i stället för att försöka om och om igen. Spel som Steam vägrar (t.ex. ett startfel) hoppas över under den pågående körningen.

## Antal i förväg

Med en API-nyckel ser du *upplåsta / totalt* för varje spel direkt, och spel på 100 % hoppas automatiskt över. Utan nyckel visar bara spel som Steam redan har cachat sina antal.

**Två sätt att räkna prestationer** (1.0.9): *Hela biblioteket* räknar varje prestation i varje spel du äger. *Som Steam-profilen* utelämnar spel som butiken märker med ”Steam lär sig mer om det här spelet” – Steam räknar inte dem i profilens prestationsmonter och klara spel. Slå på eller av var och en i Inställningar bredvid *Naturlig upplåsning*. Den första kontrollen läser en butikssida varannan sekund och minns sedan svaret (`profile_features_cache.json`). Spel som inte längre har någon butikssida går inte att kontrollera och räknas med. Sedan 1.1.3 visar inställningarna hur långt kontrollen har kommit (*x av y spel kontrollerade*), och *Börja om kontrollen …* raderar cachen helt och kontrollerar varje spel igen. Sedan 1.1.3 läses varje spels butikssida; ”fler än 100 prestationer” eller samlarkort bevisar inte att ett spel räknas.

**Hela Steam-katalogen** (1.1.9): med *Cacha hela Steam-katalogen* påslaget kontrollerar appen inte bara ditt bibliotek utan varje app på Steam – dina egna spel först, sedan resten. Nya spel är då redan kända när de kommer. *Uppdatera katalogen* frågar bara efter nya och ändrade appar (också en gång om dagen av sig själv), *Bygg om katalogen …* raderar `steam_catalog.json` och `profile_features_cache.json` och börjar från noll. Den första hela körningen tar omkring två dagar i bakgrunden. Kräver din Web API-nyckel och SteamID64.

**Allt i katalogen** (1.2.0): katalogen sparar också butiksuppgifterna för varje app – typ (spel, demo, DLC, modd, programvara, soundtrack …), pris, rabatt och om den har prestationer eller samlarkort. Prestationsantal och kontrollen av Steam-profilen hämtas bara för appar med prestationer. *Katalogstatistik …* visar summorna.

**Kontrollen av Steam-profilen täcker åter hela katalogen (antalen först, 429 saktar ned)** (1.2.8): spel som butiken märker med *Steam-prestationer* kontrolleras även medan deras exakta antal är okänt, och kontrollen tar in hela katalogen så snart antalen är på plats i stället för att vänta på butiksuppgifterna.

**Prestationspotential** (1.2.0): fliken Prestationer visar nu också hur många prestationer du skulle kunna ha med varje gratispaket inlöst och varje prestation i dem upplåst (*Potential …*: dina prestationer, gratispaketen du ännu inte äger, deras prestationer, summan, vad som ännu är öppet och gratispaketen med flest prestationer). Appar du redan äger räknas en gång.

**Tabell: vad som är möjligt på hela Steam** (2.2.1): **Allt med en blick:** en liten tabell på fliken Prestationer har tre rader: *Bibliotek*, *Med alla gratispaket* och *Alla spel på Steam*. Var och en visar spelen, deras prestationer, vad du redan har och under *Steam räknar* den del som syns på din profil. Varje rad innehåller den ovanför. **Inga påhittade siffror:** den sista raden behöver den cachade Steam-katalogen; till dess säger den det i stället för att visa en nolla. Så länge spel är okontrollerade betyder *≥* ”minst”. Spel som inte längre säljs utelämnas, och en anmärkning säger hur många prestationer det gäller. **Går att ställa in:** knappen *Tabell* fäller ihop den, och kolumner, spel som inte längre säljs och demon går att slå på eller av i inställningarna. I ett lågt fönster kommer listan först; ett klick på knappen visar tabellen ändå.

## Redigerare för statistik och prestationer (1.3.7)

Högerklicka på ett spel → *Redigera statistik (ändra värden) …* öppnar varje statistikvärde i spelet: namn, nuvarande värde, standard och gränserna som spelet sätter. Tryck på en rad, skriv ett nytt värde (`1 000`, `1,5` och `1.5` fungerar alla) och tryck på *Spara*. Innan något går till Steam kontrollerar programmet spelets regler: under minimum, över maximum eller lägre än förut för ett värde som bara får öka spärras; ett större hopp än spelet tillåter per sparning eller en mycket stor ändring visar en varning. 🔒 märker skyddade värden (bara spelets server får ändra dem), ⌀ genomsnittliga takter (bara läsning).

Före varje sparning läggs de gamla värdena i `stats_backups/<AppID>/` i datamappen; *Säkerhetskopia …* lägger tillbaka dem. *Återställ allt …* (slå på det i inställningarna först) återställer varje statistikvärde, valfritt också varje prestation – det kan Steam inte ångra. Alla val finns i *Inställningar → Redigerare för statistik och prestationer*; se [inställningsreferensen](sv-Settings-Reference).

## Prestationsset med mål (2.5.9)

- **Fliken ”Set”:** Högerklicka på ett spel → prestationer → ”Set”. Varje uppdatering, DLC eller klass som Steam listar som ett set får sin egen rad med en stapel, vad som återstår och vad som inte går att nå.
- **Ett mål per set:** 50 %, ett vanligt tal eller 0 för att lämna ett set i fred. ”Lås upp till målet” låser upp exakt så mycket, som standard de vanligaste först.
- **Körningen håller sig till det:** När varje set är vid sitt mål bockas spelet av och platsen går till nästa. Ett nytt mål öppnar det igen.
- **För hand också:** Prestationer från ett DLC som saknas och arkiverade är märkta 🧩 och utelämnas när du låser upp dem själv, som körningen redan gjorde.
- **Ett ärligt resultat:** Programmet tittar igen efter sparandet och säger hur många Steam utelämnade, avvisade eller tog tillbaka.
