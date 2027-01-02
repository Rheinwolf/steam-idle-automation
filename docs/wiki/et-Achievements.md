# Saavutused 🏆

> Saavutused on **vaikimisi väljas**. Nende avamine on teie otsus – paljud mängijad peavad seda oma profiilis petmiseks ja mõni mäng reageerib sellele.

## Režiimid

- **Ainult saavutused:** programm käib saavutustega mängud läbi ja avab need, mänguaega idlemata (5-sekundiline seanss mängu kohta).
- **Saavutuste vaade iga mängu kohta** (0.6.7): paremklõps mängul › *Saavutused …* näitab iga saavutust koos avamise määraga. Avage või **lukustage uuesti** üksikuid saavutusi.
- **Loomulik avamine** (0.6.8): enne kõige levinumad saavutused (avamise määr maailmas), nende vahel juhuslik paus – näeb välja nagu päris mängimine, mitte 50 trofeed ühe sekundiga.

## Sätted

| Säte | Tähendus |
|---|---|
| Mänge korraga (`achievements_max_parallel`) | eraldi mänguajast, vaikimisi 1 |
| Kõige rohkem mängu kohta (`achievements_max`) | `0` = kõik |
| Paus vahel (`achievements_delay_seconds`) | sekundeid kahe saavutuse vahel |
| Juhuslik kuni (`achievements_delay_max_seconds`) | loomuliku avamisega: juhuslik paus kahe väärtuse vahel |
| Loomulik järjekord (`achievements_natural`) | levinud enne |
| Järjekord (`achievements_order`) | edenemine, enim/vähim saavutusi, enim avamata, nimi, juhuslik |

## Avamise tempo nagu läbimängimisel (1.5.4)

Saavutuste režiimile: järjekord ja pausid järgivad päris läbimängimist, mitte kindlat sekundite arvu. Iga mäng jääb kogu oma ajaks avatuks ja hoiab oma kohta. Mõeldud teie enda konto üksikmängija saavutustele; välistusloend (mitmikmängud ja pettusevastase kaitsega mängud) kehtib edasi.

- **Järjekord ja pausid ülemaailmsetest avamismääradest:** levinud saavutused enne, ja mida haruldasem on järgmine, seda pikem paus. Määrate tunnid mängu kohta või keskmised minutid saavutuse kohta.
- **Või nagu sõbra avalik profiil:** sama järjekord ja pausid nagu sõbra avamisaegades, soovi korral kiiremini. Saavutused, mida sõbral pole, ja mängud, mida profiil ei näita, järgivad ülemaailmseid määrasid või jäävad lukku – teie valik.
- **Vaikimisi välja lülitatud, iga väärtus seatav:** uus sätete rühm *Avamise tempo (nagu läbimängimisel)* juhusliku kõikumise, lühima ja pikima pausi ja reaalajas eelvaatega (`ach_pace_*` failis `config.json`). Välistusloend kehtib endiselt, peatatud käitus jätkub hiljem ja Steam näitab nagu alati tegelikku avamiskuupäeva.

## Avamise tempo päris profiilide järgi (2.5.4)

- **Mitu profiili:** malliks saab olla kuni viis avalikku profiili. Rakendus võtab esimese sobiva või kõige rohkemate saavutustega profiili. Vahele jäävad profiilid, mis on privaatsed, millel on liiga vähe avamisaegu või mis said enamiku saavutusi samal hetkel.
- **Sobib teie ajaga:** võtke järjekord ja pausid või ainult järjekord ning venitage või kahandage kogu mall soovitud tundidele. Saavutused, mis profiilil puuduvad, võivad minna vahele sinna, kuhu nende ülemaailmne määr sobib. Soovi korral ei avata öösel midagi.
- **Eelvaade mängu kaupa:** „Tempomall“ mängu saavutustes näitab järjekorda, pausi ja eeldatavat aega, enne kui midagi juhtub. Igal mängul võib olla oma profiil.
- **Alles hoitakse vähe:** ainult saavutuste nimed ja sekundid nende vahel, ei nime, SteamID-d ega kuupäeva. Pausil olnud mäng jätkab sama malliga, ka võrguühenduseta (30 päeva, seatav, kustutatav vahemälu lehel).

## Kaotatud 100%: lõpetatud mängud, mis said uusi saavutusi (3.2.0)

Arendaja lisab saavutusi mängu, mille ammu lõpetasite, ja mäng langeb vaikselt alla 100%. Programm peab teie täiuslikud mängud meeles, võrdleb neid Steamiga ja annab teada, kui see juhtub. Web API võtmega küsitakse Steamilt endalt; ilma selleta loetakse ainult Steami kliendi faile selles arvutis, seega ilmuvad mõned muudatused hiljem.

- **Programm valvab teie täiuslikke mänge:** kui arendaja lisab saavutusi mängule, mille ammu lõpetasite, või lähtestab mõned, langeb mäng vaikselt alla 100%. Nüüd saate teate ja loend näitab, mis mäng see oli, millal see juhtus ja mitu saavutust puudub.
- **Tagasi 100% juurde:** valite, kas saavutuste režiim võtab sellised mängud kohe ette, ootab mõne päeva või jätab need teile. Nupp loendis annab pärast küsimust üle ühe mängu või kõik.
- **Parandatud:** kord lõpetatud mängu ei vaadanud saavutuste režiim enam kunagi, nii et hilisemad saavutused jäid igaveseks lukku.
- **Kõik on seatav:** kui tihti see vaatab, millest teatatakse ja mitmest uuest saavutusest alates, Steami pere mängud, teated arvutis ja telefonis.
- **Android ja iPhone:** sama loend samade nuppudega saavutuste lehel ja avalehel kohe, kui mõni mäng on lahti.

## Kiireimad 100%, juhendite otsing ja saavutused läbi aja (1.6.5)

- **Milline mäng on peaaegu valmis?** *Kiireimad 100%* ülevaates ja statistikas reastab teie lõpetamata mängud selle järgi, kui palju on veel ees, avamata saavutuste ülemaailmsete avamismäärade põhjal. Vaev on punktide arv mängude võrdlemiseks, mitte tundide arv.
- **Juhend igale saavutusele:** *Otsi juhendit* avab otsingu täpselt selle saavutuse kohta Steamis, Google’is, DuckDuckGos, Bingis, YouTube’is või teie enda aadressil.
- **Saavutused ajas:** tulpdiagramm statistikas näitab teie avamisi päeva, nädala, kuu või aasta kaupa, koos parima päeva ja järjestikuste päevadega. API võtmega tulevad ajad Steamist, ilma selleta Steami kliendi failidest selles arvutis. Kõik valikud on sätetes (`ach_fast_*`, `ach_guide_*`, `ach_chart_*`).

## Loendid

Vahekaardid **Kõik / Avamata / Valmis / Kontrollitud / Vahele jäetud**. *Kontrollitud* on mängud, kus polnud midagi avada (nt serveris kaitstud saavutused).

- **Kaitstute uuesti proovimine:** saavutuste vahekaartidel on uus nupp kaitstute uuesti proovimiseks, nagu vahele jäetute oma tasuta pakettides. See saadab iga nimetuse vahekaardilt *Kontrollitud* tagasi vahekaardile *Avamata* ja järgmine saavutuste käitus võrdleb seda uuesti Steami praeguse loendiga. Saavutusi, mille Steam märgib kaitstuks (ainult server), ei saa endiselt avada ükski tööriist – uuesti proovimine aitab, kui mängu värskendati või midagi varem ebaõnnestus. (0.9.4) Alates 0.9.6 ilmub nupp *🔁 Proovi uuesti ▾* ainult vahekaardil *Kontrollitud*, eraldi ja ilma arvuta; selle menüü pakub kõiki kaitstud nimetusi ja üksikut nimetust proovitakse uuesti paremklõpsuga.
- **Litsentsi pole:** pärast tasuta nädalavahetust, tagasimakset või laenu jääb mäng loendisse, kuid Steam seda enam ei käivita. Sellised mängud loetakse kontrollituks, mitte ei ebaõnnestu igas käituses, ja tulevad ise tagasi, kui need teil jälle olemas on. (1.7.5)
- **Käitus liigub edasi:** Steam ei ava saavutusi DLC-st, mida teie kontol pole, ja programm koputas ikkagi igaühele neist. Nüüd küsib see enne Steamilt, jätab need välja, märgib mängu tehtuks, kui kõik muu on valmis, ja annab selle koha järgmisele. Välja jäetakse ka saavutused, mille arendaja on arhiivinud. (2.4.5)
- **„Puuduvad DLC-d“:** nupp saavutuste loendi kohal näitab iga sellist DLC-d koos mängu, saavutuste arvu ja hinnaga. Tasuta DLC avaneb Steamis ühe klõpsuga; programm ei osta ega lisa kunagi midagi ise. (2.4.5)
- **Tuleb ise tagasi:** kui DLC on kontol, 10 minutit pärast selle avamist Steamis või 7 päeva pärast on mäng jälle tegemata. Seda kõike saab muuta või välja lülitada. (2.4.5)
- **Pärast keeldumist pausi pole:** kui Steam lükkab saavutuse tagasi, ei oota programm enam enne järgmist. (2.4.5)
- **Ridade numbrid:** arv kõige vasakul näitab kohta loendis nii, nagu see praegu kuvatakse. See on ainult abiks kerimisel ega järjesta midagi; järjekord tuleb menüüst. Sätetes välja lülitatav. (1.7.6)

## Kaitstud saavutused

Mõni mäng hoiab saavutusi oma serverites. Programm loeb Steami skeemi (`appcache/stats/UserGameStatsSchema_<id>.bin`) ja jätab need vahele, mitte ei proovi üha uuesti. Mängud, millest Steam keeldub (nt käivitusviga), jäetakse praeguses käituses vahele.

## Arvud ette teada

API võtmega näete iga mängu avatud ja kõigi saavutuste arvu korraga ning 100% mängud jäetakse automaatselt vahele. Ilma võtmeta on arvud ainult mängudel, mis Steamil juba vahemälus on.

**Kaks saavutuste arvu** (1.0.9): *Kogu teek* loeb teie kõigi mängude kõiki saavutusi. *Nagu Steami profiilis* jätab välja mängud, millel on poes märge „Steam is learning about this game“ – neid Steam profiili saavutuste vitriinis ega lõpetatud mängudes ei arvesta. Lülitage kumbki sisse või välja sätetes loomuliku avamise kõrval. Esimene kontroll loeb ühe poelehe iga 2 sekundi järel ja jäetakse siis meelde (`profile_features_cache.json`). Mänge, millel enam poelehte pole, ei saa kontrollida ja need loetakse kaasa. Alates 1.1.3 näitavad sätted, kui kaugel kontroll on, ja *Alusta kontrolli uuesti …* kustutab vahemälu täielikult ja kontrollib iga mängu uuesti. Alates 1.1.3 loetakse iga mängu poeleht; „üle 100 saavutuse“ või kogumiskaardid ei tõesta, et mäng arvesse läheb.

**Kogu Steami kataloog** (1.1.9): kui kogu Steami kataloogi vahemälus hoidmine on sees, kontrollib rakendus mitte ainult teie teeki, vaid iga Steami rakendust – teie enda mänge enne, siis ülejäänuid. Uued mängud on siis saabudes juba teada. *Värskenda kataloogi* küsib ainult uusi ja muutunud rakendusi (ka ise kord päevas), *Ehita kataloog uuesti …* kustutab failid `steam_catalog.json` ja `profile_features_cache.json` ning alustab nullist. Esimene täielik läbikäik võtab taustal umbes kaks päeva. Vajab teie Web API võtit ja SteamID64.

**Kõik kataloogis** (1.2.0): kataloog hoiab ka iga rakenduse poe üksikasju – liik (mäng, demo, DLC, mod, tarkvara, heliriba …), hind, allahindlus ja kas sellel on saavutusi või kogumiskaarte. Saavutuste arve ja Steami profiili kontrolli küsitakse ainult saavutustega rakenduste kohta. *Kataloogi statistika* näitab kogusummasid.

**Steami profiili kontroll katab jälle kogu kataloogi (enne arvud, 429 aeglustab)** (1.2.8): mänge, mille pood märgib saavutustega mängudeks, kontrollitakse ka siis, kui täpne arv on veel teadmata, ja kontroll võtab kaasa kogu kataloogi niipea, kui arvud on käes, ootamata poe üksikasju.

**Saavutuste potentsiaal** (1.2.0): saavutuste vahekaart näitab nüüd ka seda, mitu saavutust teil võiks olla, kui iga tasuta pakett oleks lunastatud ja iga saavutus selles avatud (*Potentsiaal …*: teie saavutused, tasuta paketid, mida teil veel pole, nende saavutused, kogusumma, mis on veel avamata ja enim saavutustega tasuta paketid). Juba olemasolevad rakendused loetakse ühe korra.

**Tabel: mis on kogu Steamis võimalik** (2.2.1): **Kõik ühe pilguga:** saavutuste vahekaardi väikesel tabelil on kolm rida: *Teek*, *Koos kõigi tasuta pakettidega* ja *Iga mäng Steamis*. Igaüks näitab mänge, nende saavutusi, seda, mis teil juba on, ja veerus *Steam arvestab* osa, mis jõuab teie profiilile. Iga rida sisaldab selle kohal olevat. **Väljamõeldud arve pole:** viimane rida vajab vahemälus Steami kataloogi; seni ütleb see seda, mitte ei näita nulli. Kuni mänge on kontrollimata, tähendab *≥* „vähemalt“. Mängud, mida enam ei müüda, jäetakse välja ja märkus ütleb, mitu saavutust see on. **Seatav:** nupp *Tabel* voldib selle kokku ning veerud, enam mitte müüdavad mängud ja demod on sätetes lülitatavad. Madalas aknas on loend eespool, klõps nupul näitab tabelit ikkagi.

## Statistika ja saavutuste redaktor (1.3.7)

Paremklõps mängul → statistika muutmine avab mängu kogu statistika: nimi, praegune väärtus, vaikeväärtus ja mängu seatud piirid. Puudutage rida, tippige uus väärtus (sobivad `1 000`, `1,5` ja `1.5`) ja vajutage *Salvesta*. Enne kui midagi Steami läheb, kontrollib programm mängu reegleid: alla miinimumi, üle maksimumi või varasemast väiksem väärtus, kui see tohib ainult kasvada, blokeeritakse; suurem hüpe, kui mäng ühe salvestusega lubab, või väga suur muutus näitab hoiatust. 🔒 tähistab kaitstud statistikat (seda tohib muuta ainult mängu server), ⌀ keskmisi määrasid (ainult lugemiseks).

Enne iga salvestamist lähevad vanad väärtused andmekausta alamkausta `stats_backups/<AppID>/`; *Varukoopia …* paneb need tagasi. *Lähtesta kõik …* (lülitage see enne sätetes sisse) lähtestab kogu statistika, soovi korral ka kõik saavutused – seda Steam tagasi võtta ei saa. Kõik valikud on jaotises *Sätted → Statistika ja saavutuste redaktor*; vt [sätete ülevaade](et-Settings-Reference).

## Saavutuste rühmad eesmärkidega (2.5.9)

- **Vahekaart „Rühmad“:** paremklõpsake mängu → saavutused → „Rühmad“. Iga värskendus, DLC või klass, mille Steam rühmana loetleb, saab oma rea ribaga, sellega, mis on veel ees, ja sellega, mis on kättesaamatu.
- **Eesmärk rühma kohta:** 50%, lihtne arv või 0, et rühm rahule jätta. „Ava kuni eesmärgini“ avab täpselt nii palju, vaikimisi kõige levinumad enne.
- **Käitus peab sellest kinni:** kui iga rühm on oma eesmärgi täitnud, märgitakse mäng tehtuks ja selle koht läheb järgmisele. Uus eesmärk avab selle uuesti.
- **Ka käsitsi:** puuduva DLC saavutused ja arhiivitud saavutused on märgitud 🧩-ga ja jäävad välja, kui avate neid ise, nagu käitus juba tegi.
- **Aus tulemus:** programm vaatab pärast salvestamist uuesti järele ja ütleb, mitu Steam välja jättis, tagasi lükkas või tagasi võttis.
