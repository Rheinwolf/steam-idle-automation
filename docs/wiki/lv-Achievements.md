# Sasniegumi 🏆

> Sasniegumi **pēc noklusējuma ir izslēgti**. Tos atbloķēt ir jūsu lēmums – daudzi spēlētāji to uzskata par krāpšanos pašam savā profilā, un dažas spēles uz to reaģē.

## Režīmi

- **Tikai sasniegumi:** programma iet cauri spēlēm ar sasniegumiem un tos atbloķē, neidlojot spēles laiku (5 sekunžu sesija katrai spēlei).
- **Sasniegumu skats katrai spēlei** (0.6.7): labais klikšķis uz spēles › *Sasniegumi …* rāda katru sasniegumu ar tā atbloķēšanas rādītāju. Atsevišķus sasniegumus var atbloķēt vai **atkal aizslēgt**.
- **Dabiska atbloķēšana** (0.6.8): vispirms biežākie sasniegumi (pēc pasaules atbloķēšanas rādītāja) ar nejaušu pauzi starp tiem – izskatās pēc īstas spēlēšanas, nevis 50 trofejām vienā sekundē.

## Iestatījumi

| Iestatījums | Nozīme |
|---|---|
| Spēles reizē (`achievements_max_parallel`) | atsevišķi no spēles laika, noklusējums 1 |
| Ne vairāk kā spēlei (`achievements_max`) | `0` = visi |
| Pauze starp tiem (`achievements_delay_seconds`) | sekundes starp diviem sasniegumiem |
| Nejauši līdz (`achievements_delay_max_seconds`) | ar dabisko atbloķēšanu: nejauša pauze starp abām vērtībām |
| Dabiskā secība (`achievements_natural`) | vispirms biežākie |
| Secība (`achievements_order`) | progress, visvairāk/vismazāk sasniegumu, visvairāk atlikušo, nosaukums, nejauši |

## Atbloķēšanas temps kā izejot spēli (1.5.4)

Sasniegumu režīmam: secība un pauzes atbilst īstai iziešanai, nevis noteiktam sekunžu skaitam. Katra spēle paliek atvērta visu savu laiku un patur savu vietu. Domāts viena spēlētāja sasniegumiem jūsu paša kontā; izņēmumu saraksts (daudzspēlētāju un anti-cheat spēles) joprojām ir spēkā.

- **Secība un pauzes pēc pasaules rādītājiem:** vispirms biežākie sasniegumi, un, jo retāks nākamais, jo garāka pauze. Nosakāt stundas vienai spēlei vai vidējās minūtes vienam sasniegumam.
- **Vai kā drauga publiskais profils:** tā pati secība un pauzes kā drauga atbloķēšanas laikos, ja gribat, ātrāk. Sasniegumi, kuru draugam nav, un spēles, ko profils nerāda, seko pasaules rādītājiem vai paliek bloķēti, kā izvēlaties.
- **Pēc noklusējuma izslēgts, katra vērtība pielāgojama:** jauna iestatījumu grupa *Atbloķēšanas temps (kā izejot spēli)* ar nejaušu svārstību, īsāko un garāko pauzi un priekšskatījumu tiešraidē (`ach_pace_*` failā `config.json`). Izņēmumu saraksts joprojām ir spēkā, apturēta izpilde turpina vēlāk, un Steam kā vienmēr rāda īsto atbloķēšanas datumu.

## Atbloķēšanas temps pēc īstiem profiliem (2.5.4)

- **Vairāki profili:** par veidni var kalpot līdz pieciem publiskiem profiliem. Programma ņem pirmo, kas der, vai to, kam ir visvairāk sasniegumu. Tā apiet profilus, kas ir privāti, kuros ir par maz atbloķēšanas laiku vai kas vairumu sasniegumu dabūja vienā mirklī.
- **Pielāgojas jūsu laikam:** pārņemiet secību un pauzes vai tikai secību, un izstiepiet vai saraujiet visu veidni līdz vajadzīgajām stundām. Sasniegumi, kuru profilā trūkst, var iederēties pa vidu atbilstoši savam pasaules rādītājam. Pēc pieprasījuma naktī nekas netiek atbloķēts.
- **Priekšskatījums katrai spēlei:** “Tempa veidne” spēles sasniegumos rāda secību, pauzi un paredzamo laiku, pirms kaut kas notiek. Katrai spēlei var būt savs profils.
- **Glabā maz:** tikai sasniegumu nosaukumus un sekundes starp tiem, ne vārda, ne SteamID, ne datuma. Spēle pēc pauzes turpina ar to pašu veidni, pat bezsaistē (30 dienas, iestatāms, dzēšams kešatmiņas lapā).

## Zaudētie 100 %: pabeigtas spēles, kas dabūjušas jaunus sasniegumus (3.2.0)

Izstrādātājs pievieno sasniegumus spēlei, ko sen esat pabeidzis, un spēle klusām noslīd zem 100 %. Programma atceras jūsu pilnīgās spēles, salīdzina tās ar Steam un pasaka, kad tas notiek. Ar Web API atslēgu vaicā pašam Steam; bez tās lasa tikai Steam programmas failus šajā datorā, tāpēc dažas izmaiņas parādās vēlāk.

- **Programma uzrauga jūsu perfektās spēles:** kad izstrādātājs pievieno sasniegumus spēlei, ko sen pabeidzāt, vai kādus atiestata, spēle klusiņām noslīd zem 100 %. Tagad saņemat ziņojumu, un saraksts rāda, kura spēle tā bija, kad tas notika un cik sasniegumu trūkst.
- **Atpakaļ uz 100 %:** izvēlaties, vai sasniegumu režīms tādas spēles ņem uzreiz, dažas dienas pagaida vai atstāj jums. Poga sarakstā pēc jautājuma nodod vienu spēli vai visas.
- **Labots:** spēli, kas reiz bija pabeigta, sasniegumu režīms vairs nekad neapskatīja, tāpēc vēlāki sasniegumi palika bloķēti uz visiem laikiem.
- **Viss iestatāms:** cik bieži tā skatās, par ko un no cik jauniem sasniegumiem tiek ziņots, Steam ģimenes spēles, ziņojumi datorā un tālrunī.
- **Android un iPhone:** tas pats saraksts ar tām pašām pogām, sasniegumu lapā un pirmajā lapā, tiklīdz kāda spēle ir atvērta.

## Ātrākie 100 %, ceļvežu meklēšana un sasniegumi laika gaitā (1.6.5)

- **Kura spēle ir gandrīz gatava?** *Ātrākie 100 % …* pārskatā un statistikā sakārto jūsu nepabeigtās spēles pēc tā, cik daudz vēl ir ceļā, pēc pasaules rādītājiem sasniegumiem, kuru jums vēl trūkst. Piepūle ir punktu skaits spēļu salīdzināšanai, nevis stundu skaits.
- **Ceļvedis katram sasniegumam:** *Meklēt ceļvedi* atver meklēšanu tieši šim sasniegumam – platformā Steam, Google, DuckDuckGo, Bing, YouTube vai jūsu pašu adresē.
- **Sasniegumi laika gaitā:** stabiņu diagramma statistikā rāda, cik atbloķēts dienā, nedēļā, mēnesī vai gadā, ar labāko dienu un dienām pēc kārtas. Ar API atslēgu laiki nāk no Steam, bez tās no Steam programmas failiem šajā datorā. Visas opcijas ir iestatījumos (`ach_fast_*`, `ach_guide_*`, `ach_chart_*`).

## Saraksti

Cilnes **Visas / Atlikušie / Gatavs / Pārbaudītās / Izlaistās**. *Pārbaudītās* ir spēles, kurās neko nevarēja atbloķēt (piem., servera aizsargāti sasniegumi).

- **Mēģināt aizsargātos vēlreiz:** sasniegumu cilnēm ir jauna poga *🔁 Mēģināt aizsargātos vēlreiz (n)*, tāda kā *Mēģināt izlaistās vēlreiz* pie bezmaksas pakotnēm. Tā katru nosaukumu no *Pārbaudītās* nosūta atpakaļ uz *Atlikušie*, un nākamā sasniegumu izpilde to vēlreiz salīdzina ar Steam pašreizējo sarakstu. Sasniegumus, ko Steam atzīmē kā aizsargātus (tikai serverim), joprojām nevar atbloķēt neviens rīks – mēģināt vēlreiz palīdz, ja spēle ir atjaunināta vai agrāk kaut kas neizdevās. (0.9.4) Kopš 0.9.6 poga *🔁 Mēģināt vēlreiz ▾* parādās tikai cilnē *Pārbaudītās*, atstatus un bez skaitļa; tās izvēlne piedāvā visus aizsargātos nosaukumus, bet vienu nosaukumu mēģina vēlreiz ar labo klikšķi.
- **Nav licences:** pēc bezmaksas nedēļas nogales, naudas atmaksas vai aizdevuma spēle paliek sarakstā, bet Steam to vairs nepalaiž. Tādas spēles skaitās pārbaudītas, nevis neizdodas katrā izpildē, un atgriežas pašas, tiklīdz tās jums pieder. (1.7.5)
- **Izpilde iet tālāk:** Steam neatbloķē sasniegumus no DLC, kura nav jūsu kontā, bet programma tik un tā klauvēja pie katra no tiem. Tagad tā vispirms pajautā Steam, tos izlaiž, atzīmē spēli kā pabeigtu, kad viss pārējais ir izdarīts, un atdod tās vietu nākamajai. Izlaisti tiek arī sasniegumi, ko izstrādātājs ir arhivējis. (2.4.5)
- **“Trūkstošie DLC”:** poga virs sasniegumu saraksta rāda katru šādu DLC ar tā spēli, sasniegumu skaitu un cenu. Bezmaksas DLC ar vienu klikšķi atveras programmā Steam; programma pati nekad neko nepērk un nepievieno. (2.4.5)
- **Atgriežas pati:** kad DLC ir kontā, 10 minūtes pēc tam, kad to atvērāt programmā Steam, vai pēc 7 dienām spēle atkal ir atvērta. To visu var pielāgot vai izslēgt. (2.4.5)
- **Bez pauzes pēc atteikuma:** ja Steam sasniegumu noraida, programma pirms nākamā vairs negaida. (2.4.5)
- **Rindu numuri:** skaitlis pašā kreisajā malā rāda vietu sarakstā tā, kā tas pašlaik redzams. Tas ir tikai orientieris ritinot un neko nekārto; secība nāk no izvēlnes. Iestatījumos to var izslēgt. (1.7.6)

## Aizsargāti sasniegumi

Dažas spēles sasniegumus glabā savos serveros. Programma nolasa Steam shēmu (`appcache/stats/UserGameStatsSchema_<id>.bin`) un tos izlaiž, nevis mēģina atkal un atkal. Spēles, ko Steam noraida (piem., inicializācijas kļūda), pašreizējā izpildē tiek izlaistas.

## Skaiti jau iepriekš

Ar API atslēgu uzreiz redzat *atbloķēti / kopā* katrai spēlei, un spēles ar 100 % tiek izlaistas automātiski. Bez atslēgas skaitus rāda tikai spēles, kas Steam jau ir kešatmiņā.

**Divi sasniegumu skaiti** (1.0.9): *Visa bibliotēka* skaita katru sasniegumu katrā spēlē, kas jums pieder. *Kā Steam profilā* izlaiž spēles, kas veikalā atzīmētas ar "Steam is learning about this game" – tās Steam neskaita profila sasniegumu vitrīnā un pabeigtajās spēlēs. Katru var ieslēgt vai izslēgt iestatījumos blakus *Atbloķēt dabiski*. Pirmā pārbaude nolasa vienu veikala lapu ik pēc 2 sekundēm un pēc tam tiek atcerēta (`profile_features_cache.json`). Spēles, kurām veikala lapas vairs nav, pārbaudīt nevar, un tās tiek skaitītas. Kopš 1.1.3 iestatījumi rāda, cik tālu šī pārbaude ir (*pārbaudītas x no y spēlēm*), un *Sākt pārbaudi no jauna …* pilnībā izdzēš kešatmiņu un pārbauda katru spēli vēlreiz. Kopš 1.1.3 tiek nolasīta katras spēles veikala lapa; “vairāk nekā 100 sasniegumu” vai kolekcijas kārtis nepierāda, ka spēle skaitās.

**Viss Steam katalogs** (1.1.9): ja ieslēgts *Kešatmiņā glabāt visu Steam katalogu*, programma pārbauda ne tikai jūsu bibliotēku, bet visas Steam programmas – vispirms jūsu spēles, tad pārējās. Jaunas spēles tad jau ir zināmas, kad tās nonāk pie jums. *Atjaunināt katalogu* jautā tikai par jaunām un mainītām programmām (arī pats reizi dienā), *Veidot katalogu no jauna …* izdzēš `steam_catalog.json` un `profile_features_cache.json` un sāk no nulles. Pirmā pilnā izpilde fonā ilgst ap divām dienām. Vajag jūsu Web API atslēgu un SteamID64.

**Katalogā ir viss** (1.2.0): katalogs glabā arī katras programmas veikala datus – veidu (spēle, demoversija, DLC, modifikācija, programmatūra, skaņu celiņš …), cenu, atlaidi un to, vai tai ir sasniegumi vai kolekcijas kārtis. Sasniegumu skaitus un Steam profila pārbaudi vaicā tikai programmām ar sasniegumiem. *Kataloga statistika …* rāda kopsummas.

**Steam profila pārbaude atkal aptver visu katalogu (vispirms skaiti, 429 palēnina)** (1.2.8): spēles, ko veikals atzīmē ar *Steam Achievements*, tiek pārbaudītas arī tad, kamēr to precīzais skaits vēl nav zināms, un pārbaude aptver visu katalogu, tiklīdz skaiti ir iegūti, negaidot veikala datus.

**Sasniegumu potenciāls** (1.2.0): sasniegumu cilne tagad rāda arī to, cik sasniegumu jums varētu būt, ja visas bezmaksas pakotnes būtu aktivizētas un visi to sasniegumi atbloķēti (*Potenciāls …*: jūsu sasniegumi, bezmaksas pakotnes, kas jums vēl nepieder, to sasniegumi, kopsumma, kas vēl atlicis, un bezmaksas pakotnes ar visvairāk sasniegumiem). Programmas, kas jums jau pieder, tiek skaitītas vienreiz.

**Tabula: kas iespējams visā Steam** (2.2.1): **Viss vienā skatienā:** mazai tabulai sasniegumu cilnē ir trīs rindas: *Bibliotēka*, *Ar visām bezmaksas pakotnēm* un *Visas spēles platformā Steam*. Katra rāda spēles, to sasniegumus, to, kas jums jau ir, un zem *Steam ieskaita* to daļu, kas parādās jūsu profilā. Katra rinda ietver iepriekšējo. **Bez izdomātiem skaitļiem:** pēdējai rindai vajag Steam katalogu kešatmiņā; līdz tam tā to arī pasaka, nevis rāda nulli. Kamēr ir nepārbaudītas spēles, *≥* nozīmē “vismaz”. Spēles, kas vairs netiek pārdotas, ir izlaistas, un piezīme pasaka, cik sasniegumu tas ir. **Pielāgojama:** poga *Tabula* to saloka, un kolonnas, vairs nepārdotās spēles un demoversijas var pārslēgt iestatījumos. Zemā logā saraksts ir pirmais, bet klikšķis uz pogas tabulu tik un tā parāda.

## Statistikas un sasniegumu redaktors (1.3.7)

Labais klikšķis uz spēles → *Rediģēt statistiku (mainīt vērtības) …* atver visus spēles statistikas ierakstus: nosaukumu, pašreizējo vērtību, noklusējumu un spēles noteiktās robežas. Pieskarieties rindai, ierakstiet jaunu vērtību (der `1 000`, `1,5` un `1.5`) un nospiediet *Saglabāt*. Pirms kaut kas nonāk Steam, programma pārbauda spēles noteikumus: zem minimuma, virs maksimuma vai mazāk nekā iepriekš vērtībai, kas drīkst tikai augt, tiek bloķēts; lielāks lēciens, nekā spēle atļauj vienā saglabāšanā, vai ļoti liela izmaiņa rāda brīdinājumu. 🔒 apzīmē aizsargātu statistiku (to drīkst mainīt tikai spēles serveris), ⌀ – vidējos rādītājus (tikai lasāmi).

Pirms katras saglabāšanas vecās vērtības nonāk datu mapē `stats_backups/<AppID>/`; *Rezerves kopija …* tās atjauno. *Atiestatīt visu …* (vispirms jāieslēdz iestatījumos) atiestata visu statistiku un, ja vēlaties, arī visus sasniegumus – Steam to atsaukt nevar. Visas opcijas ir *Iestatījumi → Statistikas un sasniegumu redaktors*; skatiet [iestatījumu uzziņu](lv-Settings-Reference).

## Sasniegumu kopas ar mērķiem (2.5.9)

- **Cilne “Kopas”:** labais klikšķis uz spēles → sasniegumi → “Kopas”. Katrs atjauninājums, DLC vai klase, ko Steam uzskaita kā kopu, dabū savu rindu ar joslu, to, kas vēl priekšā, un to, kas nav sasniedzams.
- **Mērķis katrai kopai:** 50 %, parasts skaitlis vai 0, lai kopu liktu mierā. Poga kopas logā atbloķē tieši tik daudz, pēc noklusējuma vispirms biežākos.
- **Izpilde pie tā turas:** kad katra kopa ir pie sava mērķa, spēle tiek atķeksēta un tās vietu dabū nākamā. Jauns mērķis to atver vēlreiz.
- **Arī ar roku:** trūkstoša DLC sasniegumi un arhivētie ir atzīmēti ar 🧩 un tiek izlaisti, kad atbloķējat pats, tāpat kā to jau darīja izpilde.
- **Godīgs rezultāts:** pēc saglabāšanas programma paskatās vēlreiz un pasaka, cik sasniegumu Steam izlaida, noraidīja vai paņēma atpakaļ.
