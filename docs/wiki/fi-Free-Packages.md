# Ilmaispaketit 🎁

Steam jakaa säännöllisesti pelejä, DLC:itä ja työkaluja ilmaiseksi (”ilmaiset lisenssit”). Ohjelma löytää ne ja lisää ne tilillesi – kuin keräilijä, joka kulkee kaupassa ja poimii jokaisen ilmaisnäytteen.

## Kirjautuminen

Lunastaminen vaatii kirjautumisen Steam-kauppaan (evästeet `sessionid` + `steamLoginSecure`).

1. Välilehti 🎁 → **🌐 Steam-kirjautuminen**. Pieni selainikkuna (Edge/Chrome/Brave) avautuu.
2. Kirjaudu sisään kuten tavallisesti (myös Steam Guard). Ikkuna sulkeutuu itsestään.
3. Evästeet tallennetaan tiedostoon `config.json`, salattuina AES-256-GCM:llä jokaisessa järjestelmässä (versiosta 1.3.6 alkaen; ennen sitä Windows säilytti ne tunnistetietojen hallinnassa), ei koskaan selväkielisinä. *Muista minut* uusii ne taustalla 24 tunnin välein.
4. **Versiosta 1.2.7 alkaen** kirjautuminen kestää myös päivitykset ja uudelleenkäynnistykset: kun ohjelma käynnistyy ilman evästeitä, se lukee ne taustalla miniselaimesta (jolla on oma Steam-kirjautumisensa). Kirjautumisikkunan sulkeminen lasketaan *peruutukseksi*.
5. **Uusittu ajoissa:** enintään kolme tuntia ennen Steam-kirjautumisen vanhenemista ohjelma hakee taustalla tuoreen, Ilmaispaketteja keskeyttämättä. Rastita tätä varten kerran kirjautuessasi *Muista minut*. Pieni selainikkuna suljetaan nyt kunnolla, joten kirjautuminen todella säilyy. **Vain Ilmaispaketit odottaa:** jos sinun on silti kirjauduttava uudelleen, peliaika ja saavutukset pysyvät käynnissä. Kirjautumisen jälkeen Ilmaispaketit jatkaa samasta paketista. Mikään viesti ei enää pidättele koko ohjelmaa. (2.0.0)

## Haku ja suodattimet

- Tyypit: pelit, demot (oletuksena pois), DLC:t, ohjelmistot, soundtrackit, modit.
- Vain saavutuksia sisältävät (päällä), vain keräilykortteja sisältävät, hakusana.
- **Vain ilmaistarjoukset** (`free_only_promos`): vain rajoitetun ajan -100 %:n tarjoukset, ei ilmaiseksi pelattavia.
- **Vain toivelista**, jätä pois ohitetuiksi merkityt sovellukset, ohita jo omistetut.
- Liitä SubID-luettelo **SteamDB:stä**.

### Hienosuodatin ilmaispaketeille (1.5.1)

- **Suodata arvosanan, tunnisteiden ja kielen mukaan:** Ilmaispaketteja voi rajata vähimmäisarvosanalla (myönteisten arvostelujen osuus, arvostelujen vähimmäismäärä), toivotuilla ja ei-toivotuilla tunnisteilla ja kielillä, halutessasi vain täydellä puhutulla äänellä. DLC:issä ja demoissa, joilla ei ole omia arvosteluja, lasketaan peruspelin arvosana. Mitään ei heitetä pois: löysää suodatinta, niin nimikkeet palaavat heti.
- **Pelitestit ovat oma tyyppinsä:** oletuksena pois käytöstä. Avoimiin pelitesteihin liitytään suoraan, suljettuihin pyydetään pääsyä vain, jos sallit sen. Niitä ei lasketa Steamin aktivointirajaan.
- **Lunastus pitää tauon, kun pelaat:** kun käynnissä on peli, jota ohjelma ei käynnistänyt, lunastus odottaa ja jatkuu, kun suljet sen, halutessasi vasta muutaman lisäminuutin jälkeen. Oletuksena käytössä.
- **Päivityksen jälkeen:** luettelo kysyy Steamiltä kerran kaikkien nimikkeiden kielet (noin 25 minuuttia taustalla). Kaikki valinnat ovat tiedostossa `config.json` (`free_*`).

### Uudet ilmaispaketit suoraan Steamistä (1.8.4)

- **Minuutteja seuraavan haun sijaan:** Steam pitää julkista luetteloa kaikesta, mikä sen kaupassa muuttuu. Ohjelma lukee sen nyt viiden minuutin välein, ja uusi ilmaispaketti menee Ilmaispakettien jonon kärkeen, ennen niitä tuhansia, jotka jo odottavat. Tähän asti se löytyi vasta, kun koko luettelo haettiin uudelleen.
- **Ei kirjautumista:** luettelo luetaan nimettömästi, ilman tiliäsi, nimeäsi tai salasanaasi. Vain lunastaminen vaatii Steam-kirjautumisesi, kuten ennenkin.
- **Ilmainen, mutta ei vielä ilmestynyt:** tällaiset paketit muistetaan ja lisätään, kun ne julkaistaan. Ohjelman ollessa suljettuna ohi mennyt otetaan kiinni seuraavalla käynnistyksellä.
- **Myös Steam-luettelo pysyy tuoreena:** sama luettelo nimeää jokaisen juuri muuttuneen pelin, DLC:n ja demon. Kun Steam-luettelo on käytössä, ohjelma katsoo ne kaupasta ja kirjoittaa vastaukset suoraan välimuistiin: hinta, alennus, julkaisupäivä, arvostelut, uudet nimikkeet. Luettelon tavallinen päivitys pysyy käytössä sitä varten, mitä Steamin luettelo ei enää kata.
- **Sinä päätät:** yhdeksän valintaa Ilmaispakettien uudessa ruudussa *Suoraan Steamistä*: kuinka usein, mikä menee kärkeen, mistä ilmoitetaan, lunastetaanko löydöt heti silloinkin, kun Ilmaispaketit ei ole käynnissä (oletuksena pois käytöstä), ja kuinka kauan kaikki muistetaan.

### Jokainen peli tuo ilmaiset DLC:nsä mukanaan (2.4.6)

- **Ensin peli, DLC:t heti perässä:** Joka kerta, kun peli lisätään, ohjelma kysyy Steamiltä, mitkä sen DLC:istä ovat ilmaisia, ja panee ne seuraavaksi jonoon. Peruspeli on siis jo paikalla, eikä niille enää tule ilmoitusta ”vaatii peruspelin”.
- **Jo omistamasi pelit:** Ne käydään läpi taustalla ja uudelleen 14 päivän kuluttua. Löydetyt ovat luettelossa saavutusmäärineen. Kaikki maksullinen pudotetaan pois.
- **Ilmainen, mutta vain Steamin kautta:** Joillakin ilmaisilla DLC:illä ei ole pakettia verkossa, joten vain Steam itse voi lisätä ne. Luettelo säilyttää ne kohdassa *Ohitettu*, oikea napsautus avaa ne Steamissä, ja pyynnöstä ohjelma tekee sen itse.
- **Sinä valitset:** Yhdeksän valintaa uudessa ruudussa *Peliesi ilmaiset DLC:t*: mitkä pelit, mikä menee kärkeen, mitä näytetään, viestit ja kuinka usein katsotaan uudelleen.

### ”19 vielä lataamatta”, vaikka kaikki oli paikalla (2.4.7)

- **Laskettu oikein:** Suorasta virrasta tulleet paketit ja ilmaiset DLC:t olivat luettelossa, mutta eivät *ladattujen* luvussa. Siksi sivu pyysi paketteja, joita mikään napsautus ei voinut ladata. Nyt kaikki luettelossa oleva lasketaan, ja jotakin puuttuu vain, kun haku on todella kesken.
- ***Lataa KAIKKI* vastaa:** Kun paketteja lisättiin tai ohjelma odotti Steamiä, sen napsauttaminen ei näyttänyt mitään. Nyt lyhyt viesti kertoo tuloksen.

### Ikkuna seisoi, vaikka vain tausta oli kiireinen (2.5.3)

- **Ilmaispaketit:** Sivu luki Steamin pitkää pakettiluetteloa yhä uudelleen itse ikkunassa. Nyt se tapahtuu taustalla ja vain, kun Steam on muuttanut luetteloa.
- **Tavaraluettelo ja tilastot:** Hinnat maksujen jälkeen lasketaan kerran hintaa kohti eikä kerran riviä kohti. Tilastot lasketaan ikkunan rinnalla.
- **Yhtään peliä ei katoa päivityksessä:** Jos Windows tai siivoustyökalu oli tyhjentänyt väliaikaiskansion, yksittäisiä pelejä ei voitu luovuttaa uudelle versiolle. Nyt kansio yksinkertaisesti luodaan uudelleen.
- **Loki nimeää syyllisen:** Jos ikkuna ei vastaa yli 1,5 sekuntiin, loki kirjaa myös, mikä muu ohjelman osa oli kiireinen.

## Tarkistukset ennen lunastusta (0.6.2)

Ohjelma kysyy Steamiltä, mitä jo omistat ja mitä toivelistallasi ja ohitettujen luettelossasi on, ja ohittaa paketit, jotka Steam kuitenkin torjuisi (DLC ilman peruspeliä, ei kauppasivua). Säästää aikaa ja aktivointeja.

**DLC:t, soundtrackit ja modit (0.9.2):** peruspeli saadaan Steamin kauppatiedoista tai, jos kyse on yhteisön modista, kauppasivulta. Steam torjuu tällaisen paketin ilman peruspeliä tyhjällä HTTP 500 -vastauksella; ohjelma tarkistaa silloin kaupan, ohittaa paketin lopullisesti (*vaatii peruspelin …*) eikä laske sitä merkiksi odotusajasta.

**Luettelosta** (1.2.0): kun *Tallenna koko Steam-luettelo välimuistiin* on päällä, peruspeli ja maksullisuuden tarkistus saadaan ensin luettelosta, ja luettelon ilmaiset sovellukset, joita et vielä omista (0 € ja paketti, ilmaiseksi pelattavat), lisätään listaan.

**Ilmaispaketit: ilmaiset peruspelit, maksulliset pelit, uudelleenyrityspainike (0.9.3):**

- **Ilmainen peruspeli ensin:** kun DLC tarvitsee peruspelin, joka on itse ilmainen (ilmaiseksi pelattava tai -100 %:n lahjoitus), ohjelma lisää ensin peruspelin ja sitten DLC:n sen sijaan, että ohittaisi DLC:n lopullisesti. Joitakin ilmaiseksi pelattavia pelejä (esim. *Simutrans*) voi lisätä vain Steam-asiakasohjelmassa – silloin DLC kertoo sen, ja oikea napsautus › *Lisää peruspeli Steamissä (asiakasohjelma)* avaa Steamin asennusikkunan (sulje se vain, peli jää kirjastoosi).
- **Ohitukset palaavat itsestään:** peruspeliä odottavat DLC:t palaavat kohtaan *Avoinna* heti, kun omistat peruspelin.
- **Maksullisia pelejä ei enää kokeilla:** Steamin ”ilmaiset”-haku luettelee myös pelejä, joilla on ilmainen viikonloppu tai kokeilu (esim. *Battlefield 6* hintaan 17,49 €). Ne ohitetaan nyt syyllä *Maksaa* ennen kuin ohjelma edes etsii lisenssiä.
- **Uuden yrityksen painike korjattu:** *Yritä ohitettuja uudelleen ▾* avaa valikon: kaikki ohitetut paketit (paitsi jo omistetut ja käsin ohitetut) tai yksi ohituslaji, kukin lukumäärineen. Ennen se otti takaisin vain ”hylätyt” paketit, joten se ei näyttänyt tekevän mitään. ”Maksaa”-ohitukset tarkistetaan uudelleen viikon kuluttua.

**Yritä suojattuja saavutuksia uudelleen, Ilmaispakettien todellinen uudelleenlataus, rivin korostus (0.9.4):**

- **🔄 Lataa uudelleen aloittaa todella nollasta:** lyhyt ikkuna kysyy, mitä tyhjennetään: hakuvälimuisti (luettelo, kokonaismäärä, saavutusmäärät), sovellustietojen välimuisti (hinnat, peruspelit), automaattiset ohitukset (maksaa, peruspeli puuttuu, ei ilmaispakettia …) ja halutessasi omat käsin tehdyt ohituksesi. Valinta muistetaan. Jo lisätyt nimikkeet säilyvät aina. Laskurit alkavat nollasta ja kasvavat taas, kun koko kauppaa haetaan. *⚡ Lataa KAIKKI* sen sijaan säilyttää kaiken ja jatkaa vain siitä, mihin viimeinen haku pysähtyi.
- **Rivin korostus häviää:** napsautus mihin tahansa luettelon ulkopuolelle (sen yläpuolelle, painikkeeseen, toiseen luetteloon) tai luettelon tyhjään kohtaan poistaa nyt korostetun rivin. Kohdan valitseminen oikean napsautuksen valikosta säilyttää sen.

**Laskurit haun aikana, ikkunat oikealle näytölle (0.9.7):**

- **Laskurit haun ollessa käynnissä:** *Ladattu / yhteensä* näyttää Steamin kokonaismäärän merkillä *~*, kunnes jokainen sivu on ladattu (Steam vain arvioi sen), ja *avoinna* laskee vain jo ladatut nimikkeet – sama luku kuin välilehdellä *Avoinna*, esim. *10 530 avoinna · ~13 104 vielä lataamatta*. Ennen vielä lataamattomat nimikkeet laskettiin avoimiksi (23 634 eikä 10 530). Edistymisrivillä lukee *Ladattu: 11 600 / ~24 704*.
- **Ikkunat avautuvat oikealle näytölle:** lisäikkunat (uudelleenlatausikkuna, historia, lisenssien siivous …) ja viesti-ikkunat avautuvat keskelle ohjelman ikkunaa, samalle näytölle. Ennen Windows pani ne päänäytön vasempaan yläkulmaan – kun ohjelma oli koko näytöllä toisella näytöllä, se näytti kaatumiselta.

**Selkeä syy tekstin ”ei ilmaista SubID:tä” sijaan (0.9.8):**

- **Selkeät syyt tekstin ”ei ilmaista SubID:tä” sijaan:** kun kauppasivulla ei ole mitään lisättävää, luettelo kertoo nyt, miksi: *maksaa (17,49€, -75%)* peleistä, jotka ovat vain alennuksessa tai ilmaisviikonlopussa, *Early Access ilman ostomahdollisuutta – ei enää myydä uusille pelaajille*, *poistettu myynnistä*, *ei vielä julkaistu (tulossa pian)*, *ilmaiseksi pelattava vain Steam-asiakasohjelmassa* tai *ei ostomahdollisuutta kauppasivulla – poistettu tai ei myynnissä alueellasi*. Maksulliset nimikkeet menevät ryhmään *maksaa* ja tarkistetaan uudelleen viikon kuluttua.
- Aiemmin ohitetut merkinnät säilyttävät vanhan tekstinsä, kunnes käytät toimintoa *Yritä ohitettuja uudelleen*.

**Early Access, suljetut pelitestit, rajasta päättää Steam (1.0.0):**

- **Early Access tunnistetaan nyt:** 0.9.8 kirjoitti yhä ”ei ilmaista SubID:tä” pelille Idle Medieval Tavern. Syy: jokaisella Steamin kauppasivulla on tyylisääntö, joka mainitsee ostoruudun, vaikka sivulla ei olisi lainkaan ostoruutua, ja tarkistus luuli sitä sellaiseksi. Nyt vain oikea ostoruutu lasketaan, joten luettelossa lukee *Early Access ilman ostomahdollisuutta – ei enää myydä uusille pelaajille*. Kun `/api/appdetails` ei tiedä sovelluksesta mitään (myynnistä poistetut pelit), luetaan nyt myös itse kauppasivu sen sijaan, että lukisi ”ei kauppasivua tilillesi”.
- **Suljetut testijaksot:** Gridiron, NightSpawn ja vastaavat sivut tarjoavat vain vaihtoehdon *Pyydä pääsyä* – luettelossa lukee nyt *suljettu testijakso – vain kauppasivun kohdan ”Pyydä pääsyä” kautta*.
- **Steam päättää rajasta, ei meidän laskurimme:** oma laskuri (noin 30 / 90 minuuttia) vain arvaa Steamin rajan; käsin tehdyt lisäykset ja toinen sovellus voivat viedä sen edelle (se näytti 32/30, vaikka käsin lisääminen toimi yhä). Kun se sanoo ”täynnä”, seuraavaa pakettia kokeillaan silti: jos Steam hyväksyy sen, Steam päättää siitä eteenpäin, kunnes se itse ilmoittaa rajasta; vasta silloin odotusaika alkaa.

**Lunastusjärjestys = luettelon järjestys (1.0.3):**

- **Näkyvä kärki otetaan ensin:** kun *Kauppahaku: uusimmat* oli valittuna ja luettelo lajiteltu saavutusten mukaan, lunastaja otti uusimmat nimikkeet (usein ilman tunnettua saavutusmäärää, siis kaukana luettelon alaosassa), kun taas luettelon kärki ei koskaan liikkunut. Nyt se ottaa paketit täsmälleen luettelon näyttämässä järjestyksessä: ylin nimike tarkistetaan, lisätään ja poistuu *Avoinna*-luettelosta, sitten seuraava nousee ylös.

**Kirjautumissivu, vaikka olet kirjautunut = aktivointiraja (1.0.5):**

- **Ei enää väärää ilmoitusta ”istunto vanhentunut”:** noin 30 lunastuksen jälkeen muutamassa minuutissa Steam vastasi seuraaviin lähettämällä ne kirjautumissivulleen – vaikka itse kirjautuminen oli kunnossa (tarkistus sanoi joka kerta *kirjautunut*). Sovellus piti sitä vanhentuneena istuntona, uusi sitä yhä uudelleen ja pyysi lopulta uusia evästeitä. Nyt se tarkistaa kirjautumisen: kirjautunut, mutta ohjattu kirjautumissivulle = Steamin aktivointiraja, joten tavallinen odotusaika alkaa ja istunto jätetään rauhaan.

## Steamin raja

Steam sallii noin **30 aktivointia 90 minuutissa** (liukuva ikkuna). Ohjelma laskee ne itse (`free_window_limit` / `free_window_minutes`, säädettävissä) ja odottaa odotusajan (oletus 91 minuuttia) sen sijaan, että jyskyttäisi Steamiä.

## Virheet selitettyinä

Jokainen Steamin vastaus (kaikki 84 ostotuloksen koodia) näytetään selkeästi sanoin ja ryhmiteltynä (raja, jo omistuksessa, aluelukitus, …). **HTTP 403 voimassa olevalla kirjautumisella** = tämä paketti on estetty, se ohitetaan. Jos paketista kieltäydytään, satunnaiset muut ratkaisevat (`free_random_checks`, oletuksena 2): jos yksi menee läpi, hylätty paketti ohitetaan, muuten ohjelma pitää tauon. Hiiren kakkospainike › *Ohita* / *Yritä uudelleen* käsin.

**Ei internetiä (0.8.9):** jos Steamiä ei tavoiteta lainkaan, sitä ei lasketa hylkäykseksi. Ohjelma näyttää *Ei internetiä*, odottaa yhteyden palaamista ja yrittää sitten samaa pakettia uudelleen. Katkokset eivät siis koskaan käynnistä odotusaikaa tai automaattista ohitusta.

## Vain lunastus (versiosta 1.0.5 alkaen)

*Käynnistä* vain lunastaa paketteja. Kun jatkuva kierto (`pipeline_loop`) on päällä, seuraavat paketit haetaan automaattisesti odotusajan jälkeen. Saavutukset ja Peliaika käynnistetään erikseen omilla välilehdillään; entinen automaattinen ketju (lataa kirjasto uudelleen → saavutukset → peliaika) poistettiin versiossa 1.0.5.

## Vahti (0.6.9)

Etsii N tunnin välein uusia ilmaistarjouksia (`free_watch_hours`, 0 = pois) ja lunastaa ne (tai vain ilmoittaa niistä).

## Siivoa ilmaiset lisenssit (0.7.0)

Luettelee tilisi ilmaiset lisenssit tyyppeineen (peli, demo, DLC, ohjelmisto) ja saavutuksineen. Poista ne, joita et halua (esim. kaikki demot). **Saavutuksia sisältävät pelit on suojattu** oletuksena.

**Miksi Ilmaispaketit näytti yhtäkkiä ~29 000 merkintää ~24 700:n sijaan?** Versioon 1.4.4 asti koko Steam-luettelo lisäsi noin 4 600 ilmoitettua mutta julkaisematonta (*Tulossa pian*) peliä, joita Steam kutsuu ilmaisiksi. Demoja ei lisätty. Versiosta 1.4.5 alkaen ne pysyvät välimuistissa ja ilmestyvät näkyviin vasta julkaisun jälkeen.

## Muiden kauppojen ilmaiset pelit (2.6.4)

Katsoo, mitä Epic, GOG ja Prime Gaming jakavat ilmaiseksi, ja kertoo sinulle. Näihin kauppoihin ei tarvitse kirjautua, eikä puolestasi lunasteta mitään: painike avaa kauppasivun, loput teet itse. Prime vaatii maksullisen Amazon Prime -jäsenyyden, eikä Amazon kerro päättymispäivää.

- **Yksi luettelo kolmelle kaupalle:** *Ilmaispaketit → Epic, GOG, Prime* näyttää, mitä Epic, GOG ja Prime Gaming juuri nyt jakavat, mihin asti ja mitä on ilmoitettu tulevaksi. Yksi napsautus avaa kauppasivun.
- **Kertoo ajoissa:** Uusista ilmaisista peleistä ilmoitetaan tietokoneella, puhelimessa ja halutessasi Discordissa ja muissa. Kohdassa ”Lisäasetukset” voit lisätä muistutuksen ennen päättymistä sekä ilmoitetut tulevat pelit. Kuittaamaasi ei mainita enää koskaan.
- **Ei kirjautumista, ei lunastamista:** Sovellus lukee vain kauppojen julkisia sivuja. Pelin hakeminen jää sinulle; ajattele sitä ystävänä, joka huutaa ”ilmaista pizzaa” mutta ei kanna sitä kotiisi.
- **Suoraan Primestä:** Amazon nimeää vain päivän, jona peli alkaa, ei koskaan päättymistä, joten luettelossa lukee ”päättymistä ei kerrottu”. Prime-pelit vaativat maksullisen Amazon Prime -jäsenyyden.
