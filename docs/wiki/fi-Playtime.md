# Peliaika ⏱

## Peliaika rakennetaan lohkoista, omalla sivullaan (3.1.7)

Suunnitelma koostuu lohkoista, jotka ovat käynnissä peräkkäin. Jokainen lohko kertoo, mitkä pelit, kuinka kauan ja missä järjestyksessä.

- **Mitkä pelit?** Kaikki pelit / Maksulliset pelit / Ilmaiset pelit
- **Kuinka kauan?** Kiinteä: kunnes jokaisella pelillä on … tuntia / Satunnainen: joka pelille omat tunnit väliltä … – … / Jokainen peli … tuntia, riippumatta siitä, mitä sillä on / Kunnes tuntihinta on riittävän matala / Tuntihinta, hinnattomat pelit kiinteästi / Niin kauan kuin pelin läpipeluu kestää / Vain muutama minuutti, jottei mikään jää tilaan ”ei koskaan pelattu” / Kunnes pysäytän sen
- **Entä sitten?** Seuraava lohko vasta, kun kaikki on valmista / Seuraava lohko käyttää vapaat paikat heti

- **Lohkoja pitkän asetusluettelon sijaan:** se, mitä on käynnissä, kuinka kauan ja missä järjestyksessä, asetetaan nyt itse Peliaika-sivulla. Suunnitelma koostuu lohkoista, jotka ajetaan peräkkäin, esimerkiksi: ensin maksulliset pelit 36–384 tuntiin asti, sitten jokainen ilmainen peli 10 tuntiin asti. Voit pitää useita suunnitelmia ja vaihtaa niiden välillä.
- **Satunnaisia tunteja, jotka näyttävät aidoilta:** jokainen peli saa oman tavoitteensa kahden valitsemasi luvun väliltä, 1 minuutista 1 miljoonaan tuntiin. Arvonnan tekee pieni neuroverkko, joka on oppinut todellisista peliajoista: useimmat pelit jäävät alarajan tuntumaan, muutamasta tulee suosikkeja. Se tuntee myös 4 623 pelin tavallisen peliajan. Kaikki on ohjelman sisällä, internetistä ei kysytä mitään.
- **Uusi järjestys:** eniten edistyneet ensin, laskettuna prosentteina tavoitteesta.
- **Asetuksesi muuttavat mukana itsestään:** ensimmäinen käynnistys tekee niistä suunnitelman, joka toimii kuten ennenkin. Vanha tiedosto jää viereen nimellä `config.before-plans.json`. Jokaisella Steam-tilillä on oma noppansa.
- **Android ja iPhone:** samat lohkot avautuvat sovelluksen Peliaika-sivulta.

## Piilota yksittäisiä pelejä jokaisesta luettelosta (3.2.2)

- **Pois silmistä:** napsauta peliä oikealla ja valitse ”Piilota peli”. Se katoaa luetteloista, ja muutaman sekunnin ajan yksi napsautus tuo sen takaisin. Luettelon alla oleva rivi kertoo, montako peliä on piilotettu, ja avaa sivun, jolla piilotat tai näytät monta kerralla.
- **Se jatkaa toimintaansa:** piilotettu peli idlaa edelleen ja lasketaan edelleen summiin. Siinä on ero poissulkulistaan, joka pysäyttää pelin mutta näyttää sen edelleen.
- **Sinun valintasi:** piilota vain joissakin paikoissa (peliaika ja saavutukset; tilastot, raportit ja työkalut; tallennukset, kuvakaappaukset ja Workshop; puhelin, ääni ja tekoäly), näytä piilotettu peli sen ollessa käynnissä, jätä piilotetut pelit kokonaan rauhaan tai ota ne pois summista. Jokaisella Steam-tilillä on omat piilotetut pelinsä.
- **Android ja iPhone:** napauta peliä ja sitten ”Piilota peli”. Sivu *Listat* näyttää, montako on piilotettu, ja tuo takaisin yhden tai kaikki.

## Näin se toimii

Jokaista peliä varten ohjelma käynnistää pienen näkymättömän apuprosessin. Apuprosessi kertoo Steamille ”Olen peli 12345” Steamin oman kirjaston kautta – Steam näyttää pelin *käynnissä olevana* ja laskee peliaikaa. Oikeaa peliä ei koskaan käynnistetä, mitään ei ladata, eikä pelin tarvitse edes olla asennettuna.

Kuin takki kahvilan tuolilla: paikka on varattu, vaikka kukaan ei ole syömässä.

## Mitkä pelit ajetaan?

Jonossa on koko kirjastosi – ostetut pelit, ilmaiset lisenssit, asennetut ohjelmat ja työkalut sekä käsin lisäämäsi AppID:t – **paitsi**:

- pelit, jotka ovat jo saavuttaneet **tavoitepeliajan**,
- pelit, jotka ovat **poissulkulistalla** (oletuksena huijauksenesto- ja moninpelit),
- pelit, jotka voi vielä **palauttaa rahoja vastaan** (Hyvityssuoja, katso alta),
- pelit, jotka ohitit hiiren kakkospainikkeella.

- **Välilehdet peliaikalistan yläpuolella:** *Kaikki*, *Avoinna*, *Valmis* ja *Ohitettu*, jokaisessa pelien määrä, aivan kuten Saavutuksissa ja Ilmaispaketeissa.
- **Aina ajan tasalla:** tavoitteensa saavuttava peli siirtyy itsestään kohdasta *Avoinna* kohtaan *Valmis*. Valittu järjestys säilyy, ja Peliaika ja Saavutukset muistavat kumpikin oman välilehtensä.

## Tavoite ja rajat

| Asetus | Merkitys |
|---|---|
| Tavoitepeliaika (`skip_above_hours`) | jokainen peli on käynnissä, kunnes sillä on näin monta tuntia (sekä noin 6 minuutin varmuusvara), ja pysähtyy sitten. `0` = ei tavoitetta |
| Tunteja peliä kohti (`hours_per_game`) | yhden ajon yläraja, `0` = ei rajaa |
| Pelejä yhtä aikaa (`max_parallel`) | 1–32, oletus 30 |
| Järjestys (`playtime_order`) | vähiten aikaa jäljellä ensin (oletus), eniten jäljellä, nimi A–Z / Z–A, satunnainen |
| Tavoitteen tapa (`target_mode`) | `hours` = yksi kiinteä tavoite, `price` = joka pelille erikseen, kunnes sen **tuntihinta** saavuttaa tavoitteen (versiosta 0.8.3) |

**Tuntihinta (0.8.3):** peli, joka maksoi 0,49 €, on käynnissä, kunnes 0,49 € ÷ tunnit pyöristyy arvoon 0,00 € → 98 h. Yläraja (`price_max_hours`) estää kalliita pelejä vaatimasta tuhansia tunteja. Hintalähteet: Steamin normaalihinta, nykyinen hinta, kaikkien aikojen alin hinta (IsThereAnyDeal, oma ilmainen avain) tai omat hintasi (hiiren kakkospainike › *Aseta oma hinta* tai CSV-tuonti).

**Yhdistetty (1.0.8):** `target_mode` = `combo` idlaa hinnalliset pelit tuntihinnan tavoitteeseen ja kaiken hinnattoman (ilmaispelit, ohjelmat, työkalut) kiinteään tavoitepeliaikaan. Kun tavoitepeliaika on 0, vain hinnalliset pelit ovat käynnissä.

**Idlaa niin kauan kuin ihmisiltä kuluu pelin läpäisyyn (1.6.4, `target_mode` = `beat`):** Jokainen peli on käynnissä, kunnes sillä on se aika, jonka ihmiset tarvitsevat sen läpäisyyn: tarina, tarina ja lisäsisältö tai 100 %. Prosenttiosuus, lisätunnit sekä ala- ja yläraja säätävät sitä. Ajat tulevat IGDB:stä, Twitchin pelitietokannasta, omalla ilmaisella avaimellasi, tai sinulta itseltäsi: napsauta peliä hiiren kakkospainikkeella tai tuo CSV-tiedosto. Omat aikasi voittavat aina. HowLongToBeat ei anna ohjelmien lukea aikojaan, joten hiiren kakkospainikkeen valikko avaa vain sen haun selaimessa.

**Vaihto lennossa (1.0.8):** kaikkia neljää tavoitelajia (kiinteä peliaika, loputon molempien arvojen ollessa 0, tuntihinta, yhdistetty) voi vaihtaa Peliajan ollessa käynnissä; ohjelma kysyy ensin ja käynnistää sitten uudelleen vain ne käynnissä olevat pelit, joiden jäljellä oleva aika muuttuu.

## Yhteiset paikat (peliaika + saavutukset) (1.6.6)

Peliaika täyttää kaikki paikat. Kun pelejä, joissa on uusia saavutuksia, odottaa, tarpeellinen määrä peliaikapelejä pitää taukoa, saavutukset avataan ja paikka palautetaan. Molempien tilojen on oltava käynnissä.

- **Oletuksena pois käytöstä, kaikki säädettävissä:** paikkojen määrä, mikä peli tekee tilaa (oletuksena kauimpana tavoitteestaan oleva), monestako odottavasta pelistä alkaen, suoja lähes valmiille peleille, kuinka pian paikka palautuu ja lisäraja hitaille avausajoille. Useampi saavutuspeli yhtä aikaa lainaa yhtä monta paikkaa. Keskeytetyt pelit jatkavat ensimmäisinä (`slot_share*` tiedostossa `config.json`).
- Jos odottava peli itse idlaa, se käyttää omaa paikkaansa.
- Kaikki 32 paikkaa on varattu: itse käynnistämäsi peli ei kirjaa peliaikaa. Pienennä lukua tai ota käyttöön tauko pelaamisesi ajaksi.

### Oikea peli tekee tilaa saavutuksille (2.2.7)

- **Lähes valmis peli ei enää odota:** kun Peliaika lainaa paikkoja Saavutuksille, tauolle jää nyt aina peli, joka on kauimpana tavoitteestaan. Uudelleenkäynnistyksen jälkeen, esimerkiksi päivityksen vuoksi, muutaman minuutin päässä oleva peli saattoi odottaa, kun taas monen tunnin päässä oleva pysyi käynnissä. Nyt ne vaihtavat paikkaa, ja keskeytetty peli jatkaa ensimmäisenä heti paikan vapauduttua. Käsin käynnistämäsi pelit pitävät paikkansa.
- **Oletus kaikille:** *Kauimpana tavoitteestaan* on oletus pelille, joka tekee tilaa, myös uusissa asennuksissa. Jos valitsit asetuksissa toisen pelin tai toisen järjestyksen, se säilyy ennallaan eikä mitään vaihdeta.

## Soittolistat ja vain maksulliset pelit (2.0.8)

Soittolistaan mahtuu enintään 32 suosikkia. Yksi painike käynnistää ne, ja ne ovat käynnissä, kunnes pysäytät ne. Steam ei laske enempää kuin 32 peliä yhtä aikaa.

- **Soittolistat:** laita enintään 32 suosikkipeliä nimettyyn luetteloon, paina yhtä painiketta, ja ne ovat käynnissä, kunnes pysäytät ne. Niin monta luetteloa kuin haluat; pelin napsautus oikealla lisää sen yhteen niistä.
- **Vain maksulliset pelit:** Peliaika ottaa silloin vain pelejä, joilla on hinta, Steamissä tai itse syötettynä. Ilmaiset pelit, hinnattomat nimikkeet ja perheeltä lainatut pelit jäävät pois.
- **Sinä valitset:** sen sijaan, että pelit olisivat käynnissä, kunnes pysäytät ne, luettelo voi edetä myös tiettyyn tuntimäärään peliä kohti. Järjestyksen, yhtäaikaisten pelien määrän ja poissulkulistan voi asettaa jokaiselle luettelolle. Voit vaihtaa pelien ollessa käynnissä.
- **Mitä ajetaan:** *Koko kirjasto* / *Vain maksulliset pelit* / *Soittolistat* → *Muokkaa soittolistoja …* → *Käynnistä tämä nyt*
- **Kuinka kauan:**
  - kunnes pysäytät sen
  - kunnes jokaisella pelillä on X h
  - X h peliä kohti, sitten loppu
  - tavoite asetuksista
- **Käytä myös poissulkulistan pelejä:** Varo: sillä listalla on huijauksenestolla suojattuja verkkopelejä, kuten Counter-Strike 2. Ne jäävät pois, ellet halua toisin.

## Ilmaiset ja maksulliset pelit idlaavat peräkkäin, ja sinä valitset ensimmäisen luettelon (3.0.3)

- **Kaksi taulukkoa päällekkäin:** kohdassa ”Mitä on käynnissä” on nyt ”Ilmaiset pelit ensin, sitten maksulliset” ja ”Maksulliset pelit ensin, sitten ilmaiset”. Kummallakin lajilla on oma taulukkonsa, niitä ei koskaan sekoiteta. Alempi alkaa vasta, kun ylempi on käyty läpi. Valitsemasi järjestys, esimerkiksi lähimpänä tavoitetta olevat ensin, pätee kummankin taulukon sisällä.
- **Vain yksi laji:** ”Vain ilmaiset pelit” on uusi vaihtoehdon ”Vain maksulliset pelit” rinnalla.
- **Pelaa jokaista peliä muutama minuutti:** yksikään peli ei jää tilaan ”ei koskaan pelattu”. Kukin on käynnissä, kunnes sillä on 5 minuuttia, sitten seuraava alkaa. Asetat minuutit itse (1–600) kohdassa Asetukset → Peliaika, ja se toimii pelkille ilmaisille tai maksullisille peleille tai laji kerrallaan peräkkäin.
- **Haluamasi luettelo heti:** Asetukset → Yleiset → ”Näkymän ensimmäinen lista” ratkaisee, mikä välilehti on valittuna, kun siirryt kohtaan Peliaika, Saavutukset tai Ilmaispaketit. Alussa se on ”Kaikki”; valitse ”Avoinna”, niin sinun ei enää koskaan tarvitse napsauttaa sinne. Jokainen näkymä voi olla erilainen, ja puhelinsovellus seuraa.
- **Omat sääntösi:** valitse, mihin kuuluvat pelit ilman hintaa ja perheeltä lainatut pelit ja saako alempi taulukko käyttää paikat, jotka ylempi jättää tyhjiksi. Taulukoiden välistä viivaa voi vetää.

## Mitä pelaan tänään? (2.8.0)

Noppa valitsee jotain omasta kirjastostasi, jotta voisit kerrankin pelata etkä vain idlata. Sinä päätät, mitä voi tulla esiin.

- **Noppa päättää:** Peliaika-sivun uusi painike arpoo yhdestä kuuteen peliä ja näyttää kuvan, omat tunnit, läpipeluuajan ja arvostelut. Siitä pelaat tai asennat pelin, avaat kauppasivun, idlaat peliä tai lisäät sen soittolistalle. ”Ei enää koskaan” pitää pelin poissa lopullisesti.
- **Vain oikea pelaaminen lasketaan:** aika, jonka tämä ohjelma on idlannut, vähennetään. Siksi peli, jossa on 100 idlattua tuntia mutta jota et ole koskaan nähnyt, lasketaan yhä ryhmään ”ei koskaan kunnolla pelatut”.
- **Sinä painotat noppaa:** uudet, aloitetut tai unohdetut pelit, yksin tai yhdessä, lajityyppi, läpipeluuaika, arvostelut, asennettu vai ei. Kohdassa ”Lisäasetukset” on se, mikä tulee useammin, kuinka kauan ehdotusta ei toisteta ja omat ehdot kuten kokoelmien säännöissä.
- **Hyvä tietää:** läpipeluuajat vaativat oman ilmaisen IGDB-avaimesi. Pelit, joiden tiedot puuttuvat, ovat mukana vain pyynnöstä. Vähentää voi vain tämän ohjelman kirjaamat idlausajot, ei muiden työkalujen.

## Itsetuhotila (2.6.6)

- **Koko kirjasto kerralla, oikeasti:** *Peliaika → Mitä on käynnissä → Itsetuhotila* tai punainen painike puhelinsovelluksen ensimmäisellä sivulla. Tulipunainen varoitus näyttää, montako peliä se sinulla tarkoittaa, ja ”Käynnistä” pysyy lukittuna vähintään 120 sekuntia, tietokoneella ja puhelimessa. Tietokone mittaa ajan itse.
- **Loki, joka selviää kaatumisesta:** Jokainen rivi menee suoraan levylle: jokainen käynnistyvä peli sekä muisti, suoritin ja kahvat joka sekunti. Kaatumisen jälkeen sovellus näyttää, kuinka kauan tietokoneesi selvisi, montako peliä oli käynnissä ja mikä oli viimeinen.
- **Turvaverkko:** Ennen käynnistystä sovellus kopioi asetukset, luettelot ja tietokannat. ”Pysäytä kaikki” toimii aina, myös puhelimesta. Tila ei koskaan käynnisty tai jatku itsestään kaatumisen, uudelleenkäynnistyksen tai päivityksen jälkeen, eikä se avaa saavutuksia.
- Tämä ei ole simulaatio. Peliaikasi ehkä tallentuu, mutta tietokone voi jumittua tai kaatua siniseen ruutuun. Tallenna kaikki ja sulje kaikki muut ohjelmat ENNEN käynnistystä. Steamin tiedetään laskevan 32 peliä yhtä aikaa. Laskeeko se useampia, on todistamatta. Poissulkemasi, lainatut ja vielä palautettavissa olevat pelit jäävät ulkopuolelle.

### Itsetuhotila: asennetut pelit oikeasti, eikä mikään puhelin saa käynnistää sitä (3.0.2)

- **Nyt myös oikeasti:** kohdassa ”Itsetuhon laji” valitset, mitä käynnistyy: ”Koko kirjasto idlaa” (kuten ennen), ”Kaikki asennetut pelit oikeasti” tai ”Molemmat: asennetut oikeasti, loput idlaavat”. Oikeat pelit avautuvat ikkunoineen, grafiikoineen ja äänineen. Pysäyttäminen sulkee ne, tarvittaessa väkisin: tallentamaton edistyminen menetetään.
- **Mikään puhelin ei saa käynnistää sitä, ei edes ylläpitäjän puhelin:** niin se toimitetaan. Punaisen varoituksen sijaan puhelin näyttää vihreän sivun: ”Huh, kävipä tuuri! Et voi käynnistää tätä tilaa etänä. Tietokoneesi jää henkiin.” Vain tietokone voi sallia sen kohdassa ”Puhelimet saavat käynnistää tämän tilan”. Pysäyttäminen toimii aina.
- **Jos sallit sen, molemmat varoittavat:** puhelimen punainen varoitus pysyi ennallaan. Myös tietokone näyttää sen, puhelimen nimen, ajastimen ja painikkeen ”Tee vaarattomaksi” kera.
- ”Oikeasti” tarkoittaa: Steam käynnistää pelin aivan kuin olisit napsauttanut Pelaa. Ohjelmat, työkalut ja pelit, jotka tarvitsevat vielä päivityksen, jäävät pois, samoin kaikki, minkä suojaukset estävät. Pelit, jotka toimivat toisen käynnistimen kautta, voit joutua sulkemaan itse.

## Käynnistät itse 33. pelin (1.9.9)

- **Käynnistät itse 33. pelin:** Steam laskee enintään 32 peliä yhtä aikaa. Jos idlaus käyttää ne kaikki ja käynnistät vielä yhden, Windows-ilmoitus, puhelinsovellus ja loki kertovat sen nyt sinulle, koska oma pelisi ei ehkä saa peliaikaa.
- **Tee tilaa (valinnainen):** halutessasi kauimpana tavoitteestaan oleva idlattava peli väistyy. Se säilyttää tuntinsa ja jatkaa heti, kun suljet pelisi. Mikä peli väistyy, monestako pelistä alkaen, kuinka pian ja kuinka usein sinulle kerrotaan: kaikki säädettävissä.
- Steam laskee enintään 32 peliä yhtä aikaa, joten oma pelisi ei ehkä saa peliaikaa. Windows voi pidättää ilmoituksia koko näytön pelin aikana; löydät ne silloin ilmoituskeskuksesta.
- ”Pidä tauko, kun pelaan itse” on päällä: kaikki idlattavat pelit jäävät silloin joka tapauksessa tauolle.

### Pelejä pysyy 32, kun käynnistät itse yhden (2.1.7)

- **Tilaa itsestään:** jos käynnistät pelin kaikkien 32 paikan ollessa varattuina, kauimpana tavoitteestaan oleva idlattava peli väistyy nyt itsestään, yleensä muutamassa sekunnissa. Pelisi ja idlattavat pelit ovat yhdessä taas 32, ja luettelo näyttää sen. Kun suljet pelisi, idlattava peli jatkaa tunteineen. Jos ”Pidä tauko, kun pelaan itse” on päällä, kaikki idlattavat pelit pitävät tauon kuten ennen.
- **Asetuksesi muuttavat mukana:** tähän asti ohjelma vain kertoi siitä, ellet ollut muuttanut sitä. Ensimmäisellä käynnistyksellä jokainen asennus vaihdetaan kerran tilan tekemiseen. Jos haluat mieluummin vain viestin, valitse asetuksissa *Kerro vain minulle*; tämä valinta säilyy sen jälkeen.
- **Ei 33:a päivityksen jälkeen:** päivityksen vaatiman uudelleenkäynnistyksen jälkeen Peliaika antoi vielä käynnissä olevan saavutuspelin paikan toiselle pelille, joten hetken oli käynnissä 33. Päivityksen yli jatkavat pelit pitävät nyt paikkansa.

## Steam-perheen pelit (1.6.9)

- **Näe, kenen peli se on:** Steam-perheesi sinulle lainaamat pelit näkyvät nyt kirjastossa omistajineen. Taulukko näyttää, kuka omistaa, jakaa ja lainaa kuinka paljon ja mitä pelejäsi perhe ei voi pelata ja miksi.
- **Lainattujen pelien idlaus on oletuksena pois käytöstä:** käynnissä oleva lainattu peli varaa yhden perheen kappaleista. Käyttöön otettuna ohjelma jättää rauhaan pelit, joita muut pelasivat viimeisten 14 päivän aikana, ellei jokin kappale ole vapaana. Päivät, kappaleet, yhtäaikaiset pelit ja poisjätettävät jäsenet ovat säädettävissä, ja saavutuksilla on oma kytkimensä (`family_*` tiedostossa `config.json`).
- **Muuttunut toiminta:** lainatut pelit, jotka olit asentanut, olivat ennen huomaamatta mukana. Nyt ne odottavat, kunnes sallit sen. Yksittäisen pelin käynnistäminen käsin toimii aina.
- **Vain lukee:** ohjelma ei kutsu, poista eikä hyväksy ketään eikä mitään. Se vaatii Steam-kirjautumisen, eikä Steam kerro, kuka juuri nyt pelaa. Tähän mennessä testattu vain jäljitellyillä vastauksilla, ei oikealla perheellä.
- Saavutukset ja peliaika lasketaan sinun tilillesi, ei omistajan. Jätä huijauksenestoa käyttävät moninpelit rauhaan: huijausporttikielto osuu myös omistajaan.
- Kappaleet ratkaisevat: jos perhe omistaa enemmän kappaleita kuin muita pelaajia on äskettäin ollut, yksi on vapaana ja peli saa olla käynnissä.

## Ajon aikana

- Lista näyttää jokaisen pelin: *tunnit nyt / tavoite*, jäljellä olevan ajan ja tilan (käynnissä, odottaa, valmis).
- **Automaattinen päivitys** (oletuksena 3 minuutin välein) lataa kirjaston uudelleen, joten juuri lunastetut pelit liittyvät mukaan itsestään.
- **Valmiustila:** kun kaikki on valmista, ajo jää odottamaan uusia pelejä eikä pääty (`watch_for_new_games`).
- **Tauko, kun pelaat** (0.7.2): jos käynnistät itse oikean pelin, idlaus pitää tauon ja jatkuu sen jälkeen.
- **Pelaaminen toisella laitteella** (1.5.2): Idlaus pitää tauon, kun peli on käynnissä Steam Deckilläsi, kannettavallasi tai toisella tietokoneellasi, ja jatkuu kaksi minuuttia sen sulkemisen jälkeen. Tämän ohjelman itse idlaamia pelejä ei koskaan lasketa, vaikka Steam näyttää nekin ”pelattavina”.
- **Napsauta peliä hiiren kakkospainikkeella**: käynnistä vain tämä, ohita, avaa kauppasivu, kopioi AppID, aseta oma hinta.

## Ansalanka: peliajan valvonta (1.9.4)

- **Huomaa itse:** 10 minuutin välein sovellus kysyy Steamiltä omia tuntejaan. Se ilmoittaa, kun kahteen tuntiin ei kerry mitään, vaikka pelejä on käynnissä, kun yksittäisiä pelejä jää pois tai kun sovelluksen ja Steamin ero on yli 3 tuntia. Viesti menee puhelimeen, ja perässä tulee ilmoitus, kun vaara on ohi.
- **Tuskin vääriä hälytyksiä:** Steam ilmoittaa usein myöhässä. Siksi vain todellinen käyntiaika lasketaan, hälytys vaatii useita tarkistuksia peräkkäin, tauko, nukkuva tietokone tai puuttuvat vastaukset Steamiltä aloittavat odotuksen alusta, ja sovellus oppii, kuinka myöhässä Steam yleensä on.
- **Sinä päätät:** kaikki rajat ovat asetusten kohdassa ”Ansalanka”. Siihen tarvitaan Steam Web API -avain; perheeltä lainattuja pelejä ei voi tarkistaa.

### Ansalanka: kuinka paljon puuttuu, miksi ja miten sen voi korjata (2.8.6)

- **Ei enää ”jokin on vialla”:** ansalanka nimeää jokaisen pelin, jota asia koskee, sekä sovelluksen tunnit, Steamin tunnit, niiden välisen eron ja ajan, josta lähtien Steam ei enää laske. Alla on todennäköinen syy, esimerkiksi internetkatkos kellonaikoineen, tietokoneella ja puhelimessa.
- **Korjaa yhdellä napautuksella:** ”Käynnistä peli uudelleen” sulkee pelin, käynnistää sen uudelleen ja ottaa puuttuvan ajan kiinni. Kun ”Korjaa itsestään” on päällä, sovellus tekee sen yksin, enintään kahdesti peliä kohti; sitten se kertoo, mikä muu auttaa. Molemmat voi poistaa käytöstä, ja sivu näyttää, mitä korjattiin ja laskeeko Steam taas.
- **Aikaisempi hälytys:** sovelluksen päivitys ei enää aloita odotusta alusta. Jo päättyneelle pelille riittää hälytykseen 30 puuttuvaa minuuttia kolmen tunnin sijaan. Molemmat rajat ovat asetuksissa.

## Internetkatkos: jatka ajoa, vertaa jälkeenpäin (2.5.1)

- **Pysyy rauhallisena:** Kun internet katkeaa, sovellus huomaa sen valittamisen sijaan. Pelit ja saavutukset pysyvät käynnissä, vain Ilmaispaketit odottaa. Kerran minuutissa (säädettävissä, 1–60) se katsoo, onko internet palannut.
- **Tarkistuslista jälkeenpäin:** Kun tietokone on taas verkossa, sovellus vertaa Steamin kanssa, saapuivatko peliaika ja saavutukset, ja ottaa puuttuvan kiinni. Se mittaa eikä lupaa: Valve dokumentoi, että saavutukset lähetetään myöhemmin, mutta ei sano mitään peliajasta.
- **Ilmoitustaulu puhelimessa:** Kun seuraavan kerran avaat puhelinsovelluksen, sen päällä on kerran taulu: kuinka kauan tietokone oli poissa, mikä jatkoi ja mikä saapui. Viesti kertoo, milloin tietokone on palannut ja miten vertailu päättyi.
- **Väärä hälytys poissa:** Katkoksen aikana sovellus luuli omaa testiyhteyttään käynnistämäksesi peliksi (”Spacewar”) ja käynnisti joka minuutti toisen pelin uudelleen.

### Kuittaa internetkatkokset, katso ne myöhemmin uudelleen ja näe kaikki IP-osoitteet (2.8.5)

- **Kuitattu on poissa:** katkoksesta kertovassa huomautuksessa on painike ”Merkitse luetuksi”. Sen jälkeen se katoaa yleiskatsauksesta tietokoneella ja jokaisella puhelimella. Ennen se jäi näkyviin koko päiväksi.
- **Katkosten historia:** tietokone kirjaa, milloin internet oli poissa, kuinka kauan ja saapuiko kaikki sen jälkeen Steamiin. Tietokone ja puhelin näyttävät sen kohdassa ”Internet ja IP-osoitteet”, mukana lukumäärä, kokonaisaika ja pisin katkos. Kuinka kauan sitä säilytetään, lasketaanko lyhyet katkokset ja kirjataanko mitään ylipäätään, on sinun päätettävissäsi (*Asetukset → Välimuisti*).
- **Millä laitteella on mikäkin IP:** sama sivu luettelee tietokoneesi ja puhelintesi osoitteet: kotiverkko, mobiiliverkko, VPN ja osoite, jonka internet näkee, maineen. Napautus kopioi osoitteen. Internetissä näkyvä osoite tulee Cloudflarelta; sen voi poistaa käytöstä.

## Suojaus

- **Hyvityssuoja** (0.6.3): pelit, jotka on ostettu alle 14 päivää sitten **ja** joita on pelattu alle 2 tuntia, jätetään rauhaan, joten idlaus ei koskaan vie sinulta oikeutta hyvitykseen.
- **Poissulkulista:** huijauksenestopelejä ei koskaan käynnistetä.
- Steam sallii 32 peliä yhtä aikaa tiliä kohti; ohjelma ei koskaan ylitä sitä.

## Tietokoneen uni (2.7.9)

Tietokone ei nukahda itsestään, kun jotain on käynnissä. Kun kaikki on valmista, se voi pyynnöstä mennä nukkumaan.

- **Ei enää torkahtelua:** niin kauan kuin peliaika, saavutukset, ilmaispaketit tai keräilykortit ovat käynnissä, tietokone ei nukahda itsestään. Näyttö saa silti sammua, ja heti kun työ päättyy, tietokone saa nukkua kuten tavallisesti. Akkukäytöllä tämä on pois käytöstä.
- **Myös myynti lasketaan (3.2.8):** kun tavaraluetteloasi asetetaan myyntiin kauppapaikalle, tietokone ei silloinkaan nukahda eikä sammu.
- **Ja sitten valot pois, pyynnöstä:** kun kaikki on valmista, tietokone voi mennä lepotilaan, horrostilaan tai sammua. Oletuksena pois käytöstä (*Asetukset → Tietokoneen uni*), ja yhden kerran jälkeen se poistaa itsensä taas käytöstä, ellet halua sitä joka kerta.
- **Mitään ei katoa:** ensin kukaan ei saa koskea hiireen ja näppäimistöön 10 minuuttiin, sitten kaiken päällä oleva ikkuna laskee 2 minuutista alaspäin: peru, myöhemmin tai nyt. Yhtäkään ohjelmaa ei koskaan suljeta väkisin; jos jotakin on tallentamatta, Windows kysyy ja tietokone jää päälle.
- **Huomaavainen:** se odottaa, kun pelaat, kun toinen ohjelma pitää tietokonetta hereillä (elokuva, lataus) ja halutessasi tiettyinä tunteina. Itse pysäyttämiäsi ajoja ei lasketa valmiiksi. Myös puhelimen ”Pysäytä kaikki” peruu sen.
- **Hyvä tietää:** kannen sulkeminen tai lepotilan valitseminen itse toimii aina. Linuxissa sammuttaminen toimii vain GNOMEssa ja KDE:ssä, koska muut työpöydät eivät kysy avoimilta ohjelmilta ensin; macOS:ssä ei ole horrostilaa.

## Näkymätön kavereille (3.2.9)

- Kun pelejä idlataan, Steam näyttää sinut kavereillesi offline-tilassa. Sen jälkeen vanha tilasi palaa. Profiiliisi se ei vaikuta: tunnit ja äskettäin pelatut pelit näkyvät siellä edelleen tietosuoja-asetustesi mukaan.
- **Piilossa ennen ensimmäisen pelin käynnistymistä:** tilasi vaihtuu ensin, pelit seuraavat. Viimeisen pelin jälkeen vanha tilasi palaa, vaikka ohjelma olisi välissä kaatunut tai suljettu.
- **Pois käytöstä, kunnes otat sen käyttöön:** *Asetukset → Näkymätön kavereille*. Valitset näkymättömän tai offline-tilan, tilan sen jälkeen, missä tiloissa ja mihin kellonaikoihin. Itse vaihtamasi tila säilyy.
- ”Kuten ennen” toimii vain, jos Steam kertoo ohjelmalle tilasi. Jos ei kerro, mitään ei piiloteta, ja loki kertoo siitä. Kiinteä tila toimii aina.
- **Myös Androidissa ja iPhonessa:** peliajan ja saavutusten sivut näyttävät, oletko piilossa, ja ”Näytä minut nyt” tai ”Piilota minut taas” vaihtaa sen tämän ajon ajaksi. Kaikki asetukset ovat myös puhelimessa.
- Muuten ensimmäinen peli odottaa enintään 12 sekuntia ja käynnistyy, vaikka Steam ei olisi yhteistyöhaluinen. (*Käynnistä pelit vasta, kun olen piilossa*)

## Maksetut hinnat (3.3.0)

- Lukee oman ostohistoriasi Steamistä, jotta tuntihinta lasketaan siitä, mitä todella maksoit. Se vaatii verkkokirjautumisen (sessionid ja steamLoginSecure). Ohjelma vain lukee: se ei koskaan osta tai palauta mitään, ja lista pysyy tällä tietokoneella.
- **Tuntihinta laskee vihdoin sinun rahoillasi:** valitse hintalähteeksi ”Mitä todella maksoin (ostohistoria)”, niin tavoite ja tilastot käyttävät alessa maksamaasi hintaa täyden hinnan sijaan. Jos ohjelma ei tunnista nimeä, kerrot sille kerran, mistä pelistä on kyse.
- Steam näyttää ostoskorista vain loppusumman. Ohjelma jakaa sen ja merkitsee tällaiset hinnat arvioiksi (≈).
- **Hyvitykset silmällä:** Steam ottaa pelin takaisin 14 päivän kuluessa, kun peliaikaa on alle 2 tuntia. Luettelo näyttää viimeisen päivän, ja ohjelma kertoo ennen sen umpeutumista tai kun tällainen peli on halventunut paljon. Sinä päätät ja napsautat itse Steamissä.
- **Myös Androidissa ja iPhonessa:** kirjaston sivu ”Maksetut hinnat” näyttää summat, ostokset ja määräajat, mukana haku ja suodattimet. Vain ylläpitäjän puhelimet näkevät sen, ellet valitse tietokoneella toisin, eikä puhelin säilytä mitään.

## Mitä idlaus maksaa sähkönä (3.0.9)

- **Selvä summa tuntuman sijaan:** tietokoneen tilastosivu ja puhelimen sivu *Peliaika* näyttävät, mitä idlaus maksaa tänään, 7 päivässä, tässä kuussa, tänä vuonna ja yhteensä. Myös jo kirjatut tunnit lasketaan. Monta peliä yhtä aikaa on silti yksi tietokone, joten sen teho lasketaan vain kerran.
- **Arvio, ja sellaiseksi merkitty:** ohjelma ei voi mitata tehonkulutusta. Se aloittaa tyypillisillä arvoilla (60 W, 0,373 € kilowattitunnilta) ja sanoo sen, kunnes syötät omasi. Jos muutat arvoa, menneisyys lasketaan uudelleen.
- **Jos tietokone on päällä joka tapauksessa:** silloin lasketaan vain idlauksen muutamat lisäwatit, aina tai valitsemissasi tunneissa ja päivinä. Toinen hinta yösähkölle on mahdollinen, ja 30 valuuttaa.

## Yksi painike pysäyttää kaiken (1.9.7)

- **Pysäytä kaikki:** lopettaa kaiken käynnissä olevan työn yhdellä napsautuksella: pelit, saavutukset, Ilmaispaketit, keräilykortit, haut ja lataukset. Ohjelma jää auki, ja automaattiset käynnistykset lepäävät, kunnes käynnistät itse jotakin.
- **Pysäytä kaikki ja lopeta:** lopettaa kaiken siististi, tallentaa ja sulkee sitten ohjelman kokonaan, kaikki taustatyö mukaan lukien. Toisin kuin X, se ei koskaan vain siirry kellon viereen.
- **Sinä valitset:** mitä pysäytetään, kysytäänkö ensin, kuinka kauan automaattiset käynnistykset lepäävät ja paljonko aikaa pelit saavat sulkeutumiseen. Molemmat painikkeet ovat myös kellon vieressä olevan kuvakkeen valikossa.

## 🏆 Sijametsästäjä (1.9.5)

- **Kokonaispeliaika ja lähtölaskenta livenä:** tilastosivu laskee yhteen koko kirjastosi tunnit, ilman verkkoa, ja laskee sekunnilleen aikaa seuraavaan tavoitteeseen: 10 000, 20 000, 50 000 … tai yksi 2 000 tunnin välein, miten haluat. Lähtölaskenta liikkuu vain pelien ollessa käynnissä.
- **Todellinen tahtisi:** ohjelma mittaa, montako tuntia päivässä todella kertyy, eikä oleta 32 peliä kellon ympäri. Jos tavoitepeliaikasi täyttyy ennen seuraavaa tavoitetta, se sanoo sen. Mukana tulee arvonimi, ”Tulokkaasta” ”Kellojen herraan”.
- **Sijasi Steam Ladderissa (2.1.2):** omalla Steam Ladder -avaimella näet myös sijoituksesi maailmassa, alueella ja maassa sekä sen, kenet ohitat seuraavaksi ja milloin. Ilman avainta kaikki muu toimii aivan samoin. Avain tulee tililtäsi osoitteesta steamladder.com, se tallennetaan salattuna eikä mene minnekään muualle. Itsestään ohjelma kysyy 10 minuutin välein (säädettävissä, 3.0.0), useammin vain painikkeella, ja numeroiden vieressä on linkki osoitteeseen steamladder.com.
- **Sijametsästäjä: jokainen seuraava sija, myös kaukana 100 parhaan alapuolella (2.9.2):** Edistymistä joka päivä: sovellus muistaa sijasi Steam Ladderissa jokaisella katsomiskerralla. Maan, alueen ja maailman vieressä näet, montako sijaa olet noussut eilisestä (tai viikosta, kuukaudesta, aivan ensimmäisestä kerrasta). Seuraavat sijat: taulukko näyttää sijat juuri omasi yläpuolella, montako tuntia ne vaativat ja suunnilleen milloin pääset sinne. Askelet, rivien määrä ja vertailu ovat säädettävissä, aina jokaiseen yksittäiseen sijaan asti. Lukuja nimien sijaan: Steam Ladder kertoo sovellukselle vain 100 parhaan nimet. Alempien sijojen tunnit ovat aluksi arvioita ja seuraavat noin päivän kuluttua todellista nousuasi. Jotta sijasi todella liikkuisi, sovellus pyytää Steam Ladderia lukemaan profiilisi uudelleen ennen katsomista, enintään 4 tunnin välein; sen voi poistaa käytöstä.
- **Pienet juhlat, kun kokonaispeliaikasi saavuttaa tavoitteen, tietokoneella ja puhelimessa (3.0.7):** 20 000 tuntia tulee täyteen vain kerran: kun kokonaispeliaikasi saavuttaa tavoitteen, tietokone ja puhelinsovellus kertovat sen. Jokaista tavoitetta juhlitaan tasan kerran, myös uudelleenkäynnistyksen jälkeen. Jos ohitit sen enintään 7 päivää ennen tätä päivitystä, juhlat pidetään jälkikäteen. Se ei ole tiellä: pieni ilmoitus ja painike ”Näytä kuva”, ei muuta. Se odottaa, kun pelaat itse, ja yöllä aamuun asti. Kuva jaettavaksi: tuntisi, päivät ilman taukoa, päivämäärä ja pelien määrä, leveänä, neliönä tai pystynä. Tietokoneella tallennat tai kopioit sen, puhelimessa jaat sen. Se pysyy laitteellasi, kunnes teet niin. Kaikki saavutetut tavoitteet säilyvät kohdassa Saavutetut tavoitteet. Omat tavoitteesi: 20 000 tuntia on vasta alku. Kohdassa Asetukset → Sijametsästäjä → Juhlat tavoitteen täyttyessä syötät niin monta kuin haluat, myös nimillä, tai juhlit lähtölaskennan tavoitteita. Myös konfetti, hiljaiset tunnit, värit ja kuvan sisältö ovat säädettävissä.
- **Kysy Steam Ladderilta uudelleen yhdellä napautuksella, puhelimessa ja tietokoneella (3.0.0):** Painike aivan lukujen vieressä: ”Kysy Steam Ladderilta uudelleen” on puhelimessa kohdassa Tunteja yhteensä ja tietokoneen ikkunassa sijojesi alla. Puhelin antaa sen tietokoneelle, avain pysyy siellä. Maa, alue ja maailma yhtä aikaa: 10 minuutin välein tietokone lataa kaikki kolme. Vaihdat niiden välillä seuraavissa sijoissa ilman uutta kysymystä. Uudet tunnit kiinteinä aikoina: klo 0, 4, 8, 12, 16 ja 20 sovellus pyytää Steam Ladderia lukemaan profiilisi uudelleen. Jos se kieltäytyy, sovellus yrittää uudelleen joka minuutti. Ensimmäinen kerta odottaa seuraavaa näistä ajoista. Molemmat välit ovat säädettävissä. Raja näkyvissä: alhaalla näet, montako tunnin 1 000 pyynnöstä tämä sovellus on käyttänyt ja mistä lähtien Steam Ladder voi lukea uusia tunteja. Sovellus laskee omat pyyntönsä, koska Steam Ladder ei kerro. Vastauksen ”liikaa pyyntöjä” jälkeen se pitää tunnin tauon.
- **Takaa-ajolaskin pelin peliaikarankingille (3.0.8):** Milloin ohitat kenet: kirjoita muiden pelaajien tunnit, halutessasi usean kerralla. Sovellus näyttää, kuinka kauan se kestää ja minä päivänä olet edellä: jos he lopettavat, jos he jatkavat kuten ennen ja jos he pitävät sitä käynnissä yötä päivää. Omat tuntisi ovat jo siinä. Linkki kirjoittamisen sijaan: liitä linkki julkiseen Steam-profiiliin, niin tietokone saa tunnit ja viimeisten kahden viikon tahdin suoraan Steamistä. Kirjoitetuille tunneille sovellus laskee tahdin heti, kun kirjoitat ne uudelleen päivää myöhemmin. Se sanoo myös ”ei koskaan”: pelistä lasketaan enintään 24 tuntia päivässä, joten sitä, joka pitää peliä käynnissä kellon ympäri, ei voi saada kiinni. Sovellus myös varoittaa, kun tavoitepeliaikasi pysäyttäisi pelin sitä ennen. Mistä sen löytää: napsauta peliä oikealla peliaikaluettelossa → ”Ota kiinni rankinglistalla …” tai käytä painiketta ”Takaa-ajolaskin” tilastosivulla. Puhelin näyttää tuloksen pelin sivulla. Sovellus ei lue steamladder.comin yksittäisten pelien rankinglistoja; linkki avaa ne.
- **Sijametsästäjä: sijat ja tunnit yhdessä luettelossa ja lukukortit ylimpänä (3.0.1):** Yksi luettelo kahden sijaan: seuraavat sijat ja tuntitavoitteet ovat yhdessä luettelossa tuntien mukaan lajiteltuina. Jokainen rivi näyttää sijan ja tunnit vierekkäin. Tavoitteesta, kuten 20 000 h, näet myös, mille sijalle se vie (≈ = arvio). Helpompi lukea vaakasuunnassa: joka toinen rivi on varjostettu, ja hiiren alla oleva rivi erottuu. Asetukset → Sijametsästäjä → Varjosta sijojen ja tavoitteiden listaa tarjoaa rivit, sarakkeet, molemmat tai ei mitään. Ensin yleiskatsaus: kortit, joissa ovat nimikkeet, kokonaispeliaika, tilin arvo ja saavutukset, ovat nyt sijametsästäjän yläpuolella. Tämän voi poistaa käytöstä (Näytä lukukortit sijametsästäjän yläpuolella). Parempi arvio: nopea tai hidas nousu ei enää vääristä lähellä 100 parasta olevia sijoja, ja jokainen rivi käyttää luettelon yläpuolella näkyvää tahtia.

### Vertaa vain maksullisia pelejä, tunnit livenä iPhonessa (2.4.9)

- **Kaksi kokonaissummaa allekkain:** Sijametsästäjä näyttää nyt taulukon koko kirjastostasi ja pelkistä maksullisista peleistä: tunnit, pelit, mitä on käynnissä, tahti ja seuraava tavoite. Molemmat laskevat joka sekunti.
- **Yksi kytkin kaikelle:** Otsikko, lähtölaskenta ja tavoitetaulukko vaihtuvat välillä *Kaikki* ja *Vain maksulliset pelit*. Lasketaanko enää myymättömät pelit maksullisiksi, on sinun päätettävissäsi.
- **(2.7.3) Uusi näkymä kokonaisajasta: ”Steam laskee”.** Se jättää pois pelit, joista Steam vasta opettelee, tietokoneella ja puhelinsovelluksissa, omalla lähtölaskennalla ja omilla tavoitteilla. Vaihda puhelimessa napauttamalla riviä.
- **(2.7.6) Kokonaispeliaika jopa 20 desimaalilla:** neljännestä alkaen se jaetaan tunteihin, minuutteihin, sekunteihin, millisekunteihin ja niin edelleen attosekunteihin asti. Se laskee livenä, tietokoneella ja puhelinsovelluksissa.
- **Vitsi, ja avoimesti:** Steam laskee vain minuutteja, ohjelma laskee siitä eteenpäin. Sen kello loppuu nanosekunteihin. Kolme porrasta sen alapuolella ovat pelkkää näytöstä, ja asetus myös sanoo sen.
- **(2.8.4) Lähtölaskenta ilman laattoja:** aika seuraavaan tavoitteeseen kirjoitetaan nyt kuten kokonaispeliaika, yhtenä yksinkertaisena rivinä: 3 päivää · 21 h · 47 min · 49 s. Koko alue on tiiviimpi.
- **(2.8.4) Kaksi tavoitetta yhtä aikaa:** seuraavan tavoitteen vieressä toinen lähtölaskenta kulkee kohti kaukaista tavoitetta, 100 000 tuntia, ellet muuta sitä (*Asetukset → Sijametsästäjä → Toinen tavoite sen vieressä, tunteina*, 0 = pois). Kapeassa ikkunassa ne ovat allekkain.
- **(2.8.4) Kokonaisaika päivinä:** kokonaispeliajan alla lukee ”= 730,4 päivää yhteensä”. Se on sama aika muunnettuna, ei mitään lisättävää. Halutessasi se jaetaan päiviin, tunteihin, minuutteihin ja sekunteihin tai poistetaan käytöstä (*Muunna kokonaispeliaika sen alla päiviksi*).
- **iPhone-sovellus:** Tunnit yhteensä näyttävät kaksi desimaalia ja laskevat livenä, samalla kytkimellä maksullisille peleille.

## Arvioitu aika (ETA)

Ohjelma oppii, kuinka nopeasti se todella toimii ja milloin tietokoneesi on yleensä päällä. Valmistumisaika on oikea päivämäärä. Vie hiiri ETA-kortin päälle, niin näet, miten se laskettiin.

**Kokonaisaika-arvio (kaikki tilat)** (1.0.7): Yleiskatsauksen yläreunan palkki yhdistää Ilmaispaketit, Saavutukset ja Peliajan. Ne kulkevat rinnakkain, joten kokonaisaika on se hetki, jolloin hitain tila – *pullonkaula* – on valmis, ei summa. Lunastettujen pelien saavutukset avataan ensin ja pelejä idlataan sen jälkeen; Saavutukset ja Peliaika jakavat Steamin 32 paikkaa. Kun mitään ei ole käynnissä, se näyttää ennakkoon valitsemasi Ilmaispakettien vaiheet.
