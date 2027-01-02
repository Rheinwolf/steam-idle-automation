# Tālvadība no tālruņa 📱

Vadiet datora programmu no tālruņa – bez mākoņa, bez konta. Tālrunis runā tieši ar jūsu datoru.

## Divi ceļi

| | Pārlūka lapa | Tālruņa lietotne |
|---|---|---|
| Instalēt | nekas – atveriet lapu, *Pievienot sākuma ekrānam* | Android `.apk` / iPhone `.ipa` no laidiena |
| Vairāki datori | nē | jā |
| Paziņojumi fonā | ierobežoti | jā |

## Ieslēdziet (datorā)

*Iestatījumi → Tālvadība no tālruņa* (2.8.9)

**1. Ieslēdziet**

Skatiet un vadiet šo programmu no tālruņa. Trīs soļi, un gatavs.

**2. Kur gribat lietot tālruni?**

- **Tikai mājās:** Tālrunis un dators ir vienā Wi-Fi. Nekas cits nav jāiestata.
- **Mājās un ceļā:** Mājās viss turpina darboties caur jūsu Wi-Fi. Ceļā klāt nāk jūsu bezmaksas Cloudflare pastkaste. Tālruni savienojat tikai vienreiz, un starp abiem tas pārslēdzas pats.

## Savienojiet (tālrunī)

### Tikai mājās

1. Tālrunim jābūt tajā pašā Wi-Fi, kur šis dators.  
2. Atveriet tālruņa lietotni, pieskarieties “Pievienot datoru” un noskenējiet šo QR kodu. Bez lietotnes: noskenējiet to ar kameru un atveriet saiti pārlūkā.  
3. Ja Windows jautā par ugunsmūri, noklikšķiniet uz “Allow access”.  
Katram tālrunim tas jādara tikai vienreiz.  

### Mājās un ceļā

1. Atveriet tālruņa lietotni. Nav svarīgi, kur esat, mobilie dati un VPN der.  
2. Pieskarieties “Pievienot datoru” un noskenējiet šo QR kodu.  
Katram tālrunim pietiek vienreiz. Pēc tam tas pārslēdzas pats: mājās jūsu Wi-Fi, ceļā jūsu pastkaste.  
Nerādiet kodu nevienam citam, jo tas tālruni ielaiž iekšā.  

## Instalējiet lietotni

- **Android:** lejupielādējiet `SteamIdleAutomation-vX.Y.Z-Android.apk`, atveriet to un vienreiz atļaujiet *Nezināmu lietotņu instalēšana*. Atjauninājumi instalējas pāri vecajai versijai.
- **iPhone:** lejupielādējiet `…-iOS-unsigned.ipa`, instalējiet ar [Sideloadly](https://sideloadly.io/) un savu bezmaksas Apple ID. Apple šādām lietotnēm ļauj darboties 7 dienas; Sideloadly tās atjauno, kamēr darbojas datorā.

## Ko varat darīt

Pārskats ar progresu un atlikušo laiku; sākt/apturēt spēles laiku, sasniegumus un bezmaksas pakotnes; saraksti ar meklēšanu; sākt atsevišķas spēles; mainīt spēļu skaitu reizē; lasīt žurnālu; saņemt paziņojumus (mērķis sasniegts, pakotnes pievienotas, izpilde pabeigta). Sasniegumi sākas tikai pēc apstiprinājuma tālrunī.

**Bezsaistes trauksme:** ja dators nav sasniedzams 30 minūtes (15–240, iestatāms katram datoram), tālrunis jums paziņo vienreiz un vēlreiz, kad tas ir atpakaļ.

## Drošība

- **Pēc noklusējuma izslēgts.**
- Katram pieprasījumam vajag savienošanas kodu; 10 nepareizi kodi šo adresi bloķē uz minūti. *Jauns kods* atvieno visus tālruņus.
- **Šifrēts (0.7.7):** HTTPS ar sertifikātu, ko dators izveido pats. QR kods nes tā pirkstu nospiedumu, tāpēc lietotne pieņem tikai *jūsu* datoru (pinning) – neviens tajā pašā Wi-Fi nevar noklausīties. Kopš 0.8.2 sertifikātu izveido pārbaudītā bibliotēka `cryptography`/OpenSSL.
- **Jauns sertifikāts:** nekad / katrā startā (noklusējums) / ik pēc X dienām vai nedēļām. Savienotie tālruņi to pārņem paši.
- Pārlūks par katru sertifikātu brīdina vienreiz (pašu izveidots) – tā jābūt.

## Paliek savienots (1.2.2)

- Savienošanas kods, savienošanas parole, Steam API atslēga, IsThereAnyDeal atslēga un MI atslēga failā `config.json` tiek glabātas **šifrētas** (Windows DPAPI – tās var atvērt tikai jūsu Windows konts šajā datorā). Vecāku versiju atklātās vērtības tiek šifrētas pirmajā startā. Pēc programmas vai datora restartēšanas tālrunis vienkārši savienojas atkal.
- Tālruņa lietotne savus savienojumus glabā tālruņa drošajā krātuvē (Keystore / Keychain).
- **Jauna IP adrese?** Lietotne mājas tīklā sameklē savu datoru (pēc ID, kas veidots no savienošanas paroles) un jauno adresi pārņem pati. iPhone: ar Sideloadly instalētas lietotnes šādu meklēšanu sūtīt nedrīkst – vienreiz ierakstiet jauno adresi.

## Vienreizējie kodi (1.2.2)

- Lietotne vairs nesūta nemainīgo kodu, bet **8 ciparu vienreizējo kodu** (TOTP, RFC 6238, HMAC-SHA256), kas mainās ik pēc 30 sekundēm un tiek veidots no savienošanas paroles. Kods, ko kāds noķer, pusminūti vēlāk neko nav vērts.
- Jauns savienojums saņem nejaušu **128 zīmju paroli**. *🔑 Vienreizējo kodu parole …* izveido jaunu vai pieņem jūsējo (16–128 redzamas zīmes). To mainot, visi tālruņi tiek atvienoti – noskenējiet QR kodu vēlreiz.
- Tālruņa un datora pulksteņi var mazliet atšķirties; lietotne to izlabo pati. Pārlūka lapa turpina lietot savienošanas kodu.

## Lietotnes iestatījumi (1.2.2)

Zobrata ikona lietotnē: **Sākuma ekrāns** – automātiski (tieši uz datoru, ja redzams tikai viens), vienmēr pārskats, pēdējoreiz atvērtais dators vai viens noteikts dators. **Datori pārskatā** – paslēpiet datorus, ko nelietojat; tie paliek savienoti.

## Tālruņa lietotne: taisni uz galveno datoru (2.2.4)

- **Pārskatu var izslēgt:** kad tas ir izslēgts, lietotne vienmēr atveras ar jūsu galveno datoru un bultiņas augšā pa kreisi vairs nav. Pārējie datori un “Pievienot datoru” tad ir cilnē “Iestatījumi”. To atradīsiet lietotnes iestatījumu augšā, zem *Sākuma ekrāns*, un turpat izvēlas arī galveno datoru.
- **Ceļš ir redzams:** zem datora nosaukuma tagad redzat, kā tālrunis ir savienots: mājas tīkls, Tailscale vai Cloudflare.

## Tālruņa lietotne: ping un izmaiņu žurnāls (2.2.6)

- **Ping poga:** pārskatā zem kartītēm. Nospiediet, pagaidiet, un parādās milisekundes visam ceļam no tālruņa uz datoru un atpakaļ, kā arī ceļš, pa kuru tas gāja. Pieskāriens kartītei rāda pēdējos mērījumus, to, kas tiek mērīts, un opcijas.
- **Izmaiņu žurnāls lietotnē:** iestatījumos pieskarieties lietotnes versijai: visas versijas, jaunākā vispirms, jūsu valodā, ar meklēšanu un atzīmēm pie tālruņa un datora versijas. Kopija paliek tālrunī, tāpēc to var lasīt arī bez interneta.

## Tālruņa lietotne: ping vēsture (2.3.3)

- **Katrs ping tiek glabāts:** dators ieraksta katru mērījumu savā kešatmiņas datubāzē, un tālrunis vēsturi ielādē no turienes: par dienu, nedēļu vai visu. Jauns tālrunis vai no jauna instalēta lietotne vecos mērījumus rāda uzreiz. Datorā to var izslēgt vai noteikt, cik ilgi pingus glabāt.
- **Divi virzieni:** no tālruņa uz datoru laiku mēra tālrunis, no datora uz tālruni – dators. Abi ir turp un atpakaļ, jo vienvirziena laikam vajadzētu divus pulksteņus, kas sakrīt līdz milisekundei.

## Tālruņa lietotne: žurnāls kā mazs terminālis (2.4.8)

- **Ielāde kā hakeru filmā:** atveriet *Žurnāls*, un īstais datora žurnāls rinda pēc rindas paskrien garām. Katra statusa rinda ir izmērīta: ceļš uz datoru, šifrēšana, cik ātri dators atbildēja un cik rindu jau ir klāt, skaitlī un procentos.
- **Paliek tiešraidē:** jaunas rindas apakšā parādās pašas. Ritiniet augšup, lai mierīgi palasītu, un viens pieskāriens ved atpakaļ pie jaunākās rindas. Visu žurnālu var nokopēt. Pēc programmas restartēšanas dators rāda arī pēdējās rindas no iepriekšējās reizes.
- **Vairs nekāda maldīga “tukšs”:** lapa rakstīja “Žurnāls ir tukšs” arī tad, kad tas vēl ielādējās vai dators neatbildēja. Tagad tā pasaka, kas notiek un kāpēc. iPhone ierīcē arī fons atkal aizpilda visu platumu.
- **Viss iestatāms:** ātrums (vai pavisam bez šova), reizi apmeklējumā vai katrreiz, zaļš, dzintara, balts vai lietotnes krāsā, rindu skaits, fonta lielums un rindu aplaušana.

### Žurnāls tālrunī ir tiešraidē un tik garš, cik gribat (2.7.4)

- **Reāllaikā:** jauna rinda ir tālrunī tajā pašā mirklī, kad dators to raksta, arī ceļā caur jūsu Cloudflare pastkasti. Līdz šim ik pēc dažām sekundēm atnāca veseli rindu saiņi.
- **Tik rindu, cik gribat:** izvēlieties 100, 200, 500, 1000, 2000, 5000 vai visu, kas ir žurnāla failā, tieši žurnāla lapas augšā. Viss paskrien garām, un pat milzīgs fails ekrānā ir ātri.
- **Viss žurnāla fails:** tālrunis tagad rāda to, ko dators raksta savā žurnāla failā, ne tikai rindas programmas logā. To var pārslēgt atpakaļ, un varat izvēlēties tiešraidi, ik pēc 3, 5 vai 15 sekundēm vai tikai ar roku.
- **Kas vajadzīgs:** dators un tālruņa lietotne, sākot no šīs versijas. Ar vecāku datora programmu lapa jaunas rindas meklē ik pēc 3 sekundēm.

### Žurnāls ielādējot vairs neaprautas (2.8.3)

- **Tiešām atnāk viss:** ar “Visas” žurnāls varēja apstāties pēc dažiem tūkstošiem rindu, jo viena vienīga pazudusi atbilde izbeidza visu ielādi. Mobilajos datos, caur VPN vai jūsu Cloudflare pastkasti tas gadās viegli. Tagad lietotne pajautā vēlreiz pati un turpina tieši no tās pašas rindas, nekas netrūkst un nekas nav divreiz.
- **Tā pielāgojas līnijai:** ātrā savienojumā gabali aug, sliktā sarūk. Ja savienojuma nav ilgāk, viss līdz šim ielādētais paliek, un žurnāls turpina pats, tiklīdz tas ir atpakaļ, vai ar “Turpināt ielādi”. Tam jaunai jābūt tikai tālruņa lietotnei.

## Pasakiet datoram, kas jādara: balss komandas tālruņa lietotnē (3.1.1)

- **Pasakiet vai ierakstiet:** mikrofona poga pārskatā atver lapu. Darbojas “Sākt Portal 2”, “Apturēt visu” un “12 spēles vienlaikus”, un dators atrod spēli arī tad, ja nosaukums saprasts tikai pa pusei.
- **Vispirms parādīts, tad izpildīts:** redzat, kas tika sadzirdēts un ko dators darītu, un to izpilda tikai jūsu pieskāriens. Ja gribat, tas notiek pēc 3 sekundēm vai jautā tikai šaubu gadījumā. Sasniegumu atbloķēšanai vienmēr vajag atsevišķu pieskārienu.
- **Nekāda jauna pakalpojuma, nekādu izmaksu:** klausās tālruņa runas atpazīšana, teikumu saprot jūsu dators, 41 valodās. Android lietotne piekļuvi mikrofonam nesaņem; iPhone pajautā vienreiz.
- **iPhone: arī ar Siri un lietotni Shortcuts:** “Komanda datoram GAMING-PC” pajautā teikumu, atkārto, ko saprata, un tad to izdara.

## Android lietotne: no pamatiem pārbūvēta Pixel izskatā (2.5.0)

- **Paša Google klucīši:** Android lietotne tagad izmanto jaunāko Google dizainu Material 3 Expressive: jūsu fona attēla krāsas, lielus skaitļus, kustīgus progresa viļņus un īstus spēļu vākus. Tā izskatās un kustas kā Pixel tālruņa lietotnes.
- **Viss atkal ir klāt:** līdzi nāca katra lapa, ziņojums un iestatījums, kā arī kopējās stundas tiešraidē ar divām decimālzīmēm un flīze ātrajiem iestatījumiem. Lejupielāde sarūk no 58 MB līdz mazāk nekā 4 MB.
- **Vēlreiz savienojiet:** instalējiet to virsū vecajai lietotnei un vēlreiz noskenējiet datora QR kodu. Lietotne to atgādina. Datorā nekas nemainās. Android 17 vēl pajautā, vai lietotne drīkst runāt ar ierīcēm jūsu mājas tīklā.
- **Divas īstas lietotnes:** abas tālruņa lietotnes tagad ir rakstītas sava tālruņa valodā, kopīgais Flutter kods ir prom. Tāpēc papildu iPhone fails sistēmām, kas vecākas par iOS 17, beidzas ar v2.4.9.

## Gada pārskats tagad ir arī tālrunī (2.7.7)

- **Jūsu datora personāllieta pāršķirstīšanai:** vāks, darba laika karte, maiņas, pienākumi, apbalvojumi un ieteikuma vēstule, ar tiem pašiem skaitļiem kā datora programmā. Zīmogs uzkrīt arī šeit, un jūs to jutīsiet.
- **Ar Steam Replay:** paša Steam skaitļi stāv blakus jūsu datora skaitļiem. Steam vaicā dators, tāpēc jūsu pierakstīšanās paliek datorā.
- **Kur tas ir:** visu gadu lapā “Bibliotēka”, bet ap Jauno gadu – tieši tālruņa lietotnes pirmajā lapā. Varat atskatīties arī uz iepriekšējiem gadiem.
- **Šeit ir spēkā jūsu izvēles datorā:** paslēpti nosaukumi, lietišķā vēstule un Steam Replay lapa tiek pārņemti. Datoram un tālruņa lietotnei vajag šo vai jaunāku versiju.

## Informācijas tāfele pēc interneta pārtraukuma (2.5.1)

- **Informācijas dēlis tālrunī:** kad nākamreiz atverat tālruņa lietotni, pār to vienreiz uzguļas dēlis: cik ilgi dators bija prom, kas darbojās tālāk un kas nonāca galā. Ziņojums pasaka, kad dators ir atpakaļ un kā beidzās salīdzināšana.

### Atzīmējiet interneta pārtraukumus kā izlasītus, uzmeklējiet tos vēlāk un redziet visas IP adreses (2.8.5)

- **Atzīmēts nozīmē prom:** piezīmei par pārtraukumu ir poga “Atzīmēt kā izlasītu”. Pēc tam tā pazūd no pārskata, datorā un katrā tālrunī. Agrāk tā palika veselu dienu.
- **Pārtraukumu vēsture:** dators pieraksta, kad interneta nebija, cik ilgi un vai pēc tam viss nonāca platformā Steam. Dators un tālrunis to rāda sadaļā “Internets un IP adreses” ar skaitu, kopējo laiku un garāko. Cik ilgi to glabāt, vai skaitās īsi pārtraukumi un vai to vispār pierakstīt, nosakāt jūs (*Iestatījumi → Kešatmiņa*).
- **Kurai ierīcei kura IP:** tā pati lapa uzskaita jūsu datora un tālruņu adreses: mājas tīkls, mobilais tīkls, VPN un adrese, ko redz internets, ar tās valsti. Pieskāriens to nokopē. Adresi internetā nosauc Cloudflare; to var izslēgt.
- **Cloudflare paliek Cloudflare:** tālruņa lietotne dažkārt rakstīja “Mājas tīkls”, kaut gan bija savienota caur Cloudflare. Tā “vēl nav zināms” uzskatīja par “mājās”. Tagad tā rāda ceļu, pa kuru tiešām atnāca pēdējā atbilde, un neko, kamēr tādas nav bijis.

### Signālstieple: cik trūkst, kāpēc un kā to salabot (2.8.6)

- **Vairs nekāda “kaut kas nav kārtībā”:** signālstieple nosauc katru skarto spēli ar stundām programmā, stundām platformā Steam, nobīdi starp tām un laiku, kopš kura Steam vairs neskaita. Zem tā ir iespējamais cēlonis, piemēram, interneta pārtraukums ar saviem laikiem, datorā un tālrunī.
- **Labošana ar vienu pieskārienu:** “Restartēt spēli” spēli beidz, sāk no jauna un atgūst trūkstošo laiku. Ar “Salabot pašai” programma to dara viena pati, ne vairāk kā divreiz katrai spēlei; tad tā pasaka, kas vēl palīdz. Abus var izslēgt, un lapa rāda, kas tika salabots un vai Steam atkal skaita.
- **Agrāka trauksme:** programmas atjauninājums vairs nesāk gaidīšanu no jauna. Spēlei, kas jau ir beigusies, trauksmei pietiek ar 30 trūkstošām minūtēm trīs stundu vietā. Abas robežas ir iestatījumos.

## Android lietotne atjaunina sevi pati (2.5.2)

- **Atjauninās pati (Android):** lietotne vietnē GitHub meklē jaunu versiju, lejupielādē un instalē to. Vienreiz atļaujiet tai instalēt lietotnes; no Android 12 tā pēc tam vairs nejautā. Vecāki tālruņi Android jautājumu rāda katru reizi. Poga, lai to izdarītu uzreiz, ir sadaļas “Kas jauns” augšā.
- **Kā jums patīk:** instalēt pašai, lejupielādēt un pajautāt, tikai ziņot vai izslēgts. Sadaļā “Papildu”: cik bieži tā meklē, tikai ar Wi-Fi, kad drīkst instalēt, tikai uzlādes laikā.
- **Pārbaudīts pirms instalēšanas:** lietotne faila kontrolsummu salīdzina ar GitHub norādīto un parakstu ar savu. Fails, kas nesakrīt, tiek izdzēsts.
- **iPhone:** Apple neļauj no datora instalētai lietotnei aizstāt pašai sevi. Lietotne pasaka, kad ir jauna versija, un ved pie faila.

## Android lietotne: atpakaļ uz vecāku versiju, un jauns nosaukums (2.7.5)

- **Atpakaļ uz vecāku versiju:** Android lietotnes izmaiņu žurnālā atveriet vecāku versiju un pieskarieties “Pazemināt uz …”. Brīdinājums pasaka, kas var noiet greizi un ko zaudēsiet. “Turpināt” 10 sekundes paliek bloķēts. Pirms faila izmantošanas lietotne to, paņemtu no GitHub, pārbauda.
- **No v2.7.5 viss paliek:** šīs versijas cita citu aizstāj abos virzienos kopā ar jūsu savienotajiem datoriem, iestatījumiem un ziņām. Lietotne vispirms pieraksta jūsu iestatījumus un, kad atgriežaties, papildina to, ko vecā versija izmeta.
- **Vecākas par v2.7.5:** Android to atļauj tikai pēc atinstalēšanas, un tā izdzēš savienotos datorus, iestatījumus un ziņas tālrunī. Lietotne pārbaudīto failu noliek mapē “Downloads” un rāda trīs atlikušos soļus. Datorā nekas nemainās.
- **Automātiskie atjauninājumi pēc tam:** pēc noklusējuma lietotne par jaunām versijām tikai ziņo, lai tā atkal nerāpjas augšup pati. To izvēlaties sadaļā *Lietotnes iestatījumi → Lietotnes atjauninājumi → Papildu*.
- **Jauns nosaukums:** tālruņa lietotni tagad gan Android, gan iPhone ierīcēs sauc *SIA: Remote Control*, īsumā zem ikonas *SIA Remote*. SIA nozīmē Steam Idle Automation. Jūsu savienotie datori paliek. Ceļa atpakaļ iPhone ierīcē nav, jo Apple to neļauj.

## Android: logrīks sākuma ekrānam (3.1.0)

- **Jūsu dators sākuma ekrānā:** logrīks rāda progresu, atlikušo laiku un darbojošās spēles ar to vākiem, kas pildās ar krāsu, tuvojoties mērķim. Tas pielāgojas savam lielumam, no šauras joslas līdz veselam sarakstam. Pieskāriens atver atbilstošo lapu vai spēli, viena poga vaicā vēlreiz, otra sāk vai aptur. Sasniegumus logrīks var tikai apturēt, jo pirms atbloķēšanas lietotne pajautā.
- **Katram logrīkam savi iestatījumi:** kurš dators, spēles laiks, sasniegumi, bezmaksas pakotnes vai viss vienā skatienā, gaišs vai tumšs, caurspīdīgums, teksta lielums, spēļu skaits un secība un vēl daudz kas. Pievienojiet to lietotnes iestatījumos vai turot brīvu vietu sākuma ekrānā; no Android 12, lai to mainītu, turiet logrīku.
- **Taupa akumulatoru, arī ārpus mājām:** tas vaicā ik pēc 30 minūtēm (iestatāms, vai tikai pieskaroties), pie zema akumulatora ietur pauzi un darbojas arī caur jūsu Cloudflare pastkasti. Kamēr ir atvērta lietotne vai ieslēgts “Ziņot uzreiz”, tas vienkārši klausās līdzi. Ja dators nav sasniedzams, paliek pēdējie skaitļi ar to laiku. Demo režīmā tas rāda tikai izdomāto datoru.
- **Android: “Rādīt spēļu vākus” var izslēgt:** tad ne lietotne, ne logrīks neielādē attēlus no Steam. Privātuma politika šo slēdzi solīja jau agrāk, bet līdz šim tas bija tikai iPhone lietotnē.

## iPhone: logrīks panāk Android (3.1.3)

- **Liela versija, atlikušais laiks un pogas:** logrīks tagad ir arī liels un, iPad ierīcē, īpaši liels, ar darbojošos spēļu sarakstu, kuru vāki pildās ar krāsu. Tas rāda atlikušo laiku. Viena poga vaicā vēlreiz, otra sāk vai aptur, abas bez lietotnes atvēršanas. Sasniegumus tur var tikai apturēt, jo pirms atbloķēšanas lietotne pajautā.
- **Katram logrīkam savi iestatījumi:** turiet to un izvēlieties “Edit Widget”. Kurš dators, kura joma vai viss vienā skatienā, gaišs vai tumšs, krāsa, teksta lielums, spēļu skaits un secība, cik bieži tas vaicā, un vēl daudz kas.
- **Tas datoram vaicā pats:** ik pēc 30 minūtēm, ja neizvēlaties citādi, arī caur jūsu Cloudflare pastkasti. Mazjaudas režīmā tas ietur pauzi. Ja dators nav sasniedzams, paliek pēdējie skaitļi ar to laiku.
- **Tukšs logrīks pasaka, kāpēc:** pieskāriens ved uz jaunu lapu lietotnē ar iemeslu, pamācību un priekšskatījumu. iPhone fails tagad nosauc atvilktni, ko lietotne un logrīki lieto kopā, lai AltStore un SideStore to varētu iestatīt. Ar Sideloadly un bezmaksas Apple ID logrīks droši vien joprojām paliks tukšs.

## Tālruņa iestatījumi jaunā secībā, no paša sākuma visur vienādi (3.1.5)

- **Visi datora iestatījumi vienuviet:** pašā datora lapas apakšā tālruņa lietotnē tagad ir ieraksts “Visi datora iestatījumi”. Tajā ir arī datora dizaina lapa, un no turienes darbojas arī daudzas pogas, piemēram, jauna pārbaude vai testa ziņojums. Kas darbojas tikai datorā, piemēram, atslēgu ievadīšana, pierakstīšanās un dzēšana, tur ir nosaukts vārdā, nevis vienkārši trūkst.
- **Visur vienādi iestatījumi, ieslēgts no sākuma:** tieši virs tā izvēlaties, vai un ko koplietot. Jūsu dators un tā tālruņi tagad vienojas paši. Tālrunis to vienreiz pasaka, un viens pieskāriens to atsauc un atgriež paša iestatījumus. Kas iepriekš teica “nē”, tas netiek traucēts.
- **Jauns slēdzis datorā:** “Iekļaut sinhronizācijā tālruņus” tālvadības iestatījumos, ieslēgts no sākuma. Tālruņi, kas nedrīkst mainīt iestatījumus, paliek ārpusē.
- **Joprojām nekad netiek koplietots:** dizains, krāsas un viss slepenais. To, ar ko tālrunis varētu pats sev aizslēgt durvis, joprojām maina tikai datorā.

## Android un iPhone lietotnes vienā līmenī (3.1.4)

- **Android, neatverot lietotni:** progresu tiešraidē var ierobežot uz spēles laiku, sasniegumiem vai bezmaksas pakotnēm, tas ar vienu pogu aptur visu un rāda atpakaļskaitīšanu līdz nākamajai spēlei, kas tiks pabeigta. Turot lietotnes ikonu, tiek piedāvāts stāvoklis, spēles laiks, bezmaksas pakotnes un apturēšana.
- **Android, lietotnē:** sāciet un apturiet spēli tieši no saraksta, kopīgojiet tās veikala lapu, filtrējiet tās sasniegumus un redziet, kad tos atbloķējāt. Jauni iestatījumi: cik bieži atsvaidzināt skaitļus, jautājums pirms apturēšanas, vibrācija un paslēpts priekšskatījums lietotņu pārslēdzējā (Android 13 un jaunāks).
- **iPhone:** saraksti ielādējas tālāk paši, kad nonākat līdz beigām. Ja iOS bloķē kameru vai paziņojumus, lietotne to tagad pasaka un ved uz īsto iestatījumu, nevis rāda melnu attēlu vai neko.
- **Vienā solī:** šie iestatījumi tagad ceļo starp Android un iPhone, arī tas, kuras stundas skaita rangs. Krāsas un dizains katrā ierīcē paliek atsevišķi. Ko ļauj tikai viena sistēma, paliek tur, piemēram, pašatjaunināšanās sistēmā Android.

## Saglabāšanas poga, nevis visa maiņa uzreiz (3.1.6)

- **Saglabāšanas poga:** iestatījumi, kuru dēļ izpildes saraksts jāveido no jauna (minūtes katrai spēlei, mērķis, secība, izņēmumi un citi), tagad gaida, līdz nospiežat “Saglabāt”. Saglabājot tiek apturētas visas darbojošās spēles un sāktas no jauna ar jaunajiem iestatījumiem. Laiks, ko tās nostrādāja, skaitās.
- **Android un iPhone:** tiem pašiem iestatījumiem tur ir tā pati poga. Vairākas izmaiņas uz datoru dodas kopā.

## Salīdzināt sasniegumus (3.2.6)

- **Arī Android un iPhone:** “Salīdzināt sasniegumus” lietotnes statistikas lapā un katras spēles lapā: līderu saraksts, viens draugs un katrs spēles sasniegums ar datumu. Datorā nosakāt, kuri tālruņi to drīkst redzēt (`remote_friend_achievements`): tāpat kā stundām – visi, tie ar tiesībām “Vadīt”, tikai administratora tālruņi vai neviens. Ceļā tas ir šifrēts, un tālrunis neko no tā nesaglabā.

## Visa tālruņa lietotne reāllaikā (3.7.1)

- **Kas notiek datorā, uzreiz ir arī tālrunī:** katra lapa, kas rāda kaut ko no jūsu datora, seko līdzi pati, līdz pat reizi sekundē. Tas attiecas uz pārskatu, sarakstiem, statistiku, lejupielādēm un visām citām. Līdz šim katra lapa ik pēc dažām sekundēm jautāja no jauna.
- **Ceļo tikai izmaiņas:** dators gaida, līdz kaut kas ir citādi, un tad nosūta tikai šo daļu. Kamēr nekas nenotiek, gandrīz nekas netiek sūtīts.
- **Bez maksas arī ceļā:** caur jūsu Cloudflare pastkasti lietotne tagad tur atvērtu vienu līniju, kamēr uz to skatāties. Cloudflare divdesmit ziņas tajā skaita kā vienu pieprasījumu. Arī dators skaita līdzi: pēc daudzām stundām vienā dienā tas sūta retāk, ik pēc 5 un vēlāk ik pēc 30 sekundēm, lai pietiktu bezmaksas ierobežojuma.
- **Vēlreiz iestatiet savu pastkasti:** atvērtajai līnijai vajag tās jauno versiju. Dators to pasaka, pietiek ar dažiem klikšķiem, un neviens tālrunis nav jāsavieno no jauna. Līdz tam lietotne ceļā jautā ik pēc dažām sekundēm, kā agrāk.
- **Android un iPhone:** to prot abas lietotnes. Lietotnes iestatījumos “Atjaunināšana reāllaikā” piedāvā “Vienmēr”, “Tikai pa tiešo ceļu” un “Izslēgts”. Ar īstu iPhone tas vēl nav izmēģināts.

## Spēļu vakars ar Steam draugiem (3.6.7)

- **Android un iPhone:** tās pašas grupas, filtri un izloze, arī demo režīmā. Datorā jūs nosakāt, kuri tālruņi to drīkst redzēt (`remote_night`): tāpat kā stundām – visi, tie ar tiesībām “Vadīt”, tikai administratora tālruņi vai neviens. Vārdi ceļo šifrēti, un tālrunis neko no tā nesaglabā.
- Jūsu draugu vārdi un viņu spēles tad no šī datora nonāk tālrunī, vienmēr pa šifrētu līniju. Steam abus tik un tā rāda visiem, un tālrunis neko no tā nesaglabā.

## Salīdziniet spēles laiku ar draugiem arī tālrunī (3.2.1)

- **Android un iPhone:** salīdzinājums ar Steam draugiem tagad atveras no lietotnes statistikas lapas: jūsu vieta, kas ir tieši virs un zem jums, visi pēc kārtas un katra spēle blakus draugam, kas to spēlējis visvairāk. Visas stundas vai pēdējās divas nedēļas, ar meklēšanu.
- **Viens draugs:** pieskarieties vārdam, lai redzētu katru spēli, kas pieder jums abiem, līdzās, visas vai tikai tās, kurās viens no jums ir priekšā. “Nolasīt vēlreiz” caur datoru pavaicā Steam no jauna.
- **Vārdi paliek jūsu rokās:** tie nonāk tikai savienotos tālruņos un tikai pa šifrēto līniju, un tālrunis neko no tā nesaglabā. Kuri tālruņi tos drīkst redzēt, iestata datorā: visi, tie ar tiesībām “Vadīt”, tikai administratora tālruņi vai neviens (`remote_friends`).

## Abi laiki tālrunī: spēlēm, kas jums ir tagad, un kopā ar visām bezmaksas pakotnēm (3.7.2)

- **Puslaiks, godīgi pastāstīts:** kamēr darbojas bezmaksas pakotnes, lapa “Spēles laiks” tālrunī rāda divus laikus, katru ar saviem procentiem, gan Android, gan iPhone ierīcēs: līdz ir gatavas spēles, kas jums ir tagad, un līdz ir gatavs viss, ko bezmaksas pakotnes vēl atnesīs. Zemāk teikts, cik pakotņu vēl nāks un kad visam vajadzētu būt pabeigtam. To rāda arī pārlūka lapa.
- **Viena aplēse visiem:** datora programma, tālruņi un pārlūka lapa tagad rēķina ar vieniem skaitļiem. Līdz šim tālruņi nezināja, ka bezmaksas pakotnes nemitīgi pievieno spēles vai ka sasniegumi atņem spēles laikam vietas.

## Steam pierakstīšanās ar tālruni atkal darbojas, ar brīdinājumu, pirms tā beidzas (3.7.3)

- **Steam grib to redzēt paša acīm:** Steam lietotne vairs nepieņem pierakstīšanās saiti, ko atver cita lietotne, tā pieprasa skenēšanu. Tāpēc dators tagad rāda QR kodu lielu, visam priekšā, un tālruņa lietotne ved uz Steam skeneri, gan Android, gan iPhone ierīcēs. Ja Steam lietotne ir otrā ierīcē, kodu var parādīt arī pats tālrunis.
- **Brīdināts, pirms izdziest gaisma:** ja pierakstīšanās vairs nevar atjaunoties pati, piemēram, pēc jauna Windows, dators un tālrunis to pasaka, kamēr tā vēl darbojas, kopā ar atlikušajām stundām. Līdz šim tā pēc dienas vienkārši apstājās. Abus var izslēgt.

## Spēles laiks tiek salikts no blokiem, savā lapā (3.1.7)

- **Bloki gara iestatījumu saraksta vietā:** kas darbojas, cik ilgi un kādā secībā, tagad iestata pašā spēles laika lapā. Plāns sastāv no blokiem, kas darbojas cits pēc cita, piemēram: vispirms maksas spēles līdz 36 līdz 384 stundām, tad katra bezmaksas spēle līdz 10 stundām. Varat glabāt vairākus plānus un starp tiem pārslēgties.
- **Android un iPhone:** tie paši bloki atveras no lietotnes spēles laika lapas.

## Kāršu sargs (3.3.1)

- **Arī Android un iPhone:** kolekcijas kāršu lapa pasaka, kad dators skatījās pēdējo reizi, kad skatīsies atkal un kāpēc tas gaida. Tur ir arī visi iestatījumi.

## Uzraugiet un saglabājiet savas darbnīcas modifikācijas (3.5.9)

- **Android un iPhone:** tas pats saraksts ar meklēšanu un filtriem, arī demo režīmā. No turienes varat sākt jaunu skatienu vai kopēšanu; faili vienmēr paliek datorā, un mapes nekad netiek sūtītas.
- Tālruņi redz modifikācijas ar to stāvokli un lielumu, bet nekad šī datora mapi. Kopijas vienmēr nonāk datorā. Paslēptās spēles paliek paslēptas.

## Programmas, kas sākas un beidzas kopā ar jūsu spēlēm (3.5.8)

- **Android un iPhone:** redzat, kuras programmas ir atvērtas un kas notika pēdējo reizi, arī demo režīmā, un katru varat ieslēgt vai izslēgt. Tālrunis nevar ne pievienot, ne palaist programmu, un tas nekad neredz ne failu, ne mapi.
- Tālrunis redz programmu nosaukumus, vai tās ir atvērtas un kas noticis pēdējais, bet nekad failu vai mapi. Tālruņi, kas drīkst vadīt, programmu var ieslēgt vai izslēgt. Pievienot vai sākt tie nevar.

## Jūsu spēles no citiem veikaliem, salīdzinātas ar Steam (3.5.6)

- **Android un iPhone:** tas pats saraksts ar meklēšanu un filtriem, arī demo režīmā. Mapes nekad netiek sūtītas, paslēptās spēles paliek ārpusē, un jūs nosakāt, kuri tālruņi to drīkst redzēt.
- Tālrunis saņem nosaukumus, veikalus, vai spēle ir instalēta, jūsu stundas un sakritību ar Steam. Mapi tas nesaņem nekad. Paslēptās spēles paliek ārpusē.

## Savas piezīmes, vērtējumi un stāvokļi katrai spēlei (3.5.5)

- **Android un iPhone:** lasiet, rakstiet, vērtējiet un piespraudiet no dīvāna, arī demo režīmā. Ja piezīme pa to laiku mainīta datorā, nekas netiek pārrakstīts; par to jums pasaka. Tālrunis kopiju nepatur, un jūs nosakāt, kuri tālruņi piezīmes drīkst redzēt.
- Tālrunis saņem visu, ko uzrakstījāt, jūsu vērtējumus, stāvokļus un stundas, vienmēr šifrēti. Neko no tā tas nepatur. Tālruņi, kas drīkst vadīt, var arī rakstīt. Paslēptās spēles netiek sūtītas.

## Skatiet saglabājumus savā Steam mākonī un kopējiet tos uz datoru (3.5.3)

- **Android un iPhone:** tas pats saraksts ar meklēšanu un filtru, arī demo režīmā, un poga, kas liek datoram nokopēt vienu spēli vai visas. Kopijas vienmēr nonāk datorā, un tālrunis failu nosaukumus neredz.
- Tālruņi redz spēles ar to failu skaitu un lielumu, bet nekad failu nosaukumus vai saturu. Kopijas vienmēr nonāk datorā. Slēptās spēles paliek ārpusē.

## Cik cilvēku šobrīd spēlē jūsu spēles (3.5.2)

- **Android un iPhone:** tas pats saraksts ar meklēšanu un filtru, arī demo režīmā. Paslēptās spēles paliek ārpusē.
- Tālrunis saņem jūsu spēļu nosaukumus, cik cilvēku tās spēlē un jūsu paša stundas. Paslēptās spēles netiek sūtītas.

## Skatiet, mainiet un atgūstiet visu savu spēļu palaišanas opcijas (3.5.0)

- **Android un iPhone, tikai lasīšanai:** palaišanas opcija var palaist jebkuru programmu, tāpēc neviens tālrunis to nevar mainīt. Paroles un atslēgas tajās tiek aizkrāsotas, pirms dators tās nosūta.
- Tikai lasīšanai: palaišanas opcijas var palaist jebkuru programmu, tāpēc tās maina tikai datorā. Paroles un atslēgas tajās ir aizkrāsotas, paslēptās spēles netiek sūtītas.

## Redziet, kuru DLC jūsu spēlēm trūkst un cik tie maksā (3.4.9)

- **Arī Android un iPhone:** lapa “Jūsu spēļu DLC” bibliotēkā rāda tos pašus sarakstus. Tālrunis neko no tā nesaglabā.
- Tālrunis saņem trūkstošo DLC nosaukumus un cenas, kā arī to, cik DLC jums ir katrai spēlei. Slēptās spēles netiek rādītas.

## Redziet, kuras no jūsu spēlēm vairs nevar nopirkt (3.4.7)

- **Arī Android un iPhone:** lapa “Vairs nav nopērkams” bibliotēkā rāda to pašu sarakstu. Tālrunis neko no tā nesaglabā.
- Tālrunis saņem šo spēļu nosaukumus, kopš kura laika tās ir pazudušas un cik stundu tajās esat nospēlējis, pēc izvēles arī jūsu vēlmju saraksta spēles. Paslēptās spēles netiek sūtītas.

## Steam lejupielādes vienā skatienā (3.4.6)

- **Arī Android un iPhone:** lapa “Steam lejupielādes” bibliotēkā rāda to pašu. Tālrunis, kas drīkst vadīt, var likt idlošanai atbrīvot vietu vai turpināt. Tālrunis neko no tā nesaglabā.
- Tālrunis saņem tā nosaukumus un lielumus, ko Steam lādē un ir ielādējis, ātrumu un to, vai idlošana atbrīvo vietu. Mapes ne. Tālrunis, kas drīkst vadīt, var likt idlošanai atbrīvot vietu vai turpināt.

## Nostrādājiet savu kauna kaudzi (3.4.4)

- **Arī Android un iPhone:** lapa “Kauna kaudze” bibliotēkā rāda tos pašus sarakstus. Tālrunis, kas drīkst vadīt, var iestatīt arī spēles stāvokli. Tālrunis neko no tā nesaglabā.
- Tālrunis saņem jūsu spēļu nosaukumus ar to stāvokli, jūsu paša stundas, iziešanas laiku un to, kad pēdējoreiz tiešām spēlējāt. Tas var arī iestatīt spēles stāvokli.

## Trofeju skapis ar jūsu retākajiem sasniegumiem (3.4.3)

- **Arī Android un iPhone:** lapa “Trofeju skapis” bibliotēkā rāda tos pašus sarakstus un slēdzi. Tālrunis neko no tā nesaglabā.
- Tālrunis saņem jūsu retāko sasniegumu nosaukumus ar to spēlēm, punktus un summas. Paslēptās spēles paliek ārpusē.

## Dienasgrāmata par to, ko tiešām spēlējāt (3.4.1)

- **Arī Android un iPhone:** lapa “Spēļu dienasgrāmata” bibliotēkā rāda tos pašus sarakstus. Tālrunis neko no tā nepatur un neko nevar izdzēst.
- Tālrunis saņem, kad un cik ilgi spēlējāt kuru spēli, un jūsu bibliotēkas īstās stundas. No tālruņa neko nevar mainīt vai dzēst.

## Kuras spēles var iet, kad disks ir pilns (3.4.0)

- **Arī Android un iPhone:** lapa “Atbrīvot vietu” bibliotēkā rāda katru disku un to pašu sarakstu. Tālruņi, kas drīkst vadīt datoru, var spēli aizsargāt. No tālruņa neko nevar atinstalēt.
- Tālrunis saņem katra diska īso nosaukumu, tā brīvo vietu un katras spēles nosaukumu, lielumu, jūsu stundas, pēdējo spēlēšanu un saglabājuma rezerves kopijas vecumu. Mapes ne. No tālruņa neko nevar atinstalēt.

## Ekrānuzņēmumi paši tiek kopēti jūsu mapē (3.3.8)

- **Arī Android un iPhone:** lapa “Ekrānuzņēmumi” bibliotēkā rāda, cik attēlu ir katrai spēlei un cik no tiem ir kopija. Tālruņi, kas drīkst vadīt datoru, var likt nokopēt jaunos. Mazie priekšskatījumi tālrunī ir izslēgti, līdz tos atļaujat datorā, jo ekrānuzņēmumos var būt redzamas sarakstes vai vārdi.
- Uz šiem tālruņiem nonāk tikai spēļu nosaukumi, skaitļi, datumi un lielumi. Tālrunis, kas drīkst vadīt, var arī likt nokopēt jaunos attēlus.
- Izslēgts, līdz to ieslēdzat, jo ekrānuzņēmumos var būt redzamas sarakstes vai vārdi. Tiek sūtīts tikai Steam mazais priekšskatījums, apmēram 200 pikseļu plats, pa šifrēto savienojumu un tikai tad, kad lietotnē atverat spēli. Tālrunis to neglabā.

## Steam pārbaude pamana, kad Steam kaut ko maina (3.3.7)

- **Arī Android un iPhone:** lapa “Steam pārbaude” bibliotēkā rāda katru rindu, vispirms to, kam jāpievērš uzmanība. Tālruņi, kas drīkst vadīt datoru, var sākt pārbaudi. Datorā izvēlaties, kuri tālruņi to redz.
- Lapa rāda tikai to, kuras atbildes ir tādas, kā gaidīts, nekad to saturu.

## Jūsu Steam līmenis un lētākais ceļš augšup (3.3.5)

- **Arī Android un iPhone:** lapa “Steam līmenis” bibliotēkā rāda līmeni, mērķi un sarakstu. Tālruņi, kas drīkst vadīt datoru, var likt tam vēlreiz pavaicāt Steam un meklēt lētākus komplektus. Datorā izvēlaties, kuri tālruņi to redz.
- Uz šiem tālruņiem nonāk jūsu līmenis, jūsu XP un lētākā ceļa nozīmītes. Tālrunis, kas drīkst vadīt, var arī likt datoram vēlreiz vaicāt Steam.

## Saglabājumi, kas dublējas paši (3.3.4)

- **Arī Android un iPhone:** lapa “Saglabājumi” bibliotēkā rāda, kurām spēlēm ir rezerves kopijas, no kura laika un cik lielas. Tālruņi, kas drīkst vadīt datoru, tur var sākt dublēšanu. Uz tālruni nekad nenonāk neviens fails, un rezerves kopijas atliek atpakaļ tikai datorā.
- Uz šiem tālruņiem nonāk tikai spēļu nosaukumi un rezerves kopiju datums un lielums, nekad fails. Tālrunis, kas drīkst vadīt, var arī sākt dublēšanu.

## Vēlmes cenas jūsu vēlmju sarakstam (3.3.3)

- **Arī Android un iPhone:** lapa “Vēlmju saraksts un piedāvājumu signāls” bibliotēkā rāda cenas, zemākās cenas un piedāvājuma beigas, ar meklēšanu un filtriem. Tālruņi, kas drīkst vadīt datoru, tur var iestatīt vēlmes cenas. Datorā izvēlaties, kuri tālruņi sarakstu redz, un tālrunis neko nepatur.
- Saraksts, tā cenas un jūsu vēlmes tad no šī datora nonāk uz šiem tālruņiem, tikai pa šifrēto savienojumu. Lai mainītu vēlmi, tālrunim jādrīkst vadīt.

## Pirkt trūkstošās kārtis (3.2.7)

- **Arī Android un iPhone:** “Pirkt trūkstošās kārtis” statistikā un kolekcijas kāršu lapā. Rēķina dators, tālrunis atver Steam lapu savā pārlūkā, kur jums jābūt pierakstītam.
- Platformā Steam pārbaudiet cenas un nospiediet tur pogu. Steam izvieto pirkšanas pieprasījumus, un tam jūsu Steam makā vajag pietiekami daudz naudas. Nopirktās kārtis nedēļu nevar ne pārdot, ne mainīt. Vēl atvērtie pirkšanas pieprasījumi šeit netiek ieskaitīti.
- **Visi, ne tikai pirmie desmit:** dators tagad pamazām nolasa visu atbilstošo komplektu cenas neatkarīgi no tā, vai tālrunis ir atvērts. Tas jautā pietiekami lēni priekš Steam, tāpēc garš saraksts prasa dažas stundas, un pēc restartēšanas tas turpina, kur apstājās. (3.9.8)
- **Veca cena paliek redzama, ar datumu:** agrāk tā pēc sešām stundām pazuda un atgriezās kā “cena nav zināma”. Grozs joprojām nekad netiek pildīts ar vecām cenām; dators vispirms vēlreiz pajautā Steam. (3.9.8)
- **Redzat, cik tālu ir:** dators un tālrunis rāda, piemēram, “120 no 507” un pasaka, kāpēc cenas vēl trūkst. (3.9.8)
- **Pabeidziet, ko esat sācis:** saraksts tagad rāda tikai to, kā vēl trūkst katra komplekta nākamajai nozīmītei, tāpēc no 22 kārtīm komplektā paliek sauja. Skaits līdz izvēlētajam nozīmītes līmenim ir viena pieskāriena attālumā. (4.0.1)
- **Kārtojiet pa savam:** vismazāk trūkstošo kāršu, lētākie, visvairāk spēlētie vai pēc nosaukuma, tagad arī tālrunī. (4.0.1)
- **Ko tas dod:** lapa pasaka, cik nozīmīšu un aptuveni cik naudas vajag nākamajam Steam līmenim un cik XP dod visi atvērtie komplekti kopā. Pilnie komplekti un kārtis, kas vēl krīt par velti, tiek skaitīti atsevišķi. (4.0.1)

## Neredzams draugiem (3.2.9)

- **Arī Android un iPhone:** spēles laika un sasniegumu lapas rāda, vai esat paslēpts, un “Parādīt mani tagad” vai “Atkal mani paslēpt” to maina šai izpildei. Arī tālrunī ir visi iestatījumi.
- Kamēr spēles tiek idlotas, Steam jūs draugiem rāda kā bezsaistē. Pēc tam atgriežas jūsu iepriekšējais statuss. Jūsu profilā tas neko nemaina: stundas un nesen spēlētās spēles tur paliek redzamas, kā to atļauj jūsu privātuma iestatījumi.

## Samaksātās cenas (3.3.0)

- **Arī Android un iPhone:** lapa “Samaksātās cenas” bibliotēkā rāda summas, pirkumus un termiņus, ar meklēšanu un filtriem. To redz tikai administratora tālruņi, ja datorā neizvēlaties citādi, un tālrunis neko nepatur.
- Tas, ko pirkāt un cik tas toreiz maksāja, no šī datora tad nonāk šajos tālruņos, tikai pa šifrēto līniju. Maksājumu dati netiek ne lasīti, ne sūtīti.

## Pārdodiet visu inventāru savā tempā (3.2.5)

- **Android un iPhone:** kamēr dators pārdod, sākumlapa rāda to pašu ar pauzi, apturēšanu un ātrumu. Tālrunis nekad nesāk pārdošanu un nekad to neapstiprina.
- **Lai Steam Guard tiek līdzi:** ja gribat, pēc noteikta priekšmetu skaita ieturiet garāku pauzi, gaidiet, kamēr neapstiprinātu piedāvājumu ir par daudz, un izvēlieties secību (kā sarakstā, vispirms dārgākie vai lētākie, spēle pēc spēles). Apstiprināšana paliek jums, Steam lietotnē.

## Paslēpiet atsevišķas spēles katrā sarakstā (3.2.2)

- **Android un iPhone:** pieskarieties spēlei, tad “Paslēpt spēli”. Lapa *Saraksti* rāda, cik ir paslēpts, un atgriež vienu vai visas.
- **Tā darbojas tālāk:** paslēpta spēle joprojām idlo un joprojām skaitās kopsummās. Ar to tā atšķiras no izņēmumu saraksta, kas spēli aptur, bet turpina rādīt.

## Android lietotne: izmēģiniet to bez datora (2.9.0)

- **Demo:** *Izmēģināt demo* tukšajā sākumlapā (vai lietotnes iestatījumu apakšā) atver izdomātu datoru ar izdomātām spēlēm. Katru lapu var atvērt un lietot, nekas netiek sūtīts. iPhone lietotnē tas ir jau kādu laiku.
- **Ko lietotne dara, vienuviet:** lietotnes iestatījumu apakšā tagad atradīsiet, kam lietotne domāta, ko par to saka Steam noteikumi, privātuma politiku un pirmkodu.
- **Gatava Google Play veikalam:** katrs laidiens tagad satur arī failu veikalam (`Google-Play.aab`). Tajā esošajai lietotnei nav sava atjauninātāja, jo to tur dara Google Play. Lietotne no GitHub turpina atjaunināties pati, kā līdz šim.
- **Demo režīmā redzat tikai demo:** kamēr tas ir atvērts, paziņojumi, pastāvīgais ziņojums, flīze un logrīki ir tikai par izdomāto datoru. Jūsu īstais dators turpina idlot, bet tālrunis par to neziņo. Kad demo pametat, tas atgriežas pats, un demo pavadītais laiks neskaitās kā pārtraukums. Ja demo atstājat atvērtu un tālruni noliekat, jūsu dators atkal ziņo apmēram pēc stundas. (2.9.9)
- **Android: “Progress tiešraidē” izdziest uzreiz:** progress statusa joslā pēc izslēgšanas mēdza palikt līdz četrām minūtēm, jo tālrunis vēl gaidīja datora atbildi. Tagad tas pazūd tūlīt un neatgriežas, arī pēc paziņojumu izslēgšanas un ieslēgšanas. Mazais klusais ziņojums pieder pie “Ziņot uzreiz”; Android to prasa, kamēr līnija ir atvērta. (2.9.9)

## Tālruņu pārvaldība: katram tālrunim sava atslēga un savas tiesības (2.5.7)

- **Katrs tālrunis atsevišķi:** *Iestatījumi → Tālvadība no tālruņa* uzskaita visus savienotos tālruņus ar nosaukumu, ierīci, to, kad tie pēdējo reizi redzēti un pa kuru ceļu. Katru var pārdēvēt un izrakstīt vienu pašu, pārējie paliek savienoti.
- **Tiesības:** Tikai skatīties, Vadīt vai Administrators katram tālrunim. Pārējos drīkst pārvaldīt tikai administratora tālrunis. Dators tiesības pārbauda pie katra pieprasījuma; lietotne tikai paslēpj neatļauto.
- **Izrakstīts nozīmē ārā, arī ceļā:** katram tālrunim tagad ir sava atslēga gan datoram, gan Cloudflare pastkastei. Līdz šim jauns kods veciem tālruņiem pastkasti neaizvēra. Dators palūdz vecāku pastkasti iestatīt vēlreiz; tālruņi to nemana.
- **Nav jāsavieno no jauna:** jau savienotie tālruņi turpina kā agrāk un ar jauno lietotni savu atslēgu paņem paši. Izrakstīts tālrunis to laipni pasaka un piedāvā savienot vēlreiz.
- **Arī bez loga:** `steam-idle phones` to pašu dara komandrindā, un administratora tālrunis – tālruņa lietotnē.

## Programmas iestatījumi tālrunī (2.9.8)

- **Gandrīz katrs datora programmas slēdzis, skaitlis un izvēle tagad ir tālrunī:** sadaļā *Iestatījumi → Programmas iestatījumi*, ar tādām pašām lapām kā logā. Ko maināt, datorā stājas spēkā uzreiz, mājās un ceļā.
- **Atrast, nevis ritināt:** viena meklēšana iziet cauri visām lapām. Katrs iestatījums rāda, ko tas dara un kas ir ieteicams, un viens pieskāriens ieteikumu atgriež.
- **Jūs nosakāt, kurš drīkst:** tālruņi ar tiesībām “Tikai skatīties” tikai skatās. *Tālruņi ar tiesībām “Vadīt” drīkst mainīt programmas iestatījumus* var izslēgt. Lapām par piekļuvi, pierakstīšanos un citiem pakalpojumiem vienmēr vajag administratora tālruni.
- **Joprojām tikai datorā:** tabulas, pierakstīšanās, pogas, dizains un dažas lietas, kas varētu jums aizslēgt durvis. Paroles un atslēgas nekad neceļo, tālrunis redz tikai to, vai tāda ir saglabāta. Pamazām sekos vēl.

## Šīs ierīces nosaukums (2.7.3)

- **Vairs nekāda bezvārda “iPhone”:** dators tagad pats rāda precīzo modeli, piemēram, “iPhone 17 Pro”. Jau savienotie tālruņi to paziņo, kad nākamreiz sasniedz datoru, nevienam nav jāsavieno no jauna.
- **Nosaukums no iPhone iestatījumiem:** Apple to no lietotnēm slēpj. Lietotne Shortcuts to drīkst nolasīt un nodot tālāk: *Iestatījumi → Šīs ierīces nosaukums* tālruņa lietotnē rāda četrus soļus. Ar automatizāciju tas pats paliek aktuāls.
- **Vai savs nosaukums:** turpat varat ierakstīt savu vai vienmēr rādīt modeli. Datorā dots nosaukums ir pirmais.

### Android tālruņi rāda savu modeli (2.8.7)

- **“Galaxy S24 Ultra”, nevis “SM-S928B”:** tālruņu sarakstā Android tālrunis tagad pats parādās ar modeļa nosaukumu, ar kādu to pārdod. Lietotnei līdzi nāk vairāk nekā 12 000 tālruņu un planšetdatoru no Google publiskā ierīču saraksta, tiešsaistē nekas netiek meklēts.
- **Izlemjat jūs:** *Lietotnes iestatījumi → Šīs ierīces nosaukums* piedāvā modeli (ieteicams), nosaukumu no Android iestatījumiem vai savu. Datorā dots nosaukums ir pirmais.
- **Ražotājs priekšā, ja gribat:** jauns slēdzis “Pixel 8” pārvērš par “Google Pixel 8” un “iPhone 17 Pro” par “Apple iPhone 17 Pro”. Tas ir gan Android, gan iPhone ierīcēs un sākumā izslēgts.
- **Nav jāsavieno no jauna:** jau savienotie tālruņi to paziņo, kad nākamreiz sasniedz datoru. Turpmāk tie ziņo arī par jaunu nosaukumu vai jaunu Android versiju.
- **iPhone: ražotāja slēdzis redzamā vietā:** “Pirms modeļa rādīt ražotāju” tagad ir tieši sadaļā *Lietotnes iestatījumi*, ne tikai aiz “Šīs ierīces nosaukums”. Ja jūsu tālrunim ir savs nosaukums, slēdzis pasaka, ka pašlaik tas neko nemaina. To saka arī Android. (2.9.3)

## Ziņapmaiņa starp datoru un tālruņiem, pilnībā šifrēta no gala līdz galam (2.5.8)

- **Rakstiet cits citam:** jaunā lapa *Ziņapmaiņa* sūta ziņas no datora uz tālruni un atpakaļ. Ar vairākiem tālruņiem ir privātas sarakstes un grupas, arī no tālruņa uz tālruni. Mājās pa Wi-Fi, ceļā caur jūsu paša Cloudflare pastkasti.
- **Šifrēts no gala līdz galam:** katru ziņu aizzīmogo ierīce, kas to sūta, un atvērt to var tikai saņēmējas. To nevar izlasīt ne Cloudflare, ne dators pa vidu starp diviem tālruņiem. Vecās atslēgas regulāri tiek izmestas, un izrakstīts tālrunis jaunas ziņas nesaņem.
- **Pilnīgi slepeni:** aizklājiet ziņas, līdz kāds tām pieskaras, lieciet tām pēc izlasīšanas pašiznīcināties, salīdziniet 60 ciparu drošības numuru vai iznīciniet visu ar vienu pogu.
- **Izlemjat jūs:** ko atklāj paziņojums, vai citi redz, ka kaut ko izlasījāt, cik ilgi ziņas paliek un cik bieži mainās atslēgas. Lietotnē sadaļa “Kas ir aizsargāts” pasaka, kas ir drošs un kas ne.

**Kas ir aizsargāts**

- Katra ziņa tiek aizzīmogota sūtītāja ierīcē un atveras tikai saņēmēju ierīcēs (HPKE ar X25519 un AES-256, parakstīts ar Ed25519). To nevar izlasīt ne Cloudflare, ne – starp diviem tālruņiem – dators pa vidu.
- Dators redz, kas kam un kad raksta un apmēram cik daudz. Cloudflare redz tikai to, ka kaut kas iet garām.
- Vēstuļu atslēgas tiek regulāri mainītas un izmestas. To, ko kāds ieraksta šodien, pēc dažām nedēļām vairs nevar atvērt, pat ne ar nozagtu ierīci.
- Nav aizsargāts: atbloķēta vai inficēta ierīce, ekrānuzņēmumi, kāds, kas skatās pār plecu. Kamēr neesat salīdzinājis drošības numuru, pirmajai atslēgai tiek ticēts uz vārda. Nākotnes kvantu datori varētu atvērt ierakstītas vēstules.
- Ja visās ierīcēs ir vienādi iestatījumi, tās, kas piedalās, paziņo cita citai savus iestatījumus, aizzīmogotus kā katru ziņu. Neviena nepiedalās bez “jā” pašā ierīcē. Kas piedalās, var mainīt iestatījumus arī pārējām, piemēram, kad tiek dzēstas vecās ziņas.
- Neviens ārējs eksperts šo ziņapmaiņu nav pārbaudījis. Īstiem raķešu palaišanas kodiem, lūdzu, arī turpmāk lietojiet sarkano telefonu.

**Ziņapmaiņa: vienādi iestatījumi visās ierīcēs (2.9.5)**

- **Viens slēdzis, un visas ierīces ir vienisprātis:** ziņapmaiņas iestatījumos ieslēdziet “Vienādi iestatījumi visās ierīcēs”. Mainiet kaut ko vienā ierīcē, piemēram, cik ilgi ziņas paliek, un tas mainās datorā un katrā tālrunī, kas piedalās, gan privātās sarakstēs, gan grupās.
- **Pajautāts vienreiz, tad vairs nekad:** katra cita ierīce jautājumu parāda vienreiz, un nekas tur nemainās, pirms sakāt “jā”. Pēc tam viss notiek pats, arī ceļā. Ierīce, kas bija izslēgta, atgūst nokavēto, kad nākamreiz ir tiešsaistē.
- **Arī grupas:** grupu varat pārdēvēt un mainīt tās dalībniekus no katras ierīces, kas piedalās, ne tikai no tās, kurā tā izveidota.
- **Jūs nosakāt, ko koplietot:** sadaļā “Ko šī ierīce koplieto ar citām” katra ierīce var atsevišķus iestatījumus paturēt sev vai jebkurā laikā izstāties. Iestatījumi ceļo aizzīmogoti kā katra ziņa. Visām ierīcēm vajag šo versiju.

**Vienādi iestatījumi visās ierīcēs, ne tikai ziņapmaiņā (2.9.7)**

- **Viena izmaiņa, un tā ir spēkā visur:** “Vienādi iestatījumi visās ierīcēs” tagad ir sava lapa datora un tālruņu iestatījumos. Bez ziņapmaiņas tā aptver to, par ko jums ziņo, žurnālu, ping, izmaiņu žurnālu, atjauninājumus, ceļu uz datoru un citu. Dators piedalās ar iestatījumiem, kas tam ir kopīgi ar tālruņiem.
- **Kas paliek katrai ierīcei:** dizains, krāsas, teksta lielumi, pierakstīšanās, atslēgas un mapes nekad netiek koplietotas. Sadaļā “Koplietots no pārējiem iestatījumiem” katra ierīce var izlaist arī veselas tēmas.
- **Jau ieslēgts?** Tad katra ierīce vēlreiz pajautā, vai drīkst pievienoties arī pārējie iestatījumi. Kamēr nesakāt “jā”, koplietota tiek tikai ziņapmaiņa. Visām ierīcēm vajag šo versiju.

## iPhone lietotne ar Liquid Glass (1.4.2)

- Kopš 1.4.2 iPhone lietotne ir vietēja (SwiftUI). Sistēmā **iOS 26** tā tiek zīmēta Apple *Liquid Glass* stilā; iOS 17–18 – matētā stiklā. Instalējiet `…-iOS-unsigned.ipa` ar Sideloadly kā līdz šim – jūsu savienotie datori paliek.
- **Iestatījumi → Dizains** izvēlas izskatu (automātiski, Liquid Glass, matēts stikls, necaurspīdīgas kartītes), caurspīdīgu vai parastu stiklu, akcenta krāsu, fonu (ziemeļblāzma, krāsu pāreja, spēles vāks, vienkrāsains), tumšu/gaišu un vibrāciju. **Papildu** atver stūru noapaļojumu, atstarpes, saplūšanu, ciļņu joslu un statusa joslu (iOS 26), vākus, gredzenu vai joslu, atsvaidzināšanas intervālu, žurnāla lielumu, *pirms apturēšanas pajautāt*. Ieteicamās vērtības ir atzīmētas.
- Lietotnes ikona seko sākuma ekrānam: gaiša, tumša, tonēta un sistēmā iOS 26 caurspīdīga vai tonēta stikla. iPhone, kas vecāki par iOS 17, var lietot klasisko Flutter būvi (`…-iOS-Flutter-classic.ipa` v2.4.9 All-Files ZIP failā, pēdējā).

## iPhone lietotne ar visām detaļām un jaunu dizainu (2.0.5)

- **Katra kartīte atveras:** spēles laikam, sasniegumiem, bezmaksas pakotnēm, bibliotēkai, kopējām stundām, signālstieplei un Steam pasākumiem tagad ir katram sava lapa. Arī katrai spēlei, ar cenu, iziešanas laiku, ProtonDB un tās sasniegumiem. Slepenie paliek aizklāti, līdz tiem pieskaraties. Android lietotnē ir tās pašas lapas.
- **Jauns izskats sistēmai iOS 27:** vāki no apakšas pildās ar krāsu, līdz mērķis sasniegts, lieli skaitļi vienā skatienā pasaka, kas notiek, un kartītes un pogas ir Liquid Glass. Vecāki iPhone no iOS 17 dabū matētu stiklu.
- **Arī ārpus lietotnes:** Live Activity bloķēšanas ekrānā un Dynamic Island, logrīki, slēdži vadības centrā, Siri un Shortcuts, un vibrācija. Visu var izslēgt vai pielāgot iestatījumos.
- **Godīga piezīme:** instalēti ar Sideloadly, logrīki droši vien rādīs tikai norādi, nevis skaitļus, jo neparakstītajam failam trūkst Apple atļaujas kopīgai mapei. Līdz šim šie papildinājumi darbojušies tikai Apple simulatorā, ne īstā iPhone.

## iPhone lietotne: nosaukums, demo un AltStore (2.0.6)

- **Jauns nosaukums iPhone ierīcē:** lietotni tagad sauc *Idle Remote*. Tas nav oficiāls Valve produkts. Datora programma un Android lietotne savus nosaukumus patur, un jūsu savienotie datori paliek.
- **Izmēģiniet bez datora:** *Izmēģināt demo* sākuma ekrānā vai sadaļā *Par* atver visas lapas ar izdomātu datoru un izdomātām spēlēm. Josla to pasaka, uz Steam nekas netiek sūtīts, un viena sekunde skaitās kā minūte.
- **TestFlight un AltStore PAL ir sagatavoti, bet vēl nav atvērti.** Tiem vajag maksas Apple kontu un Apple pārbaudi katrai versijai. Līdz tam instalējiet ar Sideloadly kā līdz šim. AltStore PAL pieejams tikai ES, Japānā un Brazīlijā.

## Paziņojumi tieši no tālruņa lietotnes (2.3.7)

- **Android: uzreiz, bez otras lietotnes:** tālruņa lietotne tur savu līniju uz datoru, mājās tieši un ceļā caur jūsu paša pastkasti. Android tās dēļ rāda mazu klusu ziņojumu, ko varat paslēpt. Par ko ziņot, izvēlaties jūs.
- **iPhone: sagatavots, nav pabeigts:** īstam push vajag maksas Apple izstrādātāja kontu un atslēgu jūsu paša Cloudflare pastkastē. Līdz tam iOS nosaka, kad lietotne drīkst paskatīties, tāpēc ziņojums var kavēties.
- **Testa poga:** datorā un tālruņa lietotnē. Lietotne ntfy paliek kā cits ceļš, bet vairs nav vajadzīga.
- **Ja lietojat pastkasti:** datorā iestatiet to vēlreiz, tad ziņojumi atnāk uzreiz arī ceļā. Tālruņi paliek savienoti.

**Tālruņa lietotne paziņo par jaunām versijām (4.0.2)**

- **Tālrunis dod ziņu, kad iznāk jauna versija:** ziņojums nosauc versiju un vienā rindiņā pasaka, kas jauns, lietotnes valodā. Pieskaroties atveras izmaiņu žurnāls.
- **Nekādu jaunu plūdu:** par pirmo versiju paziņo uzreiz, viss, kas seko sešu stundu laikā, pienāk kopā vienā ziņojumā. Iespējams arī reizi dienā vai katra atsevišķi, vai nemaz.
- **Android un iPhone:** to prot abas lietotnes. Bez Apple push iOS izlemj, kad iPhone drīkst paskatīties, tāpēc tur ziņojums var kavēties vairākas stundas. Lietotne to pasaka blakus slēdzim.
- **Versiju atrod jūsu dators:** datora programma to nodod tālāk, tiklīdz faili ir gatavi, pat ja tā tikko pati atjauninājusies. Tam jābūt ieslēgtai tās pašas atjauninājumu meklēšanai.

**Paziņojumi: viens ziņojums 29 vietā un kārtīgāki iestatījumi (2.9.6)**

- **Viens ziņojums 29 vietā:** jaunas bezmaksas pakotnes un pabeigtas spēles tiek savāktas un atnāk kopā, piemēram, “Klāt ir 29 jaunas bezmaksas pakotnes 💸”, ar pirmajiem nosaukumiem zemāk. Tagad tiek skaitītas arī pakotnes, ko programma pievieno pati, tiklīdz tās parādās.
- **Vispirms kas, tad kad:** tālruņa lietotnes paziņojumu lapa tagad šādā secībā jautā, par ko gribat dzirdēt un kad: tiklīdz iestājas miers, ik pēc noteikta laika, reizi dienā vai uzreiz. “Kad” attiecas uz visiem šī datora tālruņiem, un to var mainīt tālrunī un datorā.
- **Surogātpasta draugiem:** katra pakotne kā atsevišķs ziņojums joprojām ir iespējama ar “Uzreiz, katrs atsevišķi (daudz ziņojumu)”. Tikai tas vairs nav noklusējums.
- **ntfy pārcēlies uz aizmuguri:** papildu lietotne ir salocīta un labāk izskaidrota. Sistēmā Android tā nevienam nav vajadzīga, tālruņa lietotne ziņo pati. Tā palīdz tikai iPhone ierīcē, ja ziņojumiem jāatnāk uzreiz.

## Push uz tālruni (1.8.8)

Sasniedz tālruni arī tad, ja tālruņa lietotne ir aizvērta vai neesat mājās. Ziņojumus rāda bezmaksas lietotne ntfy. Tie iet caur tās serveri, kas tos var lasīt un redz šī datora interneta adresi.

1. Instalējiet tālrunī bezmaksas lietotni ntfy (App Store vai Google Play).
2. Tur pieskarieties + un ievadiet zemāk redzamo kanāla nosaukumu.
3. Nosūtīt testu.

- **Kā tas darbojas:** ar Sideloadly instalētām lietotnēm Apple push neļauj, tāpēc ziņojumus saņem bezmaksas lietotne *ntfy* (iPhone un Android). Ieslēdziet, vienreiz ievadiet privāto kanālu lietotnē ntfy, nosūtiet testu.
- **Trauksme, kad dators apklust:** ja dators sastingst vai pazūd strāva vai internets, tālrunis pēc 30 minūtēm (iestatāms) iezvanās. Trauksme gaida gatava serverī, un dators to atbīda, kamēr vien ir dzīvs.
- **Arī no tālruņa:** tālruņa lietotnēs ir jauna sadaļa, kas ieslēdz push, parāda un nokopē kanālu un nosūta testu.
- **Izlemjat jūs:** pēc noklusējuma izslēgts, jo ziņojumi iet caur ntfy serveri. Var iestatīt, par ko ziņot, klusās stundas, savākšanu, svarīgumu, dienas ierobežojumu, savu serveri un vēl citu, arī servera režīmā bez loga.
- ntfy.sh atļauj ierobežotu ziņojumu skaitu no vienas interneta adreses dienā. Ar VPN to dalāt ar svešiniekiem. Ar bezmaksas ntfy kontu un tā pilnvaru jums ir savs limits.

## Labrīta pārskats (1.9.6)

Īss ziņojums katru rītu: cik stundu sakrājies kopš pēdējā pārskata, jaunas bezmaksas spēles, sasniegumi un kļūdas. Tas, kas uz tālruni iet caur svešu push serveri, satur tikai skaitļus, ja vien tur neatļaujat spēļu nosaukumus.

- **Katru rītu tālrunī:** cik stundu kopš pēdējā pārskata pienācis klāt un kurām spēlēm, jaunas bezmaksas spēles, sasniegumi, kļūdas un kas šobrīd darbojas. Pārskats atnāk tālruņa lietotnē un arī caur ntfy, ja push ziņojumi ir ieslēgti.
- **Nekas netiek skaitīts divreiz:** programma iegaumē jūsu bibliotēkas attēlu un nākamajā rītā to salīdzina. Apturēšana, pauzes un atjauninājumi pa vidu neko nemaina.
- **No mājām iziet maz:** tajā, kas iet caur ntfy serveri, ir tikai skaitļi. Spēļu nosaukumi tur nonāk tikai tad, ja to ieslēdzat pats.
- **Izlemjat jūs:** laiks un dienas, kas tajā ir, cik nosaukumu, cik vēlu tas vēl drīkst atnākt, ja dators bija izslēgts, nekāda ziņojuma, ja nekas nav noticis. Poga pārskatu parāda jebkurā laikā.

## Steam pierakstīšanās ar tālruni (2.0.3)

Kad bezmaksas pakotnēm vajag jaunu pierakstīšanos, to sāk viens pieskāriens tālruņa lietotnē. Dators parāda QR kodu, jūs to noskenējat ar oficiālo Steam lietotni un tur apstiprināt. Neviena parole neiet caur šo programmu. Vajadzīga šifrēta tālvadība no tālruņa.

- **Sākt tālrunī, skenēt pie datora:** kad Steam pierakstīšanās ir beigusies, tālruņa lietotne rāda, kurš dators jautā. Viens pieskāriens, un šis dators parāda QR kodu, jūs to noskenējat un apstiprināt oficiālajā Steam lietotnē, un bezmaksas pakotnes turpina tur, kur apstājās.
- **Jūsu parole paliek pie Steam:** caur šo programmu tā neiet nekad. Saite ceļo tikai pa šifrēto savienojumu uz jūsu tālruni, nekad caur ntfy un nekad žurnālā. Apstipriniet tikai tad, ja tikko pieskārāties pats.
- **Atjaunojas pati:** dators apstiprināto pierakstīšanos glabā šifrētu ar AES-256 un atjauno to bez pārlūka. To var izslēgt, un var iestatīt arī ziņojumu uz tālruni, gaidīšanas laiku un nosaukumu, ko rāda Steam.
- **Godīga piezīme:** saites pieprasīšana no Steam pārbaudīta pa īstam. Viss pēc apstiprināšanas līdz šim pārbaudīts tikai ar simulētu Steam.

## Steam Deck (1.9.2)

Spraudnis [Decky Loader](https://decky.xyz/) vajadzībām rāda idlošanas statusu spēļu režīmā. Deck tikai skatās un dod komandas; pati idlošana joprojām notiek datorā.

1. **Iegūstiet Decky:** darbvirsmas režīmā instalējiet Decky Loader, ja tā vēl nav.
2. **Ielādējiet spraudni:** vēl darbvirsmas režīmā lejupielādējiet no laidiena `SteamIdleAutomation-vX.Y.Z-Steam-Deck.zip`. Neatpakojiet to.
3. **Instalējiet:** atpakaļ spēļu režīmā nospiediet pogu **…** → Decky (kontaktdakšas ikona) → zobrats. Zem *General* ieslēdziet *Developer mode*, tad izvēlieties *Developer → Install Plugin from ZIP File → Browse*.
4. **Savienojiet:** datorā ieslēdziet tālvadību no tālruņa. Spraudnī izvēlieties *Meklēt mājas tīklā* vai ierakstiet adresi, salīdziniet pirkstu nospiedumu ar to, kas datorā, un ierakstiet 8 zīmju kodu.

- **Rāda:** spēles laiku, sasniegumus un bezmaksas pakotnes ar progresu un atlikušo laiku, spēles, kas pašlaik darbojas, un kāpēc kaut kas pauzē. Punkts uz ikonas to parāda vienā skatienā: zaļš = darbojas, dzeltens = gaida, pelēks = izslēgts, sarkans = dators nav sasniedzams.
- **Ziņojumi:** mērķis sasniegts, viss pabeigts, pakotnes pievienotas, apturēts; vairāk zem *Iestatījumi*, citas opcijas zem *Papildu*.
- **Drošība:** tā pati šifrēšana, sertifikāta pārbaude un vienreizējie kodi, kas tālruņa lietotnei. Savienojums tiek glabāts Deck ierīcē failā, ko var lasīt tikai Deck lietotājs; pats fails nav šifrēts. *Jauns kods* vai jauna parole datorā pazaudētu Deck izslēdz.
- **Atjauninājumi:** Decky spraudņus no ZIP faila pats neatjaunina. Jauno ZIP instalējiet tāpat; jūsu savienojums paliek.
- **Godīga piezīme:** līdz šim pārbaudīts bez īsta Steam Deck. Visticamāk, pārsteigumi var būt vadības pults fokusā, ekrāna tastatūrā un gaidstāvē.

## Ceļā

### Tālvadība no tālruņa ceļā (bez VPN) (2.1.6)

Sasniedziet šo datoru no jebkurienes. Tālrunis un dators satiekas pastkastē jūsu pašu bezmaksas Cloudflare kontā. Cloudflare tikai pārnēsā aizzīmogotas vēstules: tās ir šifrētas, un atslēga ir tikai šim datoram un jūsu savienotajiem tālruņiem.

1. Izveidojiet bezmaksas kontu pie Cloudflare (vai lietojiet to, kas jums jau ir).
2. Atvērt pilnvaras lapu. Viss jau ir aizpildīts: “Continue to summary”, tad “Create Token”, un nokopējiet to.
3. Ielīmējiet to šeit un iestatiet. Programma pilnvaru lieto vienreiz un nepatur.
4. Tad savienojiet tālruni ar QR kodu. Pietiek vienreiz – mājām un ceļam.

- **Sasniedziet datoru no jebkurienes:** tālrunis un dators satiekas pie mazas pastkastes jūsu paša bezmaksas Cloudflare kontā. Iestatiet to vienreiz ar dažiem klikšķiem iestatījumos, grupā “Tālvadība no tālruņa”. Tālruņa lietotnes ceļu uzzina pašas, kad nākamreiz tās atverat mājās, bez jauna QR koda. Mājās tās ar datoru joprojām runā tieši.
- **Neviens nelasa līdzi:** katra ziņa tiek aizzīmogota ar AES-256, pirms tā atstāj datoru vai tālruni. Cloudflare nes tikai aizvērtas aploksnes. Maršrutētājā netiek atvērts neviens ports, un jūs nosakāt, vai tālrunis ceļā drīkst vadīt, pierakstīties platformā Steam un redzēt žurnālu, vai tikai skatīties.
- **Pārbaudīts ar īstu iPhone:** ceļš caur Cloudflare darbojas mobilajos datos, pat ja dators un tālrunis katrs ir savā VPN (Proton VPN). VPN drīkst palikt ieslēgts abās ierīcēs.
- **Viena kartīte divu vietā:** Wi-Fi mājās un Cloudflare ceļā tagad ir kopā, ar vienkāršākiem paskaidrojumiem. Kad pastkaste ir iestatīta, tās iestatīšanas soļi pazūd.
- **Adrese paliek:** QR koda adrese tiek iegaumēta. Citu izmanto tikai pēc jūsu apstiprinājuma. Jau savienotos tālruņus tas neskar.
- **Pa kuru ceļu tas iet?** Kartīte rāda, vai tālrunis šobrīd ir savienots caur Wi-Fi, Tailscale vai Cloudflare, vai arī kad tas tur bija pēdējo reizi. Visos trijos datora logos.
- Parasti to atstājat, kā ir. Cita adrese vajadzīga tikai Tailscale vai otram tīklam, un pirms maiņas programma pajautā. Cloudflare šajā sarakstā nav, jo šo ceļu tālrunis atrod pats. (2.2.3)

### Savienojiet tālruni no jebkurienes (2.7.2)

- **Mājas tīkls nav vajadzīgs:** *Iestatījumi → Tālvadība no tālruņa → Mājās un ceļā* rāda QR kodu. Noskenējiet to ar tālruņa lietotni – ar mobilajiem datiem, citā Wi-Fi vai ar ieslēgtu VPN. Līdz šim tālrunim vienreiz bija jābūt tajā pašā Wi-Fi.
- **Ielūgums, nevis galvenā atslēga:** QR kods ielaiž vienu tālruni, uz 10 minūtēm, un neko citu neprot. Abus skaitļus var iestatīt. Kopīgā savienošanas koda tajā nav. Tālrunis uzreiz dabū savu atslēgu, tāpēc varat tam dot tiesības un to izrakstīt tāpat kā jebkuru citu.
- **VPN tiek nosaukts vārdā:** ja dators neatbild un ir ieslēgts VPN, tālruņa lietotne to tagad pasaka un pastāsta, kas palīdz, nevis tikai “nav sasniedzams”.
- **Kas vajadzīgs:** pastkaste jūsu paša Cloudflare kontā. Dators pasaka, ja jūsējā ir par vecu un jāiestata vēlreiz.

### Tālrunis var pievienot citu tālruni (2.8.8)

- **Nevienam nav jābūt pie datora:** tālrunis, kas ir administrators, sadaļā *Pārvaldīt tālruņus → Savienot vēl vienu tālruni* rāda QR kodu. Otrs tālrunis to noskenē, vai arī aizsūtāt to kā saiti. Tas darbojas no jebkurienes caur jūsu paša Cloudflare pastkasti.
- **Jūs nosakāt, ko jaunais drīkst:** tikai skatīties vai vadīt, cik ilgi QR kods ir derīgs un cik tālruņu tas ielaiž. Par administratoru tas nevienu nepadara; to pēc tam izdarāt sarakstā. Ja aicinošais tālrunis zaudē administratora tiesības, tā QR kods uzreiz vairs nav derīgs.
- **Kas vajadzīgs:** šī versija datorā un administratora tālrunī, un pastkaste. Jaunajam tālrunim vajag 2.7.2 vai jaunāku versiju.

### Tālruņu saraksts: cik vecs ir Android drošības atjauninājums? (2.9.4)

- **Android tālruņa īstais vecums:** Pixel tālruņi vienmēr saka tikai “Android 17”, pat pēc lieliem atjauninājumiem. Savienoto tālruņu saraksts datorā tagad rāda arī drošības atjauninājuma datumu. Tālruņa lietotne to sūta tikai jūsu datoram un vēlreiz pēc katra atjauninājuma.
- **Kavētāji krīt acīs:** ja atjauninājums ir vecāks par 90 dienām, blakus parādās ⚠. Dienu skaitu var iestatīt (“Atzīmēt drošības atjauninājumus, kas vecāki par tik dienām”) vai datumu izslēgt (“Rādīt Android tālruņu drošības atjauninājuma datumu”), abus sadaļā *Tālvadība no tālruņa → Papildu*. Arī lietotnei tālrunī vajag šo versiju.

### Otrs ceļš: Tailscale (VPN)

Instalējiet [Tailscale](https://tailscale.com/) datorā un tālrunī un lietojiet adresi, kas atzīmēta *Tailscale* (100.x.x.x). Neatveriet portu maršrutētājā.

**Proton VPN un līdzīgie šeit nepalīdz:** tie ved jūsu tālruni internetā, nevis uz jūsu pašu ierīcēm, un Android vienlaikus darbina tikai vienu VPN. Tailscale (privātai lietošanai bez maksas) savieno jūsu pašu ierīces tieši un šifrēti.

Izstrādātājiem: API ir aprakstīts failā [`docs/REMOTE_API.md`](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/REMOTE_API.md).

## Mazas svinības, kad kopējais spēles laiks sasniedz mērķi, datorā un tālrunī (3.0.7)

- **20 000 stundu ir tikai vienreiz:** kad jūsu kopējais spēles laiks sasniedz mērķi, dators un tālruņa lietotne to pasaka. Katru mērķi svin tieši vienreiz, arī pēc restartēšanas. Ja to pārsniedzāt ne vairāk kā 7 dienas pirms šī atjauninājuma, svinības tiek atgūtas.
- **Tās nemaisās pa kājām:** maza piezīme ar pogu “Rādīt attēlu”, nekas vairāk. Tā gaida, kamēr spēlējat pats, un naktī – līdz rītam.
- **Attēls, ar ko dalīties:** jūsu stundas, tas, cik dienu tas būtu bez pārtraukuma, datums un spēļu skaits, platumā, kvadrātā vai stāvus. Datorā to saglabājat vai nokopējat, tālrunī kopīgojat. Līdz tam tas paliek jūsu ierīcē. Visi sasniegtie mērķi glabājas sadaļā *Sasniegtie mērķi*.
