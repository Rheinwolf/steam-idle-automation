# Lisätyökalut

Idlauksen lisäksi ohjelmassa on pieni työkalupakki. Suurin osa siitä on kohdassa **⚙ Asetukset** tai välilehdellä **🎁 Ilmaispaketit**.

## 🃏 Keräilykortit (0.7.1)
Idlaa pelejä, joista voi vielä pudota kortteja, ja tarkistaa merkkisivusi 20 minuutin välein (`cards_check_minutes`). Oletuksena 4 peliä kerralla (`cards_parallel`). Tarvitsee Ilmaispakettien kirjautumisen.

1.6.1: **Kerää kortteja omassa järjestyksessäsi:** seitsemän järjestystä (vähiten kortteja jäljellä, vähiten pelattu, satunnainen …) ja valinnainen lämmittely, joka pitää ensin monta peliä käynnissä rinnakkain, kunnes niiden kortit voivat pudota.

### Kaikki avoinna olevat keräilykortit yhdellä kierroksella ja viesti, kun kortti on saapunut (3.0.4)

- **Yksi toisensa jälkeen:** peliaikaluettelon vieressä oleva painike ”Keräilykortit” käy läpi kaikki pelit, joissa on vielä kortteja. Alle 3 tunnin pelit lämpenevät ensin yhdessä, sitten kukin on käynnissä yksin viimeiseen korttiinsa asti, suljetaan, ja seuraava alkaa. Useammalla pelillä yhtä aikaa Steam antaa tuskin yhtään korttia.
- **Näet, kun kortti on saapunut:** jokainen peli näyttää, montako korttia on jäljellä ja suunnilleen milloin seuraava tulee. Luettelo säilyttää saapuneet nimineen ja aikoineen, ja puhelimesi saa viestin: jokaisesta kortista, jokaisesta valmiista pelistä, vain lopuksi tai ei koskaan. Puhelinsovelluksessa on sille sivu, joka myös käynnistää ja pysäyttää kierroksen.
- **Peliaika ja saavutukset odottavat sillä välin** ja jatkavat sitten itsestään, joten niille ei sinä aikana kerry tunteja. Jos et halua sitä, poista käytöstä ”Keskeytä sillä välin Peliaika ja Saavutukset”; kortit tulevat silloin hitaammin.
- **Omat lukusi säilyvät:** jos olit jo muuttanut pelien määrää tai lämmittelyä, valittuna on ”Omat lukuni”. Kaikki muut saavat vaihtoehdon ”Yhtenä kierroksena (suositus)” neljän yhtäaikaisen pelin sijaan.

### Korttivahti (3.3.1)

- Uuden pelin mukana tulee usein keräilykortteja, eikä kukaan kerää niitä, ennen kuin joku painaa käynnistystä. Korttivahti lukee merkkisivusi muutaman tunnin välein ja käynnistää keräämisen itse. Se tarvitsee verkkokirjautumisen (sessionid ja steamLoginSecure). Jos pysäytät sen käsin, nuo pelit jätetään rauhaan, kunnes kortteja tulee lisää.
- **Pois käytöstä, kunnes haluat sen:** valitse, kuinka usein se katsoo, kerääkö se vai kertooko vain, lasketaanko kaikki avoinna olevat kortit vai vain uudet, monenko on odotettava ja meneekö käynnissä oleva peliaika edelle.
- Kortit vaativat yli kahden tunnin peliajan, ja silloin oikeus hyvitykseen päättyy. Kun hyvityssuoja on päällä, vahti odottaa; käsin käynnistäminen ottaa aina kaikki pelit.
- **Myös Androidissa ja iPhonessa:** keräilykorttien sivu kertoo, milloin tietokone viimeksi katsoi, milloin se katsoo uudelleen ja miksi se odottaa. Myös kaikki asetukset ovat siellä.

## 🛒 Tavaraluettelo ja kauppapaikka (1.6.1)
- **Tavaraluettelo ja kauppapaikka** (keräilykorttien vieressä): kaikki Steam-esineesi, halvin tarjous Steamin maksujen jälkeen, niiden jalokiviarvo ja tuottaako myynti vai jalokivet enemmän. Merkit näyttävät, mitkä kortit puuttuvat ja mitä ne maksavat. Omia myynti-ilmoituksiasi verrataan halvimpaan tarjoukseen.
- **Puuttuvat kortit vaihtobotilla:** merkkiluettelo näyttää, mitä puuttuvia kortteja SteamCardExchangen botilla on varastossa. Avaa sarja, ja jokaisesta puuttuvasta kortista näkyy varasto ja hinta krediitteinä. Ne vain näytetään ja linkitetään, sovellus ei koskaan lähetä vaihtotarjousta. Yksi pyyntö kattaa kaikki pelit ja säilytetään 6 tuntia. Se tehdään vain, kun pyydät sitä, ilman kirjautumista tai tilitietoja. Suodatin, rajat ja automaattinen haku ovat säädettävissä (`market_trade_*`). (1.9.1)
- **Myynti vain suostumuksesi jälkeen:** se on pois käytöstä, kunnes sallit sen. Sitten näet tarkan luettelon hintoineen ja vahvistat sen, ja Steam kysyy vielä kerran omassa puhelinsovelluksessaan. Yksi kappale jokaista esinettä ja kaikki kiiltokortit jäävät, kalliit esineet asetetaan myyntiin vain yksi kerrallaan, päiväraja on olemassa, eikä myyntiä, jonka vastaus katosi, koskaan toisteta.
- **Säädettävissä:** hintasääntö, alin hinta, tauot, rajat ja muuta (`market_*`, `cards_order`, `cards_warmup_*` tiedostossa `config.json`). Testattu esimerkkitiedoilla, ei vielä oikealla myynnillä Steamissä.

### Lisää korteille ja kauppapaikalle (1.8.9)
- **Korkein ostotarjous:** tavaraluettelo näyttää, mitä joku maksaisi esineestä juuri nyt. *Myy ostotarjouksiin* myy heti tuohon hintaan, mutta vasta asettamastasi osuudesta halvimmasta tarjouksesta alkaen (oletus 70 %).
- **Uudet hinnat omille myynti-ilmoituksillesi:** ohjelma laskee uudet hinnat hintasääntösi mukaan ja näyttää vanhan ja uuden rinnakkain. Vain vahvistamasi muutetaan. Asetat, kuinka paljon hinta saa laskea ja minkä ikäisenä ja mistä erosta alkaen siihen kosketaan.
- **Lisäkorttipakat:** uusi välilehti näyttää, mille peleille voit tehdä pakkoja, montako jalokiveä ne maksavat ja kannattaako se. Tee ja avaa pakkoja suoraan siellä, esikatselun ja suostumuksesi jälkeen. Koska kumpaakaan ei voi perua, molemmat ovat pois käytöstä, kunnes sallit ne.
- **Testattu vain esimerkkitiedoilla:** mitään tästä ei ole vielä kokeiltu oikealla Steam-tilillä. Aloita yhdellä halvalla esineellä.
- **”Ei kirjautunut”, vaikka olet:** Steam antaa yhteisösivuilleen oman kirjautumisensa. Ohjelma hakee sen nyt itse kirjautumisikkunansa kautta; ennen se lähetti kaupan kirjautumisen, jonka Steam siellä hylkää. Korttien keruulla ja tapahtuma-avustajan ilmaisten aletavaroiden laskurilla oli sama syy. Jos ohjelmalla ei ole vielä tallennettua kirjautumisikkunaa, kirjaudu kerran uudelleen.

### Tavaraluettelo omana sivunaan (1.9.3)
- **Kaikki yhdessä luettelossa:** pääikkunan uusi sivu *Tavaraluettelo* näyttää kaikki Steam-tavaraluettelosi yhdessä: kortit, taustat, hymiöt, lisäkorttipakat ja peliesi esineet. Jokaisesta näkyy arvo Steamin maksujen jälkeen, luettelona tai peleittäin summattuna, mukana suodattimet pelille, lajille, tilalle ja hinnalle.
- **Tyhjennä kaikki:** *Myy kaikki näkyvissä olevat* asettaa myyntiin kaiken, mitä suodattimesi jättää jäljelle. Sitä ennen näet jokaisen esineen, kappalemäärän ja sen, mitä saat maksujen jälkeen; ilman suostumustasi mitään ei myydä. Tilistä riippuen Steam haluaa sen jälkeen jokaiselle myynti-ilmoitukselle vahvistuksen puhelinsovelluksessaan. Ohjelma kertoo sen, mutta ei voi tehdä sitä puolestasi.
- **Suosikit pysyvät turvassa:** *Suojaa / poista suojaus* estää esineen myymisen, muuttamisen jalokiviksi ja avaamisen. *Älä koskaan myy tämän pelin esineitä* jättää pois kokonaisen pelin. Asettamaasi hintaa (oletus 2) kalliimmat esineet asetetaan myyntiin vain yksi kerrallaan.
- **Omat säännöt:** alin hinta, säilytettävät kappaleet, lajit, päivärajat, tauot, sarakkeet ja kaksoisnapsautus asetetaan suoraan sivulla. Kauppapaikkaikkuna säilyttää omat, varovaisemmat sääntönsä. Luettelon voi tallentaa CSV-tiedostona.
- **Testattu vain esimerkkitiedoilla:** mitään tästä ei ole vielä kokeiltu oikealla Steam-tilillä. Aloita yhdellä halvalla esineellä.

### Koko kauppapaikan hintahistoria (2.4.4)
- **”Koko kauppapaikan hintahistoria” (oletuksena pois käytöstä):** Lataa, mitä kukin noin 460 000 esineestä on maksanut olemassaolonsa ajan: omat esineesi ensin, hitaasti ja ilman kirjautumistasi. Siihen menee suunnilleen kuudesta seitsemään viikkoa käyntiaikaa ja noin puoli gigatavua; ohjelma laskee molemmat ennen aloittamista. Se jatkuu jokaisen uudelleenkäynnistyksen jälkeen, sen voi keskeyttää, ja se odottaa, kun tavaraluettelosi tai kauppapaikan luettelo latautuu. Laajuus, järjestys, ajanjakso, tahti ja koko ovat valittavissa.
- **”Kuinka usein päivitetään”:** Omilla esineilläsi (päivittäin) ja koko kauppapaikalla (7 päivän välein, oli 30) on nyt kummallakin oma välinsä, päivittäisestä vuosittaiseen tai vain käsin. Ennen kuin koko kauppapaikka ladataan joka päivä, ohjelma varoittaa luvuin: noin 14 Gt latausta kuukaudessa.
- **Kerran ladattu, ilmaiseksi jatkettu:** Sen jälkeen jokainen kauppapaikan luettelon päivitys lisää uuden hinnan. Kauppapaikkanäkymässä on 30 päivän sarake, ja kaavio avautuu kysymättä Steamiltä uudelleen.

### Vaihda ylimääräisiä keräilykortteja kaverien kanssa (2.6.5)
- **”Korttivaihdot” tavaraluettelossa:** Sovellus vertaa ylimääräisiä korttejasi kaveriesi julkisiin tavaraluetteloihin ja luettelee vaihdot yksi yhteen, aina sama peli ja sama laji. Muita ihmisiä voit lisätä heidän vaihtolinkillään.
- **Se vain katselee:** Sovellus ei koskaan lähetä, hyväksy tai vahvista tarjousta. Se näyttää tarkan luettelon ja avaa Steamin vaihtosivun selaimeesi; kokoat, lähetät ja vahvistat tarjouksen itse. Viesti keskusteluun on valmiina kopioitavaksi.
- **”Vaihda kortteja” asetuksissa:** Mitä kumpikin saa saada, montako kappaletta jää, kiiltokortit, valmiit merkit, hintaraja, ohitettavat pelit ja tauko kahden tavaraluettelon välillä. Kapeassa ikkunassa tavaraluettelo näyttää nyt luettelon katkenneiden välilehtien sijaan.

### Seurantalista ja hintahälytys Steam-markkinoille (2.6.1)
- **”Seurantalista” tavaraluettelossa:** Lisää siihen esineitä oikealla napsautuksella, omasta tavaraluettelostasi tai koko kauppapaikalta, tai kauppapaikan sivun linkillä. Jokaiselle valitset alimman ja ylimmän toivehinnan, nousun tai laskun prosentteina, ajanjakson ja oman tarkistusvälin.
- **Se vain kertoo:** Hälytys ei koskaan osta tai myy mitään ja kysyy Steamiltä ilman kirjautumistasi. Se soi kerran, on taas valmiina, kun hinta on palannut, ja tulee tietokoneelle ja puhelimeen. Hiljaisena aikana se odottaa sen päättymistä.
- **”Hintahälytys” asetuksissa:** Kuinka usein se tarkistaa, mikä hinta ratkaisee, montako tarkistusta peräkkäin tarvitaan, muistutukset, hiljainen aika ja tauko kahden kysymyksen välillä. Kovassa kuormituksessa se hidastaa itse.

### Tavaraluettelo muistaa kaiken (2.3.8)
- **Sisältö ja hinnat säilyvät:** Tavaraluettelosivu avautuu heti sillä, mitä se viimeksi tiesi, myös ilman verkkoa tai kirjautumista. Vanhat hinnat muuttuvat harmaiksi katoamisen sijaan. Mitään ei koskaan myydä vanhalla hinnalla; Steamiltä kysytään ensin uudelleen.
- **”Hintahistoria”:** Napsauta esinettä oikealla, niin saat sen kaavion myytyine kappaleineen, 30 päivän suuntasarakkeen ja viennin CSV-muodossa. ”Arvo ajan mittaan” näyttää päivä päivältä, minkä arvoinen tavaraluettelosi oli.
- **”Koko kauppapaikka” (oletuksena pois käytöstä):** Panee noin 460 000 esinettä hintoineen ja tarjouksineen välimuistiin ja tekee niistä haettavia. Se kysyy hitaasti ja ilman kirjautumistasi, muistaa paikkansa, ja sen voi keskeyttää. Kaikki rajat ovat valittavissa.

### Päiväkirja tavaraluettelolle (2.4.0)
- **Jokaisella esineellä on historia (oletuksena pois käytöstä):** Kun se on otettu käyttöön, jokainen tavaraluettelon luku kirjaa päivineen ja kellonaikoineen, mikä on uutta, poissa, mitä on enemmän tai vähemmän ja mikä on kalliimpaa tai halvempaa. Peliä, jonka tavaraluetteloa Steam ei anna, ei lasketa kadonneeksi. Aikaa ennen käyttöönottoa ei voi ottaa kiinni.
- **”Historia”:** Uusi näkymä luettelee kaikki muutokset; ”Mitä oli tiettynä päivänä” näyttää, mitä omistit minä tahansa päivänä ja minkä arvoista se silloin oli. Napsauta esinettä oikealla ja valitse ”Määrä ja hinta ajan mittaan”, niin saat sen kaavion, luettelon ja CSV-viennin.
- **Sinä päätät, kuinka kauan:** 3, 7, 14 tai 30 päivää, 3 tai 6 kuukautta, 1 vuosi, kaikki tai oma päivämäärä; kaikille esineille tai yhdelle. Lyhyempi aika kysyy ennen vanhempien merkintöjen poistamista. Tavaraluettelo voidaan lukea itsestään 24 tunnin välein, joten yhtään päivää ei jää väliin.
- **Kaaviot** hinnoista ja arvosta tarjoavat nyt myös 3, 7 ja 14 päivää sekä 6 kuukautta.

### Myy koko tavaraluettelo omaan tahtiisi (3.2.5)

- **Sinä määräät tahdin:** ennen myynnin alkua esikatselu kysyy, kuinka usein esine asetetaan myyntiin: 5, 10, 15, 30 tai 60 sekunnin välein tai mikä tahansa luku 2 sekunnista 1 tuntiin (oletus 10). Se näyttää heti, kuinka kauan kaikki kestää ja milloin se on valmis.
- **Jotta Steam Guard pysyy mukana:** pidä halutessasi pidempi tauko tietyn esinemäärän jälkeen, odota, kun liian monta myynti-ilmoitusta on vielä vahvistamatta, ja valitse järjestys (kuten luettelossa, kallein tai halvin ensin, peli kerrallaan). Vahvistaminen jää sinulle, Steam-sovellukseen.
- **Tauko milloin vain:** palkki näyttää, mitä asetetaan myyntiin, milloin seuraava esine tulee ja kuinka kauan vielä kestää. Voit pitää tauon, jatkaa, pysäyttää tai vaihtaa tahtia kesken kaiken. Jo myyntiin asetettu pysyy myynnissä.
- **Android ja iPhone:** tietokoneen myydessä aloitussivu näyttää saman taukoineen, pysäytyksineen ja tahteineen. Puhelin ei koskaan aloita myyntiä eikä koskaan vahvista sellaista.

## 🧩 Osta puuttuvat kortit (3.2.7)
Laskee, montako kutakin korttia tarvitset vielä valitsemaasi merkkitasoon asti, ja avaa Steamin sivun oikeat luvut valmiiksi täytettyinä. Painat siellä painiketta itse; ohjelma ei koskaan osta mitään.

- **Oikea määrä kutakin korttia:** tason 5 merkkiin tarvitset viisi kutakin. Kun sinulla on 5 korttia 10:stä, saat viisi kutakin puuttuvaa ja neljä kutakin jo omistamaasi. Ylimääräiset kappaleet ja merkkisi jo saavutetut tasot vähennetään.
- **Yksi sarja tai monta kerralla:** valitse sarjat käsin tai ota ehdotus, esimerkiksi vain aloittamasi sarjat, vain pelit tietyllä tuntimäärällä, vain niin ja niin monta sarjaa tai vain budjettiin asti. Sarjat, joissa on yksi hyvin kallis kortti, voi jättää pois.
- Tarkista hinnat Steamissä ja paina siellä painiketta. Steam tekee ostotarjouksia, ja Steam-lompakossasi on oltava riittävästi rahaa. Ostamiasi kortteja ei voi myydä eikä vaihtaa viikkoon. Vielä avoimia ostotarjouksia ei lasketa tässä mukaan.
- **Mistä sen löytää:** painike ”Osta puuttuvat kortit” tavaraluettelossa, ilmaistyökalujen joukossa ja ikkunassa *Tavaraluettelo, merkit ja kauppapaikka*. ”Steamin ostoskoriin” avaa Steamin sivun kaikki valmiiksi täytettynä; jos se ei mahdu yhdelle sivulle, sivut seuraavat toisiaan.
- **Myös Androidissa ja iPhonessa:** ”Osta puuttuvat kortit” tilastoissa ja keräilykorttien sivulla. Tietokone laskee, puhelin avaa Steamin sivun selaimessaan, jossa sinun on oltava kirjautuneena.
- **Kaikkien, ei vain kymmenen ensimmäisen:** tietokone lukee nyt vähitellen kaikkien sopivien sarjojen hinnat, oli puhelin auki tai ei. Se kysyy Steamilta riittävän hitaasti, joten pitkä luettelo kestää muutaman tunnin. Uudelleenkäynnistyksen jälkeen se jatkaa siitä, mihin jäi. (3.9.8)
- **Vanha hinta pysyy näkyvissä päivämäärän kanssa:** aiemmin se katosi kuuden tunnin jälkeen ja oli taas ”hinta ei tiedossa”. Ostoskoria ei edelleenkään koskaan täytetä vanhojen hintojen mukaan, vaan tietokone kysyy ensin Steamilta uudelleen. (3.9.8)
- **Näet, kuinka pitkällä ollaan:** tietokone ja puhelin näyttävät esimerkiksi ”120/507” ja kertovat, miksi jokin hinta vielä puuttuu. (3.9.8)
- **Ensin aloitetut valmiiksi:** lista näyttää nyt vain sen, mitä kunkin sarjan seuraavasta merkistä puuttuu, joten 22 kortista sarjaa kohti jää kourallinen. Laskelma valittuun merkkitasoon asti on yhden napautuksen päässä. (4.0.1)
- **Järjestä mielesi mukaan:** vähiten puuttuvia kortteja, halvimmat, eniten pelatut tai nimen mukaan, nyt myös puhelimessa. (4.0.1)
- **Mitä siitä saa:** sivu kertoo, montako merkkiä ja suunnilleen paljonko rahaa seuraava Steam-taso vaatii ja montako XP:tä kaikki avoimet sarjat antavat yhteensä. Valmiit sarjat ja kortit, joita voi vielä saada ilmaiseksi, lasketaan erikseen. (4.0.1)

## 🏅 Steam-tasosi ja halvin tie ylöspäin (3.3.5)

- **Missä olet:** Ilmaispaketit-välilehden ikkuna ”Steam-taso” näyttää tasosi, XP:si ja kuinka monta puuttuu. Se kertoo myös, mistä XP:si tulevat ja mitä korkeampi taso antaa: lisää tilaa kaverilistalle, uuden esittelytilan joka kymmenes taso ja lisäkorttipakkoja useammin.
- **Halvin tie ylöspäin:** valitse seuraava taso, seuraava täysi kymmen tai oma tasosi. Ohjelma poimii merkit, joiden puuttuvat kortit maksavat vähiten, panee ensin ne, jotka voit tehdä ilmaiseksi jo omistamillasi korteilla, ja laskee hinnan yhteen.
- **Sinun sääntösi:** hintaraja yhdelle merkkitasolle ja toinen kaikelle yhteensä, kuinka korkealle merkki saa nousta, kiiltokortein tai ilman. Pelit, joista putoaa sinulle vielä kortteja, jätetään pois, ellet halua niitä mukaan.
- **Mitään ei osteta itsestään:** Steamin oma sivu avautuu puuttuvine kortteineen, ja sinä painat siellä painiketta. Ennen seuraavaa ostosta kyseinen sarja luetaan uudelleen, joten mitään ei osteta kahdesti.
- **Myös Androidissa ja iPhonessa:** kirjaston sivu ”Steam-taso” näyttää tason, tavoitteen ja luettelon. Puhelimet, jotka saavat ohjata tietokonetta, voivat panna sen kysymään Steamiltä uudelleen ja etsimään halvempia sarjoja. Tietokoneella valitset, mitkä puhelimet näkevät sen.
- Se tarvitsee Steam Web API -avaimesi ja julkisen profiilin sekä korttitietä varten kirjautumisesi Steamin verkkosivustolla. Halutessasi ohjelma katsoo säännöllisesti ja kertoo jokaisesta uudesta tasosta; se on pois käytöstä, kunnes otat sen käyttöön.
- **Ei enää sanatonta tyhjää luetteloa (3.7.5):** jos tie seuraavalle tasolle ei tarjoa mitään, työpöytäsovellus ja puhelinsovellus kertovat nyt, miksi ja mikä auttaa, esimerkiksi koska merkkisi ovat valmiit tai koska peleistä putoaa vielä ilmaisia kortteja. Jos Steam rakentaa sivun taas uusiksi, ne kertovat senkin.

## 🩺 Steam-tarkistus huomaa, kun Steam muuttaa jotakin (3.3.7)

- **Mitä se tekee:** Steam rakentaa joskus sivunsa uudelleen sanaakaan sanomatta, ja silloin jokin tämän ohjelman luettelo jää tyhjäksi. Ilmaispaketit-välilehden ikkuna ”Steam-tarkistus” esittää Steamille ne 26 kysymystä, jotka ohjelma muutenkin esittää, ja näyttää kustakin, onko vastaus odotetunlainen ja mikä sitä tarvitsee.
- **Se kertoo, mikä todella on vialla:** Onko Steam muuttanut jotakin, onko kirjautumisesi vanhentunut, eikö Web API -avaintasi hyväksytä, onko profiilisi yksityinen vai onko Steam hetken poissa pelistä? Jokaisella rivillä on selitys selkokielellä ja tieto siitä, mitä voit tehdä.
- **Kopioitava raportti:** yksi painike kopioi tuloksen tekstinä, jotta korjaus voi alkaa oikeasta paikasta. Siinä ei ole avainta, tilin nimeä eikä mitään vastauksistasi.
- **Itsestään, jos haluat:** ohjelma katsoo säännöllisesti ja kertoo, kun Steam vastaa toisin, ja uudelleen, kun se taas toimii. Se puhuu vasta, kun toinen katsominen löytää saman, joten lyhyt yskähdys jää hiljaiseksi. Pois käytöstä, kunnes otat sen käyttöön.
- **Myös Androidissa ja iPhonessa:** kirjaston sivu ”Steam-tarkistus” näyttää jokaisen rivin, huomiota vaativat ensin. Puhelimet, jotka saavat ohjata tietokonetta, voivat käynnistää tarkistuksen. Tietokoneella valitset, mitkä puhelimet näkevät sen.
- Se vain lukee: mitään ei osteta, myydä tai muuteta. Kysymykset, jotka tarvitsevat avaimesi tai kirjautumisesi, jätetään pois, kun sellaista ei ole, ja voit poistaa valinnan jokaisesta.

## 💖 Toivelista ja tarjoushälytys (0.7.5)
*Toivelista …* Ilmaispaketit-välilehdellä: toivelistasi päivän hintoineen, alennuksineen ja alen päättymisaikoineen. **Tarjoushälytys** tarkistaa N tunnin välein (`wishlist_check_hours`) ja kirjoittaa lokirivin, kun peli saavuttaa vähimmäisalennuksesi (`wishlist_min_discount`, oletus 50 %) tai hintarajasi (`wishlist_max_price`). Jokaisesta hinnasta ilmoitetaan kerran.

### Toivehinnat toivelistallesi (3.3.3)

- **Nimeä hintasi:** jokainen toivelistasi peli voi saada oman hinnan, vähimmäisalennuksen tai ehdon ”vain alimmassa hinnassaan”. Kun se täyttyy, saat siitä tiedon. Kaikki muut pelit noudattavat yleisiä sääntöjäsi, ja yksittäiset pelit voi vaientaa.
- **Onko se todella halpa?** Luettelo näyttää alimman hinnan tämän päivän hinnan vieressä. Omalla ilmaisella IsThereAnyDeal-avaimellasi se on alin hinta, jonka Steam on koskaan pyytänyt; ilman sitä ohjelma käyttää itse näkemiään hintoja.
- **Kerrotaan kerran ja ajoissa:** viesti tietokoneelle, puhelimeen ja halutessasi Discordiin ja vastaaviin, jokaisesta tarjouksesta kerran. Halutessasi saat myös muistutuksen joitakin tunteja ennen tarjouksen päättymistä. Tähän asti siitä oli vain rivi lokissa. Ohjelma ei koskaan osta mitään.
- **Myös Androidissa ja iPhonessa:** kirjaston sivu ”Toivelista ja tarjoushälytys” näyttää hinnat, alimmat hinnat ja tarjouksen päättymisen, mukana haku ja suodattimet. Puhelimet, jotka saavat ohjata tietokonetta, voivat asettaa siellä toivehintoja. Tietokoneella valitset, mitkä puhelimet näkevät luettelon, eikä puhelin säilytä mitään.

## 📅 Julkaisukalenteri (2.8.1)
Näyttää, milloin Steam-toivelistasi pelit ilmestyvät, ja kertoo sinulle ennen kuin se tapahtuu. Steam ilmoittaa joillekin peleille tarkan päivän ja toisille vain kuukauden, neljänneksen tai vuoden; ne ovat kuukauden alla, koska kalenteri ei koskaan keksi päivää. Kirjautumista ei tarvita, mutta toivelistan on oltava julkinen tai Web API -avain syötettynä.

- **Toivelistasi kalenterina:** *Ilmaispaketit → Julkaisukalenteri* näyttää jokaisen pelin sen ilmestymispäivän kohdalla kuvineen, kuukausi kerrallaan tai luettelona lähtölaskennan kera. Yksi napsautus avaa kauppasivun.
- **Kertoo ajoissa:** saat viestin edellisenä päivänä, kun peli on ilmestynyt, kun päivämäärä julkistetaan ja kun se siirtyy. Tietokoneella, puhelimessa ja halutessasi Discordissa ja muissa. Yksittäiset pelit voi mykistää.
- **Ei koskaan keksi päivää:** jos Steam nimeää vain kuukauden, vuosineljänneksen tai vuoden, peli on kuukauden alapuolella eikä keksityn päivän kohdalla.
- **Ota se mukaan:** kaikki tarkat päivät voi tallentaa kalenteritiedostona Google-kalenteriin, Outlookiin tai puhelimeen. Kirjautumista ei tarvita, mutta toivelistan on oltava julkinen tai Web API -avain syötettynä.

## 📰 Peliesi uutiset (3.2.4)
Peliesi tekijöiden päivitystiedot ja uutiset sellaisina kuin Steam julkaisee ne. Kirjautumista tai avainta ei tarvita. Steamiltä kysytään peli kerrallaan: usein niistä, joita pelaat, harvoin muista.

- **Yksi luettelo kaikille peleillesi:** painike ”Peliesi uutiset” sivulla *Tilastot* näyttää omistamiesi pelien päivitystiedot ja ilmoitukset, uusimmat ensin. Vain päivitystiedot, vain lukemattomat, vain tähdellä merkityt pelit tai haku. Luet tekstin suoraan sovelluksessa, omalla kielelläsi siellä, missä tekijät ovat kääntäneet sen. Käynnissä olevan pelin napsauttaminen oikealla avaa sen omat uutiset.
- **Kertoo, kun haluat:** anna suosikkipeleillesi tähti, niin saat viestin jonkin uuden ilmestyessä tietokoneelle, puhelimeen ja halutessasi Discordiin ja vastaaviin. Useat julkaisut kootaan yhdeksi viestiksi.
- **Hellävarainen Steamille:** ei kirjautumista eikä avainta. Sovellus kysyy peli kerrallaan, enintään 240 kertaa tunnissa: usein siitä, mitä pelaat, harvoin muista. Suuressa kirjastossa kestää päivän tai kaksi, ennen kuin jokaisesta pelistä on kysytty kerran. Kuinka usein ja mistä peleistä, on säädettävissä.
- **Android ja iPhone:** sama luettelo avautuu sovelluksen sivulta *Kirjasto*, ja jokainen pelisivu johtaa omiin uutisiinsa. Yhdellä laitteella luettu on luettu kaikilla.

## 🔑 Lunasta avaimia (0.7.4)
Liitä monta Steam-avainta kerralla; ohjelma lunastaa ne yksitellen ja noudattaa Steamin rajaa. Tulosluettelo (`keys_redeemed.json`) tallentaa avaimet vain **peitettyinä**.

## 💾 Pelitallennukset (0.7.8)
Luettelee jokaisen pelin, jolla on Steam Cloud -tallennuksia tällä tietokoneella. Varmuuskopioi valitut tai kaikki pelit ZIP-tiedostoina, säilytä N uusinta peliä kohti (`savegame_keep`), palauta mikä tahansa varmuuskopio. Ennen jokaista palautusta nykyiset tiedostot varmuuskopioidaan ensin. Tallennusten siirto toiselle tietokoneelle: kopioi varmuuskopiokansio, valitse se siellä, palauta.

**Tallennuspaikat Steam Cloudin ulkopuolella (1.3.9):** Ludusavi-tietokannan avulla (avoin manifesti, ladataan pyydettäessä, välimuistissa, päivitetään viikoittain ETagilla) ikkuna löytää tallennuksia myös AppDatasta, Documents-kansiosta, pelikansiosta ja rekisteristä. Jokainen paikka tallennetaan siirrettävässä muodossa (`<winAppData>/…`), joten palautus toimii toisella tietokoneella. Valinnat: mitkä pelit, tallennus-/asetuspaikat, muut järjestelmät, Proton, rekisteri, turvajarrut, lisää pelikansioita – perusnäkymä ja ”Lisäasetukset”. Lisenssi: Ludusavi Manifest MIT, tiedot PCGamingWiki CC BY-NC-SA 3.0.

**Pelitallennusten muokkain (1.4.1):** *✏ Muokkaa tallennusta…* avaa valitun pelin tallennustiedostot ja muuttaa yksittäisiä arvoja: JSON, INI/CFG, XML, plist, SQLite, Unity PlayerPrefs rekisterissä ja gzip-/zlib-pakatut tallennukset omassa muodossaan, kaikki muu heksana (etsi lukuja ja tekstiä, korjaa tavuja). Vain muuttuneet arvot kirjoitetaan, muu pysyy tavulleen samana. Ennen jokaista tallennusta tiedosto kopioidaan kansioon `savegames/editor/<AppID>/` (*Kumoa* tuo sen takaisin); jos peli muutti tiedostoa sillä välin, mitään ei kirjoiteta. Sulje peli ensin. 22 valintaa (`save_editor_*`).

**Uusi päävälilehti *💾 Pelitallennukset* (1.4.7):** kirjastosi jokainen peli yhdessä luettelossa ja vieressä tältä tietokoneelta löytyneet tallennukset (Steam Cloud -kansiot ja Ludusavin paikat): lähde, tiedostot, koko, viimeisin muutos ja tähän asti tehdyt varmuuskopiot. Hae nimellä tai AppID:llä, näytä kaikki pelit, vain ne, joilla on tallennuksia, tai vain ne, joilla ei ole, ja lajittele nimen, viimeisimmän muutoksen, koon tai AppID:n mukaan – idlasipa mikä tahansa. *✏ Muokkaa tallennusta…*, *💾 Varmuuskopioi nyt*, *📂 Avaa kansio* ja *Näytä paikat* koskevat valittua peliä; *📄 Avaa mikä tahansa tiedosto…* avaa tallennuksen, jota haku ei löytänyt. Ennen pelitallennusten muokkain oli neljän napsautuksen takana kohdassa *Asetukset → Lisät → Pelitallennukset*. *✏ Muokkaa tallennusta…* avaa muokkaimen heti kyseiselle pelille, *🗂 Pelitallennukset …* avaa varmuuskopioikkunan peli valmiiksi valittuna. Lisäksi: hae automaattisesti välilehden avautuessa, luettele myös muiden kuin kirjaston pelien tallennukset, näytä varmuuskopiot, ja mitä kaksoisnapsautus tekee (muokkaa, näytä paikat, avaa kansio, varmuuskopioi). Tallennetaan tiedostoon `config.json` (`savetab_*`).

**Pelitallennukset selkokielellä, huijausvalikko ja modit (1.5.7):**
- **Rahaa siansaksan sijaan:** raha, kokemus, keksit tai orbit näkyvät selkeinä arvoina pikapainikkeineen (+1 000 000, ×10, Maksimi), mukana valmiita huijauksia kuten ”korjaa kaikki” tai ”kaikki taidot”. Ensimmäiset pelit: Euro Truck Simulator 2, American Truck Simulator, Cookie Clicker, Geometry Dash, Buckshot Roulette, Farming Simulator 17.
- **🎮 Huijaukset ja selkokieli:** tämä Pelitallennukset-välilehden uusi painike luettelee myös koodit, konsolikomennot ja käynnistysasetukset, jotka peleillä on itsellään (GTA IV, Skyrim, Fallout 4, Half-Life 2 …, yhteensä 20 peliä), ja panee valmiin tallennuksen paikalleen (Tomb Raider 2013, Just Cause 2).
- **Modit omasta GitHub-tietovarastostaan:** asennus, päivitys ja poisto yhdellä napsautuksella, ensimmäisenä Buckshot Mod Menu. Asennusohjelma käynnistetään vain, kun sen tarkistussumma täsmää GitHubin ilmoittamaan.
- **Vain offline:** verkkopelit ja huijauksenestoa käyttävät pelit pysyvät lukittuina. Jokainen tallennus varmuuskopioidaan ennen muutosta ja luetaan sen jälkeen uudelleen. Rekka-arvot tarkistettiin oikeilla tallennuksilla, mutta ei vielä käynnissä olevassa pelissä. Valinnat: `cheats_*` tiedostossa `config.json`, omat pelikuvaukset mukaan lukien.

**Muiden kuin Steam-pelien tallennukset, turvallisemmat rekisteritallennukset (2.5.5):**
- **Muut kuin Steam-pelit:** Välilehti *Pelitallennukset* löytää nyt myös itse Steamiin lisäämiesi pelien ja nimeämissäsi kansioissa olevien pelien tallennukset. Se katsoo ne Ludusavi-tietokannasta (noin 2 700 peliä, joita ei ole Steamissä, sekä ne, jotka ovat olemassa myös muualla).
- **Omat pelit:** Kaikelle, mitä mikään luettelo ei tunne, syötä nimi ja valitse kansiot tai tiedostot. Varmuuskopiointi ja palautus toimivat kuten muissakin peleissä. Kokonaiset levyt ja kansiot, kuten Tiedostot, hylätään.
- **Rekisteritallennukset palautetaan turvallisesti:** Ennen palautusta myös nykyiset rekisteriavaimet varmuuskopioidaan nyt, ja kysymys luettelee avaimet. Vain avaimet, jotka tietokanta liittää tähän peliin, kirjoitetaan; kaikki muu varmuuskopiossa jää pois. Jos yksi varmuuskopion osa on rikki, mitään ei muuteta lainkaan.
- **Ei enää puolikkaita arvoja:** Unity-pelit tallentavat joitakin lukuja epätavallisessa muodossa, jonka varmuuskopiot ennen leikkasivat kahtia. Nyt ne säilyvät tavu tavulta. Uusia valintoja: myös kaikkien käyttäjien avaimet, säilytä uudemmat arvot vai palauta täsmälleen, kokoraja. Protonin kautta Linuxissa käynnissä olevien pelien rekisteritallennuksia ei vielä kateta.

### Pelitallennukset varmuuskopioituvat itsestään (3.3.4)

- **Pelaa, lopeta, tallessa:** kun lopetat pelin pelaamisen, ohjelma kopioi sen tallennukset. Se vertaa niitä ensin edelliseen varmuuskopioon, joten mitään ei kopioida kahdesti, kun mikään ei ole muuttunut.
- **Se siivoaa jälkensä:** peliä kohti säilyy viisi automaattista varmuuskopiota tai niin monta kuin haluat. Voit asettaa myös iän ja rajan niiden viemälle tilalle. Uusin säilyy aina, eikä käsin tekemiäsi varmuuskopioita koskaan poisteta näin.
- **Sinun sääntösi:** kaikki pelit, vain jotkin tai kaikki paitsi jotkin. Halutessasi se varmuuskopioi myös pelin käynnistyessä tai muutaman minuutin välein pelatessasi. Painike ”Varmuuskopioi muuttuneet” tekee sen heti kaikille peleille. Kuulet siitä vain, kun jokin menee pieleen, jokaisen varmuuskopion jälkeen tai et koskaan.
- **Myös Androidissa ja iPhonessa:** kirjaston sivu ”Pelitallennukset” näyttää, millä peleillä on varmuuskopioita, miltä ajalta ja kuinka suuria. Puhelimet, jotka saavat ohjata tietokonetta, voivat käynnistää varmuuskopioinnin sieltä. Yhtään tiedostoa ei koskaan mene puhelimeen, ja varmuuskopiot palautetaan vain tietokoneella.
- Se toimii ohjelman ollessa käynnissä peleille, jotka käynnistät Steamin kautta. Macissa Steam ei kerro, mikä peli on käynnissä, joten siellä toimii vain painike. Se on pois käytöstä, kunnes otat sen käyttöön asetuksissa.

## 💽 Levytila ja asennukset (0.7.6)
Jokainen Steam-kirjastokansio vapaine tiloineen, jokainen asennettu peli koon ja viimeisen pelipäivän mukaan, *Avaa kansio*, *Poista asennus Steamissä*. **Jäänteet** (varjostinvälimuisti, Workshop-tiedostot, poistuneiden pelien kesken jääneet lataukset) menevät vain **roskakoriin** – niitä ei koskaan poisteta lopullisesti, eikä koskaan pelikansiota.

### Mitkä pelit voivat lähteä, kun asema on täynnä (3.4.0)

- **Idlaus ei ole pelaamista:** Steam kirjoittaa ”viimeksi pelattu: tänään” jokaiseen idlattuun peliin. Ohjelma vähentää ensin oman idlauksensa, joten näet, mihin et todella ole koskenut vuosiin.
- **Vain niin monta kuin tarvitaan:** kerrot, montako gigatavua pitäisi olla vapaana. Ohjelma merkitsee siihen juuri riittävästi pelejä, ensin suuret, joita et ole pitkään aikaan pelannut, ja laskee sitä ennen mukaan sen, minkä Steam unohti poistaa.
- **Asennuksen poistaa Steam:** sinä valitset, Steam kysyy vielä kerran jokaisesta pelistä. Luettelo näyttää, millä peleillä on pelitallennuksen varmuuskopio, ja yksi painike tekee puuttuvat ensin. Voit idlata peliä asentamatta sitä.
- **Sinun sääntösi:** varoita tietyn gigatavumäärän tai aseman osuuden alittuessa; ehdota ensin suurimpia, pisimpään pelaamattomia tai vähiten pelattuja; äskettäin pelatut, uudet ja usein pelatut pelit jäävät; yksittäiset pelit ja asemat voi jättää pysyvästi pois.
- **Myös Androidissa ja iPhonessa:** kirjaston sivu ”Vapauta tilaa” näyttää jokaisen aseman ja saman luettelon. Puhelimet, jotka saavat ohjata tietokonetta, voivat suojata pelin. Mitään asennusta ei voi poistaa puhelimesta.
- Luettelo on ikkunan ”Asennus ja levytila” välilehdellä ”Vapauta tilaa”. Viesti lähes täydestä asemasta on pois käytöstä, kunnes otat sen käyttöön asetusten kohdassa ”Vapauta tilaa täysiltä asemilta”. Vain tämän ohjelman kirjaama idlaus voidaan vähentää.

## 🗂 Järjestä kokoelmat (0.8.0, valinnainen)
Luo ylimääräisiä Steam-kokoelmia rastittamiesi sääntöjen mukaan: lajityyppi, peliaikaryhmät, asennetut, ilmaiset lisenssit, 100 % saavutuksista. **Oletuksena mitään ei tapahdu.** Omiin kokoelmiisi ei koskaan kosketa – ohjelma kirjoittaa vain kokoelmia, joiden nimessä on sen oma etuliite (`SIA · `). Steamin on oltava suljettuna; ensin tehdään varmuuskopio, ja *Palauta varmuuskopio* kumoaa kaiken.

### Kokoelmat, jotka täyttyvät itse sääntöjen mukaan (1.5.3)
- **”Kaikki demot”, ”kaikki 100 % saavutuksilla”, ”kaikki vähintään 90 % arvosanalla”:** kohdassa *🏷 Järjestä kokoelmat* jokainen sääntö pitää yhden Steam-kokoelman täytettynä – tai yhden jokaista lajityyppiä, päätunnistetta, arvosanaa, tyyppiä, julkaisuvuotta tai kehittäjää kohti.
- **Mallit ja sääntömuokkain:** 16 valmista sääntöä kohdassa *Mallista* tai omasi 28 ehdosta (tyyppi, lajityyppi, tunnisteet, arvosana, saavutukset, peliaika, hinta, Steam Deck, omat kokoelmat …), yhdistettynä valinnalla ”kaikki” tai ”vähintään yksi”. Vähimmäiskoko, ”vain 20 parasta” ja poikkeukset ovat kohdassa *Lisäasetukset*; osuvien pelien määrä näkyy elävästi.
- **Ei mitään ilman esikatselua ja varmuuskopiota:** esikatselu nimeää jokaisen pelin, joka tulee (＋) tai lähtee (−), vain muuttuneet kokoelmat kirjoitetaan, ja varmuuskopiota verrataan ensin alkuperäiseen. Niin kauan kuin kaupan tietoja puuttuu, kirjoittaminen on lukittu. Omiin kokoelmiisi ei koskaan kosketa.
- **Kokoelmasäännöissä (1.9.0):** läpipeluuaika, siitä pelaamasi osuus, päivät viime pelikerrasta ja ProtonDB ovat uusia ehtoja, joten ”Steam Deck -vahvistettu ja alle 10 tuntia” on yksi sääntö. Uusia malleja ovat muun muassa *Hallittu* (100 % saavutuksista ja pelattu pidempään kuin läpipeluu kestää) ja *Kesken jätetyt* (aloitettu, ei päätökseen viety ja kuukausia koskematta). ProtonDB:ltä kysytään yksi peli kerrallaan ja vain peleistä, jotka täyttävät kaikki muut ehdot. Vastaukset säilytetään. Niin kauan kuin jokin arvio puuttuu, kokoelmien kirjoittaminen pysyy lukittuna, jottei yksikään peli putoa pois vahingossa. Läpipeluuajat tulevat IGDB:stä omalla ilmaisella avaimellasi tai itse kirjoittamistasi ajoista.

## 🧹 Steam-jäänteet
Poistaa tyhjät `shadercache`-kansiot ja poistettujen pelien orvot rekisteriavaimet (oletuksena päällä, `cleanup_steam_leftovers`). Painikkeet *Siivoa Steam-jäänteet nyt* ja *Käynnistä Steam uudelleen*.

## 👥 Steam-tilit (1.5.9)
- **Yksi napsautus kirjautumisen sijaan:** *Asetukset → Steam-tilit* luettelee tilit, jotka tämän tietokoneen Steam jo muistaa. Ohjelma pysäyttää käynnissä olevan, sulkee Steamin, asettaa toisen tilin ja käynnistää Steamin uudelleen. Salasanoja ei koskaan lueta, kysytä eikä tallenneta.
- **Jokaisella tilillä omat tietonsa:** valmiit pelit, Ilmaispakettien historia, peliajan ja saavutusten asetukset, poissulut, Web API -avain ja kaupan kirjautuminen kuuluvat yhdelle tilille ja palaavat, kun sinä palaat. Valitset, mitä pidetään erillään. Jos toinen ohjelma vaihtaa, toinen seuraa.
- **Mitään ei katoa:** kaksi Steam-asetusta varmuuskopioidaan ennen jokaista vaihtoa ja palautetaan, jos jokin epäonnistuu, kaatumisen keskeyttämä vaihto viedään loppuun seuraavalla käynnistyksellä, ja sen jälkeen ohjelma tarkistaa, kuka todella kirjautui.
- **Vaihdon jälkeen** mikään ei oletuksena käynnisty; halutessasi se, mikä oli käynnissä ennen, tai se, mikä oli viimeksi käynnissä tuolla tilillä. Kohdassa *Lisäasetukset*: odotusajat, varmuuskopioiden määrä, offline-tila, Steamin käynnistys pienennettynä, kirjautumisnimien näyttäminen (`account_*` tiedostossa `config.json`).
- Lisää tili: valitse Steamissä ”Vaihda käyttäjää” (ei ”Kirjaudu ulos”), kirjaudu kerran sisään ja rastita ”Muista minut”.

## 🎪 Steam-tapahtumat (1.6.2)
- **Mitä on meneillään ja mikä on vielä avoinna:** *Asetukset → Steam-tapahtumat* näyttää nykyisen Steam-alen, montako sen ilmaista esinettä sinulla jo on, mitä tänään tehtiin ja tulevien alejen, festivaalien ja Next Festin päivät.
- **Ensin muistutus:** oletuksena ohjelma vain kertoo, tällä tietokoneella ja puhelimessa, ja jokainen viesti tulee kerran. Jos sallit sen, se käy löytöjonosi läpi joka päivä, mutta vain silloin, kun ale antaa siitä jotakin, ja tauko jokaisen pelin jälkeen. Se ottaa myös päivän ilmaisen tarran, jos alessa on sellainen.
- **Ei koskaan rahaa, pisteitä tai ääniä:** mitään ei osteta, pisteitä ei käytetä, ja äänestys Steam-palkinnoissa pysyy sinulla. Jonon pelit lasketaan sen jälkeen katsotuiksi. Jos Steam muuttaa jotakin, ohjelma sanoo sen ja pysähtyy arvaamisen sijaan.
- **Paljon valintoja** kohdassa *Lisäasetukset*: mikä jono, montako päivässä, tauko, kellonaika, mitkä viestit, montako päivää ennen (`event_*` tiedostossa `config.json`). Molemmat ohjelmat jakavat edistymisen, joten mitään ei tehdä kahdesti. Tarkistettu simuloidulla Steamillä; kirjautumisen vaativat vaiheet eivät ole vielä olleet käynnissä oikealla tilillä.
- Puhelin tarvitsee sovellusversion 1.6.2 ja näyttää viestin tietokoneohjelman kielellä. Apuri toimii molempien ohjelmien ikkunoissa, ei palvelintilassa.

## 📸 Kuvakaappaukset ja Workshop-tiedostot yhdessä ikkunassa (1.6.3)
- **Tämän tietokoneen jokainen kuvakaappaus:** peleittäin lajiteltuna, mukana esikatselu, haku, suodattimet ja koko. Pelien nimet tulevat tietokoneeltasi, joten tämä toimii myös ilman verkkoa.
- **Poistaminen turvaverkon kanssa:** Steamin on oltava suljettuna, ohjelma kysyy ensin, ja jokainen kuva menee varmuuskopio-ZIPiin. Yksi napsautus tuo kaiken takaisin, myös merkinnän Steamin luetteloon.
- **Vie ja lisää:** tallenna kuvat ZIPinä tai kansiona selkein nimin tai laita omat PNG- ja JPG-kuvasi Steamin kuvakaappausluetteloon. Ohjelma ei lataa eikä julkaise mitään, sen teet itse Steamissä.
- **Workshop:** jokainen ladattu kohde nimineen, kokoineen ja tiloineen: ajan tasalla, uudempi versio odottaa, puuttuu, poistettu Workshopista. Enää asentamattomien pelien jäänteet menevät kysymyksen jälkeen roskakoriin.
- **Valinnat:** `shots_*` ja `workshop_*` tiedostossa `config.json`. Tähän mennessä testattu vain keksityillä Steam-kansioilla, ei oikealla.

### Kuvakaappaukset kopioituvat itsestään omaan kansioosi (3.3.8)

- **Paina F12, jatka pelaamista, löydä se taas:** Steam piilottaa kuvakaappaukset kansioihin, joiden niminä on numeroita. Kun lopetat pelaamisen, ohjelma panee jokaisesta uudesta kopion kansioosi, luettavalla nimellä kuten ”Half-Life 2 2026-12-28 21-04-10.jpg” ja oma kansio peliä kohti.
- **Siinä samalla varmuuskopio pilveesi:** valitse kansio, jota Proton Drive, OneDrive tai muu palvelu pitää ajan tasalla, niin kuvat päätyvät myös sinne. Ohjelma itse ei lähetä mitään.
- **Alkuperäiset pysyvät ennallaan:** Steamin kansiota vain luetaan, eikä sinun kansiostasi koskaan poisteta tai korvata mitään. Jo paikalla olevaa kuvaa ei kopioida kahdesti, eikä pois heittämäsi kopio palaa.
- **Sinun sääntösi:** kaikki pelit, vain jotkin tai kaikki paitsi jotkin; järjestettynä pelin, vuoden tai kuukauden mukaan; myös kuvat, jotka sinulla jo on, tai vain uudet. Ohjelma jättää asemalle tilaa, 1000 Mt, ellet valitse toisin, ja puhuu vain, kun jokin menee pieleen.
- **Myös Androidissa ja iPhonessa:** kirjaston sivu ”Kuvakaappaukset” näyttää, montako kuvaa kustakin pelistä on ja monestako on kopio. Puhelimet, jotka saavat ohjata tietokonetta, voivat käynnistää uusien kopioinnin. Pienet esikatselukuvat puhelimessa ovat pois käytöstä, kunnes sallit ne tietokoneella, koska kuvakaappauksissa voi näkyä keskusteluja tai nimiä.
- Se toimii ohjelman ollessa käynnissä ja on pois käytöstä, kunnes otat sen käyttöön asetusten kohdassa ”Kopioi kuvakaappaukset automaattisesti” tai ikkunassa ”Kuvat ja Workshop”. Piilotettujen pelien kuvat jätetään pois, ellet halua niitä.

## 🖼️ Koko Steam-kaupan kuvat ennakkoon (1.7.4)
- **Koko kauppa levylläsi:** asetusten valinta lataa kaikkien Steam-kauppasivujen kuvat yhteen tiedostoon. Kauppahaku ja Ilmaispaketit näyttävät silloin kuvansa heti, myös ilman internetiä. Oletuksena pois käytöstä.
- **Tiedät koon ennen aloittamista:** ohjelma lataa muutaman oikean kuvan ja kertoo, paljonko tilaa ja aikaa loput vaativat. Mitattu joulukuussa 2026 koko kaupalle: noin 12 Gt tavallisessa koossa, 3 Gt pienenä, 25 Gt suurena, useita tunteja taustalla.
- **Sinä valitset:** koko kauppa, vain kirjastosi tai vain toivelistasi; pelit, DLC:t, demot ja muut; kuvien koko, kansio, raja gigatavuina, nopeus ja kellonaika (`spic_*`). Se pitää tauon, kun pelaat itse.
- **Pysäytä ja jatka:** keskeytä milloin vain, uudelleenkäynnistyksen jälkeen se jatkaa siitä, mihin jäi. Molemmat ohjelmat jakavat tiedoston eivätkä koskaan lataa samaa kuvaa kahdesti. Poistaminen kysyy aina ensin.
- **Enemmän muistia kuville:** 256 Mt 64:n sijaan, enintään 8 Gt (`qt_pic_memory_mb`).

## 🗃️ Vuosikatsaus (1.9.8)
- **Tietokoneesi henkilöstökansio:** tilastosivun painike *Vuosikatsaus* avaa kansion, jossa on viisi sivua: Kellokortti, Vuorot, Työtehtävät, Kunniamaininnat, Todistus. Jokaisen sivun voi tallentaa kuvana.
- **Vain mikä on todistettu:** se laskee kirjatut ajot ja Steamin avausajat, ei arvioi mitään ja kertoo, mistä päivästä alkaen tietoja on. Ensimmäisellä käynnistyksellä se lukee vanhemmat ajot ohjelman omasta lokista. Jos Steam-tilejä on useita, se jättää sen pois, koska loki ei kerro, kenen ajo oli.
- **Molemmat ohjelmat kirjaavat sen:** mikä peli oli käynnissä milloin ja milloin ilmaispaketti lunastettiin, säilyy nyt pysyvästi datakansiossa, yhdessä pienessä tiedostossa vuotta kohti (`play_history_2026.json`). Se pysyy tietokoneellasi.
- **Kuusi valintaa:** esimerkiksi pelien määrä luettelossa, pelien nimien piilottaminen tai selkeät lauseet silmäniskun sijaan.

**Steam Replay (2.6.8)**

- **Kuudes sivu, ”Steam Replay”:** Vuosikatsaus näyttää nyt myös, mitä Steam itse laski: tunnit, pelit, saavutukset, päivät peräkkäin, tunnit kuukausittain ja pelatuimmat pelit, sen rinnalla, mitä sovellus kirjasi.
- **Mitään ei arvioida:** Steam laskee 1. tammikuuta – 14. joulukuuta kaikilla laitteillasi, sovellus vain sen, minkä se käynnisti tällä tietokoneella. Sivu kertoo sen. Jos Steam ei anna lukuja, se kertoo syyn, ja painike avaa Replayn Steamin omalla sivulla.
- **Huomautus suoraan:** Lukemista testattiin oikeilla julkisilla Replay-katsauksilla. Yksityinen Replay vaatii Steam-kirjautumisesi tai Web API -avaimesi; sitä on tähän mennessä testattu vain simuloidulla Steamillä.

## 🏆 Palkintokaappi harvinaisimmille saavutuksillesi (3.4.3)

- **Harvinaisimmat ensin:** Steam näyttää saavutuksen harvinaisuuden vain peli kerrallaan. ”Palkintokaappi” kokoaa koko kirjastosi avatut saavutukset yhteen luetteloon, mukana niiden pelaajien osuus, joilla kukin on.
- **Pisteet:** mitä harvinaisempi, sitä enemmän: 1 piste siitä, mikä kaikilla on, 100 pistettä kohdalla 1 %, 1000 pistettä kohdalla 0,1 % ja sen alla. Näet myös, montako sinulla on rajoihin 1 %, 5 %, 10 %, 25 % ja 100 % asti.
- **Kolme luetteloa:** saavutukset, pelit pisteineen ja harvinaisimpine saavutuksineen sekä viime aikoina lisätyt. Voit hakea niistä ja tallentaa ne CSV-taulukkona.
- **Halutessasi ilman tämän ohjelman apua:** kytkin ”Vain pelit ilman tämän ohjelman apua” jättää pois jokaisen pelin, jossa saavutustila on ollut käynnissä. Jäljelle jäävän olet todella ansainnut.
- **Viesti harvinaisesta, jos haluat:** valitset, monestako prosentista alkaen ja koskeeko se kaikkia pelejä vai vain ilman apua pelattuja. Pois käytöstä, kunnes otat sen käyttöön.
- **Myös Androidissa ja iPhonessa:** kirjaston sivu ”Palkintokaappi” näyttää samat luettelot ja kytkimen. Puhelin ei tallenna niistä mitään.
- Avaat sen painikkeella ”Palkintokaappi” sivulla ”Tilastot”. Se tarvitsee Web API -avaimesi, ja pelitietojesi on oltava Steamissä julkisia. Suuresta kirjastosta kysytään vähitellen taukoja pitäen; myöhemmin vain peleistä, joissa on uusia saavutuksia. Yksittäiset pelit ja pelit, joissa on tuhansia saavutuksia, voi jättää pois.

## 📚 Pura häpeäpinosi (3.4.4)

- **Mikä vielä odottaa:** ”Häpeäpino” jakaa koko kirjastosi näihin ryhmiin: Ei koskaan koskettu, Pelaan parhaillaan, Jäänyt kesken, Pelattu läpi, Hallittu, Luovutettu, Ei lopu koskaan.
- **Vain todella pelattu lasketaan:** idlaus vähennetään, eikä tämän ohjelman avaamia saavutuksia lasketa. Peli, jossa on 100 % mutta jota kukaan ei koskaan pelannut, jää pinoon.
- **Mitä pelata seuraavaksi loppuun:** pelit valitsemassasi järjestyksessä, kukin jäljellä olevine aikoineen. Näet myös, montako tuntia koko pino vie ja milloin se on purettu omalla tahdillasi.
- **Sinun sanasi ratkaisee:** voit asettaa pelin tilan ja läpipeluuajan käsin, jättää yksittäisiä pelejä pois ja tallentaa luettelot CSV-taulukkona.
- **Viestejä vain, jos haluat:** kun olet pelannut pelin läpi, ja kerran viikossa tai kuukaudessa pinon kuulumiset. Molemmat ovat pois käytöstä, kunnes otat ne käyttöön.
- **Myös Androidissa ja iPhonessa:** kirjaston sivu ”Häpeäpino” näyttää samat luettelot. Puhelin, joka saa ohjata, voi myös asettaa pelin tilan. Puhelin ei tallenna niistä mitään.
- Avaat sen painikkeella ”Häpeäpino” sivulla ”Tilastot”. Steamiltä ei kysytä sitä varten mitään. Läpipeluuajat tulevat IGDB:stä omalla ilmaisella avaimellasi tai sinulta; ilman niitä se näyttää silti, mihin et koskaan koskenut.

## 📥 Steamin lataukset yhdellä silmäyksellä (3.4.6)

- **Mitä ladataan, mikä odottaa ja miksi:** ”Steamin lataukset” näyttää jokaisen pelin, joka ei ole ajan tasalla, sekä kuinka pitkällä se on, nopeuden ja jäljellä olevan ajan, ja pitää luetteloa valmistuneista.
- **Idlaus ei enää estä päivityksiäsi:** ellet salli sitä Steamissä, se ei lataa pelin ollessa käynnissä, ja Steamille idlattu peli on käynnissä oleva peli. Kun ”Idlaus antaa tilaa latauksille” on käytössä, peliaika, saavutukset ja keräilykortit pitävät tauon, kunnes kaikki on ladattu, ja jatkavat sitten itsestään. Se on pois käytöstä, kunnes otat sen käyttöön; painike ”Anna tilaa nyt” tekee sen kerran.
- **Tietokone pysyy sen vuoksi hereillä:** se ei mene nukkumaan, ennen kuin Steam on valmis. Siitä, mitä sen jälkeen tapahtuu, päätät kohdassa ”Tietokoneen uni”; halutessasi myös pelkät lataukset voivat sammuttaa sen.
- **Viestejä vain, jos haluat:** jokaisesta valmistuneesta pelistä tai kerran, kun kaikki on paikalla, sekä kun Steam pidättelee latausta.
- **Myös Androidissa ja iPhonessa:** kirjaston sivu ”Steamin lataukset” näyttää saman. Puhelin, joka saa ohjata, voi panna idlauksen antamaan tilaa tai jatkamaan. Puhelin ei tallenna siitä mitään.
- Avaat sen painikkeella ”Steamin lataukset” sivulla ”Tilastot”. Steamin tiedostoja vain luetaan, sen asetuksia ei koskaan muuteta, eikä Steamiltä kysytä sitä varten mitään verkossa. Se, kuinka tarkasti se pysyy mukana, riippuu siitä, kuinka usein Steam kirjoittaa nuo tiedostot.

## 🪦 Näe, mitä pelejäsi ei voi enää ostaa (3.4.7)

- **Mitä kaupasta on kadonnut:** ”Ei enää myynnissä” luettelee kirjastosi pelit, joita Steam ei enää myy, kolmessa ryhmässä: Ei enää myynnissä, Kauppasivu poissa, Ei maassasi. Pidät ne ja voit jatkaa niiden pelaamista.
- **Mistä lähtien:** Steam ei kerro, milloin peli katosi. Siksi ohjelma katsoo itse kerran päivässä ja merkitsee päivän muistiin. Kaikesta, mikä oli poissa jo ennen ensimmäistä katsomista, luettelo sanoo ”ennen” kyseistä päivää.
- **Ei väärää hälytystä:** peli lasketaan vasta, kun se puuttuu vielä toisessakin katsomisessa 12 tuntia myöhemmin. Jos kauppa väittää, että useimmat pelisi ovat kerralla poissa, mitään ei merkitä.
- **Viestejä vain, jos haluat:** kun peli katoaa tai myös kun sellainen palaa. Myös toivelistaasi voi vahtia, koska sieltä katoavaa ei voi enää ostaa Steamistä. Molemmat ovat pois käytöstä, kunnes otat ne käyttöön.
- **Myös Androidissa ja iPhonessa:** kirjaston sivu ”Ei enää myynnissä” näyttää saman luettelon. Puhelin ei tallenna siitä mitään.
- Avaat sen painikkeella ”Ei enää myynnissä” sivulla ”Tilastot”. Se vie yhden kysymyksen Steamille 200 peliä kohti, ilman avainta tai kirjautumista. Demot, testiversiot ja työkalut jätetään pois, ellet halua nähdä niitä. Luettelon voi tallentaa CSV-taulukkona.

## 🧩 Näe, mitä DLC:itä peleistäsi puuttuu ja mitä ne maksavat (3.4.9)

- **Mitä puuttuu:** ”Peliesi DLC:t” luettelee peliesi DLC:t, joita ei ole tililläsi, mukana tämän päivän hinta, alennus ja alen päättymispäivä. Voit vaihtaa näiden välillä: Kaikki puuttuvat, Alessa, Ilmaiset, Uudet, Pelit.
- **Kuinka täydellinen kukin peli on:** pelit näyttävät, montako niiden DLC:tä sinulla on ja mitä puuttuvat maksavat yhteensä, tänään ja ilman alennuksia.
- **Se ei arvaile:** omistamasi on Steamin lisenssiluettelossa tällä tietokoneella. Jos se puuttuu, sivu sanoo sen eikä väitä kaiken puuttuvan.
- **Viestejä vain, jos haluat:** kun jollekin pelillesi ilmestyy uusi DLC tai kun jokin on alessa, valitsemastasi alennuksesta alkaen ja valitsemaasi hintaan asti. Jokaisesta tarjouksesta kerrotaan kerran. Pois käytöstä, kunnes otat sen käyttöön.
- **Myös Androidissa ja iPhonessa:** kirjaston sivu ”Peliesi DLC:t” näyttää samat luettelot. Puhelin ei tallenna niistä mitään.
- Avaat sen painikkeella ”Peliesi DLC:t” sivulla ”Tilastot”. Se vie yhden kysymyksen Steamille 200 peliä ja 200 DLC:tä kohti, ilman avainta tai kirjautumista. Ohjelma ei koskaan osta mitään: kaksoisnapsautus vain avaa kauppasivun. Luettelot voi tallentaa CSV-taulukkona.

## 🚀 Näe, muuta ja palauta kaikkien peliesi käynnistysasetukset (3.5.0)

- **Kaikki yhdessä luettelossa:** Steam piilottaa käynnistysasetukset, kuten `-novid`, jokaisen yksittäisen pelin ominaisuuksiin. ”Käynnistysasetukset” näyttää ne koko kirjastostasi, mukana haku ja CSV-taulukko.
- **Muutetaan vain Steamin ollessa suljettuna:** Steam kirjoittaa tiedostonsa itse sulkeutuessaan ja kumoaisi jokaisen muutoksen. Siksi muutos odottaa ja kirjoitetaan heti, kun Steam on suljettu. Ohjelma ei koskaan sulje Steamiä sen vuoksi, ja se tekee tiedostosta ensin kopion.
- **Mitään ei enää katoa:** käynnistysasetukset eivät ole Steam Cloudissa. Jos ne katoavat tältä tietokoneelta, esimerkiksi Steamin uuden asennuksen jälkeen, ”Palauta kadonneet” tuo ne takaisin. Ohjelma merkitsee jokaisen muutoksen päivämäärineen.
- **Monta peliä kerralla:** valitse useita pelejä lisätäksesi jotakin, poistaaksesi jotakin tai käyttääksesi omaa mallipohjaasi. Se, mikä näyttää lipsahdukselta, merkitään: avoin lainausmerkki, sana kahdesti, puuttuva `%command%`.
- **Androidissa ja iPhonessa vain luettavaksi:** käynnistysasetus voi käynnistää minkä tahansa ohjelman, joten puhelin ei voi muuttaa sellaista. Niissä olevat salasanat ja avaimet peitetään ennen kuin tietokone lähettää ne.
- Avaat sen painikkeella ”Käynnistysasetukset” sivulla ”Tilastot”. Steamiltä ei kysytä mitään, kaikki tapahtuu yhdessä tämän tietokoneen tiedostossa.

## 👥 Kuinka moni pelaa pelejäsi juuri nyt (3.5.2)

- **Katse jokaiseen aulaan:** ”Pelaajamäärät” näyttää koko kirjastostasi, kuinka monella kukin peli on juuri nyt käynnissä, mukana haku, suodatin ja CSV-taulukko.
- **Täpötäydestä autioon:** jokainen peli kertoo, kuinka elossa se on. Pelit ilman ristinsielua on merkitty, samoin ne, joissa idlaava tietokoneesi on koko yhteisö. Jos Steam ei laske peliä, se sanoo sen nollan näyttämisen sijaan.
- **Mikä on tavallista:** Steam kertoo aina vain nykyisen luvun. Siksi ohjelma merkitsee muistiin kunkin päivän parhaan luvun ja näyttää kolmen päivän kuluttua, pelaako useampi vai harvempi kuin tavallisesti, sekä suurimman näkemänsä luvun.
- **Kun peli herää tai nukahtaa:** halutessasi saat viestin tietokoneelle, puhelimeen tai Discordiin. Se pätee vasta, kun toinen katsominen joitakin tunteja myöhemmin sanoo samaa, sillä neljältä aamuyöllä jokainen peli on hiljainen. Pois käytöstä, ellet ota sitä käyttöön.
- **Androidissa ja iPhonessa:** sama luettelo hakuineen ja suodattimineen, myös demossa. Piilotetut pelit pysyvät poissa.
- Avaat sen painikkeella ”Pelaajamäärät” sivulla ”Tilastot”. Avainta tai kirjautumista ei tarvita. Steam vastaa yhdestä pelistä kysymystä kohti, joten suuresta kirjastosta kysytään pienissä erissä päivän mittaan; kuinka usein ja kuinka nopeasti, sen päätät sinä.

## ☁️ Katso Steam Cloudissasi olevat pelitallennukset ja kopioi ne tietokoneellesi (3.5.3)

- **Katse pilveen:** ”Pelitallennukset Steam Cloudissa” näyttää, minkä pelien tiedostojasi Steam säilyttää, montako ja kuinka suuria, myös peleistä, joita ei ole asennettu. Mukana haku, suodatin ja CSV-taulukko sekä jokaisesta pelistä sen tiedostojen luettelo.
- **Kopiot kotona:** yksi painike vie kopiot tietokoneesi kansioon, kunkin pelin omaansa. Sen jälkeen haetaan vain uudet ja muuttuneet tiedostot. Halutessasi ohjelma tekee sen itsestään; se on pois käytöstä, ellet ota sitä käyttöön.
- **Vanhemmat versiot säilyvät:** kun pelitallennus muuttuu, aiemmat kopiosi säilytetään, oletuksena kolme kustakin tiedostosta. Se, mikä katoaa pilvestä, jää tietokoneellesi.
- **Se vain lukee:** pilvessä ei muuteta, poisteta tai lähetetä mitään. Jos asema käy liian täydeksi, kopiointi pysähtyy ajoissa ja kertoo siitä.
- **Androidissa ja iPhonessa:** sama luettelo hakuineen ja suodattimineen, myös demossa, ja painike, joka saa tietokoneen kopioimaan yhden pelin tai kaikki. Kopiot päätyvät aina tietokoneelle, eikä puhelin näe tiedostojen nimiä.
- Avaat sen painikkeella ”Pelitallennukset Steam Cloudissa” sivulla ”Tilastot”. Se käyttää verkkokirjautumista, jonka olet jo määrittänyt ilmaispaketteja varten. Katsominen maksaa yhden kysymyksen Steamille; kopiointi yhden lisää jokaisesta pelistä, jossa on jotakin uutta.

## 📌 Omat muistiinpanot, arvosanat ja tilat jokaiselle pelille (3.5.5)

- **Mihin jäinkään?** ”Pelimuistiinpanot” säilyttää muistiinpanon jokaisesta pelistä: mihin lopetit, mitä seuraavaksi tulee, mitä ovea ei pidä enää koskaan avata. Mukana haku nimistä ja teksteistä, suodattimet, kiinnitetyt pelit ylimpänä ja CSV-taulukko.
- **Sinun arvosanasi, sinun tuomiosi:** viisi tähteä puolikkaineen, 1–10 tai 1–100; voit vaihtaa asteikkoa milloin vain, eikä mitään katoa. Samassa paikassa kerrot, onko peli pelattu loppuun, tauolla vai kesken jätetty, ja ”Häpeäpino” tietää sen heti. Luettelo näyttää, mitä pelasit loppuun mutta et koskaan arvostellut.
- **Muistutus oikealla hetkellä:** halutessasi muistiinpano ilmestyy, kun käynnistät pelin, ja lopuksi sinulta kysytään, mihin jäit. Idlattuja pelejä ei lasketa. Pois käytöstä, ellet ota sitä käyttöön.
- **Yksityistä:** muistiinpanot pysyvät ohjelman kansiossa. Steam ei koskaan näe niitä, niitä ei kirjoiteta lokiin, ja viestit puhelimeen kertovat vain, että muistiinpano on olemassa, eivät mitä siinä on.
- **Androidissa ja iPhonessa:** lue, kirjoita, arvostele ja kiinnitä sohvalla, myös demossa. Jos muistiinpanoa on sillä välin muutettu tietokoneella, mitään ei korvata; saat siitä sen sijaan tiedon. Puhelin ei säilytä kopiota, ja sinä päätät, mitkä puhelimet saavat nähdä muistiinpanot.
- Avaat sen painikkeella ”Pelimuistiinpanot” sivulla ”Tilastot” tai kohdasta ”Muistiinpano ja arvosana …” pelin valikossa. Muistutusten on tiedettävä, mikä peli on käynnissä; siellä, missä Steam ei kerro sitä, muistiinpanot toimivat silti.

## 🛍️ Muiden kauppojen pelisi verrattuna Steamiin (3.5.6)

- **Missä omistan mitä?** ”Pelit muista kaupoista” luettelee, mitä omistat Epicissä, GOGissa ja Amazonissa, luettuna Epic Games Launcherista, GOG Galaxysta, Heroicista ja Amazon Gamesista. Jos olet liittänyt GOG Galaxyyn Xbox-, Ubisoft- tai muita tilejä, niidenkin pelit ovat mukana. Haku, suodattimet, tuntisi ja CSV-taulukko.
- **Älä osta kahdesti:** luettelo merkitsee, mitä sinulla on myös Steamissä ja mikä on Steam-toivelistallasi, vaikka omistat sen jo muualla.
- **Rehellinen nimien suhteen:** vertailu tehdään nimien perusteella. Jos vain versio eroaa, kuten ”Ultimate Edition”, siinä lukee ”luultavasti”, ja uudistetut versiot pysyvät omina peleinään. Jos kahdella pelillä on vain sama nimi, hiiren oikea painike lopettaa vertailun.
- **Viesti, jos haluat:** kun omistat pelin kahdesti tai kun omistat toiveesi jo muualla. Pois käytöstä, ellet ota sitä käyttöön.
- **Androidissa ja iPhonessa:** sama luettelo hakuineen ja suodattimineen, myös demossa. Kansioita ei koskaan lähetetä, piilotetut pelit pysyvät poissa, ja sinä päätät, mitkä puhelimet saavat nähdä sen.
- Avaat sen painikkeella ”Pelit muista kaupoista” sivulla ”Tilastot”. Vain tiedostot, joita käynnistinohjelmat säilyttävät tällä tietokoneella, luetaan: ei kirjautumista, ei internetiä, eikä siellä muuteta mitään. Käynnistinohjelma, jota ei ole asennettu, yksinkertaisesti ohitetaan.

## 🤝 Ohjelmia, jotka käynnistyvät ja sulkeutuvat peliesi mukana (3.5.8)

- **Apurisi tulevat mukaan:** OBS, Discord, modien hallinta tai oma skriptisi käynnistyy itsestään, kun alat pelata, ja sulkeutuu taas, kun lopetat. Pelin jälkeen odotetaan hetki, jotta kaatuminen ei vie kaikkea mukanaan.
- **Jokaiselle ohjelmalle oma suunnitelma:** kaikille peleille, kaikille paitsi joillekin tai vain tietyille; yhdessä pelin kanssa tai sen jälkeen (hyvä varmuuskopioon); viiveellä, käynnistysasetuksin, omassa kansiossaan ja pienennettynä (Windows).
- **Se sulkee kohteliaasti:** jätä auki, pyydä sulkeutumaan tai tarvittaessa pakota sulkeutumaan. Ohjelmaa, joka oli käynnissä jo ennen, ei koskaan suljeta.
- **Vain oikea pelaaminen lasketaan:** pelit, joita vain idlataan, eivät käynnistä mitään.
- **Androidissa ja iPhonessa:** näet, mitkä ohjelmat ovat auki ja mitä viimeksi tapahtui, myös demossa, ja voit ottaa kunkin käyttöön tai pois käytöstä. Puhelin ei voi lisätä eikä käynnistää ohjelmaa, eikä se koskaan näe tiedostoa tai kansiota.
- Avaat sen painikkeella ”Ohjelmat peleillesi” sivulla ”Tilastot”; ”Käynnistä tämän pelin kanssa” pelin valikossa liittää ohjelman nopeasti. Ohjelmaa, joka pyytää järjestelmänvalvojan oikeuksia, ei käynnistetä; historia kertoo sen.

## 🧩 Tarkkaile ja tallenna Workshop-modejasi (3.5.9)

- **Katso, mitä modisi puuhaavat:** ”Workshop-modit” luettelee jokaisen tämän tietokoneen Steam Workshop -modin: mille on päivitys, mitä muutettiin viime pelikertasi jälkeen ja mikä on kadonnut Workshopista. Mukana haku, suodattimet, koko ja CSV-taulukko.
- **Säilytä se, mikä muuten katoaisi:** kun tekijä poistaa modin, Steam poistaa sen ennemmin tai myöhemmin myös tietokoneeltasi. Halutessasi ohjelma kopioi modisi ensin valitsemaasi kansioon: kaikki, vain tiettyjen pelien modit tai vain juuri kadonneet.
- **Tie takaisin huonon päivityksen jälkeen:** säilytä jokaisesta modista jopa 20 vanhempaa versiota siltä varalta, että päivitys rikkoo pelitallennuksesi.
- **Ei väärää hälytystä:** kadonneesta modista ilmoitetaan vasta toisen katsomisen jälkeen, ja jos Steam väittää, että useat modit, ja niiden mukana kaikki omasi, katosivat kerralla, ohjelma ei usko sitä. Viestit kadonneista modeista tai päivityksistä ovat pois käytöstä, ellet ota niitä käyttöön.
- **Androidissa ja iPhonessa:** sama luettelo hakuineen ja suodattimineen, myös demossa. Sieltä voit käynnistää uuden katsomisen tai kopioinnin; tiedostot pysyvät aina tietokoneella, eikä kansioita koskaan lähetetä.
- Avaat sen painikkeella ”Workshop-modit” sivulla ”Tilastot”. Avainta tai kirjautumista ei tarvita. Ohjelma vain kopioi sen, minkä Steam on jo ladannut, eikä muuta mitään Steamin kansioissa.

## 📔 Päiväkirja siitä, mitä todella pelasit (3.4.1)

- **Ilman idlausta:** Steam laskee pelaamisen ja idlauksen yhteen, joten sen tunnit kertovat tässä vähän. Päiväkirja merkitsee jokaisen pelin, joka on käynnissä ilman että tämä ohjelma käynnisti sen, alkuineen ja loppuineen.
- **Todelliset tuntisi, ensimmäisestä päivästä alkaen:** luettelo ”Kirjaston todelliset tunnit” vähentää Steamin tunneista tämän ohjelman tunteman idlauksen, jokaisesta pelistä ja koko kirjastostasi.
- **Neljä luetteloa ja kaavio:** pelit, päivät, pelikerrat ja todelliset tunnit tältä päivältä, 7 päivältä, 30 päivältä, vuodelta tai kaikelta ajalta, edellisen samanpituisen jakson vieressä. Voit hakea niistä ja tallentaa ne CSV-taulukkona.
- **Sinun sääntösi:** liian lyhyitä pelikertoja tai niin pitkiä, että unohdit sulkea pelin, ei lasketa; lyhyet tauot kuuluvat pelikertaan; yöllinen pelaaminen voi kuulua edelliseen iltaan; yksittäiset pelit voi jättää pois. Voit poistaa pelikertoja tai antaa vanhojen unohtua.
- **Viestejä, jos haluat:** muistutus tauosta, ilmoitus päivän rajasi täyttyessä ja yhteenveto joka viikko tai kuukausi. Ne ovat pois käytöstä, kunnes otat ne käyttöön.
- **Myös Androidissa ja iPhonessa:** kirjaston sivu ”Pelipäiväkirja” näyttää samat luettelot. Puhelin ei säilytä niistä mitään eikä voi poistaa mitään.
- Avaat sen painikkeella ”Pelipäiväkirja” sivulla ”Tilastot”; valinnat ovat asetusten kohdassa ”Pelipäiväkirja”. Pelikerrat merkitään Windowsissa ja Linuxissa ohjelman ollessa käynnissä. Macissa Steam ei kerro, mikä peli on käynnissä, joten siellä toimivat vain todelliset tunnit. Idlausta ajalta ennen ohjelman kirjanpitoa ei tunneta, ja se lasketaan pelatuksi.

## 👥 Vertaa kavereihin (3.1.2)
Peliaikasi Steam-kavereidesi peliajan rinnalla: kaikki tunnit, viimeiset kaksi viikkoa ja jokainen yhteinen peli. Sovellus näkee vain sen, minkä Steam näyttää kaikille; suljetut profiilit luetellaan yksityisinä. Sen lukema pysyy tällä tietokoneella.

- **Kolme näkymää:** ”Kaverit” luettelee kaikki tuntien mukaan, mukana sijasi ja kuka on juuri edelläsi ja takanasi. ”Yksi kaveri” asettaa sinut yhden ihmisen rinnalle, peli kerrallaan. ”Peli kerrallaan” näyttää sijasi kaikkien saman pelin omistavien kaverien joukossa.
- **Sama sääntö kaikille:** omat tuntisi kysytään samalla tavalla kuin kavereidesi, joten kukaan ei saa etumatkaa. Pelien ollessa käynnissä tuntisi kasvavat luettelossa edelleen.
- **Mistä sen löytää:** painike ”Vertaa kavereihin” sivulla *Tilastot*. Sovellus kysyy kaverin kerrallaan, enintään kerran päivässä, ellet halua nopeammin. Yksittäiset ihmiset voi jättää pois, samoin yksittäiset pelit.

## 🏅 Vertaa saavutuksia (3.2.6)
Saavutuksesi Steam-kaveriesi saavutusten rinnalla: kaikki yhteensä, kaveri kerrallaan ja peli kerrallaan, yksittäiseen saavutukseen asti. Sovellus näkee vain sen, minkä Steam näyttää kaikille. Luetut tiedot pysyvät tällä tietokoneella; sen lisäksi vain yhdistetyt puhelimesi voivat näyttää ne.

- **Kolme näkymää:** ”Kaverit” asettaa kaikki järjestykseen avattujen saavutusten, 100 %:n pelien tai keskimääräisen valmiuden mukaan. ”Yksi kaveri” asettaa sinut yhden ihmisen rinnalle, peli kerrallaan, ja voi näyttää vain pelit, joissa toisella teistä on enemmän. ”Peli kerrallaan” näyttää sijasi kussakin pelissä ja kenellä on eniten.
- **Yksittäiseen saavutukseen asti:** kaksoisnapsauta peliä, niin näet jokaisen saavutuksen, mitä sen eteen pitää tehdä, kuinka harvinainen se on maailmassa ja mistä lähtien se on kummallakin teistä ollut. Ensin tulee se, mikä on vain kaverillasi. Piilotettujen saavutusten tekstit pysyvät piilossa, ellet halua nähdä niitä.
- **Hellävarainen Steamille:** yksi kysymys kattaa jopa 100 peliä, ja myöhemmin kysytään uudelleen vain peleistä, joissa on uutta peliaikaa, enintään joka kolmas päivä, ellet halua nopeammin. Tauko, kavereiden määrä ja ikä ovat säädettävissä.
- **Mistä sen löytää:** painike ”Vertaa saavutuksia” sivulla *Tilastot*. Kaverit ja pelit, jotka jätit pois tuntien vertailusta, jätetään pois myös täältä.
- **Myös Androidissa ja iPhonessa:** ”Vertaa saavutuksia” sovelluksen tilastosivulla ja jokaisen pelin sivulla: ranking, yksi kaveri ja pelin jokainen saavutus päivämäärineen. Tietokoneella päätät, mitkä puhelimet saavat nähdä sen (`remote_friend_achievements`): kuten tuntien kohdalla, kaikki, ne joilla on ”Ohjaus”, vain ylläpitäjän puhelimet tai ei mikään. Se kulkee salattuna, eikä puhelin tallenna siitä mitään.

## 🎲 Peli-ilta Steam-kavereidesi kanssa (3.6.7)

- **Mitä me kaikki voimme pelata tänä iltana?** Rastita, ketkä ovat mukana, niin ”Peli-ilta” näyttää koko ryhmän moninpelit: kenellä ne on, montako tuntia teillä on yhteensä, arvostelut ja hinnan. Tallenna ryhmä, niin ensi kerralla riittää yksi napsautus.
- **Ei vain se, mikä kaikilla on:** Remote Play Togetheria tukevista peleistä tarvitaan vain yksi kappale teille kaikille. Myös ilmaiset pelit ja pelit, jotka puuttuvat vain yhdeltä teistä, luetellaan, samoin keneltä ne puuttuvat ja mitä ne maksavat. Ohjelma ei koskaan osta mitään.
- **Räätälöity iltaanne:** verkossa, yhteistyössä, toisianne vastaan, samalla sohvalla tai lähiverkossa; uusi kaikille tai tuttu kaikille; tuntien, arvostelujen, nimen tai hinnan mukaan. Jos ette vieläkään pääse sopuun, arpa ratkaisee, ja luettelo menee keskusteluunne tekstinä.
- **Ketään ei arvailla:** se, joka piilottaa pelinsä Steamissä, mainitaan mutta ei lasketa. Kaupalta kysytään peleistä, ei koskaan ihmisistä. Steam ei kerro, montako ihmistä peliin mahtuu, joten katsokaa kauppasivua ennen kuin kaikki asennatte sen.
- **Androidissa ja iPhonessa:** samat ryhmät, suodattimet ja arvonta, myös demossa. Tietokoneella päätät, mitkä puhelimet saavat nähdä sen (`remote_night`): kuten tuntien kohdalla, kaikki, ne joilla on ”Ohjaus”, vain ylläpitäjän puhelimet tai ei mikään. Nimet kulkevat salattuina, eikä puhelin tallenna niistä mitään.
- Avaat sen painikkeella ”Peli-ilta” sivulla ”Tilastot”. Se käyttää ilmaista Steam Web API -avaintasi. Ihmiset ja pelit, jotka jätit pois kaverivertailusta, pysyvät poissa myös täältä.

## 🔎 Kauppahaku (1.4.9)
Oma päävälilehti kohdan **📊 Tilastot** jälkeen: hakee koko välimuistiin tallennetusta Steam-luettelosta (~200 000 sovellusta) ilman verkkoa. Suodata tyypin, hinnan, alennuksen, saavutusten, arvosanan, julkaisupäivän, alustojen, Steam Deckin, tunnisteiden, luokkien, kehittäjän ja julkaisijan mukaan – tai kirjoita hakurivi, kuten `trophies>=5000 price<=2`. **Piilota omistetut pelit** on oletuksena päällä. Esivalinnat: *5000+ saavutusta*, *halvimmat pelit pelimäärää varten* (oikeita maksullisia pelejä, ei ilmaiseksi pelattavia, hinnan mukaan lajiteltuna), *hyvin arvioidut ja halvat* ja lisää; tallenna omiasi. Sarakkeet, lajittelu ja tulosraja ovat kohdassa *Näyttöasetukset*; vienti CSV-muodossa. Ensimmäisellä kerralla luettelo hakee lisäkentät kerran (noin 25 minuuttia taustalla).

**Kauppahaussa (1.9.0):** kaksi uutta saraketta, *Läpipeluuaika* ja *ProtonDB* (miten hyvin peli toimii Linuxissa ja Steam Deckissä). Molempia voi lajitella, suodattaa lomakkeella ja kirjoittaa hakuriville, esimerkiksi `deck:verified beat<=10` tai `proton:gold`. Painike *Lataa läpipeluuajat ja ProtonDB* kysyy nykyisen haun peleistä.

- **Kauppahaussa paketit pelien rinnalla:** jokainen Steamin pelipaketti ja paketti (noin 49 500), mukana pelien määrä, montako niistä on sinulle uusia ja hinta uutta peliä kohti. Valmiita hakuja, kuten *Halvin peliä kohti* tai *Kaikki enintään 1 €*, suodattimet ja lajittelu mukaan lukien. Ensimmäinen lataus kestää noin kymmenen minuuttia, sen jälkeen luettelo on heti paikalla. (2.1.1)
- **Merkitse ja kerää:** rastita pelejä ja paketteja molemmissa luetteloissa, esimerkiksi kaikki 49 sentin pelit, ja *Lisää ostoskoriin* laittaa ne yhdessä Steamin ostoskoriisi. Sitä ennen näet luettelon tämän päivän hinnoin. Se, minkä jo omistat, mikä on jo korissa tai merkityssä paketissa, jätetään pois.
- **Ohjelma ei koskaan maksa:** se vain täyttää ostoskorin. Viimeistelet oston itse Steamin sivulla.
- **Huomautus suoraan:** pakettien ja hintojen lataaminen testattiin oikealla Steamillä. Kirjautuneen tilin ostoskorin täyttäminen on tähän mennessä testattu vain simuloidulla Steamillä.

- **Pakettiluettelo:** välimuistin asetuksissa on Steam-luettelon alla uusi lohko. *Säilytä koko pakettiluettelo välimuistissa* kysyy Steamiltä jokaisesta olemassa olevasta pakettinumerosta ja säilyttää vastaukset tiedostossa `steam_cache.db`: kaiken kaupassa olevan nimen, hinnan, sisällön ja alennuksen sekä sen, mitä Steam paljastaa kaupan ulkopuolisista paketeista. Monesta niistä Steam sanoo vain, että ne ovat olemassa. (2.1.9)
- **Omaan tahtiisi:** käynnistät, keskeytät ja päivität sen erillään kaikesta muusta. Ensimmäinen kierros kestää noin viidestä kuuteen tuntia; tauon tai uudelleenkäynnistyksen jälkeen se jatkuu samasta kohdasta. Se on pois käytöstä, kunnes otat sen käyttöön, ja valitset, kuinka paljon ladataan.
- **Pysyy itse ajan tasalla:** paketit, jotka Steamin muutosluettelo nimeää, kysytään uudelleen minuuteissa. Lisäksi on lyhyitä kierroksia välimuistitaulukon säännön mukaan ja täysi kierros 30 päivän välein. Päivittäminen ei koskaan poista mitään.
- **Pakettihaku mukana:** kun luettelo on käytössä, pakettihaku käyttää sitä eikä enää lataa omaansa.

## 🔎 Haku jokaisessa sarakkeessa (0.5.9)
Jokaisessa taulukossa on hakukenttä saraketta kohti: teksti, `!word` (ilman), `>20`, `<5`, `5..10`, `a | b` (tai).

## Uutiset Discordiin, Telegramiin ja muualle (2.6.0)

Kaikki on pois päältä, kunnes otat sen käyttöön, ja käytät omia tilejäsi; välissä ei ole yhteistä palvelua. Discord ja Telegram voivat lukea sen, mitä niihin lähetetään. Osoitteet ja tunnukset tallennetaan salattuina, eivätkä ne koskaan näy lokissa.

- **Neljä paikkaa lisää uutisille:** Discord, Telegram, Home Assistant ja mikä tahansa oma webhookisi (n8n, Node-RED, Slack …). Valmiit pelit, pysähdykset, ilmaispaketit, Steam-tapahtumat, internetkatkokset ja Huomenta-raportti menevät sinne, myös ilman puhelinta.
- **Jokainen käyttää omaa pääsyään:** välissä ei ole yhteistä palvelua, ja kaikki on pois käytöstä, kunnes otat sen käyttöön. Osoitteet ja käyttötunnukset tallennetaan salattuina ja mustataan lokissa.
- **Jokaisella paikalla omat sääntönsä:** mitkä viestit, pelien nimien kanssa vai ilman, äänettömästi vai ei. Hiljainen aika, kerääminen ja päiväraja koskevat kaikkia. Home Assistant ja oma osoitteesi voivat saada myös säännöllisen elonmerkin.
- **Kokeile ennen kuin luotat:** jokaisella paikalla on testipainike, ja se sanoo selvin sanoin, mikä on vialla. Telegram-keskustelu löytyy napin painalluksella. Jos yksi palvelu jumittuu, muut ja pelit jatkavat.

### Discord

1. Discordissa: hiiren kakkospainike kanavasi kohdalla → Edit Channel → Integrations → Webhooks → New Webhook.
2. Kopioi webhookin URL-osoite ja liitä se yllä olevaan kenttään.
3. Lähetä testiviesti ja ota se sitten käyttöön.

### Telegram

1. Kirjoita Telegramissa /newbot käyttäjälle @BotFather, valitse nimi ja liitä tunnus yllä olevaan kenttään.
2. Avaa uusi bottisi, napauta Start ja kirjoita sille mitä tahansa.
3. Paina ”Etsi keskusteluni”, lähetä testiviesti ja ota se sitten käyttöön.

### Home Assistant

1. Avaa Home Assistantissa profiilisi → Security → luo pitkäikäinen käyttötunnus ja liitä se yllä olevaan kenttään. Tapa ”webhook” ei tarvitse käyttötunnusta, vain webhook-laukaisimen ID:n.
2. Lähetä testiviesti ja ota se sitten käyttöön.
Tapahtumana (steam_idle_message) tai webhookina automaatiosi voivat reagoida lajiin, otsikkoon ja tekstiin.

### Oma osoitteesi (webhook)

Kaikkeen muuhun, mikä ottaa vastaan webhookin, kuten n8n, Node-RED, Slack, Mattermost tai oma komentosarjasi. Kotiverkkosi ulkopuolella osoitteen alussa on oltava https.

## 🌐 Selainlaajennus, joka näyttää Steamin sivuilla, kuinka pitkällä peli on täällä (2.7.8)

- **Ruutu pelin sivulla:** kaupassa, yhteisössä ja keräilykorttien kohdalla näet tunnit, tavoitteen, saavutukset ja onko peli käynnissä. Yksi napsautus käynnistää tai pysäyttää sen. Jos se on ilmaislistallasi, ruutu kertoo sen.
- **Pieniä merkkejä kuvissa:** haussa, luetteloissa ja etusivulla kirjastosi jokainen peli kantaa tuntejaan. ▶ = käynnissä, ✓ = tavoite saavutettu.
- **Hinta ja alin hinta (3.2.3):** sellaisen pelin kauppasivulla, jota et vielä omista, ruutu näyttää päivän hinnan, kaikkien aikojen alimman hinnan päivineen ja niiden eron. Alimmassa hinnassa se muuttuu vihreäksi. Tämä vaatii oman ilmaisen IsThereAnyDeal-avaimesi ohjelman hinta-asetuksissa.
- **Ilman avainta:** ruutu näyttää alimman hinnan, jonka ohjelma on itse nähnyt, ja mistä lähtien se on seurannut. Se ei väitä, että tämä olisi kaikkien aikojen alin.
- **Säädettävissä:** poista se käytöstä ohjelmassa tai laajennuksessa, näytä se myös omistamillesi peleille ja valitse, kuinka lähellä alinta hintaa ruutu muuttuu vihreäksi.
- **Minkä arvoisia asiat ovat (3.6.4):** kauppapaikan haussa ja tavaraluettelossasi pieni kyltti jokaisessa esineessä näyttää, mitä saisit siitä maksujen jälkeen ja montako sinulla on. Arvot tulevat siitä, mitä ohjelma jo tietää, joten täysi sivu ei maksa Steamille yhtään kysymystä. ”≈” merkitsee karkeaa arvoa koko kauppapaikan luettelosta.
- **Esine, jonka sivu on auki:** hinta, mitä saat maksujen jälkeen, montako omistat, muutos 30 päivässä ja vuodessa, viime vuoden vaihteluväli ja viimeisten 24 tunnin myynnit.
- **Tavaraluettelosi:** tavaraluettelosivu näyttää, montako esinettä sinulla on ja mitä ne tuottavat maksujen jälkeen.
- **Merkit:** merkin sivulla yksi napsautus hakee, mitä seuraavan tason ja korkeimman tason puuttuvat kortit maksavat. Viereinen painike avaa Steamin oman ostosivun näillä korteilla.
- **Vain katselee:** laajennus ei koskaan osta, myy tai vahvista mitään, sen teet Steamissä. Jokaisen osan voi poistaa käytöstä, ja valitset, minkä summan kyltit näyttävät ja mistä summasta alkaen ne ilmestyvät.
- **Kuvake selaimessa:** se näyttää, montako peliä on käynnissä. Napsauta sitä nähdäksesi ne, pysäyttääksesi yksittäisiä ja käynnistääksesi tai pysäyttääksesi peliajan.
- **Näin saat sen:** Asetukset → Selainlaajennus → ”Ota laajennus käyttöön” näyttää kolme vaihetta. Se toimii Chromessa, Edgessä, Bravessa, Operassa, Vivaldissa ja Firefoxissa. Laajennus ei ole vielä selainten kaupoissa, joten lataat sen kansiosta; ohjelman päivityksen jälkeen se uusii itsensä. Firefox unohtaa sen sulkeutuessaan.
- **Yksityinen:** se puhuu vain saman tietokoneen ohjelmalle, omalla avaimellaan. Se ei näe salasanoja eikä Steam-kirjautumistasi eikä voi avata saavutuksia. Halutessasi se saa vain katsella.

## 🔤 Valitse kirjasimesi: 60 mukana, yli 1 800 lisää pyynnöstä (3.6.1)

- **Jokaiselle osalle oma kirjasin:** kohdassa ”Ilme” → ”Kirjasimet” valitset, millä teksti, otsikot, luettelot ja koodi kirjoitetaan. Ikkuna muuttuu heti, ja yksi napsautus tuo tavallisen kirjasimen takaisin.
- **Luettelo, joka selviää tuhansista:** jokainen nimi on kirjoitettu omalla kirjasimellaan jo ennen kuin lataat sen. Hae ja suodata lajin, alkuperän ja kirjoitusjärjestelmän mukaan ja kokeile omaa lausettasi missä koossa tahansa.
- **Lataa vain, mistä pidät:** ohjelman mukana tulee 60 kirjasinperhettä. Yli 1 800 ilmaista Google Fontsista voi ladata yksitellen painikkeella ”Lataa”, aina tarkistettuina ja lisensseineen.
- **Oma kokoelmasi:** kohdassa ”Omat kansiot” näytät ohjelmalle kirjasinkansiosi. Ne vain luetaan, mitään niissä ei muuteta eikä kopioida.
- **Ei tyhjiä ruutuja:** mitä kirjasin ei osaa kirjoittaa, esimerkiksi arabiaa, hindiä tai japania, kirjoitetaan toisella sopivalla. 19 kirjoitusjärjestelmälle mukana tulee pieniä Noto-kirjasimia siltä varalta, ettei järjestelmässäsi ole yhtään.

## 🎲 Kirjasinnoppa: uusi kirjasin muutaman minuutin, tunnin, päivän, viikon tai kuukauden välein (3.6.6)

- **Yllätys aikataulun mukaan:** kun kohdan ”Kirjasimet” valinta ”Vaihda kirjasinta satunnaisesti” on käytössä, ikkuna arpoo uuden kirjasimen 20 minuutin välein, 3 päivän välein tai kerran kuussa, miten haluat. Se on pois käytöstä, kunnes otat sen käyttöön.
- **Sinun sääntösi:** valitse, mitkä kirjasimet ovat mukana (sisältyvät, suosikit, tämän tietokoneen vai kaikki), mitkä lajit ja vaihtuuko kaikki, vain otsikot vai jokainen osa erikseen. Yksikään kirjasin ei tule toista kertaa, ennen kuin kaikki ovat olleet vuorossa.
- **Aina tie takaisin:** ”Palauta oma kirjasimeni” huomautuksessa, ilmaisinalueen valikossa tai Ctrl+Shift+F tuo oman kirjasimesi takaisin heti. Nämä painikkeet kirjoitetaan aina tavallisella kirjasimella, vaikka noppa olisi valinnut hieroglyfit.
- **Se ei ole tiellä:** mukana ovat vain kirjasimet, jotka osaavat kirjoittaa kieltäsi, internetistä ei ladata mitään, ja vaihto odottaa, kun kirjoitat, vierität tai vastaat kysymykseen. Idlaus ei huomaa siitä mitään.
- **Kokeile kirjasimia omalla tekstilläsi:** kohdassa ”Kirjasimet” testitekstisi voi näkyä luettelon jokaisella rivillä (”Myös listassa”), mukana valmiita näytteitä kirjaimille ja kaksoisolennoille, kuten 0 ja O. Merkitse parhaat tähdellä.
- **Omat sivut:** asetusten lopussa ovat nyt ”Kirjasimet” ja sen alla ”Kielet”. Kielet haetaan ja poistetaan suoraan siellä, ilman toista ikkunaa, ja murteet saavat oman luettelonsa.
