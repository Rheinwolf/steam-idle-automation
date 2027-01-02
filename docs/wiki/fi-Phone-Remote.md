# Puhelinkaukosäädin 📱

Ohjaa tietokoneohjelmaa puhelimestasi – ei pilveä, ei tiliä. Puhelin keskustelee suoraan tietokoneesi kanssa.

## Kaksi tapaa

| | Selainsivu | Puhelinsovellus |
|---|---|---|
| Asenna | ei mitään – avaa sivu, *Lisää Koti-valikkoon* | Androidin `.apk` / iPhonen `.ipa` julkaisusta |
| Useita tietokoneita | ei | kyllä |
| Ilmoitukset taustalla | rajoitetusti | kyllä |

## Ota käyttöön (tietokone)

*Asetukset → Puhelinkaukosäädin* (2.8.9)

**1. Ota käyttöön**

Katso ja ohjaa tätä ohjelmaa puhelimestasi. Kolme vaihetta, sitten olet valmis.

**2. Missä haluat käyttää puhelintasi?**

- **Vain kotona:** Puhelin ja tietokone ovat samassa Wi-Fi-verkossa. Muuta ei tarvitse määrittää.
- **Kotona ja liikkeellä:** Kotona kaikki kulkee edelleen Wi-Fi-verkkosi kautta. Liikkeellä mukaan tulee oma ilmainen Cloudflare-postilaatikkosi. Liität puhelimen pariksi vain kerran, ja se vaihtaa näiden kahden välillä itsestään.

## Liitä pariksi (puhelin)

### Vain kotona

1. Puhelimen on oltava samassa Wi-Fi-verkossa kuin tämä tietokone.  
2. Avaa puhelinsovellus, napauta ”Lisää tietokone” ja skannaa tämä QR-koodi. Ilman sovellusta: skannaa se kameralla ja avaa linkki selaimessa.  
3. Jos Windows kysyy palomuurista, napsauta ”Salli käyttö”.  
Teet tämän vain kerran puhelinta kohti.  

### Kotona ja liikkeellä

1. Avaa puhelinsovellus. Ei ole väliä, missä olet; mobiilidata ja VPN käyvät hyvin.  
2. Napauta ”Lisää tietokone” ja skannaa tämä QR-koodi.  
Kerran puhelinta kohti riittää. Sen jälkeen se vaihtaa itsestään: kotona Wi-Fi, liikkeellä postilaatikkosi.  
Älä näytä koodia kenellekään muulle, sillä se päästää puhelimen sisään.  

## Asenna sovellus

- **Android:** lataa `SteamIdleAutomation-vX.Y.Z-Android.apk`, avaa se ja salli kerran *Asenna tuntemattomia sovelluksia*. Päivitykset asentuvat vanhan version päälle.
- **iPhone:** lataa `…-iOS-unsigned.ipa` ja asenna [Sideloadlylla](https://sideloadly.io/) ja ilmaisella Apple ID:lläsi. Apple antaa tällaisten sovellusten toimia 7 päivää; Sideloadly uusii ne, kun se on käynnissä tietokoneella.

## Mitä voit tehdä

Yleiskatsaus edistymisineen ja jäljellä olevine aikoineen; Peliajan, Saavutusten ja Ilmaispakettien käynnistys/pysäytys; luettelot hakuineen; yksittäisten pelien käynnistys; yhtäaikaisten pelien määrän muuttaminen; lokin lukeminen; ilmoitukset (tavoite saavutettu, paketteja lisätty, ajo valmis). Saavutukset käynnistyvät vasta, kun vahvistat sen puhelimella.

**Yhteyshälytys:** jos tietokonetta ei tavoiteta 30 minuuttiin (15–240, tietokoneittain asetettavissa), puhelin ilmoittaa siitä kerran ja uudelleen, kun se on palannut.

## Turvallisuus

- **Oletuksena pois käytöstä.**
- Jokainen pyyntö vaatii parikoodin; 10 väärää koodia lukitsee kyseisen osoitteen minuutiksi. *Uusi koodi* katkaisee jokaisen puhelimen yhteyden.
- **Salattu (0.7.7):** HTTPS varmenteella, jonka tietokone tekee itse. QR-koodissa on sen sormenjälki, joten sovellus hyväksyy vain *sinun* tietokoneesi (kiinnitys) – kukaan samassa Wi-Fissä ei voi kuunnella. Versiosta 0.8.2 alkaen varmenne tehdään koetellulla `cryptography`/OpenSSL-kirjastolla.
- **Uusi varmenne:** ei koskaan / jokaisessa käynnistyksessä (oletus) / X päivän tai viikon välein. Pariksi liitetyt puhelimet ottavat sen käyttöön itse.
- Selain varoittaa kerran varmennetta kohti (itse tehty) – se on odotettua.

## Pysyy pariksi liitettynä (1.2.2)

- Parikoodi, pariliitoksen salasana, Steam API -avain, IsThereAnyDeal-avain ja tekoälyavain tallennetaan **salattuina** tiedostoon `config.json` (Windows DPAPI – vain Windows-tilisi tällä tietokoneella voi avata ne). Vanhempien versioiden selväkieliset arvot salataan ensimmäisessä käynnistyksessä. Kun sovellus tai tietokone on käynnistetty uudelleen, puhelin vain yhdistää taas.
- Puhelinsovellus säilyttää pariliitoksensa puhelimen suojatussa tallennustilassa (Keystore / Keychain).
- **Uusi IP-osoite?** Sovellus kysyy kotiverkolta tietokonettaan (pariliitoksen salasanasta tehdyllä tunnuksella) ja ottaa uuden osoitteen itse. iPhone: sivulta asennetut sovellukset eivät saa lähettää tätä hakua – kirjoita uusi osoite kerran.

## Kertakoodit (1.2.2)

- Sovellus ei enää lähetä kiinteää koodia vaan **8-numeroisen kertakoodin** (TOTP, RFC 6238, HMAC-SHA256), joka vaihtuu 30 sekunnin välein ja tehdään pariliitoksen salasanasta. Kaapattu koodi on puolen minuutin kuluttua arvoton.
- Uusi pariliitos saa satunnaisen **128-merkkisen salasanan**. *🔑 Kertakoodien salasana …* tekee uuden tai ottaa omasi (16–128 näkyvää merkkiä). Sen muuttaminen katkaisee jokaisen puhelimen yhteyden – skannaa QR-koodi uudelleen.
- Puhelimen ja tietokoneen kellot saavat erota hieman; sovellus korjaa sen itse. Selainsivu käyttää edelleen parikoodia.

## Sovelluksen asetukset (1.2.2)

Rataskuvake sovelluksessa: **Aloitusnäyttö** – automaattinen (suoraan tietokoneelle, kun vain yksi näytetään), aina yleiskatsaus, viimeksi avattu tietokone tai yksi kiinteä tietokone. **Näytettävät tietokoneet** – piilota tietokoneet, joita et käytä; ne pysyvät pariksi liitettyinä.

## Puhelinsovellus: suoraan päätietokoneelle (2.2.4)

- **Yleiskatsauksen voi poistaa käytöstä:** Silloin sovellus avautuu aina päätietokoneeseesi, ja vasemman yläkulman nuoli on poissa. Muut tietokoneesi ja ”Lisää tietokone” ovat silloin välilehdellä Asetukset. Löydät sen sovelluksen asetusten ylimpänä kohdasta *Aloitusnäyttö*, ja myös päätietokone valitaan siellä.
- **Yhteystapa näkyy:** Tietokoneen nimen alla näet nyt, miten puhelin on yhteydessä: kotiverkko, Tailscale tai Cloudflare.

## Puhelinsovellus: ping ja muutosloki (2.2.6)

- **Ping-painike:** Yleiskatsauksessa korttien alla. Paina sitä ja odota, niin näet millisekunnit koko matkalta puhelimesta tietokoneelle ja takaisin sekä reitin, jota se kulki. Kortin napautus näyttää viimeiset mittaukset, mitä mitataan ja valinnat.
- **Muutosloki sovelluksessa:** Napauta asetuksissa sovelluksen versiota: jokainen versio, uusin ensin, omalla kielelläsi, mukana haku ja merkit puhelimen ja tietokoneen versiolle. Kopio jää puhelimeen, joten sen voi lukea myös ilman internetiä.

## Puhelinsovellus: pingin historia (2.3.3)

- **Jokainen ping säilyy:** Tietokone kirjoittaa jokaisen mittauksen välimuistitietokantaansa, ja puhelin lataa historian sieltä, päivältä, viikolta tai kokonaan. Uusi puhelin tai uudelleen asennettu sovellus näyttää vanhat mittaukset heti. Tietokoneella voit poistaa sen käytöstä tai asettaa, kuinka kauan pingit säilyvät.
- **Kaksi suuntaa:** Puhelimesta tietokoneelle mittaa puhelin, tietokoneelta puhelimeen tietokone. Molemmat ovat edestakaisia matkoja, koska yhdensuuntainen aika vaatisi kaksi kelloa, jotka ovat samaa mieltä millisekunnilleen.

## Puhelinsovellus: loki pienenä päätteenä (2.4.8)

- **Lataa kuin hakkerielokuvassa:** Avaa *Loki*, ja tietokoneen oikea loki kiitää läpi rivi riviltä. Jokainen tilarivi on mitattu: tie tietokoneelle, salaus, kuinka nopeasti tietokone vastasi ja montako riveistä on perillä, lukuna ja prosentteina.
- **Pysyy livenä:** Uudet rivit ilmestyvät alas itsestään. Vieritä ylös lukeaksesi rauhassa, ja yksi napautus vie takaisin uusimmalle riville. Koko lokin voi kopioida. Ohjelman uudelleenkäynnistyksen jälkeen tietokone näyttää myös viimeiset rivit sitä ennen.
- **Ei enää vahingossa ”tyhjää”:** Sivulla luki ”Loki on tyhjä” silloinkin, kun se vielä latasi tai tietokone ei vastannut. Nyt se kertoo, mitä on meneillään ja miksi. iPhonessa myös tausta täyttää taas koko leveyden.
- **Kaikki säädettävissä:** Nopeus (tai ei näytöstä lainkaan), kerran käyntiä kohti tai joka kerta, vihreä, meripihka, valkoinen tai sovelluksen väri, rivien määrä, fonttikoko ja rivitys.

### Puhelimen loki on live ja niin pitkä kuin haluat (2.7.4)

- **Reaaliajassa:** uusi rivi on puhelimessa samalla hetkellä, kun tietokone kirjoittaa sen, myös liikkeellä Cloudflare-postilaatikkosi kautta. Tähän asti rivejä tuli kokonainen nippu muutaman sekunnin välein.
- **Niin monta riviä kuin haluat:** valitse 100, 200, 500, 1000, 2000, 5000 tai kaikki, mitä lokitiedostossa on, suoraan lokisivun ylälaidasta. Kaikki kiitää läpi, ja valtavakin tiedosto on ruudulla nopeasti.
- **Koko lokitiedosto:** puhelin näyttää nyt sen, mitä tietokone kirjoittaa lokitiedostoonsa, ei vain ohjelmaikkunan rivejä. Voit vaihtaa takaisin, ja voit valita livenä, 3, 5 tai 15 sekunnin välein tai vain käsin.
- **Mitä se vaatii:** tietokoneen ja puhelinsovelluksen tästä versiosta alkaen. Vanhemman tietokoneen kanssa sivu etsii uusia rivejä 3 sekunnin välein.

### Loki ei enää katkea latautuessaan (2.8.3)

- **Kaikki tulee todella perille:** valinnalla ”Kaikki” loki saattoi loppua muutaman tuhannen rivin jälkeen, koska yksi ainoa kadonnut vastaus päätti koko latauksen. Mobiilidatalla, VPN:n tai Cloudflare-postilaatikkosi kautta niin käy helposti. Nyt sovellus kysyy itse uudelleen ja jatkaa täsmälleen samalta riviltä, niin ettei mitään puutu eikä mikään ole kahdesti.
- **Se mukautuu yhteyteen:** palat kasvavat nopealla yhteydellä ja pienenevät huonolla. Jos yhteys on poissa pidempään, kaikki tähän asti ladattu jää, ja loki jatkuu itsestään heti yhteyden palattua tai painikkeella ”Jatka lataamista”. Vain puhelinsovelluksen on oltava tätä varten uusi.

## Kerro tietokoneellesi, mitä tehdä: äänikomennot puhelinsovelluksessa (3.1.1)

- **Sano tai kirjoita se:** yleiskatsauksen mikrofonipainike avaa sivun. ”Käynnistä Portal 2”, ”Pysäytä kaikki” ja ”12 peliä yhtä aikaa” toimivat, ja tietokone löytää pelin, vaikka nimestä olisi ymmärretty vain puolet.
- **Ensin näytetään, sitten suoritetaan:** näet, mitä kuultiin ja mitä tietokone tekisi, ja vasta napautuksesi suorittaa sen. Halutessasi se suoritetaan 3 sekunnin kuluttua tai kysytään vain epävarmoissa tapauksissa. Saavutusten avaaminen vaatii aina oman napautuksensa.
- **Ei uutta palvelua, ei kuluja:** puhelimen puheentunnistus kuuntelee ja tietokoneesi ymmärtää lauseen, 41 kielellä. Android-sovellus ei saa pääsyä mikrofoniin; iPhone kysyy kerran.
- **iPhone: myös Sirillä ja Pikakomennoilla:** ”Komento sovellukselle GAMING-PC” kysyy lauseen, toistaa ymmärtämänsä ja tekee sen sitten.

## Android-sovellus: rakennettu alusta asti uudelleen Pixel-ulkoasuun (2.5.0)

- **Googlen omat rakennuspalikat:** Android-sovellus käyttää nyt Googlen uusinta muotoilua, Material 3 Expressivea: taustakuvasi värit, suuret numerot, liikkuvat edistymisaallot ja oikeat pelien kansikuvat. Se näyttää ja liikkuu kuin Pixel-puhelimen sovellukset.
- **Kaikki on taas mukana:** Jokainen sivu, viesti ja asetus tuli mukana, lisäksi tunteja yhteensä livenä kahdella desimaalilla ja ruutu pika-asetuksiin. Lataus kutistuu 58 megatavusta alle 4 megatavuun.
- **Liitä kerran uudelleen pariksi:** Asenna se vanhan sovelluksen päälle ja skannaa tietokoneesi QR-koodi uudelleen. Sovellus muistuttaa siitä. Tietokoneella ei muutu mitään. Android 17 kysyy lisäksi, saako sovellus puhua kotiverkkosi laitteille.
- **Kaksi oikeaa sovellusta:** Molemmat puhelinsovellukset on nyt kirjoitettu oman puhelimensa kielellä, yhteinen Flutter-koodi on poissa. Erillinen iPhone-tiedosto iOS 17:ää vanhemmille päättyy siksi versioon v2.4.9.

## Vuosikatsaus on nyt myös puhelimessa (2.7.7)

- **Tietokoneesi henkilöstökansio, sivu kerrallaan pyyhkäistävänä:** kansi, kellokortti, vuorot, tehtävät, palkinnot ja työtodistus, samoin luvuin kuin tietokoneohjelmassa. Leima iskeytyy tässäkin, ja sen tuntee.
- **Mukana Steam Replay:** Steamin omat luvut ovat tietokoneesi lukujen rinnalla. Tietokone kysyy Steamiltä, joten kirjautumisesi pysyy tietokoneella.
- **Mistä sen löytää:** sivulta ”Kirjasto” ympäri vuoden ja vuodenvaihteen aikaan heti puhelinsovelluksen ensimmäiseltä sivulta. Voit katsoa myös aiempia vuosia.
- **Tietokoneella tekemäsi valinnat pätevät täälläkin:** piilotetut nimet, asiallinen todistus ja Steam Replay -sivu otetaan mukaan. Tietokone ja puhelinsovellus tarvitsevat tämän tai uudemman version.

## Tiedotustaulu internetkatkoksen jälkeen (2.5.1)

- **Ilmoitustaulu puhelimessa:** Kun seuraavan kerran avaat puhelinsovelluksen, sen päällä on kerran taulu: kuinka kauan tietokone oli poissa, mikä jatkoi ja mikä saapui. Viesti kertoo, milloin tietokone on palannut ja miten vertailu päättyi.

### Kuittaa internetkatkokset, katso ne myöhemmin uudelleen ja näe kaikki IP-osoitteet (2.8.5)

- **Kuitattu on poissa:** katkoksesta kertovassa huomautuksessa on painike ”Merkitse luetuksi”. Sen jälkeen se katoaa yleiskatsauksesta tietokoneella ja jokaisella puhelimella. Ennen se jäi näkyviin koko päiväksi.
- **Katkosten historia:** tietokone kirjaa, milloin internet oli poissa, kuinka kauan ja saapuiko kaikki sen jälkeen Steamiin. Tietokone ja puhelin näyttävät sen kohdassa ”Internet ja IP-osoitteet”, mukana lukumäärä, kokonaisaika ja pisin katkos. Kuinka kauan sitä säilytetään, lasketaanko lyhyet katkokset ja kirjataanko mitään ylipäätään, on sinun päätettävissäsi (*Asetukset → Välimuisti*).
- **Millä laitteella on mikäkin IP:** sama sivu luettelee tietokoneesi ja puhelintesi osoitteet: kotiverkko, mobiiliverkko, VPN ja osoite, jonka internet näkee, maineen. Napautus kopioi osoitteen. Internetissä näkyvä osoite tulee Cloudflarelta; sen voi poistaa käytöstä.
- **Cloudflare pysyy Cloudflarena:** puhelinsovellus sanoi joskus ”kotiverkko”, vaikka se oli yhteydessä Cloudflaren kautta. Se luki tiedon ”ei vielä tiedossa” muodossa ”kotona”. Nyt se näyttää tien, jota viimeisin vastaus todella kulki, eikä mitään niin kauan kuin vastausta ei ole.

### Ansalanka: kuinka paljon puuttuu, miksi ja miten sen voi korjata (2.8.6)

- **Ei enää ”jokin on vialla”:** ansalanka nimeää jokaisen pelin, jota asia koskee, sekä sovelluksen tunnit, Steamin tunnit, niiden välisen eron ja ajan, josta lähtien Steam ei enää laske. Alla on todennäköinen syy, esimerkiksi internetkatkos kellonaikoineen, tietokoneella ja puhelimessa.
- **Korjaa yhdellä napautuksella:** ”Käynnistä peli uudelleen” sulkee pelin, käynnistää sen uudelleen ja ottaa puuttuvan ajan kiinni. Kun ”Korjaa itsestään” on päällä, sovellus tekee sen yksin, enintään kahdesti peliä kohti; sitten se kertoo, mikä muu auttaa. Molemmat voi poistaa käytöstä, ja sivu näyttää, mitä korjattiin ja laskeeko Steam taas.
- **Aikaisempi hälytys:** sovelluksen päivitys ei enää aloita odotusta alusta. Jo päättyneelle pelille riittää hälytykseen 30 puuttuvaa minuuttia kolmen tunnin sijaan. Molemmat rajat ovat asetuksissa.

## Android-sovellus päivittää itsensä (2.5.2)

- **Päivittyy itsestään (Android):** Sovellus etsii uutta versiota GitHubista, lataa sen ja asentaa sen. Salli sille kerran sovellusten asentaminen; Android 12:sta alkaen se ei sen jälkeen enää kysy. Vanhemmat puhelimet näyttävät Androidin kysymyksen joka kerta. Painike, jolla sen voi tehdä heti, on kohdan ”Mitä uutta” ylälaidassa.
- **Kuten haluat:** Asenna itsestään, lataa ja kysy, vain kerro tai pois. Kohdassa ”Lisäasetukset”: kuinka usein se etsii, vain Wi-Fissä, milloin se saa asentaa, vain ladattaessa.
- **Tarkistettu ennen asennusta:** Sovellus vertaa tiedoston tarkistussummaa GitHubin summaan ja sen allekirjoitusta omaansa. Tiedosto, joka ei täsmää, poistetaan.
- **iPhone:** Apple ei anna tietokoneelta asennetun sovelluksen korvata itseään. Sovellus kertoo, kun uusi versio on olemassa, ja johdattaa tiedoston luo.

## Android-sovellus: takaisin vanhempaan versioon ja uusi nimi (2.7.5)

- **Takaisin vanhempaan versioon:** avaa vanhempi versio Android-sovelluksen muutoslokista ja napauta ”Palaa versioon …”. Varoitus kertoo, mikä voi mennä vikaan ja mitä menetät. ”Jatka” pysyy lukittuna 10 sekuntia. Sovellus tarkistaa GitHubista tulevan tiedoston ennen sen käyttöä.
- **Versiosta 2.7.5 alkaen kaikki säilyy:** nämä versiot korvaavat toisensa kumpaankin suuntaan, mukana pariksi liitetyt tietokoneesi, asetuksesi ja viestisi. Sovellus kirjaa ensin asetuksesi muistiin ja täydentää palatessasi sen, mitä vanha versio pudotti pois.
- **Vanhemmat kuin v2.7.5:** Android sallii tämän vasta poistamisen jälkeen, ja se poistaa puhelimesta pariksi liitetyt tietokoneet, asetukset ja viestit. Sovellus laittaa tarkistetun tiedoston kansioon ”Lataukset” ja näyttää jäljellä olevat kolme vaihetta. Tietokoneella ei muutu mitään.
- **Automaattiset päivitykset sen jälkeen:** oletuksena sovellus vain kertoo uusista versioista, jottei se kiipeä itsestään takaisin ylös. Valitset tämän kohdassa *Sovelluksen asetukset → Sovelluksen päivitykset → Lisäasetukset*.
- **Uusi nimi:** puhelinsovelluksen nimi on nyt Androidissa ja iPhonessa *SIA: Remote Control*, kuvakkeen alla lyhyesti *SIA Remote*. SIA tarkoittaa Steam Idle Automationia. Pariksi liitetyt tietokoneesi säilyvät. Paluutietä ei ole iPhonessa, koska Apple ei salli sitä.

## Android: widget aloitusnäytölle (3.1.0)

- **Tietokoneesi aloitusnäytöllä:** widget näyttää edistymisen, jäljellä olevan ajan ja käynnissä olevat pelit kansikuvineen, jotka täyttyvät väristä lähestyessään tavoitetta. Se mukautuu kokoonsa kapeasta kaistaleesta kokonaiseen luetteloon. Napautus avaa asiaan kuuluvan sivun tai pelin, yksi painike kysyy uudelleen, toinen käynnistää tai pysäyttää. Widget voi vain pysäyttää saavutukset, koska sovellus kysyy ennen kuin avaa yhtäkään.
- **Jokaisella widgetillä omat asetukset:** mikä tietokone, peliaika, saavutukset, ilmaispaketit vai kaikki yhdellä silmäyksellä, vaalea vai tumma, läpinäkyvyys, tekstin koko, pelien määrä ja järjestys ja paljon muuta. Lisää se sovelluksen asetuksista tai pitämällä sormea aloitusnäytön vapaassa kohdassa; Android 12:sta alkaen muutat sitä pitämällä sormea widgetin päällä.
- **Säästää akkua, myös poissa kotoa:** se kysyy 30 minuutin välein (säädettävissä, tai vain napautettaessa), pitää tauon akun ollessa vähissä ja toimii myös Cloudflare-postilaatikkosi kautta. Kun sovellus tai ”Ilmoita heti” on päällä, se vain kuuntelee mukana. Jos tietokonetta ei tavoiteta, viimeiset luvut jäävät kellonaikoineen. Demossa se näyttää vain keksityn tietokoneen.
- **Android: ”Näytä pelien kansikuvat” voidaan poistaa käytöstä:** silloin sovellus ja widget eivät lataa kuvia Steamistä. Tietosuojaseloste lupasi jo tämän kytkimen, mutta tähän asti se oli vain iPhone-sovelluksessa.

## iPhone: widget saa Androidin kiinni (3.1.3)

- **Suuri versio, jäljellä oleva aika ja painikkeet:** widgetistä on nyt myös suuri koko, ja iPadissa erittäin suuri, jossa on luettelo käynnissä olevista peleistä ja niiden väriltään täyttyvistä kansikuvista. Se näyttää jäljellä olevan ajan. Yksi painike kysyy uudelleen, toinen käynnistää tai pysäyttää, molemmat sovellusta avaamatta. Saavutukset voi siellä vain pysäyttää, koska sovellus kysyy ennen kuin avaa yhtäkään.
- **Jokaisella widgetillä omat asetukset:** pidä sormea sen päällä ja valitse ”Muokkaa widgetiä”. Mikä tietokone, mikä alue vai kaikki yhdellä silmäyksellä, vaalea vai tumma, väri, tekstin koko, pelien määrä ja järjestys, kuinka usein se kysyy ja paljon muuta.
- **Se kysyy tietokoneelta itse:** 30 minuutin välein, ellet valitse toisin, myös Cloudflare-postilaatikkosi kautta. Virransäästötilassa se pitää tauon. Jos tietokonetta ei tavoiteta, viimeiset luvut jäävät kellonaikoineen.
- **Tyhjä widget kertoo syyn:** napautus vie sovelluksen uudelle sivulle, jolla on syy, ohjeet ja esikatselu. iPhone-tiedosto nimeää nyt lokeron, jonka sovellus ja widgetit jakavat, jotta AltStore ja SideStore voivat ottaa sen käyttöön. Sideloadlyllä ja ilmaisella Apple ID:llä widget jää luultavasti edelleen tyhjäksi.

## Puhelimen asetukset uudessa järjestyksessä, alusta alkaen samat kaikkialla (3.1.5)

- **Kaikki tietokoneen asetukset yhdessä paikassa:** puhelinsovelluksen tietokonesivun alimpana on nyt kohta ”Kaikki tietokoneen asetukset”. Siinä on myös tietokoneen ulkoasusivu, ja monet painikkeet toimivat sieltäkin, esimerkiksi uusi tarkistus tai testiviesti. Se, mikä onnistuu vain tietokoneella, kuten avainten syöttäminen, kirjautuminen ja poistaminen, luetellaan siellä nimeltä eikä vain puutu.
- **Samat asetukset kaikkialla, alusta alkaen päällä:** aivan sen yläpuolella valitset, jaetaanko jotakin ja mitä. Tietokoneesi ja sen puhelimet ovat nyt itsestään yhtä mieltä. Puhelin kertoo siitä kerran, ja yksi napautus kumoaa sen ja tuo sen omat asetukset takaisin. Aiemmin kieltäytyneet jätetään rauhaan.
- **Uusi kytkin tietokoneella:** ”Ota puhelimet mukaan synkronointiin” puhelinkaukosäätimen asetuksissa, alusta alkaen päällä. Puhelimet, jotka eivät saa muuttaa asetuksia, jätetään pois.
- **Ei vieläkään koskaan jaeta:** ulkoasua, värejä ja kaikkea salaista. Se, millä puhelin voisi lukita itsensä ulos, muutetaan edelleen vain tietokoneella.

## Android- ja iPhone-sovellukset samalla viivalla (3.1.4)

- **Android, sovellusta avaamatta:** livenä näkyvän edistymisen voi rajata peliaikaan, saavutuksiin tai ilmaispaketteihin, se pysäyttää kaiken yhdellä painikkeella ja näyttää lähtölaskennan seuraavaan valmistuvaan peliin. Sovelluskuvakkeen painaminen pitkään tarjoaa tilan, peliajan, ilmaispaketit ja pysäytyksen.
- **Android, sovelluksessa:** käynnistä ja pysäytä peli suoraan luettelosta, jaa sen kauppasivu, suodata sen saavutuksia ja näe, milloin avasit ne. Uusia asetuksia: kuinka usein luvut päivittyvät, kysymys ennen pysäyttämistä, värinä ja piilotettu esikatselu sovellusvaihtajassa (Android 13 ja uudemmat).
- **iPhone:** luettelot latautuvat itsestään lisää, kun pääset loppuun. Jos iOS estää kameran tai ilmoitukset, sovellus sanoo sen nyt ja johdattaa oikeaan asetukseen mustan kuvan tai tyhjän sijaan.
- **Samassa tahdissa:** nämä asetukset kulkevat nyt Androidin ja iPhonen välillä, myös se, mitkä tunnit ranking laskee. Värit ja ulkoasu pysyvät erillisinä jokaisella laitteella. Se, minkä vain toinen järjestelmä sallii, pysyy siellä, esimerkiksi itsensä päivittäminen Androidissa.

## Tallenna-painike sen sijaan, että kaikki muuttuisi heti (3.1.6)

- **Tallenna-painike:** asetukset, jotka rakentavat käynnissä olevan luettelon uudelleen (minuutit peliä kohti, tavoite, järjestys, poissulut ja muut), odottavat nyt, kunnes painat ”Tallenna”. Tallentaminen pysäyttää kaikki käynnissä olevat pelit ja aloittaa uudelleen uusilla asetuksilla. Niiden kertynyt aika lasketaan.
- **Android ja iPhone:** samoilla asetuksilla on siellä sama painike. Useat muutokset menevät tietokoneelle yhdessä.

## Vertaa saavutuksia (3.2.6)

- **Myös Androidissa ja iPhonessa:** ”Vertaa saavutuksia” sovelluksen tilastosivulla ja jokaisen pelin sivulla: ranking, yksi kaveri ja pelin jokainen saavutus päivämäärineen. Tietokoneella päätät, mitkä puhelimet saavat nähdä sen (`remote_friend_achievements`): kuten tuntien kohdalla, kaikki, ne joilla on ”Ohjaus”, vain ylläpitäjän puhelimet tai ei mikään. Se kulkee salattuna, eikä puhelin tallenna siitä mitään.

## Koko puhelinsovellus reaaliajassa (3.7.1)

- **Mitä tietokoneella tapahtuu, on heti puhelimessa:** jokainen sivu, joka näyttää jotakin tietokoneeltasi, pysyy itsestään mukana, jopa kerran sekunnissa. Tämä koskee yleiskatsausta, luetteloita, tilastoja, latauksia ja kaikkia muita. Tähän asti jokainen sivu kysyi uudelleen muutaman sekunnin välein.
- **Vain muuttunut matkustaa:** tietokone odottaa, kunnes jokin on toisin, ja lähettää sitten vain sen osan. Kun mitään ei tapahdu, lähetetään tuskin mitään.
- **Ilmaista myös liikkeellä:** Cloudflare-postilaatikkosi kautta sovellus pitää nyt yhden linjan auki, kun katsot sitä. Cloudflare laskee kaksikymmentä sen viestiä yhdeksi pyynnöksi. Myös tietokone laskee mukana: monen tunnin jälkeen samana päivänä se lähettää harvemmin, 5 ja myöhemmin 30 sekunnin välein, jotta ilmainen raja riittää.
- **Määritä postilaatikkosi vielä kerran:** avoin linja tarvitsee sen uuden version. Tietokone kertoo siitä, se vie muutaman napsautuksen, eikä yhtäkään puhelinta tarvitse liittää uudelleen pariksi. Siihen asti sovellus kysyy liikkeellä muutaman sekunnin välein kuten ennenkin.
- **Android ja iPhone:** molemmat sovellukset osaavat sen. Sovelluksen asetuksissa kohta ”Päivitä reaaliajassa” tarjoaa vaihtoehdot ”Aina”, ”Vain suoralla tiellä” ja ”Pois”. Sitä ei ole vielä kokeiltu oikealla iPhonella.

## Peli-ilta Steam-kavereidesi kanssa (3.6.7)

- **Androidissa ja iPhonessa:** samat ryhmät, suodattimet ja arvonta, myös demossa. Tietokoneella päätät, mitkä puhelimet saavat nähdä sen (`remote_night`): kuten tuntien kohdalla, kaikki, ne joilla on ”Ohjaus”, vain ylläpitäjän puhelimet tai ei mikään. Nimet kulkevat salattuina, eikä puhelin tallenna niistä mitään.
- Kaveriesi nimet ja tieto siitä, mitä pelejä heillä on, kulkevat silloin tältä tietokoneelta puhelimeen, aina salattua yhteyttä pitkin. Steam näyttää molemmat joka tapauksessa kaikille, eikä puhelin tallenna niistä mitään.

## Vertaa peliaikaasi kavereihin myös puhelimessa (3.2.1)

- **Android ja iPhone:** vertailu Steam-kavereihisi avautuu nyt sovelluksen tilastosivulta: sijasi, kuka on juuri ylä- ja alapuolellasi, kaikki järjestyksessä ja jokainen peli sitä eniten pelanneen kaverin vieressä. Kaikki tunnit tai viimeiset kaksi viikkoa, mukana haku.
- **Yksi kaveri:** napauta nimeä, niin näet rinnakkain jokaisen pelin, jonka molemmat omistatte, kaikki tai vain ne, joissa toinen teistä on edellä. ”Lue uudelleen” kysyy Steamiltä uudelleen tietokoneen kautta.
- **Nimet pysyvät käsissäsi:** ne menevät vain pariksi liitettyihin puhelimiin ja vain salatun yhteyden kautta, eikä puhelin tallenna niistä mitään. Tietokoneella päätät, mitkä puhelimet saavat nähdä ne: kaikki, ne joilla on ”Ohjaus”, vain ylläpitäjän puhelimet tai ei mikään (`remote_friends`).

## Molemmat ajat puhelimessa: nykyisille peleillesi ja kaikkien ilmaispakettien kanssa (3.7.2)

- **Puoliaika rehellisesti kerrottuna:** Ilmaispakettien ollessa käynnissä puhelimen Peliaika-sivu näyttää kaksi aikaa, kummankin prosenttilukuineen, yhtä lailla Androidissa ja iPhonessa: kunnes nykyiset pelisi ovat valmiita ja kunnes on valmista kaikki, mitä Ilmaispaketit vielä tuo. Alla lukee, montako pakettia on vielä tulossa ja milloin kaiken pitäisi olla valmista. Myös selainsivu näyttää sen.
- **Yksi arvio kaikille:** työpöytäsovellus, puhelimet ja selainsivu laskevat nyt samoilla luvuilla. Tähän asti puhelimet eivät tienneet, että Ilmaispaketit lisää jatkuvasti pelejä tai että saavutukset vievät paikkoja peliajalta.

## Steam-kirjautuminen puhelimella toimii taas, ja ennen sen päättymistä varoitetaan (3.7.3)

- **Steam haluaa nähdä sen omin silmin:** Steam-sovellus ei enää hyväksy kirjautumislinkkiä, jonka toinen sovellus avaa, vaan vaatii skannaamisen. Siksi tietokone näyttää nyt QR-koodin suurena kaiken edessä, ja puhelinsovellus johdattaa Steamin skanneriin, yhtä lailla Androidissa ja iPhonessa. Jos Steam-sovellus on toisella laitteella, puhelin voi näyttää koodin itse.
- **Varoitus ennen valojen sammumista:** jos kirjautuminen ei enää pysty uusimaan itseään, esimerkiksi uuden Windowsin jälkeen, tietokone ja puhelin kertovat sen sen vielä toimiessa, jäljellä olevien tuntien kera. Tähän asti se vain loppui päivää myöhemmin. Molemmat voi poistaa käytöstä.

## Peliaika rakennetaan lohkoista, omalla sivullaan (3.1.7)

- **Lohkoja pitkän asetusluettelon sijaan:** se, mitä on käynnissä, kuinka kauan ja missä järjestyksessä, asetetaan nyt itse Peliaika-sivulla. Suunnitelma koostuu lohkoista, jotka ajetaan peräkkäin, esimerkiksi: ensin maksulliset pelit 36–384 tuntiin asti, sitten jokainen ilmainen peli 10 tuntiin asti. Voit pitää useita suunnitelmia ja vaihtaa niiden välillä.
- **Android ja iPhone:** samat lohkot avautuvat sovelluksen Peliaika-sivulta.

## Korttivahti (3.3.1)

- **Myös Androidissa ja iPhonessa:** keräilykorttien sivu kertoo, milloin tietokone viimeksi katsoi, milloin se katsoo uudelleen ja miksi se odottaa. Myös kaikki asetukset ovat siellä.

## Tarkkaile ja tallenna Workshop-modejasi (3.5.9)

- **Androidissa ja iPhonessa:** sama luettelo hakuineen ja suodattimineen, myös demossa. Sieltä voit käynnistää uuden katsomisen tai kopioinnin; tiedostot pysyvät aina tietokoneella, eikä kansioita koskaan lähetetä.
- Puhelimet näkevät modit tiloineen ja kokoineen, mutta eivät koskaan tämän tietokoneen kansioita. Kopiot päätyvät aina tietokoneelle. Piilotetut pelit pysyvät piilossa.

## Ohjelmia, jotka käynnistyvät ja sulkeutuvat peliesi mukana (3.5.8)

- **Androidissa ja iPhonessa:** näet, mitkä ohjelmat ovat auki ja mitä viimeksi tapahtui, myös demossa, ja voit ottaa kunkin käyttöön tai pois käytöstä. Puhelin ei voi lisätä eikä käynnistää ohjelmaa, eikä se koskaan näe tiedostoa tai kansiota.
- Puhelin näkee ohjelmien nimet, ovatko ne auki ja mitä viimeksi tapahtui, ei koskaan tiedostoa tai kansiota. Puhelimet, jotka saavat ohjata, voivat ottaa ohjelman käyttöön tai pois käytöstä. Ne eivät voi lisätä eivätkä käynnistää ohjelmaa.

## Muiden kauppojen pelisi verrattuna Steamiin (3.5.6)

- **Androidissa ja iPhonessa:** sama luettelo hakuineen ja suodattimineen, myös demossa. Kansioita ei koskaan lähetetä, piilotetut pelit pysyvät poissa, ja sinä päätät, mitkä puhelimet saavat nähdä sen.
- Puhelin saa nimet, kaupat, tiedon siitä, onko peli asennettu, tuntisi ja vastaavuuden Steamin kanssa. Se ei koskaan saa kansiota. Piilotetut pelit jäävät pois.

## Omat muistiinpanot, arvosanat ja tilat jokaiselle pelille (3.5.5)

- **Androidissa ja iPhonessa:** lue, kirjoita, arvostele ja kiinnitä sohvalla, myös demossa. Jos muistiinpanoa on sillä välin muutettu tietokoneella, mitään ei korvata; saat siitä sen sijaan tiedon. Puhelin ei säilytä kopiota, ja sinä päätät, mitkä puhelimet saavat nähdä muistiinpanot.
- Puhelin saa kaiken kirjoittamasi, arvosanasi, tilat ja tuntisi, aina salattuina. Se ei säilytä niistä mitään. Puhelimet, jotka saavat ohjata, voivat myös kirjoittaa. Piilotetut pelit jäävät pois.

## Katso Steam Cloudissasi olevat pelitallennukset ja kopioi ne tietokoneellesi (3.5.3)

- **Androidissa ja iPhonessa:** sama luettelo hakuineen ja suodattimineen, myös demossa, ja painike, joka saa tietokoneen kopioimaan yhden pelin tai kaikki. Kopiot päätyvät aina tietokoneelle, eikä puhelin näe tiedostojen nimiä.
- Puhelimet näkevät pelit sekä niiden tiedostojen määrän ja koon, eivät koskaan tiedostonimiä tai sisältöä. Kopiot menevät aina tietokoneelle. Piilotetut pelit jäävät pois.

## Kuinka moni pelaa pelejäsi juuri nyt (3.5.2)

- **Androidissa ja iPhonessa:** sama luettelo hakuineen ja suodattimineen, myös demossa. Piilotetut pelit pysyvät poissa.
- Puhelin saa peliesi nimet, niiden pelaajamäärät ja omat tuntisi. Piilotetut pelit jäävät pois.

## Näe, muuta ja palauta kaikkien peliesi käynnistysasetukset (3.5.0)

- **Androidissa ja iPhonessa vain luettavaksi:** käynnistysasetus voi käynnistää minkä tahansa ohjelman, joten puhelin ei voi muuttaa sellaista. Niissä olevat salasanat ja avaimet peitetään ennen kuin tietokone lähettää ne.
- Vain luettavaksi: käynnistysasetukset voivat käynnistää minkä tahansa ohjelman, joten niitä muutetaan vain tietokoneella. Niiden salasanat ja avaimet peitetään, piilotetut pelit jäävät pois.

## Näe, mitä DLC:itä peleistäsi puuttuu ja mitä ne maksavat (3.4.9)

- **Myös Androidissa ja iPhonessa:** kirjaston sivu ”Peliesi DLC:t” näyttää samat luettelot. Puhelin ei tallenna niistä mitään.
- Puhelin saa puuttuvien DLC:iden nimet ja hinnat sekä tiedon, montako DLC:tä sinulla on kustakin pelistä. Piilotetut pelit jäävät pois.

## Näe, mitä pelejäsi ei voi enää ostaa (3.4.7)

- **Myös Androidissa ja iPhonessa:** kirjaston sivu ”Ei enää myynnissä” näyttää saman luettelon. Puhelin ei tallenna siitä mitään.
- Puhelin saa näiden pelien nimet, tiedon, mistä lähtien ne ovat olleet poissa, ja tuntisi niissä, pyynnöstä myös toivelistasi pelit. Piilotetut pelit jäävät pois.

## Steamin lataukset yhdellä silmäyksellä (3.4.6)

- **Myös Androidissa ja iPhonessa:** kirjaston sivu ”Steamin lataukset” näyttää saman. Puhelin, joka saa ohjata, voi panna idlauksen antamaan tilaa tai jatkamaan. Puhelin ei tallenna siitä mitään.
- Puhelin saa tiedon siitä, mitä Steam lataa ja on ladannut, nimet ja koot, nopeuden ja sen, antaako idlaus tilaa. Ei kansioita. Puhelin, joka saa ohjata, voi panna idlauksen antamaan tilaa tai jatkamaan.

## Pura häpeäpinosi (3.4.4)

- **Myös Androidissa ja iPhonessa:** kirjaston sivu ”Häpeäpino” näyttää samat luettelot. Puhelin, joka saa ohjata, voi myös asettaa pelin tilan. Puhelin ei tallenna niistä mitään.
- Puhelin saa peliesi nimet tiloineen, omat tuntisi, läpipeluuajan ja tiedon, milloin viimeksi todella pelasit. Se voi myös asettaa pelin tilan.

## Palkintokaappi harvinaisimmille saavutuksillesi (3.4.3)

- **Myös Androidissa ja iPhonessa:** kirjaston sivu ”Palkintokaappi” näyttää samat luettelot ja kytkimen. Puhelin ei tallenna niistä mitään.
- Puhelin saa harvinaisimpien saavutustesi nimet peleineen, pisteet ja summat. Piilotetut pelit jäävät pois.

## Päiväkirja siitä, mitä todella pelasit (3.4.1)

- **Myös Androidissa ja iPhonessa:** kirjaston sivu ”Pelipäiväkirja” näyttää samat luettelot. Puhelin ei säilytä niistä mitään eikä voi poistaa mitään.
- Puhelin saa tiedon, milloin pelasit mitäkin peliä ja kuinka kauan, sekä kirjastosi todelliset tunnit. Puhelimesta ei voi muuttaa eikä poistaa mitään.

## Mitkä pelit voivat lähteä, kun asema on täynnä (3.4.0)

- **Myös Androidissa ja iPhonessa:** kirjaston sivu ”Vapauta tilaa” näyttää jokaisen aseman ja saman luettelon. Puhelimet, jotka saavat ohjata tietokonetta, voivat suojata pelin. Mitään asennusta ei voi poistaa puhelimesta.
- Puhelin saa kunkin aseman lyhyen nimen ja vapaan tilan sekä kunkin pelin nimen, koon, omat tunnit, viimeisen pelaamisen ja pelitallennuksen varmuuskopion iän. Ei kansioita. Puhelimesta ei voi poistaa mitään.

## Kuvakaappaukset kopioituvat itsestään omaan kansioosi (3.3.8)

- **Myös Androidissa ja iPhonessa:** kirjaston sivu ”Kuvakaappaukset” näyttää, montako kuvaa kustakin pelistä on ja monestako on kopio. Puhelimet, jotka saavat ohjata tietokonetta, voivat käynnistää uusien kopioinnin. Pienet esikatselukuvat puhelimessa ovat pois käytöstä, kunnes sallit ne tietokoneella, koska kuvakaappauksissa voi näkyä keskusteluja tai nimiä.
- Näihin puhelimiin menevät vain pelien nimet, määrät, päivämäärät ja koot. Puhelin, joka saa ohjata, voi myös kopioituttaa uudet kuvat.
- Pois, kunnes otat sen käyttöön, koska kuvakaappauksissa voi näkyä keskusteluja tai nimiä. Vain Steamin pieni esikatselu lähetetään, noin 200 pikseliä leveä, salatun yhteyden kautta ja vain, kun avaat pelin sovelluksessa. Puhelin ei tallenna sitä.

## Steam-tarkistus huomaa, kun Steam muuttaa jotakin (3.3.7)

- **Myös Androidissa ja iPhonessa:** kirjaston sivu ”Steam-tarkistus” näyttää jokaisen rivin, huomiota vaativat ensin. Puhelimet, jotka saavat ohjata tietokonetta, voivat käynnistää tarkistuksen. Tietokoneella valitset, mitkä puhelimet näkevät sen.
- Sivu näyttää vain, mitkä vastaukset ovat odotetunlaisia, ei koskaan, mitä niissä lukee.

## Steam-tasosi ja halvin tie ylöspäin (3.3.5)

- **Myös Androidissa ja iPhonessa:** kirjaston sivu ”Steam-taso” näyttää tason, tavoitteen ja luettelon. Puhelimet, jotka saavat ohjata tietokonetta, voivat panna sen kysymään Steamiltä uudelleen ja etsimään halvempia sarjoja. Tietokoneella valitset, mitkä puhelimet näkevät sen.
- Näihin puhelimiin menevät tasosi, XP:si ja halvimman tien merkit. Puhelin, joka saa ohjata, voi myös kysyttää tietokoneella Steamiltä uudelleen.

## Pelitallennukset varmuuskopioituvat itsestään (3.3.4)

- **Myös Androidissa ja iPhonessa:** kirjaston sivu ”Pelitallennukset” näyttää, millä peleillä on varmuuskopioita, miltä ajalta ja kuinka suuria. Puhelimet, jotka saavat ohjata tietokonetta, voivat käynnistää varmuuskopioinnin sieltä. Yhtään tiedostoa ei koskaan mene puhelimeen, ja varmuuskopiot palautetaan vain tietokoneella.
- Näihin puhelimiin menevät vain pelien nimet sekä varmuuskopioiden päivämäärä ja koko, ei koskaan tiedostoa. Puhelin, joka saa ohjata, voi myös käynnistää varmuuskopioinnin.

## Toivehinnat toivelistallesi (3.3.3)

- **Myös Androidissa ja iPhonessa:** kirjaston sivu ”Toivelista ja tarjoushälytys” näyttää hinnat, alimmat hinnat ja tarjouksen päättymisen, mukana haku ja suodattimet. Puhelimet, jotka saavat ohjata tietokonetta, voivat asettaa siellä toivehintoja. Tietokoneella valitset, mitkä puhelimet näkevät luettelon, eikä puhelin säilytä mitään.
- Luettelo, sen hinnat ja toiveesi kulkevat silloin tältä tietokoneelta näihin puhelimiin, vain salatun yhteyden kautta. Toiveen muuttaminen vaatii puhelimen, joka saa ohjata.

## Osta puuttuvat kortit (3.2.7)

- **Myös Androidissa ja iPhonessa:** ”Osta puuttuvat kortit” tilastoissa ja keräilykorttien sivulla. Tietokone laskee, puhelin avaa Steamin sivun selaimessaan, jossa sinun on oltava kirjautuneena.
- Tarkista hinnat Steamissä ja paina siellä painiketta. Steam tekee ostotarjouksia, ja Steam-lompakossasi on oltava riittävästi rahaa. Ostamiasi kortteja ei voi myydä eikä vaihtaa viikkoon. Vielä avoimia ostotarjouksia ei lasketa tässä mukaan.
- **Kaikkien, ei vain kymmenen ensimmäisen:** tietokone lukee nyt vähitellen kaikkien sopivien sarjojen hinnat, oli puhelin auki tai ei. Se kysyy Steamilta riittävän hitaasti, joten pitkä luettelo kestää muutaman tunnin. Uudelleenkäynnistyksen jälkeen se jatkaa siitä, mihin jäi. (3.9.8)
- **Vanha hinta pysyy näkyvissä päivämäärän kanssa:** aiemmin se katosi kuuden tunnin jälkeen ja oli taas ”hinta ei tiedossa”. Ostoskoria ei edelleenkään koskaan täytetä vanhojen hintojen mukaan, vaan tietokone kysyy ensin Steamilta uudelleen. (3.9.8)
- **Näet, kuinka pitkällä ollaan:** tietokone ja puhelin näyttävät esimerkiksi ”120/507” ja kertovat, miksi jokin hinta vielä puuttuu. (3.9.8)
- **Ensin aloitetut valmiiksi:** lista näyttää nyt vain sen, mitä kunkin sarjan seuraavasta merkistä puuttuu, joten 22 kortista sarjaa kohti jää kourallinen. Laskelma valittuun merkkitasoon asti on yhden napautuksen päässä. (4.0.1)
- **Järjestä mielesi mukaan:** vähiten puuttuvia kortteja, halvimmat, eniten pelatut tai nimen mukaan, nyt myös puhelimessa. (4.0.1)
- **Mitä siitä saa:** sivu kertoo, montako merkkiä ja suunnilleen paljonko rahaa seuraava Steam-taso vaatii ja montako XP:tä kaikki avoimet sarjat antavat yhteensä. Valmiit sarjat ja kortit, joita voi vielä saada ilmaiseksi, lasketaan erikseen. (4.0.1)

## Näkymätön kavereille (3.2.9)

- **Myös Androidissa ja iPhonessa:** peliajan ja saavutusten sivut näyttävät, oletko piilossa, ja ”Näytä minut nyt” tai ”Piilota minut taas” vaihtaa sen tämän ajon ajaksi. Kaikki asetukset ovat myös puhelimessa.
- Kun pelejä idlataan, Steam näyttää sinut kavereillesi offline-tilassa. Sen jälkeen vanha tilasi palaa. Profiiliisi se ei vaikuta: tunnit ja äskettäin pelatut pelit näkyvät siellä edelleen tietosuoja-asetustesi mukaan.

## Maksetut hinnat (3.3.0)

- **Myös Androidissa ja iPhonessa:** kirjaston sivu ”Maksetut hinnat” näyttää summat, ostokset ja määräajat, mukana haku ja suodattimet. Vain ylläpitäjän puhelimet näkevät sen, ellet valitse tietokoneella toisin, eikä puhelin säilytä mitään.
- Silloin tieto ostoistasi ja niiden hinnoista kulkee tältä tietokoneelta noihin puhelimiin, vain salattua yhteyttä pitkin. Maksutietoja ei lueta eikä lähetetä.

## Myy koko tavaraluettelo omaan tahtiisi (3.2.5)

- **Android ja iPhone:** tietokoneen myydessä aloitussivu näyttää saman taukoineen, pysäytyksineen ja tahteineen. Puhelin ei koskaan aloita myyntiä eikä koskaan vahvista sellaista.
- **Jotta Steam Guard pysyy mukana:** pidä halutessasi pidempi tauko tietyn esinemäärän jälkeen, odota, kun liian monta myynti-ilmoitusta on vielä vahvistamatta, ja valitse järjestys (kuten luettelossa, kallein tai halvin ensin, peli kerrallaan). Vahvistaminen jää sinulle, Steam-sovellukseen.

## Piilota yksittäisiä pelejä jokaisesta luettelosta (3.2.2)

- **Android ja iPhone:** napauta peliä ja sitten ”Piilota peli”. Sivu *Listat* näyttää, montako on piilotettu, ja tuo takaisin yhden tai kaikki.
- **Se jatkaa toimintaansa:** piilotettu peli idlaa edelleen ja lasketaan edelleen summiin. Siinä on ero poissulkulistaan, joka pysäyttää pelin mutta näyttää sen edelleen.

## Android-sovellus: kokeile sitä ilman tietokonetta (2.9.0)

- **Demo:** *Kokeile demoa* tyhjällä aloitussivulla (tai sovelluksen asetusten lopussa) avaa keksityn tietokoneen keksityin pelein. Jokaisen sivun voi avata ja sitä voi käyttää, mitään ei lähetetä. iPhone-sovelluksessa tämä on ollut jo jonkin aikaa.
- **Mitä sovellus tekee, yhdessä paikassa:** Sovelluksen asetusten lopussa lukee nyt, mihin sovellus on tarkoitettu, mitä Steamin säännöt siitä sanovat, tietosuojaseloste ja lähdekoodi.
- **Valmis Google Playhin:** Jokaisessa julkaisussa on nyt myös tiedosto kauppaa varten (`Google-Play.aab`). Sen sisältämässä sovelluksessa ei ole omaa päivittäjää, koska Google Play hoitaa sen siellä. GitHubista saatu sovellus päivittää itsensä kuten ennenkin.
- **Demossa näet vain demon:** sen ollessa auki ilmoitukset, pysyvä viesti, pikaruutu ja widgetit koskevat vain keksittyä tietokonetta. Oikea tietokoneesi jatkaa idlausta, mutta puhelin ei raportoi siitä. Kun poistut demosta, se palaa itsestään, eikä demossa vietettyä aikaa lasketa katkokseksi. Jos jätät demon auki ja panet puhelimen pois, tietokoneesi ilmoittautuu taas noin tunnin kuluttua. (2.9.9)
- **Android: ”Edistyminen livenä” sammuu heti:** tilarivin edistyminen jäi ennen näkyviin jopa neljäksi minuutiksi sen poistamisen jälkeen, koska puhelin odotti vielä tietokoneen vastausta. Nyt se katoaa heti ja pysyy poissa, myös kun ilmoitukset poistetaan käytöstä ja otetaan taas käyttöön. Pieni äänetön viesti kuuluu toimintoon ”Ilmoita heti”; Android vaatii sen linjan ollessa auki. (2.9.9)

## Hallitse puhelimia: jokaisella puhelimella oma avain ja omat oikeudet (2.5.7)

- **Jokainen puhelin erikseen:** *Asetukset → Puhelinkaukosäädin* luettelee kaikki pariksi liitetyt puhelimet nimineen, laitteineen, milloin ne viimeksi nähtiin ja mitä kautta. Jokaisen voi nimetä uudelleen ja kirjata ulos yksin, muut pysyvät pariksi liitettyinä.
- **Oikeudet:** Vain katselu, Ohjaus tai Ylläpitäjä jokaiselle puhelimelle. Vain ylläpitäjän puhelin saa hallita muita. Tietokone tarkistaa oikeudet jokaisen yksittäisen pyynnön kohdalla; sovellus vain piilottaa sen, mikä ei ole sallittua.
- **Uloskirjattu on ulkona, myös liikkeellä:** Jokaisella puhelimella on nyt oma avaimensa tietokoneeseen ja Cloudflare-postilaatikkoon. Tähän asti uusi koodi ei sulkenut postilaatikkoa vanhoilta puhelimilta. Tietokone pyytää ottamaan vanhemman postilaatikon käyttöön vielä kerran; puhelimet eivät huomaa siitä mitään.
- **Ei uutta pariliitosta:** Jo pariksi liitetyt puhelimet jatkavat kuten ennenkin ja hakevat avaimensa itse uudella sovelluksella. Uloskirjattu puhelin sanoo sen ystävällisesti ja tarjoutuu liittymään uudelleen pariksi.
- **Myös ilman ikkunaa:** `steam-idle phones` tekee saman komentorivillä, ja ylläpitäjän puhelin tekee sen puhelinsovelluksessa.

## Ohjelman asetukset puhelimessa (2.9.8)

- **Lähes jokainen tietokoneohjelman kytkin, luku ja valinta on nyt puhelimessa:** kohdassa *Asetukset → Ohjelman asetukset*, samoin sivuin kuin ikkunassa. Muuttamasi tulee tietokoneella heti voimaan, kotona ja liikkeellä.
- **Löydä vierittämisen sijaan:** yksi haku käy läpi kaikki sivut. Jokainen asetus näyttää, mitä se tekee ja mitä suositellaan, ja yksi napautus palauttaa suosituksen.
- **Sinä päätät, kuka saa:** puhelimet, joilla on ”Vain katselu”, vain katselevat. *Puhelimet, joilla on ”Ohjaus”, saavat muuttaa ohjelman asetuksia* voidaan poistaa käytöstä. Pääsyä, kirjautumisia ja muita palveluja koskevat sivut vaativat aina ylläpitäjän puhelimen.
- **Edelleen vain tietokoneella:** taulukot, kirjautumiset, painikkeet, ulkoasu ja muutama asia, joka voisi lukita sinut ulos. Salasanat ja avaimet eivät koskaan matkusta, puhelin näkee vain, onko sellainen tallennettu. Lisää seuraa askel askeleelta.

## Tämän laitteen nimi (2.7.3)

- **Ei enää nimettömiä ”iPhoneja”:** tietokone näyttää nyt tarkan mallin itsestään, esimerkiksi ”iPhone 17 Pro”. Jo pariksi liitetyt puhelimet ilmoittavat sen, kun ne seuraavan kerran tavoittavat tietokoneen; kenenkään ei tarvitse liittää uudelleen.
- **Nimi iPhonen asetuksista:** Apple piilottaa sen sovelluksilta. Pikakomennot-sovellus saa lukea sen ja antaa sen eteenpäin: puhelinsovelluksen kohta *Asetukset → Tämän laitteen nimi* näyttää neljä vaihetta. Automaatiolla se pysyy ajan tasalla itsestään.
- **Tai oma nimi:** samassa paikassa voit kirjoittaa sellaisen tai näyttää aina mallin. Tietokoneella annettu nimi menee edelle.

### Android-puhelimet näyttävät mallinsa (2.8.7)

- **”Galaxy S24 Ultra” eikä ”SM-S928B”:** puhelinten luettelossa Android-puhelin näkyy nyt itsestään sillä mallinimellä, jolla sitä myydään. Sovelluksessa on mukana yli 12 000 puhelinta ja tablettia Googlen julkisesta laiteluettelosta, verkosta ei haeta mitään.
- **Sinä päätät:** *Sovelluksen asetukset → Tämän laitteen nimi* tarjoaa mallin (suositus), Android-asetusten nimen tai oman nimesi. Tietokoneella annettu nimi menee edelle.
- **Valmistaja edessä, jos haluat:** uusi kytkin tekee nimestä ”Pixel 8” nimen ”Google Pixel 8” ja nimestä ”iPhone 17 Pro” nimen ”Apple iPhone 17 Pro”. Se on Androidissa ja iPhonessa ja aluksi pois käytöstä.
- **Ei uutta pariliitosta:** jo pariksi liitetyt puhelimet ilmoittavat sen, kun ne seuraavan kerran tavoittavat tietokoneen. Tästä lähtien ne ilmoittavat myös uuden nimen tai uuden Android-version.
- **iPhone: valmistajan kytkin näkyvillä:** ”Näytä valmistaja ennen mallia” on nyt suoraan kohdassa *Sovelluksen asetukset* eikä vain kohdan ”Tämän laitteen nimi” takana. Kun puhelimesi käyttää omaa nimeään, kytkin kertoo, ettei se juuri nyt muuta mitään. Myös Android sanoo niin. (2.9.3)

## Viestin tietokoneen ja puhelinten välillä, päästä päähän salattuna (2.5.8)

- **Kirjoittakaa toisillenne:** Uusi sivu *Viestin* lähettää viestejä tietokoneelta puhelimeen ja takaisin. Usean puhelimen kanssa on yksityiskeskusteluja ja ryhmiä, myös puhelimesta puhelimeen. Kotona Wi-Fin kautta, liikkeellä oman Cloudflare-postilaatikkosi kautta.
- **Päästä päähän salattu:** Lähettävä laite sinetöi jokaisen viestin, ja vain vastaanottavat laitteet voivat avata sen. Sitä ei voi lukea Cloudflare eikä kahden puhelimen välillä edes välissä oleva tietokone. Vanhat avaimet heitetään säännöllisesti pois, eikä ulos kirjattu puhelin saa uusia viestejä.
- **Huippusalaista:** Peitä viestit, kunnes joku napauttaa niitä, anna niiden tuhoutua lukemisen jälkeen, vertaa 60-numeroista turvanumeroa tai tuhoa kaikki yhdellä painikkeella.
- **Sinä päätät:** Mitä ilmoitus paljastaa, näkevätkö muut sinun lukeneen jotakin, kuinka kauan viestit säilyvät ja kuinka usein avaimet vaihtuvat. Sovelluksessa ”Mitä suojataan” kertoo, mikä on turvassa ja mikä ei.

**Mikä on suojattu**

- Jokainen viesti sinetöidään lähettävällä laitteella ja avautuu vain vastaanottavilla (HPKE, X25519 ja AES-256, allekirjoitus Ed25519). Sitä ei voi lukea Cloudflare eikä kahden puhelimen välillä edes keskellä oleva tietokone.
- Tietokone näkee, kuka kirjoittaa kenelle ja milloin sekä suunnilleen kuinka paljon. Cloudflare näkee vain, että jotain kulkee ohi.
- Kirjeavaimet vaihdetaan säännöllisesti ja heitetään pois. Sitä, mitä joku tallentaa tänään, ei voi enää avata muutaman viikon kuluttua, ei edes varastetulla laitteella.
- Ei suojattu: lukitsematon tai saastunut laite, kuvakaappaukset, olkasi yli katsova henkilö. Kunnes vertaat turvanumeron, ensimmäiseen avaimeen luotetaan sokeasti. Tulevaisuuden kvanttitietokoneet voisivat avata tallennettuja kirjeitä.
- Kun kaikilla laitteilla on samat asetukset, mukana olevat laitteet kertovat toisilleen asetuksensa, sinetöityinä kuten jokainen viesti. Kukaan ei ole mukana ilman itse laitteella annettua suostumusta. Mukana oleva voi myös muuttaa muiden asetuksia, esimerkiksi sitä, milloin vanhat viestit poistetaan.
- Kukaan ulkopuolinen asiantuntija ei ole tarkastanut tätä viestintä. Käytä oikeisiin laukaisukoodeihin edelleen punaista puhelinta.

**Viestin: samat asetukset kaikilla laitteilla (2.9.5)**

- **Yksi kytkin, ja kaikki laitteet ovat yhtä mieltä:** ota viestimen asetuksissa käyttöön ”Samat asetukset kaikilla laitteilla”. Kun muutat jotakin yhdellä laitteella, esimerkiksi kuinka kauan viestit säilyvät, se muuttuu tietokoneella ja jokaisessa mukana olevassa puhelimessa, yhtä lailla yksityis- ja ryhmäkeskusteluissa.
- **Kysytään kerran, sitten ei koskaan:** jokainen muu laite näyttää kysymyksen kerran, eikä siellä muutu mikään ennen kuin sanot kyllä. Sen jälkeen kaikki sujuu itsestään, myös liikkeellä. Sammuksissa ollut laite saa muut kiinni, kun se on seuraavan kerran verkossa.
- **Myös ryhmät:** voit nimetä ryhmän uudelleen ja muuttaa sen jäseniä jokaiselta mukana olevalta laitteelta, ei vain siltä, jolla se luotiin.
- **Sinä päätät, mitä jaetaan:** kohdassa ”Mitä tämä laite jakaa muiden kanssa” jokainen laite voi pitää yksittäiset asetukset itsellään tai lähteä milloin vain pois. Asetukset matkustavat sinetöityinä kuten jokainen viesti. Kaikki laitteet tarvitsevat tämän version.

**Samat asetukset kaikilla laitteilla, ei vain viestimessä (2.9.7)**

- **Yksi muutos, ja se pätee kaikkialla:** kohdalla ”Samat asetukset kaikilla laitteilla” on nyt oma sivunsa tietokoneen ja puhelinten asetuksissa. Viestimen lisäksi se kattaa sen, mistä sinulle ilmoitetaan, lokin, pingin, muutoslokin, päivitykset, tien tietokoneelle ja muuta. Tietokone on mukana niillä asetuksilla, jotka sillä on yhteisiä puhelinten kanssa.
- **Mikä jää kullekin laitteelle:** ulkoasua, värejä, tekstikokoja, kirjautumisia, avaimia ja kansioita ei koskaan jaeta. Kohdassa ”Jaettu muista asetuksista” jokainen laite voi myös jättää kokonaisia aiheita pois.
- **Jo päällä?** Silloin jokainen laite kysyy vielä kerran, saavatko muut asetukset liittyä mukaan. Ennen kuin sanot kyllä, vain viestin jaetaan. Kaikki laitteet tarvitsevat tämän version.

## iPhone-sovellus ja Liquid Glass (1.4.2)

- Versiosta 1.4.2 alkaen iPhone-sovellus on natiivi (SwiftUI). **iOS 26:ssa** se piirretään Applen *Liquid Glass* -ilmeellä, iOS 17–18:ssa maitolasina. Asenna `…-iOS-unsigned.ipa` Sideloadlylla kuten ennenkin – pariksi liitetyt tietokoneesi säilyvät.
- **Asetukset → Ulkoasu** valitsee ilmeen (automaattinen, Liquid Glass, maitolasi, umpinaiset kortit), kirkkaan tai tavallisen lasin, korostusvärin, taustan (revontuli, liukuväri, pelin kansikuva, yksivärinen), tumman/vaalean ja värinän. **Lisäasetukset** avaa kohdat kulmien pyöreys, välit, muodonmuutos, välilehti- ja tilapalkki (iOS 26), kansikuvat, rengas tai palkki, päivitysväli, lokin koko ja *kysy ennen pysäyttämistä*. Suositellut arvot on merkitty.
- Sovelluskuvake seuraa Koti-valikkoa: vaalea, tumma, sävytetty ja iOS 26:ssa kirkas tai sävytetty lasi. iOS 17:ää vanhemmat iPhonet voivat käyttää klassista Flutter-koontiversiota (`…-iOS-Flutter-classic.ipa` version v2.4.9 All-Files-ZIPissä, viimeinen laatuaan).

## iPhone-sovellus kaikkine yksityiskohtineen ja uudella ulkoasulla (2.0.5)

- **Jokainen kortti avautuu:** peliajalla, saavutuksilla, Ilmaispaketeilla, kirjastolla, kokonaistunneilla, ansalangalla ja Steam-tapahtumilla on nyt kullakin oma sivunsa. Samoin jokaisella pelillä, mukana hinta, läpipeluuaika, ProtonDB ja saavutukset. Salaiset pysyvät peitettyinä, kunnes napautat niitä. Android-sovelluksessa on samat sivut.
- **Uusi ilme iOS 27:lle:** kansikuvat täyttyvät väristä alhaalta ylös, kunnes tavoite on saavutettu, suuret luvut kertovat yhdellä silmäyksellä, mitä on meneillään, ja kortit ja painikkeet ovat Liquid Glassia. Vanhemmat iPhonet iOS 17:stä alkaen saavat himmeän lasin.
- **Myös sovelluksen ulkopuolella:** Live-toiminta lukitulla näytöllä ja Dynamic Islandissa, widgetit, kytkimet Ohjauskeskuksessa, Siri ja Pikakomennot sekä värinä. Kaiken voi poistaa käytöstä tai säätää asetuksissa.
- **Huomautus suoraan:** Sideloadlyllä asennettuna widgetit näyttävät luultavasti vain vihjeen lukujen sijaan, koska allekirjoittamattomalta tiedostolta puuttuu Applen lupa jaettuun kansioon. Lisät ovat tähän mennessä toimineet vain Applen simulaattorissa, eivät oikealla iPhonella.

## iPhone-sovellus: nimi, demo ja AltStore (2.0.6)

- **Uusi nimi iPhonessa:** sovelluksen nimi on nyt *Idle Remote*. Se ei ole Valven virallinen tuote. Tietokoneohjelma ja Android-sovellus pitävät nimensä, ja pariksi liitetyt tietokoneesi säilyvät.
- **Kokeile ilman tietokonetta:** *Kokeile demoa* aloitusnäytöllä tai kohdassa *Tietoja* avaa jokaisen sivun keksityllä tietokoneella ja keksityillä peleillä. Palkki kertoo sen, mitään ei mene Steamiin, ja yksi sekunti lasketaan minuutiksi.
- **TestFlight ja AltStore PAL on valmisteltu, mutta eivät vielä avoinna.** Ne vaativat maksullisen Apple-tilin ja Applen tarkistuksen jokaiselle versiolle. Siihen asti asenna Sideloadlyllä kuten ennenkin. AltStore PAL on saatavilla vain EU:ssa, Japanissa ja Brasiliassa.

## Ilmoitukset puhelinsovelluksesta (2.3.7)

- **Android: heti, ilman toista sovellusta:** Puhelinsovellus pitää oman linjansa tietokoneeseen, kotona suoraan ja liikkeellä oman postilaatikkosi kautta. Android näyttää siitä pienen äänettömän viestin, jonka voit piilottaa. Valitset, mistä ilmoitetaan.
- **iPhone: valmisteltu, ei valmis:** Oikea push vaatii maksullisen Apple-kehittäjätilin ja avaimen omassa Cloudflare-postilaatikossasi. Siihen asti iOS päättää, milloin sovellus saa katsoa, joten viesti voi myöhästyä.
- **Testipainike:** Tietokoneella ja puhelinsovelluksessa. Sovellus ntfy säilyy toisena tienä, mutta sitä ei enää tarvita.
- **Jos käytät postilaatikkoa:** Ota se tietokoneella käyttöön vielä kerran, niin viestit saapuvat heti myös liikkeellä. Puhelimet pysyvät pariksi liitettyinä.

**Puhelinsovellus kertoo uusista versioista (4.0.2)**

- **Puhelin ilmoittaa, kun uusi versio on julkaistu:** ilmoitus kertoo version ja yhdellä rivillä, mitä uutta siinä on, sovelluksen kielellä. Napautus avaa muutoslokin.
- **Ei uutta ilmoitustulvaa:** ensimmäisestä versiosta kerrotaan heti, ja kaikki seuraavien kuuden tunnin aikana ilmestyvät tulevat yhdessä ilmoituksessa. Myös kerran päivässä, jokainen erikseen tai ei lainkaan on mahdollista.
- **Android ja iPhone:** molemmat sovellukset osaavat sen. Ilman Applen push-palvelua iOS päättää, milloin iPhone saa tarkistaa, joten siellä ilmoitus voi tulla tuntien viiveellä. Sovellus kertoo sen kytkimen vieressä.
- **Version löytää tietokoneesi:** työpöytäsovellus välittää tiedon heti, kun tiedostot ovat valmiit, vaikka se olisi juuri päivittänyt itsensä. Sitä varten päivitysten haun on oltava siellä päällä.

**Ilmoitukset: yksi viesti 29:n sijaan ja siistimmät asetukset (2.9.6)**

- **Yksi viesti 29:n sijaan:** uudet ilmaispaketit ja valmiit pelit kerätään ja saapuvat yhdessä, kuten ”29 uutta ilmaispakettia on täällä 💸”, ja ensimmäiset nimet alla. Myös paketit, jotka ohjelma lisää itse heti niiden ilmestyessä, lasketaan nyt mukaan.
- **Ensin mitä, sitten milloin:** puhelinsovelluksen ilmoitussivu kysyy nyt tässä järjestyksessä, mistä haluat kuulla ja milloin: heti kun on rauhallista, kiintein väliajoin, kerran päivässä tai heti. ”Milloin” koskee kaikkia tämän tietokoneen puhelimia, ja sen voi muuttaa puhelimessa ja tietokoneella.
- **Roskapostin ystäville:** jokainen paketti omana viestinään on edelleen olemassa, nimellä ”Heti, jokainen erikseen (paljon viestejä)”. Se ei vain ole enää oletus.
- **ntfy siirtyi taaemmas:** lisäsovellus on taitettu piiloon ja selitetty paremmin. Androidissa sitä ei tarvitse kukaan, puhelinsovellus ilmoittaa itse. Siitä on apua vain iPhonessa, jos viestien on tultava heti.

## Push puhelimeen (1.8.8)

Tavoittaa puhelimen, vaikka puhelinsovellus olisi suljettu tai et olisi kotona. Ilmainen ntfy-sovellus näyttää viestit. Ne kulkevat sen palvelimen kautta, joka voi lukea ne ja näkee tämän tietokoneen internetosoitteen.

1. Asenna puhelimeen ilmainen ntfy-sovellus (App Store tai Google Play).
2. Napauta siinä + ja syötä alla oleva kanavan nimi.
3. Lähetä testi.

- **Näin se toimii:** Apple ei salli pushia Sideloadlyllä asennetuille sovelluksille, joten viestit vastaanottaa ilmainen sovellus *ntfy* (iPhone ja Android). Ota se käyttöön, syötä yksityinen kanava ntfyyn kerran ja lähetä testi.
- **Hälytys, kun tietokone vaikenee:** jos tietokone jumittuu tai menettää virran tai internetin, puhelin soi 30 minuutin kuluttua (säädettävissä). Hälytys on valmiina palvelimella, ja tietokone siirtää sitä eteenpäin niin kauan kuin se elää.
- **Myös puhelimesta:** puhelinsovelluksissa on uusi osio, joka ottaa pushin käyttöön, näyttää ja kopioi kanavan ja lähettää testin.
- **Sinä päätät:** oletuksena pois käytöstä, koska viestit kulkevat ntfy-palvelimen kautta. Mistä ilmoitetaan, hiljainen aika, kerääminen, tärkeys, päiväraja, oma palvelin ja muuta ovat asetettavissa, myös ikkunattomassa palvelintilassa.
- ntfy.sh sallii rajallisen määrän viestejä internetosoitetta ja päivää kohti. VPN:n takana jaat ne vieraiden kanssa. Ilmaisella ntfy-tilillä ja sen käyttötunnuksella sinulla on oma kiintiö.

## Huomenta-raportti (1.9.6)

Lyhyt viesti joka aamu: montako tuntia on kertynyt viime raportin jälkeen sekä uudet ilmaiset pelit, saavutukset ja virheet. Puhelimeesi vieraan push-palvelimen kautta menevässä viestissä on vain lukuja, ellet salli siellä pelien nimiä.

- **Joka aamu puhelimessasi:** montako tuntia on kertynyt viime raportin jälkeen ja mihin peleihin, uudet ilmaiset pelit, saavutukset, virheet ja mitä juuri nyt on käynnissä. Raportti saapuu puhelinsovellukseen ja myös ntfyn kautta, jos push-viestit ovat käytössä.
- **Mitään ei lasketa kahdesti:** ohjelma muistaa kuvan kirjastostasi ja vertaa sitä seuraavana aamuna. Pysäytykset, tauot ja päivitykset siinä välissä eivät muuta mitään.
- **Kotoasi lähtee vain vähän:** ntfy-palvelimen läpi kulkee vain lukuja. Pelien nimet menevät sinne vain, jos otat sen itse käyttöön.
- **Sinä päätät:** kellonaika ja päivät, mitä siinä on, montako nimeä, kuinka myöhään se saa vielä tulla, kun tietokone oli sammuksissa, ei viestiä, kun mitään ei ole tapahtunut. Painike näyttää raportin milloin vain.

## Steam-kirjautuminen puhelimella (2.0.3)

Kun Ilmaispaketit tarvitsee uuden kirjautumisen, yksi napautus puhelinsovelluksessa aloittaa sen. Tietokone näyttää QR-koodin, skannaat sen virallisella Steam-sovelluksella ja hyväksyt siellä. Mikään salasana ei kulje tämän ohjelman kautta. Vaatii salatun puhelinkaukosäätimen.

- **Aloita puhelimella, skannaa tietokoneelta:** kun Steamin kirjautuminen on vanhentunut, puhelinsovellus näyttää, mikä tietokone kysyy. Yksi napautus, ja kyseinen tietokone näyttää QR-koodin, jonka skannaat ja hyväksyt virallisessa Steam-sovelluksessa, ja Ilmaispaketit jatkaa siitä, mihin se jäi.
- **Salasanasi pysyy Steamillä:** se ei koskaan kulje tämän ohjelman kautta. Linkki matkustaa vain salatussa yhteydessä puhelimeesi, ei koskaan ntfyn kautta eikä koskaan lokiin. Hyväksy vain, kun olet juuri itse napauttanut.
- **Uusiutuu itsestään:** tietokone säilyttää hyväksytyn kirjautumisen AES-256:lla salattuna ja uusii sen ilman selainta. Voit poistaa sen käytöstä ja asettaa myös viestin puhelimeen, odotusajan ja nimen, jonka Steam näyttää.
- **Huomautus suoraan:** linkin pyytäminen Steamiltä testattiin oikeasti. Kaikki hyväksynnän jälkeinen on tähän mennessä testattu vain simuloidulla Steamillä.

## Steam Deck (1.9.2)

[Decky Loaderin](https://decky.xyz/) liitännäinen näyttää idlaustilan Game Modessa. Deck vain katsoo ja antaa komentoja; itse idlaus tapahtuu edelleen tietokoneella.

1. **Hanki Decky:** asenna Decky Loader Desktop Modessa, jos sinulla ei vielä ole sitä.
2. **Lataa liitännäinen:** edelleen Desktop Modessa lataa julkaisusta `SteamIdleAutomation-vX.Y.Z-Steam-Deck.zip`. Älä pura sitä.
3. **Asenna:** takaisin Game Modessa paina **…**-painiketta → Decky (pistokekuvake) → rataskuvake. Ota *Developer mode* käyttöön kohdassa *General* ja valitse sitten *Developer → Install Plugin from ZIP File → Browse*.
4. **Liitä pariksi:** ota puhelinkaukosäädin käyttöön tietokoneella. Valitse liitännäisessä *Etsi kotiverkosta* tai kirjoita osoite, vertaa sormenjälkeä tietokoneella näkyvään ja kirjoita 8-merkkinen koodi.

- **Näyttää:** peliajan, saavutukset ja ilmaispaketit edistymisineen ja jäljellä olevine aikoineen, juuri nyt käynnissä olevat pelit ja sen, miksi jokin on tauolla. Kuvakkeen piste kertoo sen yhdellä silmäyksellä: vihreä = käynnissä, keltainen = odottaa, harmaa = pois, punainen = tietokonetta ei tavoiteta.
- **Viestit:** tavoite saavutettu, kaikki valmista, paketteja lisätty, pysäytetty; lisää kohdassa *Asetukset*, muita valintoja kohdassa *Lisäasetukset*.
- **Turvallisuus:** sama salaus, varmenteen tarkistus ja samat kertakoodit kuin puhelinsovelluksessa. Pariliitos tallennetaan Deckiin tiedostoon, jota vain Deckin käyttäjä voi lukea; itse tiedostoa ei ole salattu. *Uusi koodi* tai uusi salasana tietokoneella sulkee kadonneen Deckin ulos.
- **Päivitykset:** Decky ei päivitä ZIP-tiedostosta asennettuja liitännäisiä itse. Asenna uusi ZIP samalla tavalla; pariliitoksesi säilyy.
- **Huomautus suoraan:** tähän mennessä testattu ilman oikeaa Steam Deckiä. Ohjaimen kohdistus, näyttönäppäimistö ja valmiustila ovat todennäköisimmät paikat yllätyksille.

## Liikkeellä

### Puhelinkaukosäädin liikkeellä (ilman VPN:ää) (2.1.6)

Tavoita tämä tietokone mistä tahansa. Puhelin ja tietokone kohtaavat omassa ilmaisessa Cloudflare-tilissäsi olevan postilaatikon luona. Cloudflare kuljettaa vain sinetöityjä kirjeitä: ne on salattu, ja vain tällä tietokoneella ja pariksi liitetyillä puhelimillasi on avain.

1. Luo ilmainen tili Cloudflareen (tai käytä olemassa olevaasi).
2. Avaa käyttötunnussivu. Kaikki on jo täytetty: ”Continue to summary”, sitten ”Create Token”, ja kopioi se.
3. Liitä se tähän ja määritä. Ohjelma käyttää käyttötunnusta kerran eikä säilytä sitä.
4. Liitä sitten puhelimesi pariksi QR-koodilla. Yksi kerta riittää, kotona ja liikkeellä.

- **Tavoita tietokoneesi mistä tahansa:** puhelin ja tietokone tapaavat pienessä postilaatikossa omassa ilmaisessa Cloudflare-tilissäsi. Ota se käyttöön kerran muutamalla napsautuksella asetusten ryhmässä Puhelinkaukosäädin. Puhelinsovellukset oppivat tien itse, kun seuraavan kerran avaat ne kotona, ilman uutta QR-koodia. Kotona ne puhuvat edelleen suoraan tietokoneelle.
- **Kukaan ei lue mukana:** jokainen viesti sinetöidään AES-256:lla ennen kuin se lähtee tietokoneelta tai puhelimesta. Cloudflare kuljettaa vain suljettuja kirjekuoria. Reitittimessäsi ei avata porttia, ja sinä päätät, saako puhelin liikkeellä ohjata, kirjautua Steamiin ja nähdä lokin vai vain katsella.
- **Testattu oikealla iPhonella:** tie Cloudflaren kautta toimii mobiilidatalla, jopa kun tietokone ja puhelin ovat kumpikin omassa VPN:ssään (Proton VPN). VPN saa jäädä päälle molemmissa laitteissa.
- **Yksi kortti kahden sijaan:** Wi-Fi kotona ja Cloudflare liikkeellä ovat nyt yhdessä, yksinkertaisemmin selitettyinä. Kun postilaatikko on otettu käyttöön, sen käyttöönottovaiheet katoavat.
- **Osoite säilyy:** QR-koodin osoite muistetaan. Toista käytetään vasta, kun vahvistat sen. Jo pariksi liitettyihin puhelimiin tämä ei vaikuta.
- **Mitä tietä se käyttää?** Kortti näyttää, onko puhelimesi juuri nyt yhteydessä Wi-Fin, Tailscalen vai Cloudflaren kautta tai milloin se viimeksi oli siellä. Kaikissa kolmessa tietokoneikkunassa.
- Yleensä jätät tämän ennalleen. Toista osoitetta tarvitaan vain Tailscaleen tai toiseen verkkoon, ja ohjelma kysyy ennen kuin se vaihtuu. Cloudflare ei ole tässä luettelossa, koska puhelin löytää sen tien itse. (2.2.3)

### Liitä puhelin pariksi mistä tahansa (2.7.2)

- **Kotiverkkoa ei tarvita:** *Asetukset → Puhelinkaukosäädin → Kotona ja liikkeellä* näyttää QR-koodin. Lue se puhelinsovelluksella mobiilidatan kautta, toisessa Wi-Fissä tai VPN:n ollessa päällä. Tähän asti puhelimen täytyi olla kerran samassa Wi-Fissä.
- **Kutsu, ei pääavain:** QR-koodi päästää sisään yhden puhelimen, 10 minuutin ajan, eikä osaa muuta. Molemmat luvut ovat säädettävissä. Yhteistä parikoodia siinä ei ole. Puhelin saa heti oman avaimensa, joten voit antaa sille oikeudet ja kirjata sen ulos kuten minkä tahansa muun.
- **VPN sanotaan nimeltä:** kun tietokone ei vastaa ja VPN on päällä, puhelinsovellus sanoo sen nyt ja kertoo, mikä auttaa, pelkän ”ei tavoitettavissa” -tekstin sijaan.
- **Mitä se vaatii:** postilaatikon omassa Cloudflare-tilissäsi. Tietokone kertoo, jos omasi on liian vanha ja se on otettava käyttöön vielä kerran.

### Puhelin voi tuoda mukaan toisen puhelimen (2.8.8)

- **Kenenkään ei tarvitse olla tietokoneella:** ylläpitäjän puhelin näyttää QR-koodin kohdassa *Hallitse puhelimia → Liitä toinen puhelin pariksi*. Toinen puhelin skannaa sen, tai lähetät sen linkkinä. Se toimii mistä tahansa, oman Cloudflare-postilaatikkosi kautta.
- **Sinä päätät, mitä uusi saa tehdä:** vain katselu vai ohjaus, kuinka kauan QR-koodi on voimassa ja montako puhelinta se päästää sisään. Se ei koskaan tee ylläpitäjää; sen teet jälkeenpäin luettelossa. Jos kutsuva puhelin menettää ylläpitäjän oikeutensa, sen QR-koodi mitätöityy heti.
- **Mitä se vaatii:** tämän version tietokoneella ja ylläpitäjän puhelimessa sekä postilaatikon. Uusi puhelin tarvitsee version 2.7.2 tai uudemman.

### Puhelinluettelo: kuinka vanha Androidin tietoturvapäivitys on? (2.9.4)

- **Android-puhelimen todellinen ikä:** Pixelit sanovat aina vain ”Android 17”, jopa suurten päivitysten jälkeen. Tietokoneen luettelo pariksi liitetyistä puhelimista näyttää nyt myös suojauspäivityksen päivämäärän. Puhelinsovellus lähettää sen vain tietokoneellesi, ja uudelleen jokaisen päivityksen jälkeen.
- **Jälkeen jääneet erottuvat:** jos päivitys on yli 90 päivää vanha, sen vieressä on ⚠. Voit asettaa päivien määrän (”Merkitse suojauspäivitykset, jotka ovat vanhempia kuin näin monta päivää”) tai poistaa päivämäärän käytöstä (”Näytä Android-puhelinten suojauspäivityksen päivämäärä”), molemmat kohdassa *Puhelinkaukosäädin → Lisäasetukset*. Myös puhelimen sovellus tarvitsee tämän version.

### Toinen tapa: Tailscale (VPN)

Asenna [Tailscale](https://tailscale.com/) tietokoneelle ja puhelimeen ja käytä osoitetta, jonka kohdalla lukee *Tailscale* (100.x.x.x). Älä avaa porttia reitittimestäsi.

**Proton VPN ja muut vastaavat eivät auta tässä:** ne vievät puhelimesi internetiin, eivät omille laitteillesi, ja Androidissa toimii vain yksi VPN kerrallaan. Tailscale (ilmainen yksityiskäytössä) yhdistää omat laitteesi suoraan ja salattuna.

Kehittäjille: rajapinta on kuvattu tiedostossa [`docs/REMOTE_API.md`](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/REMOTE_API.md).

## Pienet juhlat, kun kokonaispeliaikasi saavuttaa tavoitteen, tietokoneella ja puhelimessa (3.0.7)

- **20 000 tuntia tulee täyteen vain kerran:** kun kokonaispeliaikasi saavuttaa tavoitteen, tietokone ja puhelinsovellus kertovat sen. Jokaista tavoitetta juhlitaan tasan kerran, myös uudelleenkäynnistyksen jälkeen. Jos ohitit sen enintään 7 päivää ennen tätä päivitystä, juhlat pidetään jälkikäteen.
- **Se ei ole tiellä:** pieni ilmoitus ja painike ”Näytä kuva”, ei muuta. Se odottaa, kun pelaat itse, ja yöllä aamuun asti.
- **Kuva jaettavaksi:** tuntisi, päivät ilman taukoa, päivämäärä ja pelien määrä, leveänä, neliönä tai pystynä. Tietokoneella tallennat tai kopioit sen, puhelimessa jaat sen. Se pysyy laitteellasi, kunnes teet niin. Kaikki saavutetut tavoitteet säilyvät kohdassa *Saavutetut tavoitteet*.
