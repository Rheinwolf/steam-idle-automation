# Saavutukset 🏆

> Saavutukset ovat **oletuksena pois käytöstä**. Niiden avaaminen on sinun päätöksesi – monet pelaajat pitävät sitä huijaamisena omassa profiilissaan, ja jotkin pelit reagoivat siihen.

## Tilat

- **Vain saavutukset:** ohjelma käy läpi saavutuksia sisältävät pelit ja avaa saavutukset idlaamatta peliaikaa (5 sekunnin istunto peliä kohti).
- **Pelikohtainen saavutusnäkymä** (0.6.7): hiiren kakkospainike pelin kohdalla › *Saavutukset …* näyttää jokaisen saavutuksen avausosuuksineen. Avaa tai **lukitse uudelleen** yksittäisiä saavutuksia.
- **Luonnollinen avaaminen** (0.6.8): yleisimmät saavutukset ensin (maailmanlaajuisen avausosuuden mukaan) ja satunnainen tauko niiden välillä – näyttää oikealta pelaamiselta eikä 50 pokaalilta sekunnissa.

## Asetukset

| Asetus | Merkitys |
|---|---|
| Pelejä kerralla (`achievements_max_parallel`) | erillään peliajasta, oletus 1 |
| Enintään peliä kohti (`achievements_max`) | `0` = kaikki |
| Tauko välillä (`achievements_delay_seconds`) | sekunteja kahden saavutuksen välillä |
| Satunnainen enintään (`achievements_delay_max_seconds`) | luonnollisessa avaamisessa: satunnainen tauko näiden kahden arvon väliltä |
| Luonnollinen järjestys (`achievements_natural`) | yleiset ensin |
| Järjestys (`achievements_order`) | edistyminen, eniten/vähiten saavutuksia, eniten avoinna, nimi, satunnainen |

## Avaustahti kuin oikea läpipeluu (1.5.4)

Saavutustilaan: järjestys ja tauot seuraavat oikeaa läpipeluuta kiinteän sekuntimäärän sijaan. Jokainen peli pysyy auki koko aikansa ja pitää paikkansa. Tarkoitettu oman tilin yksinpelisaavutuksiin; poissulkulista (moninpelit ja huijauksenestolliset pelit) on edelleen voimassa.

- **Järjestys ja tauot maailmanlaajuisista avausosuuksista:** yleiset saavutukset ensin, ja mitä harvinaisempi seuraava on, sitä pidempi tauko. Asetat tunnit peliä kohti tai keskimääräiset minuutit saavutusta kohti.
- **Tai kuten kaverin julkinen profiili:** sama järjestys ja samat tauot kuin kaverin avausajoissa, halutessasi nopeammin. Saavutukset, joita kaverilla ei ole, ja pelit, joita profiili ei näytä, seuraavat maailmanlaajuisia osuuksia tai pysyvät lukittuina – sinä valitset.
- **Oletuksena pois käytöstä, jokainen arvo säädettävissä:** uusi asetusryhmä *Avaustahti (kuin oikea läpipeluu)*, jossa on satunnainen vaihtelu, lyhin ja pisin tauko ja esikatselu livenä (`ach_pace_*` tiedostossa `config.json`). Poissulkulista pätee edelleen, pysäytetty ajo jatkuu myöhemmin, ja Steam näyttää todellisen avauspäivän kuten aina.

## Avaustahti todellisten profiilien mukaan (2.5.4)

- **Useita profiileja:** Jopa viisi julkista profiilia voi toimia mallina. Sovellus ottaa ensimmäisen sopivan tai sen, jolla on eniten saavutuksia. Se ohittaa profiilit, jotka ovat yksityisiä, joissa on liian vähän avausaikoja tai jotka saivat useimmat saavutukset samalla hetkellä.
- **Sopii aikaasi:** Ota järjestys ja tauot tai vain järjestys, ja venytä tai kutista koko malli haluamiisi tunteihin. Profiililta puuttuvat saavutukset voivat mennä väliin, sinne mihin niiden maailmanlaajuinen osuus sopii. Pyynnöstä yöllä ei avata mitään.
- **Esikatselu peleittäin:** ”Tahtimalli” pelin saavutuksissa näyttää järjestyksen, tauon ja odotetun ajan ennen kuin mitään tapahtuu. Jokaisella pelillä voi olla oma profiilinsa.
- **Vain vähän säilytetään:** Vain saavutusten nimet ja niiden väliset sekunnit, ei nimeä, ei SteamID:tä, ei päivämäärää. Keskeytetty peli jatkaa samalla mallilla, myös ilman verkkoa (30 päivää, säädettävissä, poistettavissa välimuistisivulla).

## Menetetyt 100 %: valmiit pelit, jotka saivat uusia saavutuksia (3.2.0)

Kehittäjä lisää saavutuksia peliin, jonka sait valmiiksi kauan sitten, ja peli putoaa hiljaa alle 100 %:n. Ohjelma muistaa täydelliset pelisi, vertaa niitä Steamiin ja kertoo, kun niin käy. Web API -avaimella kysytään suoraan Steamiltä; ilman sitä luetaan vain tämän tietokoneen Steam-asiakasohjelman tiedostot, joten osa muutoksista näkyy myöhässä.

- **Ohjelma vahtii täydellisiä pelejäsi:** kun kehittäjä lisää saavutuksia peliin, jonka sait valmiiksi kauan sitten, tai nollaa joitakin, peli putoaa kaikessa hiljaisuudessa alle 100 %:n. Nyt saat viestin, ja luettelo näyttää, mikä peli se oli, milloin se tapahtui ja montako saavutusta puuttuu.
- **Takaisin 100 %:iin:** valitset, ottaako saavutustila tällaiset pelit heti, odottaako se muutaman päivän vai jättääkö se ne sinulle. Luettelon painike antaa sille yhden pelin tai kaikki, kysymyksen jälkeen.
- **Korjattu:** kerran valmiiksi saatua peliä saavutustila ei enää koskaan katsonut, joten myöhemmät saavutukset jäivät ikuisesti lukituiksi.
- **Kaikki säädettävissä:** kuinka usein se katsoo, mistä ilmoitetaan ja monestako uudesta saavutuksesta alkaen, Steam-perheen pelit, viestit tietokoneella ja puhelimessa.
- **Android ja iPhone:** sama luettelo samoin painikkein Saavutukset-sivulla ja ensimmäisellä sivulla heti, kun jokin peli on avoinna.

## Nopeimmat 100 %, opashaku ja saavutukset ajan mittaan (1.6.5)

- **Mikä peli on melkein valmis?** *Nopeimmat 100 % …* yleiskatsauksessa ja tilastoissa järjestää keskeneräiset pelisi sen mukaan, paljonko on vielä edessä, vielä tarvitsemiesi saavutusten maailmanlaajuisista avausosuuksista. Vaiva on pistemäärä pelien vertailuun, ei tuntimäärä.
- **Opas jokaiseen saavutukseen:** *Etsi opas* avaa haun juuri tälle saavutukselle Steamissä, Googlessa, DuckDuckGossa, Bingissä, YouTubessa tai omassa osoitteessasi.
- **Saavutukset ajan mittaan:** tilastojen pylväskaavio näyttää avauksesi päivää, viikkoa, kuukautta tai vuotta kohti, mukana paras päivä ja päivät peräkkäin. API-avaimella ajat tulevat Steamiltä, ilman sitä tämän tietokoneen Steam-ohjelman tiedostoista. Jokainen valinta on asetuksissa (`ach_fast_*`, `ach_guide_*`, `ach_chart_*`).

## Listat

Välilehdet **Kaikki / Avoinna / Valmiit / Tarkistettu / Ohitetut**. *Tarkistettu* tarkoittaa pelejä, joissa mitään ei voitu avata (esim. palvelimen suojaamat saavutukset).

- **Yritä suojattuja uudelleen:** Saavutusten välilehdillä on uusi painike *🔁 Yritä suojattuja uudelleen (n)*, kuten *Yritä ohitettuja uudelleen* Ilmaispaketeissa. Se lähettää jokaisen nimikkeen kohdasta *Tarkistettu* takaisin kohtaan *Avoinna*, ja seuraava saavutusajo tarkistaa ne uudelleen Steamin nykyistä luetteloa vasten. Saavutuksia, jotka Steam merkitsee suojatuiksi (vain palvelin), ei mikään työkalu voi edelleenkään avata – uusi yritys auttaa, kun peli on päivitetty tai jokin epäonnistui aiemmin. (0.9.4) Versiosta 0.9.6 alkaen painike *🔁 Yritä uudelleen ▾* näkyy vain välilehdellä *Tarkistettu*, erillään ja ilman lukua; sen valikossa ovat kaikki suojatut nimikkeet, ja yksittäistä nimikettä yritetään uudelleen hiiren kakkospainikkeella.
- **Ei lisenssiä:** Ilmaisviikonlopun, hyvityksen tai lainan jälkeen peli jää luetteloon, mutta Steam ei enää käynnistä sitä. Tällaiset pelit lasketaan tarkistetuiksi sen sijaan, että ne epäonnistuisivat joka ajossa, ja ne palaavat itsestään, kun omistat ne. (1.7.5)
- **Ajo etenee:** Steam ei avaa sellaisen DLC:n saavutuksia, jota tililläsi ei ole, ja silti ohjelma koputti niistä jokaisen ovea. Nyt se kysyy ensin Steamiltä, jättää ne pois, kuittaa pelin, kun kaikki muu on tehty, ja antaa sen paikan seuraavalle. Myös kehittäjän arkistoimat saavutukset jätetään pois. (2.4.5)
- **”Puuttuvat DLC:t”:** Saavutusluettelon yläpuolella oleva painike näyttää jokaisen tällaisen DLC:n peleineen, saavutusmäärineen ja hintoineen. Ilmainen avautuu Steamissä yhdellä napsautuksella; ohjelma ei koskaan osta tai lisää mitään itsestään. (2.4.5)
- **Palaa itsestään:** Kun DLC on tilillä, 10 minuuttia sen jälkeen, kun avasit sen Steamissä, tai 7 päivän kuluttua peli on taas avoinna. Kaiken tämän voi säätää tai poistaa käytöstä. (2.4.5)
- **Ei taukoa hylkäyksen jälkeen:** Jos Steam hylkää saavutuksen, ohjelma ei enää odota ennen seuraavaa. (2.4.5)
- **Rivinumerot:** vasemman reunan numero näyttää paikan luettelossa sellaisena kuin se juuri nyt näytetään. Se on vain apu vierittäessä eikä lajittele mitään; järjestys tulee valikosta. Voidaan poistaa käytöstä asetuksissa. (1.7.6)

## Suojatut saavutukset

Jotkin pelit säilyttävät saavutuksia palvelimillaan. Ohjelma lukee Steamin skeeman (`appcache/stats/UserGameStatsSchema_<id>.bin`) ja ohittaa ne sen sijaan, että yrittäisi yhä uudelleen. Pelit, jotka Steam torjuu (esim. alustusvirhe), ohitetaan meneillään olevassa ajossa.

## Määrät etukäteen

API-avaimella näet kaikkien pelien luvut *avattu / yhteensä* kerralla, ja pelit, jotka ovat 100 prosentissa, ohitetaan automaattisesti. Ilman avainta määrät näkyvät vain peleistä, jotka Steam on jo tallentanut välimuistiin.

**Kaksi saavutusmäärää** (1.0.9): *Koko kirjasto* laskee jokaisen omistamasi pelin jokaisen saavutuksen. *Kuten Steam-profiilissa* jättää pois pelit, joissa on kaupassa merkintä ”Steam is learning about this game” – Steam ei laske niitä profiilin saavutusten esittelytilaan eikä täysin suoritettuihin peleihin. Ota kumpikin käyttöön tai poista käytöstä asetuksissa kohdan *Luonnollinen avaaminen* vierestä. Ensimmäinen tarkistus lukee yhden kauppasivun 2 sekunnin välein, ja tulos muistetaan (`profile_features_cache.json`). Pelejä, joilla ei enää ole kauppasivua, ei voi tarkistaa, ja ne lasketaan mukaan. Versiosta 1.1.3 alkaen asetukset näyttävät, miten pitkällä tarkistus on (*x/y peliä tarkistettu*), ja *Aloita tarkistus alusta …* poistaa välimuistin kokonaan ja tarkistaa jokaisen pelin uudelleen. Versiosta 1.1.3 alkaen luetaan jokaisen pelin kauppasivu; ”yli 100 saavutusta” tai keräilykortit eivät todista, että peli lasketaan.

**Koko Steam-luettelo** (1.1.9): kun *Tallenna koko Steam-luettelo välimuistiin* on päällä, sovellus tarkistaa kirjastosi lisäksi jokaisen Steamin sovelluksen – ensin omat pelisi, sitten loput. Uudet pelit ovat silloin jo tuttuja saapuessaan. *Päivitä luettelo* kysyy vain uudet ja muuttuneet sovellukset (myös itsestään kerran päivässä), *Rakenna luettelo uudelleen …* poistaa tiedostot `steam_catalog.json` ja `profile_features_cache.json` ja aloittaa nollasta. Ensimmäinen täysi läpikäynti kestää taustalla noin kaksi päivää. Tarvitsee Web API -avaimesi ja SteamID64:n.

**Kaikki luettelossa** (1.2.0): luettelo säilyttää myös jokaisen sovelluksen kauppatiedot – lajin (peli, demo, DLC, modi, ohjelmisto, soundtrack …), hinnan, alennuksen ja sen, onko siinä saavutuksia tai keräilykortteja. Saavutusmäärät ja Steam-profiilin tarkistus kysytään vain sovelluksista, joissa on saavutuksia. *Luettelon tilastot …* näyttää kokonaismäärät.

**Steam-profiilin tarkistus kattaa taas koko luettelon (määrät ensin, 429 hidastaa)** (1.2.8): pelit, jotka kauppa merkitsee tunnisteella *Steam Achievements*, tarkistetaan, vaikka niiden tarkka määrä olisi vielä tuntematon, ja tarkistus ottaa mukaan koko luettelon heti, kun määrät ovat koossa, eikä odota kauppatietoja.

**Saavutuspotentiaali** (1.2.0): Saavutukset-välilehti näyttää nyt myös, kuinka monta saavutusta sinulla voisi olla, jos jokainen ilmaispaketti olisi lunastettu ja sen jokainen saavutus avattu (*Potentiaali …*: saavutuksesi, ilmaispaketit, joita et vielä omista, niiden saavutukset, yhteismäärä, vielä avoinna oleva osuus ja ilmaispaketit, joissa on eniten saavutuksia). Jo omistamasi sovellukset lasketaan kerran.

**Taulukko: mikä on mahdollista koko Steamissä** (2.2.1): **Kaikki yhdellä silmäyksellä:** Saavutukset-välilehden pienessä taulukossa on kolme riviä: *Kirjasto*, *Kaikkien ilmaispakettien kanssa* ja *Kaikki Steamin pelit*. Kukin näyttää pelit, niiden saavutukset, sen, mitä sinulla jo on, ja kohdassa *Steam laskee* sen osan, joka näkyy profiilissasi. Jokainen rivi sisältää yläpuolellaan olevan. **Ei keksittyjä lukuja:** viimeinen rivi tarvitsee välimuistiin tallennetun Steam-luettelon; siihen asti se kertoo sen eikä näytä nollaa. Niin kauan kuin pelejä on tarkistamatta, *≥* tarkoittaa ”vähintään”. Pelit, joita ei enää myydä, jätetään pois, ja huomautus kertoo, kuinka monesta saavutuksesta on kyse. **Säädettävissä:** painike *Taulukko* taittaa sen kokoon, ja sarakkeet, pelit, joita ei enää myydä, ja demot voi kytkeä asetuksissa. Matalassa ikkunassa luettelo tulee ensin, mutta painikkeen napsautus näyttää taulukon silti.

## Tilastojen ja saavutusten muokkain (1.3.7)

Hiiren kakkospainike pelin kohdalla → *Muokkaa tilastoja (muuta arvoja) …* avaa pelin jokaisen tilaston: nimen, nykyisen arvon, oletuksen ja pelin asettamat rajat. Napauta riviä, kirjoita uusi arvo (`1 000`, `1,5` ja `1.5` käyvät kaikki) ja paina *Tallenna*. Ennen kuin Steamille menee mitään, ohjelma tarkistaa pelin säännöt: alle vähimmäisarvon, yli enimmäisarvon tai aiempaa pienempi arvo tilastossa, joka saa vain kasvaa, estetään; suurempi hyppy kuin peli sallii tallennusta kohti tai hyvin suuri muutos näyttää varoituksen. 🔒 merkitsee suojatut tilastot (vain pelin palvelin saa muuttaa niitä), ⌀ keskiarvot (vain luku).

Ennen jokaista tallennusta vanhat arvot menevät datakansion alikansioon `stats_backups/<AppID>/`; *Varmuuskopio …* palauttaa ne. *Nollaa kaikki …* (ota se ensin käyttöön asetuksissa) nollaa jokaisen tilaston, halutessasi myös jokaisen saavutuksen – Steam ei voi perua sitä. Kaikki vaihtoehdot ovat kohdassa *Asetukset → Tilastojen ja saavutusten muokkain*; katso [asetusten yleiskatsaus](fi-Settings-Reference).

## Saavutussarjat tavoitteineen (2.5.9)

- **Välilehti ”Sarjat”:** Napsauta peliä oikealla → saavutukset → ”Sarjat”. Jokainen päivitys, DLC tai luokka, jonka Steam luettelee sarjana, saa oman rivinsä, jossa on palkki, mitä on vielä jäljellä ja mikä on tavoittamattomissa.
- **Tavoite sarjaa kohti:** 50 %, pelkkä luku tai 0, kun haluat jättää sarjan rauhaan. ”Avaa tavoitteeseen asti” avaa täsmälleen sen verran, oletuksena yleisimmät ensin.
- **Ajo pitää siitä kiinni:** Kun jokainen sarja on tavoitteessaan, peli kuitataan ja sen paikka menee seuraavalle. Uusi tavoite avaa sen taas.
- **Myös käsin:** Puuttuvan DLC:n saavutukset ja arkistoidut on merkitty 🧩, ja ne jätetään pois, kun avaat itse, kuten ajo jo teki.
- **Rehellinen tulos:** Ohjelma katsoo uudelleen tallennuksen jälkeen ja kertoo, montako Steam jätti pois, hylkäsi tai otti takaisin.
