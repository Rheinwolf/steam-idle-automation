# Mänguaeg ⏱

## Mänguaeg ehitatakse plokkidest, omaette lehel (3.1.7)

Plaan koosneb plokkidest, mis käivad üksteise järel. Iga plokk ütleb, millised mängud, kui kaua ja mis järjekorras.

- **Millised mängud?** Kõik mängud / Tasulised mängud / Tasuta mängud
- **Kui kaua?** Kindel: kuni igal mängul on … tundi / Juhuslik: igal mängul oma tunnid vahemikus … kuni … / Iga mäng … tundi, ükskõik kui palju sellel on / Kuni tunnihind on piisavalt madal / Tunnihind, hinnata mängud kindla ajaga / Nii kaua, kui mängu läbimine võtab / Ainult mõni minut, et ükski ei jääks seisu „pole mängitud“ / Kuni ma peatan
- **Ja siis?** Järgmine plokk alles siis, kui kõik on valmis / Järgmine plokk kasutab vabu kohti kohe

- **Plokid pika sätete loendi asemel:** mis käib, kui kaua ja mis järjekorras, määratakse nüüd mänguaja enda lehel. Plaan koosneb plokkidest, mis käivad üksteise järel, näiteks: enne tasulised mängud kuni 36 kuni 384 tunnini, siis iga tasuta mäng kuni 10 tunnini. Saate hoida mitut plaani ja nende vahel vahetada.
- **Juhuslikud tunnid, mis näevad ehtsad välja:** iga mäng saab oma sihi kahe teie valitud arvu vahel, 1 minutist 1 miljoni tunnini. Selle veeretab väike närvivõrk, mis õppis päris mänguaegadest: enamik mänge jääb alumise otsa lähedale, mõnest saavad lemmikud. See teab ka 4623 mängu tavalist mänguaega. Kõik on programmi sees, internetist ei küsita midagi.
- **Uus järjekord:** kõige suurem edenemine enne, arvestatuna protsentides sihist.
- **Teie sätted kolivad ise kaasa:** esimene käivitamine teeb neist plaani, mis teeb sama mis enne. Vana fail jääb kõrvale nimega `config.before-plans.json`. Igal Steami kontol on oma täring.
- **Android ja iPhone:** samad plokid avanevad rakenduse mänguaja lehelt.

## Peitke üksikuid mänge igas loendis (3.2.2)

- **Silma alt ära:** paremklõpsake mängu ja valige „Peida mäng“. See kaob loenditest ja mõne sekundi jooksul toob üks klõps selle tagasi. Rida loendi all ütleb, mitu mängu on peidus, ja avab lehe, kus saate palju mänge korraga peita või nähtavaks teha.
- **See käib edasi:** peidetud mäng idleb endiselt ja läheb kogusummadesse kirja. See ongi vahe välistusloendiga, mis peatab mängu, aga näitab seda edasi.
- **Teie valik:** peitke ainult mõnes kohas (mänguaeg ja saavutused; statistika, aruanded ja tööriistad; salvestused, ekraanipildid ja Töökoda; telefon, hääl ja AI), näidake peidetud mängu, kuni see käib, jätke peidetud mängud täiesti rahule või võtke need kogusummadest välja. Igal Steami kontol on omad peidetud mängud.
- **Android ja iPhone:** puudutage mängu, seejärel „Peida mäng“. Leht *Loendid* näitab, mitu on peidus, ja toob tagasi ühe või kõik.

## Kuidas see töötab

Iga mängu jaoks käivitab programm väikese nähtamatu abiprotsessi. Abiprotsess ütleb Steami enda teegi kaudu Steamile „ma olen mäng 12345“ – Steam näitab mängu *käivana* ja loeb mänguaega. Päris mängu ei käivitata kunagi, midagi ei laadita alla ja mäng ei pea isegi installitud olema.

Nagu mantel kohviku tooli seljatoel: koht on hõivatud, kuigi keegi ei söö.

## Millised mängud käivad?

Järjekorras on kogu teie teek – ostetud mängud, tasuta litsentsid, installitud rakendused/tööriistad ja teie käsitsi lisatud AppID-d – **välja arvatud**:

- mängud, mis on juba jõudnud **sihtmänguajani**,
- mängud **välistusloendis** (vaikimisi pettusevastase kaitsega/mitmikmängud),
- mängud, mille eest saab veel **raha tagasi** (tagastuskaitse, vt allpool),
- mängud, mille paremklõpsuga vahele jätsite.

- **Vahekaardid mänguaja loendi kohal:** *Kõik*, *Tegemata*, *Valmis* ja *Vahele jäetud*, igaühel oma mängude arv, nagu saavutustel ja tasuta pakettidel.
- **Alati reaalajas:** mäng, mis jõuab sihini, liigub ise vahekaardilt *Tegemata* vahekaardile *Valmis*. Valitud järjekord jääb ning mänguaeg ja saavutused jätavad kumbki oma vahekaardi meelde.

## Siht ja piirid

| Säte | Tähendus |
|---|---|
| Sihtmänguaeg (`skip_above_hours`) | iga mäng käib, kuni sellel on nii palju tunde (pluss ~6 minutit varu), ja siis peatub. `0` = sihti pole |
| Tunde mängu kohta (`hours_per_game`) | ühe käituse ülempiir, `0` = piiri pole |
| Mänge korraga (`max_parallel`) | 1–32, vaikimisi 30 |
| Järjekord (`playtime_order`) | vähim tunde jäänud enne (vaikimisi), enim jäänud, nimi A–Z / Z–A, juhuslik |
| Sihi režiim (`target_mode`) | `hours` = üks kindel siht, `price` = mängu kaupa, kuni selle **tunnihind** jõuab eesmärgini (alates 0.8.3) |

**Tunnihind (0.8.3):** mäng, mis maksis 0.49 €, käib, kuni 0.49 € ÷ tunnid ümardub väärtuseks 0.00 € → 98 h. Ülempiir (`price_max_hours`) hoiab ära, et kallid mängud vajaksid tuhandeid tunde. Hinnaallikad: Steami tavahind, praegune hind, kõigi aegade madalaim hind (IsThereAnyDeal, oma tasuta võti) või teie enda hinnad (paremklõps › oma hinna määramine või CSV-import).

**Ühendatud (1.0.8):** `target_mode` = `combo` idleb hinnaga mänge tunnihinna eesmärgini ja kõike hinnata (tasuta mängud, rakendused, tööriistad) kindla sihtmänguajani. Sihtmänguajaga 0 käivad ainult hinnaga mängud.

**Idlemine nii kaua, kui inimestel mängu läbimiseks kulub (1.6.4, `target_mode` = `beat`):** iga mäng käib, kuni sellel on aeg, mille inimesed läbimiseks vajavad: lugu, lugu lisadega või 100%. Seda kohandavad protsent, lisatunnid ning alam- ja ülempiir. Andmed tulevad IGDB-st, Twitchi mängude andmebaasist, teie enda tasuta võtmega, või teilt: paremklõps mängul või CSV-faili import. Teie enda ajad on alati ees. HowLongToBeat ei luba programmidel oma aegu lugeda, seepärast avab paremklõpsumenüü ainult selle otsingu brauseris.

**Muutmine käigu pealt (1.0.8):** kõiki nelja sihi liiki (kindel mänguaeg, lõputu mõlema väärtusega 0, tunnihind, ühendatud) saab vahetada, kui mänguaeg käib; programm küsib enne ja taaskäivitab siis ainult need käivad mängud, mille järelejäänud aeg muutub.

## Ühised kohad (mänguaeg + saavutused) (1.6.6)

Mänguaeg täidab iga koha. Kui uute saavutustega mängud ootavad, jääb pausile nii mitu mänguaja mängu kui vaja, saavutused avatakse ja koht läheb tagasi. Mõlemad režiimid peavad käima.

- **Vaikimisi välja lülitatud, kõik on seatav:** kohtade arv, milline mäng teeb ruumi (vaikimisi sihist kõige kaugem), mitmest ootavast mängust alates, peaaegu lõpetatud mängude kaitse, kui ruttu koht tagasi läheb, ja lisapiir aeglastele avamiskäitustele. Mitu saavutuste mängu korraga laenavad sama palju kohti. Pausil mängud jätkavad enne (`slot_share*` failis `config.json`).
- Kui ootav mäng ise idleb, kasutab see oma kohta.
- Kõik 32 kohta on täis: mäng, mille ise käivitate, ei saa mänguaega kirja. Vähendage arvu või lülitage sisse paus, kui ise mängite.

### Saavutustele teeb ruumi õige mäng (2.2.7)

- **Peaaegu lõpetatud mäng ei oota enam:** kuni mänguaeg saavutustele kohti laenab, jääb nüüd alati pausile mäng, mis on oma sihist kõige kaugemal. Pärast taaskäivitust, näiteks värskenduse tõttu, võis paari minuti kaugusel mäng oodata, samal ajal kui mõni paljude tundidega mäng edasi käis. Nüüd vahetavad need kaks kohad ja pausil mäng jätkab esimesena, niipea kui koht vabaneb. Käsitsi käivitatud mängud hoiavad oma kohta.
- **Vaikeväärtus kõigile:** ruumi tegeva mängu vaikevalik on *Sihist kõige kaugemal*, ka uute installide puhul. Kui valisite sätetes muu mängu või muu järjekorra, jääb see nii ja midagi ei vahetata.

## Esitusloendid ja ainult tasulised mängud (2.0.8)

Esitusloendisse mahub kuni 32 lemmikut. Üks nupp käivitab need ja nad käivad, kuni te peatate. Steam arvestab korraga kõige rohkem 32 mängu.

- **Esitusloendid:** pange kuni 32 lemmikmängu nimega loendisse, vajutage üht nuppu ja need käivad, kuni need peatate. Loendeid nii palju, kui soovite; paremklõps mängul lisab selle mõnda.
- **Ainult tasulised mängud:** mänguaeg võtab siis ainult mängud, millel on hind, Steamis või teie sisestatud. Tasuta mängud, hinnata nimetused ja perelt laenatud mängud jäävad välja.
- **Teie valik:** selle asemel et käia, kuni te peatate, võib loend minna ka teatud tundide arvuni mängu kohta. Iga loendi jaoks saab määrata järjekorra, samaaegsed mängud ja välistusloendi. Vahetada saab ka mängude käimise ajal.
- **Mis käib:** *Kogu teek* / *Ainult tasulised mängud* / *Esitusloendid* → *Muuda esitusloendeid …* → *Käivita see kohe*
- **Kui kaua:**
  - kuni te peatate
  - kuni igal mängul on X h
  - X h mängu kohta, siis peatub
  - siht sätetest
- **Käita ka välistusloendi mänge:** Ettevaatust: selles loendis on petmiskaitsega võrgumängud, näiteks Counter-Strike 2. Need jäävad välja, kui te teisiti ei taha.

## Tasuta ja tasulised mängud idlevad üksteise järel ja esimese loendi valite teie (3.0.3)

- **Kaks tabelit, üks teise kohal:** jaotises „Mis käib“ on nüüd „Enne tasuta mängud, siis tasulised“ ja „Enne tasulised mängud, siis tasuta“. Kummalgi liigil on oma tabel, neid ei segata kunagi. Alumine algab alles siis, kui ülemine on läbi. Teie valitud järjekord, näiteks sihile lähimad enne, kehtib kummaski tabelis.
- **Ainult üks liik:** uus on „Ainult tasuta mängud“, „Ainult tasulised mängud“ kõrval.
- **Mängige iga mängu paar minutit:** ühegi mängu juurde ei jää „Pole kunagi mängitud“. Igaüks käib, kuni sellel on 5 minutit, siis algab järgmine. Minutid määrate ise (1 kuni 600) jaotises Sätted → Mänguaeg, ja see töötab ainult tasuta või tasuliste mängudega või ühe liigiga teise järel.
- **Kohe see loend, mida soovite:** Sätted → Üldine → „Vaate esimene loend“ määrab, milline vahekaart on valitud, kui lähete lehele Mänguaeg, Saavutused või Tasuta paketid. Alguses on see „Kõik“, valige „Avamata“ ja te ei pea enam kunagi ümber klõpsama. Iga vaade võib olla erinev ja telefonirakendus järgib seda.
- **Teie enda reeglid:** valige, kuhu kuuluvad hinnata mängud ja perelt laenatud mängud ning kas alumine tabel tohib kasutada kohti, mille ülemine tühjaks jätab. Tabelite vahelist joont saab lohistada.

## Mida ma täna mängin? (2.8.0)

Täring valib midagi teie enda teegist, et saaksite vahelduseks ka mängida, mitte ainult idleda. Teie otsustate, mis võib tulla.

- **Otsustab täring:** uus nupp mänguaja lehel loosib juhuslikult ühe kuni kuus mängu ja näitab pilti, teie tunde, läbimisaega ja arvustusi. Sealt mängite või installite, avate poelehe, panete mängu idlema või esitusloendisse. „Mitte kunagi enam“ jätab mängu jäädavalt välja.
- **Arvesse läheb ainult päris mängimine:** aeg, mille see programm idles, arvatakse maha. Nii on mäng 100 idletud tunniga, mida te pole kunagi näinud, endiselt „pole päriselt mängitud“.
- **Täringut kallutate teie:** uued, alustatud või unustatud mängud, üksi või koos, žanr, läbimisaeg, arvustused, installitud või mitte. Jaotises „Täpsemalt“ on see, mis tuleb sagedamini, kui kaua soovitust ei korrata, ja oma tingimused nagu kollektsioonireeglites.
- **Hea teada:** läbimisajad vajavad teie enda tasuta IGDB võtit. Mängud, mille andmed puuduvad, osalevad ainult soovi korral. Maha saab arvata ainult selle programmi kirja pandud idlemisi, mitte teiste tööriistade omi.

## Enesehävitusrežiim (2.6.6)

- **Kogu teek korraga, päriselt:** *Mänguaeg → Mis käib → Enesehävitusrežiim* või punane nupp telefonirakenduse avalehel. Tulipunane hoiatus näitab, mitu mängu see teie puhul on, ja „Käivita“ jääb vähemalt 120 sekundiks lukku, arvutis ja telefonis. Aega mõõdab arvuti ise.
- **Logi, mis elab krahhi üle:** iga rida läheb otse kettale: iga käivituv mäng ning mälu, protsessor ja pidemed iga sekund. Pärast krahhi näitab rakendus, kui kaua teie arvuti vastu pidas, mitu mängu käis ja milline oli viimane.
- **Turvavõrk:** enne algust kopeerib rakendus sätted, loendid ja andmebaasid. „Peata kõik“ töötab alati, ka telefonist. Pärast krahhi, taaskäivitust või värskendust ei alga ega jätku režiim kunagi ise ja see ei ava saavutusi.
- See pole simulatsioon. Teie mänguaeg võidakse salvestada, kuid arvuti võib hanguda või sinise ekraaniga kokku joosta. Salvestage kõik ja sulgege kõik muud programmid ENNE alustamist. Teada on, et Steam arvestab 32 mängu korraga. Kas see arvestab rohkem, pole tõestatud. Mängud, mille välistasite, laenasite või mille eest võiksite veel raha tagasi saada, jäävad välja.

### Enesehävituse režiim: installitud mängud päriselt, ja ükski telefon ei tohi seda käivitada (3.0.2)

- **Nüüd ka päriselt:** jaotises „Enesehävituse liik“ valite, mis algab: „Kogu teek idleb“ (nagu seni), „Kõik installitud mängud päriselt“ või „Mõlemad: installitud päriselt, ülejäänud idlevad“. Päris mängud avanevad akende, graafika ja heliga. Peatamine sulgeb need, vajadusel jõuga: salvestamata edenemine on läinud.
- **Ükski telefon ei tohi seda käivitada, ka administraatori oma mitte:** nii on see vaikimisi. Punase hoiatuse asemel näitab telefon rohelist lehte: „Huh, teil vedas! Seda režiimi ei saa kaugelt käivitada. Teie arvuti elab edasi.“ Lubada saab seda ainult arvuti, valikuga „Telefonid tohivad selle režiimi käivitada“. Peatamine töötab alati.
- **Kui te seda lubate, hoiatavad mõlemad:** punane hoiatus telefonis jäi samaks. Seda näitab ka arvuti, koos telefoni nime, taimeri ja nupuga „Tee kahjutuks“.
- „Päriselt“ tähendab: Steam käivitab mängu nii, nagu oleksite klõpsanud Mängi. Programmid, tööriistad ja värskendust ootavad mängud jäävad välja, samuti kõik, mida kaitsed kinni hoiavad. Teise käivitaja kaudu käivad mängud peate võib-olla ise sulgema.

## Te käivitate ise 33. mängu (1.9.9)

- **Te käivitate ise 33. mängu:** Steam arvestab korraga kõige rohkem 32 mängu. Kui idlemine kasutab kõiki ja te käivitate veel ühe, ütlevad seda nüüd Windowsi teavitus, telefonirakendus ja logi, sest teie enda mäng ei pruugi mänguaega saada.
- **Ruumi tegemine (valikuline):** soovi korral astub kõrvale idlev mäng, mis on oma sihist kõige kaugemal. See hoiab oma tunnid ja jätkab kohe, kui oma mängu sulgete. Milline mäng läheb, mitmest mängust alates, kui ruttu ja kui tihti teile teatatakse: kõik on seatav.
- Steam arvestab korraga kõige rohkem 32 mängu, seega ei pruugi teie enda mäng mänguaega saada. Windows võib täisekraanimängu ajal teateid kinni hoida; siis leiate need teavituskeskusest.
- „Paus, kui mängin ise“ on sees: siis jäävad niikuinii kõik idlevad mängud pausile.

### Kui käivitate mängu ise, jääb 32 mängu (2.1.7)

- **Ruum iseenesest:** kui käivitate mängu siis, kui kõik 32 kohta on täis, astub sihist kõige kaugemal idlev mäng nüüd ise kõrvale, tavaliselt mõne sekundiga. Teie mäng ja idlevad mängud teevad kokku jälle 32 ja loend näitab seda. Kui oma mängu sulgete, jätkab idlev mäng oma tundidega. Kui „Tee paus, kui ma ise mängin“ on sees, jäävad pausile kõik idlevad mängud nagu varem.
- **Teie sätted kolivad kaasa:** seni programm ainult ütles seda teile, kui te polnud seda muutnud. Esimesel käivitamisel lülitatakse iga install üks kord ruumi tegemisele ümber. Kui eelistate ainult teadet, valige sätetes *Ainult anna teada*; see valik siis jääb.
- **Pärast värskendust pole enam 33:** pärast värskenduse tõttu taaskäivitumist andis mänguaeg veel käiva saavutuste mängu koha teisele mängule, nii et mõnda aega käis 33. Mängud, mis käivad värskenduse ajal edasi, hoiavad nüüd oma kohad.

## Steami pere mängud (1.6.9)

- **Vaadake, kelle mäng see on:** mängud, mida teie Steami pere teile laenab, ilmuvad nüüd teegis koos omanikuga. Tabel näitab, kellel kui palju on, kes kui palju jagab ja laenab, ning milliseid teie mänge pere mängida ei saa ja miks.
- **Laenatud mängude idlemine on vaikimisi välja lülitatud:** käiv laenatud mäng hõivab perest ühe koopia. Kui see on sisse lülitatud, jätab programm rahule mängud, mida teised viimase 14 päeva jooksul mängisid, kui mõni koopia vaba pole. Päevad, koopiad, samaaegsed mängud ja väljajäetavad liikmed on seatavad ning saavutustel on oma lüliti (`family_*` failis `config.json`).
- **Muutunud käitumine:** teie installitud laenatud mängud käisid varem märkamatult kaasa. Nüüd ootavad need, kuni te seda lubate. Ühe mängu käsitsi käivitamine töötab alati.
- **Ainult loeb:** programm ei kutsu kedagi, ei eemalda kedagi ega kiida midagi heaks. See vajab Steami sisselogimist ja Steam ei ütle, kes just praegu mängib. Seni proovitud ainult jäljendatud vastustega, mitte päris perega.
- Saavutused ja mänguaeg loevad teie kontol, mitte omaniku omal. Jätke petuvastase kaitsega mitmikmängud rahule: petmise eest saadud keeld tabab ka omanikku.
- Eksemplarid loevad: kui perel on neid rohkem, kui teisi viimasel ajal mängis, on üks vaba ja mäng tohib käia.

## Kui see käib

- Loend näitab iga mängu koos teabega *tunde praegu / siht*, järelejäänud aja ja olekuga (käib, ootab, valmis).
- **Automaatne värskendamine** (vaikimisi iga 3 minuti järel) laadib teegi uuesti, nii et äsja lunastatud mängud liituvad ise.
- **Ooterežiim:** kui kõik on valmis, ootab programm uusi mänge, selle asemel et lõpetada (`watch_for_new_games`).
- **Paus, kui te mängite** (0.7.2): kui käivitate ise päris mängu, jääb idlemine pausile ja jätkub pärast seda.
- **Mängimine teises seadmes** (1.5.2): Idlemine jääb pausile, kui mäng käib teie Steam Deckis, sülearvutis või teises arvutis, ja jätkub kaks minutit pärast selle sulgemist. Mängud, mida see programm ise idleb, ei loe kunagi, kuigi Steam näitab ka neid olekuga „Mängin praegu“.
- **Paremklõps** mängul: käivita ainult see, jäta vahele, ava poeleht, kopeeri AppID, määra oma hind.

## Komistustraat: valva mänguaega (1.9.4)

- **Märkab ise:** iga 10 minuti järel küsib rakendus Steamilt oma tunde. See annab märku, kui kahe tunni jooksul midagi ei lisandu, kuigi mängud käivad, kui üksikud mängud jäävad vahele või kui rakenduse ja Steami vahe on üle 3 tunni. Teade läheb logisse, arvutisse ja telefoni ning järgneb ka teade, et kõik on jälle korras.
- **Peaaegu üldse mitte valehäireid:** Steam teatab sageli hilinemisega. Seepärast läheb arvesse ainult päris käimise aeg, alarm vajab mitut järjestikust kontrolli, paus, magav arvuti või Steami puuduvad vastused alustavad ootamist uuesti ja rakendus õpib ära, kui palju Steam tavaliselt hilineb.
- **Teie valik:** kõik piirid on sätetes jaotises „Komistustraat“. Vaja on Steam Web API võtit; pere laenatud mänge ei saa kontrollida.

### Komistustraat: kui palju on puudu, miks ja kuidas seda parandada (2.8.6)

- **Enam pole „midagi on valesti“:** komistustraat nimetab iga mängu, mida see puudutab, koos tundidega rakenduses, tundidega Steamis, nende vahega ja ajaga, mis ajast Steam enam ei arvesta. Selle all on tõenäoline põhjus, näiteks internetikatkestus koos kellaaegadega, arvutis ja telefonis.
- **Parandus ühe puudutusega:** „Taaskäivita mäng“ lõpetab mängu, käivitab selle uuesti ja teeb puuduva aja tasa. Valikuga „Paranda ise“ teeb rakendus seda omapäi, kõige rohkem kaks korda mängu kohta; siis ütleb see, mis veel aitab. Mõlemad saab välja lülitada ja leht näitab, mida parandati ja kas Steam jälle arvestab.
- **Varasem alarm:** rakenduse värskendus ei alusta ootamist enam otsast. Juba lõppenud mängu puhul piisab alarmiks 30 puuduvast minutist kolme tunni asemel. Mõlemad piirid on sätetes.

## Internetikatkestus: edasi käia, pärast võrrelda (2.5.1)

- **Jääb rahulikuks:** kui internet ära kaob, märkab rakendus seda, selle asemel et kurta. Mängud ja saavutused käivad edasi, ootavad ainult tasuta paketid. Kord minutis (seatav, 1–60) vaatab see, kas internet on tagasi.
- **Kontroll-loend pärast seda:** kui arvuti on jälle võrgus, võrdleb rakendus Steamiga, kas mänguaeg ja saavutused jõudsid kohale, ja teeb puuduva tasa. See mõõdab, mitte ei luba: Valve’i dokumentatsioonis on kirjas, et saavutused saadetakse hiljem, kuid mänguaja kohta ei ütle see midagi.
- **Infotahvel telefonis:** järgmisel korral, kui telefonirakenduse avate, on selle peal üks kord tahvel: kui kaua arvuti ära oli, mis edasi käis ja mis kohale jõudis. Teade ütleb, millal arvuti on tagasi ja kuidas võrdlus lõppes.
- **Valehäire kadunud:** katkestuse ajal pidas rakendus omaenda prooviühendust mänguks, mille teie käivitasite („Spacewar“), ja taaskäivitas igal minutil mõne teise mängu.

### Märkige internetikatkestused nähtuks, vaadake neid hiljem järele ja näete kõiki IP-aadresse (2.8.5)

- **Nähtud tähendab läinud:** katkestuse märkusel on nupp „Märgi loetuks“. Pärast seda kaob see ülevaatest, arvutis ja igas telefonis. Varem jäi see terveks päevaks.
- **Katkestuste ajalugu:** arvuti paneb kirja, millal internet ära oli, kui kauaks ja kas pärast jõudis kõik Steami. Arvuti ja telefon näitavad seda jaotises „Internet ja IP-aadressid“, koos arvu, koguaja ja pikimaga. Kui kaua seda hoitakse, kas lühikesed katkestused loevad ja kas seda üldse kirjutatakse, on teie otsustada (*Sätted → Vahemälu*).
- **Millisel seadmel on milline IP:** sama leht loetleb arvuti ja teie telefonide aadressid: koduvõrk, mobiilivõrk, VPN ja aadress, mida näeb internet, koos riigiga. Puudutus kopeerib selle. Internetiaadress tuleb Cloudflare’ilt; selle saate välja lülitada.

## Kaitse

- **Tagastuskaitse** (0.6.3): mänge, mis on ostetud vähem kui 14 päeva tagasi **ja** mida on mängitud alla 2 tunni, ei puututa, nii et idlemine ei võta teilt kunagi tagastusõigust.
- **Välistusloend:** pettusevastase kaitsega mänge ei käivitata kunagi.
- Steam lubab konto kohta 32 mängu korraga; programm ei lähe sellest kunagi üle.

## Arvuti uni (2.7.9)

Arvuti ei jää ise magama, kuni midagi käib. Kui kõik on valmis, võib see soovi korral magama minna.

- **Enam ei tukasta:** kuni käivad mänguaeg, saavutused, tasuta paketid või kogumiskaardid, ei jää arvuti ise magama. Ekraan võib ikkagi kustuda ja kohe, kui töö lõpeb, võib arvuti magada nagu tavaliselt. Aku toitel on see väljas.
- **Ka müük loeb (3.2.8):** kui teie inventari turule pannakse, ei jää arvuti magama ega lülitu ise välja.
- **Ja siis tuled kustu, soovi korral:** kui kõik on valmis, võib arvuti minna unerežiimi, talveunne või välja lülituda. Vaikimisi välja lülitatud (*Sätted → Arvuti uni*) ja pärast üht korda lülitub see ise jälle välja, kui te seda iga kord ei soovi.
- **Midagi ei lähe kaotsi:** enne ei tohi keegi 10 minutit hiirt ja klaviatuuri puudutada, siis loeb aken kõige ees 2 minutist alla: loobu, hiljem või kohe. Ühtegi programmi ei suleta kunagi jõuga; kui midagi on salvestamata, küsib Windows ja arvuti jääb sisse.
- **Arvestav:** see ootab, kuni te mängite, kuni mõni muu programm arvutit ärkvel hoiab (film, allalaadimine) ja soovi korral teatud kellaaegadel. Käitused, mille ise peatasite, ei loe lõpetatuks. Ka „Peata kõik“ telefonis tühistab selle.
- **Hea teada:** kaane sulgemine või ise unerežiimi valimine töötab alati. Linuxis töötab väljalülitamine ainult GNOME-is ja KDE-s, sest teised töölauad ei küsi enne lahtistelt programmidelt; macOS-is talveund pole.

## Sõpradele nähtamatu (3.2.9)

- Mängude idlemise ajal näitab Steam teid sõpradele võrgust väljas olevana. Pärast tuleb teie vana olek tagasi. Teie profiilil ei muuda see midagi: tunnid ja hiljuti mängitud mängud jäävad seal nähtavaks nii, nagu teie privaatsussätted lubavad.
- **Peidus, enne kui esimene mäng algab:** enne muutub teie olek, mängud järgnevad. Pärast viimast mängu tuleb teie vana olek tagasi, ka siis, kui programm vahepeal kokku jooksis või suleti.
- **Väljas, kuni te selle sisse lülitate:** *Sätted → Sõpradele nähtamatu*. Valite, kas nähtamatu või võrguühenduseta, oleku pärast seda, millistes režiimides ja mis kellaaegadel. Olek, mida ise muudate, jääb.
- „Nagu enne“ töötab ainult siis, kui Steam ütleb programmile teie oleku. Kui ei ütle, ei peideta midagi ja logis on see kirjas. Kindel olek töötab alati.
- **Ka Androidis ja iPhone’is:** mänguaja ja saavutuste lehed näitavad, kas olete peidus, ja „Näita mind kohe“ või „Peida mind jälle“ muudab seda selle käituse ajaks. Ka kõik sätted on telefonis.
- Muidu ootab esimene mäng kõige rohkem 12 sekundit ja käivitub ka siis, kui Steam kaasa ei tee. (*Käivita mängud alles siis, kui olen peidetud*)

## Makstud hinnad (3.3.0)

- Loeb Steamist teie enda ostuajalugu, et tunnihind arvestaks seda, mida tegelikult maksite. Vaja on veebisisselogimist (sessionid ja steamLoginSecure). Programm ainult loeb: see ei osta ega tagasta kunagi midagi ja loend jääb sellesse arvutisse.
- **Tunnihind arvestab lõpuks teie rahaga:** valige hinnaallikaks „Mida ma tegelikult maksin (ostuajalugu)“ ning siht ja statistika kasutavad täishinna asemel seda, mida soodusmüügis maksite. Kui programm nime ära ei tunne, ütlete sellele üks kord, mis mäng see on.
- Steam näitab ainult ostukorvi kogusummat. Programm jagab selle laiali ja märgib sellised hinnad hinnanguks (≈).
- **Tagasimaksed silme ees:** Steam võtab mängu tagasi 14 päeva jooksul ja alla 2-tunnise mänguajaga. Loend näitab viimast päeva ja programm teatab, enne kui see läbi saab või kui selline mäng on palju odavamaks läinud. Otsustate ja klõpsate Steamis teie ise.
- **Ka Androidis ja iPhone’is:** leht „Makstud hinnad“ teegis näitab summasid, oste ja tähtaegu, otsingu ja filtritega. Seda näevad ainult administraatori telefonid, kui te arvutis teisiti ei vali, ja telefon ei hoia midagi.

## Mida idlemine elektrina maksab (3.0.9)

- **Selge summa kõhutunde asemel:** statistika leht arvutis ja *Mänguaja* leht telefonis näitavad, mida idlemine maksab täna, 7 päevaga, sel kuul, sel aastal ja kokku. Arvesse lähevad ka juba kirja pandud tunnid. Palju mänge korraga on ikkagi üks arvuti, nii et selle võimsust arvestatakse ainult üks kord.
- **Hinnang, ja nii see ka märgitud on:** programm ei saa voolutarvet mõõta. See alustab tüüpväärtustega (60 W, 0.373 € kWh kohta) ja ütleb seda, kuni sisestate enda omad. Kui väärtust muudate, arvutatakse ka minevik ümber.
- **Kui arvuti on niikuinii sees:** siis lähevad arvesse ainult idlemise paar lisavatti, alati või teie valitud kellaaegadel ja päevadel. Võimalik on teine hind öötariifi jaoks ja 30 valuutat.

## Üks nupp peatab kõik (1.9.7)

- **Peata kõik:** lõpetab ühe klõpsuga kogu käiva töö: mängud, saavutused, tasuta paketid, kogumiskaardid, otsingud ja allalaadimised. Programm jääb lahti ja automaatkäivitused puhkavad, kuni te ise midagi käivitate.
- **Peata kõik ja välju:** lõpetab kõik korralikult, salvestab ja sulgeb siis programmi lõplikult, koos kõigega taustal. Erinevalt X-ist ei lähe see kunagi lihtsalt kella kõrvale.
- **Teie valik:** mis peatatakse, kas enne küsitakse, kui kaua automaatkäivitused puhkavad ja kui palju aega mängud sulgumiseks saavad. Mõlemad nupud on ka kella kõrval oleva ikooni menüüs.

## 🏆 Kohakütt (1.9.5)

- **Kogu mänguaeg reaalajas pöördloendusega:** statistika leht liidab kokku kogu teie teegi tunnid, võrguühenduseta, ja loeb sekundi täpsusega järgmise eesmärgini: 10 000, 20 000, 50 000 … või üks iga 2000 tunni järel, nagu soovite. Pöördloendus liigub ainult siis, kui mängud käivad.
- **Teie tegelik tempo:** programm mõõdab, mitu tundi päevas päriselt koguneb, selle asemel et eeldada 32 mängu ööpäev läbi. Kui teie mänguaja siht on käes enne järgmist eesmärki, ütleb see seda. Kaasa käib koha tiitel, „Uustulnuk“ kuni „Kellade isand“.
- **Teie koht Steam Ladderis (2.1.2):** oma Steam Ladderi võtmega näete ka oma kohta maailmas, piirkonnas ja riigis ning seda, kellest ja millal järgmisena möödute. Ilma võtmeta töötab kõik muu täpselt samamoodi. Võti tuleb teie kontolt lehel steamladder.com, seda hoitakse krüptitult ja see ei lähe kuhugi mujale. Ise küsib programm iga 10 minuti järel (seatav, 3.0.0), sagedamini ainult nupuga, ja numbrite kõrval on link lehele steamladder.com.
- **Kohakütt: iga järgmine koht, ka kaugel allpool esimest sadat (2.9.2):** Iga päev edasi: rakendus jätab igal vaatamisel meelde teie koha Steam Ladderis. Riigi, piirkonna ja maailma kõrval näete, mitu kohta olete eelmisest päevast (või nädala, kuu, kõige esimese vaatamise) saadik võitnud. Järgmised kohad: tabel näitab kohti otse teie omast ülalpool, mitu tundi need nõuavad ja umbes millal sinna jõuate. Samme, ridade arvu ja võrdlust saab määrata, kuni iga üksiku kohani. Numbrid nimede asemel: Steam Ladder ütleb rakendusele ainult parima 100 nimed. Madalamate kohtade tunnid on esialgu hinnang ja järgivad umbes päeva pärast teie tegelikku tõusu. Et teie koht päriselt liiguks, palub rakendus Steam Ladderil enne vaatamist teie profiili uuesti lugeda, kõige rohkem iga 4 tunni järel; selle saab välja lülitada.
- **Väike pidu, kui teie kogu mänguaeg eesmärgini jõuab, arvutis ja telefonis (3.0.7):** 20 000 tundi juhtub ainult üks kord: kui teie kogu mänguaeg eesmärgini jõuab, ütlevad arvuti ja telefonirakendus seda. Iga eesmärki tähistatakse täpselt üks kord, ka pärast taaskäivitust. Kui ületasite selle kuni 7 päeva enne seda värskendust, peetakse pidu tagantjärele. See ei jää jalgu: väike teade nupuga „Näita pilti“, ei midagi enamat. See ootab, kuni te ise mängite, ja öösel hommikuni. Pilt jagamiseks: teie tunnid, päevad ilma pausita, kuupäev ja mängude arv, laiana, ruudukujulisena või püstisena. Arvutis salvestate või kopeerite selle, telefonis jagate. Kuni te seda ei tee, jääb see teie seadmesse. Kõik täidetud eesmärgid hoitakse alles lehel Täidetud eesmärgid. Teie eesmärgid: 20 000 tundi on alles algus. Jaotises Sätted → Kohakütt → Pidu eesmärgi täitumisel sisestate neid nii palju, kui soovite, ka nimedega, või tähistate pöördloenduse eesmärke. Seada saab ka konfetid, vaikse aja, värvid ja selle, mis pildil on.
- **Küsige Steam Ladderilt ühe puudutusega uuesti, telefonis ja arvutis (3.0.0):** Nupp kohe arvude juures: „Küsi Steam Ladderilt uuesti“ on telefonis jaotises Tunde kokku ja arvuti aknas teie kohtade all. Telefon annab selle edasi arvutile, võti jääb sinna. Riik, piirkond ja maailm korraga: iga 10 minuti järel laadib arvuti kõik kolm. Nende vahel vahetate järgmiste kohtade juures, ilma uue päringuta. Uued tunnid kindlatel aegadel: kell 0, 4, 8, 12, 16 ja 20 palub rakendus Steam Ladderil teie profiili uuesti lugeda. Kui see keeldub, proovib rakendus iga minut uuesti. Esimene kord ootab järgmist neist aegadest. Mõlemad vahed on seatavad. Piirang silme ees: all näete, mitu 1000-st päringust tunnis see rakendus on kasutanud ja mis ajast Steam Ladder uusi tunde lugeda saab. Rakendus loeb oma päringuid ise, sest Steam Ladder seda ei ütle. Pärast vastust „liiga palju päringuid“ teeb see tunniks pausi.
- **Järelejõudmise kalkulaator mängu mänguaja edetabeli jaoks (3.0.8):** Millal te kellest möödute: trükkige teiste mängijate tunnid, soovi korral mitu korraga. Rakendus näitab, kui kaua see võtab ja mis päeval olete ees: kui nad lõpetavad, kui nad jätkavad nagu seni ja kui nad lasevad mängul ööpäev läbi käia. Teie enda tunnid on juba kohal. Link trükkimise asemel: kleepige avaliku Steami profiili link, siis toob arvuti tunnid ja viimase kahe nädala tempo Steamist endast. Trükitud tundide puhul arvutab rakendus tempo välja, niipea kui need päev hiljem uuesti sisestate. See ütleb ka „mitte kunagi“: mängule läheb päevas kirja kõige rohkem 24 tundi, nii et kes laseb sellel ööpäev läbi käia, seda ei saa kinni püüda. Rakendus hoiatab ka siis, kui teie sihtmänguaeg mängu enne seda peataks. Kust selle leiab: paremklõps mängul mänguaja loendis → „Jõua edetabelis järele …“ või nupp „Järelejõudmise kalkulaator“ statistika lehel. Telefon näitab tulemust mängu lehel. Üksikute mängude edetabeleid saidil steamladder.com rakendus ei loe; link avab need.
- **Kohakütt: kohad ja tunnid ühes loendis ning arvukaardid kõige peal (3.0.1):** Üks loend kahe asemel: järgmised kohad ja eesmärgid tundides on ühes loendis, tundide järgi. Iga rida näitab kohta ja tunde kõrvuti. Eesmärgi, näiteks 20 000 h juures näete ka, millisele kohale see viib (≈ = hinnanguline). Kergem risti lugeda: iga teine rida on varjutatud ja hiire all olev rida tõuseb esile. Sätted → Kohakütt → Varjuta kohtade ja eesmärkide loend pakub ridu, veerge, mõlemaid või mitte kumbagi. Ülevaade enne: kaardid nimetuste, kogu mänguaja, konto väärtuse ja saavutustega on nüüd kohaküti kohal. Selle saab välja lülitada (Näita kohaküti kohal arvukaarte). Parem hinnang: kiire või aeglane tõus ei moonuta enam kohti esisaja lähedal ja iga rida kasutab loendi kohal näidatud tempot.

### Ainult tasuliste mängude võrdlus, tunnid reaalajas iPhone’is (2.4.9)

- **Kaks kogusummat teineteise all:** kohakütt näitab nüüd tabelit kogu teie teegi ja ainult tasuliste mängudega: tunnid, mängud, mis käib, tempo ja järgmine eesmärk. Mõlemad jooksevad iga sekund.
- **Üks lüliti kõigele:** pealkiri, pöördloendus ja eesmärkide tabel vahetuvad valikute *Kõik* ja *Ainult tasulised mängud* vahel. Kas enam müügil mitte olevad mängud lähevad tasulistena arvesse, on teie otsustada.
- **(2.7.3) Kogusumma uus vaade: „Steam arvestab“.** See jätab välja mängud, mida Steam veel tundma õpib, nii arvutis kui ka telefonirakendustes, oma pöördloenduse ja eesmärkidega. Vahetamiseks puudutage telefonis rida.
- **(2.7.6) Kogu mänguaeg kuni 20 kümnendkohaga:** alates neljandast jagatakse see tundideks, minutiteks, sekunditeks, millisekunditeks ja nii edasi kuni attosekunditeni. See loeb reaalajas, nii arvutis kui ka telefonirakendustes.
- **Nalja osas aus:** Steam loeb ainult minuteid, programm loeb sealt edasi. Selle kell lõpeb nanosekunditega. Kolm astet selle all on puhas etendus ja säte ütleb seda.
- **(2.8.4) Pöördloendus paanideta:** aeg järgmise eesmärgini on nüüd kirjas nagu kogu mänguaeg, ühe lihtsa reana: 3 päeva · 21 h · 47 min · 49 s. Kogu ala on kompaktsem.
- **(2.8.4) Kaks eesmärki korraga:** järgmise eesmärgi kõrval käib teine pöördloendus kauge eesmärgini, 100 000 tunnini, kui te seda ei muuda (*Sätted → Kohakütt → Teine eesmärk selle kõrval, tundides*, 0 = väljas). Kitsas aknas on need kaks teineteise all.
- **(2.8.4) Kogusumma päevades:** kogu mänguaja all seisab „= kokku 730,4 päeva“. See on sama aeg ümber arvutatult, midagi pole vaja juurde liita. Soovi korral jagatakse see päevadeks, tundideks, minutiteks ja sekunditeks või lülitatakse välja (*Arvuta kogu mänguaeg selle all päevadeks*).
- **iPhone’i rakendus:** tunnid kokku näitavad kahte kümnendkohta ja jooksevad reaalajas, sama tasuliste mängude lülitiga.

## Hinnanguline aeg (ETA)

Programm õpib, kui kiiresti see päriselt töötab ja millal teie arvuti tavaliselt sees on. Lõpuaeg on päris kuupäev. Hoidke hiirt ETA kaardi kohal, et näha, kuidas see arvutati.

**Kogu ETA (kõik režiimid)** (1.0.7): riba ülevaate ülaosas ühendab tasuta paketid, saavutused ja mänguaja. Need käivad kõrvuti, nii et kokku loeb hetk, mil aeglaseim režiim – *pudelikael* – valmis saab, mitte summa. Lunastatud mängud avatakse enne ja idletakse pärast; saavutused ja mänguaeg jagavad Steami 32 kohta. Kui midagi ei käi, näitab see märgitud tasuta pakettide samme ette.
