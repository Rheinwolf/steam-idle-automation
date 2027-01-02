# Spēles laiks ⏱

## Spēles laiks tiek salikts no blokiem, savā lapā (3.1.7)

Plāns sastāv no blokiem, kas darbojas cits pēc cita. Katrs bloks nosaka, kuras spēles, cik ilgi un kādā secībā.

- **Kuras spēles?** Visas spēles / Maksas spēles / Bezmaksas spēles
- **Cik ilgi?** Fiksēti: līdz katrai spēlei ir … stundas / Nejauši: katrai spēlei savas stundas no … līdz … / Katra spēle … stundas, lai cik tai jau būtu / Līdz cena par stundu ir pietiekami zema / Cena par stundu, spēles bez cenas fiksēti / Tik ilgi, cik vajag, lai spēli pabeigtu / Tikai dažas minūtes, lai neviena nepaliktu “nekad nespēlēta” / Līdz es apturu
- **Un pēc tam?** Nākamais bloks tikai tad, kad visas ir pabeigtas / Nākamais bloks brīvās vietas izmanto uzreiz

- **Bloki gara iestatījumu saraksta vietā:** kas darbojas, cik ilgi un kādā secībā, tagad iestata pašā spēles laika lapā. Plāns sastāv no blokiem, kas darbojas cits pēc cita, piemēram: vispirms maksas spēles līdz 36 līdz 384 stundām, tad katra bezmaksas spēle līdz 10 stundām. Varat glabāt vairākus plānus un starp tiem pārslēgties.
- **Nejaušas stundas, kas izskatās īstas:** katra spēle dabū savu mērķi starp diviem jūsu izvēlētiem skaitļiem, no 1 minūtes līdz 1 miljonam stundu. To izlozē mazs neironu tīkls, kas mācījies no īstiem spēles laikiem: vairums spēļu turas apakšgalā, dažas kļūst par mīļākajām. Tas zina arī 4623 spēļu parasto iziešanas laiku. Viss ir programmā, internetā nekas netiek vaicāts.
- **Jauna secība:** vispirms lielākais progress, skaitīts procentos no mērķa.
- **Jūsu iestatījumi pārceļas paši:** pirmā palaišana tos pārvērš plānā, kas dara to pašu, ko iepriekš. Vecais fails paliek blakus kā `config.before-plans.json`. Katram Steam kontam ir savs kauliņš.
- **Android un iPhone:** tie paši bloki atveras no lietotnes spēles laika lapas.

## Paslēpiet atsevišķas spēles katrā sarakstā (3.2.2)

- **Prom no acīm:** noklikšķiniet uz spēles ar labo pogu un izvēlieties “Paslēpt spēli”. Tā pazūd no sarakstiem, un dažas sekundes to var dabūt atpakaļ ar vienu klikšķi. Rinda zem saraksta pasaka, cik spēļu ir paslēpts, un atver lapu, kurā daudzas var paslēpt vai parādīt uzreiz.
- **Tā darbojas tālāk:** paslēpta spēle joprojām idlo un joprojām skaitās kopsummās. Ar to tā atšķiras no izņēmumu saraksta, kas spēli aptur, bet turpina rādīt.
- **Jūsu izvēle:** slēpiet tikai dažās vietās (spēles laiks un sasniegumi; statistika, pārskati un rīki; saglabājumi, ekrānuzņēmumi un darbnīca; tālrunis, balss un MI), rādiet paslēptu spēli, kamēr tā darbojas, lieciet paslēptās spēles pilnīgi mierā vai izņemiet tās no kopsummām. Katram Steam kontam ir savas paslēptās spēles.
- **Android un iPhone:** pieskarieties spēlei, tad “Paslēpt spēli”. Lapa *Saraksti* rāda, cik ir paslēpts, un atgriež vienu vai visas.

## Kā tas darbojas

Katrai spēlei programma palaiž mazu, neredzamu palīgprocesu. Palīgs caur paša Steam bibliotēku pasaka Steam: “es esmu spēle 12345” – Steam rāda, ka spēle *darbojas*, un skaita spēles laiku. Īstā spēle nekad netiek palaista, nekas netiek lejupielādēts, spēlei pat nav jābūt instalētai.

Kā mētelis uz krēsla kafejnīcā: vieta skaitās aizņemta, kaut gan neviens neēd.

## Kuras spēles darbojas?

Rindā ir visa jūsu bibliotēka – pirktās spēles, bezmaksas licences, instalētās programmas/rīki un ar roku pievienotie AppID – **mīnus**:

- spēles, kas jau sasniegušas **mērķa spēles laiku**,
- spēles **izņēmumu sarakstā** (pēc noklusējuma pretkrāpšanas/daudzspēlētāju),
- spēles, ko vēl var **atdot** (atdošanas aizsardzība, skatiet zemāk),
- spēles, ko izlaidāt ar labo klikšķi.

- **Cilnes virs spēles laika saraksta:** *Visas*, *Atvērtās*, *Pabeigtās* un *Izlaistās*, katra ar savu spēļu skaitu, tāpat kā sasniegumos un bezmaksas pakotnēs.
- **Vienmēr tiešraidē:** spēle, kas sasniedz mērķi, pati pāriet no atlikušajām pie gatavajām. Izvēlētā secība paliek, un spēles laiks un sasniegumi katrs atceras savu cilni.

## Mērķis un robežas

| Iestatījums | Nozīme |
|---|---|
| Mērķa spēles laiks (`skip_above_hours`) | katra spēle darbojas, līdz tai ir tik daudz stundu (un ~6 minūtes rezervei), tad apstājas. `0` = bez mērķa |
| Stundas spēlei (`hours_per_game`) | augšējā robeža vienai izpildei, `0` = bez robežas |
| Spēles reizē (`max_parallel`) | 1–32, noklusējums 30 |
| Secība (`playtime_order`) | vispirms vismazāk atlikušo stundu (noklusējums), visvairāk atlikušo, nosaukums A–Z / Z–A, nejauši |
| Mērķa režīms (`target_mode`) | `hours` = viens fiksēts mērķis, `price` = katrai spēlei, līdz tās **cena par stundu** sasniedz mērķi (kopš 0.8.3) |

**Cena par stundu (0.8.3):** spēle, kas maksāja 0,49 €, darbojas, līdz 0,49 € ÷ stundas noapaļojas uz 0,00 € → 98 h. Augšējā robeža (`price_max_hours`) neļauj dārgām spēlēm prasīt tūkstošiem stundu. Cenu avoti: parastā Steam cena, pašreizējā cena, visu laiku zemākā cena (IsThereAnyDeal, sava bezmaksas atslēga) vai jūsu pašu cenas (labais klikšķis › *Iestatīt savu cenu* vai CSV imports).

**Apvienots (1.0.8):** `target_mode` = `combo` spēles ar cenu idlo līdz cenas par stundu mērķim, bet visu bez cenas (bezmaksas spēles, programmas, rīkus) līdz fiksētajam mērķa spēles laikam. Ar mērķa spēles laiku 0 darbojas tikai spēles ar cenu.

**Idlot tik ilgi, cik cilvēkiem vajag, lai spēli pabeigtu (1.6.4, `target_mode` = `beat`):** katra spēle darbojas, līdz tai ir laiks, kas cilvēkiem vajadzīgs, lai to pabeigtu: stāsts, stāsts ar papildinājumiem vai 100 %. To pielāgo procenti, papildu stundas un apakšējā un augšējā robeža. No IGDB, Twitch spēļu datubāzes, ar jūsu bezmaksas atslēgu, vai no jums: labais klikšķis uz spēles vai CSV faila imports. Jūsu pašu laiki vienmēr ir pārāki. HowLongToBeat programmām savus laikus lasīt neļauj, tāpēc labā klikšķa izvēlne tikai atver tā meklēšanu pārlūkā.

**Maiņa tiešraidē (1.0.8):** visus četrus mērķa veidus (fiksēts spēles laiks, bezgalīgi ar abām vērtībām 0, cena par stundu, apvienots) var pārslēgt, kamēr spēles laiks darbojas; programma vispirms pajautā un tad restartē tikai tās darbojošās spēles, kurām mainās atlikušais laiks.

## Kopīgas vietas (spēles laiks + sasniegumi) (1.6.6)

Spēles laiks aizpilda visas vietas. Kad gaida spēles ar jauniem sasniegumiem, pauzi ietur tik spēles laika spēļu, cik vajag, sasniegumi tiek atbloķēti, un vieta atgriežas. Jādarbojas abiem režīmiem.

- **Pēc noklusējuma izslēgts, viss pielāgojams:** vietu skaits, kura spēle atbrīvo vietu (pēc noklusējuma vistālāk no sava mērķa), no cik gaidošām spēlēm, aizsardzība gandrīz pabeigtām spēlēm, cik drīz vieta atgriežas, un papildu ierobežojums lēnai atbloķēšanai. Vairākas sasniegumu spēles reizē aizņemas tikpat daudz vietu. Pauzētās spēles turpina pirmās (`slot_share*` failā `config.json`).
- Ja gaidošā spēle pati idlo, tā izmanto savu vietu.
- Visas 32 vietas ir aizņemtas: spēle, ko sākat pats, neuzskaita spēles laiku. Samaziniet skaitu vai ieslēdziet pauzi, kamēr spēlējat.

### Sasniegumiem vietu atbrīvo īstā spēle (2.2.7)

- **Gandrīz pabeigta spēle vairs negaida:** kamēr spēles laiks aizdod vietas sasniegumiem, tagad vienmēr pauzē tā spēle, kas ir vistālāk no sava mērķa. Pēc restartēšanas, piemēram, atjauninājuma dēļ, spēle ar dažām atlikušām minūtēm varēja gaidīt, kamēr darbojās cita ar daudzām atlikušām stundām. Tagad abas samainās vietām, un pauzētā spēle turpina pirmā, tiklīdz vieta ir brīva. Spēles, ko sākāt ar roku, savu vietu patur.
- **Noklusējums visiem:** *Vistālāk no sava mērķa* ir noklusējums spēlei, kas atbrīvo vietu, arī jaunās instalācijās. Ja iestatījumos izvēlējāties citu spēli vai citu secību, tā paliek un nekas netiek mainīts vietām.

## Spēlēšanas saraksti un tikai maksas spēles (2.0.8)

Spēlēšanas sarakstā ietilpst līdz 32 iecienītām spēlēm. Viena poga tās palaiž, un tās darbojas, līdz tās apturat. Steam vienlaikus ieskaita ne vairāk kā 32 spēles.

- **Spēlēšanas saraksti:** salieciet līdz 32 mīļākajām spēlēm sarakstā ar nosaukumu, nospiediet vienu pogu, un tās darbojas, līdz tās apturat. Sarakstu var būt, cik gribat; labais klikšķis uz spēles to pievieno sarakstam.
- **Tikai maksas spēles:** spēles laiks tad ņem tikai spēles, kurām ir cena, no Steam vai jūsu ievadīta. Bezmaksas spēles, nosaukumi bez cenas un no ģimenes aizņemtas spēles paliek ārpusē.
- **Jūsu izvēle:** saraksts var darboties nevis līdz apturēšanai, bet līdz noteiktam stundu skaitam katrā spēlē. Secību, spēļu skaitu vienlaikus un izņēmumu sarakstu var noteikt katram sarakstam. Pārslēgties var arī, kamēr spēles darbojas.
- **Kas darbojas:** *Visa bibliotēka* / *Tikai maksas spēles* / *Spēlēšanas saraksti* → *Rediģēt spēlēšanas sarakstus …* → *Sākt šo tagad*
- **Cik ilgi:**
  - līdz apturat
  - līdz katrai spēlei ir X h
  - X h katrai spēlei, tad stop
  - mērķis no iestatījumiem
- **Darbināt arī spēles no izņēmumu saraksta:** Uzmanību: tajā sarakstā ir tiešsaistes spēles ar pretkrāpšanas aizsardzību, piemēram, Counter-Strike 2. Tās paliek ārā, ja vien negribat citādi.

## Bezmaksas un maksas spēles idlo viena aiz otras, un pirmo sarakstu izvēlaties jūs (3.0.3)

- **Divas tabulas, viena virs otras:** pie “Kas darbojas” tagad ir “Vispirms bezmaksas spēles, tad maksas spēles” un “Vispirms maksas spēles, tad bezmaksas spēles”. Katram veidam ir sava tabula, tie nekad netiek jaukti. Apakšējā sākas tikai tad, kad augšējā ir galā. Jūsu izvēlētā secība, piemēram, vispirms tuvākās mērķim, ir spēkā katrā tabulā.
- **Tikai viens veids:** jauns ir “Tikai bezmaksas spēles” blakus “Tikai maksas spēles”.
- **Katru spēli dažas minūtes paspēlēt:** neviena spēle vairs nepaliek starp “Nekad nespēlētas”. Katra darbojas, līdz tai ir 5 minūtes, tad sākas nākamā. Minūtes iestatāt pats (1 līdz 600) sadaļā Iestatījumi → Spēles laiks, un tas darbojas tikai bezmaksas vai tikai maksas spēlēm vai vienam veidam pēc otra.
- **Uzreiz vajadzīgais saraksts:** Iestatījumi → Vispārīgi → “Skata pirmais saraksts” nosaka, kura cilne ir izvēlēta, kad pārslēdzaties uz spēles laiku, sasniegumiem vai bezmaksas pakotnēm. Sākumā tā ir “Visas”; izvēlieties “Atvērtās”, un vairs nekad nebūs jāpārklikšķina. Katram skatam var būt savs, un tālruņa lietotne seko.
- **Savi noteikumi:** izvēlieties, kur pieder spēles bez cenas un no ģimenes aizņemtās spēles un vai apakšējā tabula drīkst izmantot vietas, ko augšējā atstāj tukšas. Līniju starp tabulām var vilkt.

## Ko es šodien spēlēju? (2.8.0)

Kauliņš izvēlas kaut ko no jūsu bibliotēkas, lai jūs reiz paspēlētu, nevis tikai idlotu. Kas drīkst uzkrist, izlemjat jūs.

- **Izšķir kauliņš:** jaunā poga spēles laika lapā nejauši izlozē vienu līdz sešas spēles un rāda attēlu, jūsu stundas, iziešanas laiku un atsauksmes. No turienes spēlējat vai instalējat, atverat veikala lapu, idlojat spēli vai liekat to spēlēšanas sarakstā. “Nekad vairs” spēli izslēdz pavisam.
- **Skaitās tikai īsta spēlēšana:** laiks, ko idloja šī programma, tiek atņemts. Tāpēc spēle ar 100 idlotām stundām, ko nekad neesat redzējis, joprojām skaitās “nekad īsti nespēlētas”.
- **Kauliņu pielādējat jūs:** jaunas, iesāktas vai aizmirstas spēles, vienatnē vai kopā, žanrs, iziešanas laiks, atsauksmes, instalētas vai ne. Sadaļā “Papildu” ir tas, kas uzkrīt biežāk, cik ilgi ieteikums neatkārtojas, un savi nosacījumi kā kolekciju kārtulās.
- **Labi zināt:** iziešanas laikiem vajag jūsu pašu bezmaksas IGDB atslēgu. Spēles, par kurām trūkst datu, piedalās tikai pēc pieprasījuma. Atņemt var tikai šīs programmas pierakstīto idlošanu, ne citu rīku.

## Pašiznīcināšanās režīms (2.6.6)

- **Visa bibliotēka uzreiz, pa īstam:** *Spēles laiks → Kas darbojas → Pašiznīcināšanās režīms* vai sarkanā poga tālruņa lietotnes pirmajā lapā. Ugunssarkans brīdinājums rāda, cik spēļu tas ir jums, un “Sākt” paliek bloķēts vismaz 120 sekundes, datorā un tālrunī. Laiku mēra pats dators.
- **Žurnāls, kas pārdzīvo avāriju:** katra rinda nonāk tieši diskā: katra spēle, kas sākas, kā arī atmiņa, procesors un turi katru sekundi. Pēc avārijas programma rāda, cik ilgi dators izdzīvoja, cik spēļu darbojās un kura bija pēdējā.
- **Drošības tīkls:** pirms sākuma programma nokopē iestatījumus, sarakstus un datubāzes. “Apturēt visu” darbojas vienmēr, arī no tālruņa. Režīms nekad nesākas un neturpinās pats pēc avārijas, restartēšanas vai atjauninājuma, un tas neatbloķē sasniegumus.
- Šī nav simulācija. Jūsu spēles laiks varbūt tiek saglabāts, bet dators var sastingt vai nobrukt ar zilo ekrānu. PIRMS sākat, saglabājiet visu un aizveriet visas citas programmas. Ir zināms, ka Steam vienlaikus skaita 32 spēles. Vai tas skaita vairāk, nav pierādīts. Spēles, ko izslēdzāt, aizņēmāties vai vēl varētu atdot, paliek ārpusē.

### Pašiznīcināšanās režīms: instalētās spēles pa īstam, un neviens tālrunis to nedrīkst sākt (3.0.2)

- **Tagad arī pa īstam:** pie “Pašiznīcināšanās veids” izvēlaties, kas sākas: “Idlo visa bibliotēka” (kā līdz šim), “Visas instalētās spēles pa īstam” vai “Abi: instalētās pa īstam, pārējās idlo”. Īstās spēles atveras ar logiem, grafiku un skaņu. Apturēšana tās aizver, ja vajag, ar varu: nesaglabātais progress ir zudis.
- **Neviens tālrunis to nedrīkst sākt, pat administratora tālrunis ne:** tā tas ir no sākuma. Sarkanā brīdinājuma vietā tālrunis rāda zaļu lapu: “Fū, paveicās! No attāluma šo režīmu sākt nevar. Jūsu dators dzīvo tālāk.” To var atļaut tikai dators ar “Tālruņi drīkst sākt šo režīmu”. Apturēt var vienmēr.
- **Ja to atļaujat, brīdina abi:** sarkanais brīdinājums tālrunī paliek, kāds bija. To rāda arī dators, ar tālruņa nosaukumu, taimeri un pogu “Atmīnēt”.
- “Pa īstam” nozīmē: Steam sāk spēli tā, it kā jūs būtu noklikšķinājuši uz “Spēlēt”. Programmas, rīki un spēles, kurām vēl vajag atjauninājumu, paliek ārpusē, tāpat kā viss, ko neļauj aizsardzība. Spēles, kas darbojas caur citu palaidēju, iespējams, būs jāaizver pašiem.

## 33. spēli sākat pats (1.9.9)

- **33. spēli sākat pats:** Steam vienlaikus skaita ne vairāk kā 32 spēles. Ja idlošana tās visas izmanto un jūs sākat vēl vienu, Windows paziņojums, tālruņa lietotne un žurnāls to tagad pasaka, jo jūsu paša spēle var nedabūt spēles laiku.
- **Atbrīvot vietu (pēc izvēles):** ja gribat, idlotā spēle, kas ir vistālāk no sava mērķa, pakāpjas malā. Tā patur savas stundas un turpina, tiklīdz aizverat savu spēli. Kura spēle iet, no cik spēlēm, cik drīz un cik bieži jums to saka: viss iestatāms.
- Steam vienlaikus ieskaita ne vairāk kā 32 spēles, tāpēc jūsu pašu spēle var nesaņemt spēles laiku. Kamēr darbojas pilnekrāna spēle, Windows ziņojumus var aizturēt; tad tos atradīsiet paziņojumu centrā.
- Ieslēgts “Pauze, kamēr spēlēju pats”: tad visas idlotās spēles tik un tā ietur pauzi.

### Paliek 32 spēles, arī ja vienu sākat pats (2.1.7)

- **Vieta pati no sevis:** ja sākat spēli, kad visas 32 vietas ir aizņemtas, idlotā spēle, kas ir vistālāk no sava mērķa, tagad pakāpjas malā pati, parasti dažu sekunžu laikā. Jūsu spēle un idlotās kopā atkal ir 32, un saraksts to rāda. Kad savu spēli aizverat, idlotā turpina ar savām stundām. Ja ir ieslēgts “Pauze, kamēr spēlēju pats”, kā līdz šim pauzē visas idlotās spēles.
- **Jūsu iestatījumi nāk līdzi:** līdz šim programma jums to tikai pateica, ja vien to nebijāt mainījis. Pirmajā startā katra instalācija vienreiz tiek pārslēgta uz vietas atbrīvošanu. Ja labāk gribat tikai ziņojumu, iestatījumos izvēlieties *Tikai pateikt man*; šī izvēle tad paliek.
- **Vairs nav 33 pēc atjauninājuma:** pēc restartēšanas atjauninājuma dēļ spēles laiks vietu sasniegumu spēlei, kas vēl darbojās, atdeva citai, tāpēc brīdi darbojās 33. Spēles, kas turpina pāri atjauninājumam, tagad savas vietas patur.

## Steam ģimenes spēles (1.6.9)

- **Redziet, kuram spēle pieder:** spēles, ko jums aizdod Steam ģimene, tagad bibliotēkā ir ar savu īpašnieku. Tabula rāda, kuram cik daudz pieder, kurš cik dala un aizņemas, un kuras no jūsu spēlēm ģimene nevar spēlēt un kāpēc.
- **Aizņemtu spēļu idlošana pēc noklusējuma ir izslēgta:** darbojoša aizņemta spēle aizņem ģimenes eksemplāru. Kad to ieslēdz, programma liek mierā spēles, ko citi spēlējuši pēdējās 14 dienās, ja vien eksemplārs nav brīvs. Dienas, eksemplārus, spēles vienlaikus un izlaižamos dalībniekus var iestatīt, un sasniegumiem ir savs slēdzis (`family_*` failā `config.json`).
- **Mainīta uzvedība:** aizņemtas spēles, kas bija instalētas, agrāk nemanot darbojās līdzi. Tagad tās gaida, līdz to atļaujat. Vienu spēli sākt ar roku var vienmēr.
- **Tikai lasa:** programma nevienu neuzaicina, neizņem un neko neapstiprina. Tai vajag Steam pierakstīšanos, un Steam nepasaka, kurš spēlē tieši tagad. Līdz šim pārbaudīts tikai ar atdarinātām atbildēm, ne ar īstu ģimeni.
- Sasniegumi un spēles laiks skaitās jūsu, nevis īpašnieka kontā. Daudzspēlētāju spēles ar pretkrāpšanas aizsardzību lieciet mierā: bloķēšana par krāpšanos skar arī īpašnieku.
- Eksemplāri skaitās: ja ģimenei ir vairāk eksemplāru, nekā citi nesen spēlējuši, viens ir brīvs un spēle drīkst darboties.

## Kamēr darbojas

- Saraksts rāda katru spēli ar *stundas tagad / mērķis*, atlikušo laiku un statusu (darbojas, gaida, pabeigta).
- **Automātiskā atsvaidzināšana** (noklusējums ik pēc 3 minūtēm) pārlādē bibliotēku, tāpēc tikko aktivizētās spēles pievienojas automātiski.
- **Gaidstāve:** kad viss ir pabeigts, izpilde gaida jaunas spēles, nevis beidzas (`watch_for_new_games`).
- **Pauze, kamēr spēlējat** (0.7.2): ja pats palaižat īstu spēli, idlošana pauzē un pēc tam turpina.
- **Spēlēšana citā ierīcē** (1.5.2): Idlošana pauzē, kad spēle darbojas jūsu Steam Deck, klēpjdatorā vai otrā datorā, un turpina divas minūtes pēc tās aizvēršanas. Spēles, ko idlo pati šī programma, nekad neskaitās, kaut gan Steam arī tās rāda kā spēlētas.
- **Labais klikšķis** uz spēles: sākt tikai šo, izlaist, atvērt veikala lapu, kopēt AppID, iestatīt savu cenu.

## Signālstieple: spēles laika uzraudzība (1.9.4)

- **Pamana pati:** ik pēc 10 minūtēm programma vaicā Steam par savām stundām. Tā paceļ balsi, ja divas stundas nekas nenāk klāt, kaut gan spēles darbojas, ja atsevišķas spēles tiek izlaistas vai ja programma un Steam atšķiras par vairāk nekā 3 stundām. Ziņojums nonāk žurnālā, datorā un tālrunī, un pēc tam seko atsaukums.
- **Gandrīz bez maldīgas trauksmes:** Steam bieži ziņo vēlu. Tāpēc skaitās tikai īstais darbības laiks, trauksmei vajag vairākas pārbaudes pēc kārtas, pauze, guļošs dators vai trūkstošas Steam atbildes gaidīšanu sāk no jauna, un programma iemācās, cik vēlu Steam parasti ir.
- **Izlemjat jūs:** visas robežas ir iestatījumos zem “Signālstieple”. Vajag Steam Web API atslēgu; aizņemtas ģimenes spēles pārbaudīt nevar.

### Signālstieple: cik trūkst, kāpēc un kā to salabot (2.8.6)

- **Vairs nekāda “kaut kas nav kārtībā”:** signālstieple nosauc katru skarto spēli ar stundām programmā, stundām platformā Steam, nobīdi starp tām un laiku, kopš kura Steam vairs neskaita. Zem tā ir iespējamais cēlonis, piemēram, interneta pārtraukums ar saviem laikiem, datorā un tālrunī.
- **Labošana ar vienu pieskārienu:** “Restartēt spēli” spēli beidz, sāk no jauna un atgūst trūkstošo laiku. Ar “Salabot pašai” programma to dara viena pati, ne vairāk kā divreiz katrai spēlei; tad tā pasaka, kas vēl palīdz. Abus var izslēgt, un lapa rāda, kas tika salabots un vai Steam atkal skaita.
- **Agrāka trauksme:** programmas atjauninājums vairs nesāk gaidīšanu no jauna. Spēlei, kas jau ir beigusies, trauksmei pietiek ar 30 trūkstošām minūtēm trīs stundu vietā. Abas robežas ir iestatījumos.

## Interneta pārtraukums: turpināt darboties, pēc tam salīdzināt (2.5.1)

- **Saglabā mieru:** kad internets pazūd, programma to pamana, nevis žēlojas. Spēles un sasniegumi turpina darboties, gaida tikai bezmaksas pakotnes. Reizi minūtē (iestatāms, 1–60) tā paskatās, vai internets ir atpakaļ.
- **Pēc tam kontrolsaraksts:** kad dators atkal ir tiešsaistē, programma salīdzina ar Steam, vai spēles laiks un sasniegumi nonāca galā, un atgūst trūkstošo. Tā mēra, nevis sola: Valve raksta, ka sasniegumi tiek nosūtīti vēlāk, bet par spēles laiku neko nesaka.
- **Informācijas dēlis tālrunī:** kad nākamreiz atverat tālruņa lietotni, pār to vienreiz uzguļas dēlis: cik ilgi dators bija prom, kas darbojās tālāk un kas nonāca galā. Ziņojums pasaka, kad dators ir atpakaļ un kā beidzās salīdzināšana.
- **Maldīgā trauksme ir prom:** pārtraukuma laikā programma pašas testa savienojumu noturēja par jūsu palaistu spēli (“Spacewar”) un katru minūti restartēja citu spēli.

### Atzīmējiet interneta pārtraukumus kā izlasītus, uzmeklējiet tos vēlāk un redziet visas IP adreses (2.8.5)

- **Atzīmēts nozīmē prom:** piezīmei par pārtraukumu ir poga “Atzīmēt kā izlasītu”. Pēc tam tā pazūd no pārskata, datorā un katrā tālrunī. Agrāk tā palika veselu dienu.
- **Pārtraukumu vēsture:** dators pieraksta, kad interneta nebija, cik ilgi un vai pēc tam viss nonāca platformā Steam. Dators un tālrunis to rāda sadaļā “Internets un IP adreses” ar skaitu, kopējo laiku un garāko. Cik ilgi to glabāt, vai skaitās īsi pārtraukumi un vai to vispār pierakstīt, nosakāt jūs (*Iestatījumi → Kešatmiņa*).
- **Kurai ierīcei kura IP:** tā pati lapa uzskaita jūsu datora un tālruņu adreses: mājas tīkls, mobilais tīkls, VPN un adrese, ko redz internets, ar tās valsti. Pieskāriens to nokopē. Adresi internetā nosauc Cloudflare; to var izslēgt.

## Aizsardzība

- **Atdošanas aizsardzība** (0.6.3): spēles, kas pirktas pirms mazāk nekā 14 dienām **un** spēlētas mazāk nekā 2 stundas, netiek aiztiktas, tāpēc idlošana nekad nemaksā jums tiesības atdot.
- **Izņēmumu saraksts:** spēles ar pretkrāpšanas aizsardzību nekad netiek sāktas.
- Steam vienam kontam atļauj 32 spēles reizē; programma to nekad nepārsniedz.

## Datora miegs (2.7.9)

Kamēr kaut kas darbojas, dators pats neaizmieg. Kad viss ir pabeigts, tas pēc vēlēšanās var doties gulēt.

- **Vairs nekādas snaudas:** kamēr darbojas spēles laiks, sasniegumi, bezmaksas pakotnes vai kolekcijas kārtis, dators pats neiemieg. Ekrāns joprojām drīkst izslēgties, un, tiklīdz darbs galā, dators drīkst iemigt kā parasti. Ar akumulatoru tas ir izslēgts.
- **Skaitās arī pārdošana (3.2.8):** kamēr jūsu inventārs tiek izlikts tirgū, dators ne iemieg, ne pats izslēdzas.
- **Un tad gaismu ārā, ja lūdzat:** kad viss ir pabeigts, dators var iemigt, pāriet hibernācijā vai izslēgties. Pēc noklusējuma izslēgts (*Iestatījumi → Datora miegs*), un pēc vienas reizes tas atkal izslēdzas pats, ja vien negribat to katru reizi.
- **Nekas nepazūd:** vispirms 10 minūtes neviens nedrīkst aiztikt peli un tastatūru, tad logs visam priekšā skaita atpakaļ no 2 minūtēm: atcelt, vēlāk vai tagad. Neviena programma nekad netiek aizvērta ar varu; ja kaut kas nav saglabāts, Windows pajautā un dators paliek ieslēgts.
- **Saudzīgi:** tas gaida, kamēr spēlējat, kamēr cita programma tur datoru nomodā (filma, lejupielāde) un, ja gribat, noteiktās stundās. Izpildes, ko apturējāt pats, neskaitās kā pabeigtas. To atceļ arī “Apturēt visu” tālrunī.
- **Labi zināt:** aizvērt vāku vai pašam izvēlēties miegu var vienmēr. Sistēmā Linux izslēgšana darbojas tikai ar GNOME un KDE, jo citas darbvirsmas vispirms nepajautā atvērtajām programmām; macOS hibernācijas nav.

## Neredzams draugiem (3.2.9)

- Kamēr spēles tiek idlotas, Steam jūs draugiem rāda kā bezsaistē. Pēc tam atgriežas jūsu iepriekšējais statuss. Jūsu profilā tas neko nemaina: stundas un nesen spēlētās spēles tur paliek redzamas, kā to atļauj jūsu privātuma iestatījumi.
- **Paslēpts, pirms sākas pirmā spēle:** vispirms mainās jūsu statuss, spēles seko. Pēc pēdējās spēles vecais statuss atgriežas, pat ja programma pa vidu avarēja vai tika aizvērta.
- **Izslēgts, līdz to ieslēdzat:** *Iestatījumi → Neredzams draugiem*. Izvēlaties neredzams vai bezsaistē, statusu pēc tam, kuriem režīmiem un starp kurām stundām. Statuss, ko maināt pats, paliek.
- “Kā iepriekš” darbojas tikai tad, ja Steam programmai pasaka jūsu statusu. Ja nepasaka, nekas netiek slēpts, un žurnālā tas ir pateikts. Fiksēts statuss darbojas vienmēr.
- **Arī Android un iPhone:** spēles laika un sasniegumu lapas rāda, vai esat paslēpts, un “Parādīt mani tagad” vai “Atkal mani paslēpt” to maina šai izpildei. Arī tālrunī ir visi iestatījumi.
- Citādi pirmā spēle gaida ne ilgāk kā 12 sekundes un sākas arī tad, ja Steam nepiekrīt. (*Sākt spēles tikai tad, kad esmu paslēpts*)

## Samaksātās cenas (3.3.0)

- Nolasa no Steam jūsu pirkumu vēsturi, lai cena par stundu rēķinātu ar to, ko tiešām samaksājāt. Tam vajag pierakstīšanos tīmeklī (sessionid un steamLoginSecure). Programma tikai lasa: tā nekad neko nepērk un neatdod, un saraksts paliek šajā datorā.
- **Cena par stundu beidzot rēķina ar jūsu naudu:** kā cenas avotu izvēlieties “Cik tiešām samaksāju (pirkumu vēsture)”, un mērķis un statistika izmanto to, ko samaksājāt izpārdošanā, nevis pilno cenu. Ja programma kādu nosaukumu neatpazīst, vienreiz pasakāt tai, kura spēle tā ir.
- Steam rāda tikai groza kopsummu. Programma to sadala un šādas cenas atzīmē kā aplēsi (≈).
- **Atdošana acu priekšā:** Steam spēli ņem atpakaļ 14 dienu laikā un ar mazāk nekā 2 spēles laika stundām. Saraksts rāda pēdējo dienu, un programma pabrīdina, pirms tas beidzas vai kad tāda spēle kļuvusi daudz lētāka. Lemjat un programmā Steam klikšķināt jūs pats.
- **Arī Android un iPhone:** lapa “Samaksātās cenas” bibliotēkā rāda summas, pirkumus un termiņus, ar meklēšanu un filtriem. To redz tikai administratora tālruņi, ja datorā neizvēlaties citādi, un tālrunis neko nepatur.

## Cik idlošana maksā elektrībā (3.0.9)

- **Skaidra summa sajūtas vietā:** statistikas lapa datorā un lapa *Spēles laiks* tālrunī rāda, cik idlošana maksā šodien, 7 dienās, šomēnes, šogad un kopā. Skaitās arī jau pierakstītās stundas. Daudzas spēles uzreiz joprojām ir viens dators, tāpēc tā patēriņu skaita tikai vienreiz.
- **Aplēse, un tā arī atzīmēta:** programma nevar izmērīt patēriņu. Tā sāk ar tipiskām vērtībām (60 W, 0,373 € par kWh) un to pasaka, līdz ievadāt savas. Ja kādu vērtību maināt, pagātne tiek pārrēķināta.
- **Ja dators tik un tā ir ieslēgts:** tad skaitās tikai tie daži idlošanas papildu vati, vienmēr vai jūsu izvēlētajās stundās un dienās. Iespējama otra cena nakts tarifam, un ir 30 valūtas.

## Viena poga aptur visu (1.9.7)

- **Apturēt visu:** ar vienu klikšķi beidz visu darbu: spēles, sasniegumus, bezmaksas pakotnes, kolekcijas kārtis, meklēšanu un lejupielādes. Programma paliek atvērta, un automātiskie starti atpūšas, līdz kaut ko sākat pats.
- **Apturēt visu un iziet:** visu kārtīgi pabeidz, saglabā un tad programmu aizver pavisam, ar visu, kas ir fonā. Atšķirībā no X tā nekad tikai nepārvietojas blakus pulkstenim.
- **Jūsu izvēle:** kas tiek apturēts, vai vispirms pajautāt, cik ilgi atpūšas automātiskie starti un cik laika spēlēm ir aizvērties. Abas pogas ir arī ikonas izvēlnē blakus pulkstenim.

## 🏆 Rangu mednieks (1.9.5)

- **Kopējais spēles laiks ar atpakaļskaitīšanu tiešraidē:** statistikas lapa bezsaistē saskaita visas jūsu bibliotēkas stundas un līdz sekundei skaita atpakaļ līdz nākamajam mērķim: 10 000, 20 000, 50 000 … vai viens ik pēc 2000 stundām, kā gribat. Atpakaļskaitīšana kustas tikai tad, kad darbojas spēles.
- **Jūsu īstais temps:** programma mēra, cik stundu dienā tiešām sanāk, nevis pieņem 32 spēles visu diennakti. Ja jūsu spēles laika mērķis tiks sasniegts pirms nākamā lielā mērķa, tā to pasaka. Klāt nāk ranga tituls, no “Jauniņais” līdz “Pulksteņu pavēlnieks”.
- **Jūsu vieta Steam Ladder (2.1.2):** ar savu Steam Ladder atslēgu redzat arī savu rangu pasaulē, reģionā un valstī un to, ko un kad apsteigsiet nākamo. Bez atslēgas viss pārējais darbojas tāpat. Atslēga nāk no jūsu konta vietnē steamladder.com, tiek glabāta šifrēta un nekur citur nenonāk. Pati programma jautā ik pēc 10 minūtēm (pielāgojams, 3.0.0), biežāk tikai ar pogu, un blakus skaitļiem ir saite uz steamladder.com.
- **Rangu mednieks: katra nākamā vieta, arī tālu zem pirmā simta (2.9.2):** Progress katru dienu: programma pie katra skatiena atceras jūsu vietu Steam Ladder. Blakus valstij, reģionam un pasaulei redzat, cik vietu esat ieguvis kopš iepriekšējās dienas (vai nedēļas, mēneša, paša pirmā skatiena). Nākamās vietas: tabula rāda vietas tieši virs jūsējās, cik stundu tās prasa un apmēram kad tur nokļūsiet. Soļus, rindu skaitu un salīdzinājumu var iestatīt, līdz pat katrai atsevišķai vietai. Skaitļi vārdu vietā: Steam Ladder programmai pasaka tikai 100 labāko vārdus. Stundas zemākajām vietām sākumā ir aplēstas, un pēc apmēram dienas tās seko jūsu īstajam kāpumam. Lai jūsu vieta tiešām kustētos, programma pirms skatiena lūdz Steam Ladder no jauna nolasīt jūsu profilu, ne biežāk kā ik pēc 4 stundām; to var izslēgt.
- **Mazas svinības, kad kopējais spēles laiks sasniedz mērķi, datorā un tālrunī (3.0.7):** 20 000 stundu ir tikai vienreiz: kad jūsu kopējais spēles laiks sasniedz mērķi, dators un tālruņa lietotne to pasaka. Katru mērķi svin tieši vienreiz, arī pēc restartēšanas. Ja to pārsniedzāt ne vairāk kā 7 dienas pirms šī atjauninājuma, svinības tiek atgūtas. Tās nemaisās pa kājām: maza piezīme ar pogu “Rādīt attēlu”, nekas vairāk. Tā gaida, kamēr spēlējat pats, un naktī – līdz rītam. Attēls, ar ko dalīties: jūsu stundas, tas, cik dienu tas būtu bez pārtraukuma, datums un spēļu skaits, platumā, kvadrātā vai stāvus. Datorā to saglabājat vai nokopējat, tālrunī kopīgojat. Līdz tam tas paliek jūsu ierīcē. Visi sasniegtie mērķi glabājas sadaļā Sasniegtie mērķi. Jūsu mērķi: 20 000 stundu ir tikai sākums. Sadaļā Iestatījumi → Rangu mednieks → Svinības, sasniedzot mērķi ierakstāt, cik gribat, arī ar nosaukumiem, vai svināt atpakaļskaitīšanas mērķus. Iestatīt var arī konfeti, klusās stundas, krāsas un to, kas ir attēlā.
- **Steam Ladder pavaicāt vēlreiz ar vienu pieskārienu, tālrunī un datorā (3.0.0):** Poga tieši pie skaitļiem: “Vaicāt Steam Ladder vēlreiz” tālrunī ir pie Stundas kopā un datora logā zem jūsu vietām. Tālrunis to nodod datoram, atslēga paliek tur. Valsts, reģions un pasaule uzreiz: ik pēc 10 minūtēm dators ielādē visus trīs. Starp tiem pārslēdzaties pie nākamajām vietām, bez jauna vaicājuma. Jaunas stundas noteiktos laikos: pulksten 0, 4, 8, 12, 16 un 20 programma lūdz Steam Ladder no jauna nolasīt jūsu profilu. Ja tas atsaka, programma mēģina katru minūti. Pirmā reize gaida nākamo no šiem laikiem. Abus intervālus var iestatīt. Ierobežojums acu priekšā: apakšā redzat, cik no 1000 pieprasījumiem stundā šī programma izlietojusi un no kura laika Steam Ladder var nolasīt jaunas stundas. Programma skaita pati savus pieprasījumus, jo Steam Ladder to nepasaka. Pēc “pārāk daudz pieprasījumu” tā stundu ietur pauzi.
- **Panākšanas kalkulators spēles laika rangam vienā spēlē (3.0.8):** Kad jūs kuru apdzīsiet: ierakstiet citu spēlētāju stundas, ja gribat, vairākas uzreiz. Programma rāda, cik ilgi tas prasīs un kurā dienā būsiet priekšā: ja viņi apstājas, ja turpina kā līdz šim un ja spēle viņiem darbojas visu diennakti. Jūsu pašu stundas tur jau ir. Saite rakstīšanas vietā: ielīmējiet publiska Steam profila saiti, tad stundas un pēdējo divu nedēļu tempu dators saņem no paša Steam. Ierakstītām stundām programma tempu izrēķina, tiklīdz dienu vēlāk tās ierakstāt vēlreiz. Tā saka arī “nekad”: spēlei skaitās ne vairāk kā 24 stundas dienā, tāpēc nevienu, kam tā darbojas visu diennakti, nevar panākt. Programma arī brīdina, ja jūsu mērķa spēles laiks spēli apturētu agrāk. Kur tas ir: labais klikšķis uz spēles spēles laika sarakstā → “Panākt rangā …” vai poga “Panākšanas kalkulators” statistikas lapā. Tālrunis rezultātu rāda spēles lapā. Atsevišķu spēļu rangus vietnē steamladder.com programma nelasa; tos atver saite.
- **Rangu mednieks: vietas un stundas vienā sarakstā un skaitļu kartītes augšā (3.0.1):** Viens saraksts divu vietā: nākamās vietas un stundu mērķi ir vienā sarakstā, sakārtoti pēc stundām. Katra rinda vietu un stundas rāda blakus. Mērķim, piemēram, 20 000 h, redzat arī, uz kuru vietu tas ved (≈ = aplēsts). Vieglāk izlasīt šķērsām: katra otrā rinda ir iekrāsota, un rinda zem peles izceļas. Iestatījumi → Rangu mednieks → Iekrāsot vietu un mērķu sarakstu piedāvā rindas, kolonnas, abas vai nevienu. Vispirms pārskats: kartītes ar nosaukumiem, kopējo spēles laiku, konta vērtību un sasniegumiem tagad ir virs rangu mednieka. To var izslēgt (Rādīt skaitļu kartītes virs rangu mednieka). Labāka aplēse: straujš vai lēns kāpums vairs nekropļo vietas tuvu labāko 100 robežai, un katra rinda lieto virs saraksta redzamo tempu.

### Salīdziniet tikai maksas spēles, stundas tiešraidē iPhone (2.4.9)

- **Divas kopsummas viena zem otras:** rangu mednieks tagad rāda tabulu ar visu jūsu bibliotēku un tikai ar maksas spēlēm: stundas, spēles, kas darbojas, temps un nākamais mērķis. Abas skaita katru sekundi.
- **Viens slēdzis visam:** virsraksts, atpakaļskaitīšana un mērķu tabula pārslēdzas starp *Viss* un *Tikai maksas spēles*. Vai spēles, ko vairs nepārdod, skaitās maksas, nosakāt jūs.
- **(2.7.3) Jauns kopsummas skats: “Steam ieskaita”.** Tas izlaiž spēles, par kurām Steam vēl mācās, datorā un tālruņa lietotnēs, ar savu atpakaļskaitīšanu un saviem mērķiem. Lai pārslēgtu, tālrunī pieskarieties rindai.
- **(2.7.6) Kopējais spēles laiks ar līdz pat 20 zīmēm aiz komata:** no ceturtās tas tiek sadalīts stundās, minūtēs, sekundēs, milisekundēs un tā tālāk līdz atosekundēm. Tas skaita tiešraidē, datorā un tālruņa lietotnēs.
- **Godīgi par joku:** Steam skaita tikai minūtes, no turienes tālāk skaita programma. Tās pulkstenis beidzas pie nanosekundēm. Trīs pakāpieni zem tām ir tīrs šovs, un iestatījums to arī pasaka.
- **(2.8.4) Atpakaļskaitīšana bez kartītēm:** laiks līdz nākamajam mērķim tagad ir rakstīts kā kopējais spēles laiks, vienā vienkāršā rindā: 3 dienas · 21 h · 47 min · 49 s. Viss laukums ir kompaktāks.
- **(2.8.4) Divi mērķi reizē:** blakus nākamajam mērķim otra atpakaļskaitīšana iet uz tālu mērķi, 100 000 stundu, ja vien to nemaināt (*Iestatījumi → Rangu mednieks → Blakus otrs mērķis, stundās*, 0 = izslēgts). Šaurā logā abas ir viena zem otras.
- **(2.8.4) Kopsumma dienās:** zem kopējā spēles laika rakstīts “= kopā 730,4 dienas”. Tas ir tas pats laiks, tikai pārrēķināts, nekas nav jāpieskaita. Ja gribat, tas tiek sadalīts dienās, stundās, minūtēs un sekundēs vai izslēgts (*Zem kopējā spēles laika pārrēķināt to dienās*).
- **iPhone lietotne:** kopējās stundas rāda divas decimālzīmes un skaita tiešraidē, ar to pašu maksas spēļu slēdzi.

## Aplēstais laiks (ETA)

Programma iemācās, cik ātri tā tiešām strādā un kad jūsu dators parasti ir ieslēgts. Beigu laiks ir īsts datums. Uzvirziet peli uz atlikušā laika kartītes, lai redzētu, kā tas aprēķināts.

**Kopējais atlikušais laiks (visi režīmi)** (1.0.7): josla pārskata augšā apvieno bezmaksas pakotnes, sasniegumus un spēles laiku. Tie darbojas līdztekus, tāpēc kopējais laiks ir brīdis, kad pabeidz lēnākais režīms – *šaurā vieta* –, nevis summa. Aktivizētās spēles vispirms tiek atbloķētas un pēc tam idlotas; sasniegumi un spēles laiks dala Steam 32 vietas. Ja nekas nedarbojas, tā rāda priekšskatījumu bezmaksas pakotņu soļiem, ko atzīmējāt.
