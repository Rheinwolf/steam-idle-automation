# Tasuta paketid 🎁

Steam annab regulaarselt mänge, DLC-sid ja tööriistu tasuta ära („tasuta litsentsid“). Programm leiab need ja lisab teie kontole – nagu koguja, kes käib poe läbi ja võtab kaasa iga tasuta näidise.

## Sisselogimine

Lunastamine vajab Steami poe sisselogimist (küpsised `sessionid` + `steamLoginSecure`).

1. Vahekaart 🎁 → **🌐 Steami sisselogimine**. Avaneb väike brauseriaken (Edge/Chrome/Brave).
2. Logige sisse nagu tavaliselt (k.a Steam Guard). Aken sulgub ise.
3. Küpsised hoitakse failis `config.json`, igas süsteemis AES-256-GCM-iga krüptitult (alates 1.3.6; varem hoidis Windows neid mandaadihalduris), mitte kunagi avatekstina. *Remember me* uuendab neid taustal iga 24 tunni järel.
4. **Alates 1.2.7** elab sisselogimine üle ka värskendused ja taaskäivitused: kui programm käivitub küpsisteta, loeb see need taustal minibrauserist (sellel on oma Steami sisselogimine). Sisselogimisakna sulgemine loeb *tühistatuks*.
5. **Õigel ajal uuendatud:** kuni kolm tundi enne Steami sisselogimise aegumist toob programm taustal värske, tasuta pakette katkestamata. Selleks märkige sisse logides üks kord *Remember me*. Väike brauseriaken suletakse nüüd korralikult, nii et sisselogimine jääb päriselt alles. **Ootavad ainult tasuta paketid:** kui peate siiski uuesti sisse logima, käivad mänguaeg ja saavutused edasi. Pärast sisselogimist jätkavad tasuta paketid sama paketiga. Ükski teade ei hoia enam kogu programmi kinni. (2.0.0)

## Otsing ja filtrid

- Liigid: mängud, demod (vaikimisi väljas), DLC, tarkvara, heliribad, modid.
- Ainult saavutustega (sees), ainult kogumiskaartidega, otsingusõna.
- **Ainult kingitused** (`free_only_promos`): ainult ajaliselt piiratud -100% pakkumised, mitte tasuta mängitavad mängud.
- **Ainult soovinimekiri**, jäta eiratud rakendused vahele, jäta vahele see, mis teil juba on.
- Kleepige **SteamDB-st** SubID-de loend.

### Tasuta pakettide peen filter (1.5.1)

- **Filtreerige hinnangu, siltide ja keele järgi:** tasuta pakette saab kitsendada väikseima hinnangu (positiivsete arvustuste osa, väikseim arvustuste arv), soovitud ja soovimatute siltide ning keelte järgi, soovi korral ainult täieliku heliga. Oma arvustusteta DLC-de ja demode puhul loeb põhimängu hinnang. Midagi ei visata ära: leevendage filtrit ja nimetused on kohe tagasi.
- **Mängutestid on omaette liik:** vaikimisi välja lülitatud. Avatud mängutestidega liitutakse otse, suletuid küsitakse ainult siis, kui te seda lubate. Steami aktiveerimiste piirangu alla need ei lähe.
- **Lunastamine teeb pausi, kuni mängite:** kui käib mäng, mida programm ei käivitanud, ootab lunastamine ja jätkub, kui selle sulgete, soovi korral alles mõne lisaminuti pärast. Vaikimisi sees.
- **Pärast värskendamist:** kataloog küsib Steamilt üks kord kõigi nimetuste keeled (umbes 25 minutit taustal). Kõik valikud on failis `config.json` (`free_*`).

### Uued tasuta paketid otse Steamist (1.8.4)

- **Minutid järgmise otsingu asemel:** Steam peab avalikku loendit kõigest, mis tema poes muutub. Programm loeb seda nüüd iga viie minuti järel ja uus tasuta pakett läheb tasuta pakettide järjekorra algusesse, juba ootavate tuhandete ette. Seni ilmus see alles siis, kui kogu loend uuesti läbi otsiti.
- **Sisselogimiseta:** loendit loetakse anonüümselt, ilma teie konto, nime ja paroolita. Steami sisselogimist vajab ainult lunastamine, nagu varem.
- **Tasuta, aga veel ilmumata:** sellised paketid jäetakse meelde ja lisatakse, kui need ilmuvad. Mis programmi suletud olles vahele jäi, tehakse järgmisel käivitamisel tasa.
- **Ka Steami kataloog püsib värske:** sama loend nimetab iga mängu, DLC ja demo, mis just muutus. Kui Steami kataloog on sisse lülitatud, otsib programm need poest üles ja kirjutab vastused otse vahemällu: hind, allahindlus, ilmumiskuupäev, arvustused, uued nimetused. Tavaline kataloogi värskendamine jääb sisse selle jaoks, mida Steami loend enam ei kata.
- **Teie otsustate:** üheksa valikut tasuta pakettide uues kastis *Otse Steamist*: kui tihti, mis läheb ette, millest teatatakse, kas leiud lunastatakse kohe ka siis, kui tasuta paketid ei käi (vaikimisi välja lülitatud), ja kui kaua kõike meeles hoitakse.

### Iga mäng toob oma tasuta DLC-d kaasa (2.4.6)

- **Enne mäng, kohe selle järel DLC-d:** iga kord, kui mäng lisatakse, küsib programm Steamilt, millised selle DLC-d on tasuta, ja paneb need järgmisena järjekorda. Nii on põhimäng juba olemas ja „vajab põhimängu“ neil enam ette ei tule.
- **Mängud, mis teil juba on:** need käiakse läbi taustal ja uuesti 14 päeva pärast. Leitu on loendis koos saavutuste arvuga. Kõik, mis maksab raha, jäetakse kõrvale.
- **Tasuta, kuid ainult Steami kaudu:** mõnel tasuta DLC-l pole veebis paketti, nii et selle saab lisada ainult Steam ise. Loend hoiab need jaotises *Vahele jäetud*, paremklõps avab need Steamis ja soovi korral teeb programm seda ise.
- **Teie valik:** üheksa valikut uues kastis *Teie mängude tasuta DLC-d*: millised mängud, mis läheb ette, mida lisatakse ilma nuputa *Käivita*, teated ja kui sageli uuesti vaadatakse.

### „19 pole veel laaditud“, kuigi kõik oli olemas (2.4.7)

- **Õigesti loetud:** otsevoo paketid ja tasuta DLC-d olid loendis, kuid mitte laaditute arvus. Nii küsis leht pakette, mida ükski klõps laadida ei saanud. Nüüd loeb kõik, mis on loendis, ja midagi puudub ainult siis, kui otsing on tõesti pooleli.
- ***Laadi KÕIK* vastab:** kui pakette parasjagu lisati või programm ootas Steami, ei näidanud klõps sellel üldse midagi. Nüüd ütleb lühike teade tulemuse.

### Aken seisis, kuigi tegemist oli ainult taustal (2.5.3)

- **Tasuta paketid:** leht luges Steami pikka pakettide loendit ikka ja jälle akna enda sees. Nüüd toimub see taustal ja ainult siis, kui Steam on loendit muutnud.
- **Inventar ja statistika:** hinnad pärast tasusid arvutatakse üks kord hinna, mitte üks kord rea kohta. Statistika loetakse akna kõrval.
- **Ükski mäng ei lähe värskenduse ajal kaotsi:** kui Windows või mõni koristusprogramm oli ajutise kausta tühjendanud, ei saanud üksikuid mänge uuele versioonile üle anda. Nüüd luuakse kaust lihtsalt uuesti.
- **Logi nimetab süüdlast:** kui aken ei vasta üle 1,5 sekundi, märgib logi ka, millisel teisel programmi osal oli tegemist.

## Kontrollid enne lunastamist (0.6.2)

Programm küsib Steamilt, mis teil juba on, mis on teie soovinimekirjas ja eiramisloendis, ning jätab vahele paketid, mille Steam nagunii tagasi lükkaks (põhimänguta DLC, poeleht puudub). See säästab aega ja aktiveerimisi.

**DLC, heliribad ja modid (0.9.2):** põhimäng tuleb Steami poe andmetest või kogukonna modide puhul poelehelt. Ilma põhimänguta lükkab Steam sellise paketi tagasi tühja HTTP 500-ga; programm kontrollib siis poodi, jätab paketi lõplikult vahele (*vajab põhimängu …*) ega loe seda puhkeaja märgiks.

**Kataloogist** (1.2.0): kui *kogu Steami kataloogi hoidmine vahemälus* on sees, tulevad põhimäng ja kontroll „tasuline/tasuta“ kõigepealt kataloogist ning loendisse lisatakse kataloogi tasuta rakendused, mida teil veel pole (0 € paketiga, tasuta mängitavad).

**Tasuta paketid: tasuta põhimängud, tasulised mängud, uuesti proovimise nupp (0.9.3):**

- **Tasuta põhimäng enne:** kui DLC vajab põhimängu, mis on ise tasuta (tasuta mängitav või -100% kingitus), lisab programm enne põhimängu ja siis DLC, mitte ei jäta DLC-d igaveseks vahele. Mõnda tasuta mängitavat mängu (nt *Simutrans*) saab lisada ainult Steami kliendis – siis ütleb DLC seda ja paremklõps › *Lisa põhimäng Steamis (klient)* avab Steami installiakna (lihtsalt sulgege see, mäng jääb teie teeki).
- **Vahele jäetud tulevad ise tagasi:** põhimängu ootavad DLC-d lähevad tagasi loendisse *Tegemata*, niipea kui põhimäng on teil olemas.
- **Tasulisi mänge enam ei proovita:** Steami tasuta otsing loetleb ka tasuta nädalavahetusel või prooviajal olevaid mänge (nt *Battlefield 6* hinnaga 17,49 €). Need jäetakse nüüd vahele põhjusega *Maksab raha*, enne kui programm litsentsi üldse otsib.
- **Uuesti proovimise nupp parandatud:** *Proovi vahele jäetuid uuesti ▾* avab menüü: kõik vahele jäetud paketid (peale juba olemasolevate ja käsitsi vahele jäetute) või üks vahelejätmise liik, igaüks oma arvuga. Varem võttis see tagasi ainult tagasi lükatud pakette, nii et see näis mitte midagi tegevat. Põhjusega „Maksab raha“ vahele jäetuid kontrollitakse nädala pärast uuesti.

**Kaitstud saavutuste uuesti proovimine, päris uuesti laadimine tasuta pakettides, rea esiletõst (0.9.4):**

- **🔄 Laadi uuesti alustab tõesti nullist:** lühike dialoog küsib, mida pühkida: otsingu vahemälu (loend, koguarv, saavutuste arvud), rakenduse üksikasjade vahemälu (hinnad, põhimängud), automaatsed vahelejätmised (maksab raha, põhimäng puudub, tasuta paketti pole …) ja soovi korral teie enda käsitsi vahelejätmised. Valik jäetakse meelde. Juba lisatud nimetused jäävad alati. Loendurid algavad 0-st ja kasvavad uuesti, kuni kogu pood läbi otsitakse. *⚡ Laadi KÕIK* seevastu hoiab kõik alles ja ainult jätkab sealt, kus viimane otsing pooleli jäi.
- **Rea esiletõst kaob:** klõps mis tahes kohas väljaspool loendit (selle kohal, nupul, teises loendis) või loendi tühjal osal eemaldab nüüd esile tõstetud rea. Kirje valimine paremklõpsu menüüst hoiab selle alles.

**Loendurid otsingu ajal, aknad õigel monitoril (0.9.7):**

- **Loendurid, kuni otsing käib:** *Laaditud / kokku* näitab Steami koguarvu märgiga *~*, kuni kõik lehed on laaditud (Steam ainult hindab seda), ja *tegemata* loeb ainult juba laaditud nimetusi – sama arv nagu vahekaardil *Tegemata*, nt *tegemata 10 530 · ~13 104 pole veel laaditud*. Varem loeti ka laadimata nimetused tegemata hulka (23 634, mitte 10 530). Edenemisrida on *Laaditud: 11 600 / ~24 704*.
- **Aknad avanevad õigel monitoril:** lisaaknad (uuesti laadimise dialoog, ajalugu, litsentside koristamine …) ja teatekastid avanevad programmi akna kohal keskel, samal monitoril. Varem pani Windows need põhimonitoril üles vasakule – kui programm oli teisel monitoril täisekraanis, nägi see välja nagu krahh.

**Selge põhjus teate „no free SubID“ asemel (0.9.8):**

- **Selged põhjused teate „no free SubID“ asemel:** kui poeleht ei paku midagi lisada, ütleb loend nüüd, miks: *maksab raha (17,49€, -75%)* mängudel, mis on ainult soodushinnaga või tasuta nädalavahetusel, *varajane juurdepääs ostuvõimaluseta – uutele mängijatele enam ei müüda*, *müügilt eemaldatud*, *veel ilmumata (peagi tulekul)*, *tasuta mängitav ainult Steami kliendi kaudu* või *poelehel pole ostuvõimalust – eemaldatud või teie piirkonnas ei müüda*. Tasulised mängud lähevad rühma *maksab raha* ja neid kontrollitakse nädala pärast uuesti.
- Varem vahele jäetud kirjed hoiavad oma vana teksti, kuni proovite vahelejäetuid uuesti.

**Varajane juurdepääs, suletud mängutestid, piirangu üle otsustab Steam (1.0.0):**

- **Varajane juurdepääs tuntakse nüüd ära:** 0.9.8 kirjutas Idle Medieval Taverni kohta ikka, et tasuta SubID-d pole. Põhjus: igal Steami poelehel on stiilireegel, mis mainib ostukasti, isegi kui lehel ostukasti üldse pole, ja kontroll pidas seda ostukastiks. Nüüd loeb ainult päris ostukast, nii et loend ütleb *Varajane juurdepääs ilma ostuvõimaluseta – uutele mängijatele enam ei müüda*. Kui `/api/appdetails` ei tea rakendusest midagi (müügilt eemaldatud mängud), loetakse ka poelehte ennast, mitte ei öelda, et teie konto jaoks poelehte pole.
- **Suletud mängutestid:** Gridironi, NightSpawni ja sarnaste lehed pakuvad ainult nuppu *Request access* – loend ütleb nüüd *suletud mängutest – ainult poelehe nupu „Request access“ kaudu*.
- **Piirangu üle otsustab Steam, mitte meie loendur:** oma loendur (umbes 30 iga 90 minuti kohta) ainult oletab Steami piirangut; käsitsi lisamised ja teine rakendus võivad selle ette ajada (see näitas 32/30, kuigi käsitsi lisamine veel töötas). Kui see ütleb, et on täis, proovitakse järgmist paketti ikkagi: kui Steam selle vastu võtab, otsustab sealtpeale Steam, kuni see ise piirangust teatab; alles siis algab puhkeaeg.

**Lunastamise järjekord = loendi järjekord (1.0.3):**

- **Nähtav ülaosa võetakse enne:** kui poeotsing algas uusimatest ja loend oli järjestatud saavutuste järgi, võeti uusimad nimetused (sageli teadmata saavutuste arvuga, seega kaugel loendi all), samal ajal kui loendi ülaosa ei liikunud kunagi. Nüüd võetakse pakette täpselt loendis näidatud järjekorras: kõige ülemist kontrollitakse, see lisatakse ja lahkub loendist *Tegemata*, siis liigub järgmine üles.

**Sisselogimisleht sisselogituna = aktiveerimiste piirang (1.0.5):**

- **Enam pole valet teadet „seanss aegunud“:** pärast umbes 30 lunastamist mõne minuti jooksul vastas Steam järgmistele, saates need oma sisselogimislehele – kuigi sisselogimine ise oli korras (kontroll ütles iga kord *sisse logitud*). Rakendus pidas seda aegunud seansiks, uuendas seda ikka ja jälle ning küsis lõpuks uusi küpsiseid. Nüüd kontrollib see sisselogimist: sisse logitud, aga saadetud sisselogimislehele = Steami aktiveerimiste piirang, nii et algab tavaline puhkeaeg ja seanss jäetakse rahule.

## Steami piirang

Steam lubab umbes **30 aktiveerimist 90 minuti kohta** (liikuv aken). Programm loeb neid ise (`free_window_limit` / `free_window_minutes`, seatav) ja ootab puhkeaja lõpuni (vaikimisi 91 minutit), selle asemel et Steami kallal taguda.

## Vead lahti seletatud

Iga Steami vastus (kõik 84 ostutulemuse koodi) kuvatakse selges keeles ja rühmiti (piirang, juba olemas, piirkonnalukk, …). **HTTP 403 kehtiva sisselogimisega** = see pakett on blokeeritud, see jäetakse vahele. Kui paketist keeldutakse, otsustavad juhuslikud muud paketid (`free_random_checks`, vaikimisi 2): kui üks läheb läbi, jäetakse tagasi lükatud pakett vahele, muidu teeb programm pausi. Käsitsi: paremklõps › *Jäta vahele* / *Proovi uuesti*.

**Internetti pole (0.8.9):** kui Steamiga ei saa üldse ühendust, ei loeta seda keeldumiseks. Programm näitab *internetti pole*, ootab, kuni ühendus on tagasi, ja proovib siis sama paketti uuesti. Katkestused ei käivita seega kunagi puhkeaega ega automaatset vahelejätmist.

## Ainult lunastamine (alates 1.0.5)

*Käivita* ainult lunastab pakette. Kui lõputu kordus (`pipeline_loop`) on sees, tuuakse järgmised paketid pärast puhkeaega automaatselt. Saavutused ja mänguaeg käivitatakse eraldi oma vahekaartidel; varasem automaatne ahel (teegi laadimine → saavutused → mänguaeg) eemaldati versioonis 1.0.5.

## Valvur (0.6.9)

Kontrollib iga N tunni järel uusi kingitusi (`free_watch_hours`, 0 = väljas) ja lunastab need (või ainult teatab neist).

## Korista tasuta litsentsid (0.7.0)

Loetleb teie konto tasuta litsentsid koos liigi (mäng, demo, DLC, tarkvara) ja saavutustega. Eemaldage need, mida te ei taha (nt kõik demod). Vaikimisi on **saavutustega mängud kaitstud**.

**Miks näitasid tasuta paketid äkki ~24 700 asemel ~29 000 kirjet?** Kuni versioonini 1.4.4 lisas kogu Steami kataloog umbes 4600 välja kuulutatud, aga ilmumata mängu (*Peagi tulekul*), mida Steam tasutaks nimetab. Demosid ei lisatud. Alates 1.4.5 jäävad need vahemällu ja ilmuvad loendisse alles pärast ilmumist.

## Teiste poodide tasuta mängud (2.6.4)

Vaatab, mida Epic, GOG ja Prime Gaming parajasti kingivad, ja annab teada. Nendes poodides sisselogimist pole vaja ja teie eest ei lunastata midagi: nupp avab poelehe, ülejäänu on teie teha. Prime vajab tasulist Amazon Prime'i liikmesust ja Amazon lõpukuupäeva ei ütle.

- **Üks loend kolmele poele:** *Tasuta paketid → Epic, GOG, Prime* näitab, mida Epic, GOG ja Prime Gaming praegu ära kingivad, mis ajani ja mis on välja kuulutatud. Üks klõps avab poelehe.
- **Teatab õigel ajal:** uutest tasuta mängudest teatatakse arvutis, telefonis ja soovi korral Discordis ja mujal. Jaotises „Täpsemalt“ saate lisada meeldetuletuse enne lõppu ja väljakuulutatud mängud. Mille maha märgite, seda enam kunagi ei mainita.
- **Pole sisselogimist ega lunastamist:** rakendus loeb ainult poodide avalikke lehti. Mängu toomine jääb teie tööks; mõelge sellest kui sõbrast, kes hõikab „tasuta pitsa“, aga ei kanna seda teile koju.
- **Prime’i osas aus:** Amazon nimetab ainult päeva, mil mäng algab, mitte kunagi lõppu, seepärast ütleb loend „lõppu pole öeldud“. Prime’i mängud vajavad tasulist Amazon Prime’i liikmesust.
