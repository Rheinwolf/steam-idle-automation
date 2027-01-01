# Spilletid ⏱

## Spilletid bygges af blokke på sin egen side (3.1.7)

En plan består af blokke, der kører efter hinanden. Hver blok siger hvilke spil, hvor længe og i hvilken rækkefølge.

- **Hvilke spil?** Alle spil / Betalte spil / Gratis spil
- **Hvor længe?** Fast: til hvert spil har … timer / Tilfældigt: hvert spil sine egne timer fra … til … / Hvert spil … timer, uanset hvad det har / Til prisen pr. time er lav nok / Pris pr. time, spil uden pris fast / Så længe det tager at gennemføre spillet / Kun et par minutter, så intet forbliver »aldrig spillet« / Til jeg stopper det
- **Og så?** Næste blok først, når alle er færdige / Næste blok bruger ledige pladser med det samme

- **Blokke i stedet for en lang liste med indstillinger:** Hvad der kører, hvor længe og i hvilken rækkefølge, indstilles nu på selve siden Spilletid. En plan består af blokke, der kører efter hinanden, for eksempel: først betalte spil op til 36 til 384 timer, derefter hvert gratis spil op til 10 timer. Du kan have flere planer og skifte mellem dem.
- **Tilfældige timer, der ser ægte ud:** Hvert spil får sit eget mål mellem to tal, du vælger, fra 1 minut til 1 million timer. Et lille neuralt netværk, der har lært af rigtige spilletider, kaster terningen: De fleste spil bliver nær den nederste ende, nogle få bliver favoritter. Det kender også den sædvanlige spilletid for 4.623 spil. Alt er inde i programmet, der spørges ikke om noget på internettet.
- **Ny rækkefølge:** mest fremskridt først, talt i procent af målet.
- **Dine indstillinger flytter med af sig selv:** Den første start gør dem til en plan, der gør det samme som før. Den gamle fil bliver liggende ved siden af som `config.before-plans.json`. Hver Steam-konto har sin egen terning.
- **Android og iPhone:** De samme blokke åbnes fra appens side Spilletid.

## Skjul enkelte spil i hver liste (3.2.2)

- **Ude af syne:** Højreklik på et spil, og vælg »Skjul spil«. Det forsvinder fra listerne, og i nogle sekunder henter ét klik det tilbage. En linje under listen siger, hvor mange spil der er skjult, og åbner en side, hvor du skjuler eller viser mange på én gang.
- **Det kører videre:** Et skjult spil idler stadig og tæller stadig med i de samlede tal. Det er forskellen til udelukkelseslisten, som stopper et spil, men bliver ved med at vise det.
- **Dit valg:** skjul kun nogle steder (spilletid og præstationer; statistik, rapporter og værktøjer; gemte spil, skærmbilleder og Workshop; telefon, stemme og AI), vis et skjult spil, mens det kører, lad skjulte spil være helt i fred, eller tag dem ud af de samlede tal. Hver Steam-konto har sine egne skjulte spil.
- **Android og iPhone:** Tryk på et spil, derefter på »Skjul spil«. Siden *Lister* viser, hvor mange der er skjult, og henter et eller alle tilbage.

## Sådan virker det

For hvert spil starter programmet en lille usynlig hjælpeproces. Hjælperen fortæller Steam »jeg er spil 12345« gennem Steams eget bibliotek – Steam viser spillet som *kørende* og tæller spilletid. Det rigtige spil startes aldrig, intet downloades, spillet behøver ikke engang at være installeret.

Som en frakke på en stol på en café: Pladsen regnes som optaget, selvom ingen spiser.

## Hvilke spil kører?

Køen indeholder hele dit bibliotek – købte spil, gratis licenser, installerede apps/værktøjer og AppID'er, du selv har tilføjet – **minus**:

- spil, der allerede har nået **målspilletiden**,
- spil på **udelukkelseslisten** (anti-cheat/multiplayer som standard),
- spil, der stadig kan **refunderes** (refunderingsbeskyttelse, se nedenfor),
- spil, du har sprunget over med højreklik.

- **Faner over spilletidslisten:** *Alle*, *Åbne*, *Færdige* og *Sprunget over*, hver med sit antal spil, ligesom Præstationer og Gratispakker.
- **Altid live:** Et spil, der når sit mål, flytter af sig selv fra *Åbne* til *Færdig*. Den valgte rækkefølge bliver, og Spilletid og Præstationer husker hver deres egen fane.

## Mål og grænser

| Indstilling | Betydning |
|---|---|
| Målspilletid (`skip_above_hours`) | hvert spil kører, til det har så mange timer (plus ~6 minutter for en sikkerheds skyld), og stopper så. `0` = intet mål |
| Timer pr. spil (`hours_per_game`) | øvre grænse for én kørsel, `0` = ingen grænse |
| Spil på én gang (`max_parallel`) | 1–32, standard 30 |
| Rækkefølge (`playtime_order`) | færrest timer tilbage først (standard), flest tilbage, navn A–Å / Å–A, tilfældigt |
| Måltilstand (`target_mode`) | `hours` = ét fast mål, `price` = pr. spil, til dets **pris pr. time** når et mål (siden 0.8.3) |

**Pris pr. time (0.8.3):** Et spil, der kostede 0,49 €, kører, til 0,49 € ÷ timer afrundes til 0,00 € → 98 t. En øvre grænse (`price_max_hours`) forhindrer dyre spil i at kræve tusindvis af timer. Priskilder: Steams normalpris, aktuel pris, laveste pris nogensinde (IsThereAnyDeal, egen gratis nøgle) eller dine egne priser (højreklik › *Angiv min egen pris*, eller CSV-import).

**Kombineret (1.0.8):** `target_mode` = `combo` idler spil med en pris til målet for pris pr. time og alt uden en pris (gratis spil, apps, værktøjer) til den faste målspilletid. Med målspilletid 0 kører kun spil med en pris.

**Idl, så længe folk er om at gennemføre spillet (1.6.4, `target_mode` = `beat`):** Hvert spil kører, til det har den tid, folk er om at gennemføre det: historien, historien med ekstra eller 100 %. En procentdel, ekstra timer og en nedre og øvre grænse justerer det. Fra IGDB, Twitchs spildatabase, med din egen gratis nøgle, eller fra dig: Højreklik på et spil, eller importér en CSV-fil. Dine egne tider vinder altid. HowLongToBeat lader ikke programmer læse sine tider, så højrekliksmenuen åbner kun deres søgning i browseren.

**Skift undervejs (1.0.8):** Alle fire slags mål (fast spilletid, uendeligt med begge værdier på 0, pris pr. time, kombineret) kan skiftes, mens Spilletid kører; programmet spørger først og genstarter så kun de kørende spil, hvis resttid ændrer sig.

## Delte pladser (spilletid + præstationer) (1.6.6)

Spilletid fylder alle pladser. Når spil med nye præstationer venter, holder så mange spilletidsspil som nødvendigt pause, præstationerne låses op, og pladsen går tilbage. Begge tilstande skal køre.

- **Slået fra som standard, alt kan indstilles:** antallet af pladser, hvilket spil der gør plads (som standard det længst fra sit mål), fra hvor mange ventende spil, beskyttelse af næsten færdige spil, hvor hurtigt pladsen går tilbage, og en ekstra grænse for langsomme oplåsningskørsler. Flere præstationsspil på én gang låner tilsvarende mange pladser. Spil på pause fortsætter først (`slot_share*` i `config.json`).
- Hvis det ventende spil selv idler, bruger det sin egen plads.
- Alle 32 pladser er optaget: Et spil, du selv starter, registrerer ingen spilletid. Sæt tallet ned, eller slå pausen til, mens du spiller.

### Det rigtige spil gør plads til Præstationer (2.2.7)

- **Et næsten færdigt spil venter ikke længere:** Mens Spilletid låner pladser ud til Præstationer, er det nu altid spillet længst fra sit mål, der holder pause. Efter en genstart, for eksempel til en opdatering, kunne et spil med få minutter tilbage vente, mens et med mange timer tilbage kørte videre. Nu bytter de to plads, og spillet på pause fortsætter først, så snart en plads er ledig. Spil, du selv har startet, beholder deres plads.
- **Standarden for alle:** *Længst fra sit mål* er standarden for det spil, der gør plads, også ved nye installationer. Hvis du har valgt et andet spil eller en anden rækkefølge i indstillingerne, bliver det, som det er, og intet byttes.

## Spillelister og kun betalte spil (2.0.8)

En spilleliste rummer op til 32 favoritter. Én knap starter dem, og de kører, til du stopper dem. Steam tæller højst 32 spil på én gang.

- **Spillelister:** Læg op til 32 yndlingsspil i en navngivet liste, tryk på én knap, så kører de, til du stopper dem. Så mange lister, du vil; et højreklik på et spil føjer det til en.
- **Kun betalte spil:** Spilletid tager så kun spil, der har en pris, på Steam eller angivet af dig. Gratis spil, titler uden pris og spil lånt af familien holdes ude.
- **Dit valg:** I stedet for at køre, til du stopper dem, kan en liste også gå op til et antal timer pr. spil. Rækkefølge, spil på samme tid og udelukkelseslisten kan indstilles for hver liste. Du kan skifte, mens spil kører.
- **Hvad der kører:** *Hele biblioteket* / *Kun betalte spil* / *Spillelister* → *Rediger spillelister …* → *Start dette nu*
- **Hvor længe:**
  - til du stopper det
  - til hvert spil har X t
  - X t pr. spil, og så stop
  - mål fra indstillingerne
- **Kør også spil fra udelukkelseslisten:** Forsigtig: Den liste indeholder onlinespil med snydebeskyttelse, f.eks. Counter-Strike 2. De holdes udenfor, medmindre du vil det anderledes.

## Gratis og betalte spil idler efter hinanden, og du vælger den første liste (3.0.3)

- **To tabeller, den ene over den anden:** Under »Hvad der kører« er der nu »Gratis spil først, derefter betalte spil« og »Betalte spil først, derefter gratis spil«. Hver slags har sin egen tabel, de blandes aldrig. Den nederste starter først, når den øverste er igennem. Den rækkefølge, du har valgt, for eksempel tættest på målet først, gælder inden for hver tabel.
- **Kun én slags:** »Kun gratis spil« er nyt, ved siden af »Kun betalte spil«.
- **Spil hvert spil et par minutter:** Intet spil forbliver »aldrig spillet«. Hvert enkelt kører, til det har 5 minutter, så starter det næste. Du bestemmer selv minutterne (1 til 600) under Indstillinger → Spilletid, og det virker for gratis eller betalte spil alene eller den ene slags efter den anden.
- **Den liste, du vil have, med det samme:** Indstillinger → Generelt → »Første liste i en visning« afgør, hvilken fane der er valgt, når du skifter til Spilletid, Præstationer eller Gratispakker. Den begynder med »Alle«; vælg »Åbne«, så skal du aldrig klikke over igen. Hver visning kan være forskellig, og telefonappen følger med.
- **Dine egne regler:** Vælg, hvor spil uden pris og spil lånt af familien hører til, og om den nederste tabel må bruge pladser, som den øverste lader stå tomme. Linjen mellem tabellerne kan trækkes.

## Hvad skal jeg spille i dag? (2.8.0)

Terningen vælger noget fra dit eget bibliotek, så du for en gangs skyld kan spille i stedet for kun at idle. Du bestemmer, hvad der må komme op.

- **Terningen bestemmer:** Den nye knap på siden Spilletid trækker et til seks spil tilfældigt og viser billede, egne timer, gennemspilningstid og anmeldelser. Derfra spiller eller installerer du, åbner butikssiden, idler spillet eller sætter det på en spilleliste. »Aldrig igen« holder et spil ude for altid.
- **Kun rigtigt spil tæller:** Den tid, dette program har idlet, trækkes fra. Så et spil med 100 idlede timer, som du aldrig har set, tæller stadig som »aldrig rigtig spillet«.
- **Du lodder terningen:** nye, påbegyndte eller glemte spil, alene eller sammen, genre, gennemspilningstid, anmeldelser, installeret eller ej. Under »Avanceret« er der, hvad der kommer oftere, hvor længe et forslag ikke gentages, og egne betingelser som i samlingsreglerne.
- **Godt at vide:** Gennemspilningstider kræver din egen gratis IGDB-nøgle. Spil, hvis detaljer mangler, er kun med efter ønske. Kun idlekørsler, som dette program har registreret, kan trækkes fra, ikke andre værktøjers.

## Selvdestruktionstilstand (2.6.6)

- **Hele biblioteket på én gang, for alvor:** *Spilletid → Hvad der kører → Selvdestruktionstilstand* eller den røde knap på telefonappens første side. En ildrød advarsel viser, hvor mange spil det er for dig, og »Start« er låst i mindst 120 sekunder, på pc'en og på telefonen. Pc'en måler selv tiden.
- **En log, der overlever nedbruddet:** Hver linje går direkte til disken: hvert spil, der starter, plus hukommelse, processor og handles hvert sekund. Efter et nedbrud viser appen, hvor længe din pc overlevede, hvor mange spil der kørte, og hvilket der var det sidste.
- **Sikkerhedsnettet:** Før start kopierer appen indstillinger, lister og databaser. »Stop alt« virker altid, også fra telefonen. Tilstanden starter eller fortsætter aldrig af sig selv efter et nedbrud, en genstart eller en opdatering, og den låser ingen præstationer op.
- Dette er ikke en simulation. Din spilletid bliver måske gemt, men pc'en kan fryse eller gå ned med en blå skærm. Gem alt, og luk alle andre programmer, FØR du starter. Det vides, at Steam tæller 32 spil på én gang. Om det tæller flere, er ikke bevist. Spil, du har udelukket, lånt eller stadig kunne få refunderet, holdes ude.

### Selvdestruktionstilstand: installerede spil for alvor, og ingen telefon må starte den (3.0.2)

- **Nu også for alvor:** Under »Type selvdestruktion« vælger du, hvad der starter: »Hele biblioteket idler« (som før), »Alle installerede spil for alvor« eller »Begge dele: de installerede for alvor, resten idler«. Rigtige spil åbner med vinduer, grafik og lyd. Når du stopper, lukkes de, om nødvendigt med magt: Fremskridt, der ikke er gemt, er væk.
- **Ingen telefon må starte den, ikke engang en administratortelefon:** Sådan er det fra starten. I stedet for den røde advarsel viser telefonen en grøn side: »Pyha, heldigt for dig! Du kan ikke starte denne tilstand på afstand. Din pc lever videre.« Kun pc'en kan tillade det, med »Telefoner må starte denne tilstand«. At stoppe virker altid.
- **Hvis du tillader det, advarer begge:** Den røde advarsel på telefonen er, som den var. Pc'en viser den også, med telefonens navn, tidsuret og knappen »Desarmér«.
- »For alvor« betyder: Steam starter spillet, som om du havde klikket på Spil. Programmer, værktøjer og spil, der stadig mangler en opdatering, holdes udenfor, og det samme gør alt, hvad beskyttelserne holder ude. Spil, der kører gennem en anden launcher, må du måske selv lukke.

## Du starter selv et 33. spil (1.9.9)

- **Du starter selv et 33. spil:** Steam tæller højst 32 spil på én gang. Hvis idlingen bruger dem alle, og du starter et mere, siger en Windows-notifikation, telefonappen og loggen det nu, for dit eget spil får måske ingen spilletid.
- **Gør plads (valgfrit):** Hvis du vil, træder det idlede spil længst fra sit mål til side. Det beholder sine timer og fortsætter, så snart du lukker dit spil. Hvilket spil der viger, fra hvor mange spil, hvor hurtigt, og hvor ofte du får besked: Alt kan indstilles.
- Steam tæller højst 32 spil på én gang, så dit eget spil får måske ingen spilletid. Windows kan holde beskeder tilbage, mens et spil kører i fuld skærm; så finder du dem i Notifikationscenter.
- »Hold pause, mens jeg selv spiller« er slået til: Så holder alle idle-spil pause alligevel.

### Det bliver ved 32 spil, når du selv starter et (2.1.7)

- **Plads af sig selv:** Hvis du starter et spil, mens alle 32 pladser er optaget, træder det idlede spil længst fra sit mål nu selv til side, som regel inden for få sekunder. Dit spil og de idlede spil er tilsammen igen 32, og listen viser det. Når du lukker dit spil, fortsætter det idlede spil med sine timer. Hvis »Hold pause, mens jeg selv spiller« er slået til, holder alle idlede spil pause som før.
- **Dine indstillinger flytter med:** Hidtil sagde programmet det kun til dig, medmindre du havde ændret det. Ved den første start skiftes hver installation én gang til at gøre plads. Hvis du kun foretrækker beskeden, så vælg *Giv mig kun besked* i indstillingerne; det valg bliver så.
- **Ingen 33 efter en opdatering:** Efter en genstart til en opdatering gav Spilletid pladsen fra et præstationsspil, der stadig kørte, til et andet spil, så der kørte 33 et stykke tid. Spil, der fortsætter gennem en opdatering, beholder nu deres pladser.

## Spil fra Steam-familien (1.6.9)

- **Se, hvis spil det er:** Spil, din Steam-familie låner dig, vises nu i biblioteket med deres ejer. En tabel viser, hvem der ejer, deler og låner hvor meget, og hvilke af dine spil familien ikke kan spille og hvorfor.
- **Idling af lånte spil er slået fra som standard:** Et kørende lånt spil optager et eksemplar i familien. Når det er slået til, lader programmet spil være, som andre har spillet inden for de seneste 14 dage, medmindre et eksemplar er ledigt. Dage, eksemplarer, spil på samme tid og medlemmer, der skal udelades, kan indstilles, og præstationer har deres egen kontakt (`family_*` i `config.json`).
- **Ændret adfærd:** Lånte spil, du havde installeret, plejede at køre ubemærket med. De venter nu, til du tillader det. At starte et enkelt spil selv virker altid.
- **Læser kun:** Programmet inviterer ingen, fjerner ingen og godkender intet. Det kræver Steam-login, og Steam siger ikke, hvem der spiller lige nu. Hidtil kun afprøvet med efterlignede svar, ikke med en rigtig familie.
- Præstationer og spilletid tæller for din konto, ikke for ejerens. Lad multiplayerspil med antisnyd være i fred: En udelukkelse for snyd rammer også ejeren.
- Eksemplarer tæller: Hvis familien ejer flere eksemplarer, end andre har spillet for nylig, er et ledigt, og spillet må køre.

## Mens det kører

- Listen viser hvert spil med *timer nu / mål*, resttid og status (kører, venter, færdigt).
- **Automatisk opdatering** (standard hvert 3. minut) genindlæser biblioteket, så nyligt hentede spil kommer med automatisk.
- **Standby:** Når alt er færdigt, venter programmet på nye spil i stedet for at slutte (`watch_for_new_games`).
- **Hold pause, mens du spiller** (0.7.2): Hvis du selv starter et rigtigt spil, holder idlingen pause og fortsætter bagefter.
- **Spil på en anden enhed** (1.5.2): Idlingen holder pause, når et spil kører på dit Steam Deck, din bærbare eller din anden pc, og fortsætter to minutter efter, at du lukker det. Spil, dette program selv idler, tæller aldrig, selvom Steam også viser dem som »i gang«.
- **Højreklik** på et spil: start kun dette, spring over, åbn butikssiden, kopiér AppID'et, angiv en egen pris.

## Snubletråd: hold øje med spilletiden (1.9.4)

- **Opdager det selv:** Hvert 10. minut spørger appen Steam efter sine egne timer. Den siger til, når intet lægges til i to timer, selvom spil kører, når enkelte spil udelades, eller når appen og Steam er mere end 3 timer fra hinanden. Beskeden går til loggen, pc'en og telefonen, og en afblæsning følger.
- **Næsten ingen falske alarmer:** Steam melder ofte for sent. Derfor tæller kun rigtig køretid, en alarm kræver flere tjek i træk, en pause, en sovende pc eller manglende svar fra Steam starter ventetiden forfra, og appen lærer, hvor sent Steam plejer at være.
- **Dit valg:** Alle grænser er i indstillingerne under »Snubletråd«. Steam Web API-nøglen er nødvendig; lånte familiespil kan ikke tjekkes.

### Snubletråd: hvor meget der mangler, hvorfor, og hvordan det løses (2.8.6)

- **Ikke længere »noget er galt«:** Snubletråden nævner hvert spil, der er berørt, med timerne i appen, timerne hos Steam, forskellen mellem dem, og siden hvornår Steam ikke længere tæller. Nedenunder står den sandsynlige årsag, for eksempel en internetafbrydelse med dens klokkeslæt, på pc'en og på telefonen.
- **Reparation med ét tryk:** »Genstart spillet« afslutter spillet, starter det igen og indhenter den manglende tid. Med »Reparér af sig selv« gør appen det alene, højst to gange pr. spil; derefter siger den, hvad der ellers hjælper. Begge dele kan slås fra, og siden viser, hvad der blev repareret, og om Steam tæller igen.
- **Tidligere alarm:** En opdatering af appen starter ikke længere ventetiden forfra. For et spil, der allerede er slut, er 30 manglende minutter nok til en alarm i stedet for tre timer. Begge grænser er i indstillingerne.

## Internetafbrydelse: kør videre, sammenlign bagefter (2.5.1)

- **Bevarer roen:** Når internettet ryger, opdager appen det i stedet for at klage. Spil og præstationer kører videre, kun Gratispakker venter. Én gang i minuttet (kan indstilles, 1–60) kigger den, om internettet er tilbage.
- **Tjekliste bagefter:** Når pc'en er online igen, sammenligner appen med Steam, om spilletid og præstationer nåede frem, og indhenter det, der mangler. Den måler i stedet for at love: Valve dokumenterer, at præstationer sendes senere, men siger intet om spilletid.
- **Infotavle på telefonen:** Næste gang du åbner telefonappen, ligger en tavle over den én gang: hvor længe pc'en var væk, hvad der kørte videre, og hvad der nåede frem. En besked siger til, når pc'en er tilbage, og hvordan sammenligningen endte.
- **Falsk alarm væk:** Under en afbrydelse tog appen sin egen testforbindelse for et spil, du havde startet (»Spacewar«), og genstartede et andet spil hvert minut.

### Kvittér for internetafbrydelser, slå dem op senere, og se alle IP-adresser (2.8.5)

- **Kvitteret betyder væk:** Sedlen om en afbrydelse har knappen »Markér som læst«. Derefter forsvinder den fra oversigten, på pc'en og på hver telefon. Før blev den stående en hel dag.
- **Historik over afbrydelserne:** Pc'en skriver ned, hvornår internettet var væk, hvor længe, og om alt nåede frem til Steam bagefter. Pc og telefon viser det under »Internet og IP-adresser«, med antallet, den samlede tid og den længste. Hvor længe den gemmes, om korte afbrydelser tæller, og om den overhovedet skrives, bestemmer du (*Indstillinger → Cache*).
- **Hvilken enhed har hvilken IP:** Den samme side viser pc'ens og dine telefoners adresser: hjemmenetværk, mobilnet, VPN og den adresse, internettet ser, med dens land. Et tryk kopierer en. Adressen på internettet kommer fra Cloudflare; det kan du slå fra.

## Beskyttelse

- **Refunderingsbeskyttelse** (0.6.3): Spil, der er købt for mindre end 14 dage siden **og** spillet i mindre end 2 timer, lades i fred, så idling aldrig koster dig din ret til refundering.
- **Udelukkelsesliste:** Spil med anti-cheat startes aldrig.
- Steam tillader 32 spil på én gang pr. konto; programmet går aldrig ud over det.

## Pc'ens slumre (2.7.9)

Pc'en går ikke selv i slumre, mens noget kører. Når alt er færdigt, kan den gå i slumre, hvis du vil.

- **Slut med at nikke hen:** Så længe spilletid, præstationer, gratispakker eller byttekort kører, falder pc'en ikke i søvn af sig selv. Skærmen må stadig slukke, og i det øjeblik arbejdet slutter, må pc'en sove som sædvanligt. På batteri er dette slået fra.
- **Et salg tæller også (3.2.8):** Mens dit lager sættes til salg på markedet, går pc'en heller ikke i slumre eller slukker sig selv.
- **Og så slukkes lyset, efter ønske:** Når alt er færdigt, kan pc'en gå i slumre, gå i dvale eller lukke ned. Slået fra som standard (*Indstillinger → Pc'ens slumre*), og efter én gang slår det sig selv fra igen, medmindre du vil have det hver gang.
- **Intet går tabt:** Først må ingen røre mus og tastatur i 10 minutter, så tæller et vindue foran alt andet ned fra 2 minutter: annuller, senere eller nu. Intet program tvinges nogensinde til at lukke; hvis noget ikke er gemt, spørger Windows, og pc'en forbliver tændt.
- **Hensynsfuld:** Den venter, mens du spiller, mens et andet program holder pc'en vågen (film, download), og, hvis du vil, i bestemte timer. Kørsler, du selv har stoppet, tæller ikke som færdige. »Stop alt« på telefonen annullerer det også.
- **Godt at vide:** At lukke låget eller selv vælge slumre virker altid. På Linux virker nedlukning kun på GNOME og KDE, fordi andre skriveborde ikke først spørger åbne programmer; macOS har ingen dvale.

## Usynlig for venner (3.2.9)

- Mens spil idler, viser Steam dig som offline for dine venner. Bagefter kommer din gamle status tilbage. Det ændrer intet ved din profil: Timerne og de senest spillede spil er stadig synlige dér, alt efter dine privatlivsindstillinger.
- **Skjult, før det første spil starter:** Din status skifter først, spillene følger efter. Efter det sidste spil kommer din gamle status tilbage, også hvis programmet gik ned eller blev lukket imens.
- **Slået fra, indtil du slår det til:** *Indstillinger → Usynlig for venner*. Du vælger usynlig eller offline, status bagefter, for hvilke tilstande og mellem hvilke klokkeslæt. En status, du selv ændrer, bliver stående.
- »Som før« virker kun, hvis Steam fortæller programmet din status. Hvis ikke, skjules intet, og det står i loggen. En fast status virker altid.
- **Også på Android og iPhone:** Siderne for spilletid og præstationer viser, om du er skjult, og »Vis mig nu« eller »Skjul mig igen« ændrer det for denne kørsel. Alle indstillinger er også på telefonen.
- Ellers venter det første spil højst 12 sekunder og starter, også selvom Steam ikke spiller med. (*Start først spil, når jeg er skjult*)

## Betalte priser (3.3.0)

- Læser din egen købshistorik fra Steam, så prisen pr. time regnes med det, du virkelig har betalt. Det kræver webloginet (sessionid og steamLoginSecure). Programmet læser kun: Det køber eller returnerer aldrig noget, og listen bliver på denne pc.
- **Prisen pr. time regner endelig med dine penge:** Vælg »Hvad jeg virkelig betalte (købshistorik)« som priskilde, så bruger målet og statistikken det, du betalte på udsalget, i stedet for den fulde pris. Hvis programmet ikke genkender et navn, siger du én gang, hvilket spil det er.
- Steam viser kun totalen for en kurv. Programmet fordeler den og markerer sådanne priser som et skøn (≈).
- **Refunderinger i sigte:** Steam tager et spil tilbage inden for 14 dage og med under 2 timers spilletid. Listen viser den sidste dag, og programmet siger til, før det er forbi, eller når et sådant spil er blevet meget billigere. Du bestemmer og klikker selv i Steam.
- **Også på Android og iPhone:** Siden »Betalte priser« i biblioteket viser beløb, køb og frister, med søgning og filtre. Kun administratortelefoner ser den, medmindre du vælger andet på pc'en, og telefonen beholder intet.

## Hvad idling koster i strøm (3.0.9)

- **Et klart beløb i stedet for en fornemmelse:** Statistiksiden på pc'en og siden *Spilletid* på telefonen viser, hvad idling koster i dag, på 7 dage, denne måned, i år og i alt. Timer, der allerede er registreret, tæller også med. Mange spil på én gang er stadig én pc, så dens forbrug tælles kun én gang.
- **Et skøn, og markeret som et:** Programmet kan ikke måle strømforbruget. Det begynder med typiske værdier (60 W, 0,373 € pr. kWh) og siger det, indtil du angiver dine egne. Hvis du ændrer en værdi, regnes fortiden om.
- **Hvis pc'en alligevel er tændt:** Så tæller kun idlingens få ekstra watt, altid eller på de timer og dage, du vælger. En anden pris til natstrøm er mulig, og 30 valutaer.

## Én knap stopper alt (1.9.7)

- **Stop alt:** afslutter alt kørende arbejde med ét klik: spil, præstationer, Gratispakker, byttekort, søgninger og downloads. Programmet forbliver åbent, og automatiske starter hviler, til du selv starter noget.
- **Stop alt og afslut:** afslutter alt pænt, gemmer og lukker så programmet helt, med alt i baggrunden. I modsætning til X'et flytter det sig aldrig bare ned ved siden af uret.
- **Dit valg:** hvad der stoppes, om der spørges først, hvor længe automatiske starter hviler, og hvor lang tid spil får til at lukke. Begge knapper er også i menuen for ikonet ved siden af uret.

## 🏆 Placeringsjæger (1.9.5)

- **Samlet spilletid med live nedtælling:** Statistiksiden lægger timerne i hele dit bibliotek sammen, offline, og tæller på sekundet ned til næste mål: 10.000, 20.000, 50.000 … eller et for hver 2.000 timer, som du vil. Nedtællingen bevæger sig kun, mens spil kører.
- **Dit rigtige tempo:** Programmet måler, hvor mange timer om dagen der virkelig samles, i stedet for at antage 32 spil døgnet rundt. Hvis dit spilletidsmål nås før det næste mål, siger det det. En rangtitel følger med, fra »Nybegynder« til »Urenes herre«.
- **Din plads på Steam Ladder (2.1.2):** Med din egen Steam Ladder-nøgle ser du også din placering i verden, regionen og landet, og hvem du overhaler som den næste og hvornår. Uden en nøgle virker alt andet præcis som før. Nøglen kommer fra din konto på steamladder.com, gemmes krypteret og går ikke andre steder hen. Af sig selv spørger programmet hvert 10. minut (kan indstilles, 3.0.0), oftere kun med knappen, og linker til steamladder.com ved siden af tallene.
- **Placeringsjæger: hver næste plads, også langt under top 100 (2.9.2):** Fremskridt hver dag: Appen husker din plads på Steam Ladder ved hvert kig. Ved siden af land, region og verden ser du, hvor mange pladser du har vundet siden dagen før (eller en uge, en måned, det allerførste kig). De næste pladser: En tabel viser pladserne lige over din, hvor mange timer de kræver, og cirka hvornår du når dertil. Trin, antal rækker og sammenligning kan indstilles, helt ned til hver enkelt plads. Tal i stedet for navne: Steam Ladder fortæller kun appen navnene på de bedste 100. Timerne for pladserne under er i starten et skøn og følger din rigtige opstigning efter cirka en dag. For at din plads virkelig flytter sig, beder appen før et kig Steam Ladder om at læse din profil igen, højst hver 4. time; det kan slås fra.
- **En lille fest, når din samlede spilletid når et mål, på pc'en og på telefonen (3.0.7):** 20.000 timer sker kun én gang: Når din samlede spilletid når et mål, siger pc'en og telefonappen det. Hvert mål fejres præcis én gang, også efter en genstart. Hvis du passerede det op til 7 dage før denne opdatering, indhentes festen. Den er ikke i vejen: en lille seddel med knappen »Vis billede«, ikke mere. Den venter, mens du selv spiller, og om natten til morgenen. Et billede til at dele: dine timer, dagene uden pause, datoen og antallet af spil, bredt, kvadratisk eller højt. På pc'en gemmer eller kopierer du det, på telefonen deler du det. Det bliver på din enhed, til du gør det. Alle nåede mål opbevares under Nåede mål. Dine mål: 20.000 timer er kun begyndelsen. Under Indstillinger → Placeringsjæger → Fest ved et mål angiver du så mange, du vil, også med navne, eller fejrer nedtællingens mål. Konfetti, stilletid, farver, og hvad der er på billedet, kan også indstilles.
- **Spørg Steam Ladder igen med ét tryk, på telefonen og på pc'en (3.0.0):** En knap lige ved tallene: »Spørg Steam Ladder igen« er på telefonen under Timer i alt og i pc-vinduet under dine pladser. Telefonen giver det videre til pc'en, nøglen bliver dér. Land, region og verden på én gang: Hvert 10. minut indlæser pc'en alle tre. Du skifter mellem dem ved de næste pladser, uden et nyt spørgsmål. Nye timer på faste tidspunkter: Klokken 0, 4, 8, 12, 16 og 20 beder appen Steam Ladder om at læse din profil igen. Hvis den afviser, prøver appen igen hvert minut. Den første gang venter på det næste af disse tidspunkter. Begge intervaller kan indstilles. Grænsen i sigte: Nederst ser du, hvor mange af de 1.000 forespørgsler i timen denne app har brugt, og hvornår Steam Ladder tidligst kan læse nye timer. Appen tæller sine egne forespørgsler, fordi Steam Ladder ikke siger det. Efter »for mange forespørgsler« holder den pause i en time.
- **Indhentningsberegner til et spils rangliste over spilletid (3.0.8):** Hvornår overhaler du hvem: Skriv andre spilleres timer ind, flere på én gang, hvis du vil. Appen viser, hvor lang tid det tager, og på hvilken dag du er foran: hvis de holder op, hvis de fortsætter som hidtil, og hvis de lader det køre døgnet rundt. Dine egne timer står der allerede. Et link i stedet for at taste: Indsæt linket til en offentlig Steam-profil, så henter pc'en timerne og de seneste to ugers tempo fra Steam selv. Ved indtastede timer regner appen tempoet ud, så snart du taster dem ind igen en dag senere. Den siger også »aldrig«: Et spil tæller højst 24 timer i døgnet, så ingen, der lader det køre døgnet rundt, kan indhentes. Appen advarer dig også, når din målspilletid ville stoppe spillet før det. Her finder du det: Højreklik på et spil i spilletidslisten → »Indhent på ranglisten …«, eller knappen »Indhentningsberegner« på statistiksiden. Telefonen viser resultatet på spillets side. Appen læser ikke ranglisterne for enkelte spil på steamladder.com; et link åbner dem.
- **Placeringsjæger: pladser og timer i én liste, og talkortene øverst (3.0.1):** Én liste i stedet for to: De næste placeringer og målene i timer står i én liste, sorteret efter timer. Hver række viser placeringen og timerne ved siden af hinanden. Ved et mål som 20.000 t ser du også, hvilken placering det fører til (≈ = anslået). Lettere at læse på tværs: Hver anden række er tonet, og rækken under musen træder frem. Indstillinger → Placeringsjæger → Farv listen over placeringer og mål tilbyder rækker, kolonner, begge eller ingen. Overblikket først: Kortene med titler, samlet spilletid, kontoværdi og præstationer står nu over placeringsjægeren. Det kan slås fra (Vis talkortene over placeringsjægeren). Bedre skøn: En hurtig eller langsom stigning forvrænger ikke længere placeringerne tæt på top 100, og hver række bruger det tempo, der vises over listen.

### Sammenlign kun betalte spil, live-timer på iPhonen (2.4.9)

- **To samlede tal under hinanden:** Placeringsjægeren viser nu en tabel med hele dit bibliotek og med kun de betalte spil: timer, spil, hvad der kører, tempo og næste mål. Begge tæller hvert sekund.
- **Én kontakt til det hele:** Overskrift, nedtælling og tabellen over mål skifter mellem *Alt* og *Kun betalte spil*. Om spil, der ikke længere sælges, tæller som betalte, bestemmer du.
- **(2.7.3) Ny visning af det samlede tal: »Tæller for Steam«.** Den udelader de spil, Steam stadig lærer om, på pc'en og i telefonapps, med sin egen nedtælling og egne mål. Tryk på en linje på telefonen for at skifte.
- **(2.7.6) Samlet spilletid med op til 20 decimaler:** Fra den fjerde deles den op i timer, minutter, sekunder, millisekunder og så videre ned til attosekunder. Den tæller live, på pc'en og i telefonapps.
- **Ærlig om spøgen:** Steam tæller kun minutter, programmet tæller videre derfra. Dets ur slutter ved nanosekunder. De tre trin derunder er rent show, og det siger indstillingen også.
- **(2.8.4) Nedtælling uden felter:** Tiden til næste mål skrives nu som den samlede spilletid, som én enkel linje: 3 dage · 21 t · 47 min · 49 s. Hele området er mere kompakt.
- **(2.8.4) To mål på én gang:** Ved siden af det næste mål løber en anden nedtælling til et fjernt, 100.000 timer, medmindre du ændrer det (*Indstillinger → Placeringsjæger → Andet mål ved siden af, i timer*, 0 = fra). I et smalt vindue står de to under hinanden.
- **(2.8.4) Det samlede tal i dage:** Under den samlede spilletid læser du »= 730,4 dage i alt«. Det er den samme tid omregnet, ikke noget, der skal lægges til. Hvis du vil, deles den op i dage, timer, minutter og sekunder, eller den slås fra (*Omregn den samlede spilletid til dage nedenunder*).
- **iPhone-app:** De samlede timer viser to decimaler og tæller live, med den samme kontakt til betalte spil.

## Anslået tid (ETA)

Programmet lærer, hvor hurtigt det virkelig arbejder, og hvornår din pc som regel er tændt. Sluttidspunktet er en rigtig dato. Hold musen over ETA-feltet for at se, hvordan det er beregnet.

**Samlet resttid (alle tilstande)** (1.0.7): Striben øverst på Oversigt samler Gratispakker, Præstationer og Spilletid. De kører side om side, så det samlede tal er det øjeblik, hvor den langsomste tilstand – *flaskehalsen* – er færdig, ikke summen. Hentede spil låses først op og idles bagefter; Præstationer og Spilletid deler Steams 32 pladser. Når intet kører, viser den på forhånd de trin i Gratispakker, du har sat hak ved.
