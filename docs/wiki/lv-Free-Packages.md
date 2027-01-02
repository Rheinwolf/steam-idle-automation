# Bezmaksas pakotnes 🎁

Steam regulāri par velti dāvina spēles, DLC un rīkus (“bezmaksas licences”). Programma tos atrod un pievieno jūsu kontam – kā kolekcionārs, kas iet cauri veikalam un paņem katru bezmaksas paraugu.

## Pierakstīšanās

Aktivizēšanai vajag pierakstīšanos Steam veikalā (sīkfaili `sessionid` + `steamLoginSecure`).

1. Cilne 🎁 → **🌐 Steam pierakstīšanās**. Atveras mazs pārlūka logs (Edge/Chrome/Brave).
2. Pierakstieties kā parasti (arī ar Steam Guard). Logs aizveras pats.
3. Sīkfaili tiek glabāti failā `config.json`, katrā sistēmā šifrēti ar AES-256-GCM (kopš 1.3.6; agrāk Windows tos glabāja akreditācijas datu pārvaldniekā), nekad atklātā tekstā. *Remember me* tos fonā atjauno ik pēc 24 stundām.
4. **Kopš 1.2.7** pierakstīšanās pārdzīvo arī atjauninājumus un restartus: ja programma sākas bez sīkfailiem, tā tos fonā nolasa no mini pārlūka (tas glabā savu Steam pierakstīšanos). Pierakstīšanās loga aizvēršana skaitās kā *atcelts*.
5. **Atjaunota laikus:** līdz trim stundām pirms Steam pierakstīšanās beigām programma fonā paņem svaigu, nepārtraucot bezmaksas pakotnes. Tam, pierakstoties, vienreiz atzīmējiet *Remember me*. Mazais pārlūka logs tagad tiek aizvērts pareizi, tāpēc pierakstīšanās tiešām tiek saglabāta. **Gaida tikai bezmaksas pakotnes:** ja tomēr jāpierakstās vēlreiz, spēles laiks un sasniegumi darbojas tālāk. Pēc pierakstīšanās bezmaksas pakotnes turpina ar to pašu pakotni. Neviens ziņojums vairs neaptur visu programmu. (2.0.0)

## Meklēšana un filtri

- Veidi: spēles, demoversijas (pēc noklusējuma izslēgtas), DLC, programmatūra, skaņu celiņi, modifikācijas.
- Tikai ar sasniegumiem (ieslēgts), tikai ar kolekcijas kārtīm, meklēšanas vārds.
- **Tikai akcijas** (`free_only_promos`): tikai laikā ierobežoti -100 % piedāvājumi, bez Free-to-play.
- **Tikai vēlmju saraksts**, izlaist ignorētās programmas, izlaist to, kas jums jau pieder.
- Ielīmējiet SubID sarakstu no **SteamDB**.

### Smalkais filtrs bezmaksas pakotnēm (1.5.1)

- **Filtrējiet pēc vērtējuma, birkām un valodas:** bezmaksas pakotnes var sašaurināt pēc mazākā vērtējuma (pozitīvo atsauksmju daļa, mazākais atsauksmju skaits), gribētām un negribētām birkām un valodām, ja gribat, tikai ar pilnu ieskaņojumu. DLC un demoversijām bez savām atsauksmēm skaitās pamatspēles vērtējums. Nekas netiek izmests: atslābiniet filtru, un nosaukumi uzreiz ir atpakaļ.
- **Spēļu testi ir atsevišķs veids:** pēc noklusējuma izslēgts. Atvērtiem testiem pievienojas uzreiz, slēgtiem tikai piesakās, ja to atļaujat. Steam aktivizēšanas ierobežojumā tie neskaitās.
- **Aktivizēšana pauzē, kamēr spēlējat:** kad darbojas spēle, ko nesāka programma, aktivizēšana gaida un turpina pēc tās aizvēršanas, ja gribat, tikai pēc dažām papildu minūtēm. Pēc noklusējuma ieslēgts.
- **Pēc atjaunināšanas:** katalogs vienreiz pajautā Steam visu nosaukumu valodas (ap 25 minūtes fonā). Visas opcijas ir failā `config.json` (`free_*`).

### Jaunas bezmaksas pakotnes tiešraidē no Steam (1.8.4)

- **Minūtes, nevis nākamā meklēšana:** Steam uztur publisku sarakstu ar visu, kas tā veikalā mainās. Programma to tagad lasa ik pēc piecām minūtēm, un jauna bezmaksas pakotne nonāk bezmaksas pakotņu rindas priekšā, pirms tūkstošiem, kas jau gaida. Līdz šim tā parādījās tikai tad, kad vēlreiz tika pārmeklēts viss saraksts.
- **Bez pierakstīšanās:** saraksts tiek lasīts anonīmi, bez jūsu konta, vārda vai paroles. Steam pierakstīšanās kā līdz šim vajadzīga tikai aktivizēšanai.
- **Bez maksas, bet vēl nav iznākusi:** tādas pakotnes tiek iegaumētas un pievienotas, kad tās iznāk. Kas palaists garām, kamēr programma bija aizvērta, tiek atgūts nākamajā startā.
- **Svaigs paliek arī Steam katalogs:** tas pats saraksts nosauc katru tikko mainīto spēli, DLC un demoversiju. Ja Steam katalogs ir ieslēgts, programma tās uzmeklē veikalā un atbildes raksta tieši kešatmiņā: cenu, atlaidi, iznākšanas datumu, atsauksmes, jaunus nosaukumus. Regulārā kataloga atjaunināšana paliek ieslēgta tam, ko Steam saraksts vairs neaptver.
- **Izlemjat jūs:** deviņas opcijas jaunajā lodziņā *Tiešraidē no Steam* pie bezmaksas pakotnēm: cik bieži, kas nonāk priekšā, par ko ziņot, vai atrasto aktivizēt uzreiz arī tad, kad bezmaksas pakotnes nedarbojas (pēc noklusējuma izslēgts), un cik ilgi visu atcerēties.

### Katra spēle atved līdzi savus bezmaksas DLC (2.4.6)

- **Vispirms spēle, DLC tūlīt aiz tās:** katru reizi, kad spēle tiek pievienota, programma pajautā Steam, kuri tās DLC ir bez maksas, un ieliek tos rindā nākamos. Tā pamatspēle jau ir klāt, un “vajag pamatspēli” ar tiem vairs nenotiek.
- **Spēles, kas jums jau ir:** tās tiek izietas fonā un pēc 14 dienām vēlreiz. Atrastais ir sarakstā ar savu sasniegumu skaitu. Kas maksā naudu, tiek atmests.
- **Bez maksas, bet tikai caur Steam:** dažiem bezmaksas DLC tīmeklī pakotnes nav, tāpēc tos var pievienot tikai pats Steam. Saraksts tos tur sadaļā *Izlaistās*, labais klikšķis tos atver programmā Steam, un pēc pieprasījuma programma to dara pati.
- **Jūsu izvēle:** deviņas opcijas jaunajā lodziņā *Jūsu spēļu bezmaksas DLC*: kuras spēles, kas nonāk priekšā, ko pievienot bez *Sākt*, ziņojumi un cik bieži paskatīties vēlreiz.

### “vēl nav ielādēti 19”, kaut gan viss bija klāt (2.4.7)

- **Saskaitīts pareizi:** pakotnes no tiešraides un bezmaksas DLC bija sarakstā, bet ne skaitlī *Ielādēti*. Tāpēc lapa prasīja pakotnes, ko nevarēja ielādēt neviens klikšķis. Tagad skaitās viss, kas ir sarakstā, un kaut kā trūkst tikai tad, kad meklēšana tiešām nav pabeigta.
- **Poga, kas ielādē visu, atbild:** kamēr pakotnes tika pievienotas vai programma gaidīja Steam, klikšķis uz tās nerādīja pilnīgi neko. Tagad rezultātu pasaka īss ziņojums.

### Logs stāvēja, kaut gan aizņemts bija tikai fons (2.5.3)

- **Bezmaksas pakotnes:** lapa garo Steam pakotņu sarakstu atkal un atkal lasīja pašā logā. Tagad tas notiek fonā un tikai tad, kad Steam sarakstu ir mainījis.
- **Inventārs un statistika:** cenas pēc maksas atskaitīšanas tiek rēķinātas reizi katrai cenai, nevis katrai rindai. Statistika tiek skaitīta blakus logam.
- **Atjauninājuma laikā nepazūd neviena spēle:** ja Windows vai tīrīšanas rīks bija iztukšojis pagaidu mapi, atsevišķas spēles jaunajai versijai nodot nevarēja. Tagad mape vienkārši tiek izveidota vēlreiz.
- **Žurnāls nosauc vainīgo:** ja logs neatbild ilgāk par 1,5 sekundēm, žurnāls pieraksta arī to, kura cita programmas daļa bija aizņemta.

## Pārbaudes pirms aktivizēšanas (0.6.2)

Programma pajautā Steam, kas jums jau pieder, kas ir jūsu vēlmju un ignorēšanas sarakstā, un izlaiž pakotnes, ko Steam tik un tā noraidītu (DLC bez pamatspēles, nav veikala lapas). Tas ietaupa laiku un aktivizēšanas.

**DLC, skaņu celiņi un modifikācijas (0.9.2):** pamatspēle nāk no Steam veikala datiem vai, kopienas modifikācijām, no veikala lapas. Bez pamatspēles Steam šādu pakotni noraida ar tukšu HTTP 500; programma tad pārbauda veikalu, izlaiž pakotni pavisam (*vajag pamatspēli …*) un neskaita to par atpūtas pazīmi.

**No kataloga** (1.2.0): ja ieslēgts *Kešatmiņā glabāt visu Steam katalogu*, pamatspēle un pārbaude “maksas/bezmaksas” vispirms nāk no kataloga, un sarakstam tiek pievienotas kataloga bezmaksas programmas, kas jums vēl nepieder (0 € ar pakotni, Free-to-play).

**Bezmaksas pakotnes: bezmaksas pamatspēles, maksas spēles, poga mēģināšanai vēlreiz (0.9.3):**

- **Vispirms bezmaksas pamatspēle:** ja DLC vajag pamatspēli, kas pati ir bez maksas (free-to-play vai -100 % akcija), programma vispirms pievieno pamatspēli un tad DLC, nevis izlaiž DLC uz visiem laikiem. Dažas free-to-play spēles (piem., *Simutrans*) var pievienot tikai Steam klientā – tad DLC to pasaka, un labais klikšķis › *Pievienot pamatspēli programmā Steam (klientā)* atver Steam instalēšanas logu (vienkārši aizveriet to, spēle paliek jūsu bibliotēkā).
- **Izlaistās atgriežas pašas:** DLC, kas gaida pamatspēli, atgriežas sarakstā *Atvērtās*, tiklīdz pamatspēle jums pieder.
- **Maksas spēles vairs netiek mēģinātas:** Steam “bezmaksas” meklēšana uzskaita arī spēles ar bezmaksas nedēļas nogali vai izmēģinājumu (piem., *Battlefield 6* par 17,49 €). Tagad tās tiek izlaistas kā *Maksā naudu*, pirms programma vispār meklē licenci.
- **Atkārtošanas poga salabota:** *Mēģināt izlaistās vēlreiz ▾* atver izvēlni: visas izlaistās pakotnes (izņemot jau piederošās un ar roku izlaistās) vai vienu izlaišanas veidu, katru ar savu skaitu. Agrāk tā atgrieza tikai “noraidītās” pakotnes, tāpēc šķita, ka tā neko nedara. “Maksā naudu” izlaistās tiek pārbaudītas vēlreiz pēc nedēļas.

**Mēģināt aizsargātos sasniegumus vēlreiz, īsta bezmaksas pakotņu pārlāde, rindas izcēlums (0.9.4):**

- **🔄 Pārlādēt tiešām sāk no nulles:** īss dialogs pajautā, ko izdzēst: meklēšanas kešatmiņu (saraksts, kopskaits, sasniegumu skaiti), programmu datu kešatmiņu (cenas, pamatspēles), automātiski izlaistās (maksā naudu, trūkst pamatspēles, nav bezmaksas pakotnes …) un, ja vēlaties, arī ar roku izlaistās. Izvēle tiek iegaumēta. Jau pievienotie nosaukumi vienmēr paliek. Skaitītāji sāk ar 0 un atkal aug, kamēr tiek pārmeklēts viss veikals. *⚡ Ielādēt VISAS* turpretī visu patur un tikai turpina tur, kur pēdējā meklēšana apstājās.
- **Rindas izcēlums pazūd:** klikšķis jebkur ārpus saraksta (virs tā, uz pogas, citā sarakstā) vai saraksta tukšā vietā tagad noņem izcelto rindu. Izvēloties ierakstu no labā klikšķa izvēlnes, tas paliek.

**Skaitītāji meklēšanas laikā, logi pareizajā monitorā (0.9.7):**

- **Skaitītāji, kamēr meklēšana darbojas:** *Ielādētas / kopā* rāda Steam kopskaitu ar *~*, līdz ielādētas visas lapas (Steam to tikai aplēš), un *atvērtās* skaita tikai jau ielādētos nosaukumus – to pašu skaitli, ko cilne *Atvērtās*, piem., *10 530 atvērtās · ~13 104 vēl nav ielādētas*. Agrāk vēl neielādētie nosaukumi skaitījās kā atvērtie (23 634, nevis 10 530). Progresa rinda skan *Ielādētas: 11 600 / ~24 704*.
- **Logi atveras pareizajā monitorā:** papildu logi (pārlādes dialogs, vēsture, licenču tīrīšana …) un ziņojumi atveras vidū virs programmas loga, tajā pašā monitorā. Agrāk Windows tos lika galvenā monitora augšējā kreisajā stūrī – ja programma bija pilnekrānā otrā monitorā, tas izskatījās pēc avārijas.

**Skaidrs iemesls, nevis “nav bezmaksas SubID” (0.9.8):**

- **Skaidri iemesli, nevis “nav bezmaksas SubID”:** ja veikala lapa nepiedāvā neko, ko pievienot, saraksts tagad pasaka, kāpēc: *maksā naudu (17,49€, -75%)* spēlēm, kas ir tikai ar atlaidi vai bezmaksas nedēļas nogalē, *agrīnā piekļuve bez pirkšanas iespējas – jauniem spēlētājiem vairs netiek pārdota*, *izņemta no pārdošanas*, *vēl nav iznākusi (drīzumā)*, *bez maksas spēlējama tikai caur Steam klientu* vai *veikala lapā nav pirkšanas iespējas – izņemta vai jūsu reģionā netiek pārdota*. Maksas nosaukumi nonāk grupā *maksā naudu* un pēc nedēļas tiek pārbaudīti vēlreiz.
- Agrāk izlaistie ieraksti patur veco tekstu, līdz lietojat *Mēģināt izlaistās vēlreiz*.

**Agrīnā piekļuve, slēgti spēles testi, par ierobežojumu lemj Steam (1.0.0):**

- **Agrīnā piekļuve tagad tiek atpazīta:** 0.9.8 pie Idle Medieval Tavern vēl rakstīja “nav bezmaksas SubID”. Iemesls: katra Steam veikala lapa satur stila kārtulu, kas piemin pirkšanas lodziņu, pat ja lapā tāda nav, un pārbaude to noturēja par īstu. Tagad skaitās tikai īsts pirkšanas lodziņš, tāpēc saraksts saka *agrīnā piekļuve bez pirkšanas iespējas – jauniem spēlētājiem vairs netiek pārdota*. Ja `/api/appdetails` par programmu neko nezina (izņemtas spēles), tiek lasīta arī pati veikala lapa, nevis rakstīts “jūsu kontam nav veikala lapas”.
- **Slēgtie izmēģinājumi:** Gridiron, NightSpawn un līdzīgas lapas piedāvā tikai *Request access* – saraksts tagad saka *slēgts izmēģinājums – tikai ar “Request access” veikala lapā*.
- **Par ierobežojumu lemj Steam, nevis mūsu skaitītājs:** mūsu skaitītājs (ap 30 uz 90 minūtēm) Steam ierobežojumu tikai min; ar roku pievienotais un otra programma var to aizsteigt priekšā (tas rādīja 32/30, kaut gan pievienot ar roku vēl varēja). Kad tas saka “pilns”, nākamā pakotne tomēr tiek mēģināta: ja Steam to pieņem, no tā brīža lemj Steam, līdz tas pats ziņo par ierobežojumu; tikai tad sākas atpūta.

**Aktivizēšanas secība = saraksta secība (1.0.3):**

- **Redzamā augša tiek ņemta pirmā:** ar *Veikala skenēšana: jaunākie* un sarakstu, kas sakārtots pēc sasniegumiem, tika ņemti jaunākie nosaukumi (bieži bez zināma sasniegumu skaita, tātad tālu lejā sarakstā), bet saraksta augša nekustējās. Tagad pakotnes tiek ņemtas tieši tādā secībā, kādā tās rāda saraksts: nosaukums augšā tiek pārbaudīts, pievienots un pazūd no saraksta *Atvērtās*, tad uz augšu pavirzās nākamais.

**Pierakstīšanās lapa, kaut esat pierakstījies = aktivizēšanas ierobežojums (1.0.5):**

- **Vairs nav nepatiesa “sesija beigusies”:** pēc apmēram 30 aktivizēšanām dažās minūtēs Steam nākamās atbildēja, sūtot uz savu pierakstīšanās lapu – kaut gan pati pierakstīšanās bija kārtībā (pārbaude katru reizi teica *pierakstījies*). Programma to noturēja par beigušos sesiju, atjaunoja to atkal un atkal un beigās prasīja jaunus sīkfailus. Tagad tā pārbauda pierakstīšanos: pierakstījies, bet nosūtīts uz pierakstīšanās lapu = Steam aktivizēšanas ierobežojums, tāpēc sākas parastā atpūta un sesija tiek likta mierā.

## Steam ierobežojums

Steam atļauj ap **30 aktivizēšanām 90 minūtēs** (slīdošs logs). Programma tās skaita pati (`free_window_limit` / `free_window_minutes`, pielāgojams) un atpūtas laikā gaida (noklusējums 91 minūte), nevis dauza Steam.

## Kļūdu skaidrojums

Katra Steam atbilde (visi 84 pirkuma rezultātu kodi) tiek parādīta vienkāršiem vārdiem un sagrupēta (ierobežojums, jau pieder, bloķēta reģionā, …). **HTTP 403 ar derīgu pierakstīšanos** = šī pakotne ir bloķēta, tā tiek izlaista. Ja pakotne tiek noraidīta, izšķir citas nejaušas pakotnes (`free_random_checks`, pēc noklusējuma 2): ja viena izdodas, noraidītā pakotne tiek izlaista, citādi programma ietur pauzi. Ar roku: labais klikšķis › *Izlaist* / *Mēģināt vēlreiz*.

**Nav interneta (0.8.9):** ja Steam nav sasniedzams nemaz, tas neskaitās atteikums. Programma rāda *Nav interneta*, gaida, līdz savienojums ir atpakaļ, un tad mēģina to pašu pakotni vēlreiz. Tāpēc pārtraukumi nekad neizraisa atpūtu vai automātisku izlaišanu.

## Tikai aktivizēšana (kopš 1.0.5)

*Sākt* tikai aktivizē pakotnes. Ja ieslēgts bezgalīgais cikls (`pipeline_loop`), nākamās pakotnes pēc atpūtas tiek paņemtas automātiski. Sasniegumus un spēles laiku sāk atsevišķi to cilnēs; agrākā automātiskā ķēde (pārlādēt bibliotēku → sasniegumi → spēles laiks) tika noņemta versijā 1.0.5.

## Sargs (0.6.9)

Ik pēc N stundām pārbauda, vai ir jaunas akcijas (`free_watch_hours`, 0 = izslēgts), un tās aktivizē (vai tikai ziņo).

## Tīrīt bezmaksas licences (0.7.0)

Uzskaita jūsu konta bezmaksas licences ar veidu (spēle, demoversija, DLC, programmatūra) un sasniegumiem. Noņemiet tās, ko negribat (piem., visas demoversijas). **Spēles ar sasniegumiem pēc noklusējuma ir aizsargātas.**

**Kāpēc bezmaksas pakotnes pēkšņi rādīja ~29 000 ierakstu, nevis ~24 700?** Līdz 1.4.4 visa Steam katalogs pievienoja ap 4600 pieteiktu, bet vēl neiznākušu (*Drīzumā*) spēļu, ko Steam sauc par bezmaksas. Demoversijas netika pievienotas. Kopš 1.4.5 tās paliek kešatmiņā un parādās tikai tad, kad iznākušas.

## Bezmaksas spēles citos veikalos (2.6.4)

Skatās, ko pašlaik dāvina Epic, GOG un Prime Gaming, un jums to pasaka. Šajos veikalos nav jāpierakstās, un jūsu vietā nekas netiek paņemts: poga atver veikala lapu, pārējais ir jūsu ziņā. Prime vajag maksas Amazon Prime dalību, un beigu datumu Amazon nenosauc.

- **Viens saraksts trim veikaliem:** *Bezmaksas pakotnes → Epic, GOG, Prime* rāda, ko Epic, GOG un Prime Gaming šobrīd dāvina, līdz kuram laikam un kas ir izziņots. Viens klikšķis atver veikala lapu.
- **Pabrīdina laikus:** par jaunām bezmaksas spēlēm ziņo datorā, tālrunī un, ja gribat, platformā Discord un tamlīdzīgi. Sadaļā “Papildu” var pievienot atgādinājumu pirms beigām un izziņotās spēles. Ko atzīmējat kā izdarītu, tas vairs nekad netiek pieminēts.
- **Bez pierakstīšanās, bez aktivizēšanas:** programma tikai lasa veikalu publiskās lapas. Paņemt spēli paliek jūsu darbs; domājiet par to kā par draugu, kurš sauc “bezmaksas pica”, bet mājās to jums nenes.
- **Godīgi par Prime:** Amazon nosauc tikai dienu, kad spēle sākas, nekad beigas, tāpēc sarakstā teikts “beigas nav nosauktas”. Prime spēlēm vajag maksas Amazon Prime abonementu.
