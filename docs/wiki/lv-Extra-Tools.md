# Papildu rīki

Bez idlošanas programmai līdzi nāk neliela rīku kaste. Lielākā daļa ir **⚙ Iestatījumi** vai cilnē **🎁 Bezmaksas pakotnes**.

## 🃏 Kolekcijas kārtis (0.7.1)
Idlo spēles, kurās vēl var izkrist kārtis, un ik pēc 20 minūtēm pārbauda jūsu nozīmīšu lapu (`cards_check_minutes`). Pēc noklusējuma 4 spēles reizē (`cards_parallel`). Vajag bezmaksas pakotņu pierakstīšanos.

1.6.1: **Kāršu vākšana jūsu secībā:** septiņas secības (vismazāk kāršu, vismazāk spēlētās, nejauši …) un pēc izvēles iesildīšanās, kas vispirms darbina daudzas spēles līdztekus, līdz tajās var izkrist kārtis.

### Visas atlikušās kolekcijas kārtis vienā piegājienā, ar ziņojumu, kad kārts ir atnākusi (3.0.4)

- **Cita pēc citas:** poga “Kolekcijas kārtis” blakus spēles laika sarakstam iziet cauri visām spēlēm, kurās vēl ir kārtis. Spēles zem 3 stundām vispirms iesilst kopā, tad katra darbojas viena pati līdz pēdējai kārtij, tiek aizvērta, un sākas nākamā. Ar vairākām spēlēm uzreiz Steam kārtis gandrīz nedod.
- **Redzat, kad kārts ir klāt:** katra spēle rāda, cik kāršu atlicis un aptuveni kad nāks nākamā. Saraksts glabā atnākušās, ar nosaukumu un laiku, un tālrunis saņem ziņojumu: par katru kārti, par katru pabeigtu spēli, tikai beigās vai nekad. Tālruņa lietotnē tam ir lapa, kas piegājienu arī sāk un aptur.
- **Spēles laiks un sasniegumi pa to laiku gaida** un pēc tam turpina paši, tāpēc tajā laikā tie nekrāj stundas. Ja to negribat, izslēdziet “Pa to laiku apturēt Spēles laiku un Sasniegumus”; tad kārtis nāk lēnāk.
- **Jūsu pašu skaitļi paliek:** ja spēļu skaitu vai iesilšanu jau iepriekš mainījāt, ir izvēlēts “Savi skaitļi”. Visi citi četru spēļu vietā uzreiz saņem “Vienā piegājienā (ieteicams)”.

### Kāršu sargs (3.3.1)

- Jauna spēle bieži atnes kolekcijas kārtis, un neviens tās nevāc, kamēr kāds nenospiež “Sākt”. Kāršu sargs ik pēc dažām stundām izlasa jūsu nozīmīšu lapu un pats sāk vākšanu. Tam vajag tīmekļa pierakstīšanos (sessionid un steamLoginSecure). Ja to apturat ar roku, šīs spēles liek mierā, līdz nāk jaunas kārtis.
- **Izslēgts, līdz to gribat:** izvēlieties, cik bieži tas skatās, vai tas vāc vai tikai ziņo, vai skaitās visas atvērtās kārtis vai tikai jaunās, cik daudzām jāgaida un vai darbojošais spēles laiks iet pirmais.
- Kārtīm vajag vairāk par divām spēles laika stundām, un tas izbeidz tiesības atdot spēli. Ja atdošanas aizsardzība ir ieslēgta, sargs gaida; sākot ar roku, vienmēr tiek ņemtas visas spēles.
- **Arī Android un iPhone:** kolekcijas kāršu lapa pasaka, kad dators skatījās pēdējo reizi, kad skatīsies atkal un kāpēc tas gaida. Tur ir arī visi iestatījumi.

## 🛒 Inventārs un tirgus (1.6.1)
- **Inventārs un tirgus** (blakus kolekcijas kārtīm): visi jūsu Steam priekšmeti ar lētāko piedāvājumu, to, ko saņemat pēc Steam maksas atskaitīšanas, to vērtību dārgakmeņos un to, vai vairāk dod pārdošana vai dārgakmeņi. Nozīmītes rāda, kuru kāršu trūkst un cik tās maksā. Jūsu piedāvājumi tiek salīdzināti ar lētāko.
- **Trūkstošās kārtis pie maiņas bota:** nozīmīšu saraksts rāda, kuras trūkstošās kārtis ir SteamCardExchange bota krājumā. Atveriet komplektu, un katra trūkstošā kārts rāda krājumu un cenu kredītos. Tas tikai tiek parādīts ar saiti, programma nekad nesūta maiņas piedāvājumu. Viens pieprasījums aptver visas spēles un tiek glabāts 6 stundas. Tas notiek tikai tad, kad to palūdzat, bez pierakstīšanās un konta datiem. Filtru, robežas un automātisko meklēšanu var pielāgot (`market_trade_*`). (1.9.1)
- **Pārdot tikai pēc jūsu “jā”:** tas ir izslēgts, līdz to atļaujat. Tad redzat precīzu sarakstu ar cenām un to apstiprināt, un Steam vēlreiz pajautā savā tālruņa lietotnē. Viens eksemplārs no katra priekšmeta un visas spīdīgās kārtis paliek, dārgi priekšmeti tiek piedāvāti tikai pa vienam, ir dienas ierobežojums, un pārdošana, kuras atbilde pazuda, nekad netiek atkārtota.
- **Pielāgojams:** cenas noteikums, zemākā cena, pauzes, ierobežojumi un vēl citi (`market_*`, `cards_order`, `cards_warmup_*` failā `config.json`). Pārbaudīts ar parauga datiem, vēl ne ar īstu pārdošanu platformā Steam.

### Vairāk kārtīm un tirgum (1.8.9)
- **Augstākais pirkšanas pieprasījums:** inventārs rāda, cik kāds par priekšmetu maksātu tieši tagad. *Pārdot pirkšanas pieprasījumiem …* pārdod uzreiz par šo cenu, bet tikai no jūsu noteiktas lētākā piedāvājuma daļas (noklusējums 70 %).
- **Jaunas cenas jūsu piedāvājumiem:** programma izrēķina jaunas cenas pēc jūsu cenas noteikuma un rāda veco un jauno blakus. Mainīts tiek tikai jūsu apstiprinātais. Nosakāt, cik zemu cena drīkst krist un no kāda vecuma un atšķirības to aiztikt.
- **Kāršu pakas:** jauna cilne rāda, kurām spēlēm varat izgatavot pakas, cik dārgakmeņu tās maksā un vai tas atmaksājas. Izgatavot un atvērt pakas var turpat, pēc priekšskatījuma un jūsu “jā”. Tā kā ne vienu, ne otru nevar atsaukt, abi ir izslēgti, līdz tos atļaujat.
- **Pārbaudīts tikai ar parauga datiem:** nekas no tā vēl nav izmēģināts ar īstu Steam kontu. Sāciet ar vienu lētu priekšmetu.
- **“Nav pierakstījies”, kaut gan ir:** savām kopienas lapām Steam izsniedz atsevišķu pierakstīšanos. Programma to tagad paņem pati caur savu pierakstīšanās logu; agrāk tā sūtīja veikala pierakstīšanos, ko Steam tur noraida. Tāds pats iemesls bija kāršu vākšanai un bezmaksas izpārdošanas priekšmetu skaitam pasākumu palīgā. Ja programmai vēl nav saglabāta pierakstīšanās loga, pierakstieties vēlreiz.

### Inventārs kā atsevišķa lapa (1.9.3)
- **Viss vienā sarakstā:** jaunā lapa *Inventārs* galvenajā logā rāda visus jūsu Steam inventārus kopā: kārtis, fonus, emocijzīmes, kāršu pakas un jūsu spēļu priekšmetus. Katru ar vērtību pēc Steam maksas atskaitīšanas, kā sarakstu vai saskaitītu pa spēlēm, ar filtriem pēc spēles, veida, stāvokļa un cenas.
- **Iztīrīt visu:** *Pārdot visu redzamo …* piedāvā to, ko atstāj jūsu filtrs. Pirms tam redzat katru priekšmetu, gabalu skaitu un to, ko saņemat pēc maksas atskaitīšanas; bez jūsu “jā” nekas netiek pārdots. Atkarībā no konta Steam pēc tam grib katru piedāvājumu apstiprinātu savā tālruņa lietotnē. Programma to pasaka, bet jūsu vietā izdarīt nevar.
- **Mīļākie paliek drošībā:** *Aizsargāt / noņemt aizsardzību* neļauj priekšmetu pārdot, pārvērst dārgakmeņos vai atvērt. *Nekad nepārdot šīs spēles priekšmetus* izlaiž veselu spēli. Priekšmeti virs jūsu noteiktas cenas (noklusējums 2) tiek piedāvāti tikai pa vienam.
- **Savi noteikumi:** zemāko cenu, eksemplārus, kas paliek, veidus, dienas ierobežojumus, pauzes, kolonnas un dubultklikšķi iestata tieši lapā. Tirgus logs patur savus, piesardzīgākos noteikumus. Sarakstu var saglabāt kā CSV failu.
- **Pārbaudīts tikai ar parauga datiem:** nekas no tā vēl nav izmēģināts ar īstu Steam kontu. Sāciet ar vienu lētu priekšmetu.

### Visa tirgus cenu vēsture (2.4.4)
- **“Visa tirgus cenu vēsture” (pēc noklusējuma izslēgta):** ielādē, cik katrs no ap 460 000 priekšmetiem ir maksājis, kopš tas pastāv: vispirms jūsu priekšmeti, lēnām un bez jūsu pierakstīšanās. Tas aizņem apmēram sešas līdz septiņas nedēļas darbības laika un ap pusgigabaitu; programma abus izrēķina pirms sākuma. Tā turpina pēc katras restartēšanas, to var pauzēt, un tā gaida, kamēr ielādējas jūsu inventārs vai tirgus saraksts. Apjoms, secība, laika posms, temps un lielums ir opcijas.
- **“Cik bieži atjaunināt”:** jūsu priekšmetiem (katru dienu) un visam tirgum (ik pēc 7 dienām, agrāk 30) tagad katram ir savs intervāls, no katras dienas līdz reizei gadā vai tikai ar roku. Pirms viss tirgus tiek ielādēts katru dienu, programma jūs brīdina ar skaitļiem: ap 14 GB lejupielādes mēnesī.
- **Ielādēts vienreiz, turpināts bez maksas:** pēc tam katra tirgus saraksta atjaunināšana pievieno jauno cenu. Tirgus skatā ir 30 dienu kolonna, un diagramma atveras, vairs nevaicājot Steam.

### Mainiet liekās kolekcijas kārtis ar draugiem (2.6.5)
- **“Kāršu maiņa” inventārā:** programma jūsu liekās kārtis salīdzina ar draugu publiskajiem inventāriem un uzskaita maiņas viens pret vienu, vienmēr tā pati spēle un tas pats veids. Citus cilvēkus var pievienot ar viņu apmaiņas saiti.
- **Tā tikai skatās:** programma nekad nesūta, nepieņem un neapstiprina piedāvājumu. Tā rāda precīzu sarakstu un pārlūkā atver Steam apmaiņas lapu; piedāvājumu saliekat, nosūtāt un apstiprināt pats. Ziņa sarakstei ir gatava kopēšanai.
- **“Mainīt kārtis” iestatījumos:** ko katrs no jums drīkst saņemt, cik eksemplāru paliek, spīdīgās kārtis, pabeigtas nozīmītes, cenas robeža, izlaistas spēles un pauze starp diviem inventāriem. Šaurā logā inventārs tagad rāda sarakstu, nevis nogrieztas cilnes.

### Novērojumu saraksts ar cenas signālu Steam tirgum (2.6.1)
- **“Novērojumu saraksts” inventārā:** ielieciet tajā priekšmetus ar labo klikšķi, no sava inventāra vai visa tirgus, vai ar tirgus lapas saiti. Katram izvēlaties zemāko un augstāko vēlmes cenu, kāpumu vai kritumu procentos, laika posmu un savu intervālu.
- **Tas tikai pasaka:** signāls nekad neko nepērk un nepārdod un Steam vaicā bez jūsu pierakstīšanās. Tas signalizē vienreiz, ir gatavs atkal, kad cena atgriezusies, un atnāk datorā un tālrunī. Klusajās stundās tas gaida, līdz tās beidzas.
- **“Cenas signāls” iestatījumos:** cik bieži tas pārbauda, kura cena skaitās, cik pārbaužu pēc kārtas vajag, atgādinājumi, klusās stundas un pauze starp diviem jautājumiem. Lielā slodzē tas palēninās pats.

### Inventārs atceras visu (2.3.8)
- **Saturs un cenas paliek:** lapa “Inventārs” atveras uzreiz ar pēdējo zināmo, arī bezsaistē vai bez pierakstīšanās. Vecas cenas kļūst pelēkas, nevis pazūd. Nekas nekad netiek pārdots par vecu cenu; vispirms Steam tiek pajautāts vēlreiz.
- **“Cenu vēsture”:** labais klikšķis uz priekšmeta rāda tā diagrammu ar pārdotajiem gabaliem, 30 dienu tendences kolonnu un eksportu CSV formātā. “Vērtība laika gaitā” rāda, cik jūsu inventārs bija vērts dienu pēc dienas.
- **“Viss tirgus” (pēc noklusējuma izslēgts):** ieliek kešatmiņā ap 460 000 priekšmetu ar cenu un piedāvājumiem un padara tos meklējamus. Tas jautā lēnām un bez jūsu pierakstīšanās, atceras savu vietu, un to var pauzēt. Visas robežas ir opcijas.

### Inventāra dienasgrāmata (2.4.0)
- **Katram priekšmetam ir vēsture (pēc noklusējuma izslēgta):** kad tā ir ieslēgta, katrā inventāra nolasīšanā ar datumu un laiku tiek pierakstīts, kas ir jauns, pazudis, kā kļuvis vairāk, mazāk, dārgāks vai lētāks. Spēle, kuras inventāru Steam neizsniedz, neskaitās pazudusi. Laiku pirms ieslēgšanas atgūt nevar.
- **“Vēsture”:** jauns skats uzskaita visas izmaiņas; “Kas bija kādā dienā” rāda, kas jums bija jebkurā dienā un cik tas tad bija vērts. Ar labo klikšķi uz priekšmeta izvēlieties “Skaits un cena laika gaitā”, un redzēsiet tā diagrammu, sarakstu un CSV eksportu.
- **Cik ilgi, izvēlaties jūs:** 3, 7, 14 vai 30 dienas, 3 vai 6 mēneši, 1 gads, viss vai savs dienu skaits; visiem priekšmetiem vai vienam. Īsāks laiks pajautā, pirms izdzēš vecākus ierakstus. Inventāru var nolasīt automātiski ik pēc 24 stundām, lai neviena diena netiktu izlaista.
- **Cenu un vērtības diagrammas** tagad piedāvā arī 3, 7 un 14 dienas un 6 mēnešus.

### Pārdodiet visu inventāru savā tempā (3.2.5)

- **Ātrumu nosakāt jūs:** pirms pārdošanas sākuma priekšskatījums jautā, cik bieži izlikt priekšmetu: ik pēc 5, 10, 15, 30 vai 60 sekundēm vai jebkuru skaitli no 2 sekundēm līdz 1 stundai (noklusējums 10). Tas uzreiz parāda, cik ilgi viss prasīs un kad būs gatavs.
- **Lai Steam Guard tiek līdzi:** ja gribat, pēc noteikta priekšmetu skaita ieturiet garāku pauzi, gaidiet, kamēr neapstiprinātu piedāvājumu ir par daudz, un izvēlieties secību (kā sarakstā, vispirms dārgākie vai lētākie, spēle pēc spēles). Apstiprināšana paliek jums, Steam lietotnē.
- **Pauze jebkurā brīdī:** josla rāda, kas ir izlikts, kad sekos nākamais priekšmets un cik ilgi vēl. Pa vidu varat ieturēt pauzi, turpināt, apturēt vai mainīt ātrumu. Kas jau ir izlikts, paliek izlikts.
- **Android un iPhone:** kamēr dators pārdod, sākumlapa rāda to pašu ar pauzi, apturēšanu un ātrumu. Tālrunis nekad nesāk pārdošanu un nekad to neapstiprina.

## 🧩 Pirkt trūkstošās kārtis (3.2.7)
Aprēķina, cik katras kārts jums vēl vajag līdz izvēlētajam nozīmītes līmenim, un atver Steam lapu ar jau ierakstītiem pareiziem skaitļiem. Pogu tur nospiežat pats; programma nekad neko nepērk.

- **Pareizais katras kārts skaits:** 5. līmeņa nozīmītei vajag piecas no katras. Ar 5 no 10 kārtīm saņemat piecas no katras trūkstošās un četras no katras, kas jums jau ir. Liekie eksemplāri un līmeņi, kas nozīmītei jau ir, tiek atņemti.
- **Viens komplekts vai daudzi uzreiz:** izvēlieties komplektus ar roku vai pieņemiet ieteikumu, piemēram, tikai iesāktos komplektus, tikai spēles ar noteiktu stundu skaitu, tikai tik komplektu vai tikai līdz budžetam. Komplektus ar vienu ļoti dārgu kārti var izlaist.
- Platformā Steam pārbaudiet cenas un nospiediet tur pogu. Steam izvieto pirkšanas pieprasījumus, un tam jūsu Steam makā vajag pietiekami daudz naudas. Nopirktās kārtis nedēļu nevar ne pārdot, ne mainīt. Vēl atvērtie pirkšanas pieprasījumi šeit netiek ieskaitīti.
- **Kur tas ir:** poga “Pirkt trūkstošās kārtis” inventārā, pie bezmaksas rīkiem un logā *Inventārs, nozīmītes un tirgus*. “Steam grozā” atver Steam lapu, kurā viss jau aizpildīts; ja vienā lapā nesatilpst, lapas nāk cita pēc citas.
- **Arī Android un iPhone:** “Pirkt trūkstošās kārtis” statistikā un kolekcijas kāršu lapā. Rēķina dators, tālrunis atver Steam lapu savā pārlūkā, kur jums jābūt pierakstītam.
- **Visi, ne tikai pirmie desmit:** dators tagad pamazām nolasa visu atbilstošo komplektu cenas neatkarīgi no tā, vai tālrunis ir atvērts. Tas jautā pietiekami lēni priekš Steam, tāpēc garš saraksts prasa dažas stundas, un pēc restartēšanas tas turpina, kur apstājās. (3.9.8)
- **Veca cena paliek redzama, ar datumu:** agrāk tā pēc sešām stundām pazuda un atgriezās kā “cena nav zināma”. Grozs joprojām nekad netiek pildīts ar vecām cenām; dators vispirms vēlreiz pajautā Steam. (3.9.8)
- **Redzat, cik tālu ir:** dators un tālrunis rāda, piemēram, “120 no 507” un pasaka, kāpēc cenas vēl trūkst. (3.9.8)
- **Pabeidziet, ko esat sācis:** saraksts tagad rāda tikai to, kā vēl trūkst katra komplekta nākamajai nozīmītei, tāpēc no 22 kārtīm komplektā paliek sauja. Skaits līdz izvēlētajam nozīmītes līmenim ir viena pieskāriena attālumā. (4.0.1)
- **Kārtojiet pa savam:** vismazāk trūkstošo kāršu, lētākie, visvairāk spēlētie vai pēc nosaukuma, tagad arī tālrunī. (4.0.1)
- **Ko tas dod:** lapa pasaka, cik nozīmīšu un aptuveni cik naudas vajag nākamajam Steam līmenim un cik XP dod visi atvērtie komplekti kopā. Pilnie komplekti un kārtis, kas vēl krīt par velti, tiek skaitīti atsevišķi. (4.0.1)

## 🏅 Jūsu Steam līmenis un lētākais ceļš augšup (3.3.5)

- **Kur jūs esat:** logs “Steam līmenis” cilnē “Bezmaksas pakotnes” rāda jūsu līmeni, jūsu XP un cik trūkst. Tas arī pasaka, no kurienes nāk jūsu XP un ko dod augstāks līmenis: vairāk vietas draugu sarakstā, jaunu vitrīnu ik pēc desmit līmeņiem un biežākas kāršu pakas.
- **Lētākais ceļš augšup:** izvēlieties nākamo līmeni, nākamo pilno desmitu vai savu līmeni. Programma izvēlas nozīmītes, kuru trūkstošās kārtis maksā vismazāk, priekšgalā liek tās, ko varat izgatavot bez maksas no jau esošām kārtīm, un saskaita cenu.
- **Jūsu noteikumi:** cenas ierobežojums vienam nozīmītes līmenim un visam kopā, cik augstu nozīmīte drīkst kāpt, ar spīdīgajām kārtīm vai bez tām. Spēles, kurās jums vēl krīt kārtis, ir izlaistas, ja vien tās negribat.
- **Nekas netiek pirkts pats:** atveras paša Steam lapa ar trūkstošajām kārtīm, un pogu tur nospiežat jūs. Pirms nākamā pirkuma šis komplekts tiek nolasīts vēlreiz, tāpēc nekas netiek nopirkts divreiz.
- **Arī Android un iPhone:** lapa “Steam līmenis” bibliotēkā rāda līmeni, mērķi un sarakstu. Tālruņi, kas drīkst vadīt datoru, var likt tam vēlreiz pavaicāt Steam un meklēt lētākus komplektus. Datorā izvēlaties, kuri tālruņi to redz.
- Vajag jūsu Steam Web API atslēgu un publisku profilu, bet ceļam ar kārtīm – jūsu pierakstīšanos Steam tīmekļa vietnē. Ja gribat, programma regulāri paskatās un pastāsta par katru jaunu līmeni; tas ir izslēgts, līdz to ieslēdzat.
- **Vairs nekādu tukšu sarakstu bez paskaidrojuma (3.7.5):** ja ceļš uz nākamo līmeni neko nepiedāvā, datora programma un tālruņa lietotne tagad pasaka, kāpēc un kas palīdz, piemēram, tāpēc, ka jūsu nozīmītes ir pabeigtas vai spēlēs vēl izkrīt bezmaksas kārtis. Ja Steam lapu atkal pārbūvē, tās pasaka arī to.

## 🩺 Steam pārbaude pamana, kad Steam kaut ko maina (3.3.7)

- **Ko tā dara:** Steam dažreiz pārbūvē savas lapas, ne vārda nesakot, un tad kāds šīs programmas saraksts paliek tukšs. Logs “Steam pārbaude” cilnē “Bezmaksas pakotnes” uzdod Steam 26 jautājumus, ko programma uzdod arī citkārt, un pie katra rāda, vai atbilde ir tāda, kādu gaidīja, un kam tā vajadzīga.
- **Tā pasaka, kas tiešām nav kārtībā:** vai Steam kaut ko mainīja, vai beigusies jūsu pierakstīšanās, vai netiek pieņemta jūsu Web API atslēga, vai jūsu profils ir privāts, vai arī Steam uz brīdi nedarbojas? Katrai rindai ir paskaidrojums vienkāršiem vārdiem un tas, ko varat darīt.
- **Ziņojums kopēšanai:** viena poga rezultātu nokopē kā tekstu, lai labošana varētu sākties īstajā vietā. Tajā nav ne atslēgas, ne konta nosaukuma, ne kaut kā no jūsu atbildēm.
- **Pati, ja gribat:** programma regulāri paskatās un pasaka, kad Steam atbild citādi, un vēlreiz, kad atkal darbojas. Tā ierunājas tikai tad, ja otrs skatiens atklāj to pašu, tāpēc īsa aizķeršanās paliek klusa. Tas ir izslēgts, līdz to ieslēdzat.
- **Arī Android un iPhone:** lapa “Steam pārbaude” bibliotēkā rāda katru rindu, vispirms to, kam jāpievērš uzmanība. Tālruņi, kas drīkst vadīt datoru, var sākt pārbaudi. Datorā izvēlaties, kuri tālruņi to redz.
- Tā tikai lasa: nekas netiek pirkts, pārdots vai mainīts. Jautājumi, kuriem vajag jūsu atslēgu vai pierakstīšanos, tiek izlaisti, ja tās nav, un katru varat izņemt arī pats.

## 💖 Vēlmju saraksts un piedāvājumu signāls (0.7.5)
*Vēlmju saraksts …* cilnē “Bezmaksas pakotnes”: jūsu vēlmju saraksts ar šodienas cenām, atlaidēm un izpārdošanas beigām. **Piedāvājumu signāls** pārbauda ik pēc N stundām (`wishlist_check_hours`) un ieraksta rindu žurnālā, kad spēle sasniedz jūsu mazāko atlaidi (`wishlist_min_discount`, noklusējums 50 %) vai cenas robežu (`wishlist_max_price`). Par katru cenu tiek ziņots vienreiz.

### Vēlmes cenas jūsu vēlmju sarakstam (3.3.3)

- **Nosauciet savu cenu:** katra vēlmju saraksta spēle var dabūt savu cenu, mazāko atlaidi vai “tikai par zemāko cenu”. Kad tas piepildās, jūs to uzzināt. Visas citas spēles seko jūsu vispārīgajiem noteikumiem, un atsevišķas spēles var apklusināt.
- **Vai tas tiešām ir lēti?** Saraksts blakus šodienas cenai rāda zemāko cenu. Ar jūsu paša bezmaksas IsThereAnyDeal atslēgu tā ir zemākā cena, ko Steam jebkad prasījis; bez tās programma izmanto cenas, ko redzējusi pati.
- **Pateikts vienreiz un laikus:** ziņojums datorā, tālrunī un, ja gribat, platformā Discord un tamlīdzīgi, par katru piedāvājumu vienreiz. Ja vēlaties, dažas stundas pirms piedāvājuma beigām saņemat arī atgādinājumu. Līdz šim bija tikai rinda žurnālā. Programma nekad neko nepērk.
- **Arī Android un iPhone:** lapa “Vēlmju saraksts un piedāvājumu signāls” bibliotēkā rāda cenas, zemākās cenas un piedāvājuma beigas, ar meklēšanu un filtriem. Tālruņi, kas drīkst vadīt datoru, tur var iestatīt vēlmes cenas. Datorā izvēlaties, kuri tālruņi sarakstu redz, un tālrunis neko nepatur.

## 📅 Iznākšanas kalendārs (2.8.1)
Rāda, kad iznāk spēles no jūsu Steam vēlmju saraksta, un pasaka to jau iepriekš. Dažām spēlēm Steam nosauc precīzu dienu, citām tikai mēnesi, ceturksni vai gadu; tās ir zem mēneša, jo kalendārs nekad neizdomā dienu. Pierakstīties nevajag, bet vēlmju sarakstam jābūt publiskam vai jābūt ievadītai Web API atslēgai.

- **Jūsu vēlmju saraksts kā kalendārs:** *Bezmaksas pakotnes → Iznākšanas kalendārs* rāda katru spēli tās iznākšanas dienā, ar attēlu, mēnesi pēc mēneša vai kā sarakstu ar atpakaļskaitīšanu. Viens klikšķis atver veikala lapu.
- **Pabrīdina laikus:** ziņojumu saņemat dienu iepriekš, kad spēle ir iznākusi, kad datums ir paziņots un kad tas ir pārcelts. Datorā, tālrunī un, ja gribat, platformā Discord un tamlīdzīgi. Atsevišķas spēles var apklusināt.
- **Nekad neizdomā dienu:** ja Steam nosauc tikai mēnesi, ceturksni vai gadu, spēle stāv zem mēneša, nevis izdomātā dienā.
- **Paņemiet līdzi:** visas precīzās dienas var saglabāt kā kalendāra failu Google Calendar, Outlook vai tālrunim. Pierakstīties nevajag, bet vēlmju sarakstam jābūt publiskam vai jābūt ievadītai Web API atslēgai.

## 📰 Jūsu spēļu jaunumi (3.2.4)
Ielāpu piezīmes un jaunumi no jūsu spēļu veidotājiem, tā, kā tos publicē Steam. Ne pierakstīšanās, ne atslēga nav vajadzīga. Steam tiek jautāts spēle pēc spēles: bieži par to, ko spēlējat, reti par pārējo.

- **Viens saraksts visām jūsu spēlēm:** poga “Jūsu spēļu jaunumi” lapā *Statistika* rāda jums piederošo spēļu ielāpu piezīmes un paziņojumus, jaunākos vispirms. Tikai ielāpu piezīmes, tikai nelasītie, tikai spēles ar zvaigzni vai meklēšana. Tekstu lasāt tieši programmā, jūsu valodā, ja veidotāji to ir pārtulkojuši. Labais klikšķis uz darbojošās spēles atver tās jaunumus.
- **Paziņo, kad to gribat:** dodiet mīļākajām spēlēm zvaigzni, un saņemsiet ziņojumu, kad parādās kas jauns, datorā, tālrunī un, ja gribat, platformā Discord un tamlīdzīgi. Vairāki ieraksti tiek savākti vienā ziņojumā.
- **Saudzīgi pret Steam:** bez pierakstīšanās un bez atslēgas. Programma vaicā spēli pēc spēles, ne vairāk kā 240 reižu stundā: bieži par to, ko spēlējat, reti par pārējo. Ar lielu bibliotēku paiet diena vai divas, līdz par katru spēli ir pavaicāts vienreiz. Cik bieži un par kurām spēlēm, var iestatīt.
- **Android un iPhone:** to pašu sarakstu atver no lietotnes lapas *Bibliotēka*, un katra spēles lapa ved uz saviem jaunumiem. Kas izlasīts vienā ierīcē, ir izlasīts visās.

## 🔑 Aktivizēt atslēgas (0.7.4)
Ielīmējiet daudzas Steam atslēgas reizē; programma tās aktivizē pa vienai un ievēro Steam ierobežojumu. Rezultātu saraksts (`keys_redeemed.json`) atslēgas glabā tikai **maskētas**.

## 💾 Saglabājumi (0.7.8)
Uzskaita katru spēli, kurai šajā datorā ir Steam mākoņa saglabājumi. Izvēlētās vai visas spēles dublējiet kā ZIP, paturiet jaunākās N katrai spēlei (`savegame_keep`), atjaunojiet jebkuru rezerves kopiju. Pirms katras atjaunošanas vispirms tiek dublēti pašreizējie faili. Lai saglabājumus pārceltu uz citu datoru: nokopējiet rezerves kopiju mapi, izvēlieties to tur un atjaunojiet.

**Saglabājumu vietas ārpus Steam mākoņa (1.3.9):** ar Ludusavi datubāzi (atvērts manifests, lejupielādēts pēc pieprasījuma, glabāts kešatmiņā, reizi nedēļā atjaunināts pēc ETag) logs atrod arī saglabājumus mapēs AppData, Dokumenti, spēles mapē un reģistrā. Katra vieta tiek glabāta pārnēsājami (`<winAppData>/…`), tāpēc atjaunošana darbojas arī citā datorā. Opcijas: kuras spēles, saglabājumu/konfigurācijas vietas, citas sistēmas, Proton, reģistrs, drošības bremzes, vairāk spēļu mapju – pamata skats un “Papildu”. Licence: Ludusavi Manifest MIT, dati PCGamingWiki CC BY-NC-SA 3.0.

**Saglabājumu redaktors (1.4.1):** *✏ Rediģēt saglabājumu…* atver izvēlētās spēles saglabājumu failus un maina atsevišķas vērtības: JSON, INI/CFG, XML, plist, SQLite, Unity PlayerPrefs reģistrā un gzip/zlib saspiestus saglabājumus to pašu formātā, visu pārējo kā hex (skaitļu un teksta meklēšana, baitu labošana). Tiek ierakstītas tikai mainītās vērtības, pārējais paliek tieši tāds pats baits pa baitam. Pirms katras saglabāšanas fails tiek nokopēts uz `savegames/editor/<AppID>/` (*Atsaukt* to atgriež); ja spēle pa to laiku failu mainījusi, nekas netiek rakstīts. Vispirms aizveriet spēli. 22 opcijas (`save_editor_*`).

**Jauna galvenā cilne *💾 Saglabājumi* (1.4.7):** katra jūsu bibliotēkas spēle vienā sarakstā, blakus šajā datorā atrastie saglabājumi (Steam mākoņa mapes un Ludusavi vietas): avots, faili, lielums, pēdējā izmaiņa un līdz šim izveidotās rezerves kopijas. Meklējiet pēc nosaukuma vai AppID, rādiet visas spēles, tikai tās ar saglabājumiem vai tikai tās bez, un kārtojiet pēc nosaukuma, pēdējās izmaiņas, lieluma vai AppID – neatkarīgi no tā, kas idlo. *✏ Rediģēt saglabājumu…*, *💾 Dublēt tagad*, *📂 Atvērt mapi* un *Rādīt vietas* darbojas ar izvēlēto spēli; *📄 Atvērt jebkuru failu…* atver saglabājumu, ko meklēšana neatrada. Agrāk saglabājumu redaktors bija četru klikšķu dziļumā zem *Iestatījumi → Papildinājumi → Saglabājumi*. *✏ Rediģēt saglabājumu…* uzreiz atver redaktoru šai spēlei, *🗂 Saglabājumi …* atver rezerves kopiju logu ar jau izvēlētu spēli. Opcijas: meklēt automātiski, kad cilne atveras, rādīt arī bibliotēkā neesošu spēļu saglabājumus, rādīt rezerves kopijas un ko dara dubultklikšķis (rediģēt, rādīt vietas, atvērt mapi, dublēt). Saglabāts failā `config.json` (`savetab_*`).

**Saglabājumi vienkāršiem vārdiem, kodu izvēlne un modifikācijas (1.5.7):**
- **Nauda, nevis ķeburi:** nauda, pieredze, cepumi vai lodes redzami kā vienkāršas vērtības ar ātrajām pogām (+1 000 000, ×10, Maks.) un gataviem kodiem, piemēram, “salabot visu” vai “visas prasmes”. Pirmās spēles: Euro Truck Simulator 2, American Truck Simulator, Cookie Clicker, Geometry Dash, Buckshot Roulette, Farming Simulator 17.
- **🎮 Kodi un vienkārši vārdi:** šī jaunā poga cilnē “Saglabājumi” uzskaita arī kodus, konsoles komandas un palaišanas opcijas, kas ir pašās spēlēs (GTA IV, Skyrim, Fallout 4, Half-Life 2 …, kopā 20 spēlēs), un noliek vietā gatavu saglabājumu (Tomb Raider 2013, Just Cause 2).
- **Modifikācijas no to pašu GitHub repozitorija:** instalētas, atjauninātas un noņemtas ar vienu klikšķi, pirmā ir Buckshot Mod Menu. Instalētājs tiek palaists tikai tad, ja tā kontrolsumma sakrīt ar GitHub norādīto.
- **Tikai bezsaistē:** tiešsaistes spēles un spēles ar pretkrāpšanas aizsardzību paliek bloķētas. Katrs saglabājums pirms izmaiņām tiek dublēts un pēc tam nolasīts vēlreiz. Kravas auto vērtības pārbaudītas ar īstiem saglabājumiem, bet vēl ne darbojošā spēlē. Opcijas: `cheats_*` failā `config.json`, arī savi spēļu apraksti.

**Saglabājumi spēlēm, kas nav no Steam, drošāki reģistra saglabājumi (2.5.5):**
- **Spēles ārpus Steam:** cilne *Saglabājumi* tagad atrod arī saglabājumus spēlēm, ko pats pievienojāt Steam, un spēlēm mapēs, ko nosaucat. Tā tās uzmeklē Ludusavi datubāzē (ap 2700 spēļu, kuru Steam nav, un tās, kas ir arī citur).
- **Savas spēles:** visam, ko nepazīst neviens saraksts, ievadiet nosaukumu un izvēlieties mapes vai failus. Dublēšana un atjaunošana darbojas kā jebkurai citai spēlei. Veseli diski un tādas mapes kā Dokumenti tiek noraidītas.
- **Reģistra saglabājumi atjaunoti droši:** pirms atjaunošanas tagad tiek dublētas arī pašreizējās reģistra atslēgas, un jautājums tās uzskaita. Tiek rakstītas tikai atslēgas, ko datubāze piešķir šai spēlei; viss pārējais no rezerves kopijas paliek ārpusē. Ja kāda kopijas daļa ir bojāta, netiek mainīts nekas.
- **Vairs nekādu pusvērtību:** Unity spēles dažus skaitļus glabā neparastā veidā, ko rezerves kopijas agrāk pārgrieza uz pusēm. Tagad tie tiek paturēti baits baitā. Jaunas opcijas: arī visu lietotāju atslēgas, paturēt jaunākas vērtības vai atjaunot precīzi, lieluma ierobežojums. Reģistra saglabājumi spēlēm, kas sistēmā Linux darbojas ar Proton, vēl nav iekļauti.

### Saglabājumi, kas dublējas paši (3.3.4)

- **Spēlēts, beigts, saglabāts:** kad beidzat spēlēt kādu spēli, programma nokopē tās saglabājumus. Vispirms tā tos salīdzina ar pēdējo rezerves kopiju, tāpēc nekas netiek kopēts divreiz, ja nekas nav mainījies.
- **Tā pati aiz sevis sakopj:** katrai spēlei paliek piecas automātiskās rezerves kopijas vai tik, cik gribat. Varat iestatīt arī vecumu un ierobežojumu to aizņemtajai vietai. Jaunākā vienmēr paliek, un ar roku veidotas rezerves kopijas tas nekad nedzēš.
- **Jūsu noteikumi:** visas spēles, tikai dažas vai visas, izņemot dažas. Ja gribat, tā dublē arī tad, kad spēle sākas, vai ik pēc dažām minūtēm spēles laikā. Poga “Dublēt mainīto” to uzreiz izdara visām spēlēm. Ziņu par to saņemat tikai tad, kad kaut kas nogājis greizi, pēc katras rezerves kopijas vai nekad.
- **Arī Android un iPhone:** lapa “Saglabājumi” bibliotēkā rāda, kurām spēlēm ir rezerves kopijas, no kura laika un cik lielas. Tālruņi, kas drīkst vadīt datoru, tur var sākt dublēšanu. Uz tālruni nekad nenonāk neviens fails, un rezerves kopijas atliek atpakaļ tikai datorā.
- Tas darbojas, kamēr programma ir palaista, spēlēm, ko palaižat caur Steam. Mac datorā Steam nepasaka, kura spēle darbojas, tāpēc tur darbojas tikai poga. Tas ir izslēgts, līdz to ieslēdzat iestatījumos.

## 💽 Vieta diskā un instalācijas (0.7.6)
Katra Steam bibliotēkas mape ar brīvo vietu, katra instalētā spēle pēc lieluma un pēdējās spēlēšanas datuma, *Atvērt mapi*, *Atinstalēt programmā Steam*. **Pārpalikumi** (ēnotāju kešatmiņa, darbnīcas faili, pamestas lejupielādes no spēlēm, kuru vairs nav) nonāk tikai **atkritnē** – nekad netiek dzēsti galīgi, nekad ne spēles mape.

### Kuras spēles var iet, kad disks ir pilns (3.4.0)

- **Idlot nav spēlēt:** Steam katrai idlotai spēlei pieraksta “pēdējoreiz spēlēta: šodien”. Programma vispirms atņem savu idlošanu, tāpēc redzat, ko tiešām gadiem neesat aiztikuši.
- **Tikai tik, cik vajag:** jūs pasakāt, cik GB jābūt brīviem. Programma atzīmē tieši tik spēļu, vispirms lielas, kuras sen neesat spēlējis, un pirms tam pieskaita to, ko Steam aizmirsa izdzēst.
- **Atinstalē Steam:** jūs izvēlaties, Steam par katru spēli pajautā vēlreiz. Saraksts rāda, kurām spēlēm ir saglabājumu rezerves kopija, un viena poga vispirms izveido trūkstošās. Spēli var idlot arī neinstalētu.
- **Jūsu noteikumi:** brīdināt zem noteikta GB skaita vai diska daļas; vispirms ieteikt lielākās, visilgāk nespēlētās vai vismazāk spēlētās; nesen spēlētas, jaunas un bieži spēlētas spēles paliek; atsevišķas spēles un diskus var izlaist pavisam.
- **Arī Android un iPhone:** lapa “Atbrīvot vietu” bibliotēkā rāda katru disku un to pašu sarakstu. Tālruņi, kas drīkst vadīt datoru, var spēli aizsargāt. No tālruņa neko nevar atinstalēt.
- Saraksts ir logā “Instalācijas un diska vieta” cilnē “Atbrīvot vietu”. Ziņojums par gandrīz pilnu disku ir izslēgts, līdz to ieslēdzat iestatījumos sadaļā “Atbrīvot vietu pilnos diskos”. Atņemt var tikai idlošanu, ko šī programma ir pierakstījusi.

## 🗂 Sakārtot kolekcijas (0.8.0, pēc izvēles)
Veido papildu Steam kolekcijas pēc kārtulām, ko atzīmējat: žanrs, spēles laika grupas, instalētas, bezmaksas licences, 100 % sasniegumu. **Pēc noklusējuma nekas nenotiek.** Jūsu pašu kolekcijas nekad netiek aiztiktas – programma raksta tikai kolekcijas ar savu nosaukuma priedēkli (`SIA · `). Steam jābūt aizvērtam; vispirms tiek izveidota rezerves kopija, *Atjaunot rezerves kopiju* to atsauc.

### Kolekcijas, kas pēc kārtulām pildās pašas (1.5.3)
- **“Visas demoversijas”, “visas ar 100 % sasniegumu”, “viss ar vērtējumu 90 % vai labāk”:** sadaļā *🏷 Sakārtot kolekcijas …* katra kārtula uztur pilnu vienu Steam kolekciju vai pa vienai katram žanram, galvenajai birkai, vērtējumam, veidam, iznākšanas gadam vai izstrādātājam.
- **Veidnes un kārtulu redaktors:** 16 gatavas kārtulas zem *No veidnes* vai savas no 28 nosacījumiem (veids, žanrs, birkas, vērtējums, sasniegumi, spēles laiks, cena, Steam Deck, savas kolekcijas …), savienotas ar “visi” vai “vismaz viens”. Mazākais lielums, “tikai labākās 20” un izņēmumi ir zem *Papildu*; atbilstošo spēļu skaits redzams tiešraidē.
- **Nekas bez priekšskatījuma un rezerves kopijas:** priekšskatījums nosauc katru spēli, kas nāk klāt (＋) vai iet prom (−), tiek rakstītas tikai mainītās kolekcijas, un rezerves kopija vispirms tiek salīdzināta ar oriģinālu. Kamēr trūkst veikala datu, rakstīšana ir bloķēta. Jūsu pašu kolekcijas netiek aiztiktas nekad.
- **Kolekciju kārtulās (1.9.0):** iziešanas laiks, cik daļu no tā esat nospēlējuši, dienas kopš pēdējās spēlēšanas un ProtonDB ir jauni nosacījumi, tāpēc “Steam Deck verificēta un zem 10 stundām” ir viena kārtula. Starp jaunajām veidnēm ir *Pilnībā apgūtas* (100 % sasniegumu un spēlētas ilgāk, nekā vajag iziešanai) un *Pamestas* (sāktas, nepabeigtas un mēnešiem neaiztiktas). ProtonDB tiek jautāts par vienu spēli reizē un tikai par spēlēm, kas atbilst visiem pārējiem nosacījumiem. Atbildes tiek paturētas. Kamēr kāda vērtējuma trūkst, kolekciju rakstīšana paliek slēgta, lai neviena spēle neizkristu kļūdas dēļ. Iziešanas laiki nāk no IGDB ar jūsu bezmaksas atslēgu vai no jūsu ierakstītajiem laikiem.

## 🧹 Steam atliekas
Noņem tukšas `shadercache` mapes un atinstalētu spēļu pamestas reģistra atslēgas (pēc noklusējuma ieslēgts, `cleanup_steam_leftovers`). Pogas *Iztīrīt Steam atliekas tagad* un *Restartēt Steam*.

## 👥 Steam konti (1.5.9)
- **Viens klikšķis, nevis pierakstīšanās:** *Iestatījumi → Steam konti* uzskaita kontus, ko Steam šajā datorā jau atceras. Programma aptur to, kas darbojas, aizver Steam, iestata otru kontu un atkal palaiž Steam. Paroles nekad netiek lasītas, prasītas vai glabātas.
- **Katrs konts patur savas lietas:** pabeigtās spēles, bezmaksas pakotņu vēsture, spēles laika un sasniegumu iestatījumi, izņēmumi, Web API atslēga un veikala pierakstīšanās pieder vienam kontam un atgriežas, kad atgriežaties. Izvēlaties, ko turēt atsevišķi. Ja pārslēdzas viena programma, otra tai seko.
- **Nekas nepazūd:** pirms katras pārslēgšanās tiek dublēti divi Steam iestatījumi, un, ja kaut kas neizdodas, tie tiek atlikti; avārijas pārtraukta pārslēgšanās tiek pabeigta nākamajā startā, un pēc tam programma pārbauda, kurš tiešām pierakstījies.
- **Pēc pārslēgšanās** pēc noklusējuma nekas nesākas; ja gribat, sākas tas, kas darbojās pirms tam vai kas pēdējais darbojās tajā kontā. Sadaļā *Papildu*: gaidīšanas laiki, rezerves kopiju skaits, bezsaistes režīms, palaist Steam minimizētu, rādīt pierakstīšanās vārdus (`account_*` failā `config.json`).
- Pievienot kontu: programmā Steam izvēlieties “Change account” (nevis “Sign out”), vienreiz pierakstieties un atzīmējiet “Remember me”.

## 🎪 Steam pasākumi (1.6.2)
- **Kas notiek un kas vēl atvērts:** *Iestatījumi → Steam pasākumi* rāda pašreizējo Steam izpārdošanu, cik tās bezmaksas priekšmetu jums jau ir, kas izdarīts šodien, un nākamo izpārdošanu, festivālu un Next Fest datumus.
- **Vispirms atgādinājums:** pēc noklusējuma programma jums to tikai pasaka, šajā datorā un tālrunī, un katrs ziņojums pienāk vienreiz. Ja atļaujat, tā katru dienu iziet jūsu atklājumu rindu, bet tikai tad, kad izpārdošana par to kaut ko dod, un ar pauzi pēc katras spēles. Tā paņem arī dienas bezmaksas uzlīmi, ja izpārdošanā tāda ir.
- **Nekad nauda, punkti vai balsis:** nekas netiek pirkts, punkti netiek tērēti, un balss Steam Awards paliek jūsu. Rindas spēles pēc tam skaitās apskatītas. Ja Steam kaut ko maina, programma to pasaka un apstājas, nevis min.
- **Daudz opciju** sadaļā *Papildu*: kura rinda, cik dienā, pauze, diennakts laiks, kuri ziņojumi, cik dienas iepriekš (`event_*` failā `config.json`). Abām programmām progress ir kopīgs, tāpēc nekas netiek darīts divreiz. Pārbaudīts ar simulētu Steam; soļi, kuriem vajag pierakstīšanos, īstā kontā vēl nav darbojušies.
- Tālrunim vajag lietotnes versiju 1.6.2, un ziņojumu tas rāda datora programmas valodā. Palīgs darbojas abu programmu logos, ne servera režīmā.

## 📸 Ekrānuzņēmumi un darbnīcas faili vienā logā (1.6.3)
- **Visi ekrānuzņēmumi šajā datorā:** sakārtoti pa spēlēm, ar priekšskatījumu, meklēšanu, filtriem un lielumu. Spēļu nosaukumi nāk no jūsu datora, tāpēc tas darbojas arī bezsaistē.
- **Dzēšana ar drošības tīklu:** Steam jābūt aizvērtam, programma vispirms pajautā, un katrs attēls nonāk rezerves ZIP failā. Viens klikšķis visu atdod, arī ierakstu Steam sarakstā.
- **Eksportēt un pievienot:** saglabājiet attēlus kā ZIP vai mapi ar lasāmiem nosaukumiem vai ielieciet savus PNG un JPG attēlus Steam ekrānuzņēmumu sarakstā. Programma neko neaugšupielādē un nepublicē, to darāt pats platformā Steam.
- **Darbnīca:** katrs lejupielādētais priekšmets ar nosaukumu, lielumu un stāvokli: aktuāls, gaida jaunāka versija, trūkst, izņemts no darbnīcas. Vairs neinstalētu spēļu pārpalikumi pēc jautājuma nonāk atkritnē.
- **Opcijas:** `shots_*` un `workshop_*` failā `config.json`. Līdz šim pārbaudīts tikai ar izdomātām Steam mapēm, ne ar īstu.

### Ekrānuzņēmumi paši tiek kopēti jūsu mapē (3.3.8)

- **Nospiediet F12, spēlējiet tālāk, atrodiet to vēlāk:** Steam ekrānuzņēmumus slēpj mapēs, kurām nosaukumu vietā ir skaitļi. Kad beidzat spēlēt, programma katra jaunā kopiju noliek jūsu mapē ar salasāmu nosaukumu, piemēram, “Half-Life 2 2026-12-28 21-04-10.jpg”, katrai spēlei sava mape.
- **Pa ceļam arī kopija jūsu mākonī:** izvēlieties mapi, ko sinhronizē Proton Drive, OneDrive vai cits pakalpojums, un attēli nonāk arī tur. Pati programma neko neaugšupielādē.
- **Jūsu oriģināli paliek, kādi ir:** Steam mape tiek tikai lasīta, un jūsu mapē nekas nekad netiek dzēsts vai aizstāts. Attēls, kas tur jau ir, netiek kopēts otrreiz, un kopija, ko izmetat, neatgriežas.
- **Jūsu noteikumi:** visas spēles, tikai dažas vai visas, izņemot dažas; sakārtots pēc spēles, gada vai mēneša; arī attēli, kas jums jau ir, vai tikai jaunie. Programma atstāj diskā vietu, 1000 MB, ja neizvēlaties citādi, un ierunājas tikai tad, kad kaut kas nogājis greizi.
- **Arī Android un iPhone:** lapa “Ekrānuzņēmumi” bibliotēkā rāda, cik attēlu ir katrai spēlei un cik no tiem ir kopija. Tālruņi, kas drīkst vadīt datoru, var likt nokopēt jaunos. Mazie priekšskatījumi tālrunī ir izslēgti, līdz tos atļaujat datorā, jo ekrānuzņēmumos var būt redzamas sarakstes vai vārdi.
- Tas darbojas, kamēr programma ir palaista, un ir izslēgts, līdz to ieslēdzat iestatījumos sadaļā “Kopēt ekrānuzņēmumus automātiski” vai logā “Ekrānuzņēmumi un darbnīca”. Paslēpto spēļu attēli ir izlaisti, ja vien tos negribat.

## 🖼️ Visa Steam veikala attēli uz priekšu (1.7.4)
- **Viss veikals jūsu diskā:** opcija iestatījumos ielādē visu Steam veikala lapu attēlus vienā failā. Veikala meklēšana un bezmaksas pakotnes tad attēlus rāda uzreiz, arī bez interneta. Pēc noklusējuma izslēgts.
- **Lielumu zināt pirms sākuma:** programma ielādē dažus īstus attēlus un pasaka, cik vietas un laika vajag pārējiem. Izmērīts 2026. gada decembrī visam veikalam: ap 12 GB parastā lielumā, 3 GB mazā, 25 GB lielā, vairākas stundas fonā.
- **Jūsu izvēle:** viss veikals, tikai jūsu bibliotēka vai tikai vēlmju saraksts; spēles, DLC, demoversijas un citi; attēlu lielums, mape, ierobežojums GB, ātrums un diennakts laiks (`spic_*`). Kamēr spēlējat pats, tas pauzē.
- **Apturēt un turpināt:** pauzējiet jebkurā laikā, pēc restartēšanas tas turpina no vietas, kur apstājās. Abas programmas lieto vienu failu un nekad neielādē to pašu attēlu divreiz. Dzēšana vienmēr vispirms pajautā.
- **Vairāk atmiņas attēliem:** 256 MB, nevis 64, līdz 8 GB (`qt_pic_memory_mb`).

## 🗃️ Gada pārskats (1.9.8)
- **Jūsu datora personāllieta:** poga *Gada pārskats* statistikas lapā atver lietu ar piecām lapām: Laika karte, Maiņas, Pienākumi, Apbalvojumi, Atsauksme. Katru lapu var saglabāt kā attēlu.
- **Tikai pierādītais:** tas skaita pierakstītās izpildes un Steam atbloķēšanas laikus, neko neaplēš un pasaka, no kuras dienas dati ir. Pirmajā startā tas vecākas izpildes nolasa no pašas programmas žurnāla. Ja ir vairāki Steam konti, tas to izlaiž, jo žurnāls nepasaka, kuram izpilde piederēja.
- **Abas programmas to pieraksta:** kura spēle kad darbojās un kad tika aktivizēta bezmaksas pakotne, tagad uz visiem laikiem glabājas vienā mazā failā gadā datu mapē (`play_history_2026.json`). Tas paliek jūsu datorā.
- **Sešas opcijas:** piemēram, spēļu skaits sarakstā, spēļu nosaukumu slēpšana vai lietišķi teikumi bez piemiegtas acs.

**Steam Replay (2.6.8)**

- **Sestā lapa, “Steam Replay”:** gada pārskats tagad rāda arī to, ko saskaitīja pats Steam: stundas, spēles, sasniegumus, dienas pēc kārtas, stundas mēnesī un visvairāk spēlētās spēles, blakus tam, ko pierakstīja programma.
- **Nekas nav aplēsts:** Steam skaita no 1. janvāra līdz 14. decembrim visās jūsu ierīcēs, programma tikai to, ko sāka šajā datorā. Lapa to pasaka. Ja Steam skaitļus nedod, tā pasaka, kāpēc, un poga atver Replay paša Steam lapā.
- **Godīga piezīme:** lasīšana pārbaudīta ar īstiem publiskiem Replay. Privātam Replay vajag jūsu Steam pierakstīšanos vai Web API atslēgu; tas līdz šim pārbaudīts tikai ar simulētu Steam.

## 🏆 Trofeju skapis ar jūsu retākajiem sasniegumiem (3.4.3)

- **Retākie vispirms:** cik rets ir sasniegums, Steam rāda tikai katrai spēlei atsevišķi. “Trofeju skapis” visas jūsu bibliotēkas atbloķētos sasniegumus saliek vienā sarakstā ar to spēlētāju daļu, kam katrs no tiem ir.
- **Punkti:** jo retāks, jo vairāk: 1 punkts par to, kas ir visiem, 100 punktu pie 1 %, 1000 punktu pie 0,1 % un zemāk. Redzat arī, cik jums ir līdz 1 %, 5 %, 10 %, 25 % un 100 %.
- **Trīs saraksti:** sasniegumi, spēles ar saviem punktiem un retāko sasniegumu un nesen klāt nākušais. Tajos var meklēt un tos saglabāt kā CSV tabulu.
- **Bez šīs programmas palīdzības, ja gribat:** slēdzis “Tikai spēles bez šīs programmas palīdzības” izlaiž katru spēli, kurā darbojies sasniegumu režīms. Kas paliek, to tiešām nopelnījāt pats.
- **Ziņojums par retu sasniegumu, ja gribat:** izvēlaties, no cik procentiem un vai visām spēlēm vai tikai tām bez palīdzības. Tas ir izslēgts, līdz to ieslēdzat.
- **Arī Android un iPhone:** lapa “Trofeju skapis” bibliotēkā rāda tos pašus sarakstus un slēdzi. Tālrunis neko no tā nesaglabā.
- To atver ar pogu “Trofeju skapis” lapā “Statistika”. Vajag jūsu Web API atslēgu, un “Game details” platformā Steam jābūt publiskam. Par lielu bibliotēku tiek vaicāts pa daļām ar pauzēm; vēlāk – tikai par spēlēm ar jauniem sasniegumiem. Atsevišķas spēles un tās ar tūkstošiem sasniegumu var izlaist.

## 📚 Nostrādājiet savu kauna kaudzi (3.4.4)

- **Kas vēl gaida:** “Kauna kaudze” sašķiro visu jūsu bibliotēku šādās grupās: Nekad neaiztikta, Spēlēju, Pamesta, Pabeigta, Meistarībā apgūta, Atmesta, Nekad nebeidzas.
- **Skaitās tikai tas, ko tiešām spēlējāt:** idlošana ir atņemta, un šīs programmas atbloķētie sasniegumi neskaitās. Spēle ar 100 %, ko neviens nekad nav spēlējis, paliek kaudzē.
- **Ko pabeigt nākamo:** spēles jūsu izvēlētā secībā, katra ar atlikušo laiku. Redzat arī, cik stundu prasa visa kaudze un kad tā jūsu paša tempā būs prom.
- **Jūsu vārds ir noteicošais:** spēles stāvokli un iziešanas laiku varat iestatīt ar roku, atsevišķas spēles izlaist un sarakstus saglabāt kā CSV tabulu.
- **Ziņojumi tikai, ja gribat:** kad esat pabeidzis spēli un reizi nedēļā vai mēnesī, kā klājas kaudzei. Abi ir izslēgti, līdz tos ieslēdzat.
- **Arī Android un iPhone:** lapa “Kauna kaudze” bibliotēkā rāda tos pašus sarakstus. Tālrunis, kas drīkst vadīt, var iestatīt arī spēles stāvokli. Tālrunis neko no tā nesaglabā.
- To atver ar pogu “Kauna kaudze” lapā “Statistika”. Steam tā dēļ nekas netiek vaicāts. Iziešanas laiki nāk no IGDB ar jūsu paša bezmaksas atslēgu vai no jums; bez tiem tā joprojām rāda, ko nekad neesat aiztikuši.

## 📥 Steam lejupielādes vienā skatienā (3.4.6)

- **Kas ielādējas, kas gaida un kāpēc:** “Steam lejupielādes” rāda katru spēli, kas nav atjaunināta, ar to, cik tālu tā ir, ātrumu un atlikušo laiku, un glabā pabeigtā sarakstu.
- **Idlošana vairs neaptur jūsu atjauninājumus:** ja programmā Steam to neatļaujat, tā neko nelejupielādē, kamēr darbojas spēle, un programmai Steam idlota spēle ir darbojošās spēle. Ar “Idlošana atbrīvo vietu lejupielādēm” spēles laiks, sasniegumi un kolekcijas kārtis ietur pauzi, līdz viss ir ielādēts, un tad turpina paši. Tas ir izslēgts, līdz to ieslēdzat; poga “Atbrīvot vietu tagad” to izdara vienreiz.
- **Dators tā dēļ paliek nomodā:** tas neiemieg, pirms Steam ir pabeidzis. Kas notiek pēc tam, nosakāt jūs sadaļā “Datora miegs”; ja gribat, datoru var izslēgt arī pēc lejupielādēm vien.
- **Ziņojumi tikai, ja gribat:** par katru pabeigtu spēli vai vienreiz, kad viss ir klāt, un kad Steam kādu lejupielādi aiztur.
- **Arī Android un iPhone:** lapa “Steam lejupielādes” bibliotēkā rāda to pašu. Tālrunis, kas drīkst vadīt, var likt idlošanai atbrīvot vietu vai turpināt. Tālrunis neko no tā nesaglabā.
- To atver ar pogu “Steam lejupielādes” lapā “Statistika”. Steam faili tiek tikai lasīti, tā iestatījumi nekad netiek mainīti, un Steam tiešsaistē tā dēļ nekas netiek vaicāts. Cik precīzi lapa seko, ir atkarīgs no tā, cik bieži Steam šos failus raksta.

## 🪦 Redziet, kuras no jūsu spēlēm vairs nevar nopirkt (3.4.7)

- **Kas pazudis no veikala:** “Vairs nav nopērkams” uzskaita jūsu bibliotēkas spēles, ko Steam vairs nepārdod, trīs grupās: Vairs nepārdod, Veikala lapa pazudusi, Nav jūsu valstī. Tās paliek jums, un varat spēlēt tālāk.
- **Kopš kura laika:** Steam nepasaka, kad spēle pazuda. Tāpēc programma reizi dienā paskatās pati un pieraksta dienu. Visam, kas bija prom jau pirms pirmā skatiena, sarakstā pie tās dienas teikts “Pirms tam”.
- **Nekādas maldīgas trauksmes:** spēle skaitās tikai tad, ja tās joprojām nav arī otrajā skatienā 12 stundas vēlāk. Ja veikals apgalvo, ka vairums jūsu spēļu pazudušas reizē, nekas netiek pierakstīts.
- **Ziņojumi tikai, ja gribat:** kad spēle pazūd vai arī kad kāda atgriežas. Var uzraudzīt arī jūsu vēlmju sarakstu, jo to, kas pazūd tur, platformā Steam vairs nevar nopirkt. Abi ir izslēgti, līdz tos ieslēdzat.
- **Arī Android un iPhone:** lapa “Vairs nav nopērkams” bibliotēkā rāda to pašu sarakstu. Tālrunis neko no tā nesaglabā.
- To atver ar pogu “Vairs nav nopērkams” lapā “Statistika”. Uz katrām 200 spēlēm vajag vienu vaicājumu Steam, bez atslēgas un bez pierakstīšanās. Demoversijas, testa versijas un rīki ir izlaisti, ja vien negribat tos redzēt. Sarakstu var saglabāt kā CSV tabulu.

## 🧩 Redziet, kuru DLC jūsu spēlēm trūkst un cik tie maksā (3.4.9)

- **Kā trūkst:** “Jūsu spēļu DLC” uzskaita jūsu spēļu DLC, kuru nav jūsu kontā, ar šodienas cenu, atlaidi un dienu, kad izpārdošana beidzas. Varat pārslēgt: Visi trūkstošie, Ar atlaidi, Bez maksas, Jauns, Spēles.
- **Cik pilna ir katra spēle:** spēles rāda, cik to DLC jums ir un cik trūkstošie maksā kopā, šodien un bez atlaidēm.
- **Tā nemin uz dullo:** kas jums pieder, ir teikts Steam licenču sarakstā šajā datorā. Ja tā trūkst, lapa to pasaka, nevis visu nosauc par trūkstošu.
- **Ziņojumi tikai, ja gribat:** kad kādai no jūsu spēlēm iznāk jauns DLC vai kad kādam ir atlaide – no jūsu izvēlētas atlaides un līdz jūsu izvēlētai cenai. Katrs piedāvājums tiek pateikts vienreiz. Izslēgts, līdz to ieslēdzat.
- **Arī Android un iPhone:** lapa “Jūsu spēļu DLC” bibliotēkā rāda tos pašus sarakstus. Tālrunis neko no tā nesaglabā.
- To atver ar pogu “Jūsu spēļu DLC” lapā “Statistika”. Uz katrām 200 spēlēm un katriem 200 DLC vajag vienu vaicājumu Steam, bez atslēgas un bez pierakstīšanās. Programma nekad neko nepērk: dubultklikšķis tikai atver veikala lapu. Sarakstus var saglabāt kā CSV tabulu.

## 🚀 Skatiet, mainiet un atgūstiet visu savu spēļu palaišanas opcijas (3.5.0)

- **Viss vienā sarakstā:** tādas palaišanas opcijas kā `-novid` Steam slēpj katras atsevišķas spēles rekvizītos. “Palaišanas opcijas” tās rāda visai jūsu bibliotēkai, ar meklēšanu un kā CSV tabulu.
- **Maina tikai tad, kad Steam ir aizvērts:** Steam savu failu izejot raksta pats un atceltu katru izmaiņu. Tāpēc izmaiņa gaida un tiek ierakstīta, tiklīdz Steam ir aizvērts. Programma tā dēļ Steam nekad neaizver un vispirms izveido faila kopiju.
- **Nekas vairs nepazūd:** palaišanas opcijas nav Steam mākonī. Ja tās šajā datorā pazūd, piemēram, pēc jaunas Steam instalēšanas, “Atgūt zaudēto” tās atliek atpakaļ. Programma pieraksta katru izmaiņu ar dienu.
- **Daudzas spēles uzreiz:** izvēlieties vairākas spēles, lai kaut ko pieliktu, izņemtu vai izmantotu savu veidni. Kas izskatās pēc pārrakstīšanās, tiek atzīmēts: atvērta pēdiņa, vārds divreiz, trūkstošs `%command%`.
- **Android un iPhone, tikai lasīšanai:** palaišanas opcija var palaist jebkuru programmu, tāpēc neviens tālrunis to nevar mainīt. Paroles un atslēgas tajās tiek aizkrāsotas, pirms dators tās nosūta.
- To atver ar pogu “Palaišanas opcijas” lapā “Statistika”. Steam nekas netiek vaicāts, viss notiek vienā failā šajā datorā.

## 👥 Cik cilvēku šobrīd spēlē jūsu spēles (3.5.2)

- **Skats katrā vestibilā:** “Spēlētāju skaits” visai jūsu bibliotēkai rāda, cik cilvēkiem katra spēle šobrīd ir atvērta, ar meklēšanu, filtru un kā CSV tabulu.
- **No pārpildīta līdz pamestam:** katra spēle pasaka, cik tā ir dzīva. Spēles bez nevienas dvēseles ir atzīmētas, tāpat tās, kurās jūsu idlojošais dators ir visa kopiena. Ja Steam kādu spēli neskaita, tā arī teikts, nevis rādīta nulle.
- **Kas ir ierasts:** Steam vienmēr pasaka tikai pašreizējo skaitli. Tāpēc programma pieraksta katras dienas labāko skaitli un pēc trim dienām rāda, vai spēlē vairāk vai mazāk cilvēku nekā parasti, un augstāko redzēto skaitli.
- **Kad spēle mostas vai iemieg:** ja gribat, saņemat ziņojumu datorā, tālrunī vai platformā Discord. Skaitās tikai tad, ja otrs skatiens pēc dažām stundām saka to pašu, jo četros no rīta katra spēle ir klusa. Izslēgts, ja to neieslēdzat.
- **Android un iPhone:** tas pats saraksts ar meklēšanu un filtru, arī demo režīmā. Paslēptās spēles paliek ārpusē.
- To atver ar pogu “Spēlētāju skaits” lapā “Statistika”. Nevajag ne atslēgas, ne pierakstīšanās. Steam atbild par vienu spēli katrā vaicājumā, tāpēc lielai bibliotēkai tiek vaicāts mazās porcijās visas dienas garumā; cik bieži un cik ātri, nosakāt jūs.

## ☁️ Skatiet saglabājumus savā Steam mākonī un kopējiet tos uz datoru (3.5.3)

- **Skats mākonī:** “Saglabājumi Steam mākonī” rāda, kurām spēlēm Steam glabā jūsu failus, cik un cik lielus, arī neinstalētām spēlēm. Ar meklēšanu, filtru un kā CSV tabulu, un katrai spēlei – tās failu saraksts.
- **Kopijas mājās:** viena poga saliek kopijas mapē jūsu datorā, katru spēli savā. Pēc tam tiek paņemti tikai jauni un mainīti faili. Ja gribat, programma to dara pati; tas ir izslēgts, ja to neieslēdzat.
- **Vecākas versijas paliek:** kad saglabājums mainās, jūsu iepriekšējās kopijas tiek glabātas, pēc noklusējuma trīs no katra faila. Kas pazūd no mākoņa, paliek jūsu datorā.
- **Tā tikai lasa:** mākonī nekas netiek mainīts, dzēsts vai augšupielādēts. Ja disks kļūst pārāk pilns, kopēšana laikus apstājas un to pasaka.
- **Android un iPhone:** tas pats saraksts ar meklēšanu un filtru, arī demo režīmā, un poga, kas liek datoram nokopēt vienu spēli vai visas. Kopijas vienmēr nonāk datorā, un tālrunis failu nosaukumus neredz.
- To atver ar pogu “Saglabājumi Steam mākonī” lapā “Statistika”. Tiek izmantota tīmekļa pierakstīšanās, ko jau iestatījāt bezmaksas pakotnēm. Apskatīšana maksā vienu vaicājumu Steam; kopēšana – vēl vienu katrai spēlei, kurā ir kas jauns.

## 📌 Savas piezīmes, vērtējumi un stāvokļi katrai spēlei (3.5.5)

- **Kur es paliku?** “Spēļu piezīmes” glabā piezīmi katrai spēlei: kur apstājāties, kas tālāk, kuras durvis vairs nekad nevajadzētu vērt vaļā. Ar meklēšanu nosaukumos un tekstos, filtriem, piespraustām spēlēm augšā un kā CSV tabulu.
- **Jūsu vērtējums, jūsu spriedums:** piecas zvaigznes ar pusītēm, no 1 līdz 10 vai no 1 līdz 100; skalu varat mainīt, kad vien gribat, un nekas nezūd. Turpat pasakāt, vai spēle ir pabeigta, atlikta vai pamesta, un “Kauna kaudze” to zina uzreiz. Saraksts rāda, ko pabeidzāt, bet nekad nenovērtējāt.
- **Atgādinājums īstajā brīdī:** ja gribat, piezīme parādās, kad palaižat spēli, un beigās jums jautā, kur apstājāties. Idlotas spēles neskaitās. Izslēgts, ja to neieslēdzat.
- **Privāti:** piezīmes paliek programmas mapē. Steam tās nekad neredz, žurnālā tās netiek rakstītas, un ziņojumi tālrunī pasaka tikai to, ka piezīme ir, nevis kas tajā rakstīts.
- **Android un iPhone:** lasiet, rakstiet, vērtējiet un piespraudiet no dīvāna, arī demo režīmā. Ja piezīme pa to laiku mainīta datorā, nekas netiek pārrakstīts; par to jums pasaka. Tālrunis kopiju nepatur, un jūs nosakāt, kuri tālruņi piezīmes drīkst redzēt.
- To atver ar pogu “Spēļu piezīmes” lapā “Statistika” vai ar “Piezīme un vērtējums” spēles izvēlnē. Atgādinājumiem jāzina, kura spēle darbojas; kur Steam to nepasaka, piezīmes darbojas tāpat.

## 🛍️ Jūsu spēles no citiem veikaliem, salīdzinātas ar Steam (3.5.6)

- **Kas man kur pieder?** “Spēles no citiem veikaliem” uzskaita, kas jums pieder veikalos Epic, GOG un Amazon, nolasot to no programmām Epic Games Launcher, GOG Galaxy, Heroic un Amazon Games. Ja programmā GOG Galaxy esat piesaistījis Xbox, Ubisoft vai citus kontus, tur ir arī to spēles. Ar meklēšanu, filtriem, jūsu stundām un kā CSV tabulu.
- **Nepērciet divreiz:** saraksts atzīmē, kas jums ir arī platformā Steam un kas ir jūsu Steam vēlmju sarakstā, kaut gan citur jums jau pieder.
- **Godīgi par nosaukumiem:** salīdzina pēc nosaukumiem. Ja atšķiras tikai izdevums, piemēram, “Ultimate Edition”, teikts “droši vien”, un pārstrādātie izdevumi paliek atsevišķas spēles. Ja divām spēlēm ir tikai vienāds nosaukums, labais klikšķis salīdzinājumu izbeidz.
- **Ziņojums, ja gribat:** kad spēle jums pieder divreiz vai kad kāda vēlme jums jau pieder citur. Izslēgts, ja to neieslēdzat.
- **Android un iPhone:** tas pats saraksts ar meklēšanu un filtriem, arī demo režīmā. Mapes nekad netiek sūtītas, paslēptās spēles paliek ārpusē, un jūs nosakāt, kuri tālruņi to drīkst redzēt.
- To atver ar pogu “Spēles no citiem veikaliem” lapā “Statistika”. Tiek lasīti tikai faili, ko palaidēji glabā šajā datorā: bez pierakstīšanās, bez interneta, un nekas tur netiek mainīts. Neinstalēts palaidējs vienkārši tiek izlaists.

## 🤝 Programmas, kas sākas un beidzas kopā ar jūsu spēlēm (3.5.8)

- **Jūsu palīgi nāk līdzi:** OBS, Discord, modifikāciju pārvaldnieks vai jūsu paša skripts palaižas paši, kad sākat spēlēt, un aizveras, kad esat beidzis. Pēc spēles ir īss gaidīšanas brīdis, lai avārija neparautu līdzi visu.
- **Katrai programmai savs plāns:** visām spēlēm, visām, izņemot dažas, vai tikai noteiktām; kopā ar spēli vai pēc tās (noder rezerves kopijai); ar aizkavi, palaišanas opcijām, savu mapi un minimizēta (Windows).
- **Tā aizver pieklājīgi:** atstāt atvērtu, palūgt aizvērties vai, ja vajag, aizvērt ar varu. Programma, kas darbojās jau iepriekš, nekad netiek aizvērta.
- **Skaitās tikai īsta spēlēšana:** spēles, kas tikai idlo, neko nepalaiž.
- **Android un iPhone:** redzat, kuras programmas ir atvērtas un kas notika pēdējo reizi, arī demo režīmā, un katru varat ieslēgt vai izslēgt. Tālrunis nevar ne pievienot, ne palaist programmu, un tas nekad neredz ne failu, ne mapi.
- To atver ar pogu “Programmas jūsu spēlēm” lapā “Statistika”; “Sākt ar šo spēli” spēles izvēlnē ātri piešķir programmu. Programma, kas prasa administratora tiesības, netiek palaista; vēsturē tas ir pateikts.

## 🧩 Uzraugiet un saglabājiet savas darbnīcas modifikācijas (3.5.9)

- **Redziet, ko dara jūsu modifikācijas:** “Darbnīcas modifikācijas” uzskaita katru Steam darbnīcas modifikāciju šajā datorā: kurai ir atjauninājums, kura mainīta kopš pēdējās spēlēšanas un kura no darbnīcas pazudusi. Ar meklēšanu, filtriem, lielumu un kā CSV tabulu.
- **Paturiet to, kas citādi pazustu:** kad autors modifikāciju izdzēš, Steam agrāk vai vēlāk to noņem arī no jūsu datora. Ja vēlaties, programma jūsu modifikācijas vispirms nokopē jūsu izvēlētā mapē: visas, tikai noteiktu spēļu vai tikai tās, kas tikko pazudušas.
- **Ceļš atpakaļ pēc slikta atjauninājuma:** glabājiet līdz 20 vecākas katras modifikācijas versijas dienai, kad atjauninājums salauž jūsu saglabājumu.
- **Nekādas maldīgas trauksmes:** par pazudušu modifikāciju tiek ziņots tikai pēc otra skatiena, un, ja Steam apgalvo, ka vairākas modifikācijas un līdz ar tām visas jūsējās pazudušas reizē, programma tam netic. Ziņojumi par pazudušām modifikācijām vai atjauninājumiem ir izslēgti, ja tos neieslēdzat.
- **Android un iPhone:** tas pats saraksts ar meklēšanu un filtriem, arī demo režīmā. No turienes varat sākt jaunu skatienu vai kopēšanu; faili vienmēr paliek datorā, un mapes nekad netiek sūtītas.
- To atver ar pogu “Darbnīcas modifikācijas” lapā “Statistika”. Nevajag ne atslēgas, ne pierakstīšanās. Programma tikai kopē to, ko Steam jau ir lejupielādējis, un Steam mapēs neko nemaina.

## 📔 Dienasgrāmata par to, ko tiešām spēlējāt (3.4.1)

- **Bez idlošanas:** Steam spēlēšanu un idlošanu skaita kopā, tāpēc tā stundas šeit maz ko pasaka. Dienasgrāmata pieraksta katru spēli, kas darbojas, lai gan šī programma to nav palaidusi, ar tās sākumu un beigām.
- **Jūsu īstās stundas no pirmās dienas:** saraksts “Bibliotēkas īstās stundas” no Steam stundām atņem idlošanu, par ko šī programma zina, katrai spēlei un visai bibliotēkai.
- **Četri saraksti un diagramma:** spēles, dienas, sesijas un īstās stundas, par šodienu, 7 dienām, 30 dienām, gadu vai visu laiku, blakus tikpat ilgam laikam pirms tam. Tajos var meklēt un tos saglabāt kā CSV tabulu.
- **Jūsu noteikumi:** pārāk īsas sesijas vai tik garas, ka aizmirsāt spēli aizvērt, neskaitās; īsi pārtraukumi pieder sesijai; spēlēšanas nakts var piederēt iepriekšējam vakaram; atsevišķas spēles paliek ārpusē. Sesijas varat dzēst vai likt vecās aizmirst.
- **Ziņojumi, ja gribat:** atgādinājums par pauzi, vārds, kad sasniegts jūsu dienas ierobežojums, un kopsavilkums katru nedēļu vai mēnesi. Tie ir izslēgti, līdz tos ieslēdzat.
- **Arī Android un iPhone:** lapa “Spēļu dienasgrāmata” bibliotēkā rāda tos pašus sarakstus. Tālrunis neko no tā nepatur un neko nevar izdzēst.
- To atver ar pogu “Spēļu dienasgrāmata” lapā “Statistika”; opcijas ir iestatījumos sadaļā “Spēļu dienasgrāmata”. Sesijas tiek pierakstītas sistēmās Windows un Linux, kamēr programma darbojas. Mac datorā Steam nepasaka, kura spēle darbojas, tāpēc tur ir tikai īstās stundas. Idlošana no laika, pirms programma veica pierakstus, nav zināma un skaitās kā spēlēta.

## 👥 Salīdzināt ar draugiem (3.1.2)
Jūsu spēles laiks blakus jūsu Steam draugu laikam: visas stundas, pēdējās divas nedēļas un katra spēle, kas jums ir kopīga. Programma redz tikai to, ko Steam rāda ikvienam; slēgti profili sarakstā ir kā privāti. Nolasītais paliek šajā datorā.

- **Trīs skati:** “Draugi” sakārto visus pēc stundām, ar jūsu vietu un to, kas ir tieši jums priekšā un aizmugurē. “Viens draugs” noliek jūs blakus vienam cilvēkam, spēli pēc spēles. “Spēle pēc spēles” rāda jūsu vietu starp visiem draugiem, kam pieder tā pati spēle.
- **Viens noteikums visiem:** par jūsu stundām tiek vaicāts tāpat kā par draugu stundām, tāpēc nevienam nav priekšrocību. Kamēr spēles darbojas, jūsu stundas sarakstā turpina augt.
- **Kur tas ir:** poga “Salīdzināt ar draugiem” lapā *Statistika*. Programma vaicā par vienu draugu pēc otra, ne biežāk kā reizi dienā, ja negribat ātrāk. Atsevišķus cilvēkus var izlaist, atsevišķas spēles arī.

## 🏅 Salīdzināt sasniegumus (3.2.6)
Jūsu sasniegumi blakus jūsu Steam draugu sasniegumiem: visi kopā, draugs pēc drauga un spēle pēc spēles, līdz pat atsevišķam sasniegumam. Programma redz tikai to, ko Steam rāda visiem. Nolasītais paliek šajā datorā; bez tā to var rādīt tikai jūsu savienotie tālruņi.

- **Trīs skati:** “Draugi” sakārto visus pēc atbloķētajiem sasniegumiem, 100 % spēlēm vai vidējā izpildījuma. “Viens draugs” noliek jūs blakus vienam cilvēkam, spēli pēc spēles, un var rādīt tikai spēles, kurās vienam no jums ir vairāk. “Spēle pēc spēles” rāda jūsu vietu katrā spēlē un to, kam ir visvairāk.
- **Līdz pat atsevišķam sasniegumam:** dubultklikšķis uz spēles parāda katru sasniegumu, kas tā dēļ jādara, cik tas ir rets visā pasaulē un kopš kura laika tas katram no jums ir. Vispirms nāk tas, kas ir tikai jūsu draugam. Slēpto sasniegumu teksti paliek paslēpti, ja vien negribat tos redzēt.
- **Saudzīgi pret Steam:** viens vaicājums aptver līdz 100 spēlēm, un vēlāk no jauna tiek vaicāts tikai par spēlēm ar jaunu spēles laiku, ne biežāk kā reizi trīs dienās, ja negribat ātrāk. Pauzi, draugu skaitu un vecumu var iestatīt.
- **Kur tas ir:** poga “Salīdzināt sasniegumus” lapā *Statistika*. Draugi un spēles, ko izlaidāt stundu salīdzinājumā, ir izlaisti arī šeit.
- **Arī Android un iPhone:** “Salīdzināt sasniegumus” lietotnes statistikas lapā un katras spēles lapā: līderu saraksts, viens draugs un katrs spēles sasniegums ar datumu. Datorā nosakāt, kuri tālruņi to drīkst redzēt (`remote_friend_achievements`): tāpat kā stundām – visi, tie ar tiesībām “Vadīt”, tikai administratora tālruņi vai neviens. Ceļā tas ir šifrēts, un tālrunis neko no tā nesaglabā.

## 🎲 Spēļu vakars ar Steam draugiem (3.6.7)

- **Ko mēs visi varam spēlēt šovakar?** Atzīmējiet, kas piedalās, un “Spēļu vakars” parāda visas grupas daudzspēlētāju spēles: kam tās ir, cik stundu jums kopā ir, atsauksmes un cenu. Saglabājiet grupu, un nākamreiz pietiek ar vienu klikšķi.
- **Ne tikai tas, kas ir visiem:** spēlēm ar Remote Play Together vajag vienu eksemplāru jums visiem. Sarakstā ir arī bezmaksas spēles un spēles, kuru trūkst tikai vienam no jums, ar to, kam trūkst un cik tās maksā. Programma nekad neko nepērk.
- **Piegriezts jūsu vakaram:** tiešsaistē, kopā, citam pret citu, uz viena dīvāna vai vietējā tīklā; jaunas visiem vai visiem pazīstamas; pēc stundām, atsauksmēm, nosaukuma vai cenas. Ja joprojām nevarat vienoties, izšķir izloze, un saraksts kā teksts nonāk jūsu sarakstē.
- **Neviens netiek minēts uz dullo:** kas savas spēles platformā Steam slēpj, tiek nosaukts, bet neskaitās. Veikalam tiek jautāts par spēlēm, nekad par cilvēkiem. Steam nepasaka, cik cilvēku spēlē ietilpst, tāpēc, pirms visi to instalējat, ieskatieties veikala lapā.
- **Android un iPhone:** tās pašas grupas, filtri un izloze, arī demo režīmā. Datorā jūs nosakāt, kuri tālruņi to drīkst redzēt (`remote_night`): tāpat kā stundām – visi, tie ar tiesībām “Vadīt”, tikai administratora tālruņi vai neviens. Vārdi ceļo šifrēti, un tālrunis neko no tā nesaglabā.
- To atver ar pogu “Spēļu vakars” lapā “Statistika”. Tiek izmantota jūsu bezmaksas Steam Web API atslēga. Cilvēki un spēles, ko izslēdzāt no salīdzinājuma ar draugiem, arī šeit paliek ārpusē.

## 🔎 Veikala meklēšana (1.4.9)
Sava galvenā cilne aiz **📊 Statistika**: bezsaistē meklē visā kešatmiņā esošajā Steam katalogā (~200 000 programmu). Filtrējiet pēc veida, cenas, atlaides, sasniegumiem, atsauksmju vērtējuma, iznākšanas datuma, platformām, Steam Deck, birkām, kategorijām, izstrādātāja un izdevēja – vai ierakstiet meklēšanas rindu, piemēram, `trophies>=5000 price<=2`. **Man piederošo spēļu slēpšana** pēc noklusējuma ir ieslēgta. Sagataves: *5000+ sasniegumu*, *lētākās spēles spēļu skaitam* (īstas maksas spēles, bez Free-to-play, kārtotas pēc cenas), *labi novērtētas un lētas* un citas; saglabājiet arī savas. Kolonnas, kārtošana un rezultātu robeža ir attēlojuma opcijās; eksportējiet kā CSV. Pirmajā reizē katalogs vienreiz ielādē papildu laukus (fonā ap 25 minūtēm).

**Veikala meklēšanā (1.9.0):** divas jaunas kolonnas, *Iziešanas laiks* un *ProtonDB* (cik labi spēle darbojas Linux un Steam Deck ierīcēs). Abas var kārtot, filtrēt veidlapā un rakstīt meklēšanas rindā, piemēram, `deck:verified beat<=10` vai `proton:gold`. Poga *Ielādēt iziešanas laikus un ProtonDB* jautā par pašreizējās meklēšanas spēlēm.

- **Pakas blakus spēlēm veikala meklēšanā:** visi Steam komplekti un pakotnes (ap 49 500) ar spēļu skaitu, cik no tām jums ir jaunas, un cenu par jaunu spēli. Gatavas meklēšanas kā *Lētākais par spēli* vai *Viss līdz 1 €*, ar filtriem un kārtošanu. Pirmā ielāde ilgst ap desmit minūtēm, pēc tam saraksts ir klāt uzreiz. (2.1.1)
- **Atzīmēt un savākt:** abos sarakstos ieķeksējiet spēles un pakas, piemēram, visas par 49 centiem, un *Ielikt grozā…* tās visas kopā ieliek jūsu Steam grozā. Pirms tam redzat sarakstu ar šodienas cenām. Tas, kas jums jau ir, kas jau ir grozā vai atzīmētā pakā, tiek izlaists.
- **Programma nekad nemaksā:** tā tikai piepilda grozu. Pirkumu pabeidzat pats Steam lapā.
- **Godīga piezīme:** paku un cenu ielāde ir pārbaudīta ar īsto Steam. Pierakstīta konta groza pildīšana līdz šim pārbaudīta tikai ar simulētu Steam.

- **Pakotņu katalogs:** kešatmiņas opcijās zem Steam kataloga ir jauns bloks. *Glabāt kešatmiņā visu pakotņu katalogu* pajautā Steam par katru pakotnes numuru, kāds vien ir, un atbildes glabā failā `steam_cache.db`: nosaukumu, cenu, saturu un atlaidi visam veikalā, kā arī to, ko Steam atklāj par pakotnēm ārpus veikala. Par daudzām no tām Steam pasaka tikai to, ka tās pastāv. (2.1.9)
- **Jūsu tempā:** to sākat, pauzējat un atsvaidzināt atsevišķi no visa pārējā. Pirmā reize ilgst ap piecām sešām stundām; pēc pauzes vai restartēšanas tā turpina tajā pašā vietā. Izslēgts, līdz to ieslēdzat, un jūs izvēlaties, cik daudz ielādēt.
- **Paliek svaigs pats:** pakotnes, kas nosauktas Steam izmaiņu sarakstā, tiek pajautātas vēlreiz dažu minūšu laikā. Papildus ir īsas kārtas pēc kārtulas kešatmiņas tabulā un pilna ik pēc 30 dienām. Atsvaidzināšana nekad neko nedzēš.
- **Arī paku meklēšanai:** kamēr katalogs ir ieslēgts, paku meklēšana izmanto tā sarakstu un savu vairs neielādē.

## 🔎 Meklēšana katrā kolonnā (0.5.9)
Katrai tabulai virs katras kolonnas ir meklēšanas lauks: teksts, `!word` (bez), `>20`, `<5`, `5..10`, `a | b` (vai).

## Jaunumi uz Discord, Telegram un citur (2.6.0)

Viss ir izslēgts, līdz to ieslēdzat, un jūs lietojat savus kontus; pa vidu nav kopīga pakalpojuma. Discord un Telegram var lasīt to, kas tur tiek sūtīts. Adreses un pilnvaras tiek glabātas šifrētas un žurnālā nekad neparādās.

- **Vēl četras vietas ziņojumiem:** Discord, Telegram, Home Assistant un jebkurš jūsu paša webhook (n8n, Node-RED, Slack …). Tur nonāk pabeigtas spēles, apstāšanās, bezmaksas pakotnes, Steam pasākumi, interneta pārtraukumi un rīta ziņojums, arī bez tālruņa.
- **Katrs lieto savu piekļuvi:** pa vidu nav neviena kopīga pakalpojuma, un viss ir izslēgts, līdz to ieslēdzat. Adreses un pilnvaras tiek glabātas šifrētas un žurnālā aizkrāsotas.
- **Katrai vietai savi noteikumi:** kuri ziņojumi, ar spēļu nosaukumiem vai bez, klusi vai ne. Klusās stundas, savākšana un dienas ierobežojums attiecas uz visām. Home Assistant un jūsu adrese var saņemt arī regulāru dzīvības zīmi.
- **Pārbaudi, pirms uzticies:** katrai vietai ir testa poga, kas vienkāršiem vārdiem pasaka, kas nav kārtībā. Telegram saraksti atrod ar vienu pogas spiedienu. Ja viens pakalpojums uzkaras, pārējie un spēles turpina.

### Discord

1. Lietotnē Discord: labais klikšķis uz sava kanāla → Edit Channel → Integrations → Webhooks → New Webhook.
2. Nokopējiet webhook URL un ielīmējiet to augstāk.
3. Nosūtiet pārbaudi, tad ieslēdziet.

### Telegram

1. Lietotnē Telegram uzrakstiet /newbot lietotājam @BotFather, izvēlieties vārdu un ielīmējiet pilnvaru augstāk.
2. Atveriet savu jauno botu, pieskarieties “Start” un uzrakstiet tam jebko.
3. Nospiediet “Atrast manu saraksti”, nosūtiet pārbaudi, tad ieslēdziet.

### Home Assistant

1. Lietotnē Home Assistant atveriet savu profilu → Security → izveidojiet ilgtermiņa piekļuves pilnvaru un ielīmējiet to augstāk. Ceļam “webhook” pilnvara nav vajadzīga, tikai webhook palaidēja ID.
2. Nosūtiet pārbaudi, tad ieslēdziet.
Kā notikums (steam_idle_message) vai webhook: jūsu automatizācijas var reaģēt uz veidu, virsrakstu un tekstu.

### Sava adrese (webhook)

Visam pārējam, kas pieņem webhook, piemēram, n8n, Node-RED, Slack, Mattermost vai jūsu skriptam. Ārpus mājas tīkla adresei jāsākas ar https.

## 🌐 Pārlūka paplašinājums, kas Steam lapās rāda, cik tālu spēle šeit ir (2.7.8)

- **Lodziņš spēles lapā:** veikalā, kopienā un pie kolekcijas kārtīm redzat stundas, mērķi, sasniegumus un to, vai spēle darbojas. Viens klikšķis to sāk vai aptur. Ja tā ir jūsu bezmaksas sarakstā, lodziņš to pasaka.
- **Mazas zīmītes uz attēliem:** meklēšanā, sarakstos un sākumlapā katra jūsu bibliotēkas spēle nes savas stundas. ▶ = darbojas, ✓ = mērķis sasniegts.
- **Cena un zemākā cena (3.2.3):** veikala lapā spēlei, kas jums vēl nepieder, lodziņš rāda šodienas cenu, visu laiku zemāko cenu ar dienu un to, cik tālu tās ir viena no otras. Pie zemākās cenas tas kļūst zaļš. Vajag jūsu pašu bezmaksas IsThereAnyDeal atslēgu programmas cenu iestatījumos.
- **Bez atslēgas:** lodziņš rāda zemāko cenu, ko redzējusi pati programma, un kopš kura laika tā vēro. Tas neapgalvo, ka tā būtu visu laiku zemākā.
- **Pielāgojams:** izslēdziet to programmā vai paplašinājumā, rādiet arī spēlēm, kas jums ir, un izvēlieties, cik tuvu zemākajai cenai lodziņš kļūst zaļš.
- **Cik lietas ir vērtas (3.6.4):** tirgus meklēšanā un jūsu inventārā maza zīmīte pie katra priekšmeta rāda, cik par to saņemtu pēc maksas atskaitīšanas un cik jums tādu ir. Vērtības nāk no tā, ko programma jau zina, tāpēc pilna lapa Steam nemaksā nevienu jautājumu. “≈” apzīmē aptuvenu vērtību no visa tirgus saraksta.
- **Priekšmets, kura lapa ir atvērta:** cena, ko saņemat pēc maksas atskaitīšanas, cik jums to ir, izmaiņas 30 dienās un gadā, pēdējā gada amplitūda un pēdējo 24 stundu pārdevumi.
- **Jūsu inventārs:** inventāra lapa rāda, cik priekšmetu jums ir un ko tie dod pēc maksas atskaitīšanas.
- **Nozīmītes:** nozīmītes lapā viens klikšķis uzzina, cik maksā kārtis, kas trūkst nākamajam un augstākajam līmenim. Nākamā poga atver paša Steam pirkuma lapu ar šīm kārtīm.
- **Tikai skatās:** paplašinājums nekad neko nepērk, nepārdod un neapstiprina, to darāt pats platformā Steam. Katru daļu var izslēgt, un jūs izvēlaties, kādu summu zīmītes rāda un no kādas summas tās parādās.
- **Ikona pārlūkā:** tā rāda, cik spēļu darbojas. Noklikšķiniet, lai tās redzētu, apturētu pa vienai un sāktu vai apturētu spēles laiku.
- **Kā to dabūt:** Iestatījumi → Pārlūka paplašinājums → “Iestatīt paplašinājumu” rāda trīs soļus. Tas darbojas pārlūkos Chrome, Edge, Brave, Opera, Vivaldi un Firefox. Pārlūku veikalos paplašinājuma vēl nav, tāpēc to ielādējat no mapes; pēc programmas atjaunināšanas tas atjaunojas pats. Firefox to aizmirst, kad aizveras.
- **Privāts:** tas runā tikai ar programmu tajā pašā datorā, ar savu atslēgu. Tas neredz ne paroles, ne jūsu Steam pierakstīšanos un nevar atbloķēt sasniegumus. Ja gribat, tas drīkst tikai skatīties.

## 🔤 Izvēlieties fontu: 60 komplektā, vēl vairāk nekā 1800 pēc pieprasījuma (3.6.1)

- **Katrai daļai savs fonts:** sadaļā “Izskats” → “Fonti” izvēlaties, kādā fontā rakstīts teksts, virsraksti, saraksti un kods. Logs mainās uzreiz, un viens klikšķis atdod parasto fontu.
- **Saraksts, kas tiek galā ar tūkstošiem:** katrs nosaukums ir rakstīts savā fontā, pat pirms to ielādējat. Meklējiet un filtrējiet pēc veida, izcelsmes un rakstības un izmēģiniet savu teikumu jebkurā lielumā.
- **Ielādējiet tikai to, kas patīk:** kopā ar programmu nāk 60 saimes. Vairāk nekā 1800 bezmaksas fontu no Google Fonts var ielādēt pa vienam ar “Ielādēt”, vienmēr pārbaudītus un ar to licenci.
- **Jūsu pašu kolekcija:** ar “Savas mapes” parādāt programmai savas fontu mapes. Tās tiek tikai lasītas, nekas tajās netiek mainīts vai kopēts.
- **Nekādu tukšu lodziņu:** ko fonts neprot rakstīt, piemēram, arābu, hindi vai japāņu, raksta cits derīgs fonts. 19 rakstībām līdzi nāk mazi Noto fonti, ja jūsu sistēmā to nav.

## 🎲 Fontu kauliņš: cits fonts ik pēc dažām minūtēm, stundām, dienām, nedēļām vai mēnešiem (3.6.6)

- **Pārsteigums pēc grafika:** ar “Fontu mainīt nejauši” sadaļā “Fonti” logs izlozē jaunu fontu ik pēc 20 minūtēm, ik pēc 3 dienām vai reizi mēnesī, kā gribat. Izslēgts, līdz to ieslēdzat.
- **Jūsu noteikumi:** izvēlieties, kuri fonti piedalās (līdzi nākušie, izlase, tie, kas ir šajā datorā, vai visi), kādi veidi un vai mainās viss, tikai virsraksti vai katra daļa atsevišķi. Neviens fonts neatkārtojas, pirms visi nav bijuši kārtā.
- **Ceļš atpakaļ ir vienmēr:** “Atgriezt manu fontu” piezīmē, ikonas izvēlnē vai Ctrl+Shift+F jūsu fontu atdod uzreiz. Šīs pogas vienmēr ir rakstītas parastajā fontā, pat ja kauliņš uzmeta hieroglifus.
- **Tas netraucē:** piedalās tikai fonti, kas prot rakstīt jūsu valodu, no interneta nekas netiek ielādēts, un maiņa pagaida, kamēr rakstāt, ritināt vai atbildat uz jautājumu. Idlošana no tā neko nemana.
- **Izmēģiniet fontus ar savu tekstu:** sadaļā “Fonti” jūsu testa tekstu var rādīt katrā saraksta rindā (“Arī sarakstā”), ar gataviem paraugiem burtiem un līdziniekiem, piemēram, 0 un O. Labākos atzīmējiet ar zvaigzni.
- **Savas lapas:** iestatījumi tagad beidzas ar “Fonti” un zem tā “Valodas”. Valodas paņem un noņem turpat, bez cita loga, un dialektiem būs savs saraksts.
