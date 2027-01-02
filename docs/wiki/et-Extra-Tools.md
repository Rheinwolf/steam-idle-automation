# Lisatööriistad

Peale idlemise on programmil kaasas väike tööriistakast. Enamik sellest on jaotises **⚙ Sätted** või vahekaardil **🎁 Tasuta paketid**.

## 🃏 Kogumiskaardid (0.7.1)
Idleb mänge, kust kaarte veel langeb, ja vaatab teie märkide lehte iga 20 minuti järel (`cards_check_minutes`). Vaikimisi 4 mängu korraga (`cards_parallel`). Vajab tasuta pakettide sisselogimist.

1.6.1: **Koguge kaarte omas järjekorras:** seitse järjekorda (vähim kaardilangusi, vähim mängitud, juhuslik …) ja valikuline soojendus, mis laseb enne palju mänge kõrvuti käia, kuni nende kaardid langeda saavad.

### Kõik kogumata kogumiskaardid ühe hooga, teatega, kui kaart on kohal (3.0.4)

- **Üksteise järel:** nupp „Kogumiskaardid“ mänguaja loendi kõrval käib läbi kõik mängud, millel on veel kaarte. Alla 3-tunnised mängud soojenevad enne koos, siis käib igaüks üksi kuni viimase kaardini, suletakse ja algab järgmine. Mitme mänguga korraga ei anna Steam peaaegu ühtegi kaarti.
- **Näete, millal kaart on kohal:** iga mäng näitab, mitu kaarti on jäänud ja umbes millal tuleb järgmine. Loend hoiab alles, mis on saabunud, nime ja kellaajaga, ja telefon saab teate: iga kaardi kohta, iga lõpetatud mängu kohta, ainult lõpus või mitte kunagi. Telefonirakenduses on selle jaoks leht, mis kogumist ka käivitab ja peatab.
- **Mänguaeg ja saavutused ootavad seniks** ja jätkavad siis ise, nii et selle ajaga need tunde ei kogu. Kui te seda ei soovi, lülitage „Peata seniks Mänguaeg ja Saavutused“ välja; kaardid tulevad siis aeglasemalt.
- **Teie enda arvud jäävad:** kui olete varem mängude arvu või soojendust muutnud, on valitud „Minu enda arvud“. Kõik teised saavad nelja korraga käiva mängu asemel „Ühe hooga (soovitatav)“.

### Kaardivalvur (3.3.1)

- Uus mäng toob sageli kaasa kogumiskaarte, mida keegi ei kogu enne, kui keegi vajutab käivitamist. Kaardivalvur loeb iga paari tunni tagant teie märkide lehte ja alustab kogumist ise. See vajab veebi sisselogimist (sessionid ja steamLoginSecure). Kui peatate selle käsitsi, jäävad need mängud rahule, kuni kaarte juurde tuleb.
- **Väljas, kuni te seda tahate:** valige, kui tihti see vaatab, kas see kogub või ainult teatab, kas arvesse lähevad kõik kogumata kaardid või ainult uued, mitu peab ootel olema ja kas käiv mänguaeg on eesõigusega.
- Kaardid nõuavad üle kahe tunni mänguaega ja sellega lõpeb õigus raha tagasi saada. Kui tagastuskaitse on sees, siis valvur ootab; käsitsi käivitades võetakse alati kõik mängud.
- **Ka Androidis ja iPhone’is:** kogumiskaartide leht ütleb, millal arvuti viimati vaatas, millal see uuesti vaatab ja miks see ootab. Ka kõik sätted on seal.

## 🛒 Inventar ja turg (1.6.1)
- **Inventar ja turg** (kogumiskaartide kõrval): kõik teie Steami esemed koos odavaima pakkumise, pärast Steami tasusid saadava summa ja kalliskivide väärtusega ning sellega, kas rohkem toob müük või kalliskivid. Märgid näitavad, millised kaardid puuduvad ja mis need maksavad. Teie enda pakkumisi võrreldakse odavaimaga.
- **Puuduvad kaardid vahetusboti juures:** märkide loend näitab, millised puuduvad kaardid on SteamCardExchange’i botil laos. Avage komplekt ja iga puuduva kaardi juures on laoseis ja hind krediitides. Seda ainult näidatakse ja lingitakse, rakendus ei saada kunagi vahetuspakkumist. Üks päring katab kõik mängud ja seda hoitakse 6 tundi. See käib ainult siis, kui te küsite, sisselogimise ja kontoandmeteta. Filter, piirid ja automaatne vaatamine on seatavad (`market_trade_*`). (1.9.1)
- **Müük ainult teie jah-sõnaga:** see on väljas, kuni te selle lubate. Siis näete täpset loendit hindadega ja kinnitate selle ning Steam küsib veel korra oma telefonirakenduses. Igast esemest jääb üks koopia ja kõik läikivad kaardid, kalleid esemeid pakutakse ainult ükshaaval, kehtib päevane piir ja müüki, mille vastus kaotsi läks, ei korrata kunagi.
- **Seatav:** hinnareegel, madalaim hind, pausid, piirid ja muu (`market_*`, `cards_order`, `cards_warmup_*` failis `config.json`). Proovitud näidisandmetega, veel mitte päris müügiga Steamis.

### Rohkem kaartidele ja turule (1.8.9)
- **Kõrgeim ostupakkumine:** inventar näitab, mida keegi eseme eest just praegu maksaks. *Müü ostupakkumistele* müüb kohe selle hinnaga, kuid ainult alates teie määratud osast odavaimast pakkumisest (vaikimisi 70%).
- **Uued hinnad teie enda pakkumistele:** programm arvutab teie hinnareegli järgi uued hinnad ja näitab vana ja uut kõrvuti. Muudetakse ainult seda, mille kinnitate. Määrate, kui palju hind langeda tohib ning millisest vanusest ja vahest alates seda puudutatakse.
- **Kaardipakid:** uus vahekaart näitab, milliste mängude jaoks saate pakke valmistada, mitu kalliskivi need maksavad ja kas see tasub ära. Valmistage ja avage pakke kohe seal, pärast eelvaadet ja teie jah-sõna. Kuna kumbagi ei saa tagasi võtta, on mõlemad väljas, kuni te need lubate.
- **Proovitud ainult näidisandmetega:** midagi sellest pole veel päris Steami kontol proovitud. Alustage ühe odava esemega.
- **„Pole sisse logitud“, kuigi olete:** Steam annab oma kogukonna lehtede jaoks omaette sisselogimise. Programm toob selle nüüd oma sisselogimisakna kaudu ise; varem saatis see poe sisselogimise, millest Steam seal keeldub. Kaartide kogumisel ja tasuta soodusmüügiesemete loendamisel sündmuste abilises oli sama põhjus. Kui programmil pole veel salvestatud sisselogimisakent, logige veel üks kord sisse.

### Inventar omaette lehena (1.9.3)
- **Kõik ühes loendis:** põhiakna uus leht *Inventar* näitab kõiki teie Steami inventare koos: kaarte, taustu, emotikone, kaardipakke ja teie mängude esemeid. Igaühel väärtus pärast Steami tasusid, loendina või mängude kaupa kokku võetuna, filtritega mängu, liigi, oleku ja hinna järgi.
- **Tehke plats puhtaks:** *Müü kõik näidatud* pakub müüki kõik, mis filtrist järele jääb. Enne seda näete iga eset, tükkide arvu ja mida pärast tasusid saate; ilma teie jah-sõnata ei müüda midagi. Olenevalt kontost tahab Steam siis, et iga pakkumine tema telefonirakenduses kinnitataks. Programm ütleb seda teile, kuid ei saa seda teie eest teha.
- **Lemmikud on kaitstud:** *Kaitse / vabasta* hoiab ära, et ese müüakse, kalliskivideks tehakse või avatakse. *Ära müü kunagi selle mängu esemeid* jätab välja terve mängu. Teie määratud hinnast (vaikimisi 2) kallimaid esemeid pakutakse ainult ükshaaval.
- **Omad reeglid:** madalaim hind, koopiad, mis jäävad, liigid, päevased piirid, pausid, veerud ja topeltklõps määratakse otse lehel. Turu aken hoiab oma ettevaatlikumad reeglid. Loendi saab salvestada CSV-failina.
- **Proovitud ainult näidisandmetega:** midagi sellest pole veel päris Steami kontol proovitud. Alustage ühe odava esemega.

### Kogu turu hinnaajalugu (2.4.4)
- **„Kogu turu hinnaajalugu“ (vaikimisi väljas):** laadib, mida iga umbes 460 000 esemest on maksnud selle algusest saadik: enne teie enda esemed, aeglaselt ja ilma teie sisselogimiseta. Selleks kulub umbes kuus kuni seitse nädalat tööaega ja umbes pool gigabaiti; programm arvutab mõlemad enne algust välja. See jätkub pärast iga taaskäivitust, seda saab peatada ja see ootab, kuni teie inventar või turuloend laadib. Ulatus, järjekord, ajavahemik, tempo ja suurus on valikud.
- **„Kui sageli värskendada“:** teie enda esemetel (iga päev) ja kogu turul (iga 7 päeva järel, varem 30) on nüüd kummalgi oma vahe, igapäevasest iga-aastaseni või ainult käsitsi. Enne kui kogu turgu iga päev laaditakse, hoiatab programm teid arvudega: umbes 14 GB allalaadimist kuus.
- **Üks kord laaditud, edasi tasuta:** pärast seda lisab iga turuloendi värskendus uue hinna. Turu vaates on 30 päeva veerg ja graafik avaneb ilma Steamilt uuesti küsimata.

### Vahetage üleliigseid kogumiskaarte sõpradega (2.6.5)
- **„Kaardivahetused“ inventaris:** rakendus võrdleb teie üleliigseid kaarte sõprade avalike inventaridega ja loetleb vahetused üks ühe vastu, alati sama mäng ja sama liik. Teisi inimesi saate lisada nende vahetuslingiga.
- **See ainult vaatab:** rakendus ei saada, võta vastu ega kinnita kunagi pakkumist. See näitab täpset loendit ja avab brauseris Steami vahetuslehe; pakkumise panete kokku, saadate ja kinnitate ise. Vestluse jaoks on sõnum kopeerimiseks valmis.
- **„Vaheta kaarte“ sätetes:** mida kumbki teist tohib saada, mitu koopiat jääb, läikivad kaardid, valmis märgid, hinnapiir, vahele jäetavad mängud ja paus kahe inventari vahel. Kitsas aknas näitab inventar nüüd äralõigatud vahekaartide asemel loendit.

### Jälgimisloend hinnaalarmiga Steami turule (2.6.1)
- **„Jälgimisloend“ inventaris:** pange esemeid sinna paremklõpsuga, oma inventarist või kogu turult või turulehe lingiga. Igaühele valite madalaima ja kõrgeima soovihinna, tõusu või languse protsentides, ajavahemiku ja oma kontrollivahe.
- **See ainult teatab:** alarm ei osta ega müü kunagi midagi ja küsib Steamilt ilma teie sisselogimiseta. See heliseb üks kord, on uuesti valmis, kui hind on tagasi läinud, ja jõuab arvutisse ja telefoni. Vaiksel ajal ootab see, kuni see läbi on.
- **„Hinnaalarm“ sätetes:** kui sageli see kontrollib, milline hind loeb, mitu kontrolli järjest on vaja, meeldetuletused, vaikne aeg ja paus kahe küsimuse vahel. Suure koormuse korral aeglustab see ise.

### Inventar mäletab kõike (2.3.8)
- **Sisu ja hinnad jäävad:** inventari leht avaneb kohe sellega, mida see viimati teadis, isegi võrguühenduseta või sisselogimata. Vanad hinnad muutuvad kadumise asemel halliks. Vana hinnaga ei müüda kunagi midagi; enne küsitakse Steamilt uuesti.
- **„Hinnaajalugu“:** paremklõpsake eset, et näha selle graafikut müüdud tükkidega, 30 päeva suundumuse veergu ja CSV-eksporti. „Väärtus ajas“ näitab, mis teie inventar päev-päevalt väärt oli.
- **„Kogu turg“ (vaikimisi väljas):** paneb umbes 460 000 eset koos hinna ja pakkumistega vahemällu ja muudab need otsitavaks. See küsib aeglaselt ja ilma teie sisselogimiseta, jätab oma koha meelde ja seda saab peatada. Kõik piirid on valikud.

### Inventari päevaraamat (2.4.0)
- **Igal esemel on ajalugu (vaikimisi väljas):** kui see on sisse lülitatud, märgib iga inventari lugemine kuupäeva ja kellaajaga, mis on uus, kadunud, rohkem, vähem, kallim või odavam. Mäng, mille inventari Steam välja ei anna, ei loe kadunuks. Aega enne sisselülitamist tagantjärele täita ei saa.
- **„Ajalugu“:** uus vaade loetleb kõik muudatused; „Mis ühel päeval olemas oli“ näitab, mis teil mis tahes päeval oli ja mis see siis väärt oli. Paremklõpsake eset ja valige „Arv ja hind ajas“, et näha selle graafikut, loendit ja CSV-eksporti.
- **Teie valite, kui kaua:** 3, 7, 14 või 30 päeva, 3 või 6 kuud, 1 aasta, kõik või teie enda päevade arv; kõigi esemete või ühe jaoks. Lühem aeg küsib enne, kui vanemad kirjed kustutatakse. Inventari saab lasta iga 24 tunni järel ise lugeda, nii et ükski päev ei jää vahele.
- **Hindade ja väärtuse graafikud** pakuvad nüüd ka 3, 7 ja 14 päeva ning 6 kuud.

### Müüge kogu inventar omas tempos (3.2.5)

- **Kiiruse määrate teie:** enne müügi algust küsib eelvaade, kui tihti ese müüki pannakse: iga 5, 10, 15, 30 või 60 sekundi järel või suvaline arv 2 sekundist 1 tunnini (vaikimisi 10). See näitab kohe, kui kaua kõigeks kulub ja millal see valmis on.
- **Et Steam Guard jõuaks järele:** soovi korral tehke teatud arvu esemete järel pikem paus, oodake, kuni liiga palju pakkumisi on veel kinnitamata, ja valige järjekord (nagu loendis, kalleimad või odavaimad enne, mängude kaupa). Kinnitamine jääb teile, Steami rakenduses.
- **Paus millal tahes:** riba näitab, mis on müüki pandud, millal järgneb järgmine ese ja kui kaua see veel kestab. Saate keset tööd pausi teha, jätkata, peatada või kiirust muuta. Mis on juba müüki pandud, jääb müüki.
- **Android ja iPhone:** arvuti müümise ajal näitab avaleht sama koos pausi, peatamise ja kiirusega. Telefon ei alusta kunagi müüki ega kinnita seda.

## 🧩 Puuduvate kaartide ostmine (3.2.7)
Arvutab välja, mitu tükki igast kaardist teil valitud märgitasemeni veel vaja on, ja avab Steami lehe, kus õiged arvud on juba sees. Nuppu vajutate seal ise; programm ei osta kunagi midagi.

- **Igast kaardist õige arv:** 5. taseme märgi jaoks on igast vaja viit. Kui teil on 10 kaardist 5, saate viis igast puuduvast ja neli igast, mis teil juba on. Liigsed koopiad ja tasemed, mis teie märgil juba on, arvatakse maha.
- **Üks komplekt või palju korraga:** valige komplektid käsitsi või võtke soovitus, näiteks ainult alustatud komplektid, ainult teatud tundide arvuga mängud, ainult nii mitu komplekti või ainult eelarve piires. Ühe väga kalli kaardiga komplektid saab välja jätta.
- Kontrollige Steamis hindu ja vajutage seal nuppu. Steam esitab ostutellimused ja vajab selleks piisavalt raha teie Steami rahakotis. Ostetud kaarte ei saa nädal aega müüa ega vahetada. Veel avatud ostutellimusi siin ei arvestata.
- **Kust selle leiab:** nupp „Osta puuduvad kaardid“ inventaris, tasuta tööriistade seas ja aknas *Inventar, märgid ja turg*. „Steamis ostukorvi“ avab Steami lehe, kus kõik on juba täidetud; kui see ühele lehele ei mahu, järgnevad lehed üksteise järel.
- **Ka Androidis ja iPhone’is:** „Osta puuduvad kaardid“ statistikas ja kogumiskaartide lehel. Arvuti teeb arvutused, telefon avab Steami lehe oma brauseris, kus peate olema sisse logitud.
- **Kõik, mitte ainult esimesed kümme:** arvuti loeb nüüd kõigi sobivate komplektide hinnad vähehaaval, olenemata sellest, kas telefon on avatud. See küsib Steami jaoks piisavalt aeglaselt, nii et pikk loend võtab mõne tunni, ja pärast taaskäivitamist jätkab see sealt, kus pooleli jäi. (3.9.8)
- **Vana hind jääb nähtavale, koos kuupäevaga:** varem kadus see kuue tunni pärast ja tuli tagasi kui „hind teadmata“. Ostukorvi ei täideta endiselt kunagi vanade hindadega; arvuti küsib enne Steamilt uuesti. (3.9.8)
- **Näete, kui kaugel see on:** arvuti ja telefon näitavad näiteks „120 / 507“ ja ütlevad, miks mõni hind veel puudub. (3.9.8)
- **Lõpetage, mida alustasite:** loend näitab nüüd ainult seda, mis iga komplekti järgmisest märgist veel puudu on, nii et 22 kaardist komplekti kohta saab peotäis. Arvestus kuni valitud märgi tasemeni on ühe puudutuse kaugusel. (4.0.1)
- **Järjestage omamoodi:** vähim puuduvaid kaarte, odavaim, enim mängitud või nime järgi, nüüd ka telefonis. (4.0.1)
- **Mida see annab:** leht ütleb, mitu märki ja umbes kui palju raha järgmine Steami tase nõuab ning mitu XP-d annavad kõik pooleli komplektid kokku. Täis komplektid ja kaardid, mis veel tasuta langevad, loetakse eraldi. (4.0.1)

## 🏅 Teie Steami tase ja odavaim tee üles (3.3.5)

- **Kus te olete:** aken „Steami tase“ tasuta pakettide vahekaardil näitab teie taset, teie XP-d ja seda, kui palju on puudu. See ütleb ka, kust teie XP tuleb ja mida kõrgem tase annab: rohkem kohti sõprade loendis, uue vitriini iga kümne taseme järel ja kaardipakke sagedamini.
- **Odavaim tee ülespoole:** valige järgmine tase, järgmine täiskümme või oma tase. Programm valib märgid, mille puuduvad kaardid maksavad kõige vähem, paneb ette need, mille saate juba olemasolevate kaartidega tasuta teha, ja liidab hinna kokku.
- **Teie reeglid:** hinnapiir ühele märgitasemele ja üks kõigele kokku, kui kõrgele märk minna tohib, läikivate kaartidega või ilma. Mängud, millest teile veel kaarte langeb, jäävad välja, kui te neid sisse ei soovi.
- **Midagi ei osteta iseenesest:** avaneb Steami enda leht puuduvate kaartidega ja nuppu vajutate seal teie. Enne järgmist ostu loetakse see komplekt uuesti, et midagi kaks korda ei ostetaks.
- **Ka Androidis ja iPhone’is:** leht „Steami tase“ teegis näitab taset, eesmärki ja loendit. Telefonid, mis tohivad arvutit juhtida, saavad lasta Steamilt uuesti küsida ja odavamaid komplekte otsida. Arvutis valite, millised telefonid seda näevad.
- See vajab teie Steami Web API võtit ja avalikku profiili ning kaartidega tee jaoks teie sisselogimist Steami veebisaidil. Soovi korral vaatab programm regulaarselt ja teatab igast uuest tasemest; see on väljas, kuni te selle sisse lülitate.
- **Enam pole sõnatult tühja loendit (3.7.5):** kui tee järgmise tasemeni ei paku midagi, ütlevad arvutirakendus ja telefonirakendus nüüd, miks ja mis aitab, näiteks sest teie märgid on valmis või mängudest langeb veel tasuta kaarte. Kui Steam lehe jälle ümber ehitab, ütlevad need ka seda.

## 🩺 Steami kontroll märkab, kui Steam midagi muudab (3.3.7)

- **Mida see teeb:** mõnikord ehitab Steam oma lehed sõnagi lausumata ümber ja siis jääb mõni loend selles programmis tühjaks. Aken „Steami kontroll“ tasuta pakettide vahekaardil esitab Steamile 26 küsimust, mida programm muidu samuti esitab, ja näitab igaühe kohta, kas vastus on ootuspärane ja kellel seda vaja on.
- **See ütleb, mis tegelikult viga on:** kas Steam on midagi muutnud, kas teie sisselogimine on aegunud, kas teie Web API võtit ei võeta vastu, kas teie profiil on privaatne või on Steam hetkel maas? Igal real on selgitus lihtsate sõnadega ja see, mida teha saate.
- **Aruanne kopeerimiseks:** üks nupp kopeerib tulemuse tekstina, et parandus saaks alata õigest kohast. Selles pole võtit, kontonime ega midagi teie vastustest.
- **Soovi korral iseenesest:** programm vaatab regulaarselt ja ütleb teile, kui Steam vastab teisiti, ja uuesti, kui see jälle töötab. Endast annab see märku alles siis, kui teine vaatamine leiab sama, nii et lühike luksumine jääb vaikseks. See on väljas, kuni te selle sisse lülitate.
- **Ka Androidis ja iPhone’is:** leht „Steami kontroll“ teegis näitab iga rida, tähelepanu vajavad enne. Telefonid, mis tohivad arvutit juhtida, saavad kontrolli käivitada. Arvutis valite, millised telefonid seda näevad.
- See ainult loeb: midagi ei osteta, müüda ega muudeta. Küsimused, mis vajavad teie võtit või sisselogimist, jäävad välja, kui seda pole, ja igaühelt saate linnukese ära võtta.

## 💖 Soovinimekiri ja pakkumiste alarm (0.7.5)
*Soovinimekiri …* tasuta pakettide vahekaardil: teie soovinimekiri tänaste hindade, allahindluste ja soodusmüügi lõpuga. **Pakkumiste alarm** kontrollib iga N tunni järel (`wishlist_check_hours`) ja kirjutab logirea, kui mäng jõuab teie väikseima allahindluse (`wishlist_min_discount`, vaikimisi 50%) või hinnapiirini (`wishlist_max_price`). Igast hinnast teatatakse üks kord.

### Soovihinnad teie soovinimekirjale (3.3.3)

- **Öelge oma hind:** iga mäng teie soovinimekirjas võib saada oma hinna, väikseima allahindluse või „ainult oma madalaima hinnaga“. Kui see täitub, saate teada. Kõik teised mängud järgivad teie üldisi reegleid ja üksikud mängud saab vaigistada.
- **Kas see on päriselt odav?** Loend näitab tänase hinna kõrval madalaimat hinda. Teie enda tasuta IsThereAnyDeali võtmega on see madalaim hind, mida Steam on kunagi küsinud; ilma selleta kasutab programm hindu, mida on ise näinud.
- **Üks kord ja õigel ajal:** teade arvutis, telefonis ja soovi korral Discordis ja mujal, igast pakkumisest üks kord. Kui tahate, saate ka meeldetuletuse mõni tund enne pakkumise lõppu. Seni oli ainult rida logis. Programm ei osta kunagi midagi.
- **Ka Androidis ja iPhone’is:** leht „Soovinimekiri ja pakkumiste alarm“ teegis näitab hindu, madalaimaid hindu ja pakkumise lõppu, otsingu ja filtritega. Telefonid, mis tohivad arvutit juhtida, saavad seal soovihindu määrata. Arvutis valite, millised telefonid loendit näevad, ja telefon ei hoia midagi.

## 📅 Ilmumiskalender (2.8.1)
Näitab, millal teie Steami soovinimekirja mängud ilmuvad, ja annab enne teada. Mõne mängu puhul nimetab Steam täpse päeva, mõne puhul ainult kuu, kvartali või aasta; need on kuu all, sest kalender ei mõtle kunagi päeva välja. Sisselogimist pole vaja, aga soovinimekiri peab olema avalik või Web API võti sisestatud.

- **Teie soovinimekiri kalendrina:** *Tasuta paketid → Ilmumiskalender* näitab iga mängu päeval, mil see ilmub, koos pildiga, kuude kaupa või loendina koos pöördloendusega. Üks klõps avab poelehe.
- **Teatab õigel ajal:** saate teate päev varem, kui mäng on väljas, kui kuupäev teatavaks tehakse ja kui seda nihutatakse. Arvutis, telefonis ja soovi korral Discordis ja mujal. Üksikud mängud saab vaigistada.
- **Ei mõtle kunagi päeva välja:** kui Steam nimetab ainult kuu, kvartali või aasta, seisab mäng kuu all, mitte väljamõeldud päeval.
- **Võtke kaasa:** kõik täpsed päevad saab salvestada kalendrifailina Google’i kalendri, Outlooki või telefoni jaoks. Sisselogimist pole vaja, kuid soovinimekiri peab olema avalik või Web API võti sisestatud.

## 📰 Teie mängude uudised (3.2.4)
Paigamärkmed ja uudised teie mängude tegijatelt, nii nagu Steam need avaldab. Sisselogimist ega võtit pole vaja. Steamilt küsitakse mängude kaupa: sageli selle kohta, mida te mängite, harva ülejäänu kohta.

- **Üks loend kõigile teie mängudele:** nupp „Teie mängude uudised“ lehel *Statistika* näitab teie mängude paigamärkmeid ja teadaandeid, uusimad enne. Ainult paigamärkmed, ainult lugemata, ainult tärniga mängud või otsing. Teksti loete otse rakenduses, teie keeles, kui tegijad on selle tõlkinud. Paremklõps käival mängul avab selle enda uudised.
- **Teatab, kui te seda soovite:** andke lemmikmängudele tärn ja saate teate, kui ilmub midagi uut, arvutis, telefonis ja soovi korral Discordis ja mujal. Mitu postitust kogutakse üheks teateks.
- **Steami vastu leebe:** pole sisselogimist ega võtit. Rakendus küsib mäng mängu haaval, kõige rohkem 240 korda tunnis: sageli selle kohta, mida mängite, harva ülejäänu kohta. Suure teegiga kulub päev või kaks, kuni iga mängu kohta on üks kord küsitud. Saab määrata, kui tihti ja milliste mängude kohta.
- **Android ja iPhone:** sama loend avaneb rakenduse lehelt *Teek* ja iga mängu leht viib selle enda uudisteni. Mida loete ühes seadmes, on loetud kõigis.

## 🔑 Tootekoodide lunastamine (0.7.4)
Kleepige palju Steami tootekoode korraga; programm lunastab need ükshaaval ja järgib Steami piirangut. Tulemuste loend (`keys_redeemed.json`) hoiab koode ainult **maskeeritult**.

## 💾 Salvestused (0.7.8)
Loetleb iga mängu, millel on selles arvutis Steami pilve salvestusi. Varundage valitud või kõik mängud ZIP-ina, hoidke mängu kohta uusimad N (`savegame_keep`), taastage mis tahes varukoopia. Enne iga taastamist varundatakse praegused failid. Salvestuste viimiseks teise arvutisse: kopeerige varukoopiate kaust, valige see seal, taastage.

**Salvestuskohad peale Steami pilve (1.3.9):** Ludusavi andmebaasiga (avatud manifest, laaditakse vajadusel, hoitakse vahemälus, uuendatakse kord nädalas ETagi järgi) leiab aken salvestusi ka AppDatast, dokumentidest, mängukaustast ja registrist. Iga koht salvestatakse kaasaskantavalt (`<winAppData>/…`), nii et taastamine töötab ka teises arvutis. Valikud: millised mängud, salvestuste/seadistuse kohad, teised süsteemid, Proton, register, turvapidurid, lisa-mängukaustad – põhivaade ja „Täpsemalt“. Litsents: Ludusavi Manifest MIT, andmed PCGamingWiki CC BY-NC-SA 3.0.

**Salvestuste redaktor (1.4.1):** *✏ Muuda salvestust…* avab valitud mängu salvestusfailid ja muudab üksikuid väärtusi: JSON, INI/CFG, XML, plist, SQLite, Unity PlayerPrefs registris ja gzip/zlib-pakitud salvestused nende enda vormingus, kõik muu hex-ina (arvude ja teksti otsing, baitide parandamine). Kirjutatakse ainult muudetud väärtused, ülejäänu jääb bait-baidilt samaks. Enne iga salvestamist kopeeritakse fail kausta `savegames/editor/<AppID>/` (*Võta tagasi* toob selle tagasi); kui mäng faili vahepeal muutis, ei kirjutata midagi. Sulgege mäng enne. 22 valikut (`save_editor_*`).

**Uus põhivahekaart *💾 Salvestused* (1.4.7):** teie teegi iga mäng ühes loendis, kõrval sellest arvutist leitud salvestused (Steami pilve kaustad ja Ludusavi kohad): allikas, failid, suurus, viimane muudatus ja seni tehtud varukoopiad. Otsige nime või AppID järgi, näidake kõiki mänge, ainult salvestustega või ainult ilma nendeta, ja järjestage nime, viimase muudatuse, suuruse või AppID järgi – olenemata sellest, mis idleb. *✏ Muuda salvestust…*, *💾 Varunda kohe*, *📂 Ava kaust* ja *Näita kohti* mõjuvad valitud mängule; *📄 Ava mis tahes fail…* avab salvestuse, mida otsing ei leidnud. Varem oli salvestuste redaktor nelja klõpsu sügavusel jaotises *Sätted → Lisad → Salvestused*. *✏ Muuda salvestust…* avab kohe selle mängu redaktori, varukoopiate nupp avab varukoopiate akna, kus mäng on juba valitud. Seatav: automaatne otsing vahekaardi avamisel, ka teegist puuduvate mängude salvestuste loetlemine, varukoopiate näitamine ja see, mida topeltklõps teeb (muudab, näitab kohti, avab kausta, varundab). Hoitakse failis `config.json` (`savetab_*`).

**Salvestused selges keeles, petumenüü ja modid (1.5.7):**
- **Raha, mitte krõnksud:** raha, kogemus, küpsised või kerad on näha tavaliste väärtustena kiirnuppudega (+1,000,000, ×10, Max) ja valmis petukoodidega nagu „paranda kõik“ või „kõik oskused“. Esimesed mängud: Euro Truck Simulator 2, American Truck Simulator, Cookie Clicker, Geometry Dash, Buckshot Roulette, Farming Simulator 17.
- **🎮 Petukoodid ja selge tekst:** see uus nupp salvestuste vahekaardil loetleb ka koodid, konsoolikäsud ja käivitussuvandid, mis mängudel endil on (GTA IV, Skyrim, Fallout 4, Half-Life 2 …, kokku 20 mängu), ja paneb paika lõpuni mängitud salvestuse (Tomb Raider 2013, Just Cause 2).
- **Modid nende endi GitHubi hoidlast:** installitud, värskendatud ja eemaldatud ühe klõpsuga, esimesena Buckshot Mod Menu. Installiprogramm käivitatakse ainult siis, kui selle kontrollsumma klapib GitHubi omaga.
- **Ainult võrguühenduseta:** võrgumängud ja pettusevastase kaitsega mängud jäävad lukku. Iga salvestus varundatakse enne muutmist ja loetakse pärast uuesti. Veoautode väärtusi kontrolliti päris salvestustega, kuid veel mitte käivas mängus. Valikud: `cheats_*` failis `config.json`, sealhulgas oma mängukirjeldused.

**Väljastpoolt Steami pärit mängude salvestused, turvalisemad registrisalvestused (2.5.5):**
- **Steamist mitte pärit mängud:** vahekaart *Salvestused* leiab nüüd ka nende mängude salvestused, mille olete ise Steami lisanud, ja teie nimetatud kaustades olevate mängude omad. See otsib neid Ludusavi andmebaasist (umbes 2700 mängu, mida Steamis pole, lisaks need, mis on olemas ka mujal).
- **Oma mängud:** kõige jaoks, mida ükski loend ei tunne, sisestage nimi ja valige kaustad või failid. Varundamine ja taastamine töötavad nagu iga teise mängu puhul. Terveid kettaid ja kaustu nagu Dokumendid vastu ei võeta.
- **Registrisalvestused taastatakse turvaliselt:** enne taastamist varundatakse nüüd ka praegused registrivõtmed ja küsimus loetleb need. Kirjutatakse ainult võtmeid, mille andmebaas sellele mängule omistab; kõik muu varukoopias jääb välja. Kui üks osa varukoopiast on katki, ei muudeta üldse midagi.
- **Enam pole pooli väärtusi:** Unity mängud salvestavad mõned arvud ebatavalises vormis, mille varukoopiad varem pooleks lõikasid. Nüüd hoitakse neid baidi täpsusega. Uued valikud: ka kõigi kasutajate võtmed, hoia uuemad väärtused või taasta täpselt, suurusepiir. Linuxis Protoni kaudu käivate mängude registrisalvestused pole veel kaetud.

### Salvestused varunduvad ise (3.3.4)

- **Mängige, lõpetage, tallel:** kui mängu mängimise lõpetate, kopeerib programm selle salvestused. Enne võrdleb see neid viimase varukoopiaga, nii et midagi ei kopeerita kaks korda, kui midagi pole muutunud.
- **See koristab enda järelt:** alles jääb viis automaatset varukoopiat mängu kohta või nii palju, kui soovite. Määrata saab ka vanuse ja nende võetava ruumi piiri. Uusim jääb alati alles ja käsitsi tehtud varukoopiaid see kunagi ei kustuta.
- **Teie reeglid:** kõik mängud, ainult mõned või kõik peale mõne. Soovi korral varundab see ka mängu käivitumisel või mängu ajal iga mõne minuti järel. Nupp „Varunda muutunu kohe“ teeb seda korraga kõigi mängude jaoks. Kuulete sellest ainult siis, kui midagi läheb valesti, pärast iga varundamist või mitte kunagi.
- **Ka Androidis ja iPhone’is:** leht „Salvestused“ teegis näitab, millistel mängudel on varukoopiad, millest ajast ja kui suured. Telefonid, mis tohivad arvutit juhtida, saavad seal varundamise käivitada. Ükski fail ei lähe telefoni ja varukoopiaid taastatakse ainult arvutis.
- See töötab programmi käimise ajal mängudega, mille käivitate Steami kaudu. Macis ei ütle Steam, milline mäng käib, nii et seal töötab ainult nupp. See on väljas, kuni te selle sätetes sisse lülitate.

## 💽 Kettaruum ja installid (0.7.6)
Iga Steami teegi kaust koos vaba ruumiga, iga installitud mäng suuruse ja viimase mängimise kuupäevaga, *Ava kaust*, *Desinstalli Steamis*. **Jäägid** (varjutajate vahemälu, Töökoja failid, kadunud mängude hüljatud allalaadimised) lähevad ainult **prügikasti** – neid ei kustutata kunagi lõplikult ja mängukausta mitte kunagi.

### Millised mängud võivad minna, kui ketas on täis (3.4.0)

- **Idlemine pole mängimine:** Steam kirjutab igale idlenud mängule „viimati mängitud: täna“. Programm võtab enne omaenda idlemise maha, nii et näete, mida te pole päriselt aastaid puudutanud.
- **Ainult nii palju kui vaja:** ütlete, mitu GB peaks vaba olema. Programm märgib selleks täpselt piisavalt mänge, suured ja ammu mängimata enne, ja arvestab enne seda, mille Steam kustutada unustas.
- **Desinstallib Steam:** teie valite, Steam küsib iga mängu kohta veel kord. Loend näitab, millistel mängudel on salvestuste varukoopia, ja üks nupp teeb enne puuduvad. Mängu saab idlema panna ka ilma installimata.
- **Teie reeglid:** hoiatus alla teatud arvu GB või kettaosa; pakkumisel enne suurimad, kõige kauem mängimata või kõige vähem mängitud; hiljuti mängitud, uued ja sageli mängitud mängud jäävad; üksikud mängud ja kettad saab jäädavalt välja jätta.
- **Ka Androidis ja iPhone’is:** leht „Tee ruumi“ teegis näitab iga ketast ja sama loendit. Telefonid, mis tohivad arvutit juhtida, saavad mängu kaitsta. Telefonist ei saa midagi desinstallida.
- Loend on akna „Installimine ja kettaruum“ vahekaardil „Tee ruumi“. Teade peaaegu täis kettast on väljas, kuni te selle sätetes jaotises „Ruumi tegemine täis ketastel“ sisse lülitate. Maha saab võtta ainult idlemist, mille see programm on kirja pannud.

## 🗂 Kollektsioonide korrastamine (0.8.0, valikuline)
Ehitab Steami lisakollektsioone teie märgitud reeglite järgi: žanr, mänguaja rühmad, installitud, tasuta litsentsid, 100% saavutusi. **Vaikimisi ei juhtu midagi.** Teie enda kollektsioone ei puudutata kunagi – programm kirjutab ainult oma nime eesliitega kollektsioone (`SIA · `). Steam peab olema suletud; enne tehakse varukoopia, *Taasta varukoopia* võtab muudatuse tagasi.

### Kollektsioonid, mis täituvad ise reeglite järgi (1.5.3)
- **„Kõik demod“, „kõik 100% saavutustega“, „kõik hinnanguga 90% või parem“:** nupu *🏷 Korrasta kollektsioonid* all hoiab iga reegel täidetuna üht Steami kollektsiooni – või üht žanri, põhisildi, hinnangu, liigi, ilmumisaasta või arendaja kohta.
- **Mallid ja reegliredaktor:** 16 valmis reeglit nupu *Mallist* all või omad 28 tingimusest (liik, žanr, sildid, hinnang, saavutused, mänguaeg, hind, Steam Deck, oma kollektsioonid …), ühendatuna „kõik“ või „vähemalt üks“ abil. Väikseim suurus, piirang parimate arvule ja erandid on jaotises *Täpsemalt*; sobivate mängude arv kuvatakse reaalajas.
- **Mitte midagi ilma eelvaate ja varukoopiata:** eelvaade nimetab iga mängu, mis tuleb sisse (＋) või läheb välja (−), kirjutatakse ainult muutunud kollektsioonid ja varukoopiat võrreldakse enne originaaliga. Kuni poe andmed puuduvad, on kirjutamine lukus. Teie enda kollektsioone ei puudutata kunagi.
- **Kollektsioonide reeglites (1.9.0):** läbimisaeg, sellest mängitud osa, päevi viimasest mängimisest ja ProtonDB on uued tingimused, nii et „Steam Deckil kontrollitud ja alla 10 tunni“ on üks reegel. Uute mallide seas on *Meisterdatud* (100% saavutusi ja mängitud kauem, kui läbimine võtab) ja *Pooleli jäetud* (alustatud, lõpetamata ja kuid puutumata). ProtonDB-lt küsitakse üks mäng korraga ja ainult nende mängude kohta, mis täidavad kõik muud tingimused. Vastused jäävad alles. Kuni mõni hinnang puudub, on kollektsioonide kirjutamine lukus, nii et ükski mäng ei kuku kogemata välja. Läbimisajad tulevad IGDB-st teie enda tasuta võtmega või teie sisestatud aegadest.

## 🧹 Steami jäägid
Eemaldab desinstallitud mängude tühjad `shadercache` kaustad ja orvuks jäänud registrivõtmed (vaikimisi sees, `cleanup_steam_leftovers`). Nupud *Korista kohe Steami jäägid* ja *Taaskäivita Steam*.

## 👥 Steami kontod (1.5.9)
- **Üks klõps sisselogimise asemel:** *Sätted → Steami kontod* loetleb kontod, mida selle arvuti Steam juba mäletab. Programm peatab, mis käib, sulgeb Steami, seab teise konto ja käivitab Steami uuesti. Paroole ei loeta, küsita ega salvestata kunagi.
- **Iga konto hoiab oma asju:** lõpetatud mängud, tasuta pakettide ajalugu, mänguaja ja saavutuste sätted, välistused, Web API võti ja poe sisselogimine kuuluvad ühele kontole ja tulevad tagasi, kui te naasete. Teie valite, mida eraldi hoitakse. Kui üks programm vahetab, järgneb teine.
- **Midagi ei lähe kaotsi:** kaks Steami sätet varundatakse enne iga vahetust ja pannakse tagasi, kui midagi ebaõnnestub; krahhiga katkenud vahetus viiakse järgmisel käivitamisel lõpule ja pärast kontrollib programm, kes tegelikult sisse logis.
- **Pärast vahetust** ei alga vaikimisi midagi; soovi korral see, mis enne käis või mis sellel kontol viimati käis. Jaotises *Täpsemalt*: ooteajad, varukoopiate arv, võrguühenduseta režiim, Steami käivitamine minimeerituna, kasutajanimede näitamine (`account_*` failis `config.json`).
- Konto lisamine: valige Steamis „Change account“ (mitte „Sign out“), logige üks kord sisse ja märkige „Remember me“.

## 🎪 Steami sündmused (1.6.2)
- **Mis käib ja mis on veel tegemata:** *Sätted → Steami sündmused* näitab praegust Steami soodusmüüki, mitu selle tasuta eset teil juba on, mis täna tehti ning tulevaste soodusmüükide, festivalide ja Next Festi kuupäevi.
- **Enne meeldetuletus:** vaikimisi ainult teatab programm, selles arvutis ja telefonis, ja iga teade tuleb üks kord. Kui lubate, läbib see iga päev teie avastusjärjekorra, kuid ainult siis, kui soodusmüük selle eest midagi annab, ja pausiga iga mängu järel. See võtab ka päeva tasuta kleebise, kui soodusmüügis mõni on.
- **Mitte kunagi raha, punkte ega hääli:** midagi ei osteta, punkte ei kulutata ja hääl Steami auhindadel jääb teile. Järjekorra mängud on pärast vaadatuks märgitud. Kui Steam midagi muudab, ütleb programm seda ja peatub, selle asemel et oletada.
- **Palju valikuid** jaotises *Täpsemalt*: milline järjekord, mitu päevas, paus, kellaaeg, millised teated, mitu päeva varem (`event_*` failis `config.json`). Mõlemad programmid jagavad edenemist, nii et midagi ei tehta kaks korda. Kontrollitud jäljendatud Steamiga; sisselogimist vajavad sammud pole veel päris kontol käinud.
- Telefon vajab rakenduse versiooni 1.6.2 ja näitab teadet arvutiprogrammi keeles. Abiline töötab mõlema programmi aknas, mitte serverirežiimis.

## 📸 Ekraanipildid ja Töökoja failid ühes aknas (1.6.3)
- **Kõik selle arvuti ekraanipildid:** mängude kaupa, eelvaate, otsingu, filtrite ja suurusega. Mängude nimed tulevad teie arvutist, nii et see töötab ka võrguühenduseta.
- **Kustutamine turvavõrguga:** Steam peab olema suletud, programm küsib enne ja iga pilt läheb varukoopia ZIP-i. Üks klõps toob kõik tagasi, koos kirjega Steami loendis.
- **Eksport ja lisamine:** salvestage pildid loetavate nimedega ZIP-i või kausta või pange oma PNG- ja JPG-pildid Steami ekraanipiltide loendisse. Programm ei laadi midagi üles ega avalda, seda teete ise Steamis.
- **Töökoda:** iga alla laaditud ese nime, suuruse ja olekuga: ajakohane, uuem versioon ootab, puudub, Töökojast eemaldatud. Enam installimata mängude jäägid lähevad pärast küsimust prügikasti.
- **Valikud:** `shots_*` ja `workshop_*` failis `config.json`. Seni proovitud ainult väljamõeldud Steami kaustadega, mitte päris omaga.

### Ekraanipildid kopeeritakse ise teie enda kausta (3.3.8)

- **Vajutage F12, mängige edasi, leidke üles:** Steam peidab ekraanipildid kaustadesse, mille nimed on numbrid. Kui mängimise lõpetate, paneb programm igast uuest koopia teie kausta, loetava nimega nagu „Half-Life 2 2026-12-28 21-04-10.jpg“ ja igale mängule oma kaust.
- **Teel ka varukoopia teie pilves:** valige kaust, mida Proton Drive, OneDrive või mõni muu teenus sünkroonis hoiab, ja pildid jõuavad ka sinna. Programm ise ei laadi midagi üles.
- **Teie originaalid jäävad puutumata:** Steami kausta ainult loetakse ja teie kaustas ei kustutata ega asendata kunagi midagi. Juba olemasolevat pilti ei kopeerita kaks korda ja koopia, mille ära viskate, tagasi ei tule.
- **Teie reeglid:** kõik mängud, ainult mõned või kõik peale mõne; järjestatud mängu, aasta või kuu järgi; ka pildid, mis teil juba on, või ainult uued. Programm jätab kettale ruumi, 1000 MB, kui te teisiti ei vali, ja annab endast märku ainult siis, kui midagi läheb valesti.
- **Ka Androidis ja iPhone’is:** leht „Ekraanipildid“ teegis näitab, mitu pilti igal mängul on ja mitmel on koopia. Telefonid, mis tohivad arvutit juhtida, saavad lasta uued kopeerida. Väikesed eelvaated telefonis on väljas, kuni te need arvutis lubate, sest ekraanipiltidel võib näha olla vestlusi või nimesid.
- See töötab programmi käimise ajal ja on väljas, kuni te selle sisse lülitate, sätetes jaotises „Kopeeri ekraanipildid automaatselt“ või aknas „Ekraanipildid ja Töökoda“. Peidetud mängude pildid jäävad välja, kui te neid ei soovi.

## 🖼️ Kogu Steami poe pildid ette valmis (1.7.4)
- **Kogu pood teie kettal:** valik sätetes laadib kõigi Steami poelehtede pildid ühte faili. Poeotsing ja tasuta paketid näitavad oma pilte siis kohe, ka internetita. Vaikimisi välja lülitatud.
- **Teate suurust enne alustamist:** programm laadib mõne päris pildi ja ütleb, kui palju ruumi ja aega ülejäänu vajab. Mõõdetud 2026. aasta detsembris kogu poe kohta: umbes 12 GB tavalises suuruses, 3 GB väikeselt, 25 GB suurelt, mitu tundi taustal.
- **Teie valik:** kogu pood, ainult teie teek või ainult teie soovinimekiri; mängud, DLC-d, demod ja muu; pildi suurus, kaust, piir gigabaitides, kiirus ja kellaaeg (`spic_*`). See teeb pausi, kuni te ise mängite.
- **Peatage ja jätkake:** paus millal tahes, pärast taaskäivitust jätkab see sealt, kus pooleli jäi. Mõlemad programmid jagavad faili ega laadi kunagi sama pilti kaks korda. Kustutamine küsib alati enne.
- **Rohkem mälu piltidele:** 64 asemel 256 MB, kuni 8 GB (`qt_pic_memory_mb`).

## 🗃️ Aasta ülevaade (1.9.8)
- **Teie arvuti isikutoimik:** nupp *Aasta ülevaade* statistika lehel avab viie lehega toimiku: Tööajakaart, Vahetused, Tööülesanded, Autasud, Soovituskiri. Iga lehe saab pildina salvestada.
- **Ainult tõendatu:** see loeb kirja pandud käitusi ja Steami avamisaegu, ei hinda midagi ja ütleb, mis päevast alates andmeid on. Esimesel käivitamisel loeb see vanemad käitused programmi enda logist. Mitme Steami konto korral jätab see selle vahele, sest logi ei ütle, kelle käitus see oli.
- **Mõlemad programmid kirjutavad selle üles:** milline mäng millal käis ja millal tasuta pakett lunastati, hoitakse nüüd jäädavalt alles ühes väikeses failis aasta kohta andmekaustas (`play_history_2026.json`). See jääb teie arvutisse.
- **Kuus valikut:** näiteks mängude arv loendis, mängunimede peitmine või kuivad laused silmapilgutuse asemel.

**Steam Replay (2.6.8)**

- **Kuues leht „Steam Replay“:** aasta ülevaade näitab nüüd ka seda, mida Steam ise luges: tunnid, mängud, saavutused, järjestikused päevad, tunnid kuus ja enim mängitud mängud, selle kõrval, mida rakendus kirja pani.
- **Midagi pole hinnatud:** Steam loeb 1. jaanuarist 14. detsembrini kõigis teie seadmetes, rakendus ainult seda, mille see selles arvutis käivitas. Leht ütleb seda. Kui Steam arve ei anna, ütleb see, miks, ja nupp avab Replay Steami enda lehel.
- **Aus märkus:** lugemist prooviti päris avalike Replaydega. Privaatne Replay vajab teie Steami sisselogimist või teie Web API võtit; seda on seni proovitud ainult jäljendatud Steamiga.

## 🏆 Trofeekapp teie haruldaseimate saavutustega (3.4.3)

- **Haruldaseimad enne:** Steam näitab saavutuse haruldust ainult mängu kaupa. „Trofeekapp“ paneb kogu teie teegi avatud saavutused ühte loendisse koos sellega, kui suurel osal mängijatest igaüks neist on.
- **Punktid:** mida haruldasem, seda rohkem: 1 punkt selle eest, mis on kõigil, 100 punkti 1% juures, 1000 punkti 0,1% juures ja alla selle. Näete ka, mitu teil on kuni 1%, 5%, 10%, 25% ja 100% juures.
- **Kolm loendit:** saavutused, mängud oma punktide ja haruldaseima saavutusega ning see, mis viimasel ajal lisandus. Neist saab otsida ja neid CSV-tabelina salvestada.
- **Soovi korral ilma selle programmi abita:** lüliti „Ainult mängud ilma selle programmi abita“ jätab välja iga mängu, kus käis saavutuste režiim. Mis alles jääb, selle olete päriselt välja teeninud.
- **Soovi korral teade haruldase kohta:** valite, mitmest protsendist alates ja kas kõigi mängude või ainult abita mängude kohta. See on väljas, kuni te selle sisse lülitate.
- **Ka Androidis ja iPhone’is:** leht „Trofeekapp“ teegis näitab samu loendeid ja lülitit. Telefon ei salvesta sellest midagi.
- Avate selle nupuga „Trofeekapp“ lehel „Statistika“. See vajab teie Web API võtit ja „Mängu üksikasjad“ peavad Steamis avalikud olema. Suure teegi kohta küsitakse jupikaupa pausidega; hiljem ainult mängude kohta, kus on uusi saavutusi. Üksikud mängud ja need, millel on tuhandeid saavutusi, saab välja jätta.

## 📚 Tehke oma häbihunnik väiksemaks (3.4.4)

- **Mis veel ootab:** „Häbihunnik“ sorteerib kogu teie teegi rühmadesse: Kunagi puudutamata, Mängin praegu, Vedelema jäetud, Lõpetatud, Meisterdatud, Alla antud, Ei lõpe kunagi.
- **Arvesse läheb ainult see, mida päriselt mängisite:** idlemine arvatakse maha ja selle programmi avatud saavutused ei loe. Mäng, millel on 100%, aga mida keegi pole kunagi mänginud, jääb hunnikusse.
- **Mis järgmisena lõpetada:** mängud teie valitud järjekorras, igaühe juures jäänud aeg. Näete ka, mitu tundi kogu hunnik nõuab ja millal see teie enda tempos otsas on.
- **Teie sõna maksab:** mängu oleku ja läbimisaja saate määrata käsitsi, üksikuid mänge välja jätta ja loendid CSV-tabelina salvestada.
- **Teated ainult soovi korral:** kui olete mängu lõpetanud ja kord nädalas või kuus, kuidas hunnikul läheb. Mõlemad on väljas, kuni te need sisse lülitate.
- **Ka Androidis ja iPhone’is:** leht „Häbihunnik“ teegis näitab samu loendeid. Telefon, mis tohib juhtida, saab ka mängu olekut määrata. Telefon ei salvesta sellest midagi.
- Avate selle nupuga „Häbihunnik“ lehel „Statistika“. Steamilt selleks midagi ei küsita. Läbimisajad tulevad IGDB-st teie enda tasuta võtmega või teilt; ilma nendeta näitab see ikkagi, mida te kunagi ei puudutanud.

## 📥 Steami allalaadimised ühe pilguga (3.4.6)

- **Mis laadib, mis ootab ja miks:** „Steami allalaadimised“ näitab iga mängu, mis pole ajakohane, koos sellega, kui kaugel see on, kiiruse ja jäänud ajaga, ning peab loendit lõpetatutest.
- **Idlemine ei blokeeri enam teie värskendusi:** kui te seda Steamis ei luba, ei laadi see mängu käimise ajal, ja Steami jaoks on idlev mäng käiv mäng. Valikuga „Idlemine teeb allalaadimistele ruumi“ jäävad mänguaeg, saavutused ja kogumiskaardid pausile, kuni kõik on laaditud, ja jätkavad siis ise. See on väljas, kuni te selle sisse lülitate; nupp „Tee kohe ruumi“ teeb seda üks kord.
- **Arvuti jääb selleks ärkvele:** see ei lähe magama enne, kui Steam on valmis. Mis pärast juhtub, on teie otsustada jaotises „Arvuti uni“; soovi korral võivad arvuti välja lülitada ka ainuüksi allalaadimised.
- **Teated ainult soovi korral:** iga lõpetatud mängu kohta või üks kord, kui kõik on kohal, ja siis, kui Steam allalaadimist kinni hoiab.
- **Ka Androidis ja iPhone’is:** leht „Steami allalaadimised“ teegis näitab sama. Telefon, mis tohib juhtida, saab lasta idlemisel ruumi teha või jätkata. Telefon ei salvesta sellest midagi.
- Avate selle nupuga „Steami allalaadimised“ lehel „Statistika“. Steami faile ainult loetakse, selle sätteid ei muudeta kunagi ja Steamilt internetis selleks midagi ei küsita. Kui täpselt see kaasas käib, sõltub sellest, kui tihti Steam neid faile kirjutab.

## 🪦 Vaadake, milliseid teie mänge enam osta ei saa (3.4.7)

- **Mis on poest kadunud:** „Enam mitte müügil“ loetleb teie teegi mängud, mida Steam enam ei müü, kolmes rühmas: Enam ei müüda, Poeleht kadunud, Pole teie riigis. Teile jäävad need alles ja saate edasi mängida.
- **Mis ajast:** Steam ei ütle, millal mäng kadus. Seepärast vaatab programm kord päevas ise ja märgib päeva üles. Kõige kohta, mis oli kadunud juba enne esimest vaatamist, ütleb loend „Enne“ seda päeva.
- **Ei mingit valehäiret:** mäng läheb arvesse alles siis, kui see puudub ka teisel vaatamisel 12 tundi hiljem. Kui pood väidab, et enamik teie mängudest on korraga kadunud, ei märgita midagi üles.
- **Teated ainult soovi korral:** kui mäng kaob või ka siis, kui mõni tagasi tuleb. Jälgida saab ka teie soovinimekirja, sest mis sealt kaob, seda Steamist enam osta ei saa. Mõlemad on väljas, kuni te need sisse lülitate.
- **Ka Androidis ja iPhone’is:** leht „Enam mitte müügil“ teegis näitab sama loendit. Telefon ei salvesta sellest midagi.
- Avate selle nupuga „Enam mitte müügil“ lehel „Statistika“. Steamile kulub üks päring iga 200 mängu kohta, võtme ja sisselogimiseta. Demod, testversioonid ja tööriistad jäävad välja, kui te neid näha ei soovi. Loendi saab salvestada CSV-tabelina.

## 🧩 Vaadake, millised DLC-d teie mängudel puuduvad ja mis need maksavad (3.4.9)

- **Mis puudub:** „Teie mängude DLC-d“ loetleb teie mängude DLC-d, mida teie kontol pole, koos tänase hinna, allahindluse ja päevaga, mil soodusmüük lõpeb. Saate vahetada: Kõik puuduvad, Soodusmüügis, Tasuta, Uued, Mängud.
- **Kui täielik iga mäng on:** mängud näitavad, mitu nende DLC-dest teil on ja mis puuduvad kokku maksavad, täna ja ilma allahindlusteta.
- **See ei oleta:** mis teil on, seisab Steami litsentside loendis selles arvutis. Kui see puudub, ütleb leht seda, selle asemel et kõike puuduvaks nimetada.
- **Teated ainult soovi korral:** kui mõnele teie mängule ilmub uus DLC või kui mõni on soodusmüügis, alates teie valitud allahindlusest ja kuni teie valitud hinnani. Igast pakkumisest teatatakse üks kord. Väljas, kuni te selle sisse lülitate.
- **Ka Androidis ja iPhone’is:** leht „Teie mängude DLC-d“ teegis näitab samu loendeid. Telefon ei salvesta sellest midagi.
- Avate selle nupuga „Teie mängude DLC-d“ lehel „Statistika“. Steamile kulub üks päring iga 200 mängu ja iga 200 DLC kohta, võtme ja sisselogimiseta. Programm ei osta kunagi midagi: topeltklõps avab ainult poelehe. Loendid saab salvestada CSV-tabelina.

## 🚀 Vaadake, muutke ja taastage kõigi oma mängude käivitussuvandeid (3.5.0)

- **Kõik ühes loendis:** Steam peidab käivitussuvandid nagu `-novid` iga üksiku mängu atribuutidesse. „Käivitussuvandid“ näitab neid kogu teie teegi kohta, otsinguga ja CSV-tabelina.
- **Muudetakse ainult siis, kui Steam on suletud:** Steam kirjutab oma faili sulgudes ise ja võtaks iga muudatuse tagasi. Seepärast muudatus ootab ja kirjutatakse kohe, kui Steam on suletud. Programm ei sulge Steami selleks kunagi ja teeb failist enne koopia.
- **Midagi ei lähe enam kaotsi:** käivitussuvandeid Steami pilves pole. Kui need sellest arvutist kaovad, näiteks pärast Steami uuesti installimist, paneb „Too kadunu tagasi“ need tagasi. Programm märgib iga muudatuse koos päevaga üles.
- **Palju mänge korraga:** valige mitu mängu, et midagi lisada, midagi ära võtta või kasutada oma malli. Mis näeb välja nagu eksimus, on märgitud: lahtine jutumärk, kahekordne sõna, puuduv `%command%`.
- **Androidis ja iPhone’is ainult lugemiseks:** käivitussuvand võib käivitada suvalise programmi, seepärast ei saa ükski telefon seda muuta. Nendes olevad paroolid ja võtmed tehakse mustaks, enne kui arvuti need saadab.
- Avate selle nupuga „Käivitussuvandid“ lehel „Statistika“. Steamilt ei küsita midagi, kõik toimub ühes failis selles arvutis.

## 👥 Kui palju inimesi teie mänge praegu mängib (3.5.2)

- **Pilk igasse fuajeesse:** „Mängijate arvud“ näitab kogu teie teegi kohta, kui paljudel inimestel iga mäng just praegu käib, otsingu ja filtriga ning CSV-tabelina.
- **Tungil täis kuni inimtühi:** iga mäng ütleb, kui elus see on. Mängud, kus pole ühtegi hinge, on märgitud, ja samuti need, kus teie idlev arvuti ongi kogu kogukond. Kui Steam mängu ei loe, seisab see seal, mitte null.
- **Mis on tavaline:** Steam ütleb alati ainult praeguse arvu. Seepärast märgib programm üles iga päeva parima arvu ja näitab kolme päeva pärast, kas mängijaid on tavapärasest rohkem või vähem, ning suurimat arvu, mida see on näinud.
- **Kui mäng ärkab või uinub:** soovi korral saate teate arvutisse, telefoni või Discordi. See läheb arvesse alles siis, kui teine vaatamine mõni tund hiljem sama ütleb, sest kell neli öösel on iga mäng vaikne. Väljas, kuni te selle sisse lülitate.
- **Androidis ja iPhone’is:** sama loend otsingu ja filtriga, ka demos. Peidetud mängud jäävad välja.
- Avate selle nupuga „Mängijate arvud“ lehel „Statistika“. Võtit ega sisselogimist pole vaja. Steam vastab ühe päringuga ühe mängu kohta, seepärast küsitakse suure teegi kohta väikeste portsjonitena üle päeva laiali; kui tihti ja kui kiiresti, on teie otsustada.

## ☁️ Vaadake oma Steami pilve salvestusi ja kopeerige need arvutisse (3.5.3)

- **Pilk pilve:** „Salvestused Steami pilves“ näitab, milliste mängude jaoks hoiab Steam teie faile, kui palju ja kui suuri, ka installimata mängude puhul. Otsingu ja filtriga ning CSV-tabelina, lisaks iga mängu failide loend.
- **Koopiad kodus:** üks nupp paneb koopiad kausta teie arvutis, iga mängu omaette. Pärast seda tuuakse ainult uued ja muutunud failid. Soovi korral teeb programm seda ise; see on väljas, kuni te selle sisse lülitate.
- **Vanemad versioonid jäävad:** kui salvestus muutub, hoitakse teie varasemad koopiad alles, vaikimisi kolm iga faili kohta. Mis pilvest kaob, jääb teie arvutisse.
- **See ainult loeb:** pilves ei muudeta, kustutata ega laadita üles midagi. Kui ketas liiga täis saab, peatub kopeerimine õigel ajal ja ütleb seda.
- **Androidis ja iPhone’is:** sama loend otsingu ja filtriga, ka demos, ning nupp, millega arvuti kopeerib ühe mängu või kõik. Koopiad jõuavad alati arvutisse ja telefon failinimesid ei näe.
- Avate selle nupuga „Salvestused Steami pilves“ lehel „Statistika“. See kasutab veebisisselogimist, mille olete tasuta pakettide jaoks juba seadistanud. Vaatamine maksab ühe päringu Steamile; kopeerimine veel ühe iga mängu kohta, kus on midagi uut.

## 📌 Teie enda märkmed, hinded ja olekud iga mängu kohta (3.5.5)

- **Kuhu ma jäingi?** „Mängumärkmed“ hoiab iga mängu juures märget: kus pooleli jäite, mis tuleb edasi, millist ust ei tohi enam kunagi avada. Otsinguga nimedest ja tekstidest, filtritega, kinnitatud mängud kõige ees ning CSV-tabelina.
- **Teie hinne, teie otsus:** viis tärni poolikutega, 1 kuni 10 või 1 kuni 100; skaalat saate alati muuta ja midagi ei lähe kaotsi. Samas kohas ütlete, kas mäng on lõpetatud, ootel või pooleli jäetud, ja „Häbihunnik“ teab seda kohe. Üks loend näitab, mille lõpetasite, aga hindamata jätsite.
- **Meeldetuletus õigel hetkel:** soovi korral ilmub märge, kui mängu käivitate, ja lõpus küsitakse, kus pooleli jäite. Idlevad mängud ei lähe arvesse. Väljas, kuni te selle sisse lülitate.
- **Privaatne:** märkmed jäävad programmi kausta. Steam ei näe neid kunagi, logisse neid ei kirjutata ja teated telefoni ütlevad ainult, et märge on olemas, mitte mis seal kirjas on.
- **Androidis ja iPhone’is:** lugege, kirjutage, hinnake ja kinnitage diivanil, ka demos. Kui märget on vahepeal arvutis muudetud, ei kirjutata midagi üle; selle asemel öeldakse seda teile. Telefon ei hoia koopiat ja teie otsustate, millised telefonid märkmeid näha tohivad.
- Avate selle nupuga „Mängumärkmed“ lehel „Statistika“ või valikuga „Märge ja hinne“ mängu menüüs. Meeldetuletused peavad teadma, milline mäng käib; kus Steam seda ei ütle, töötavad märkmed ikkagi.

## 🛍️ Teie mängud teistest poodidest, võrreldud Steamiga (3.5.6)

- **Kus mis mul on?** „Teiste poodide mängud“ loetleb, mis teil on Epicus, GOG-is ja Amazonis, loetuna Epic Games Launcherist, GOG Galaxyst, Heroicust ja Amazon Gamesist. Kui olete GOG Galaxys sidunud Xboxi, Ubisofti või muid kontosid, on ka nende mängud seal. Otsingu, filtrite ja teie tundidega ning CSV-tabelina.
- **Ärge ostke seda kaks korda:** loend märgib, mis teil on ka Steamis ja mis on teie Steami soovinimekirjas, kuigi see on teil mujal juba olemas.
- **Nimede osas aus:** võrdlus käib nimede järgi. Kui erineb ainult väljaanne, näiteks „Ultimate Edition“, seisab seal „tõenäoliselt“, ja uusversioonid jäävad omaette mängudeks. Kui kahel mängul on sama ainult nimi, lõpetab paremklõps võrdluse.
- **Soovi korral teade:** kui mäng on teil kahekordselt või kui soov on teil mujal juba olemas. Väljas, kuni te selle sisse lülitate.
- **Androidis ja iPhone’is:** sama loend otsingu ja filtritega, ka demos. Kaustu ei saadeta kunagi, peidetud mängud jäävad välja ja teie otsustate, millised telefonid seda näha tohivad.
- Avate selle nupuga „Teiste poodide mängud“ lehel „Statistika“. Loetakse ainult faile, mida käivitusprogrammid selles arvutis hoiavad: pole sisselogimist ega internetti ja seal ei muudeta midagi. Installimata käivitusprogramm jäetakse lihtsalt vahele.

## 🤝 Programmid, mis algavad ja lõpevad koos teie mängudega (3.5.8)

- **Teie abilised tulevad kaasa:** OBS, Discord, modihaldur või teie enda skript käivituvad ise, kui mängima hakkate, ja sulguvad jälle, kui lõpetate. Pärast mängu on lühike ooteaeg, et krahh kõike kaasa ei tõmbaks.
- **Igale programmile oma plaan:** kõigile mängudele, kõigile peale mõne või ainult teatud mängudele; koos mänguga või pärast seda (hea varundamiseks); viivituse, käivitussuvandite, oma kausta ja minimeerimisega (Windows).
- **Sulgeb viisakalt:** jäta lahti, palu sulgeda või vajadusel sulge jõuga. Programmi, mis töötas juba enne, ei suleta kunagi.
- **Arvesse läheb ainult päris mängimine:** mängud, mis ainult idlevad, ei käivita midagi.
- **Androidis ja iPhone’is:** näete, millised programmid on lahti ja mis viimati juhtus, ka demos, ning saate igaüht sisse või välja lülitada. Telefon ei saa programmi lisada ega käivitada ega näe kunagi ühtegi faili ega kausta.
- Avate selle nupuga „Programmid teie mängude juurde“ lehel „Statistika“; „Käivita koos selle mänguga“ mängu menüüs määrab ühe kiiresti. Programmi, mis küsib administraatori õigusi, ei käivitata; ajalugu ütleb seda.

## 🧩 Jälgige ja varundage oma Töökoja mode (3.5.9)

- **Vaadake, millega teie modid tegelevad:** „Töökoja modid“ loetleb iga Steami Töökoja modi selles arvutis: millisel on värskendus, millist muudeti pärast teie viimast mängukorda ja milline on Töökojast kadunud. Otsingu, filtrite ja suurusega ning CSV-tabelina.
- **Hoidke alles, mis muidu kaoks:** kui autor modi kustutab, eemaldab Steam selle varem või hiljem ka teie arvutist. Soovi korral kopeerib programm teie modid enne teie valitud kausta: kõik, ainult teatud mängude omad või ainult äsja kadunud.
- **Tee tagasi pärast halba värskendust:** hoidke igast modist kuni 20 vanemat versiooni päevaks, mil värskendus teie salvestuse katki teeb.
- **Ei mingit valehäiret:** kadunud modist teatatakse alles pärast teist vaatamist, ja kui Steam väidab, et korraga on kadunud mitu modi ja koos nendega kõik teie omad, siis programm seda ei usu. Teated kadunud modide või värskenduste kohta on väljas, kuni te need sisse lülitate.
- **Androidis ja iPhone’is:** sama loend otsingu ja filtritega, ka demos. Sealt saate käivitada uue vaatamise või kopeerimise; failid jäävad alati arvutisse ja kaustu ei saadeta kunagi.
- Avate selle nupuga „Töökoja modid“ lehel „Statistika“. Võtit ega sisselogimist pole vaja. Programm kopeerib ainult seda, mille Steam on juba alla laadinud, ega muuda Steami kaustades midagi.

## 📔 Päevik sellest, mida te päriselt mängisite (3.4.1)

- **Ilma idlemiseta:** Steam liidab mängimise ja idlemise kokku, nii et selle tunnid ütlevad siin vähe. Päevik märgib üles iga mängu, mis käib ilma, et see programm oleks selle käivitanud, koos alguse ja lõpuga.
- **Teie tegelikud tunnid esimesest päevast peale:** loend „Teegi tegelikud tunnid“ võtab Steami tundidest maha idlemise, millest see programm teab, iga mängu ja kogu teie teegi kohta.
- **Neli loendit ja graafik:** mängud, päevad, seansid ja tegelikud tunnid, tänase, 7 päeva, 30 päeva, aasta või kõige kohta, sama pika varasema aja kõrval. Neist saab otsida ja neid CSV-tabelina salvestada.
- **Teie reeglid:** liiga lühikesed seansid või nii pikad, et unustasite mängu sulgeda, ei lähe arvesse; lühikesed pausid kuuluvad seansi juurde; läbi mängitud öö võib kuuluda eelmise õhtu juurde; üksikud mängud jäävad välja. Seansse saate kustutada või lasta vanadel ununeda.
- **Soovi korral teated:** meeldetuletus pausi kohta, paar sõna, kui teie päevane piir on täis, ja kokkuvõte igal nädalal või kuul. Need on väljas, kuni te need sisse lülitate.
- **Ka Androidis ja iPhone’is:** leht „Mängupäevik“ teegis näitab samu loendeid. Telefon ei hoia sellest midagi ega saa midagi kustutada.
- Avate selle nupuga „Mängupäevik“ lehel „Statistika“; valikud on sätetes jaotises „Mängupäevik“. Seansid märgitakse Windowsis ja Linuxis üles programmi töötamise ajal. Macis ei ütle Steam, milline mäng käib, seepärast töötavad seal ainult tegelikud tunnid. Idlemine ajast, mil programm veel arvestust ei pidanud, pole teada ja läheb kirja mängituna.

## 👥 Võrdle sõpradega (3.1.2)
Teie mänguaeg Steami sõprade oma kõrval: kõik tunnid, viimased kaks nädalat ja iga ühine mäng. Rakendus näeb ainult seda, mida Steam kõigile näitab; suletud profiilid on loendis privaatsetena. Mida see loeb, jääb sellesse arvutisse.

- **Kolm vaadet:** „Sõbrad“ loetleb kõik tundide järgi, koos teie kohaga ja sellega, kes on vahetult teie ees ja taga. „Üks sõber“ paneb teid ühe inimese kõrvale, mäng mängu haaval. „Mängude kaupa“ näitab teie kohta kõigi sõprade seas, kellel on sama mäng.
- **Kõigile sama reegel:** teie enda tunde küsitakse samamoodi nagu sõprade omi, nii et keegi ei saa edumaad. Mängude käimise ajal teie tunnid loendis kasvavad.
- **Kust selle leiab:** nupp „Võrdle sõpradega“ lehel *Statistika*. Rakendus küsib sõber sõbra haaval, kõige rohkem kord päevas, kui te varem ei soovi. Üksikuid inimesi saab välja jätta, üksikuid mänge samuti.

## 🏅 Võrdle saavutusi (3.2.6)
Teie saavutused teie Steami sõprade omade kõrval: kõik kokku, sõprade kaupa ja mängude kaupa, kuni üksiku saavutuseni. Rakendus näeb ainult seda, mida Steam näitab kõigile. Loetu jääb sellesse arvutisse; peale selle saavad seda näidata ainult teie seotud telefonid.

- **Kolm vaadet:** „Sõbrad“ reastab kõik avatud saavutuste, 100% mängude või keskmise läbimise järgi. „Üks sõber“ paneb teid ühe inimese kõrvale, mäng mängu haaval, ja oskab näidata ainult mänge, kus ühel teist on rohkem. „Mängude kaupa“ näitab teie kohta igas mängus ja seda, kellel on kõige rohkem.
- **Kuni üksiku saavutuseni välja:** topeltklõpsake mängu, et näha iga saavutust, mida selleks teha, kui haruldane see maailmas on ja mis ajast see kummalgi teist on. Mis on ainult teie sõbral, tuleb enne. Peidetud saavutuste tekstid jäävad peitu, kui te neid näha ei soovi.
- **Steami vastu leebe:** üks päring katab kuni 100 mängu ja hiljem küsitakse uuesti ainult uue mänguajaga mängude kohta, kõige rohkem iga kolme päeva järel, kui te varem ei soovi. Pausi, sõprade arvu ja vanust saab määrata.
- **Kust selle leiab:** nupp „Võrdle saavutusi“ lehel *Statistika*. Sõbrad ja mängud, mille tundide võrdlusest välja jätsite, jäävad ka siit välja.
- **Ka Androidis ja iPhone’is:** „Võrdle saavutusi“ rakenduse statistika lehel ja iga mängu lehel: edetabel, üks sõber ja mängu iga saavutus koos kuupäevaga. Arvutis otsustate, millised telefonid seda näha tohivad (`remote_friend_achievements`): nagu tundide puhul, kõik, need, millel on „Juhtimine“, ainult administraatori telefonid või mitte ükski. Teel on see krüptitud ja telefon ei salvesta sellest midagi.

## 🎲 Mänguõhtu teie Steami sõpradega (3.6.7)

- **Mida me kõik täna õhtul mängida saame?** Märkige, kes on kambas, ja „Mänguõhtu“ näitab kogu rühma mitmikmänge: kellel need on, mitu tundi teil kokku on, arvustused ja hind. Salvestage rühm ja järgmisel korral piisab ühest klõpsust.
- **Mitte ainult see, mis on kõigil:** Remote Play Togetheriga mängud vajavad teie kõigi peale üht koopiat. Loendis on ka tasuta mängud ja mängud, mis puuduvad ainult ühel teist, koos sellega, kellel need puuduvad ja mis need maksavad. Programm ei osta kunagi midagi.
- **Teie õhtu mõõtu:** võrgus, koos, üksteise vastu, ühel diivanil või kohtvõrgus; kõigile uus või kõigile tuttav; tundide, arvustuste, nime või hinna järgi. Kui te ikka kokkuleppele ei jõua, otsustab loos, ja loend läheb tekstina teie vestlusse.
- **Kellegi kohta ei oletata:** kes oma mängud Steamis peidab, on nimetatud, aga mitte arvestatud. Poelt küsitakse mängude, mitte kunagi inimeste kohta. Steam ei ütle, mitu inimest mängu mahub, nii et vaadake poelehte, enne kui kõik selle installite.
- **Androidis ja iPhone’is:** samad rühmad, filtrid ja loos, ka demos. Arvutis otsustate, millised telefonid seda näha tohivad (`remote_night`): nagu tundide puhul, kõik, need, millel on „Juhtimine“, ainult administraatori telefonid või mitte ükski. Nimed liiguvad krüptitult ja telefon ei salvesta neist midagi.
- Avate selle nupuga „Mänguõhtu“ lehel „Statistika“. See kasutab teie tasuta Steami Web API võtit. Inimesed ja mängud, mille sõpradega võrdlusest välja jätsite, jäävad ka siit välja.

## 🔎 Poeotsing (1.4.9)
Oma põhivahekaart **📊 Statistika** järel: otsib kogu vahemälus olevast Steami kataloogist (~200 000 rakendust) ilma võrguta. Filtreerige liigi, hinna, allahindluse, saavutuste, arvustuste hinde, ilmumiskuupäeva, platvormide, Steam Decki, siltide, kategooriate, arendaja ja väljaandja järgi – või tippige otsingurida nagu `trophies>=5000 price<=2`. **Olemasolevate mängude peitmine** on vaikimisi sees. Valmis otsingud: 5000+ saavutust, odavaimad mängud mängude arvu jaoks (päris tasulised mängud, mitte tasuta mängitavad, hinna järgi), hea hindega ja odavad ning muud; salvestage ka omi. Veerud, järjestus ja tulemuste piir on kuvamisvalikutes; eksport CSV-na. Esimesel korral toob kataloog lisaväljad üks kord juurde (taustal umbes 25 minutit).

**Poeotsingus (1.9.0):** kaks uut veergu, *Läbimisaeg* ja *ProtonDB* (kui hästi mäng Linuxis ja Steam Deckil töötab). Mõlemat saab järjestada, vormis filtreerida ja otsinguritta tippida, näiteks `deck:verified beat<=10` või `proton:gold`. Nupp *Laadi läbimisajad ja ProtonDB* küsib praeguse otsingu mängude kohta.

- **Paketid mängude kõrval poeotsingus:** kõik Steami komplektpakkumised ja paketid (umbes 49 500) koos mängude arvuga, sellega, mitu neist on teile uued, ja hinnaga uue mängu kohta. Valmis otsingud nagu *Odavaim mängu kohta* või *Kõik kuni 1 €*, koos filtrite ja järjestusega. Esimene laadimine võtab umbes kümme minutit, pärast on loend kohe olemas. (2.1.1)
- **Märkige ja koguge:** märkige mänge ja pakette mõlemas loendis, näiteks kõik 49-sendised, ja *Pane ostukorvi* paneb need koos teie Steami ostukorvi. Enne seda näete loendit tänaste hindadega. Mis teil juba on, mis on juba ostukorvis või märgitud komplektis, jääb välja.
- **Programm ei maksa kunagi:** see ainult täidab ostukorvi. Ostu lõpetate ise Steami lehel.
- **Aus märkus:** komplektide ja hindade laadimist prooviti päris Steamiga. Sisse logitud konto ostukorvi täitmist on seni proovitud ainult jäljendatud Steamiga.

- **Paketikataloog:** vahemälu valikutes on Steami kataloogi all uus plokk. *Hoia kogu paketikataloog vahemälus* küsib Steamilt iga olemasoleva paketinumbri kohta ja hoiab vastuseid failis `steam_cache.db`: kõige poes oleva nimi, hind, sisu ja allahindlus, lisaks see, mida Steam poest väljas olevate pakettide kohta avaldab. Paljude kohta neist ütleb Steam ainult, et need on olemas. (2.1.9)
- **Teie tempos:** käivitate, peatate ja värskendate seda kõigest muust eraldi. Esimene läbimine võtab umbes viis kuni kuus tundi; pärast pausi või taaskäivitust jätkab see samast kohast. See on väljas, kuni te selle sisse lülitate, ja teie valite, kui palju laaditakse.
- **Püsib ise värske:** pakettide kohta, mida nimetab Steami muudatuste loend, küsitakse mõne minuti jooksul uuesti. Lisaks on lühikesed läbimised vahemälu tabeli reegli järgi ja täielik iga 30 päeva järel. Värskendamine ei kustuta kunagi midagi.
- **Komplektide otsing kaasa arvatud:** kui kataloog on sees, kasutab komplektide otsing selle loendit ega laadi enam oma.

## 🔎 Otsing igas veerus (0.5.9)
Igal tabelil on veeru kaupa otsinguväli: tekst, `!word` (ilma), `>20`, `<5`, `5..10`, `a | b` (või).

## Uudised Discordi, Telegrami ja mujale (2.6.0)

Kõik on väljas, kuni selle sisse lülitate, ja kasutate oma kontosid; vahel pole ühtegi ühist teenust. Discord ja Telegram saavad lugeda, mida sinna saadetakse. Aadressid ja tokenid salvestatakse krüptitult ega ilmu kunagi logisse.

- **Veel neli kohta uudistele:** Discord, Telegram, Home Assistant ja teie enda suvaline veebihaak (n8n, Node-RED, Slack …). Sinna lähevad lõpetatud mängud, peatumised, tasuta paketid, Steami sündmused, internetikatkestused ja hommikuaruanne, ka ilma telefonita.
- **Igaüks kasutab oma ligipääsu:** vahepeal pole ühtegi jagatud teenust ja kõik on väljas, kuni te selle sisse lülitate. Aadressid ja tokenid salvestatakse krüptitult ja tehakse logis mustaks.
- **Igal kohal omad reeglid:** millised teated, mängude nimedega või ilma, vaikselt või mitte. Vaikne aeg, kokku kogumine ja päevane piir kehtivad kõigile. Home Assistant ja teie enda aadress võivad saada ka regulaarse elumärgi.
- **Proovige enne, kui usaldate:** igal kohal on testinupp ja see ütleb lihtsate sõnadega, mis viga on. Telegrami vestlus leitakse üles nupuvajutusega. Kui üks teenus hangub, käivad teised ja mängud edasi.

### Discord

1. Discordis: paremklõps oma kanalil → Edit Channel → Integrations → Webhooks → New Webhook.
2. Kopeerige webhooki URL ja kleepige see üles.
3. Saatke prooviteade, siis lülitage sisse.

### Telegram

1. Telegramis kirjutage kasutajale @BotFather /newbot, valige nimi ja kleepige token üles.
2. Avage oma uus bot, puudutage Start ja kirjutage sellele ükskõik mida.
3. Vajutage „Leia minu vestlus“, saatke prooviteade, siis lülitage sisse.

### Home Assistant

1. Home Assistantis avage oma profiil → Security → looge pikaajaline juurdepääsutoken ja kleepige see üles. Viis „webhook“ ei vaja tokenit, ainult webhooki päästiku ID-d.
2. Saatke prooviteade, siis lülitage sisse.
Sündmuse (steam_idle_message) või webhookina saavad teie automaatikad reageerida liigile, pealkirjale ja tekstile.

### Teie enda aadress (veebihaak)

Kõige muu jaoks, mis veebihaaki vastu võtab, näiteks n8n, Node-RED, Slack, Mattermost või teie enda skript. Väljaspool koduvõrku peab aadress algama https-iga.

## 🌐 Brauserilaiendus, mis näitab Steami lehtedel, kui kaugel mäng siin on (2.7.8)

- **Kast mängu lehel:** poes, kogukonnas ja kogumiskaartide juures näete tunde, sihti, saavutusi ja seda, kas mäng käib. Üks klõps käivitab või peatab selle. Kui see on teie tasuta mängude loendis, ütleb kast seda.
- **Väikesed märgised piltidel:** otsingus, loendites ja avalehel kannab iga teie teegi mäng oma tunde. ▶ = käib, ✓ = siht täis.
- **Hind ja madalaim hind (3.2.3):** mängu poelehel, mida teil veel pole, näitab kast tänast hinda, kõigi aegade madalaimat hinda koos päevaga ja nende vahet. Madalaima hinna juures läheb see roheliseks. Selleks on vaja teie enda tasuta IsThereAnyDeali võtit programmi hinnasätetes.
- **Ilma võtmeta:** kast näitab madalaimat hinda, mida programm on ise näinud, ja mis ajast see jälgib. See ei väida, et see oli kõigi aegade madalaim.
- **Seatav:** lülitage see programmis või laienduses välja, näidake seda ka oma mängudel ja valige, kui lähedal madalaimale hinnale kast roheliseks läheb.
- **Mis asjad väärt on (3.6.4):** turuotsingus ja teie inventaris näitab väike märgis iga eseme juures, mida te selle eest pärast tasusid saaksite ja mitu teil on. Väärtused tulevad sellest, mida programm juba teab, nii et täis leht ei maksa Steamile ühtegi küsimust. „≈“ tähistab ligikaudset väärtust kogu turu loendist.
- **Ese, mille leht on lahti:** hind, mida te pärast tasusid saate, mitu teil neid on, muutus 30 päeva ja aasta jooksul, viimase aasta hinnavahemik ja viimase 24 tunni müügid.
- **Teie inventar:** inventari leht näitab, mitu eset teil on ja mida need pärast tasusid sisse toovad.
- **Märgid:** märgi lehel toob üks klõps selle, mida puuduvad kaardid järgmise taseme ja kõrgeima taseme jaoks maksavad. Järgmine nupp avab nende kaartidega Steami enda ostulehe.
- **Ainult vaatab:** laiendus ei osta, müü ega kinnita kunagi midagi, seda teete teie Steamis. Iga osa saab välja lülitada ja te valite, millist summat märgised näitavad ja millisest summast alates need ilmuvad.
- **Ikoon brauseris:** see näitab, mitu mängu käib. Klõpsake seda, et neid näha, üksikuid peatada ja mänguaega käivitada või peatada.
- **Kuidas selle saab:** Sätted → Brauserilaiendus → „Seadista laiendus“ näitab kolme sammu. See töötab Chrome’is, Edge’is, Brave’is, Operas, Vivaldis ja Firefoxis. Laiendust pole veel brauserite poodides, nii et laadite selle kaustast; pärast programmi värskendamist uuendab see end ise. Firefox unustab selle sulgemisel.
- **Privaatne:** see räägib ainult sama arvuti programmiga, oma võtmega. See ei näe ei paroole ega teie Steami sisselogimist ega saa saavutusi avada. Soovi korral tohib see ainult vaadata.

## 🔤 Valige oma font: 60 kaasas, üle 1800 soovi korral juurde (3.6.1)

- **Igale osale oma font:** jaotises „Välimus“ → „Fondid“ valite, millega on kirjutatud tekst, pealkirjad, loendid ja kood. Aken muutub kohe ja üks klõps toob tavalise fondi tagasi.
- **Loend, mis tuleb toime tuhandetega:** iga nimi on kirjutatud oma fondiga, isegi enne, kui te selle laadite. Otsige ja filtreerige liigi, päritolu ja kirja järgi ning proovige oma lauset igas suuruses.
- **Laadige ainult seda, mis meeldib:** 60 fondiperet tulevad programmiga kaasa. Üle 1800 tasuta fondi Google Fontsist saab nupuga „Laadi“ ühekaupa laadida, alati kontrollitult ja koos litsentsiga.
- **Teie enda kogu:** valikuga „Oma kaustad“ näitate programmile oma fondikaustu. Neid ainult loetakse, midagi neis ei muudeta ega kopeerita.
- **Tühje kaste pole:** mida font kirjutada ei oska, näiteks araabia, hindi või jaapani keelt, kirjutab sobiv teine. 19 kirja jaoks tulevad kaasa väikesed Noto fondid juhuks, kui teie süsteemis neid pole.

## 🎲 Fonditäring: uus font iga paari minuti, tunni, päeva, nädala või kuu järel (3.6.6)

- **Üllatus graafiku järgi:** valikuga „Vaheta fonti juhuslikult“ jaotises „Fondid“ loosib aken uue fondi iga 20 minuti, iga 3 päeva järel või kord kuus, nagu soovite. See on väljas, kuni te selle sisse lülitate.
- **Teie reeglid:** valige, millised fondid osalevad (kaasasolevad, lemmikud, selle arvuti omad või kõik), millised liigid ja kas muutub kõik, ainult pealkirjad või iga osa eraldi. Ükski font ei tule teist korda enne, kui kõik on ära olnud.
- **Alati on tagasitee:** „Too minu font tagasi“ teates, salve menüüs või Ctrl+Shift+F toob teie enda fondi kohe tagasi. Need nupud on alati kirjutatud tavalise fondiga, isegi kui täring valis hieroglüüfid.
- **See ei jää jalgu:** osalevad ainult fondid, mis oskavad teie keelt kirjutada, internetist ei laadita midagi ja vahetus ootab, kuni te tipite, kerite või vastate küsimusele. Idlemine ei märka sellest midagi.
- **Proovige fonte oma tekstiga:** jaotises „Fondid“ saab teie proovitekst olla näha loendi igal real („Ka loendis“), koos valmis näidistega tähtede ja sarnaste märkide jaoks nagu 0 ja O. Märkige parimad tärniga.
- **Omad lehed:** sätete lõpus on nüüd „Fondid“ ja selle all „Keeled“. Keeli tuuakse ja eemaldatakse otse seal, teise aknata, ja murded saavad oma loendi.
