# Muutosloki – Steam Idle Automation (Tietokoneohjelma)

> 🌍 [English](../../CHANGELOG-Python.md) · Suomi

Versio, joka täältä puuttuu, ei sisällä muutoksia tähän ohjelmaan.

## [4.1.4] – 2027-01-02

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

## [4.1.3] – 2027-01-02

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

## [4.1.2] – 2027-01-02

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

## [4.1.1] – 2027-01-02

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

## [4.1.0] – 2027-01-02

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

## [4.0.9] – 2027-01-02

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

## [4.0.8] – 2027-01-02

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

## [4.0.7] – 2027-01-02

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +4 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [4.0.6] – 2027-01-02

### Lisätty – Demot jäävät ulkopuolelle ja saavat oman valintaruudun
- **Sovellukset, työkalut ja demot erikseen:** kaikkialla, missä ne valittiin ennen yhdessä, jokaisella on nyt oma ruutunsa. Demot ovat oletuksena pois päältä, ja pieni huomautus ilmestyy, kun jokin kytkee ne päälle.
- **Oikea tarkistus:** Steamin omat tiedot kertovat, mikä on demo, ei nimi. Kun demot ovat pois päältä, yksikään ei saa peliaikaa, käynnistettiinpä se miten tahansa. Myös nimikkeet, joita Steam ei luokittele, odottavat, ja näet niiden määrän.
- **Ilmaiset paketit:** jokainen paketti tarkistetaan demojen varalta ennen lisäämistä.
- **Testit:** +15 (`tests/test_demo_check.py`)

## [4.0.5] – 2027-01-02

### Korjattu – Ohjelma ei enää jäädy
- **Ei enää jumiutumista:** versiosta 4.0.0 lähtien elävä solmu ja pelikuvien lataus saattoivat odottaa toisiaan ikuisesti. Ikkuna jäätyi, suoritin kävi lähes 100 prosentilla ja puhelinsovellus luuli tietokoneen olevan offline-tilassa. Nyt kumpikaan ei odota toista.
- **Poistitko solmun käytöstä tämän vuoksi?** Voit ottaa sen taas käyttöön.
- **Testit:** +2 (`tests/test_picture_standstill.py`)

## [4.0.4] – 2027-01-02

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

## [4.0.3] – 2027-01-02

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +5 (`tests/test_break_it.py`)

## [4.0.2] – 2027-01-02

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +12 (`tests/test_version_news.py`, `tests/test_remote_relay.py`)

## [4.0.1] – 2027-01-02

### Lisätty – Osta puuttuvat kortit: viimeistele aloitetut sarjat ja katso, mitä se tekee Steam-tasollesi
- **Ensin aloitetut valmiiksi:** lista näyttää nyt vain sen, mitä kunkin sarjan seuraavasta merkistä puuttuu, joten 22 kortista sarjaa kohti jää kourallinen. Laskelma valittuun merkkitasoon asti on yhden napautuksen päässä.
- **Järjestä mielesi mukaan:** vähiten puuttuvia kortteja, halvimmat, eniten pelatut tai nimen mukaan, nyt myös puhelimessa.
- **Mitä siitä saa:** sivu kertoo, montako merkkiä ja suunnilleen paljonko rahaa seuraava Steam-taso vaatii ja montako XP:tä kaikki avoimet sarjat antavat yhteensä. Valmiit sarjat ja kortit, joita voi vielä saada ilmaiseksi, lasketaan erikseen.
- **Testit:** +9 (`tests/test_card_buy.py`, `tests/test_card_round.py`, `tests/test_steam_level.py`, `tests/test_qt_card_buy.py`)

## [4.0.0] – 2027-01-02

### Lisätty – Elävä solmu yleisnäkymässä
- **Yksi vilkaisu kertoo, mitä on käynnissä:** jokainen käynnissä oleva peli on valopiste, joka kulkee teräslankoja pitkin, oranssi tunneille ja sininen saavutuksille. Vihreä piste on matkalla, kun ilmaispaketteja lisätään. Kun jotain on käynnissä, solmu itse keinuu tilassa; kun mitään ei ole, se seisoo paikallaan kylmänä teräksenä eikä käytä laskentatehoa.
- **Uutuudet valona:** jokainen uusi saavutus lähettää sinisen valorenkaan koko solmun läpi, jokainen uusi ilmaispaketti vihreän.
- **Sinä valitset:** asetusten kohdassa ”Teema” solmu voi liikkua, pysyä paikallaan tai olla pois päältä. Pienessä ikkunassa se siirtyy ruutuun ”Käynnissä nyt”, joten luettelo ei menetä yhtään riviä.
- **Testit:** +20 (`tests/test_qt_knot.py`)

## [3.9.9] – 2027-01-02

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

## [3.9.8] – 2027-01-02

### Korjattu – Osta puuttuvat kortit: tietokone lukee kaikkien sarjojen hinnat
- **Kaikkien, ei vain kymmenen ensimmäisen:** tietokone lukee nyt vähitellen kaikkien sopivien sarjojen hinnat, oli puhelin auki tai ei. Se kysyy Steamilta riittävän hitaasti, joten pitkä luettelo kestää muutaman tunnin. Uudelleenkäynnistyksen jälkeen se jatkaa siitä, mihin jäi.
- **Vanha hinta pysyy näkyvissä päivämäärän kanssa:** aiemmin se katosi kuuden tunnin jälkeen ja oli taas ”hinta ei tiedossa”. Ostoskoria ei edelleenkään koskaan täytetä vanhojen hintojen mukaan, vaan tietokone kysyy ensin Steamilta uudelleen.
- **Näet, kuinka pitkällä ollaan:** tietokone ja puhelin näyttävät esimerkiksi ”120/507” ja kertovat, miksi jokin hinta vielä puuttuu.
- **Testit:** +24 (`tests/test_card_round.py`, `tests/test_qt_card_buy.py`)

## [3.9.7] – 2027-01-02

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

## [3.9.6] – 2027-01-02

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

## [3.9.5] – 2027-01-01

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

## [3.9.4] – 2027-01-01

### Korjattu – Ikkuna pysyy ulottuvilla, kun näyttöjä sammutetaan ja käynnistetään
- **Takaisin paikallaan:** kun näyttöjä sammutetaan tai käynnistetään, Windows heittelee ikkunaa. Noin kolme sekuntia sen jälkeen, kun tilanne on rauhoittunut, ohjelma palauttaa sen siihen, missä se oli, samalle näytölle.
- **Otsikkorivi pysyy näytöllä:** jotkin sivut tekivät ikkunasta näyttöä korkeamman, ja se kasvoi ylöspäin, kunnes kukaan ei enää yltänyt otsikkoriviin. Mikään sivu ei voi enää tehdä niin.
- **Pohjassa pidetty F11 lasketaan kerran:** aiemmin se vaihtoi jopa 31 kertaa sekunnissa koko näytön ja ikkunan välillä, ja tehtäväpalkki välkkyi mukana.
- **Testit:** +12 (`tests/test_in_reach.py`)

## [3.9.3] – 2027-01-01

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

## [3.9.2] – 2027-01-01

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

## [3.9.1] – 2027-01-01

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

## [3.9.0] – 2027-01-01

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

## [3.8.9] – 2027-01-01

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

## [3.8.8] – 2027-01-01

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

## [3.8.7] – 2027-01-01

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

## [3.8.6] – 2027-01-01

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

## [3.8.5] – 2027-01-01

### Lisätty – Kaksitoista pikkuasiaa vanhasta ikkunasta on palannut
- **Se kysyy, ennen kuin sattuu:** ”Tyhjennä kirjautumisprofiili” kysyy nyt ensin. Ja jos poistat Steam-luettelon, kysymys kertoo etukäteen, että sen lataaminen uudelleen kestää noin puoli tuntia.
- **Se avaa suunsa:** jos asetuksia ei voi tallentaa, viesti pysyy näkyvissä, kunnes se onnistuu, ja ohjelma yrittää uudelleen minuutin välein. Loki kertoo nyt, milloin ajo siirtyy valmiustilaan ja miksi käynnistys odottaa vielä hintoja tai läpipeluuaikoja.
- **Ilmaispaketit:** poista ”Käytä Steam-kaupan hakua” käytöstä kohdassa ”Lajit”, niin vain liittämäsi SteamDB-lista käydään läpi. Luettelon alta näet, mitkä rivit ovat näytöllä.
- **Selityksiä ja yksi näppäin:** vihjeet ovat palanneet käynnistyspainikkeisiin, varmuuskopioihin, Kauppahakuun ja ilmaisinalueen kuvakkeen päälle. Delete-näppäin ottaa pelin pois soittolistalta, ja loki kirjaa taas useampia muutoksia.
- **Testit:** +14 (`tests/test_qt_back_from_tk.py`, `tests/test_qt_playlists.py`)

## [3.8.4] – 2027-01-01

### Lisätty – Sinä päätät, montako satunnaista pakettia tarkistetaan kieltäytymisen jälkeen
- **Satunnaisia paketteja tarkistettavaksi kieltäytymisen jälkeen:** kieltäytymisen jälkeen ratkaisee 1, 2, 3, 5 tai 10 satunnaista pakettia, tai niin monta kuin tarvitaan, kunnes yksi toimii. Alussa arvo on 2. Löydät sen kohdasta Asetukset › Ilmaispaketit.
- **Yksi kytkin kolmen sijaan:** ”Kunnes yksi toimii” jatkaa yrittämistä myös tauon aikana, yhä pidemmin 1–10 minuutin välein ja aina toisella paketilla. Se korvaa vanhan odotusajan testin, sen aikavälin ja automaattisen ohituksen epäonnistumisten jälkeen.
- **Testit:** +5 (`tests/test_random_checks.py`)

## [3.8.3] – 2027-01-01

### Korjattu – Yksi hylätty paketti ei enää pysäytä kaikkia muita ilmaispaketteja
- **Jono liikkuu taas:** kun Steam kieltäytyi paketista, ohjelma kysyi syytä toisen kerran, päätyi kirjautumissivulle ja piti sitä Steamin aktivointirajana. Nyt Steamin ensimmäinen vastaus ratkaisee. Kieltäytymisen jälkeen kaksi satunnaista pakettia päättää: jos yksi menee läpi, vain hylätty paketti jätetään pois; jos ei, ohjelma pitää tauon. Jokainen tarkistus arpoo eri paketit.
- **Steamin omat sanat ovat palanneet:** paketti näyttää, mitä Steam todella sanoi. Jos perustuote puuttuu, paketti siirtyy heti kohtaan ”Ohitettu” ilman taukoa.
- **Testit:** +12 (`tests/test_claim_dead_package.py`)

## [3.8.2] – 2027-01-01

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

## [3.8.1] – 2027-01-01

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

## [3.8.0] – 2027-01-01

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

## [3.7.9] – 2027-01-01

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

## [3.7.8] – 2027-01-01

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

## [3.7.7] – 2026-12-31

### Korjattu – Koko näytöstä on näkyvä tie ulos, eikä toinen käynnistys avaa toista ohjelmaa
- **Ovi, jossa on kahva:** F11:n jälkeen suurennuspainike vaihtoi vain koko näytön ja suurennetun välillä. Nyt otsikkorivillä lukee ”Poistu koko näytöstä”. Myös Esc, kaksoisnapsautus, suurennuspainike ja otsikkorivin vetäminen vievät ulos, takaisin aiempaan kokoon.
- **Yksi riittää:** jos ohjelma on jo käynnissä, toinen käynnistys tuo sen ikkunan eteen eikä avaa toista ohjelmaa, joka käynnistäisi samat pelit vielä kerran. Jos se on juuri sulkeutumassa, uusi odottaa. Loki kertoo nyt, kuka sen käynnisti ja miten ikkuna muuttuu.
- **Ei enää kutistumista:** suurennettuna suljettu ikkuna menetti noin 16 pikseliä jokaisella käynnistyksellä. Nyt se pitää kokonsa.
- **Testit:** +19 (`tests/test_full_screen.py`, `tests/test_one_window.py`, `tests/test_qt_background.py`)

## [3.7.6] – 2026-12-31

### Muutettu – Jokainen luettelo täyttää ikkunan, minkä kokoinen se onkin
- **Ei enää hukkatilaa:** jokainen suuri luettelo ulottuu nyt alareunaan asti, Peliajassa, Saavutuksissa, Ilmaispaketeissa ja kaikilla muilla sivuilla, jokaisessa ikkunakoossa. Tähän asti täysin sivu määräsi muiden korkeuden, ja niiden alla oli kesantoa.
- **Zoomaus pysyy sisällä:** suurempi tai pienempi muuttaa vain rivejä, tekstiä ja kuvia. Luettelon kehys ei liiku. Rivejä ei vieläkään koskaan leikata kahtia.
- **Kolme valintaa vähemmän:** sama korkeus, mitkä luettelot jakavat sen ja kiinteä rivimäärä ovat poissa. Vanhat arvot asetuksissasi eivät enää tee mitään.
- **Testit:** +2, −4 (`tests/test_list_size.py`)

## [3.7.5] – 2026-12-31

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +9 (`tests/test_card_farming.py`, `tests/test_card_buy.py`, `tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.7.4] – 2026-12-31

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +2 (`tests/test_readme_badges.py`, `tests/test_roadmap.py`)

## [3.7.3] – 2026-12-31

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +6 (`tests/test_phone_login.py`, `tests/test_login_pause.py`, `tests/test_steam_login.py`)

## [3.7.2] – 2026-12-31

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +4 (`tests/test_eta_text.py`, `tests/test_qt_tools.py`)

## [3.7.1] – 2026-12-31

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +11 (`tests/test_remote_live.py`)

## [3.6.8] – 2026-12-31

### Korjattu – Hiljaiset päivitykset säilyttävät työpöydän pikakuvakkeen, ja epäonnistunut asennus kertoo sen
- **Työpöytäsi pysyy ennallaan:** kun Windows-asennusohjelma on käynnissä ilman ikkunaa, esimerkiksi komentosarjasta tai paketinhallinnasta, päivitys ei enää poista työpöydän pikakuvaketta. Itse poistamasi ei myöskään palaa. Ohjelman sisältä tehdyissä päivityksissä tätä vikaa ei koskaan ollut.
- **Epäonnistumista sanotaan epäonnistumiseksi:** jos asennus ei onnistu, ikkunaton Windows-asennusohjelma päättyy nyt virhekoodiin eikä ilmoita onnistumista. Linuxin asennusikkuna tekee samoin.

- **Testit:** +4 (`tests/test_combo_installer.py`, `tests/test_desktop_setups.py`)

## [3.6.7] – 2026-12-31

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +31 (`tests/test_game_night.py`, `tests/test_qt_night.py`)

## [3.6.6] – 2026-12-30

### Lisätty – Kirjasinnoppa: uusi kirjasin muutaman minuutin, tunnin, päivän, viikon tai kuukauden välein
- **Yllätys aikataulun mukaan:** kun kohdan ”Kirjasimet” valinta ”Vaihda kirjasinta satunnaisesti” on käytössä, ikkuna arpoo uuden kirjasimen 20 minuutin välein, 3 päivän välein tai kerran kuussa, miten haluat. Se on pois käytöstä, kunnes otat sen käyttöön.
- **Sinun sääntösi:** valitse, mitkä kirjasimet ovat mukana (sisältyvät, suosikit, tämän tietokoneen vai kaikki), mitkä lajit ja vaihtuuko kaikki, vain otsikot vai jokainen osa erikseen. Yksikään kirjasin ei tule toista kertaa, ennen kuin kaikki ovat olleet vuorossa.
- **Aina tie takaisin:** ”Palauta oma kirjasimeni” huomautuksessa, ilmaisinalueen valikossa tai Ctrl+Shift+F tuo oman kirjasimesi takaisin heti. Nämä painikkeet kirjoitetaan aina tavallisella kirjasimella, vaikka noppa olisi valinnut hieroglyfit.
- **Se ei ole tiellä:** mukana ovat vain kirjasimet, jotka osaavat kirjoittaa kieltäsi, internetistä ei ladata mitään, ja vaihto odottaa, kun kirjoitat, vierität tai vastaat kysymykseen. Idlaus ei huomaa siitä mitään.
- **Kokeile kirjasimia omalla tekstilläsi:** kohdassa ”Kirjasimet” testitekstisi voi näkyä luettelon jokaisella rivillä (”Myös listassa”), mukana valmiita näytteitä kirjaimille ja kaksoisolennoille, kuten 0 ja O. Merkitse parhaat tähdellä.
- **Omat sivut:** asetusten lopussa ovat nyt ”Kirjasimet” ja sen alla ”Kielet”. Kielet haetaan ja poistetaan suoraan siellä, ilman toista ikkunaa, ja murteet saavat oman luettelonsa.

- **Testit:** +44 (`tests/test_font_shuffle.py`, `tests/test_qt_font_dice.py`, `tests/test_qt_languages.py`)

## [3.6.5] – 2026-12-30

### Lisätty – Kielet ja kirjasimet asuvat vain kansioissaan
- **Pudota se sisään, ja se on siellä:** pane kielitiedosto kansioon `languages` tai kirjasin kansioon `fonts`, niin voit valita sen seuraavan käynnistyksen jälkeen. Poista se, ja se on poissa. Mitään muuta ei tarvitse muuttaa.
- **Puuttuminen ei ole draama:** rikkinäinen tai puuttuva ohitetaan sanomatta sanaakaan, vain loki tekee merkinnän. Jos valittu kieli puuttuu, ohjelma puhuu englantia, muuten mitä tahansa löytämäänsä kieltä; jos kirjasin puuttuu, se ottaa tavallisen. Se käynnistyy jopa molempien kansioiden ollessa tyhjiä.
- **Jokainen tiedosto puhuu puolestaan:** kielitiedosto kertoo itse nimensä, kirjoitussuuntansa ja lukumuotonsa. Keskitetty luettelo on poissa, joten yksi tiedosto ei voi kampata muita.
- **Omat tiedostosi säilyvät:** asennusohjelma, päivitykset ja hakeminen jättävät ne rauhaan. Jos muutit ohjelman kielitiedostoa, versiosi säilytetään datakansiossa, ennen kuin päivitys korvaa sen.
- **Suoraan kansioon:** kohdassa ”Hallitse kieliä” on uusi painike ”Avaa kansio”. Kielet ovat nyt aakkosjärjestyksessä, englanti ensimmäisenä.

- **Testit:** +19 (`tests/test_fonts.py`, `tests/test_language_store.py`, `tests/test_portable_builds.py`, `tests/test_qt_languages.py`)

## [3.6.4] – 2026-12-30

### Lisätty – Selainlaajennus: markkina-arvot Steamin sivuilla
- **Minkä arvoisia asiat ovat:** markkinahaussa ja tavaraluettelossasi jokaisen esineen pieni kyltti näyttää, mitä saisit siitä maksujen jälkeen ja montako sinulla on. Arvot tulevat siitä, mitä ohjelma jo tietää, joten täysi sivu ei maksa Steamille yhtäkään kysymystä. ”≈” merkitsee karkeaa arvoa koko kauppapaikan luettelosta.
- **Esine, jonka sivu on auki:** hinta, mitä saat maksujen jälkeen, montako omistat, muutos 30 päivässä ja vuodessa, viime vuoden vaihteluväli ja viimeisten 24 tunnin myynnit.
- **Tavaraluettelosi:** tavaraluettelosivu näyttää, montako esinettä sinulla on ja mitä ne tuottavat maksujen jälkeen.
- **Merkit:** merkin sivulla yksi napsautus hakee, mitä seuraavan tason ja korkeimman tason puuttuvat kortit maksavat. Viereinen painike avaa Steamin oman ostosivun näillä korteilla.
- **Vain katselee:** laajennus ei koskaan osta, myy tai vahvista mitään, sen teet Steamissä. Jokaisen osan voi poistaa käytöstä, ja valitset, minkä summan kyltit näyttävät ja mistä summasta alkaen ne ilmestyvät.

- **Testit:** +14 (`tests/test_market_lookup.py`, `tests/test_browser_link.py`)

## [3.6.3] – 2026-12-30

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +11 (`tests/test_qt_rtl.py`, `tests/test_language_complete.py`, `tests/test_combo_installer.py`, `tests/test_desktop_setups.py`, `tests/test_roadmap.py`)

## [3.6.2] – 2026-12-30

### Korjattu – Kielet säilyvät, irrotetut modit eivät katoa, ohjelmat käynnistyvät luotettavasti
- **Rikkinäinen kielitiedosto väistyy:** ohjelma ottaa silloin seuraavan hyvän eikä näytä aukkoja. Yksi epäonnistunut lataus ei enää viivytä muita, virheestä ilmoitetaan kerran eikä yhä uudelleen, eikä näytöllä olevan kielen poistaminen enää kaada ikkunaa.
- **”Ohjelmat peleillesi” ei jumitu:** yksi ohjelma, joka ei käynnisty, ei enää pysäytä muita, ja juuri sulkeutuva käynnistyy uudelleen seuraavalle pelille. Tyhjennetty historia pysyy tyhjennettynä. Linuxissa käynnistyvät myös pikakuvakkeet ja yksinkertaiset komentosarjat.
- **Irrotettu levy ei ole katoaminen:** ”Workshop-modit” ei enää ilmoita modejasi kadonneiksi vain siksi, että levy puuttuu. Yksi modi, joka ei mahdu tai jota ei voi lukea, ei enää lopeta muiden kopiointia.
- **”Kirjasimet” ei unohda mitään:** kirjasimet, joiden nimessä on heittomerkki, toimivat, irrotetulla levyllä oleva kirjasin pysyy valittuna, eikä täysi levy enää vie ladattujen kirjasimien luetteloa.
- **Käytössä oleva tiedosto on vain käytössä:** jos ”Häpeäpino”, ”Pelipäiväkirja”, ”Steamin lataukset” tai pelihistoria ei hetkeen voi lukea tiedostoaan, ne eivät enää pane vanhempaa varmuuskopiota sen tilalle. Windowsissa ikkuna odottaa harvemmin, kun jotakin tallennetaan.

- **Testit:** +35 (`tests/test_companions.py`, `tests/test_diary.py`, `tests/test_downloads.py`, `tests/test_fonts.py`, `tests/test_language_store.py`, `tests/test_mods.py`, `tests/test_pile.py`, `tests/test_play_history.py`, `tests/test_qt_companions.py`, `tests/test_qt_fonts.py`, `tests/test_window_never_queues.py`)

## [3.6.1] – 2026-12-30

### Lisätty – Valitse kirjasimesi: 60 mukana, yli 1 800 lisää tarvittaessa
- **Jokaiselle osalle oma kirjasin:** kohdassa ”Ilme” → ”Kirjasimet” valitset, millä teksti, otsikot, luettelot ja koodi kirjoitetaan. Ikkuna muuttuu heti, ja yksi napsautus tuo tavallisen kirjasimen takaisin.
- **Luettelo, joka selviää tuhansista:** jokainen nimi on kirjoitettu omalla kirjasimellaan jo ennen kuin lataat sen. Hae ja suodata lajin, alkuperän ja kirjoitusjärjestelmän mukaan ja kokeile omaa lausettasi missä koossa tahansa.
- **Lataa vain, mistä pidät:** ohjelman mukana tulee 60 kirjasinperhettä. Yli 1 800 ilmaista Google Fontsista voi ladata yksitellen painikkeella ”Lataa”, aina tarkistettuina ja lisensseineen.
- **Oma kokoelmasi:** kohdassa ”Omat kansiot” näytät ohjelmalle kirjasinkansiosi. Ne vain luetaan, mitään niissä ei muuteta eikä kopioida.
- **Ei tyhjiä ruutuja:** mitä kirjasin ei osaa kirjoittaa, esimerkiksi arabiaa, hindiä tai japania, kirjoitetaan toisella sopivalla. 19 kirjoitusjärjestelmälle mukana tulee pieniä Noto-kirjasimia siltä varalta, ettei järjestelmässäsi ole yhtään.

- **Testit:** +27 (`tests/test_fonts.py`, `tests/test_qt_fonts.py`)

## [3.6.0] – 2026-12-30

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +27 (`tests/test_language_store.py`, `tests/test_qt_languages.py`, `tests/test_desktop_setups.py`, `tests/test_combo_installer.py`)

## [3.5.9] – 2026-12-30

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +57 (`tests/test_mods.py`, `tests/test_qt_mods.py`)

## [3.5.8] – 2026-12-30

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +55 (`tests/test_companions.py`, `tests/test_qt_companions.py`)

## [3.5.7] – 2026-12-30

### Korjattu – Muistiinpanoja ei koskaan ylikirjoiteta, eikä yksikään käynnistinohjelma menetä pelejään
- **Kukaan ei ylikirjoita muistiinpanoasi:** ennen kuin ”Pelimuistiinpanot” tallentaa, se katsoo, mitä tiedostossa sillä hetkellä on. Jos toinen tietokone tai puhelimesi on muuttanut muistiinpanoa sillä välin, ohjelma kertoo sen ja tekstisi jää ikkunaan.
- **Suljettu tarkoittaa tallennettua:** muistiinpanon ikkuna sulkeutuu vasta, kun muistiinpano on todella tallennettu. Hetken käytössä oleva tiedosto tai toinen Steam-tili ei enää vie tekstiäsi, eikä se koskaan päädy väärälle tilille.
- **Muistutukset laskevat oikein:** lepotila ja muutettu kello eivät enää sotke peliaikaa, ja uudelleen kirjoittamasi muistiinpano näytetään taas.
- **Yksi rikkinäinen tiedosto ei pysäytä ketään:** jos käynnistinohjelmalla on tiedosto, jota ei voi lukea, ”Pelit muista kaupoista” näyttää silti kaiken sen muista tiedostoista ja pitää loput viime kerrasta. Tähän asti kaikki kyseisen käynnistinohjelman pelit saattoivat puuttua.
- **Vain uutinen on uutinen:** ensimmäistä kertaa luettava käynnistinohjelma, toinen vertailutapa tai toinen tietokone samalla kansiolla ei enää tuo viestejä peleistä, jotka sinulla on ollut vuosia.
- **Piilotettu pysyy piilossa:** piilotettu peli ei enää ilmesty kohtaan ”Pelit muista kaupoista”, kun se tulee vain perhekirjastosta tai kirjastosi latautuu vielä. Tunnit näytetään desimaalin kanssa, joten puoli tuntia ei ole enää ”0 h”.

- **Testit:** +24 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`, `tests/test_remote_relay.py`, `tests/test_other_shops.py`)

## [3.5.6] – 2026-12-30

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +30 (`tests/test_other_shops.py`, `tests/test_qt_shops.py`)

## [3.5.5] – 2026-12-30

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +34 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`)

## [3.5.4] – 2026-12-30

### Korjattu – Steam Cloud kopioidaan todella, ja pelaajamäärät tietävät, mikä on tavallista
- **Kopiot tulevat todella itsestään:** se, joka avasi kohdan ”Pelitallennukset Steam Cloudissa” muutaman päivän välein, siirsi automaattista kopiointia yhä eteenpäin. Ja virheen, pysäytyksen tai ohjelman lopetuksen jälkeen se jatkuu nyt muutaman tunnin kuluttua tai seuraavalla käynnistyksellä, ei vasta päiviä myöhemmin.
- **Yksi rikkinäinen sivu ei pysäytä ketään:** jos Steam ei voi näyttää yhden pelin tiedostoja, kaikki muut kopioidaan silti. Ja jos Steam rakentaa sivunsa uudelleen, ohjelma ei enää väitä, että sillä on täydellinen kopio.
- **Kaksi tiliä, kaksi kansiota:** jos kaksi saman tietokoneen tiliä omistaa saman pelin, kumpikin saa oman kansionsa. Tähän asti toinen saattoi työntää toisen pelitallennukset pois vanhemmista versioista.
- **Oudot nimet, syvät kansiot:** tiedostot, joiden osoitteessa on ääkkösiä tai välilyöntejä, tulevat perille, samoin hyvin pitkät polut Windowsissa.
- **Ei loputonta odotusta:** verkkolevy, joka ei koskaan vastaa, ei enää pidä tietokonetta päällä. Ja peli, jonka avaat Steamiltä vielä kysyttäessä, näyttää nyt tiedostonsa tyhjän luettelon sijaan.
- **”Pelaajamäärät” oppii, vaikka se katsoisi harvoin:** kun se katsoi viiden päivän välein tai harvemmin, tavallinen määrä ei koskaan selvinnyt. Pelit ilman vastausta eivät enää viivytä kaikkia muita, ja nollasta heräävä peli on ylimpänä.
- **Pois tarkoittaa pois:** jos poistat kohdan ”Pelaajamäärät” käytöstä kesken katsomisen, se päättyy heti. Suuret kirjastot eivät enää pysäytä ikkunaa tallennettaessa, eikä mitään katoa, kun lopetat.

- **Testit:** +24 (`tests/test_players.py`, `tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.3] – 2026-12-30

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +47 (`tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.2] – 2026-12-30

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +38 (`tests/test_players.py`, `tests/test_qt_players.py`)

## [3.5.1] – 2026-12-30

### Korjattu – Käynnistysasetukset pysyvät ehjinä, salasanat piilossa, eikä yksikään DLC jää pois
- **Salasanat pysyvät tietokoneella:** ”Käynnistysasetukset” piilottaa ne nyt puhelimelta myös silloin, kun ne ovat yksinkertaisissa lainausmerkeissä, puolipisteen jälkeen tai verkko-osoitteen sisällä.
- **Lisääminen lisää vain puuttuvan:** malli, jossa on `-novid -nojoy`, ei enää pane `-novid`-valintaa sinne kahdesti. Muuttujat, kuten `PROTON_LOG=1`, pysyvät aivan edessä, muuten peli ei olisi käynnistynyt.
- **Mitään ei poisteta vahingossa:** jos muokkaat useaa peliä, joilla on eri käynnistysasetukset, ja painat OK tyhjällä rivillä, ne kaikki pysyvät ennallaan. Jonkin poistaminen ei enää koske pelejä, joilla sitä ei koskaan ollut.
- **Heti valmis:** käynnistysasetukset avautuvat myös ennen kuin kirjastosi on ladattu. Se, mitä muutat itse Steamissä, huomataan silloinkin, kun toinen muutos odottaa vielä.
- **”Peliesi DLC:t” palvelimella:** ilman ikkunaa sivu sanoi aina, ettei Steamiin ole yhteyttä. Nyt se näyttää DLC:si sielläkin.
- **Jokainen DLC lasketaan:** yli 500 DLC:n pelit katkesivat kesken, Train Simulatorilla niitä on lähes 900. Eikä ikkuna enää seiso sekunteja paikallaan tuhansien alennusten kanssa.
- **Ei väärää hälytystä:** jos vaihdat kaupan maata, jokaista DLC:tä ei enää ilmoiteta uutena alennuksena. Kesken katsomisen muuttamasi valinta ei enää unohdu.

- **Testit:** +13 (`tests/test_addons.py`, `tests/test_gone.py`, `tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.5.0] – 2026-12-30

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +40 (`tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.4.9] – 2026-12-30

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +34 (`tests/test_addons.py`, `tests/test_qt_addons.py`)

## [3.4.8] – 2026-12-30

### Korjattu – Idlaus palaa aina latauksen jälkeen, ja ”Pysäytä kaikki” tavoittaa jokaisen kysymyksen Steamille
- **Väistyminen päättyy aina:** jos Steam-kansio lakkasi vastaamasta, esimerkiksi sammutettu verkkolevy, idlaus saattoi jäädä tauolle lopullisesti. Nyt asettamasi pisin aika pätee aina.
- **”Steamin lataukset” huomaa enemmän:** pieni päivitys, joka alkoi ja päättyi kahden katsomisen välissä, näkyy nyt luettelossa. Ohittamasi pelit lasketaan silti, kun ohjelma tarkistaa, onko Steam kiireinen, eikä taaksepäin siirretty kello enää sekoita nopeutta.
- **Valinnat vaikuttavat heti:** tarkkailun poistaminen käytöstä lopettaa myös väistymisen eikä enää pidä tietokonetta hereillä. Luettelon säilytysaika pätee heti, ja ”Katso nyt” näyttää tuloksensa myös tarkkailun ollessa pois käytöstä.
- **”Pysäytä kaikki” tavoittaa kaiken:** se pysäyttää nyt myös kohdan ”Ei enää myynnissä” kysymykset. Toisen valinnan muuttaminen ei enää aloita Steam-tasosi kysymyksiä uudelleen. Kun vaihdat tiliä tai olet ilman verkkoa, kauppa jätetään rauhaan.
- **”Ei enää myynnissä” kysyy vähemmän:** jos kauppa jättää pelin pois vastauksestaan, sitä kysytään uudelleen aikaisintaan tunnin kuluttua eikä 30 sekunnin välein. Kauppaa, joka tuntee vain muutaman pelisi, ei enää luulla vaihtuneeksi.
- **Merkinnät säilyvät:** jos peli puuttuu kirjastostasi hetken, päivä, jona se katosi kaupasta, säilyy 90 päivää.

- **Testit:** +18 (`tests/test_downloads.py`, `tests/test_gone.py`, `tests/test_steam_level.py`, `tests/test_qt_stop_all.py`)

## [3.4.7] – 2026-12-30

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +27 (`tests/test_gone.py`, `tests/test_qt_gone.py`)

## [3.4.6] – 2026-12-30

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +50 (`tests/test_downloads.py`, `tests/test_qt_downloads.py`)

## [3.4.5] – 2026-12-30

### Korjattu – ”Palkintokaappi” täyttyy ilman saavutustilaa, ja ”Häpeäpino” tuntee todellisen tahtisi
- **”Palkintokaappi” ei enää jää tyhjäksi:** se tunsi vain pelit, joiden saavutukset saavutustila oli laskenut aiemmin. Nyt se kysyy jokaisesta pelistä, ja äskettäin pelaamistasi peleistä kysytään uudelleen joka katsomiskerralla.
- **Ensimmäinenkin lasketaan:** pelin ensimmäinen saavutus ja kaikki juuri aloittamassasi pelissä näkyy nyt uusimpien joukossa ja viesteissä. Ennen niin kävi vain peleissä, joissa jo oli sellainen.
- **Vähemmän vääriä hälytyksiä:** yksittäinen peli, josta Steam ei sano mitään, ei enää saa profiiliasi näyttämään yksityiseltä. Tyhjä kirjasto ei enää tyhjennä kaappia, eikä peli, jolla on viisikymmentä 0,0 %:n saavutusta, enää piilota muita saavutuksiaan.
- **”Pysäytä kaikki” pysyy voimassa:** valinnan muuttaminen ei enää aloita kysymyksiä Steamille uudelleen. Ennen pysäytystä luettu ilmoitetaan silti.
- **”Häpeäpino” pitää tilit erillään:** jos vaihdat SteamID:n luettelon lukemisen aikana, yhden tilin tunnit eivät enää päädy toisen merkintöihin.
- **Todenmukaisempi tahti:** Steam Deckillä tai toisella tietokoneella pelaamasi lasketaan nyt ”Häpeäpinoon”. Uudet mukaan otetut pelit saavat läpipeluuaikansa heti, eikä luettelon lukemisen aikana kirjoittamasi aika enää katoa.

- **Testit:** +20 (`tests/test_trophies.py`, `tests/test_pile.py`)

## [3.4.4] – 2026-12-30

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +41 (`tests/test_pile.py`, `tests/test_qt_pile.py`)

## [3.4.3] – 2026-12-30

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +28 (`tests/test_trophies.py`, `tests/test_qt_trophies.py`)

## [3.4.2] – 2026-12-30

### Korjattu – ”Vapauta tilaa” ja ”Pelipäiväkirja” sanovat samaa, eikä mitään lähde ilman kysymystä
- **Samat todelliset tunnit kaikkialla:** ”Vapauta tilaa”, ”Pelipäiväkirja” ja ”Mitä pelaan tänään?” vähentävät idlauksen nyt samalla tavalla. Kirjaston lataamisen jälkeen idlatulla pelillä oli ennen liian vähän todellisia tunteja, tai se näytti juuri pelatulta.
- **Ensin pelattu, myöhemmin idlattu:** Steam säilyttää vain viimeisen päivämäärän. ”Vapauta tilaa” kysyy nyt päiväkirjalta, milloin todella pelasit, joten tällaista peliä ei enää ehdoteta koskemattomana.
- **Aina ensin kysymys:** molemmat asennettujen pelien luettelot kysyvät nyt ennen kuin lähettävät mitään Steamille, vaikka varmuuskopio olisi olemassa. Vajaata pelitallennusten varmuuskopiota ei enää lasketa varmuuskopioksi. Steam kysyy sen jälkeen silti itse.
- **”Pysäytä kaikki” pysyy voimassa:** puhelimessa auki oleva sivu ei enää aloita lukemista heti uudelleen. Yli kymmenen minuuttia vanha luettelo luetaan uudelleen, kun katsot sitä, ja kirjasto, jonka Steam tuntee kahdella nimellä, lasketaan kerran.
- **Päiväkirja** löytää tilisi, vaikka se selviäisi vasta myöhemmin, pudottaa liian vanhat pelikerrat heti pois ja täyttyy itsestään heti, kun kirjasto on ladattu.
- **Puhelimet:** puhelin, joka ei saa nähdä sivua, ei voi enää painaa sen painikkeitakaan. Tämä koskee kohtia ”Vapauta tilaa”, ”Pelipäiväkirja”, pelitallennukset, kuvakaappaukset, Steam-taso, Steam-tarkistus, hinnat ja toivelista.

- **Testit:** +22 (`tests/test_real_hours_v342.py`, `tests/test_room.py`, `tests/test_diary.py`, `tests/test_qt_room.py`, `tests/test_phone_parity.py`)

## [3.4.1] – 2026-12-30

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +38 (`tests/test_diary.py`, `tests/test_qt_diary.py`)

## [3.4.0] – 2026-12-30

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +29 (`tests/test_room.py`, `tests/test_qt_room.py`)

## [3.3.9] – 2026-12-30

### Korjattu – Turvallisemmat kuvakaappausten kopiot ja hellävaraisempi Steam-tarkistus
- **Mitään ei koskaan korvata:** kopio kirjoitetaan paikkansa viereen, verrataan alkuperäiseen ja saa vasta sitten nimensä. Jos toinen ohjelma panee sinne samalla hetkellä samannimisen tiedoston, molemmat jäävät.
- **Yksi huono kuva ei pysäytä mitään:** kuvakaappaus, jota ei voi lukea, tai peli, jonka kansio kieltäytyy tiedostoista, ei enää viivytä muiden pelien kuvia. Täysi levy nimetään nyt syyksi.
- **Kansio:** ”Kopioi puuttuvat uudelleen” varmistaa ensin, että kansio on tavoitettavissa, ennen kuin se unohtaa mitään. Steamin oman kansion sisällä oleva kansio tunnistetaan myös silloin, kun se kulkee toisella nimellä, esimerkiksi linkin kautta.
- **Steam-tarkistus kysyy hellävaraisesti:** jokaisen kahden pyynnön välissä on tauko. Jos Steam sanoo, että se on liikaa, kyseinen osoite jätetään rauhaan 15 minuutiksi, vaikka käynnistäisit tarkistuksen käsin.
- **Toinen katsaus** kysyy vain sen, mikä oli epävarmaa, ei kaikkea uudelleen. Puolitiehen pysäytettyä kysymystä ei enää lasketa niin, että ”Steam on muuttanut jotakin”.
- **”Pysäytä kaikki”** pitää Steam-tarkistuksen pysäytettynä, vaikka muuttaisit heti sen jälkeen jotakin sen valinnoista.

- **Testit:** +20 (`tests/test_shot_guard.py`, `tests/test_steam_check.py`)

## [3.3.8] – 2026-12-30

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +32 (`tests/test_shot_guard.py`, `tests/test_qt_shot_guard.py`)

## [3.3.7] – 2026-12-30

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +41 (`tests/test_steam_check.py`, `tests/test_qt_steam_check.py`)

## [3.3.6] – 2026-12-30

### Korjattu – Pelitallennukset, jotka pysyvät turvassa
- **Tarkistetaan ennen kuin se lasketaan:** jokainen valmis varmuuskopio luetaan uudelleen ennen kuin se säilytetään. Tyhjä tai vioittunut ei enää käy varmuuskopiosta, ja tiedostot, joita ei voitu lukea, nimetään.
- **Palautus on kaikki tai ei mitään:** varmuuskopio tarkistetaan ensin, ja pelitallennuksesi korvataan vasta, kun jokainen tiedosto on valmis. Täysi levy ei enää jätä sinua puolikkaan tallennuksen varaan.
- **Siivoaminen:** juuri tehty varmuuskopio jää aina, vajaat varmuuskopiot eivät enää syrjäytä täydellisiä, eivätkä saman tietokoneen kaksi Steam-tiliä enää syrjäytä toistensa varmuuskopioita.
- **Sammuttaminen ja siirtäminen:** tietokone menee lepotilaan tai sammuu vasta, kun juuri pelaamasi peli on varmuuskopioitu, ja niin kauan kuin varmuuskopiokansio on matkalla toiseen paikkaan, uudet varmuuskopiot odottavat.
- **”Pysäytä kaikki”** lopettaa nyt myös käsin käynnistämäsi varmuuskopioinnin, sen pelin jälkeen, jonka kohdalla se on. Pysäytetty Steam-tasosi katsominen ei enää ala uudelleen puolen minuutin kuluttua.
- **Toivehinnat:** ilmaiseksi jaettavista peleistä ilmoitetaan, ennen ensimmäistä hintaa asetettu toive säilyttää arvonsa, ja maan vaihdon jälkeen kuulet tarjouksista taas. Pitkät toivelistat saavat jokaisen pelin alimman hinnan.
- **Steam-taso:** jos Steamin verkkosivulla on kirjautuneena toinen tili, sen kortteja ei enää sekoiteta tasoosi.

- **Testit:** +33 (`tests/test_save_safety.py`, `tests/test_save_guard.py`, `tests/test_wish_prices.py`, `tests/test_steam_level.py`)

## [3.3.5] – 2026-12-30

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +31 (`tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.3.4] – 2026-12-30

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +25 (`tests/test_save_guard.py`, `tests/test_qt_save_guard.py`)

## [3.3.3] – 2026-12-30

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +32 (`tests/test_wish_prices.py`, `tests/test_qt_wish_prices.py`)

## [3.3.2] – 2026-12-29

### Korjattu – Pysäytetty pysyy pysäytettynä
- **Korttivahti:** pelit, jotka pysäytit käsin tai painikkeella ”Pysäytä kaikki”, lepäävät nyt todella, kunnes kortteja tulee lisää. Ennen vahti saattoi käynnistää ne heti uudelleen.
- **”Pysäytä kaikki” ja lopettaminen** päättävät nyt myös menetettyjen 100 %:n tarkistuksen ja maksettujen hintojen lukemisen. Keskeytynyt katsominen otetaan myöhemmin kiinni eikä sitä lasketa tehdyksi, eikä viesti hyvityksen määräajasta enää katoa.
- **Steam-tilin vaihtaminen:** yhden tilin maksetut hinnat ja avoimet kortit eivät enää näy toisessa, ja tilasi kavereille palautetaan ennen Steamin sulkemista.
- **Hyvityssuoja:** jos korttivahti jatkaa tilin vaihdon jälkeen, se jättää edelleen rauhaan pelit, jotka voit palauttaa.
- **Rehellinen viesti:** jos korttivahti jätti pelejä pois, se ei enää sano, että kaikki kortit on kerätty.

- **Testit:** +12 (`tests/test_card_watch.py`, `tests/test_engine_accounts.py`, `tests/test_paid_prices.py`, `tests/test_perfect_games.py`, `tests/test_friend_status.py`, `tests/test_qt_stop_all.py`)

## [3.3.1] – 2026-12-29

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +20 (`tests/test_card_watch.py`, `tests/test_qt_card_watch.py`)

## [3.3.0] – 2026-12-29

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +32 (`tests/test_paid_prices.py`, `tests/test_qt_paid.py`)

## [3.2.9] – 2026-12-29

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +34 (`tests/test_friend_status.py`)

## [3.2.8] – 2026-12-29

### Korjattu – Myynti ei enää katkea kesken
- **Tavaraluettelon myynti:** kun tavaroitasi asetetaan myyntiin, tietokone pysyy päällä, päivitykset odottavat ja lopettaminen kysyy ensin. Ennen kuin vaihdat Steam-tiliä, myynti päätetään kunnolla.
- **Myynnin jäljellä oleva aika:** se seisoo paikallaan, kun myynti on tauolla tai sinun on ensin vahvistettava ilmoituksia. Ennen se jatkoi laskemista.
- **Piilotetut pelit pysyvät poissa viesteistä:** uutiset ja menetetyt 100 % eivät enää nimeä niitä, ja painikkeiden luvut täsmäävät luetteloihin.
- **Kaverien saavutukset:** tuntinsa piilottavat kaverit luetaan taas kokonaan, joten uudet saavutukset tulevat näkyviin. Steamin tyhjää vastausta ei enää lasketa vastaukseksi ”ei saavutuksia”.
- **Uutiset:** vanhan julkaisun voi palauttaa lukemattomaksi, myös tuhansien julkaisujen kanssa.

- **Testit:** +17 (`tests/test_between_versions.py`)

## [3.2.7] – 2026-12-29

### Korjattu – Muutosloki näyttää taas oikeat tekstit
- **Vanhasta 5.x:stä vaihtamisen jälkeen:** muutoslokin ikkuna näytti vanhempien versioiden tekstejä, joilla oli kerran sama numero. Ohjelma huomaa nyt tällaiset jäänteet itse ja lataa oikeat tekstit. Automaattiset päivitykset eivät myöskään enää jää pois käytöstä vanhaksi jääneen merkinnän takia.
- **Vihje ”näytetään englanniksi”** ilmestyy nyt vain versioissa, joissa jotakin todella on englanniksi.
- **Uusi painike ”Poista ja rakenna uudelleen”** versioluettelon alla: se poistaa vain muutoslokin tallennetut tekstit ja lataa ne uudelleen. Asetuksiin ja peliaikoihin ei kosketa, ja ilman internetiä vanhat tekstit säilyvät.
- **Testit:** +51 (`tests/test_card_buy.py`, `tests/test_changelog.py`, `tests/test_qt_card_buy.py`, `tests/test_release_workflow.py`, `tests/test_version_back.py`)

## [3.2.6] – 2026-12-29

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +54 (`tests/test_friend_achievements.py`, `tests/test_qt_friend_achievements.py`, `tests/test_remote_friend_ach.py`)

## [3.2.4] – 2026-12-29

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +26 (`tests/test_game_news.py`, `tests/test_game_news_desk.py`, `tests/test_qt_news.py`)

## [3.2.3] – 2026-12-29

### Lisätty – Selainlaajennus: hinta ja alin hinta kauppasivuilla
- **Hinta ja alin hinta:** sellaisen pelin kauppasivulla, jota et vielä omista, ruutu näyttää tämän päivän hinnan, kaikkien aikojen alimman hinnan päivineen ja niiden eron. Alimmassa hinnassa se muuttuu vihreäksi. Tämä vaatii oman ilmaisen IsThereAnyDeal-avaimesi ohjelman hinta-asetuksissa.
- **Ilman avainta:** ruutu näyttää alimman hinnan, jonka ohjelma on itse nähnyt, ja mistä lähtien se on seurannut. Se ei väitä, että tämä olisi kaikkien aikojen alin.
- **Säädettävissä:** poista se käytöstä ohjelmassa tai laajennuksessa, näytä se myös omistamillesi peleille ja valitse, kuinka lähellä alinta hintaa ruutu muuttuu vihreäksi.
- **Valuutat:** hinnat zlotyissa, frangeissa, Kanadan dollareissa ja monissa muissa tunnistetaan nyt sellaisiksi eikä niitä luulla euroiksi tai Yhdysvaltain dollareiksi.
- **Testit:** +11 (`tests/test_price_lookup.py`, `tests/test_browser_link.py`)

## [3.1.9] – 2026-12-29

### Korjattu – Peliaikasuunnitelmat eivät enää jumitu
- **Lohkot, joissa on ”Kuten soittolista sanoo”:** jos soittolista tavoitteli tuntihintaa tai pelin läpäisyä, lohko odotti ikuisesti eikä mikään käynnistynyt. Nyt se toimii, ja asetukset näyttävät siihen sopivat valinnat.
- **Uusi tavoite pätee jokaiseen peliin:** tuntien nostamisen, suunnitelman vaihtamisen tai nopan uudelleen heittämisen jälkeen jo läpi käydyt pelit jäivät tilaan ”Valmis”. Nyt ne jatkavat uuteen tavoitteeseen asti.
- **Vanhemmat puhelinsovellukset ja komentorivi:** tuntien muuttaminen muuttaa vain tunnit. Ennen se saattoi muuttaa lohkon toisenlaiseksi.
- **Ilman ikkunaa (palvelin):** puhelimesta tuleva suunnitelma, jonka tavoite on hinta, lataa nyt hintansa heti.
- **Takaa-ajolaskin:** Steam-linkit, joissa on ”=”, hyväksytään.

- **Testit:** +7 (`tests/test_plans.py`, `tests/test_remote_settings.py`, `tests/test_chase.py`)

## [3.1.8] – 2026-12-28

### Turvallisuus – Turvallisuuslöydökset tarkistettu ja aukot suljettu
- **Kansiot (Linux):** suhteellinen polku muuttujassa `XDG_CONFIG_HOME` tai `XDG_DATA_HOME` ohitetaan nyt, kuten standardi sanoo. Ennen asetukset ja avain saattoivat päätyä mihin tahansa kansioon, josta ohjelma käynnistettiin.
- **Ulkopuolelta tulevat polut:** järjestelmämuuttujien kansiot, Steam-kansio ja Steam-kirjasto kulkevat nyt yhden yhteisen tarkistuksen läpi, joka hyväksyy vain täydelliset polut. Tietosi pysyvät siellä, missä ovat.
- **Kirjautumisselain (Linux, macOS):** ennen kirjautumista suljetaan vain tämän ohjelman käyntiin jäänyt kirjautumisselain. Ennen se saattoi osua myös toiseen ohjelmaan, jonka komennossa oli samankaltainen polku.
- **AppImage:** komentorivi käynnistää itsensä uudelleen vain oikeasta `.AppImage`-tiedostosta.
- **Steam Deck -liitännäinen:** kaksi ilmoitettua aukkoa koontityökalussa on suljettu. Itse liitännäinen on ennallaan.

- **Testit:** +10 (`tests/test_env_paths.py`)

## [3.1.2] – 2026-12-27

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +35 (`tests/test_friend_hours.py`, `tests/test_qt_friends.py`)

## [3.1.1] – 2026-12-27

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +21 (`tests`)

## [3.0.9] – 2026-12-27

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +17 (`tests/test_power_cost.py`)

## [3.0.8] – 2026-12-27

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +31 (`tests`)

## [3.0.7] – 2026-12-27

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +52 (`tests`)

## [3.0.6] – 2026-12-27

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +5 (`tests/test_count_versions.py`)

## [3.0.5] – 2026-12-27

### Lisätty – Samankokoiset luettelot jokaisessa tilassa ja vain kokonaisia rivejä
- **Yksi koko:** Peliajan, Saavutusten ja Ilmaispakettien luettelot ovat nyt täsmälleen yhtä korkeat, joten mikään ei hypi vaihtaessasi. Halutessasi tämä koskee kaikkia sivuja, joilla on suuri luettelo.
- **Zoomaus, joka napsahtaa kohdalleen:** jokainen askel näyttää täsmälleen yhden rivin enemmän tai vähemmän, ja rivit täyttävät luettelon. Yhtään riviä ei enää leikata alhaalla kahtia, oli ikkuna minkä kokoinen tahansa.
- **Rivi riviltä:** vieritys pysähtyy aina kokonaiseen riviin, nyt myös vierityspalkin vetämisen jälkeen. Myös luettelon loppu on kokonainen rivi.
- **Asetetaan yhdessä paikassa:** *Asetukset → Ilme → Listojen koko ja kokonaiset rivit*. Siellä valitset myös kiinteän rivimäärän kaikille tiloille, rivit zoomausaskelta kohti ja rivit hiiren rullan naksausta kohti.
- **Testit:** +8 (`tests/test_list_size.py`)

## [3.0.4] – 2026-12-27

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +14 (`tests/test_card_farming.py`, `tests/test_engine_extras.py`, `tests/test_qt_free.py`)

## [3.0.3] – 2026-12-27

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +35 (`tests`)

## [3.0.2] – 2026-12-27

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +10 (`tests/test_real_games.py`), +4 (`tests/test_qt_boom.py`)

## [3.0.1] – 2026-12-27

### Muutettu – Sijametsästäjä: sijat ja tunnit yhdessä luettelossa ja lukukortit ylimpänä
- **Yksi luettelo kahden sijaan:** seuraavat sijat ja tuntitavoitteet ovat yhdessä luettelossa tuntien mukaan lajiteltuina. Jokainen rivi näyttää sijan ja tunnit vierekkäin. Tavoitteesta, kuten 20 000 h, näet myös, mille sijalle se vie (≈ = arvio).
- **Helpompi lukea vaakasuunnassa:** joka toinen rivi on varjostettu, ja hiiren alla oleva rivi erottuu. *Asetukset → Sijametsästäjä → Varjosta sijojen ja tavoitteiden listaa* tarjoaa rivit, sarakkeet, molemmat tai ei mitään.
- **Ensin yleiskatsaus:** kortit, joissa ovat nimikkeet, kokonaispeliaika, tilin arvo ja saavutukset, ovat nyt sijametsästäjän yläpuolella. Tämän voi poistaa käytöstä (*Näytä lukukortit sijametsästäjän yläpuolella*).
- **Parempi arvio:** nopea tai hidas nousu ei enää vääristä lähellä 100 parasta olevia sijoja, ja jokainen rivi käyttää luettelon yläpuolella näkyvää tahtia.
- **Testit:** +6 (`tests/test_rank_places.py`, `tests/test_qt_rank.py`)

## [3.0.0] – 2026-12-27

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +11 (`tests`)

## [2.9.8] – 2026-12-27

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +16 (`tests/test_remote_settings.py`), +2 (`tests/test_qt_settings.py`)

## [2.9.7] – 2026-12-27

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +4 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`)

## [2.9.6] – 2026-12-27

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +14 (`tests/test_note_bundle.py`)

## [2.9.5] – 2026-12-26

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +14 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`), +1 (`tests/test_qt_chat.py`)

## [2.9.4] – 2026-12-26

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +1 (`tests/test_phones.py`)

## [2.9.2] – 2026-12-26

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +10 (`tests/test_rank_places.py`), +1 (`tests/test_qt_rank.py`)

## [2.9.1] – 2026-12-26

### Lisätty – Käyttöönottoavustaja: vaihe vaiheelta tärkeimpien asetusten läpi
- **Ensimmäisellä käynnistyksellä** se kysyy yhden kysymyksen kerrallaan, yhdeksässä lyhyessä vaiheessa: kieli, Steam-tili, peliaika, ilme, puhelin, tekoäly, kuvat ja mitä ikkunan sulkeminen tekee. Hyvät ehdotukset on jo valittu tai merkitty sanalla ”suositus”.
- **Mikään ei ole pakollista:** ”Ohita” sulkee sen milloin vain, ja kaiken voi muuttaa myöhemmin asetuksissa. Ohjelmaa jo käyttäviä ei häiritä. Löydät sen milloin vain uudelleen asetusten kohdasta ”Yleiset”.
- **Arabia:** valintojen ympyrät ovat nyt oikealla, eikä niiden teksti enää katkea.
- **Testit:** +27 (`tests/test_setup_guide.py`, `tests/test_qt_setup_guide.py`)

## [2.9.0] – 2026-12-26

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +1 (`tests/test_release_workflow.py`)

## [2.8.9] – 2026-12-26

### Muutettu – Puhelinkaukosäädin: kaikki yhdellä selkeällä sivulla, yhdellä QR-koodilla
- **Kolme vaihetta ylhäältä alas:** ota käyttöön, valitse, missä haluat käyttää puhelinta, liitä se pariksi. Pariksi liitetyt puhelimesi ovat heti alla. Kaikki harvoin tarvittava on kohdassa ”Lisäasetukset”.
- **”Vain kotona” tai ”Kotona ja liikkeellä”:** Cloudflare ei ole enää toinen maailma Wi-Fisi rinnalla, vaan se tulee sen päälle. Kotona kaikki kulkee edelleen Wi-Fin kautta.
- **Yksi QR-koodi kahden sijaan:** sivu näyttää aina sen, joka sopii valintaasi. Valinnalla ”Kotona ja liikkeellä” skannaat sen kerran, sitten puhelin vaihtaa Wi-Fin ja postilaatikon välillä itse.

## [2.8.8] – 2026-12-26

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +2 (`tests/test_phones.py`)

## [2.8.6] – 2026-12-26

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +10 (`tests/test_tripwire.py`)

## [2.8.5] – 2026-12-26

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +24 (`tests/test_net_history.py`)

## [2.8.4] – 2026-12-26

### Muutettu – Sijametsästäjä: yksinkertaiset lähtölaskennat, toinen tavoite ja kokonaisaika päivinä
- **Lähtölaskenta ilman ruutuja:** aika seuraavaan tavoitteeseen on nyt kirjoitettu kuten kokonaispeliaika, yhtenä pelkkänä rivinä: 3 päivää · 21 h · 47 min · 49 s. Koko alue on tiiviimpi.
- **Kaksi tavoitetta yhtä aikaa:** seuraavan tavoitteen vieressä kulkee toinen lähtölaskenta kaukaiseen tavoitteeseen, 100 000 tuntiin, ellet muuta sitä (*Asetukset → Sijametsästäjä → Toinen tavoite sen vieressä, tunteina*, 0 = pois). Kapeassa ikkunassa ne ovat allekkain.
- **Kokonaisaika päivinä:** kokonaispeliajan alla lukee ”= 730,4 päivää yhteensä”. Se on sama aika muunnettuna, ei mitään lisättävää. Halutessasi se jaetaan päiviin, tunteihin, minuutteihin ja sekunteihin tai poistetaan käytöstä (*Muunna kokonaispeliaika sen alla päiviksi*).
- **Testit:** +3 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.8.1] – 2026-12-26

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +34 (`tests/test_release_calendar.py`, `tests/test_release_calendar_window.py`)

## [2.8.0] – 2026-12-26

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +32 (`tests/test_game_dice.py`, `tests/test_qt_dice.py`)

## [2.7.9] – 2026-12-26

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +44 (`tests/test_pc_power.py`)

## [2.7.8] – 2026-12-26

### Lisätty – Selainlaajennus, joka näyttää Steamin sivuilla, kuinka pitkällä peli täällä on
- **Ruutu pelin sivulla:** kaupassa, yhteisössä ja keräilykorttien kohdalla näet tunnit, tavoitteen, saavutukset ja onko peli käynnissä. Yksi napsautus käynnistää tai pysäyttää sen. Jos se on ilmaislistallasi, ruutu kertoo sen.
- **Pieniä merkkejä kuvissa:** haussa, luetteloissa ja etusivulla kirjastosi jokainen peli kantaa tuntejaan. ▶ = käynnissä, ✓ = tavoite saavutettu.
- **Kuvake selaimessa:** se näyttää, montako peliä on käynnissä. Napsauta sitä nähdäksesi ne, pysäyttääksesi yksittäisiä ja käynnistääksesi tai pysäyttääksesi peliajan.
- **Näin saat sen:** Asetukset → Selainlaajennus → ”Ota laajennus käyttöön” näyttää kolme vaihetta. Se toimii Chromessa, Edgessä, Bravessa, Operassa, Vivaldissa ja Firefoxissa. Laajennus ei ole vielä selainten kaupoissa, joten lataat sen kansiosta; ohjelman päivityksen jälkeen se uusii itsensä. Firefox unohtaa sen sulkeutuessaan.
- **Yksityinen:** se puhuu vain saman tietokoneen ohjelmalle, omalla avaimellaan. Se ei näe salasanoja eikä Steam-kirjautumistasi eikä voi avata saavutuksia. Halutessasi se saa vain katsella.
- **Testit:** +27 (`tests/test_browser_link.py`, `tests/test_browser_extension.py`, `tests/test_qt_browser.py`, `tests/test_release_workflow.py`, `tests/test_changelog_shared.py`)

## [2.7.7] – 2026-12-26

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +9 (`tests/test_remote_review.py`)

## [2.7.6] – 2026-12-26

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +5 (`tests/test_rank_digits.py`)

## [2.7.4] – 2026-12-26

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +8 (`tests/test_log_feed.py`, `tests/test_remote_relay.py`)

## [2.7.3] – 2026-12-26

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +1 (`tests/test_remote_server.py`)

## [2.7.2] – 2026-12-26

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +4 (`tests/test_phones.py`)

## [2.7.1] – 2026-12-25

### Korjattu – Asennusohjelma ei enää luovuta jo päättyneen ohjelman takia
- **Jäänteet eivät pysäytä asennusohjelmaa:** joskus Windows pitää päättyneen ohjelman luettelossaan seuraavaan uudelleenkäynnistykseen asti. Asennusohjelma yritti sulkea sen, ei voinut ja pysähtyi muuttamatta mitään. Nyt se huomaa, että ohjelma on päättynyt, ja jatkaa.
- **Epäonnistuminen näyttää epäonnistumiselta:** viimeisellä sivulla on nyt risti, siinä lukee ”Epäonnistui” eikä ”Valmis”, ja se kertoo syyn ja mitä tehdä.
- **Lyhyemmät tiedostonimet:** latausten nimissä ei enää ole ”Python-Tkinter”. Vain kaksi päivitystiedostoa pitää sen, koska vanhemmat versiot etsivät sitä. Julkaisusivu näyttää ne ilman sitä.
- **Uudet asennukset** menevät kansioon ”Steam Idle Automation”. Olemassa olevat pysyvät paikallaan.
- **Testit:** +5 (`tests/test_updater.py`, `tests/test_release_workflow.py`, `installer_ui/test/setup_test.dart`), `packaging/ci_live_setup.ps1`

## [2.7.0] – 2026-12-25

### Korjattu – Yksi merkintä Windowsin tehtäväpalkissa ja Käynnistä-valikossa
- **Ei enää jäänteitä tehtäväpalkin asetuksissa:** merkinnät, kuten ”SteamIdleAutomation.exe.sia-old7”, poistetaan. Ne tulivat vanhan ikkunan päivityksistä. Muiden ohjelmien merkintöihin ei kosketa.
- **Kuvake pysyy päällä:** jos otit sen käyttöön tehtäväpalkin asetuksissa ja Windows unohtaa sen, ohjelma ottaa sen uudelleen käyttöön. Jos poistat sen käytöstä, se pysyy poissa. Uusi asetus: ”Pidä kuvake päällä tehtäväpalkin asetuksissa”.
- **Yksi pikakuvake, nimeltään ”Steam Idle Automation”:** ei enää ”Python/Tkinteriä” Käynnistä-valikossa, työpöydällä ja kohdassa ”Asennetut sovellukset”. Asennetut kopiot nimeävät itsensä uudelleen. Poistat ohjelman kohdasta ”Asennetut sovellukset”.
- **Testit:** +16 (`tests/test_tray_places.py`, `tests/test_start_menu.py`, `tests/test_qt_background.py`, `tests/test_app_names.py`)

## [2.6.9] – 2026-12-25

### Korjattu – Itsetuhotila Macissa
- **Macin muisti on palannut:** punainen varoitus ja loki näyttävät nyt myös Macissa vapaan ja koko muistin sekä suorittimen kuormituksen. Ennen siinä oli vain viiva, eikä raja ”Hätäjarru” koskaan vaikuttanut.
- **Kaatumisen jälkeen:** sovellus huomaa nyt myös Macissa, käynnistettiinkö koko tietokone uudelleen vai kaatuiko vain sovellus.
- **Testit:** +1 (`tests/test_self_destruct.py`)

## [2.6.8] – 2026-12-25

### Lisätty – Steam Replay vuosikatsauksessa
- **Kuudes sivu, ”Steam Replay”:** Vuosikatsaus näyttää nyt myös, mitä Steam itse laski: tunnit, pelit, saavutukset, päivät peräkkäin, tunnit kuukausittain ja pelatuimmat pelit, sen rinnalla, mitä sovellus kirjasi.
- **Mitään ei arvioida:** Steam laskee 1. tammikuuta – 14. joulukuuta kaikilla laitteillasi, sovellus vain sen, minkä se käynnisti tällä tietokoneella. Sivu kertoo sen. Jos Steam ei anna lukuja, se kertoo syyn, ja painike avaa Replayn Steamin omalla sivulla.
- **Huomautus suoraan:** Lukemista testattiin oikeilla julkisilla Replay-katsauksilla. Yksityinen Replay vaatii Steam-kirjautumisesi tai Web API -avaimesi; sitä on tähän mennessä testattu vain simuloidulla Steamillä.
- **Testit:** +17 (`tests/test_steam_replay.py`, `tests/test_qt_review.py`)

## [2.6.7] – 2026-12-25

### Korjattu – Väärät otsikot asetuksissa
- **Oikeat nimet ovat palanneet:** kohdan ”Pariksi liitetyt puhelimet” nimenä oli ”Hintahistoria” ja kohdan ”Steam-kirjautuminen puhelimella” nimenä ”Soittolistat”, kummassakin väärä selitys. Kaksi sovelluksen osaa oli käyttänyt samaa sisäistä nimeä eri teksteille.
- **Ei voi tapahtua uudelleen:** uusi testi löytää kahdesti käytetyt sisäiset nimet.
- **Itsetuhotila:** kun suljet punaisen varoituksen, sen käynnistysavain heitetään heti pois. Tähän asti se säilyi, kunnes ikkuna oli häivytetty.
- **Testit:** +2 (`tests/test_i18n_consistency.py`)

## [2.6.6] – 2026-12-25

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +31 (`tests/test_self_destruct.py`, `tests/test_qt_boom.py`)

## [2.6.5] – 2026-12-25

### Lisätty – Vaihda ylimääräisiä keräilykortteja kaverien kanssa
- **”Korttivaihdot” tavaraluettelossa:** Sovellus vertaa ylimääräisiä korttejasi kaveriesi julkisiin tavaraluetteloihin ja luettelee vaihdot yksi yhteen, aina sama peli ja sama laji. Muita ihmisiä voit lisätä heidän vaihtolinkillään.
- **Se vain katselee:** Sovellus ei koskaan lähetä, hyväksy tai vahvista tarjousta. Se näyttää tarkan luettelon ja avaa Steamin vaihtosivun selaimeesi; kokoat, lähetät ja vahvistat tarjouksen itse. Viesti keskusteluun on valmiina kopioitavaksi.
- **”Vaihda kortteja” asetuksissa:** Mitä kumpikin saa saada, montako kappaletta jää, kiiltokortit, valmiit merkit, hintaraja, ohitettavat pelit ja tauko kahden tavaraluettelon välillä. Kapeassa ikkunassa tavaraluettelo näyttää nyt luettelon katkenneiden välilehtien sijaan.
- **Testit:** +35 (`tests/test_card_swap.py`, `tests/test_qt_card_swap.py`)

## [2.6.4] – 2026-12-25

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +27 (`tests/test_giveaways.py`, `tests/test_giveaways_window.py`)

## [2.6.2] – 2026-12-25

### Korjattu – Harvinainen kaatuminen ikkunan avautuessa tai sulkeutuessa
- **Muisti siivotaan oikeassa paikassa, aina:** Versiosta 2.2.8 lähtien ikkunan ollessa auki muistia siivoaa vain ikkunan piirtävä säie. Käynnistyksen ja sulkemisen aikana toinen säie saattoi vielä tehdä sen ja purkaa ikkunan, joka ei ole sen oma. Nyt sääntö pätee ensimmäisestä ikkunasta aivan loppuun asti.
- **Miksi se on tärkeää päivityksille:** Vanhan version sulkeutuessa se luovuttaa vuoron uudelle. Kaatuminen sillä hetkellä olisi voinut pysäyttää luovutuksen.
- **Testit:** +1 (`tests/test_qt_sweep.py`)

## [2.6.1] – 2026-12-25

### Lisätty – Seurantalista ja hintahälytys Steam-markkinoille
- **”Seurantalista” tavaraluettelossa:** Lisää siihen esineitä oikealla napsautuksella, omasta tavaraluettelostasi tai koko kauppapaikalta, tai kauppapaikan sivun linkillä. Jokaiselle valitset alimman ja ylimmän toivehinnan, nousun tai laskun prosentteina, ajanjakson ja oman tarkistusvälin.
- **Se vain kertoo:** Hälytys ei koskaan osta tai myy mitään ja kysyy Steamiltä ilman kirjautumistasi. Se soi kerran, on taas valmiina, kun hinta on palannut, ja tulee tietokoneelle ja puhelimeen. Hiljaisena aikana se odottaa sen päättymistä.
- **”Hintahälytys” asetuksissa:** Kuinka usein se tarkistaa, mikä hinta ratkaisee, montako tarkistusta peräkkäin tarvitaan, muistutukset, hiljainen aika ja tauko kahden kysymyksen välillä. Kovassa kuormituksessa se hidastaa itse.
- **Testit:** +27 (`tests/test_market_watch.py`)


## [2.6.0] – 2026-12-25

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +35 (`tests/test_outlets.py`, `tests/test_outlets_windows.py`)

## [2.5.9] – 2026-12-25

### Saavutussarjat tavoitteineen
- **Välilehti ”Sarjat”:** Napsauta peliä oikealla → saavutukset → ”Sarjat”. Jokainen päivitys, DLC tai luokka, jonka Steam luettelee sarjana, saa oman rivinsä, jossa on palkki, mitä on vielä jäljellä ja mikä on tavoittamattomissa.
- **Tavoite sarjaa kohti:** 50 %, pelkkä luku tai 0, kun haluat jättää sarjan rauhaan. ”Avaa tavoitteeseen asti” avaa täsmälleen sen verran, oletuksena yleisimmät ensin.
- **Ajo pitää siitä kiinni:** Kun jokainen sarja on tavoitteessaan, peli kuitataan ja sen paikka menee seuraavalle. Uusi tavoite avaa sen taas.
- **Myös käsin:** Puuttuvan DLC:n saavutukset ja arkistoidut on merkitty 🧩, ja ne jätetään pois, kun avaat itse, kuten ajo jo teki.
- **Rehellinen tulos:** Ohjelma katsoo uudelleen tallennuksen jälkeen ja kertoo, montako Steam jätti pois, hylkäsi tai otti takaisin.
- **Testit:** +27 (`tests/test_ach_sets.py`)

## [2.5.8] – 2026-12-25

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +41 (`tests/test_chat.py`, `tests/test_chat_desk.py`, `tests/test_chat_texts.py`, `tests/test_qt_chat.py`)

## [2.5.7] – 2026-12-25

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +23 (`tests/test_phones.py`)

## [2.5.6] – 2026-12-25

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +12 (`tests/test_qt_late_pages.py`)

## [2.5.5] – 2026-12-25

### Lisätty – Muiden kuin Steam-pelien tallennukset, turvallisemmat rekisteritallennukset
- **Muut kuin Steam-pelit:** Välilehti *Pelitallennukset* löytää nyt myös itse Steamiin lisäämiesi pelien ja nimeämissäsi kansioissa olevien pelien tallennukset. Se katsoo ne Ludusavi-tietokannasta (noin 2 700 peliä, joita ei ole Steamissä, sekä ne, jotka ovat olemassa myös muualla).
- **Omat pelit:** Kaikelle, mitä mikään luettelo ei tunne, syötä nimi ja valitse kansiot tai tiedostot. Varmuuskopiointi ja palautus toimivat kuten muissakin peleissä. Kokonaiset levyt ja kansiot, kuten Tiedostot, hylätään.
- **Rekisteritallennukset palautetaan turvallisesti:** Ennen palautusta myös nykyiset rekisteriavaimet varmuuskopioidaan nyt, ja kysymys luettelee avaimet. Vain avaimet, jotka tietokanta liittää tähän peliin, kirjoitetaan; kaikki muu varmuuskopiossa jää pois. Jos yksi varmuuskopion osa on rikki, mitään ei muuteta lainkaan.
- **Ei enää puolikkaita arvoja:** Unity-pelit tallentavat joitakin lukuja epätavallisessa muodossa, jonka varmuuskopiot ennen leikkasivat kahtia. Nyt ne säilyvät tavu tavulta. Uusia valintoja: myös kaikkien käyttäjien avaimet, säilytä uudemmat arvot vai palauta täsmälleen, kokoraja. Protonin kautta Linuxissa käynnissä olevien pelien rekisteritallennuksia ei vielä kateta.
- **Testit:** +28 (`tests/test_other_saves.py`), +3 (`tests/test_qt_saves.py`)


## [2.5.4] – 2026-12-25

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +27 (`tests/test_pace_templates.py`)


## [2.5.3] – 2026-12-25

### Korjattu – Ikkuna seisoi, vaikka vain tausta oli kiireinen
- **Ilmaispaketit:** Sivu luki Steamin pitkää pakettiluetteloa yhä uudelleen itse ikkunassa. Nyt se tapahtuu taustalla ja vain, kun Steam on muuttanut luetteloa.
- **Tavaraluettelo ja tilastot:** Hinnat maksujen jälkeen lasketaan kerran hintaa kohti eikä kerran riviä kohti. Tilastot lasketaan ikkunan rinnalla.
- **Yhtään peliä ei katoa päivityksessä:** Jos Windows tai siivoustyökalu oli tyhjentänyt väliaikaiskansion, yksittäisiä pelejä ei voitu luovuttaa uudelle versiolle. Nyt kansio yksinkertaisesti luodaan uudelleen.
- **Loki nimeää syyllisen:** Jos ikkuna ei vastaa yli 1,5 sekuntiin, loki kirjaa myös, mikä muu ohjelman osa oli kiireinen.
- **Testit:** +1 (`tests/test_free_dlc.py`), +2 (`tests/test_library.py`), +1 (`tests/test_self_update.py`), +2 (`tests/test_window_never_queues.py`)

## [2.5.1] – 2026-12-25

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +22 (`tests/test_net_watch.py`)

## [2.4.9] – 2026-12-25

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +3 (`tests/test_rank_hunter.py`, `tests/test_remote_details.py`), +1 (`tests/test_qt_rank.py`)

## [2.4.8] – 2026-12-25

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +3 (`tests/test_log_feed.py`)

## [2.4.7] – 2026-12-25

### Korjattu – ”19 vielä lataamatta”, vaikka kaikki oli paikalla
- **Laskettu oikein:** Suorasta virrasta tulleet paketit ja ilmaiset DLC:t olivat luettelossa, mutta eivät *ladattujen* luvussa. Siksi sivu pyysi paketteja, joita mikään napsautus ei voinut ladata. Nyt kaikki luettelossa oleva lasketaan, ja jotakin puuttuu vain, kun haku on todella kesken.
- ***Lataa KAIKKI* vastaa:** Kun paketteja lisättiin tai ohjelma odotti Steamiä, sen napsauttaminen ei näyttänyt mitään. Nyt lyhyt viesti kertoo tuloksen.
- **Testit:** +3 (`tests/test_free_engine.py`)

## [2.4.6] – 2026-12-24

### Uutta – Jokainen peli tuo ilmaiset DLC:nsä mukanaan
- **Ensin peli, DLC:t heti perässä:** Joka kerta, kun peli lisätään, ohjelma kysyy Steamiltä, mitkä sen DLC:istä ovat ilmaisia, ja panee ne seuraavaksi jonoon. Peruspeli on siis jo paikalla, eikä niille enää tule ilmoitusta ”vaatii peruspelin”.
- **Jo omistamasi pelit:** Ne käydään läpi taustalla ja uudelleen 14 päivän kuluttua. Löydetyt ovat luettelossa saavutusmäärineen. Kaikki maksullinen pudotetaan pois.
- **Ilmainen, mutta vain Steamin kautta:** Joillakin ilmaisilla DLC:illä ei ole pakettia verkossa, joten vain Steam itse voi lisätä ne. Luettelo säilyttää ne kohdassa *Ohitettu*, oikea napsautus avaa ne Steamissä, ja pyynnöstä ohjelma tekee sen itse.
- **Sinä valitset:** Yhdeksän valintaa uudessa ruudussa *Peliesi ilmaiset DLC:t*: mitkä pelit, mikä menee kärkeen, mitä näytetään, viestit ja kuinka usein katsotaan uudelleen.
- **Testit:** +26 (`tests/test_free_dlc.py`)

## [2.4.5] – 2026-12-24

### Korjattu – Jumissa kohdassa 244/1001: loput kuuluvat DLC:hen
- **Ajo etenee:** Steam ei avaa sellaisen DLC:n saavutuksia, jota tililläsi ei ole, ja silti ohjelma koputti niistä jokaisen ovea. Nyt se kysyy ensin Steamiltä, jättää ne pois, kuittaa pelin, kun kaikki muu on tehty, ja antaa sen paikan seuraavalle. Myös kehittäjän arkistoimat saavutukset jätetään pois.
- **”Puuttuvat DLC:t”:** Saavutusluettelon yläpuolella oleva painike näyttää jokaisen tällaisen DLC:n peleineen, saavutusmäärineen ja hintoineen. Ilmainen avautuu Steamissä yhdellä napsautuksella; ohjelma ei koskaan osta tai lisää mitään itsestään.
- **Palaa itsestään:** Kun DLC on tilillä, 10 minuuttia sen jälkeen, kun avasit sen Steamissä, tai 7 päivän kuluttua peli on taas avoinna. Kaiken tämän voi säätää tai poistaa käytöstä.
- **Ei taukoa hylkäyksen jälkeen:** Jos Steam hylkää saavutuksen, ohjelma ei enää odota ennen seuraavaa.
- **Testit:** +27 (`tests/test_dlc_sets.py`)

## [2.4.4] – 2026-12-24

### Lisätty – Koko kauppapaikan hintahistoria
- **”Koko kauppapaikan hintahistoria” (oletuksena pois käytöstä):** Lataa, mitä kukin noin 460 000 esineestä on maksanut olemassaolonsa ajan: omat esineesi ensin, hitaasti ja ilman kirjautumistasi. Siihen menee suunnilleen kuudesta seitsemään viikkoa käyntiaikaa ja noin puoli gigatavua; ohjelma laskee molemmat ennen aloittamista. Se jatkuu jokaisen uudelleenkäynnistyksen jälkeen, sen voi keskeyttää, ja se odottaa, kun tavaraluettelosi tai kauppapaikan luettelo latautuu. Laajuus, järjestys, ajanjakso, tahti ja koko ovat valittavissa.
- **”Kuinka usein päivitetään”:** Omilla esineilläsi (päivittäin) ja koko kauppapaikalla (7 päivän välein, oli 30) on nyt kummallakin oma välinsä, päivittäisestä vuosittaiseen tai vain käsin. Ennen kuin koko kauppapaikka ladataan joka päivä, ohjelma varoittaa luvuin: noin 14 Gt latausta kuukaudessa.
- **Kerran ladattu, ilmaiseksi jatkettu:** Sen jälkeen jokainen kauppapaikan luettelon päivitys lisää uuden hinnan. Kauppapaikkanäkymässä on 30 päivän sarake, ja kaavio avautuu kysymättä Steamiltä uudelleen.
- **Testit:** +26 (`tests/test_market_history.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.3] – 2026-12-24

### Muutettu – Kaikki välimuistiasetukset yhdessä paikassa
- **Kaikki kohdassa Asetukset → ”Välimuisti ja Steam-luettelo”:** Tavaraluettelon, historian, kauppapaikan hintojen, pelipakettien, ProtonDB:n, läpipeluuajan, saavutusten yleisyyden, perheen, rankinglistojen, pingien ja kuvien valinnat olivat hajallaan muilla sivuilla ja muissa ikkunoissa. Ne ovat muuttaneet tänne aiheittain lajiteltuina; kaikki arvosi pysyvät ennallaan.
- **Nopea löytää:** Ylhäällä olevat painikkeet hyppäävät kuhunkin aiheeseen. ”Etsi asetusta” löytää myös esineidesi historian, ja tulos vie suoraan paikalleen.
- **Historia on helpompi ladata:** Sen valintojen vieressä on painikkeet, joilla sen voi avata, lukea tavaraluettelon nyt ja ladata hintahistoriat. Vanhoissa paikoissa säilyy painike, joka vie välimuistiasetuksiin.
- **Testit:** +2 (`tests/test_qt_settings.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.2] – 2026-12-24

### Korjattu – Jumittaminen tavaraluettelon latautuessa
- **Ei enää pysähtelyä:** Suurella tavaraluettelolla ikkuna saattoi pysähtyä sekunneiksi yhä uudelleen, kun hintoja tai hintahistorioita ladattiin. Luettelon täyttäminen on nyt mittauksessamme 1 137 rivillä noin 14 kertaa nopeampaa, eikä mitään lasketa, kun toinen sivu on auki.
- **Steam-markkinat kertoo, miksi se odottaa:** Se pitää taukoa, kun tavaraluettelosi kysyy Steamiltä, mutta näytti vain tekstin ”Kysytään Steamiltä, millä peleillä on kauppapaikka”. Nyt se kertoo odottavansa ja ettei mitään katoa.
- **Heti eteenpäin uudelleenkäynnistyksen jälkeen:** Se jatkaa saman tien tallennetusta kohdasta kysymättä peliluetteloa uudelleen.
- **Testit:** +2 (`tests/test_inventory.py`), +1 (`tests/test_market_catalog.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.1] – 2026-12-24

- **Selkeämmät asetukset:** ”Lataa kaikki uudelleen itse” on nyt nimeltään ”Päivitä automaattisesti”, sekä Steam-markkinoilla että paketeissa. Päivittäminen ei poista siellä mitään. Myös ”1 pelien esineet” on historiaa. Kauppapaikan kortti kertoo myös, mitä peliä se lukee: se alkaa Steamistä itsestään.
- **Testit:** +10 (`tests/test_app_names.py`), +1 (`tests/test_market_catalog.py`)

## [2.4.0] – 2026-12-24

### Lisätty – Päiväkirja tavaraluettelolle
- **Jokaisella esineellä on historia (oletuksena pois käytöstä):** Kun se on otettu käyttöön, jokainen tavaraluettelon luku kirjaa päivineen ja kellonaikoineen, mikä on uutta, poissa, mitä on enemmän tai vähemmän ja mikä on kalliimpaa tai halvempaa. Peliä, jonka tavaraluetteloa Steam ei anna, ei lasketa kadonneeksi. Aikaa ennen käyttöönottoa ei voi ottaa kiinni.
- **”Historia”:** Uusi näkymä luettelee kaikki muutokset; ”Mitä oli tiettynä päivänä” näyttää, mitä omistit minä tahansa päivänä ja minkä arvoista se silloin oli. Napsauta esinettä oikealla ja valitse ”Määrä ja hinta ajan mittaan”, niin saat sen kaavion, luettelon ja CSV-viennin.
- **Sinä päätät, kuinka kauan:** 3, 7, 14 tai 30 päivää, 3 tai 6 kuukautta, 1 vuosi, kaikki tai oma päivämäärä; kaikille esineille tai yhdelle. Lyhyempi aika kysyy ennen vanhempien merkintöjen poistamista. Tavaraluettelo voidaan lukea itsestään 24 tunnin välein, joten yhtään päivää ei jää väliin.
- **Kaaviot** hinnoista ja arvosta tarjoavat nyt myös 3, 7 ja 14 päivää sekä 6 kuukautta.

### Korjattu – Harvinainen kaatuminen
- **Jumin etsiminen saattoi aiheuttaa kaatumisen:** Versiosta 2.3.9 lähtien loki kirjaa, mihin ikkuna jäi jumiin. Sinne katsominen saattoi pitää ikkunan puoliksi piirretyn osan elossa liian kauan, ja ohjelma saattoi kaatua. Nyt se vain lukee mukana.
- **Testit:** +21 (`tests/test_inventory_log.py`), +4 (`tests/test_qt_inventory.py`), +1 (`tests/test_window_never_queues.py`)

## [2.3.9] – 2026-12-24

### Korjattu – Ikkuna odotti välimuistia
- **Muutosloki ilman taukoa:** Se oli koko ajan välimuistissa, mutta sen avaaminen joutui odottamaan, että ohjelman toinen osa oli tallentanut suuren luettelon, mihin saattoi pian käynnistyksen jälkeen mennä sekunteja. Nyt se luetaan ikkunan rinnalla.
- **Lukeminen ei enää jonota tallentamisen takana:** Tämä pätee jokaiseen välimuistin luetteloon, kuten hintoihin, paketteihin ja kirjastoon.
- **Loki kertoo, mihin se jäi jumiin:** Jos ikkuna ei vastaa yli 1,5 sekuntiin, loki kirjaa, mitä se oli tekemässä.
- **Testit:** +6 (`tests/test_window_never_queues.py`)

## [2.3.8] – 2026-12-24

### Lisätty – Tavaraluettelo muistaa kaiken
- **Sisältö ja hinnat säilyvät:** Tavaraluettelosivu avautuu heti sillä, mitä se viimeksi tiesi, myös ilman verkkoa tai kirjautumista. Vanhat hinnat muuttuvat harmaiksi katoamisen sijaan. Mitään ei koskaan myydä vanhalla hinnalla; Steamiltä kysytään ensin uudelleen.
- **”Hintahistoria”:** Napsauta esinettä oikealla, niin saat sen kaavion myytyine kappaleineen, 30 päivän suuntasarakkeen ja viennin CSV-muodossa. ”Arvo ajan mittaan” näyttää päivä päivältä, minkä arvoinen tavaraluettelosi oli.
- **”Koko kauppapaikka” (oletuksena pois käytöstä):** Panee noin 460 000 esinettä hintoineen ja tarjouksineen välimuistiin ja tekee niistä haettavia. Se kysyy hitaasti ja ilman kirjautumistasi, muistaa paikkansa, ja sen voi keskeyttää. Kaikki rajat ovat valittavissa.
- **Testit:** +16 (`tests/test_price_history.py`), +22 (`tests/test_market_catalog.py`), +2 (`tests/test_qt_inventory.py`)

## [2.3.7] – 2026-12-24

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +3 (`tests/test_remote_relay.py`, `tests/test_remote_server.py`), +1 (`tests/test_phone_texts.py`)

## [2.3.6] – 2026-12-24

### Korjattu – Löytynyt arkikäytön lokista
- **Käytössä olevaa tiedostoa ei enää lasketa vioittuneeksi:** Kun virustorjunta tai synkronointiohjelma piti asetustiedostoa hetken, ohjelma palasi vanhempaan varmuuskopioon. Nyt se odottaa hetken ja lukee tiedoston uudelleen.
- **Pelit, jotka Steam hylkää:** Ilman käyttöoikeutta tililläsi ne epäonnistuivat virheenä jokaisessa ajossa. Jos Steam hylkää pelin kahdesti, vaikka se on verkossa, peli jätetään nyt hetkeksi pois ja siitä kysytään myöhemmin uudelleen.
- **Tavaraluettelo ja kauppapaikka:** Jos Steam-yhteisö ei tunne kirjautumistasi, tavaraluettelosivu näyttää nyt painikkeen, joka vie siihen. Ohjelma ei myöskään enää odota yhä uudelleen jopa 20 sekuntia.
- **Tapahtuma-apuri:** Jonon viimeisen pelin jälkeen se antaa Steamille hetken lisätä aleesineen ennen kuin se lopettaa siltä päivältä.
- **Testit:** +3 (`tests/test_safe_store.py`), +2 (`tests/test_event_helper.py`), +2 (`tests/test_together.py`), +1 (`tests/test_community_login.py`), +1 (`tests/test_licence.py`), +1 (`tests/test_qt_inventory.py`)

## [2.3.5] – 2026-12-24

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +16 (`tests/test_qt_update_seen.py`)

## [2.3.3] – 2026-12-24

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +12 (`tests/test_ping_history.py`)

## [2.3.2] – 2026-12-24

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

## [2.2.8] – 2026-12-24

### Muutettu – Vain yksi ikkuna
- **Klassinen ikkuna on poissa:** Se piirrettiin Tkinterillä, joka nyki. Sitä käyttänyt saa päivityksen jälkeen uuden ikkunan (Qt) tekemättä mitään; asetukset ja käynnissä olevat pelit säilyvät. Takaisin pääset päivitysikkunan vanhemmilla versioilla tai jäähyväisjulkaisulla.
- **Nyt myös uudessa ikkunassa:** Painike ilmaiselle IsThereAnyDeal-avaimelle, ”32/32 täynnä” ylhäällä, vihje, kun API-avain on väärän pituinen, viesti, kun tallennus epäonnistuu, ja enemmän rivejä lokissa.
- **Harvinainen kaatuminen heti käynnistyksen jälkeen:** Muistia siivoaa nyt vain ikkunan piirtävä säie, ei koskaan kesken piirtämisen. Se oli todennäköisin syy.
- **Testit:** +5 (`tests/test_farewell.py`), +5 (`tests/test_qt_sweep.py`)

## [2.2.7] – 2026-12-24

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +4 (`tests/test_slot_share.py`)

## [2.2.6] – 2026-12-24

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

## [2.2.4] – 2026-12-24

### Korjattu – Pakettihaku
- **Vanhat paketit lähtevät:** Kun pakettiluettelo oli ensimmäistä kertaa valmis, pakettihaku saattoi näyttää edelleen vanhentuneita paketteja. Nyt ne katoavat heti.
- **Testit:** +1 (`tests/test_steam_packages.py`)

## [2.2.3] – 2026-12-24

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

## [2.2.2] – 2026-12-24

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

## [2.2.1] – 2026-12-24

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +11 (`tests/test_ach_reach.py`)

## [2.2.0] – 2026-12-24

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +29 (`tests/test_version_back.py`, `tests/test_qt_background.py`)

## [2.1.9] – 2026-12-24

### Korjattu
- **Uuden ikkunan asetukset:** kokoon taitetun *Lisäasetukset*-lohkon alla olevat valinnat katosivat sen mukana, esimerkiksi välimuistitaulukko. Ne näkyvät taas.

- **Testit:** +30 (`tests/test_steam_packages.py`, `tests/test_steam_packages_ui.py`)

## [2.1.8] – 2026-12-24

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +16 (`tests/test_live_hours.py`, `tests/test_calm_window.py`)

## [2.1.7] – 2026-12-24

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +7 (`tests/test_limit_watch.py`)

## [2.1.6] – 2026-12-24

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +22 (`tests/test_remote_relay.py`, `tests/test_relay_setup.py`, `tests/test_relay_windows.py`)

## [2.1.5] – 2026-12-23

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +30 (`tests/test_folder_merge.py`, `tests/test_folder_connect_tk.py`, `tests/test_qt_settings.py`)

## [2.1.4] – 2026-12-23

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** `tests/test_kept.py`, `tests/test_store_pictures.py`, `tests/test_pictures.py`, `tests/test_cache_manager.py`

## [2.1.3] – 2026-12-23

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +8 (`tests/test_dialog_place_and_counts.py`, `tests/test_changelog.py`, `tests/test_folder_move.py`)

## [2.1.2] – 2026-12-23

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +5 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.1.1] – 2026-12-23

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +26 (`tests/test_bundles.py`, `tests/test_cart.py`, `tests/test_bundles_tab.py`)

## [2.1.0] – 2026-12-23

### Lisätty – Suodata peliaikaluetteloa
- **Välilehdet peliaikaluettelon yläpuolella:** *Kaikki*, *Avoinna*, *Valmis* ja *Ohitettu*, kukin pelimäärineen, aivan kuten Saavutuksissa ja Ilmaispaketeissa. Klassisessa ja uudessa ikkunassa.
- **Aina ajan tasalla:** tavoitteensa saavuttava peli siirtyy itsestään kohdasta *Avoinna* kohtaan *Valmis*. Valittu järjestys säilyy, ja Peliaika ja Saavutukset muistavat kumpikin oman välilehtensä.
- **Testit:** +3 (`tests/test_playtime_tabs.py`)

## [2.0.9] – 2026-12-23

### Lisätty – Tietokoneen valaistus ikkunan väreissä
- **Näppäimistö, hiiri, tuulettimet ja muisti ovat mukana:** ne näyttävät samoja liikkuvia värejä kuin ikkunan kiertovalo, samassa tahdissa. Hidas komeetta liukuu lampusta lamppuun hyppimisen sijaan.
- **Kaksi tapaa, mitään ei tarvitse asentaa:** OpenRGB:n kautta, jos jo käytät sitä (ota siellä käyttöön ”SDK Server”), muuten Windowsin dynaamisen valaistuksen kautta, joka toimii vain ikkunan ollessa etualalla.
- **Vanha valaistus palaa:** kun poistat sen käytöstä, kun ohjelma sulkeutuu ja kaatumisen jälkeen seuraavassa käynnistyksessä. Värejä ei koskaan kirjoiteta laitteiden muistiin.
- **Oletuksena pois käytöstä, monia valintoja:** tehoste, värit, suunta, nopeus, kirkkaus, yksi valo kaikkien laitteiden läpi tai täysi kierros kussakin, vain pelien ollessa käynnissä ja valintaruutu jokaiselle laitteelle. Molemmissa ikkunoissa.
- Kokeellinen: ei vielä testattu oikeilla RGB-laitteilla. Toimi se sinulla tai ei, kerro siitä meille GitHub-ilmoituksessa.
- **Testit:** +24 (`tests/test_rgb_sync.py`, `tests/test_qt_rgb.py`)

## [2.0.8] – 2026-12-23

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +28 (`tests/test_playlists.py`, `tests/test_qt_playlists.py`)

## [2.0.7] – 2026-12-23

### Parannettu – Uusi ikkuna toimii sulavasti
- **Ulkoasut ja sivut:** uusi ulkoasu ei enää jumita ikkunaa. Näkemäsi muuttuu heti, loput seuraavat. Sivut ja valikot avautuvat ilman hidasta animaatiota, ja suuret asetusryhmät rakentuvat vähitellen.
- **Kiertovalo:** hidas komeetta liukuu nyt tasaisesti nykimisen sijaan.
- **Luettelot:** kaikki käynnissä olevat pelit ovat vihreitä. Tyhjään kohtaan napsauttaminen poistaa valinnan, ja valinta pysyy pelissään, kun luettelo lyhenee tai pitenee. Enter avaa valitun pelin, pelin valikko kertoo, kun käyttöoikeus puuttuu, ja AppID:n kopiointi vahvistetaan.
- **Testit:** +15 (`tests/test_qt_quick.py`)

## [2.0.6] – 2026-12-23

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +17 (`tests/test_apple_connect.py`)

## [2.0.5] – 2026-12-23

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +7 (`tests/test_remote_details.py`)

## [2.0.4] – 2026-12-23

### Parannettu – Ikkuna ensin, kaikki muu sen jälkeen
- **Ikkuna ei enää jumita käynnistyksen jälkeen:** piilossa oleva asetussivu aseteltiin ennen jokaisessa käynnistyksessä, ja se esti ikkunan niin kauan kuin kirjastoa luettiin. Nyt se tapahtuu, kun avaat sivun. Testissä, jossa kirjaston luku kesti 8 sekuntia, pisin jumi lyheni 8 sekunnista puoleen sekuntiin (Linux).
- **Yksi kerrallaan:** käynnissä olevat pelit ja yleiskatsaus tulevat ensin. Steam-kirjautuminen, Steam-luettelo ja profiilitarkistus seuraavat yksi kerrallaan. Kirjasto ei myöskään enää odota jopa 20 sekuntia kirjautumista uusivaa näkymätöntä selainta. Voit valita *Kaikki kerralla* ja asettaa tauot kohdassa ”Yleiset” (uusi ikkuna) tai ”Lisät” (klassinen ikkuna).
- **Korjattu – juuri ennen päivitystä tehty käynnistys katosi:** jos painoit Käynnistä ja ohjelma käynnistyi uudelleen päivitystä varten, kun kirjastoa vielä luettiin, uusi versio ei tiennyt siitä. Nyt se aloittaa ajon. Päivityksen jälkeen kirjasto luetaan kerran eikä kahdesti.
- **Korjattu – suljettu ikkuna päättyy nyt todella:** yhdellä tietokoneella klassisen ikkunan ohjelma jäi sulkemisen jälkeen näkymättömänä käyntiin ja piti 2 Gt varattuna tuntikausia. Nyt se päättyy heti tallennuksen jälkeen, kuten uusi ikkuna.
- **Testit:** +19 (`tests/test_start_order.py`, `tests/test_qt_start_order.py`, `tests/test_window_choice.py`)

## [2.0.3] – 2026-12-23

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +22 (`tests/test_phone_login.py`, `tests/test_phone_login_windows.py`)

## [2.0.2] – 2026-12-23

### Parannettu – Neljäsosa muistista
- **Paljon vähemmän RAM-muistia:** koko Steam-luettelon (317 000 sovellusta) kanssa ikkuna tarvitsi 1 393 Mt, nyt 331 Mt (mitattu Linuxissa).
- **Sinä valitset:** kohdassa ”Välimuisti ja Steam-luettelo” on *Automaattinen*, *Kaikki RAM-muistissa* ja *Vain aktiivinen osa* (210 Mt samassa testissä). *Automaattinen* pitää kaiken, kun asennettua RAM-muistia on vähintään 24 Gt; rajan ja jäävien sovellusten määrän voi asettaa. Valinnalla *Vain aktiivinen osa* kauppahaku suodattimineen kestää muutaman sekunnin.
- **Kevyemmät peliprosessit:** kunkin pelin pieni prosessi ei enää lataa asetuksia. Kun pelejä on 32 yhtä aikaa, se tuntuu.
- **Testit:** +18 (`tests/test_catalog_memory.py`, `tests/test_qt_stop_all.py`)

### Korjattu
- **Uusi ikkuna ja palvelintila:** vastaus ”Kyllä” kysymykseen, päätetäänkö käynnissä oleva palvelintila, ei tehnyt muuta kuin väitti sen päättyneen. Nyt se päättyy todella.

## [2.0.1] – 2026-12-23

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +16 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.0.0] – 2026-12-23

### Korjattu – Qt
- **Uusi ikkuna (Qt) jumittaa paljon harvemmin:** taustatyö väistyy nyt, kun ikkuna piirtää.
- **Testit:** +30 (`tests/test_login_pause.py`, `tests/test_give_way.py`, `tests/test_free_engine.py`)

## [1.9.9] – 2026-12-23

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +11 (`tests/test_limit_watch.py`)

## [1.9.8] – 2026-12-23

### Lisätty – Vuosikatsaus
- **Tietokoneesi henkilöstökansio:** tilastosivun painike *Vuosikatsaus* avaa kansion, jossa on viisi sivua: Kellokortti, Vuorot, Työtehtävät, Kunniamaininnat, Todistus. Jokaisen sivun voi tallentaa kuvana.
- **Vain mikä on todistettu:** se laskee kirjatut ajot ja Steamin avausajat, ei arvioi mitään ja kertoo, mistä päivästä alkaen tietoja on. Ensimmäisellä käynnistyksellä se lukee vanhemmat ajot ohjelman omasta lokista. Jos Steam-tilejä on useita, se jättää sen pois, koska loki ei kerro, kenen ajo oli.
- **Kuusi valintaa:** esimerkiksi pelien määrä luettelossa, pelien nimien piilottaminen tai selkeät lauseet silmäniskun sijaan.
- **Testit:** +37 (`tests/test_play_history.py`, `tests/test_qt_review.py`, `tests/test_review_open.py`, `tests/test_qt_review_window.py`)

## [1.9.7] – 2026-12-23

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +29 (`tests/test_stop_all.py`, `tests/test_qt_stop_all.py`)

## [1.9.6] – 2026-12-23

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +18 (`tests/test_morning_report.py`, `tests/test_morning_windows.py`, `tests/test_qt_morning.py`)

## [1.9.5] – 2026-12-23

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +26 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [1.9.4] – 2026-12-23

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +17 (`tests/test_tripwire.py`)

## [1.9.3] – 2026-12-23

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +29 (`tests/test_inventory.py`, `tests/test_qt_inventory.py`, `tests/test_inventory_tab.py`)

## [1.9.2] – 2026-12-23

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +38 (`tests/test_steam_deck.py`, `tests/test_remote_server.py`, `tests/test_release_workflow.py`)

## [1.9.1] – 2026-12-23

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +15 (`tests/test_trade_stock.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.9.0] – 2026-12-23

### Korjattu – Välimuistiluettelo
- Välimuistiluettelon kohdan *Tunnisteiden nimet* tai *Workshopin nimet ja versiot* napsauttaminen näyttää taas, mihin välimuistia käytetään, eikä tyhjää.
- **Testit:** +24 (`tests/test_game_facts.py`, `tests/test_collection_rules.py`, `tests/test_qt_store.py`, `tests/test_qt_tools.py`)

## [1.8.9] – 2026-12-23

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +21 (`tests/test_community_login.py`, `tests/test_market.py`, `tests/test_market_window.py`, `tests/test_qt_market.py`)

## [1.8.8] – 2026-12-23

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +30 (`tests/test_phone_push.py`, `tests/test_push_windows.py`, `tests/test_remote_server.py`)

## [1.8.7] – 2026-12-23

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +5 (`tests/test_window_tray.py`, `tests/test_qt_background.py`)

## [1.8.6] – 2026-12-23

### Korjattu – Ikkuna pysyy näytöllään
- **Pienennettynä tehdyn päivityksen jälkeen:** pieni ikkuna saattoi avautua jälkeenpäin päänäytölle. Nyt se viedään paikalleen ennen pienentämistä.
- **Siirretty tai piilotettu:** suurennettu ikkuna, joka siirrettiin toiselle näytölle näppäimillä Win + Vaihto + nuolinäppäin, avautuu siellä seuraavalla kerralla, ja kellon viereen piilotettu ikkuna säilyttää viimeisimmän paikkansa.
- **Testit:** +5 (`tests/test_restart_responsive.py`)

## [1.8.5] – 2026-12-23

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +9 (`tests/test_update_auto.py`)

## [1.8.4] – 2026-12-23

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +40 (`tests/test_steam_stream.py`, `tests/test_free_live.py`, `tests/test_free_engine.py`, `tests/test_cache_store.py`, `tests/test_engine_catalog.py`)

## [1.8.3] – 2026-12-22

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +29 (`tests/test_folder_move.py`, `tests/test_qt_settings.py`)

## [1.8.2] – 2026-12-22

### Korjattu – Peliaika lasketaan kerran
- **Pysäytyksen tai tauon jälkeen:** ajoa ei enää lisätä tunteihin, jotka Steam on jo päivittänyt. Ennen tällaisia pelejä luultiin valmiiksi ja ne jätettiin pois seuraavassa käynnistyksessä, kunnes ohjelma käynnistettiin uudelleen.
- **Testit:** +7 (`tests/test_live_hours.py`)

## [1.8.1] – 2026-12-22

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +4 (`tests/test_steam_login.py`, `tests/test_restart_responsive.py`, `tests/test_qt_free.py`)

## [1.8.0] – 2026-12-22

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +9 (`tests/test_free_engine.py`, `tests/test_self_update.py`, `tests/test_update_auto.py`, `tests/test_qt_background.py`, `tests/test_restart_responsive.py`)

## [1.7.9] – 2026-12-22

### Muutettu – Siisti uusi ikkuna, jossa on zoomaus
- **Jokaisella tehtävällä on oma valikkokohtansa:** *Peliaika*, *Saavutukset* ja *Ilmaispaketit* ovat nyt rinnakkain, lajiteltuina otsikoiden *Idlaus*, *Pelit* ja *Tulokset* alle. Valikko näyttää nimensä ja montako peliä on käynnissä.
- **Vaihto on vaihto:** kohdan *Saavutukset* napsauttaminen ei enää jätä vanhaa peliaikaluetteloa näkyviin, kun ohjelma on kiireinen. Hakukentät ovat taas sarakkeidensa yläpuolella.
- **Zoomaus:** suurenna tai pienennä luetteloita haun vieressä olevilla painikkeilla, Ctrl + hiiren rullalla tai näppäimillä Ctrl + ja Ctrl − (70–250 %). Myös koko ikkunan voi suurentaa (80–200 %, uudelleenkäynnistyksen jälkeen).
- **Asetukset kuten Windowsissa:** tiiviinä, keskellä ja viiteen alueeseen lajiteltuina sen sijaan, että ne venyisivät koko näytön yli. Päivityksillä on oma sivunsa.
- **Testit:** +10 (`tests/test_qt_smooth.py`, `tests/test_qt_settings.py`)

## [1.7.8] – 2026-12-22

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +6 (`tests/test_store_pictures.py`)

## [1.7.7] – 2026-12-22

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +27 (`tests/test_update_auto.py`, `tests/test_qt_background.py`)

## [1.7.6] – 2026-12-22

### Uutta – Rivinumerot jokaisessa peliluettelossa
- **Numerot aivan vasemmalla:** *Peliaika*- ja *Saavutukset*-luettelot laskevat nyt rivinsä, kuten Ilmaispaketit jo teki: pelkkiä numeroita, jotka näyttävät vierittäessä, missä kohdassa luetteloa olet. Ne alkavat taas ykkösestä jokaisen uuden järjestyksen, välilehden tai haun jälkeen.
- **Vain opasteena:** numerot eivät lajittele mitään; järjestys tulee edelleen valikosta. Kohdan ”#” napsauttaminen ei muuta mitään, ja sen yläpuolella Ilmaispaketeissa ollut hakukenttä, josta ei ollut hyötyä, on poissa.
- **Voi poistaa käytöstä:** uusi valinta molempien ikkunoiden asetuksissa, tallennettu nimellä `row_numbers` tiedostoon `config.json`.
- **Testit:** +9 (`tests/test_row_numbers.py`, `tests/test_pairing_v365.py`)

## [1.7.5] – 2026-12-22

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

- **Testit:** +13 (`tests/test_licence.py`)

## [1.7.4] – 2026-12-22

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).
- **Testit:** +38 (`tests/test_store_pictures.py`, `tests/test_store_pictures_ui.py`)

## [1.7.3] – 2026-12-22

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).
- **Testit:** +15 (`tests/test_setup_live.py`, `tests/test_desktop_setups.py`, `tests/test_qt_background.py`)

## [1.7.2] – 2026-12-22

### Korjattu – Uusi ikkuna on sulava ja näyttää luettelonsa
- **Suodattimet näyttävät taas pelinsä:** *Avoinna*, *Valmis* ja muut Saavutusten suodattimet jäivät napsautettaessa tyhjiksi. Kohdissa *Ilmaispaketit*, tallennustilan hallinta ja kauppapaikka oli sama vika. Vaihto kestää nyt muutaman sadasosasekunnin.
- **Vieritys rakennettu uudelleen:** yksi liuku, joka seuraa rullaa heti eikä koskaan kestä kauemmin ohjelman ollessa kiireinen. Myös kosketuslevyt ja vapaasti pyörivät rullat liukuvat. Rivit piirretään kerran ja sen jälkeen vain siirretään.
- **Kuvat ovat paikalla ennen sinua:** koko kirjaston tallennetut kuvat luetaan muistiin käynnistyksen jälkeen. Puuttuvat haetaan hiljaa Steamistä.
- **Peliaika ja Saavutukset vaihtuvat heti,** eikä Steamin hidas vastaus epäonnistuneen pelin jälkeen enää pidättele ikkunaa.
- **Säädettävissä:** liu’un tuntuma, piirretyt rivit, ennakoiva lukeminen, ennakoiva hakeminen ja kuvien muisti (`qt_scroll_style`, `qt_row_cache`, `qt_pic_*` tiedostossa `config.json`).
- **Testit:** +19 (`tests/test_qt_smooth.py`), +2 (`tests/test_together.py`)

## [1.7.1] – 2026-12-22

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).
- **Testit:** +14 (`tests/test_changelog.py`, `tests/test_qt_background.py`)

## [1.7.0] – 2026-12-22

### Korjattu – Pienet ikkunat
- **Uusi ikkuna:** kapeassa ikkunassa painikerivit jatkuvat toisella rivillä, suodatinpaneeli taittuu pois, ja pelien nimet pysyvät luettavina sen sijaan, että kutistuisivat kolmeen kirjaimeen.
- **Klassinen ikkuna:** alareunan tilarivi ja SteamDB-tuonnin painikkeet olivat työntyneet pois näkyvistä ja näkyvät taas. Painikerivit jatkuvat toisella rivillä, ja *Ilmaispakettien* suodattimet taittuvat matalassa ikkunassa yhdeksi riviksi (otsikon napsautus avaa ne).
- **Komentorivi ja palvelin:** muuttuneet perhe- ja tavoiteasetukset huomataan myös kirjaston latautuessa.
- **Testit:** +2 (`tests/test_slot_share.py`), +2 (`tests/test_together.py`), +2 (`tests/test_button_rows.py`), +3 (`tests/test_small_windows.py`), +2 (`tests/test_qt_ui.py`)

## [1.6.9] – 2026-12-22

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).
- **Testit:** +28 (`tests/test_family.py`, `tests/test_qt_family.py`)

## [1.6.8] – 2026-12-22

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).
- **Testit:** +22 (`tests/test_pictures.py`, `tests/test_qt_pictures.py`, `tests/test_remote_server.py`)

## [1.6.6] – 2026-12-22

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).
- **Testit:** +20 (`tests/test_slot_share.py`)

## [1.6.5] – 2026-12-22

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).
- **Testit:** +16 (`tests/test_ach_extras.py`)

## [1.6.4] – 2026-12-22

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).
- **Testit:** +20 (`tests/test_beat_times.py`, `tests/test_qt_tools.py`)

## [1.6.3] – 2026-12-22

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).
- **Testit:** +27 (`tests/test_media_library.py`, `tests/test_qt_media.py`)

## [1.6.2] – 2026-12-22

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).
- **Testit:** +35 (`tests/test_event_helper.py`, `tests/test_event_desk.py`, `tests/test_event_windows.py`)

## [1.6.1] – 2026-12-22

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).
- **Testit:** +24 (`tests/test_market.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.6.0] – 2026-12-22

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).
- **Testit:** +4 (`tests/test_desktop_setups.py`)

## [1.5.9] – 2026-12-21

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).
- **Testit:** +31 (`tests/test_account_switch.py`)

## [1.5.8] – 2026-12-22

### Muutettu – Uusi ikkuna (Qt)
- **Sulava ja moderni:** ohjelma avautuu uudella ikkunalla. Luettelot vierivät sulavasti ja pysähtyvät kokonaisiin riveihin, ja se näyttää samalta Windowsissa, macOS:ssä ja Linuxissa. Jokainen sivu ja jokainen valinta on muuttanut mukana.
- **Ulkoasut ja kiertovalo:** valmiita ulkoasuja tai omat värisi sekä värillinen valo, joka kiertää ikkunaa, kortteja tai taulukkoa. Kaikkea voi säätää ja sen voi poistaa käytöstä.
- **Ei grafiikkakerrosta:** ikkuna piirtää ilman Direct3D:tä ja OpenGL:ää, joten MSI Afterburner ja RivaTuner pysyvät siitä poissa.
- **Klassinen ikkuna jää toistaiseksi:** *Klassinen ikkuna* vasemmalla alhaalla käynnistää ohjelman uudelleen sillä, *Uusi ikkuna (Qt)* sen asetuksissa vie takaisin. Käynnissä olevat pelit jatkuvat.
- **Hyvä tietää:** lataus on suurempi, koska Qt tulee mukana. Missä uusi ikkuna ei voi avautua (esimerkiksi macOS:ssä ennen versiota 14), klassinen avautuu itsestään.
- **Korjattu – tauon jälkeen:** kun ohjelma oli tauolla, koska pelasit, toinen laite oli käytössä tai aikataulu määräsi niin, tauolla olevat pelit päättyivät heti uudelleenkäynnistyksen jälkeen ja putosivat ajosta. Nyt ne jatkuvat.
- **Testit:** +155 (`tests/test_qt_*.py`, `tests/test_window_choice.py`, `tests/test_engine_*.py`, `tests/test_free_engine.py`, `tests/test_eta_text.py`, `tests/test_safe_store.py`)

## [1.5.7] – 2026-12-21

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).
- **Testit:** +27 (`tests/test_game_cheats.py`, `tests/test_macos_workflows.py`)

## [1.5.6] – 2026-12-21

### Korjattu – Uudelleenkäynnistys päivityksen jälkeen
- **Ikkunaa voi käyttää heti:** kauppaluettelo ja hintaluettelo luetaan taustalla. Ennen ohjelma saattoi näyttää tekstiä ”ei vastaa” noin kymmenen sekuntia käynnistyksen jälkeen.
- **Käynnissä olevia pelejä ei enää näytetä pysäytettyinä:** kunnes uusi versio on ottanut ne haltuunsa, siinä lukee ”otetaan haltuun”. *Käynnistä* pysyy niin kauan lukittuna, joten mikään peli ei ole käynnissä kahdesti.
- **Oikea näyttö:** suurennettu ikkuna avautuu sille näytölle, jolla se oli, ei päänäytölle.
- **Testit:** +36 (`tests/test_mcp_plugin.py`, `tests/test_release_workflow.py`, `tests/test_restart_responsive.py`)

## [1.5.5] – 2026-12-21

### Lisätty – Komentorivi ja palvelintila
- **Kirjoita napsauttamisen sijaan:** `steam-idle status`, `start`, `stop`, `list`, `log`, `config` ja muut ohjaavat käynnissä olevaa ohjelmaa, skripteille `--json` ja paluukoodit.
- **Palvelintila:** `steam-idle serve` toimii ilman mitään ikkunaa, samoilla asetuksilla, aikatauluilla, tauoilla, puhelinkaukosäätimellä ja tekoälyn pääsyllä. Se odottaa Steamiä, pitää tauon, kun Steam on poissa, ja pysähtyy siististi.
- **Docker-levykuva:** `ghcr.io/rheinwolf/steam-idle-automation:server`, jossa on Steam ja selainikkuna kirjautumista varten. Kirjaudut itse. Kirjautumista ja idlausta säiliössä ei ole vielä testattu oikealla tilillä.
- **Säädettävissä:** uusi asetusryhmä *Komentorivi ja palvelintila* (`cli_*`, `server_*` tiedostossa `config.json`). Saavutukset vaativat joka kerta valitsimen `--yes`.
- **Testit:** +24 (`tests/test_server_mode.py`)

## [1.5.4] – 2026-12-21

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).
- **Testit:** +20 (`tests/test_unlock_pacing.py`)

## [1.5.3] – 2026-12-21

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).
- **Testit:** +13 (`tests/test_collection_rules.py`)

## [1.5.2] – 2026-12-21

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).
- **Testit:** +28 (`tests/test_other_device.py`)

## [1.5.1] – 2026-12-21

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).
- **Testit:** +37 (`tests/test_changelog_shared.py`, `tests/test_free_filter.py`, `tests/test_macos_workflows.py`, `tests/test_release_workflow.py`)

## [1.5.0] – 2026-12-21

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).
- **Testit:** +12 (`tests/test_mcp.py`, `tests/test_self_update.py`, `tests/test_updater.py`)

## [1.4.8] – 2026-12-21

### Korjattu – Hiiren rulla vieritti kahta ikkunaa yhtä aikaa
- **Vain hiiren alla oleva ikkuna vierii:** kun välilehti *Asetukset* oli auki, hiiren rullan pyörittäminen toisessa ikkunassa (pelitallennukset, saavutukset, luettelot, mikä tahansa valintaikkuna) vieritti myös sen takana olevaa asetussivua. Asetussivu kuunteli koko ohjelman jokaista rullatapahtumaa. Nyt se vierii vain, kun hiiri on itse sivun päällä; sivun sisällä oleva tekstikenttä tai luettelo, jota voi vielä vierittää, pitää rullan, eikä pudotusvalikko tai numerokenttä enää liikuta sivua arvonsa muuttuessa.
- **Testit:** +11 (`tests/test_wheel_scope.py`)

## [1.4.7] – 2026-12-21

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).
- **Testit:** +10 (`tests/test_save_browser.py`, `tests/test_savegames.py`)

## [1.4.6] – 2026-12-21

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).
- **Testit:** +8 (`tests/test_cache_central_v389.py`)

## [1.4.4] – 2026-12-21

### Korjattu – Ikkuna jumittui kohdassa ”Etsi päivityksiä”
- **Ei enää jumia:** kun Windows ei anna ohjelman kirjoittaa omaan kansioonsa (tyypillisesti kaikille käyttäjille tehty asennus Program Files -kansiossa), *Etsi päivityksiä* – ja automaattinen tarkistus 6 tunnin välein – jumitti koko ikkunan heti, kun uusi versio löytyi. Idlattavat pelit jatkuivat taustalla, kunnes ohjelma suljettiin. Syynä oli sisäänrakennetun päivittäjän kirjoitustesti: Windows vastaa ”käyttö estetty”, ja Pythonin väliaikaistiedostotoiminto lukee sen merkityksessä ”tämä nimi on varattu” ja kokeilee seuraavaa nimeä – jopa noin kaksi miljardia kertaa. Testi kirjoittaa nyt yhden tavallisen koetiedoston ja vastaa heti.
- **Tärkeää versioille 1.3.8–1.4.3:** asenna 1.4.4 kerran julkaisusivun tiedostolla `…-Windows-Setup.exe`; vanhan version päivitysikkuna jumittuisi taas.
- **Testit:** +4 (`tests/test_self_update.py`)

## [1.4.2] – 2026-12-21

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

## [1.4.1] – 2026-12-21

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).
- **Testit:** +22 (`tests/test_save_editor.py`)

## [1.4.0] – 2026-12-21

### Lisätty – Ohjelma puhuu 17 kieltä
- **15 uutta kieltä:** ranska, espanja, italia, portugali (Brasilia), hollanti, puola, venäjä, ukraina, turkki, japani, kiina (yksinkertaistettu), kiina (perinteinen), korea, arabia ja hindi liittyvät englannin ja saksan joukkoon – kaikki ohjelman noin 1 530 tekstiä samoine paikkamerkkeineen (testi tarkistaa jokaisen).
- **Seuraa järjestelmän kieltä:** *Asetukset → Kieli* on aluksi asennossa *Auto / Järjestelmä* (suositus). Ohjelma käyttää silloin Windowsin näyttökieltä (macOS:ssä/Linuxissa järjestelmän kieliasetusta) ja palaa englantiin, jos kyseinen kieli ei ole yksi näistä 17:stä. Minkä tahansa kielen voi myös valita käsin; `config.json` säilyttää sen nimellä `language` (tyhjä = automaattinen). Muutos tulee voimaan uudelleenkäynnistyksen jälkeen, ja ohjelma kertoo sen.
- **Luvut ja Steamin tekstit sopivat yhteen:** kielet, joissa kirjoitetaan 1,5, saavat desimaalipilkun, ja Steamin sivut ja saavutusten nimet pyydetään valitulla kielellä (hindi käyttää englantia, koska Steamissä ei ole hindiä).
- Arabia näytetään vasemmalta oikealle, koska Tkinterissä ei ole oikealta vasemmalle kulkevaa asettelua. Flutter-ohjelma puhuu edelleen englantia ja saksaa.
- **Testit:** +11 (`tests/test_i18n_detect.py`)

## [1.3.9] – 2026-12-21

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).
- **Testit:** +12 (`tests/test_ludusavi.py`)

## [1.3.8] – 2026-12-21

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).
- **Testit:** +18 (`tests/test_schedule.py`)

## [1.3.7] – 2026-12-21

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).
- **Testit:** +18 (`tests/test_stats_editor.py`)

## [1.3.6] – 2026-12-21

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).
- **Testit:** +17 (`tests/test_key_vault_v379.py`, `tests/test_transfer_pack.py`, `tests/test_pairing_v365.py`, `tests/test_credstore.py`, `tests/test_000_key_isolation.py`)

## [1.3.5] – 2026-12-21

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).
- **Testit:** +2 (`tests/test_preview_setup.py`)

## [1.3.4] – 2026-12-21

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).
- **Testit:** +7 (`tests/test_free_all_kinds.py`, `tests/test_cache_store.py`)

## [1.3.3] – 2026-12-21

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).
- **Testit:** +4 (`tests/test_sqlite_vendor.py`, `tests/test_cache_store.py`)

## [1.3.2] – 2026-12-21

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).

## [1.3.1] – 2026-12-21

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).
- **Testit:** +21 (`tests/test_cache_store.py`, `tests/test_cache_manager.py`, `tests/test_catalog.py`)

## [1.3.0] – 2026-12-21

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).
- **Testit:** +1 (`tests/test_release_workflow.py`)

## [1.2.9] – 2026-12-21

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).
- **Testit:** +1 (`tests/test_steamclient.py`)

## [1.2.8] – 2026-12-21

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).
- **Testit:** +3 (`tests/test_catalog.py`)

## [1.2.7] – 2026-12-21

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).
- **Testit:** +2 (`tests/test_steam_login.py`)

## [1.2.6] – 2026-12-20

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).
- **Testit:** +4 (`tests/test_desktop_setups.py`)

## [1.2.5] – 2026-12-20

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).
- **Testit:** +18 (`tests/test_self_update.py`)

## [1.2.4] – 2026-12-20

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).
- **Testit:** +7 (`tests/test_combo_installer.py`, `tests/test_release_workflow.py`, `tests/test_updater.py`)

## [1.2.2] – 2026-12-20

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).
- **Testit:** +19 (`tests/test_pairing_v365.py`)

## [1.2.1] – 2026-12-20

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).
- **Testit:** +3 (`tests/test_changelog_shared.py`)

## [1.2.0] – 2026-12-20

Ei yksittäisiä muutoksia – katso [yhteinen muutosloki](CHANGELOG.md).
- **Testit:** +6 (`tests/test_catalog.py`, `tests/test_ach_potential.py`)

## [1.1.9] – 2026-12-20

### Lisätty – Koko Steam-luettelo välimuistiin, välimuistit omaan kansioonsa
- **Koko Steam-luettelo (valinnainen, oletuksena pois käytöstä):** *Asetukset → Koko Steam-luettelo välimuistiin* lataa sovellusluettelon ja **jokaisen Steamin sovelluksen** saavutusmäärät (Web API -avain + SteamID64) ja tekee Steam-profiilin tarkistuksen (”Steam is learning about this game”) jokaiselle pelille, jossa on saavutuksia – omat pelisi ensin. Uusi peli on silloin jo tuttu saapuessaan. Tallennetaan järjestyksessä 0–∞ tiedostoon `steam_catalog.json`.
- **Päivitä tai rakenna uudelleen:** *Päivitä luettelo* kysyy vain uudet ja muuttuneet sovellukset (myös automaattisesti kerran päivässä); *Rakenna luettelo uudelleen …* poistaa kysymyksen jälkeen tiedostot `steam_catalog.json` ja `profile_features_cache.json` ja aloittaa nollasta. Ensimmäinen täysi profiilitarkistus kestää taustalla noin kaksi päivää (yksi kauppasivu 2,5 sekunnin välein), sen jälkeen lisätään vain uudet pelit.
- **Ilmaispaketit** käyttää luettelon saavutusmääriä eikä enää kysy niitä Steamiltä.
- **Välimuistikansio:** jokainen välimuisti on nyt omassa kansiossaan, erillään asetuksista ja edistymisestä – oletuksena `<data folder>\cache`, minkä tahansa muun kansion voi valita asetuksissa. Olemassa olevat välimuistit siirtyvät sinne kerran, mitään ei korvata tai ladata uudelleen; sovelluksen päivitykset eivät koskaan koske niihin. Molemmat ohjelmat käyttävät samaa kansiota (tiedoston `config.json` avain `cache_dir`).
- **Testit:** +6 Python (`tests/test_catalog.py`), +4 Flutter (`test/catalog_test.dart`)

## [1.1.8] – 2026-12-20

### Lisätty – Natiivit Windows ARM64 -lataukset
- **Windows ARM64:** uudet lataukset ARM-kannettaville (esim. Snapdragon X): `…-Python-Tkinter-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe`. Ikkuna toimii natiivina ARM64-koodina eikä Windowsin x64-emulaatiossa.
- **Steam-osa pysyy x64:nä:** Valve toimittaa Steam-kirjaston (`steam_api64.dll`) vain x64:lle, eikä ARM64-ohjelma voi ladata sitä. Siksi pieni pelikohtainen apuprosessi pysyy x64:nä ja toimii Windowsin emulaatiossa, aivan kuten Steam itse ARM-kannettavissa. Se tulee ARM64-latauksen mukana tiedostona `steam_worker_x64.exe`.
- **Päivitykset pysyvät ARM64:nä:** ARM64-versio päivittyy vain ARM64-tiedostoihin, x64-versio ei koskaan valitse niitä.
- **Testit:** +6 (`tests/test_worker_launch.py`, `tests/test_updater.py`), CI koostaa molemmat ohjelmat oikealla Windows ARM64 -koneella

## [1.1.7] – 2026-12-20

### Muutettu – Jokainen JSON-tiedosto on luettava ja lajiteltu
- **Lajiteltu A–Ö, 0–ääretön:** jokainen ohjelman kirjoittama tiedosto (asetukset, valmiiden pelien luettelot, Steam-profiilin tarkistus, kaupan välimuistit, hinnat …) luettelee merkintänsä nyt lukujärjestyksessä: nimet aakkosittain, AppID:t arvon mukaan (9 ennen 10:tä ennen 100:aa). Juuri tarkistettu peli viedään paikalleen sen sijaan, että se lisättäisiin loppuun.
- **Luettavissa kaikkialla:** kaikki JSON-tiedostot käyttävät nyt luettavaa asettelua, yksi merkintä riviä kohti, eikä mikään ole enää yhtä loputonta riviä. Lokitiedosto pysyy ennallaan.
- **Merkityksellinen järjestys säilyy:** luettelot, joiden järjestyksellä on väliä (kokoelmien säännöt, hakujärjestys, aikajanat), pitävät sen. AppID-luettelot (poissulkulista, ylimääräiset AppID:t, taukopoikkeukset) tallennetaan lajiteltuina.
- **Sama molemmissa sovelluksissa:** Python ja Flutter kirjoittavat täsmälleen saman tiedoston. Olemassa olevat tiedostot lajitellaan, kun ne seuraavan kerran tallennetaan.
- **Testit:** +6 (`tests/test_readable_json.py`), `tests/test_autostart.py` laajennettu

## [1.1.6] – 2026-12-20

### Lisätty – Jokaisella julkaisulla on paketti
- **Paketit jokaiselle julkaisulle:** *Record a deployment* -työnkulku tarkistaa nyt myös, että versiolla on pakettinsa ghcr.io:ssa. Jos se puuttuu, se koostetaan kerran kyseisen version tunnisteesta ja julkaistaan. Vain 0.0.3 puuttui; kaikilla muilla julkaisuilla oli jo sellainen.
- **Käyttöönotot jokaiselle julkaisulle:** kaikki 111 julkaisua, 0.0.3:sta 1.1.4:ään, on nyt kirjattu GitHub-käyttöönottoina, jotka linkittävät julkaisusivulleen.
- **Testit:** +1 (`tests/test_release_workflow.py`)

## [1.1.5] – 2026-12-20

### Muutettu – Windowsin .exe-tiedostot eivät enää näytä haittaohjelmilta Microsoft Defenderistä
- **Oma käynnistyslataaja:** Microsoft Defenderin koneoppiminen kutsui v1.1.4:n Portable-versiota nimellä ”Trojan” – väärä hälytys. Syynä on valmis PyInstallerin käynnistyslataaja (pieni purkaja .exe-tiedoston alussa), joka on tavu tavulta sama tuhansissa haittaohjelmanäytteissä. Jokainen julkaisu kääntää nyt oman käynnistyslataajansa lähdekoodista, ja tarkistus pysäyttää julkaisun, jos vakiolataaja pääsee takaisin.
- **Tiedoston tiedot:** jokainen Windowsin .exe nimeää nyt julkaisijansa (Rheinwolf), tuotteen, version ja tekijänoikeuden (oikea napsautus → *Ominaisuudet* → *Tiedot*).
- **Usein kysyttyä:** mitä tehdä, kun Defender tai muu virustorjunta ilmoittaa ohjelmasta.
- **Testit:** +11 (`tests/test_defender_build.py`)

## [1.1.4] – 2026-12-20

### Lisätty – Täydellinen tiekartta, jokaisesta julkaisusta tulee käyttöönotto
- **Tiekartta taas täydellinen:** README:n tiekartta (englanniksi ja kaikkina 16 käännöksenä) luettelee taas jokaisen julkaistun version, 0.0.2:sta 1.1.4:ään. Uusi testi varmistaa, ettei yhtäkään versiota voi julkaista ilman sen tiekarttariviä.
- **Käyttöönotot:** jokainen valmis julkaisu kirjataan nyt GitHub-käyttöönottona (ympäristö *release*), joka linkittää julkaisusivulleen – vasta kun kaikki tiedostot on ladattu. Vanhemmat versiot voi kirjata uudella *Record a deployment* -työnkululla.
- **Testit:** +6 (`tests/test_roadmap.py`, `tests/test_release_workflow.py`)

## [1.1.3] – 2026-12-20

### Lisätty – Steam-profiilin tarkistus: selitetty asetuksissa + aloitus alusta
- **Asetukset näyttävät tarkistuksen:** kohdan *Kuten Steam-profiilissa* alla elävä rivi kertoo, kuinka pitkällä se on (esim. *1 514/2 600 peliä tarkistettu – käynnissä, enintään noin 45 min jäljellä*; valmiina: montako lasketaan, montako Steam jättää pois, montako on ilman kauppasivua), ja selkeä selitys siitä, miksi luku alkaa arviona ja tarkentuu peli peliltä.
- **Aloita tarkistus alusta …** (kysyy ensin) poistaa tiedoston `profile_features_cache.json` kokonaan, myös sen varmuuskopion, ja tarkistaa jokaisen pelin uudelleen – kun luku näyttää väärältä tai tarkistus pysähtyi virheisiin. Vielä käynnissä oleva tarkistus pysähtyy eikä voi kirjoittaa vanhaa tiedostoa takaisin.
- **Korjattu – Steam-profiilin luku liian suuri:** oikopolut ”yli 100 saavutusta” ja ”Steam-keräilykortit” laskettiin merkityksessä ”lasketaan profiiliin” – väärin vanhemmille peleille (”18+”: 5 000 saavutusta, ”Deuterium Wars”: kortit, molemmat Steam jättää pois). Nyt jokaisen pelin kauppasivu luetaan; vanhat välimuistit unohtavat kerran ”lasketaan”-vastauksensa ja tarkistavat ne uudelleen.
- **Testit:** +8 (`tests/test_profile_features.py`)

## [1.1.2] – 2026-12-20

### Lisätty – Jatka kellon vieressä + ikkunan muisti
- **Mitä X tekee:** *Asetukset → Lisät → Ikkunan X-painike*: kysy joka kerta, jatka kellon vieressä tai lopeta. Kysymyksessä on *Muista valintani*.
- **Kuvake kellon vieressä (ilmaisinalue):** vasen napsautus = pieni yleiskatsaus sovelluksen väreissä (Peliaika, Saavutukset, Ilmaispaketit tiloineen, edistymispalkkeineen, lukuineen ja jäljellä olevine aikoineen), kaksoisnapsautus = avaa ikkuna, oikea napsautus = valikko, jossa on tila, *Avaa ikkuna*, Peliajan ja Saavutusten käynnistys/pysäytys ja *Lopeta*. Työkaluvihje näyttää yhden rivin yhteenvedon. Valinnaisesti myös pienennyspainike piilottaa sinne. Keskustelee suoraan Windowsin kanssa, ei lisäpaketteja.
- **Ikkunan muisti:** näyttö, paikka, koko ja suurennettu/koko näyttö (**F11**) palaavat seuraavassa käynnistyksessä. Jos kyseinen näyttö on poissa, ikkuna avautuu päänäytölle eikä näytön ulkopuolelle.
- **Automaattikäynnistys *pienennettynä*** menee kellon viereen, kun kuvake on käytössä.
- **Testit:** +19 (`tests/test_window_tray.py`)

## [1.1.1] – 2026-12-20

### Korjattu – *Yhdistä Claude Desktop* uudempien Claude Desktop -versioiden kanssa
- **Taas oikea tiedosto:** uudemmat Claude Desktop -versiot siirsivät tietonsa kansioon `%LOCALAPPDATA%\Claude-Data\claude_<id>\`. Painike kirjoitti yhä vanhaan kansioon, jossa on enää vain ”siirretty”-merkintä, joten Claude ei koskaan nähnyt ohjelmaa. Nyt se löytää uuden kansion (suoraan tai merkinnän kautta) ja kirjoittaa sinne; kun Claude on muuttanut, vanhat kansiot jätetään rauhaan.
- **”Yhdistetty” kertoo totuuden:** vanhaa merkintää kansiossa, jota Claude ei enää lue, ei enää lasketa yhdistetyksi.
- 🔒 Edelleen vain tiedostot, joiden nimi on `claude_desktop_config.json`, kansiossa `Claude` tai kansiossa `claude_<id>` suoraan kansion `Claude-Data` sisällä. Merkinnästä otetaan vain kansion nimi, ei koskaan polkua.
- **Testit:** +8 (`tests/test_mcp.py`).

## [1.1.0] – 2026-12-20

### Lisätty – Tekoälyavustajat (MCP)
- **Tekoälyavustajat (MCP):** Ohjelma puhuu **MCP:tä** (Model Context Protocol), avointa standardia, jota Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio ja monet muut ymmärtävät. Yksi rajapinta jokaiselle tekoälylle – yksikään ei tarvitse omaansa.
- *Asetukset → Tekoälyavustajat (MCP) → Salli tekoälyavustajat.* Napsauta **Yhdistä Claude Desktop** – tai **Muut tekoälysovellukset…**, valitse sovelluksesi ja kopioi sen näyttämä teksti.
- **Aina (vain luku):** kaikkien kolmen tilan tilanne jäljellä olevine aikoineen · hakeminen suurista luetteloista (tuhansia pelejä) nimen, tilan, edistymisen, tuntien tai avoimien saavutusten mukaan · luettelon tilastot · yhden pelin löytäminen kaikkialta · loki (salaisuudet suodatettu) · tapahtumat (ajo valmis, tavoite saavutettu, paketteja lisätty) · tämä käyttöohje 17 kielellä.
- **Vain valinnalla *Salli ohjaus*:** Peliajan, Saavutusten ja Ilmaispakettien käynnistys/pysäytys · kirjaston uudelleenlataus · pelejä kerralla · yhden pelin käynnistys/pysäytys. Saavutukset vaativat lisäksi sinulta vastauksen *kyllä* keskustelussa: tekoälyn on kysyttävä ensin.
- 🔒 Kuuntelee **vain osoitetta 127.0.0.1** – mikään verkossasi tai internetissä ei tavoita sitä. Tarvitsee **oman avaimensa** (ei puhelimen koodia). 10 väärää avainta lukitsee sen minuutiksi. Ei koskaan anna Steam Web API -avainta, kirjautumisevästeitä, puhelimen koodia tai sen salaisuutta. Lokirivit suodatetaan.
- **Testit:** +34 (`tests/test_mcp.py`).

## [1.0.9] – 2026-12-20

### Lisätty – Saavutusmäärä kuten Steam-profiilissa
- **Kaksi lukua, kummankin voi ottaa käyttöön tai poistaa käytöstä:** *Koko kirjasto* laskee yhteen jokaisen omistamasi pelin jokaisen saavutuksen (kuten ennenkin). *Kuten Steam-profiilissa* jättää pois pelit, joiden kauppasivulla lukee ”Steam is learning about this game” – Steam ei laske niitä profiilin saavutusten ja läpi pelattujen pelien lukuihin, minkä takia profiili näytti vähemmän. Molemmat kytkimet ovat asetuksissa kohdan *Avaa luonnollisesti* vieressä; *Miksi kaksi lukua?* selittää sen tarkasti.
- **Näin sovellus saa sen selville:** yli 100 saavutusta tai Steam-keräilykortit lasketaan aina; muuten kauppasivu luetaan kerran (yksi sivu 2 sekunnin välein, jottei Steam koskaan estä) ja muistetaan tiedostossa `profile_features_cache.json` (yhteinen molemmille ohjelmille).
- **Testit:** 9 uutta testiä (`test_profile_features.py`), 579 yhteensä.

## [1.0.8] – 2026-12-20

### Lisätty – Yhdistetty tavoite: maksulliset pelit hinnan mukaan, kaikki muu peliajan mukaan
- **Uusi tavoitetila *Yhdistetty*:** pelit, joilla on hinta, idlaavat tuntihintatavoitteeseensa asti (esimerkiksi 0,00 €/h), kun taas ilmaispelit, ilmaiset lisenssit, sovellukset, työkalut ja pelit ilman hintaa idlaavat kiinteään tavoitepeliaikaan asti – molemmat samassa ajossa.
- **Turvallinen aloitus:** kun hinnat vielä latautuvat, mikään ei käynnisty; tavoitepeliajalla 0 idlataan vain pelejä, joilla on hinta.
- **Vaihda tavoite ajon aikana:** vaihtaminen kiinteän peliajan, loputtoman, tuntihinnan ja yhdistetyn välillä (tai tuntien tai €/h-tavoitteen muuttaminen) Peliajan ollessa käynnissä kysyy nyt ensin. Kyllä-vastauksen jälkeen jono rakennetaan uudelleen, ja käynnissä olevat pelit, joiden jäljellä oleva aika muuttuu, käynnistyvät heti uudelleen uudella jäljellä olevalla ajalla – jo käynnissä ollut aika lasketaan.
- **Testit:** 6 uutta testiä (`test_price_target.py`, `test_live_retarget.py`), 570 yhteensä.

## [1.0.7] – 2026-12-20

### Lisätty – Kokonaisaika-arvio kaikille kolmelle tilalle
- **Yksi valmistumisaika kaikelle:** Uusi palkki *Kokonaisaika-arvio (kaikki tilat)* yleiskatsauksen yläreunassa kertoo, kuinka kauan kestää, kunnes Ilmaispaketit on lunastanut kaiken, jokainen saavutus on avattu ja jokainen peli on saavuttanut tavoitetuntinsa. Tilat kulkevat rinnakkain, joten se ei ole kolmen arvion summa vaan hetki, jolloin hitain tila on valmis – *pullonkaula*, joka nimetään heti päivämäärän vieressä.
- **Tarkoituksella rinnakkain:** lunastetut pelit saapuvat Ilmaispakettien mitatulla nopeudella, peli, jossa on saavutuksia, avataan ensin ja idlataan sitten, Saavutukset ja Peliaika pitävät omat rajansa ja jakavat Steamin 32 paikkaa. Päivärytmisi muuttaa käyntiajan oikeaksi päivämääräksi. Kun mikään ei ole käynnissä, se ennakoi valitsemasi Ilmaispakettien vaiheet. Vie osoitin sen päälle, niin näet laskelman vaihe vaiheelta.
- **Testit:** 13 uutta testiä (`test_total_eta.py`, tapausta yhteisiä Flutter-ohjelman kanssa), 564 yhteensä.

## [1.0.6] – 2026-12-20

### Muutettu – Asetussivu käyttää suurten näyttöjen leveyden
- **Enintään kolme saraketta:** leveässä ikkunassa (noin 2100 px:stä alkaen, esim. 32 tuuman näyttö koko näytöllä) Asetukset-välilehti näyttää ryhmänsä kolmessa sarakkeessa, noin 1300 px:stä alkaen kahdessa, sitä kapeampana yhdessä kuten ennen. Mikä ryhmä on missäkin sarakkeessa, on kiinteää, joten mikään ei hypi.
- **Rivit jatkuvat katkeamisen sijaan:** painike- ja kenttärivit, jotka eivät enää mahdu kapeampaan sarakkeeseen, jatkuvat seuraavalla rivillä, ja pitkät vihjetekstit rivittyvät sarakkeen leveyteen.
- **Testit:** 3 uutta testiä (`test_settings_layout.py`), 551 yhteensä.

## [1.0.5] – 2026-12-19

### Korjattu – ”istunto vanhentunut”, vaikka olit kirjautunut
- **Ei enää väärää ilmoitusta ”istunto vanhentunut”:** noin 30 lunastuksen jälkeen muutamassa minuutissa Steam vastasi seuraaviin lähettämällä ne kirjautumissivulleen – vaikka itse kirjautuminen oli kunnossa (tarkistus sanoi joka kerta *kirjautunut*). Sovellus piti sitä vanhentuneena istuntona, uusi sitä yhä uudelleen ja pyysi lopulta uusia evästeitä. Nyt se tarkistaa kirjautumisen: kirjautunut, mutta ohjattu kirjautumissivulle = Steamin aktivointiraja, joten tavallinen odotusaika alkaa ja istunto jätetään rauhaan.

### Muutettu – Ilmaispaketit lunastaa vain paketteja
- **Ei enää automaattista ketjua:** *Käynnistä* Ilmaispaketeissa lunastaa nyt vain paketteja – odotusaikoineen ja, jos se on käytössä, loputtomine silmukoineen, joka hakee seuraavat paketit odotusajan jälkeen. Kytkimet *Lataa kirjasto uudelleen*, *Avaa saavutukset* ja *Idlaa peliaikaa* ovat poissa: Saavutukset ja Peliaika käynnistetään omilla välilehdillään, eikä Ilmaispaketit enää ota niitä haltuunsa. Vanhat asetukset poistetaan käytöstä automaattisesti.
- **Testit:** 7 uutta testiä (`test_login_redirect_limit.py`, `test_claim_only.py`), 548 yhteensä.

## [1.0.4] – 2026-12-19

### Korjattu – Jokainen julkaisu sisältää täsmälleen oman versionsa
- **Julkaisu koostaa oikean commitin:** jokainen julkaisun koontityö ottaa nyt täsmälleen sen commitin, joka sen käynnisti. Ennen työ otti sen, mihin `main` osoitti sen alkaessa, joten koonnin aikana yhdistetty pull request saattoi päätyä edelliseen versionumeroon, tai versio jäi väliin (v1.0.0 jäi näin ilman latauksia).
- **Testit:** 3 uutta testiä (`test_release_workflow.py`), 541 yhteensä.

## [1.0.3] – 2026-12-19

### Korjattu – paketit lisätään luettelon näyttämässä järjestyksessä
- **Näkyvä kärki otetaan ensin:** kun *Kauppahaku: uusimmat* oli valittuna ja luettelo lajiteltu saavutusten mukaan, lunastaja otti uusimmat nimikkeet (usein ilman tunnettua saavutusmäärää, siis kaukana luettelon alaosassa), kun taas luettelon kärki ei koskaan liikkunut. Nyt se ottaa paketit täsmälleen luettelon näyttämässä järjestyksessä: ylin nimike tarkistetaan, lisätään ja poistuu *Avoinna*-luettelosta, sitten seuraava nousee ylös.
- **Testit:** 3 uutta testiä (`test_claim_follows_view.py`), 538 yhteensä.

## [1.0.2] – 2026-12-19

### Korjattu – Kaatumisen kestävä tallennus, molemmat ohjelmat yhtä aikaa
- **Ei enää kadonneita tai puoliksi kirjoitettuja tiedostoja:** jokainen datatiedosto (asetukset, valmiit pelit, ilmaispakettien historia, välimuistit, puhelinkaukosäätimen varmenne …) kirjoitetaan yksilölliseen väliaikaistiedostoon, tarkistetaan ja vasta sitten vaihdetaan paikalleen. Kaatuminen, sähkökatko tai täysi levy säilyttää edellisen version.
- **Automaattinen korjaus:** viimeinen hyvä versio säilyy nimellä `<file>.bak`. Vioittunut tiedosto palautetaan siitä käynnistyksessä, vioittunut säilytetään nimellä `<file>.corrupt`, ja ohjelma kertoo siitä sinulle.
- **Python ja Flutter yhtä aikaa:** tallennus kirjoittaa vain muuttamasi asetukset ja säilyttää sen, mitä toinen ohjelma sillä välin muutti (sama asetus: myöhempi tallennus voittaa); valmiiden pelien luettelot yhdistetään.
- **Epäonnistuneet tallennukset näytetään:** täysi levy tai puuttuva kirjoitusoikeus antaa nyt selkeän viestin hiljaisen epäonnistumisen sijaan.
- **Enemmän salaisuuksia piilotettu lokissa:** myös puhelinkaukosäätimen käyttötunnus ja parikoodi sekä IsThereAnyDeal-avain peitetään.
- **Julkaisu vain vihreillä testeillä:** julkaisu koostetaan vasta, kun kaikki Python- ja Flutter-testit on läpäisty.
- **Ohjeet:** README:n johdanto, banneri ja otsikot korjattu kaikilla 17 kielellä; wikisivu *Tiedot ja yksityisyys* selittää turvallisen tallennuksen.
- **Testit:** 35 uutta testiä (turvallinen tallennus, asetusten yhteensopivuus Flutter-ohjelman kanssa yhteisellä testiaineistolla, käyttöliittymätekstit, asennusohjelman AppId:t), 535 yhteensä.

## [1.0.1] – 2026-12-19

### Muutettu – Design Alpha: luettelo kopioiduista tiedostoista pyörivän kuvion sijaan
- **Design Alpha -asennusohjelma – elävä tiedostoluettelo:** asennussivulla Design Alpha -asennusohjelma näyttää nyt jokaisen juuri kopioimansa tiedoston mukana vierivässä luettelossa, jossa on laskuri (*123 tiedostoa kopioitu*). Kiertävä komeetta on poissa. Tavallinen asennusohjelma on ennallaan.
- **Testit:** Asennusohjelman testit päivitetty, 500 yhteensä.

## [1.0.0] – 2026-12-19

### Korjattu – Early Accessia ei tunnistettu, väärä odotusaika
- **Early Access tunnistetaan nyt:** 0.9.8 kirjoitti yhä ”ei ilmaista SubID:tä” pelille Idle Medieval Tavern. Syy: jokaisella Steamin kauppasivulla on tyylisääntö, joka mainitsee ostoruudun, vaikka sivulla ei olisi lainkaan ostoruutua, ja tarkistus luuli sitä sellaiseksi. Nyt vain oikea ostoruutu lasketaan, joten luettelossa lukee *Early Access ilman ostomahdollisuutta – ei enää myydä uusille pelaajille*. Kun `/api/appdetails` ei tiedä sovelluksesta mitään (myynnistä poistetut pelit), luetaan nyt myös itse kauppasivu sen sijaan, että lukisi ”ei kauppasivua tilillesi”.
- **Suljetut testijaksot:** Gridiron, NightSpawn ja vastaavat sivut tarjoavat vain vaihtoehdon *Pyydä pääsyä* – luettelossa lukee nyt *suljettu testijakso – vain kauppasivun kohdan ”Pyydä pääsyä” kautta*.
- **Steam päättää rajasta, ei meidän laskurimme:** oma laskuri (noin 30 / 90 minuuttia) vain arvaa Steamin rajan; käsin tehdyt lisäykset ja toinen sovellus voivat viedä sen edelle (se näytti 32/30, vaikka käsin lisääminen toimi yhä). Kun se sanoo ”täynnä”, seuraavaa pakettia kokeillaan silti: jos Steam hyväksyy sen, Steam päättää siitä eteenpäin, kunnes se itse ilmoittaa rajasta; vasta silloin odotusaika alkaa.
- **Testit:** 8 uutta testiä (`test_store_page_reason_real.py`), 500 yhteensä.

## [0.9.9] – 2026-12-19

### Muutettu – Älykkäämpi asennusohjelma, valinnainen uusi ilme
- **Käynnissä oleva ohjelma suljetaan ensin:** ennen asentamista Windowsin asennusohjelma tarkistaa, onko ohjelma käynnissä asennuskansiostaan, ja kysyy, suljetaanko se. Se sulkee sen ensin hellävaraisesti (kuin X:n napsautus, joten idlaus päättyy siististi) ja lujasti, jos se on yhä käynnissä 6 sekunnin kuluttua. Muualla olevat Portable-kopiot jatkavat.
- **Työpöydän pikakuvake päivityksessä:** päivitys näyttää nyt valintaruudun *Säilytä työpöydän pikakuvake*, joka on valittuna, kun pikakuvake on työpöydälläsi. Poista valinta, niin pikakuvake poistetaan. Yhdistetty asennusohjelma tekee saman molemmille ohjelmille.
- **Design Alpha:** ylimääräinen asennusohjelma `…-Setup-Design-Alpha.exe` uudella tummalla ilmeellä (taustakuva, tervetulosivu, häivytys, animaatio asennuksen aikana). Se asentaa täsmälleen saman ohjelman.
- **Testit:** 5 uutta asennusohjelman testiä (`test_combo_installer.py`), 492 yhteensä; Windowsin koeajo tarkistaa nyt myös sulkemisen ja pikakuvakkeen.

## [0.9.8] – 2026-12-19

### Muutettu – Selkeä syy jokaiselle nimikkeelle ilman ilmaista lisenssiä
- **Selkeät syyt tekstin ”ei ilmaista SubID:tä” sijaan:** kun kauppasivulla ei ole mitään lisättävää, luettelo kertoo nyt miksi: *maksaa (17,49€, -75%)* peleille, jotka ovat vain alennuksessa tai ilmaisessa viikonlopussa, *Early Access ilman ostomahdollisuutta – ei enää myydä uusille pelaajille*, *poistettu myynnistä*, *ei vielä julkaistu (tulossa pian)*, *ilmaiseksi pelattavissa vain Steam-asiakasohjelman kautta* tai *ei ostomahdollisuutta kauppasivulla – poistettu valikoimasta tai ei myydä alueellasi*. Maksulliset nimikkeet menevät ryhmään *maksaa* ja tarkistetaan uudelleen viikon kuluttua. Aiemmin ohitetut merkinnät pitävät vanhan tekstinsä, kunnes käytät kohtaa *Yritä ohitettuja uudelleen*.
- **Testit:** 10 uutta testiä (`test_no_free_sub_reason.py`), 487 yhteensä.

## [0.9.7] – 2026-12-19

### Korjattu – Laskurit haun aikana, ikkunat oikealla näytöllä
- **Laskurit haun ollessa käynnissä:** *Ladattu / yhteensä* näyttää Steamin kokonaismäärän merkillä *~*, kunnes jokainen sivu on ladattu (Steam vain arvioi sen), ja *avoinna* laskee vain jo ladatut nimikkeet – sama luku kuin välilehdellä *Avoinna*, esim. *10 530 avoinna · ~13 104 vielä lataamatta*. Ennen vielä lataamattomat nimikkeet laskettiin avoimiksi (23 634 eikä 10 530). Edistymisrivillä lukee *Ladattu: 11 600 / ~24 704*.
- **Ikkunat avautuvat oikealle näytölle:** lisäikkunat (uudelleenlatausikkuna, historia, lisenssien siivous …) ja viesti-ikkunat avautuvat keskelle ohjelman ikkunaa, samalle näytölle. Ennen Windows pani ne päänäytön vasempaan yläkulmaan – kun ohjelma oli koko näytöllä toisella näytöllä, se näytti kaatumiselta.
- **Testit:** 8 uutta testiä (`test_dialog_place_and_counts.py`), 477 yhteensä.

## [0.9.6] – 2026-12-19

### Muutettu – Suojattujen saavutusten uusi yritys
- **Uuden yrityksen painike siirretty:** *Yritä suojattuja uudelleen* ei enää ole Saavutusten välilehtien välissä kuin ylimääräinen välilehti. Se näkyy vain välilehdellä *Tarkistettu – suojattu*, erillään ja ilman lukua: *🔁 Yritä uudelleen ▾* avaa valikon, jossa on *Kaikki suojatut nimikkeet (n)*. Yksittäinen nimike palaa kohtaan *Avoinna* oikealla napsautuksella › *🔁 Yritä tätä suojattua nimikettä uudelleen*.
- **Testit:** 4 uutta testiä (`test_retry_protected_menu.py`), 469 yhteensä.

## [0.9.5] – 2026-12-19

### Muutettu – Ilmaispakettien välimuisti on luettava
- **Luettavat välimuistitiedostot:** `free_cache.json` (ilmaispakettien haku) ja `appdetails_cache.json` (hinnat, peruspelit) tallennetaan nyt siistinä luettelona: sisennettynä, yksi merkintä riviä kohti, eikä yhtenä loputtomana rivinä. Voit avata ne missä tahansa tekstieditorissa ja vierittää alas. Olemassa olevat tiedostot muuttuvat luettaviksi, kun ne seuraavan kerran tallennetaan (mikä tahansa haku tai *🔄 Lataa uudelleen*). Ohjelma lukee molemmat asettelut.
- **Testit:** 3 uutta testiä (`test_readable_json.py`), 465 yhteensä.

## [0.9.4] – 2026-12-19

### Lisätty – Suojattujen saavutusten uusi yritys, ilmaispakettien todellinen uudelleenlataus, rivin korostus
- **Yritä suojattuja uudelleen:** Saavutusten välilehdillä on uusi painike *🔁 Yritä suojattuja uudelleen (n)*, kuten *Yritä ohitettuja uudelleen* Ilmaispaketeissa. Se lähettää jokaisen nimikkeen kohdasta *Tarkistettu – suojattu* takaisin kohtaan *Avoinna*, ja seuraava Saavutukset-ajo tarkistaa sen uudelleen Steamin nykyistä luetteloa vasten. Saavutuksia, jotka Steam merkitsee suojatuiksi (vain palvelin), ei edelleenkään voi avata millään työkalulla – uusi yritys auttaa, kun peliä on päivitetty tai jokin epäonnistui aiemmin.
- **🔄 Lataa uudelleen aloittaa todella nollasta:** lyhyt ikkuna kysyy, mitä tyhjennetään: hakuvälimuisti (luettelo, kokonaismäärä, saavutusmäärät), sovellustietojen välimuisti (hinnat, peruspelit), automaattiset ohitukset (maksaa, peruspeli puuttuu, ei ilmaispakettia …) ja halutessasi omat käsin tehdyt ohituksesi. Valinta muistetaan. Jo lisätyt nimikkeet säilyvät aina. Laskurit alkavat nollasta ja kasvavat taas, kun koko kauppaa haetaan. *⚡ Lataa KAIKKI* sen sijaan säilyttää kaiken ja jatkaa vain siitä, mihin viimeinen haku pysähtyi.
- **Rivin korostus häviää:** napsautus mihin tahansa luettelon ulkopuolelle (sen yläpuolelle, painikkeeseen, toiseen luetteloon) tai luettelon tyhjään kohtaan poistaa nyt korostetun rivin. Kohdan valitseminen oikean napsautuksen valikosta säilyttää sen.
- **Päivitysvirheet näytetään taas:** jos päivityksen lataaminen epäonnistui, ikkuna näyttää nyt Steam Idle Automationin virheilmoituksen hiljaisen kaatumisen sijaan.
- **Testit:** 12 uutta testiä (`test_retry_protected_reload.py`), 462 yhteensä.

## [0.9.3] – 2026-12-19

### Korjattu – Ilmaispaketit: ilmaiset peruspelit, maksulliset pelit, uuden yrityksen painike
- **Ilmainen peruspeli ensin:** kun DLC tarvitsee peruspelin, joka on itse ilmainen (ilmaiseksi pelattava tai -100 %:n lahjoitus), ohjelma lisää ensin peruspelin ja sitten DLC:n sen sijaan, että ohittaisi DLC:n lopullisesti. Joitakin ilmaiseksi pelattavia pelejä (esim. *Simutrans*) voi lisätä vain Steam-asiakasohjelmassa – silloin DLC kertoo sen, ja oikea napsautus › *Lisää peruspeli Steamissä (asiakasohjelma)* avaa Steamin asennusikkunan (sulje se vain, peli jää kirjastoosi).
- **Ohitukset palaavat itsestään:** peruspeliä odottavat DLC:t palaavat kohtaan *Avoinna* heti, kun omistat peruspelin.
- **Maksullisia pelejä ei enää kokeilla:** Steamin ”ilmaiset”-haku luettelee myös pelejä, joilla on ilmainen viikonloppu tai kokeilu (esim. *Battlefield 6* hintaan 17,49 €). Ne ohitetaan nyt syyllä *Maksaa* ennen kuin ohjelma edes etsii lisenssiä.
- **Uuden yrityksen painike korjattu:** *Yritä ohitettuja uudelleen ▾* avaa valikon: kaikki ohitetut paketit (paitsi jo omistetut ja käsin ohitetut) tai yksi ohituslaji, kukin lukumäärineen. Ennen se otti takaisin vain ”hylätyt” paketit, joten se ei näyttänyt tekevän mitään. ”Maksaa”-ohitukset tarkistetaan uudelleen viikon kuluttua.
- **Testit:** 13 uutta testiä (`test_free_base_and_paid.py`).

## [0.9.2] – 2026-12-19

### Korjattu – DLC:t ja modit ilman peruspeliään
- **Peruspeli tunnistetaan kunnolla:** myös yhteisön modit (esim. *Turok 2: Rok Match*) tarkistetaan nyt – Steamin kauppatiedot eivät nimeä niille peruspeliä, joten ohjelma lukee sen kauppasivulta. Kun Steamin app-details-palvelu on kiireinen (noin 200 pyyntöä / 5 minuuttia), kysytään sen sijaan kauppasivulta, joten yksikään DLC ei enää pääse läpi.
- **Pelkkä HTTP 500 ei ole enää ”mahdollinen odotusaika”:** Steam hylkää DLC:n ilman peruspeliään tyhjällä HTTP 500:lla. Ohjelma tarkistaa nyt kaupan heti; jos peruspeli puuttuu, paketti ohitetaan lopullisesti (*vaatii peruspelin … – Steam hylkäsi lunastuksen*) eikä sitä lasketa odotusajan arvaukseen. Jos Steam lähettää oman lauseensa, se näytetään sanasta sanaan.
- **Ohitettu pysyy ohitettuna:** ohitetuiksi tallennetut paketit eivät enää näy välilehden *Avoinna* kärjessä vanhalla *Virhe*-merkinnällä painikkeen *Yritä kaikkia hylättyjä uudelleen* jälkeen. Yksittäisen paketin lunastaminen käsin käyttää samoja tarkistuksia.
- **Testit:** 13 uutta testiä (`test_dlc_base_game.py`), 437 yhteensä.

## [0.9.1] – 2026-12-19

### Lisätty – Käynnisty tietokoneen mukana ja jatka uudelleenkäynnistyksen jälkeen
- **Automaattikäynnistys:** *Asetukset › Käynnistä tietokoneen mukana* lisää kirjautumismerkinnän tälle versiolle (Windowsin rekisterin *Run*, Linuxin automaattikäynnistyskansio, macOS:n LaunchAgent; ei järjestelmänvalvojan oikeuksia). Valinnat: *jatka sitten idlausta* (päällä) odottaa, kunnes Steam on käynnissä, sekä varoajan (60 s, säädettävissä) ja käynnistää Peliajan ja/tai Saavutukset uudelleen, jos ne olivat käynnissä ennen uudelleenkäynnistystä; *pienennettynä* (päällä). Pysäytä-painike tyhjentää merkinnän (`resume.json`, yhteinen molemmille versioille); ikkunan sulkeminen ei tee sitä, joten sähkökatko tai Windows-päivityksen uudelleenkäynnistys ei enää päätä pitkää idlausajoa.
- **Testit:** 13 uutta testiä (`test_autostart.py`), 424 yhteensä.

## [0.9.0] – 2026-12-19

### Ohjeet – Täydellinen wiki
- **12 wikisivua 17 kielellä:** asennus, alkuun pääseminen, peliaika, saavutukset, Ilmaispaketit, lisätyökalut, puhelinkaukosäädin, asetusten hakuteos (jokainen asetus oletusarvoineen), tiedot ja yksityisyys, usein kysyttyä ja vianetsintä, kehittäjän opas.
- **Aina ajan tasalla:** jokainen muutos toimintoon tai asetukseen päivittää wikin samassa pull requestissa; uusi testi (`tests/test_wiki.py`) tarkistaa, että jokainen sivu on olemassa kaikilla kielillä ja että wikin linkit toimivat.
- **Itse ohjelmassa mikään ei muutu.**

## [0.8.9] – 2026-12-19

### Korjattu – Ilmaispaketit jatkavat internetkatkoksen jälkeen
- **Ei enää vääriä virheitä:** kun internet katkeaa, paketteja ei enää merkitä epäonnistuneiksi (”kauppasivun verkkovirhe”). Ohjelma huomaa, ettei Steamiä tavoiteta lainkaan, näyttää tekstin ”📡 Ei internetiä 0:12:34” ja odottaa.
- **Jatkuu itsestään:** se tarkistaa 10–60 sekunnin välein ja jatkaa samalla paketilla heti, kun yhteys on palannut; loki kertoo, milloin se katkesi ja milloin palasi. Katkosta ei enää lasketa Steamin hylkäykseksi, joten se ei voi aiheuttaa väärää odotusaikaa eikä ohittaa automaattisesti hyviä paketteja.
- **Kauppahaku:** katkos ei enää kuluta haun uusintayrityksiä – haku pitää tauon ja jatkaa siitä, mihin se pysähtyi.
- **Testit:** 10 uutta testiä (`test_offline_resume.py`), 406 yhteensä.

## [0.8.8] – 2026-12-19

### Ohjeet – Wiki vedetty toistaiseksi takaisin
- **Tuli liian aikaisin:** v0.8.7:n wiki on toistaiseksi taas poissa, jotta v0.8.9 voi tulla ensin. Se palaa täydellisenä versiossa v0.9.0.
- **Itse ohjelmassa mikään ei muutu.**

## [0.8.7] – 2026-12-19

### Ohjeet – Täydellinen wiki
- **12 wikisivua 17 kielellä:** asennus, alkuun pääseminen, peliaika, saavutukset, Ilmaispaketit, lisätyökalut, puhelinkaukosäädin, asetusten hakuteos (jokainen asetus oletusarvoineen), tiedot ja yksityisyys, usein kysyttyä ja vianetsintä, kehittäjän opas.
- **Aina ajan tasalla:** jokainen muutos toimintoon tai asetukseen päivittää wikin samassa pull requestissa; uusi testi (`tests/test_wiki.py`) tarkistaa, että jokainen sivu on olemassa kaikilla kielillä ja että wikin linkit toimivat.
- **Itse ohjelmassa mikään ei muutu.**

## [0.8.6] – 2026-12-19

### Ohjeet – Yhteisön säännöt ja wiki
- **Yhteisötiedostot:** uudet käytössäännöt, osallistumisopas, tietoturvakäytäntö (kuinka haavoittuvuudesta ilmoitetaan yksityisesti), saavutettavuusseloste ja tukisivu – kaikki 17 kielellä.
- **GitHub-mallit:** lomakkeet virheilmoituksille ja toimintotoiveille, linkki yksityisiin turvallisuusilmoituksiin ja pull requestien tarkistuslista.
- **Wiki:** etusivu, asennus ja usein kysyttyä 17 kielellä; sivut ovat kansiossa `docs/wiki/` ja kopioidaan GitHub-wikiin automaattisesti jokaisella pushilla.
- **Itse ohjelmassa mikään ei muutu.**

## [0.8.5] – 2026-12-19

### Lisätty – Tilastonäkymä
- **Uusi Tilastot-sivu:** nimikkeet, pelatut ja koskaan käynnistämättömät, kokonaispeliaika, keskiarvo ja mediaani pelattua peliä kohti, peliajan jakauman kaavio ja pelatuimmat pelisi. Saavutukset: avatut kaikista, täydelliset pelit, aloitetut pelit ja keskimääräinen valmiusaste.
- **Tilin arvo kuten SteamDB:ssä:** kirjastosi arvo normaalihinnalla, nykyisellä hinnalla ja kaikkien aikojen alimmalla hinnalla (IsThereAnyDeal-avain), koskaan pelaamattomien peliesi arvo, kokonaistuntihintasi, kuinka moni peli jo pyöristyy arvoon 0,00 €/h, ja kaksi luetteloa: kalleimmat tunnit ja pelit, jotka ovat melkein arvossa 0,00 €/h. *Lataa hinnat* hakee kaupan hinnat ilman API-avainta; omat hinnat voittavat aina.
- **Testit:** 6 uutta testiä (`test_stats_dashboard.py`), 396 yhteensä.

## [0.8.4] – 2026-12-19

### Turvallisuus – Turvallisemmat päivitykset ja puhelinkaukosäädin
- **Tarkistetut päivitykset:** sisäänrakennettu päivittäjä lataa vain GitHubista HTTPS:n kautta, tarkistaa SHA-256-tarkistussumman, jonka GitHub julkaisee jokaiselle julkaisutiedostolle, ja hylkää tiedoston, joka ei täsmää – ennen kuin asennusohjelma käynnistyy järjestelmänvalvojan oikeuksin. Lataukset menevät nyt uuteen yksityiseen väliaikaiskansioon, eikä tiedoston nimi voi enää osoittaa sen ulkopuolelle.
- **Puhelinkaukosäädin:** virhevastaukset eivät enää sisällä sisäistä virhetekstiä (se saattoi paljastaa tietokoneen kansionimiä), ja väärien koodien yritysluetteloa on rajattu, joten monet arvailevat osoitteet eivät voi täyttää muistia.
- **Koodiskannaus tarkistettu:** kaikki 118 GitHubin koodiskannauksen (CodeQL) löydöstä käytiin läpi. Ne ovat vääriä hälytyksiä: ”hallitsemattomat” polut tulevat omista asetuksistasi, ympäristömuuttujista, testeistä ja koontiskripteistä, ja ohjelmat käynnistetään aina ilman komentotulkkia. Ainoa vahvistamisen arvoinen korjattiin: Linuxin AppImage-sijaintiin luotetaan vain, jos se todella osoittaa `.AppImage`-tiedostoon.
- **Testit:** 6 uutta testiä päivityksen lataukselle (väärä tarkistussumma, vieraat palvelimet, uudelleenohjaukset, vaaralliset tiedostonimet).

## [0.8.3] – 2026-12-19

### Lisätty – Idlauksen tavoite ”tuntihinta”
- **Uusi tavoite peliä kohti:** yhden kiinteän tavoitepeliajan sijaan jokainen peli voi olla käynnissä, kunnes sen tuntihinta saavuttaa tavoitteen (Asetukset › Tavoite). Oletustavoite on 0,00 €: peli on käynnissä, kunnes hinta ÷ tunnit pyöristyy arvoon 0,00 € (alle 0,005 €), esim. 0,49 € → 98 h, 1,79 € → 358 h. Valinnainen yläraja estää kalliita pelejä vaatimasta tuhansia tunteja. Ilmaispelit ja pelit ilman hintaa jätetään pois.
- **Neljä hintalähdettä:** Steamin normaalihinta (oletus), nykyinen hinta alennuksineen, Steamin kaikkien aikojen alin hinta (IsThereAnyDeal, vaatii oman ilmaisen avaimesi; ilman sitä käytetään normaalihintaa) tai vain omat hintasi. Kaupan hinnat tulevat ilman API-avainta ja säilyvät päivän välimuistissa tiedostossa `prices_cache.json`.
- **Omat hinnat:** napsauta peliä oikealla › *Aseta oma hinta* tai tuo CSV (`AppID;price` tai `name;price`). Oma hinta voittaa aina ja tallennetaan tiedostoon `own_prices.json`, joka on yhteinen molemmille sovelluksille. Yleiskatsaus näyttää jokaisen pelin oman tavoitteen (esim. 12,3 / 98).
- **Testit:** 8 uutta testiä (`test_price_target.py`), 384 yhteensä.

## [0.8.2] – 2026-12-19

### Turvallisuus – Varmenteet koetelluista kirjastoista
- **Ei enää omaa salausta:** puhelinkaukosäätimen avaimen ja varmenteen tekee nyt `cryptography`-paketti (OpenSSL) oman käyrämatematiikkamme sijaan.
- **Sinulle mikään ei muutu:** samat tiedostot, pariksi liitetyt puhelimet toimivat edelleen, sormenjälki vaihtuu vain, kun uusi varmenne on muutenkin edessä.
- **Lähdekoodista käynnistettäessä:** `start.bat` / `start.sh` asentavat `cryptography`-paketin itse, jos se puuttuu; ilman sitä kaukosäädin toimii salaamattomana ja kertoo sen lokissa.
- **Testit:** varmennetestit kirjoitettu uudelleen (tarkistettu OpenSSL:llä), 376 yhteensä.

## [0.8.1] – 2026-12-19

### Muutettu – Älykkäämmät aika-arviot
- **Ilmaispaketit vaiheittain:** arvio jakaa nyt avoimen luettelon odotettuihin lunastuksiin ja nopeisiin ohituksiin (opittu ajoistasi) ja alkaa Steamin todellisesta rajasta, noin 30 lisenssiä / 90 minuuttia (≈ 20 tunnissa), eikä sovelluksen oman laskurin asetuksesta. Sen jälkeen se siirtyy mitattuun nopeuteesi; viime päivät painavat enemmän kuin vanhemmat.
- **Päivärytmi:** ohjelma oppii, mihin aikoihin se todella on käynnissä. Valmistumisaika on nyt oikea kalenteripäivä eikä ”jos tietokone ei koskaan nuku”.
- **Selitetty osoitettaessa:** vie osoitin aika-arvion kortin päälle, niin näet jokaisen vaiheen: avoimet paketit, odotetut lunastukset ja ohitukset, mitattu nopeus, pelkkä käyntiaika, rytmisi ja realistinen haarukka (alkaen – asti).
- **Peliaika ja Saavutukset:** kun Ilmaispaketit on käynnissä, kortti näyttää myös, kuinka kauan kestää vielä tulevat pelit mukaan lukien. Saavutukset oppii käynnistymisajan ja sekunnit saavutusta kohti valmiista peleistä (pikkuruinen lineaarinen malli – yksi keinotekoinen neuroni).
- **Yhteinen oppimistiedosto:** molemmat ohjelmat lukevat ja kirjoittavat nyt samaa tiedostoa `eta_stats.json` (versio 2) ja säilyttävät toistensa tiedot.
- **Testit:** 5 uutta testiä, 376 yhteensä.

## [0.8.0] – 2026-12-19

### Lisätty – Valinnainen kirjaston järjestely, älykkäämpi ilmaislisenssien siivous
- **Järjestä kokoelmat (valinnainen):** uusi painike asetuksissa rakentaa ylimääräisiä Steam-kokoelmia valitsemistasi säännöistä: kaupan päälajityyppi, peliaika (ei koskaan / alle 1 h / 1–10 h / yli 10 h), asennettu tälle tietokoneelle, ilmaiset lisenssit / sovellukset ja 100 % saavutukset. Oletuksena mitään ei tapahdu. Omiin kokoelmiisi ja järjestykseesi ei koskaan kosketa: sovellus kirjoittaa ja poistaa vain itse luomiaan kokoelmia (merkitty nimen etuliitteellä). Steamin on oltava suljettu, jokainen kirjoitus tekee ensin varmuuskopion, ja *Palauta varmuuskopio …* panee sen takaisin.
- **Ilmaislisenssien siivous tietää, mikä paketti on:** uusi *Tyyppi*-sarake (peli, demo, DLC, ohjelmisto, muu) ja *Saavutukset*-sarake, luettu Steam-kaupasta ja säilytetty välimuistissa 30 päivää, sekä tyyppisuodatin, esim. vain *Demo*.
- **Pelit, joissa on saavutuksia, on suojattu:** *suojaa pelit, joissa on saavutuksia* on oletuksena päällä. Tällaiset lisenssit ovat harmaita, niitä ei voi valita ja ne jätetään pois poistosta, joten ilmaispelit, joissa on saavutuksia, säilyvät, kun taas demot voivat lähteä.
- **Testit:** 12 uutta testiä (`test_collections_tidy.py, test_license_cleanup.py`), 371 yhteensä.

## [0.7.9] – 2026-12-19

### Korjattu – Käynnissä olevien pelien tunnit näytettiin liian suurina
- **Käynnissä olevien pelien tunnit:** kun peli idlasi, yleiskatsaus lisäsi koko käyntiajan Steamin luvun päälle. Kirjasto kuitenkin päivitetään muutaman minuutin välein, ja Steamin luku sisältää jo osan ajosta – joten ajo laskettiin kahdesti. Peli näytti esim. 30,8 / 26 h, vaikka sillä todella oli 25,9 h, ja näytti siltä, ettei tavoitepysäytys toimi. Itse pysäytys oli aina oikein (jokainen peli on käynnissä vain tavoitteeseen + 6 min asti). Nyt luettelo näyttää *tunnit alussa + käynnissä ollut aika* (Steamin luku voittaa vain, kun se on suurempi).
- **Testit:** 3 uutta testiä (`test_live_hours.py`), 348 yhteensä.

## [0.7.8] – 2026-12-19

### Lisätty – Pelitallennusten hallinta
- **Pelitallennukset:** uusi painike asetuksissa luettelee jokaisen pelin, jolla on Steam Cloud -tallennuksia tällä tietokoneella (tiedostot, koko, viimeisin muutos). Varmuuskopioi valitut pelit tai kaikki ZIP-tiedostoina valitsemaasi varmuuskopiokansioon, säilytä uusimmat N peliä kohti ja palauta mikä tahansa varmuuskopio. Tallennusten siirtämiseksi toiselle tietokoneelle kopioi varmuuskopiokansio, valitse se siellä ja palauta. Molemmat sovellukset käyttävät samaa ZIP-muotoa.
- **Turvallinen palautus:** ennen jokaista palautusta nykyiset tiedostot varmuuskopioidaan ensin (näitä turvakopioita ei koskaan karsita), varmuuskopiosta puuttuvat tiedostot jätetään rauhaan, ZIP-tiedoston vaaralliset polut hylätään, ja sovellus varoittaa, kun Steam on vielä käynnissä.
- **Korjattu:** datakansion vieressä oleva *Avaa*-painike näytti levytilapainikkeen tekstiä versiosta v0.7.6 lähtien.
- **Testit:** 12 uutta testiä (`test_savegames.py`), 345 yhteensä.

## [0.7.7] – 2026-12-19

### Turvallisuus – Salattu puhelinkaukosäädin
- **HTTPS tietokoneen omalla varmenteella:** puhelinkaukosäädin toimii nyt salattuna (TLS). Ohjelma tekee oman varmenteensa ensimmäisellä käynnistyksellä; molemmat ohjelmat käyttävät samaa (`remote_tls_cert.pem` tiedoston `config.json` vieressä).
- **Kiinnitys:** QR-koodi kantaa varmenteen sormenjälkeä. Puhelinsovellus hyväksyy vain sen varmenteen, joten kukaan samassa Wi-Fissä ei voi kuunnella tai esiintyä tietokoneenasi. *Asetukset → Puhelinkaukosäädin* näyttää sormenjäljen.
- **Uusi varmenne – sinä valitset:** *ei koskaan*, *jokaisella ohjelman käynnistyksellä* (oletus) tai *X päivän/viikon välein*. Pariksi liitetyt puhelimet ottavat uuden käyttöön itse QR-koodin salaisuudella suojattuna – uutta skannausta ei tarvita.
- **Selain:** verkkokaukosäädin näyttää kertaluonteisen varoituksen varmennetta kohti (itse tehty, ei viranomaiselta); se on odotettua. Salauksen voi poistaa käytöstä.
- **Testit:** 11 uutta testiä, 344 yhteensä.

## [0.7.6] – 2026-12-19

### Lisätty – Levytila ja asennukset
- **Levytila ja asennukset:** uusi painike asetuksissa avaa ikkunan, jossa on jokainen Steam-kirjastokansio (vapaa tila ja täyttöpalkki), jokainen asennettu peli koon mukaan viimeisine pelipäivineen sekä painikkeet *Avaa kansio* ja *Poista asennus Steamissä* (Steam poistaa asennuksen).
- **Jäänteet:** enää asentamattomien pelien varjostinvälimuisti ja Workshop-tiedostot sekä hylätyt lataukset ja väliaikaiskansiot kokoineen. Valitut jäänteet menevät vain roskakoriin (Windowsin roskakori, macOS:n roskakori, Linuxin roskakori) – niitä ei koskaan poisteta lopullisesti, eikä koskaan pelikansiota.
- **Testit:** 7 uutta testiä (`test_storage.py`), 333 yhteensä.

## [0.7.5] – 2026-12-19

### Lisätty – Toivelista ja tarjoushälytys
- **Toivelista:** uusi *Toivelista …* -painike Ilmaispaketit-välilehdellä näyttää Steam-toivelistasi tämän päivän hintoineen, alennuksineen ja kunkin alen päättymisaikoineen – suurin alennus ensin. Kaksoisnapsautus avaa kauppasivun.
- **Tarjoushälytys:** aseta vähimmäisalennus (oletus 50 %) ja/tai hintaraja ja kuinka usein tarkistetaan (tunteina, 0 = pois). Uudet tarjoukset kirjataan lokiin kerran hintaa kohti; kun ale päättyy, peli unohdetaan, joten seuraavasta alesta ilmoitetaan taas (`wishlist_alerts.json`). Toimii ilman Ilmaispakettien kirjautumista – toivelistan on oltava julkinen tai Web API -avain syötetty.
- **Testit:** 8 uutta testiä (`test_wishlist.py`), 326 yhteensä.

## [0.7.4] – 2026-12-19

### Lisätty – Lunasta monta Steam-avainta kerralla
- **Avainten lunastus:** uusi *Lunasta avaimia …* -painike Ilmaispaketit-välilehdellä avaa ikkunan. Liitä mikä tahansa teksti (sähköposti, pakettisivu, luettelo) – sovellus löytää siitä jokaisen Steam-avaimen ja lunastaa ne tilillesi yksi toisensa jälkeen muutaman sekunnin välein Ilmaispakettien kirjautumisella.
- Jokainen avain näyttää tuloksensa (lunastettu, jo omistettu, virheellinen, jo käytetty, peruspeli puuttuu, aluelukittu …). Kun Steamin tuntiraja täyttyy, sovellus pysähtyy ja loput jäävät tilaan *odottaa*. Historiatiedosto `keys_redeemed.json` säilyttää avaimet vain lyhennettyinä (`ABCDE-*****-*****`).
- **Testit:** 8 uutta testiä (`test_key_redeem.py`), 318 yhteensä.

## [0.7.3] – 2026-12-19

### Lisätty – Steamin oma steamclient64.dll
- **Steamin oma kirjasto:** pelin `steam_api64.dll`-tiedoston lisäksi sovellus voi nyt keskustella Steamin kanssa Steam-asiakasohjelman oman `steamclient64.dll`-tiedoston kautta (kuten Steam Achievement Manager tekee). Se vastaa aina Steam-versiotasi eikä tarvitse lainkaan asennettua peliä.
- *Automaattinen* (oletus) käyttää edelleen pelin `steam_api64.dll`-tiedostoa ja siirtyy Steamin omaan kirjastoon vain, kun sellaista ei löydy. *Aina Steamin oma* (Asetukset) käyttää sitä joka kerta.
- **Testit:** 8 uutta testiä (`test_steamclient.py`), 310 yhteensä.

## [0.7.2] – 2026-12-19

### Lisätty – Tauko, kun pelaat itse
- **Tauko, kun pelaat itse:** sovellus katsoo 10 sekunnin välein, mitkä Steam-sovellukset ovat käynnissä (Windowsin rekisteri, Linuxin registry.vdf). Kun käynnissä on peli, jota tämä sovellus ei käynnistänyt, Peliaika, Saavutukset ja korttien keruu pitävät tauon – niiden pelit pysähtyvät, ja kesken jääneet palaavat jonon kärkeen jo käynnissä olleine aikoineen.
- Kun pelisi on ollut suljettuna noin 20 sekuntia, kaikki jatkuu itsestään. Aina käynnissä olevia työkaluja (Wallpaper Engine, SteamVR, Redistributables, Linuxin ajonaikaiset) ei lasketa; lisää muita AppID:itä kohtaan *Ei lasketa pelaamiseksi*. Oletuksena käytössä, voi poistaa käytöstä asetuksissa.
- **Testit:** 8 uutta testiä (`test_play_detect.py`), 302 yhteensä.

## [0.7.1] – 2026-12-19

### Lisätty – Kerää keräilykortteja
- **Kerää keräilykortteja:** Peliaika-näkymän uusi painike *Keräilykortit* lukee merkkisivusi steamcommunity.comissa (Ilmaispaketit-välilehden kirjautumisella) ja luettelee jokaisen pelin, jolla on vielä kortteja jäljellä, vähiten kortteja ensin.
- *Aloita keruu* idlaa enintään N näistä peleistä yhtä aikaa (oletus 4), katsoo merkkisivua uudelleen muutaman minuutin välein (oletus 20), pysäyttää pelit, joiden kortit on kulutettu, ja käynnistää seuraavat, kunnes kortteja ei ole jäljellä. Poissuljetut pelit jätetään pois; keruu jakaa Steamin 32 pelin rajan muiden tilojen kanssa.
- **Testit:** 10 uutta testiä (`test_card_farming.py`), 294 yhteensä.

## [0.7.0] – 2026-12-19

### Lisätty – Siivoa ilmaiset lisenssit
- **Siivoa ilmaiset lisenssit:** uusi *Siivoa ilmaiset lisenssit …* -painike Ilmaispaketit-välilehdellä luettelee Steam-tilisi ilmaiset lisenssit, jotka Steam antaa poistaa – sama luettelo kuin Steam › Tili › Lisenssit – hakuineen ja suodattimineen *vain tämän sovelluksen lunastamat*.
- Valitse rivit, vahvista, ja ne poistetaan yksi kerrallaan lyhyin tauoin. Mitään ei poisteta itsestään. Ilmaispaketit-ajo tai vahti ei lunasta poistettuja paketteja uudelleen; takaisin saaminen onnistuu vain niin kauan kuin paketti on ilmainen.
- **Testit:** 6 uutta testiä (`test_license_cleanup.py`), 289 yhteensä.

## [0.6.9] – 2026-12-19

### Lisätty – Vahti määräaikaisille lahjoituksille
- **Vahti:** uusi rivi Ilmaispaketit-välilehdellä kysyy Steam-kaupalta muutaman tunnin välein (valitset määrän, 0 = pois), mitkä maksulliset pelit ovat juuri nyt 100 %:n alennuksessa – saat pitää ne – ja lunastaa uudet itse, kun sovellus on auki. Ilmaiseksi pelattavat nimikkeet jätetään pois.
- Se noudattaa aktivointirajaasi, ohittaa omistamasi, jo lunastetut ja ohitetut ja vain ilmoittaa löydöistä, kun automaattinen lunastus on pois käytöstä tai et ole kirjautunut. *Tarkista nyt* suorittaa sen heti; rivi näyttää seuraavan ja viimeisimmän tarkistuksen. Oletuksena pois käytöstä; molemmat sovellukset jakavat tiedoston free_watch.json.
- **Testit:** 7 uutta testiä (`test_free_watch.py`), 283 yhteensä.

## [0.6.8] – 2026-12-19

### Lisätty – Saavutusten luonnollinen avaaminen
- **Avaa luonnollisesti:** uusi kytkin asetuksissa avaa yleisimmät saavutukset ensin – lajiteltuina sen mukaan, kuinka monella pelaajalla maailmassa ne ovat – joten profiilisi täyttyy kuten oikealla pelaajalla eikä pelin sisäisessä järjestyksessä.
- **Satunnaiset tauot:** kohdan *Viive* vieressä on nyt kenttä *enintään*. Kun se on viivettä suurempi, jokainen tauko kahden saavutuksen välillä on satunnaisen pituinen siltä väliltä (esim. 5–30 minuuttia). Esikatselu ja vahvistus kertovat sen. Molemmat ovat oletuksena pois käytöstä; vanha toiminta pysyy ennallaan.
- **Testit:** 4 uutta testiä (`test_natural_unlock.py`), 276 yhteensä.

## [0.6.7] – 2026-12-19

### Lisätty – Saavutusnäkymä jokaiselle pelille (avaa tai lukitse yksittäisiä saavutuksia)
- **Napsauta peliä oikealla → Näytä saavutukset:** ikkuna luettelee pelin jokaisen saavutuksen tiloineen, kuvauksineen, avaamispäivineen ja tiedon siitä, kuinka monella pelaajalla maailmassa se on. Haku ja suodatin *Kaikki / Avatut / Lukitut* mukana. Tekstit tulevat Steam-asiakasohjelmasi kielellä.
- **Avaa tai lukitse uudelleen täsmälleen valitsemasi** – vahvistuksella, tallennetaan Steamiin heti. Uudelleen lukitseminen (kuten Steam Achievement Managerissa) poistaa myös avaamispäivän. Suojatut 🔒 saavutukset (vain pelin palvelin voi muuttaa niitä) jätetään pois. Automaattiajot eivät edelleenkään koskaan koske saavutuksiin itsestään.
- **Näin se toimii:** apuprosessilla on kaksi uutta tilaa, `--list-achievements` ja `--unlock` / `--lock` saavutusten nimillä; Steam näyttää pelin käynnissä olevana muutaman sekunnin, kun se lukee tai tallentaa.
- **Testit:** 8 uutta testiä (`test_achievement_view.py`), 272 yhteensä.

## [0.6.6] – 2026-12-19

### Lisätty – Ilmaispaketit: vain ilmaistarjoukset, demot todella pois
- **Vain ilmaistarjoukset (−100 %):** uusi suodatin jättää pois pelit, jotka ovat aina ilmaisia (ilmaiseksi pelattavat), ja pitää vain määräaikaiset lahjoitukset – ne, jotka lunastettuasi pidät ikuisesti. Sovellus kysyy Steam-kaupalta juuri ennen lunastusta (vastaukset säilyvät viikon välimuistissa tiedostossa `appdetails_cache.json`).
- **Demot todella pois:** kun *Demot* on pois käytöstä, Steamin haun läpi livahtavat demot tunnistetaan nyt kauppatiedoistaan ja jätetään myös pois. Molemmat suodattimet vain piilottavat paketteja eikä niitä koskaan tallenneta ohituksiksi, joten poistaminen käytöstä tuo kaiken takaisin.
- **Testit:** 5 uutta testiä (`test_cost_filter.py`), 264 yhteensä.

## [0.6.4] – 2026-12-19

### Turvallisuus – Steam-kirjautumisevästeet Windowsin tunnistetietojen hallintaan
- **Ei enää evästeitä selkotekstinä:** Windowsissa Ilmaispakettien kaksi Steam-evästettä (`sessionid`, `steamLoginSecure`) ovat nyt Windowsin tunnistetietojen hallinnassa (*Ohjauspaneeli › Tunnistetietojen hallinta › Windowsin tunnistetiedot*, merkintä `SteamIdleAutomation/FreePackagesCookies`) salattuina Windows-kirjautumisellasi. `config.json` säilyttää vain tyhjät kentät, joten kopioitu tai synkronoitu datakansio ei enää kanna Steam-kirjautumistasi.
- **Siirretään automaattisesti:** vanhemman version tiedostoon `config.json` jättämät evästeet siirretään sinne seuraavassa käynnistyksessä ja poistetaan tiedostosta. Molemmat ohjelmat käyttävät samaa merkintää, joten yksi kirjautuminen riittää. Kohdan *Tallenna evästeet* poistaminen käytöstä poistaa sen. macOS ja Linux säilyttävät toistaiseksi vanhan toiminnan.
- **Testit:** 7 uutta testiä (`test_credstore.py`), 259 yhteensä.

## [0.6.3] – 2026-12-19

### Lisätty – Suojatut saavutukset ja hyvityssuoja
- **Suojatut saavutukset ohitetaan:** joitakin saavutuksia voi myöntää vain pelin oma palvelin (Steam Achievement Manager kutsuu niitä nimellä *protected*). Sovellus lukee ne Steamin paikallisesta välimuistista (`appcache/stats/UserGameStatsSchema_<AppID>.bin`), ei enää yritä avata niitä ja laskee pelin valmiiksi, kun jäljellä on vain suojattuja. Luettelo näyttää ne muodossa `🔒 n`.
- **Hyvityssuoja:** Steam hyvittää pelin 14 päivän kuluessa ostosta, kun sitä on pelattu alle 2 tuntia. Pelit, jotka sovellus näkee ensimmäistä kertaa, jätetään nyt rauhaan, kunnes 14 päivää on kulunut tai 2 tuntia on täynnä, joten idlaus ei koskaan syö hyvitysaikaasi. Sovellus muistaa, milloin se näki kunkin pelin ensimmäisen kerran (`first_seen.json`, yhteinen molemmille ohjelmille); aivan ensimmäisellä käynnistyksellä jokainen peli lasketaan vanhaksi, joten mitään ei pidätellä. Ilmaisia lisenssejä ei lasketa, ja pelin käynnistäminen käsin toimii edelleen. Asetus: *Hyvityssuoja* (päällä), päivät ja tunnit säädettävissä.
- **Testit:** 8 uutta testiä (`test_refund_protected.py`), 252 yhteensä.

## [0.6.2] – 2026-12-19

### Lisätty – Ilmaispaketit: tarkistukset ennen lunastusta
- **Omistetut pelit suoraan Steam-tililtäsi:** yksi pyyntö Steamille (`/dynamicstore/userdata`) luettelee jokaisen omistamasi sovelluksen ja paketin sekä toivelistasi ja ohitettujen listasi. Jo omistamiasi paketteja ei enää edes yritetä. Asetus: *Omistetut Steam-tililtä* (päällä).
- **Ennakkotarkistus:** ennen lunastusta sovellus kysyy Steam-kaupalta, onko paketti DLC tai ääniraita, jonka peruspeliä et omista, tai onko se ilman kauppasivua tilillesi (aluelukko, poistettu). Ne ohitetaan heti ja tallennetaan syineen, joten ne eivät maksa yhtäkään noin 30 aktivoinnista / 90 minuuttia. Vastaukset säilyvät välimuistissa viikon (`appdetails_cache.json`). Asetus: *Ennakkotarkistus* (päällä).
- **Uudet suodattimet:** *Jätä pois ohitetuiksi merkityt pelit* (päällä) ja *Vain toivelista* (pois). Ne vain piilottavat paketteja eikä niitä tallenneta ohituksiksi, joten poistaminen käytöstä tuo kaiken takaisin.
- **Testit:** 9 uutta testiä (`test_store_userdata.py`), 244 yhteensä.

## [0.6.1] – 2026-12-19

### Lisätty – Portable-versiot Linuxille ja macOS:lle
- **Linuxin AppImage:** jokaisessa julkaisussa on nyt `SteamIdleAutomation-v…-Python-Tkinter-linux-x86_64-Portable.AppImage` ja `…-linux-arm64-Portable.AppImage` – yksi tiedosto, `chmod +x`, kaksoisnapsautus. Mitään ei asenneta; `.tar.gz` ja `.deb` säilyvät ennallaan.
- **macOS:n Portable-ZIP:** `…-Python-Tkinter-macos-arm64-Portable.zip` sisältää saman ad hoc -allekirjoitetun `SteamIdleAutomation.app`-sovelluksen kuin `.dmg` sekä lyhyen *First Launch* -ohjeen. Pura, säilytä missä tahansa, käynnistä (ensimmäisellä kerralla: oikea napsautus → *Avaa*).
- **Datakansio AppImagen vieressä:** AppImage toimii väliaikaiskansiosta, joka vaihtuu joka käynnistyksessä. Ohjelma käyttää nyt omana kansionaan sitä kansiota, jossa `.AppImage`-tiedosto on, joten *Datakansio → Ohjelman vieressä* ja sen viereen pantu `libsteam_api.so` toimivat.
- **Tarkistettu jokaisessa pull requestissa:** uusi tarkistus koostaa ja koekäyttää AppImagen (x86_64 + ARM64) ja macOS:n ZIP-tiedoston. 4 uutta testiä (`test_portable_builds.py`).

## [0.6.0] – 2026-12-19

### Korjattu – Ilmaispaketit: Steamin todellinen raja ja selkeät virheilmoitukset
- **Ei enää uudelleenkirjautumisen silmukkaa:** Steamin HTTP 403 tarkoittaa nyt *tämä paketti on estetty tililtäsi* (aluelukko tai poistettu käytöstä) eikä *kirjautunut ulos*. Ennen yksi tällainen paketti (esim. SubID 105502) sai sovelluksen uusimaan kirjautumisen tuhansia kertoja. Hätäjarru myös pysäyttää ketjun 3 istunnon uusimisen jälkeen 10 minuutin sisällä.
- **Steamin todellinen raja:** noin 30 ilmaista lisenssiä / 90 minuuttia, ei 50 tunnissa. Sovellus laskee omat aktivointinsa (yhteiset molemmille ohjelmille) ja pitää itse tauon ennen kuin Steam kieltäytyy. Asetukset: *Steamin raja: aktivointeja enintään* ja *ajassa (min)*, 0 = pois, vapaasti säädettävissä. Uudet asennukset alkavat arvoilla 30 / 90; olemassa olevat pitävät arvot 50 / 60, kunnes muutat niitä.
- **Kaikki 84 Steamin tuloskoodia:** jokainen vastaus lajitellaan ensin numeronsa mukaan (omistettu, raja, peruspeli puuttuu, ei saatavilla, väliaikainen, tili), ja huomautussarake näyttää Steamin viestin sovelluksen kielellä – sanasta sanaan, kun Steam lähettää virhesivun. Paketit, jotka vaativat peruspelin tai ovat aluelukittuja, ohitetaan heti sen sijaan, että niitä yritettäisiin uudelleen.
- **Pienempi loki:** kun lokitiedosto ylittää 10 Mt, se nimetään muotoon `.1` (enintään 3 vanhaa tiedostoa säilytetään).
- **Lokin rajat oman valintasi mukaan (Loki-välilehti):** jaa loki missä koossa tahansa tai ei koskaan, säilytä mikä tahansa määrä vanhoja osia (0 = kaikki, vanhin lähtee ensin). Vihje selittää, että ilman jakamista mitään ei poisteta automaattisesti ja vain ”Tyhjennä tiedosto” vapauttaa tilaa. ”Tyhjennä tiedosto” poistaa nyt myös vanhat osat; lokitaso siirtyi asetuksista Loki-välilehdelle.
- **Testit:** 21 uutta testiä (`test_claim_limits.py`), 231 yhteensä.

## [0.5.9] – 2026-12-18

### Lisätty – hakukenttä jokaisessa sarakkeessa
- **Haku saraketta kohti:** jokaisessa taulukossa on nyt hakukenttärivi aivan sarakeotsikoiden kohdalla – kirjoita kohtaan *Nimi*, *AppID*, *Peliaika*, *Tila* … ja vain osuvat rivit jäävät. Useat kentät toimivat yhdessä.
- **Pieni hakukieli:** pelkkä teksti (kirjainkoolla ja sanajärjestyksellä ei ole väliä), `!demo` piilottaa osumat, `>20`, `<5`, `>=`, `<=`, `=` ja `5..10` vertaavat solun ensimmäistä lukua (tunnit, %, saavutukset), `a | b` löytää kumman tahansa. *Esc* tyhjentää kentän; aktiiviset kentät korostetaan.
- **Missä:** kirjastotaulukko (⏱ Peliaika / 🏆 Saavutukset) ja 🎁 Ilmaispaketit-taulukko. Käynnissä olevat pelit päivittyvät edelleen, kun suodatin on asetettu; *#*-sarake pitää koko luettelon sijainnin.
- **Testit:** 10 uutta testiä (`test_column_filter.py`), 209 yhteensä.

## [0.5.8] – 2026-12-18

### Lisätty – Yhdistetty asennusohjelma Windowsille
- **Yksi asennusohjelma molemmille ohjelmille:** uusi `SteamIdleAutomation-v…-Combo-Setup.exe` asentaa Python/Tkinterin ja Flutter/Dartin yhdellä kertaa. Kummallakin ohjelmalla on edelleen oma nimensä, kansionsa, Käynnistä-valikon kohtansa, asennuksen poistonsa ja päivitystarkistuksensa – yhdistetty asennusohjelma vain suorittaa kaksi tavallista asennusohjelmaa peräkkäin hiljaisesti.
- **Myös päivittäjä:** uudelleen käynnistettynä se päivittää jo asennetut ohjelmat olemassa olevaan kansioonsa ja samoille käyttäjille. *Valmiina*-sivu näyttää, mitä tapahtuu, esim. *päivitys 0.5.7 → 0.5.8* tai *uusi asennus*.
- **Valitse:** molemmat on valittu; poista valinta siitä, jota et halua. Työpöydän kuvakkeet ja *Käynnistä asennuksen jälkeen* ovat valinnaisia.
- **Jokainen asennusohjelma on myös päivittäjä:** Python/Tkinter- ja Flutter/Dart-asennusohjelmat huomaavat nyt olemassa olevan asennuksen ja kysyvät vain tarpeellisen – ei enää lisenssi-, kansio-, Käynnistä-valikko- tai tehtäväsivuja. Ne pitävät kansion, pikakuvakkeet ja asennustavan, sulkevat käynnissä olevan ohjelman ja näyttävät *Päivitys 0.5.7 → 0.5.8* ennen päivittämistä paikallaan. Asetukset ja edistyminen säilyvät.
- **Tarkistettu jokaisessa pull requestissa:** Windows-testi koostaa yhdistetyn asennusohjelman sijaisasennusohjelmilla, suorittaa sen kahdesti (asennus, päivitys) ja tarkistaa, että kahdessa kansiossa on kaksi erillistä ohjelmaa.

## [0.5.7] – 2026-12-18

### Lisätty – Puhelinkaukosäädin
- **Ohjaus puhelimesta:** *Asetukset → Puhelinkaukosäädin*. Ota se käyttöön, skannaa QR-koodi, ja puhelimen selain näyttää yleiskatsauksen: edistyminen, jäljellä oleva aika, käynnissä olevat pelit ja käynnistys/pysäytys kohdille ⏱ Peliaika, 🏆 Saavutukset ja 🎁 Ilmaispaketit.
- **Kuin sovellus aloitusnäytöllä:** iPhone *Jaa → Lisää Koti-valikkoon*, Android *Asenna sovellus*. Tumma Steam-ilme, englanti ja saksa.
- **Luettelot ja yksittäiset pelit:** Peliaika, Saavutukset ja Ilmaispaketit hakuineen ja suodattimineen; käynnistä tai pysäytä yksi peli napautuksella; muuta rinnakkaisten pelien määrää; lue lokia.
- **Ilmoitukset:** ajo alkoi, valmistui tai pysäytettiin, peli saavutti tavoitteensa, paketteja lisätty.
- **Turvallinen:** oletuksena pois käytöstä. Jokainen pyyntö vaatii 8-merkkisen parikoodin; 10 väärää koodia lukitsee kyseisen osoitteen minuutiksi; *Uusi koodi* katkaisee jokaisen puhelimen yhteyden. Saavutukset käynnistyvät vasta puhelimessa annetun vahvistuksen jälkeen. Liikkeellä: Tailscale.
- **Yksi kaukosäädin molemmille ohjelmille:** Python/Tkinter ja Flutter/Dart tarjoavat saman sivun ja saman API:n.
- **Valmiina natiiville sovellukselle:** dokumentoitu, versioitu API (`docs/REMOTE_API.md`), jossa on ominaisuusluettelo, tapahtumasyöte push-ilmoituksille ja QR-muoto, jonka sovellus osaa lukea.
- **Testit:** 13 uutta testiä (`test_remote_server.py`), 191 yhteensä.

## [0.5.6] – 2026-12-18

### Korjattu – Yksi luettelo käynnistysjärjestyksessä ja tilavälilehdet Saavutuksille
- **Ei piilotettuja pelejä käynnistyksessä:** tavoitepeliajan kanssa vain Steamin todelliset tunnit ratkaisevat, mikä on valmis. Aiemmassa ajossa tiedostoon `done.json` kirjatut pelit näkyivät avoimina, mutta ne ohitettiin hiljaa käynnistyksessä (esimerkiksi 30 peliä, joilla oli 25.x / 26 h).
- **Yksi luettelo, ylhäältä alas:** ⏱ Peliajassa käynnissä olevat, odottavat ja avoimet pelit jakavat yhden luettelon valitussa järjestyksessä. Käynnissä oleva peli ei enää hyppää ylimpään lohkoon; se on siinä, mihin sen tunnit sen asettavat, ja nousee elävästi.
- **Saavutusten välilehdet:** *Kaikki / Avoinna / Valmis / Tarkistettu – suojattu / Ohitettu* taulukon yläpuolella, kuten Ilmaispakettien välilehdet. Ne korvaavat erillisen *Näytä lista* -ikkunan.
- **Ilmaispaketit:** *Ohitettu*-linkki avaa *Ohitettu*-välilehden erillisen ikkunan sijaan; *Yritä hylättyjä uudelleen* on välilehtien vieressä.
- **Testit:** 178 yhteensä.

## [0.5.5] – 2026-12-18

### Lisätty ja korjattu – Peliajan järjestys ja luotettava pysäytys tavoitteeseen
- **Järjestys ⏱ Peliajalle:** uusi *Järjestys*-kenttä taulukon yläpuolella: *vähiten aikaa jäljellä ensin* (oletus – lähimpänä tavoitetta olevat pelit käynnistyvät ensin), *eniten aikaa jäljellä ensin*, *nimi A → Z / Z → A* ja *satunnainen* (painikkeella *Sekoita uudelleen*). Se lajittelee taulukon ja käynnistysjonon samalla tavalla ja tallennetaan nimellä `playtime_order`.
- **Odottavat pelit näkyvät todellisessa käynnistysjärjestyksessä:** taulukko luetteli ne nimen mukaan, joten seuraavat pelit näyttivät satunnaisilta. Seuraavaksi käynnistyvä peli on nyt aina ylimpänä.
- **Uudet pelit pitävät järjestyksen:** automaattisen päivityksen löytämät pelit asettuvat valittuun järjestykseen sen sijaan, että ne lisättäisiin loppuun.
- **Ei koskaan tavoitteen yli:** odottavat pelit saavat tuoreen peliaikansa jokaisessa päivityksessä, joten muualla peliaikaa saanut peli ei käynnisty uudelleen vanhalla, liian pitkällä jäljellä olevalla ajallaan. Tavoitteen jo saavuttaneet pelit pudotetaan eikä niitä koskaan käynnistetä.
- **Testit:** 12 uutta testiä (`test_playtime_order.py`), 175 yhteensä.

## [0.5.4] – 2026-12-18

### Korjattu – koko kirjasto löytyy taas (yli 1 500 nimikettä noin 600:n sijaan)
- **Steamin uusi välimuistimuoto:** viimeaikaiset Steam-asiakasohjelmat eivät enää pidä paikallista sovellusluetteloa yhdessä tiedostossa (`appcache/appinfo.vdf`) vaan 256 pienessä tiedostossa (`appcache/appinfo/appinfo_00.vdf` … `appinfo_ff.vdf`). Sovellus ei tuntenut tätä muotoa, ei löytänyt paikallisia nimikkeitä ja näytti vain sen, minkä Steam Web API palauttaa (noin 600 omistettua ja pelattua peliä). Ilmaiset lisenssit, pelaamattomat ilmaiseksi pelattavat pelit, työkalut ja ohjelmistot paikallisesta Steam-asiakasohjelmasta ovat palanneet.
- Vanhemmat Steam-asiakasohjelmat, joissa on yksi tiedosto, toimivat edelleen.
- **Testit:** 2 uutta testiä, 163 yhteensä.

## [0.5.3] – 2026-12-18

### Lisätty – oma ohjelma omalla nimellä, muutoslokilla ja päivitystarkistuksella
- **Selkeä nimi kaikkialla:** ikkunan otsikossa, Windowsin *Sovelluksissa ja ominaisuuksissa*, Käynnistä-valikossa ja työpöydän pikakuvakkeessa lukee nyt *Steam Idle Automation v0.5.3 (Python/Tkinter)*. Vanhat pikakuvakkeet nimeltä *(Python)* korvataan päivityksessä.
- **Oma muutosloki:** tämä tiedosto. Flutter/Dart-ohjelmalla on omansa (`CHANGELOG-Flutter.md`).
- **Päivitystarkistus:** käynnistyessään sovellus etsii uudempaa julkaisua ja näyttää vain tämän ohjelman muutokset. *Päivitä nyt* lataa ja käynnistää sen oman asennusohjelman; Portable-kopiot avaavat lataussivun. Asetukset: *Etsi uudempaa versiota käynnistyksessä* ja *Tarkista päivitykset nyt*.
- **Uudet tiedostonimet:** `…-Python-Tkinter-Setup.exe`, `…-Python-Tkinter-Portable.exe`, `…-Python-Tkinter-macos-arm64.dmg`, `…-Python-Tkinter-linux-….tar.gz/.deb`.
- **Testit:** 7 uutta testiä (`test_updater.py`), 161 yhteensä.

## [0.5.2] – 2026-12-16

### Korjattu – siistit Windows-paketit, todelliset saavutusmäärät ja oikea versionumero
- **Python ja Flutter eivät enää korvaa toisiaan:** molemmat Windows-asennusohjelmat käyttivät samaa AppId:tä, kansiota ja pikakuvakkeen nimeä, joten toisen asentaminen korvasi toisen ja pikakuvake saattoi käynnistää väärän sovelluksen. Python-versiolla on nyt oma AppId, kansio ja pikakuvake *Steam Idle Automation (Python)*; Flutter-versio asentuu nimellä *Steam Idle Automation (Flutter)* ja poistaa vanhat Python-jäänteet kansiostaan.
- **Selkeät tiedostonimet:** `…-Flutter-Setup.exe`, `…-Flutter-Portable.zip`, `…-Python-Setup.exe` ja `…-Python-Portable.exe`.
- **Saavutusmäärät latautuvat koko kirjastolle:** Flutter-sovellus kysyi Steamiltä kerran peliä kohti (noin 1 800 pyyntöä yhtä aikaa); Steam jarrutti useimpia, ja ne pelit jäivät tilaan *avoinna (?)*. Nyt se kysyy 100 peliä pyyntöä kohti kuten Python-sovellus, yrittää jarrutettuja pyyntöjä uudelleen kasvavin tauoin, ja pelit ilman saavutuksia (dedikoidut palvelimet, työkalut) tunnistetaan sellaisiksi.
- **Oikea versio kaikkialla:** ikkunan otsikko ja sivupalkki näyttivät kiinteää tekstiä *v2.2* / *v2.3*; versio tulee nyt yhdestä vakiosta.
- **Testit:** 2 uutta Flutter-testiä (`ach_counts_test.dart`), 43 yhteensä.

## [0.5.0] – 2026-12-15

### Lisätty – Python-sovellus: luettelon järjestys, tilavälilehdet ja napsautettavat ruudut Ilmaispaketeille
- **Luettelon järjestys** samoilla 8 vaihtoehdolla kuin Flutter-sovelluksessa: saavutukset (eniten/vähiten ensin), nimi A–Z / Z–A, AppID (uusin/vanhin ensin), tila ja satunnainen. Se vain lajittelee uudelleen jo ladatun – ei uutta kauppahakua.
- **Tilavälilehdet** Ilmaispaketit-taulukon yläpuolella: *Kaikki*, *Avoinna*, *Lisätty* ja *Ohitettu*, kukin lukumäärineen.
- **Napsautettavat ruudut:** *Osumat* näyttää kaikki, *Lisätty* hyppää lisättyihin, *Aikaa jäljellä* avoimiin.
- **Erillinen kauppahaun järjestys** (osuvuus, uusimmat, parhaat arvostelut) tallennetaan nimellä `free_store_sort_by`. Vanhat asetukset siirtyvät automaattisesti, joten molemmat sovellukset lukevat nyt `free_sort_by`-arvoa samalla tavalla (luettelon järjestys).
- **Tallennus säilyttää toisen sovelluksen asetukset:** Python-sovellus ei enää pudota avaimia, jotka vain Flutter-sovellus tuntee, kun se tallentaa tiedoston `config.json`.
- **Testit:** 8 uutta testiä (`test_free_view.py`), 154 Python-testiä yhteensä.

## [0.4.1] – 2026-12-14

### Korjattu
- **Suurennetun ikkunan sulkupainikkeen läpi meneminen Windows 10/11:n HiDPI- ja moninäyttökokoonpanoissa (`src/steam_idle/app.py`):**
  - Otettiin käyttöön Windowsin natiivi **Per-Monitor V2 DPI Awareness** (`SetProcessDpiAwarenessContext(DPI_AWARENESS_CONTEXT_PER_MONITOR_AWARE_V2)` varamenettelyineen) ennen `tk.Tk()`-luontia ja skaalattiin ikkunan mitat ja taulukon rivikorkeudet siististi funktiolla `get_ui_scale()`. Tämä poistaa Windows 10/11:n sekalaisen DPI:n osumavirheen, jossa suurennetun ikkunan oikean yläkulman **X**-painikkeen napsautus saattoi mennä läpi ja sulkea sen takana olevan suurennetun ikkunan (esim. selaimen), ja tekee käyttöliittymästä terävän 4K/HiDPI-näytöillä.
  - Lisättiin uudelleentulon esto (`_closing`) ja 50 ms viivästetty `root.destroy()` funktioon `on_close()`, joten Windows saa aina käsiteltyä `WM_NCLBUTTONUP` / `WM_SYSCOMMAND(SC_CLOSE)` -tapahtumaketjun ikkunassamme ennen sen poistamista näkyvistä.

## [0.4.0] – 2026-12-14

### Lisätty ja parannettu
- **Ilmaispaketit → Peliaika ja Saavutukset, reaaliaikainen siirto (`src/steam_idle/app.py`, `src/steam_idle/i18n.py`):**
  - Jokainen **🎁 Ilmaispaketit**-säikeen onnistuneesti lunastama paketti — tuli se sitten jatkuvasta eräketjusta, varhaisesta odotusajan koettelusta tai yhden paketin lunastuksesta oikealla napsautuksella — siirretään nyt **heti reaaliajassa (0 ms)** suoraan kohtaan `self.games` ja sekä **⏱ Peliaika**- että **🏆 Saavutukset**-yleistaulukoihin, tunnuslukuihin ja aika-arvioihin (myös kun Peliaika/Saavutukset eivät ole käynnissä, odottamatta käsin tehtyä uudelleenlatausta tai Steamin Web API -välimuistia).
  - Käynnissä olevat **⏱ Peliaika**- ja **🏆 Saavutukset**-ajastimet saavat juuri lunastetun pelin suoraan eläviin jonoihinsa (Saavutusten voimassa olevaa järjestystä noudattaen); joutilaat **⏸ Valmiustila**-ajastimet heräävät automaattisesti lyhyen 2,5 s:n lisenssiviiveen jälkeen, jotta paikallinen Steam-asiakasohjelma on rekisteröinyt uuden lisenssin ennen `SteamAPI_Init`-kutsua.
  - `_merge_live_library()` säilyttää juuri siirretyt reaaliaikaiset pelit Steam Web API:n jäljessä laahaavien vastausten yli, joten juuri lunastettu peli ei koskaan välky pois, ja pelkät SubID-tuonnit ajastavat automaattisesti kirjaston täsmäytyksen taustalla.

## [0.3.9] – 2026-12-14

### Lisätty ja parannettu
- **Tumma Windows 10/11:n otsikkopalkki, joka pysyy tummana ilman kohdistusta (`src/steam_idle/app.py`):**
  - Otettiin käyttöön Windowsin natiivit DWM-määritteet (`DWMWA_USE_IMMERSIVE_DARK_MODE`, `DWMWA_CAPTION_COLOR = #171a21`, `DWMWA_TEXT_COLOR`, `DWMWA_BORDER_COLOR`) pääikkunassa ja jokaisessa valintaikkunassa (`tk.Toplevel`), mikä poistaa kirkkaan valkoisen yläpalkin, kun ikkuna menettää kohdistuksen.
- **Siistit pudotusvalikot ilman tarttuvaa sinistä korostusta (`src/steam_idle/app.py`):**
  - Muotoiltiin `TCombobox`-elementin `selectbackground` / `selectforeground` tummaan kenttäteemaan sopiviksi ja tyhjennetään tekstivalinta automaattisesti `<<ComboboxSelected>>`-tapahtuman jälkeen jokaisessa pudotusvalikossa (Saavutusten järjestys, Ilmaispakettien lajittelu, Asetukset, virheenkorjaustaso jne.).
- **Yhden kohteen käynnistys ja lunastus oikealla napsautuksella kaikissa 3 tilassa (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`, `src/steam_idle/i18n.py`):**
  - **⏱ Peliaika:** Napsauta mitä tahansa peliä oikealla → **▶ Idlaa tätä peliä nyt** (aloittaa keskitetyn yhden pelin ajon tai nostaa sen aivan aktiivisen peliaikajonon kärkeen kutsulla `enqueue_games(..., front=True)`).
  - **🏆 Saavutukset:** Napsauta mitä tahansa peliä oikealla → **🏆 Avaa tämän pelin saavutukset nyt** (alkaa heti tai nousee aktiivisen saavutusjonon kärkeen).
  - **🎁 Ilmaispaketit:** Napsauta mitä tahansa pakettia oikealla → **➕ Lunasta tämä paketti nyt** (selvittää tarvittaessa SubID:n, lunastaa suoraan taustalla, päivittää elävän taulukon ja tiedoston `claimed_free.json` ja herättää käynnissä olevat Peliajan/Saavutukset).

## [0.3.8] – 2026-12-14

### Lisätty – Ensimmäinen vakaa monialustainen julkaisu (Windows x64, macOS Apple Silicon ARM64, Linux x86_64 ja ARM64)
- **Täysi tuki: macOS Apple Silicon (ARM64) ja Linux (x86_64 + ARM64):**
  - **Monialustainen Steamworks-haku (`src/steam_idle/steamworks.py`):** Löytää ja tarkistaa automaattisesti natiivit Steamworks-kirjastot, jotka vastaavat käyttöjärjestelmää ja suoritinarkkitehtuuria — **Windows** PE64 `steam_api64.dll`, **macOS** Mach-O `arm64` / Universal2 `libsteam_api.dylib` (menee siististi myös `.app`- ja Unityn `.bundle`-puihin) ja **Linux** ELF64 (`x86_64` ja `aarch64`) `libsteam_api.so`.
  - **Monialustaiset Steam-kansiot, asetukset ja siivous (`src/steam_idle/library.py`, `src/steam_idle/config.py`, `src/steam_idle/cleanup.py`, `src/steam_idle/steam_login.py`):**
    - Löytää Steamin automaattisesti **macOS:ssä** (`~/Library/Application Support/Steam`) ja **Linuxissa** (natiivi `~/.steam/steam`, `~/.local/share/Steam` sekä **Flatpak**- ja **Snap**-asennukset).
    - Käyttöjärjestelmän omat asetuspolut (`~/Library/Application Support/Steam Idle Automation` macOS:ssä, `$XDG_CONFIG_HOME/steam-idle-automation` Linuxissa, macOS:n `.app`-paketit huomioiva `app_dir()`).
    - Monialustainen Steam-asiakasohjelman tunnistus (`pgrep`) ja hallittu **Käynnistä Steam uudelleen** macOS:ssä (`Steam.app`) ja Linuxissa (natiivi ja Flatpak).
    - Laajennettu Chromium/Chrome/Edge/Brave/Vivaldi-miniselaimen haku macOS:ssä ja Linuxissa sekä turvallinen vanhentuneiden profiilien siivous POSIX-järjestelmissä.
  - **Tkinter-käyttöliittymän viimeistely macOS:ssä ja Linuxissa (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`, `start.sh`):**
    - macOS:n natiivi oikea napsautus (`<Button-2>` ja `Ctrl+Click`), sulava vieritys macOS:n ohjauslevyllä ja Linuxin X11:n `<Button-4>`/`<Button-5>`-hiirirullalla kaikkialla, käyttöjärjestelmään sopivat kirjasimet, PNG-ikkunakuvakkeet (`root.iconphoto`), alustasta riippumattomat `dll_missing`-viestit ja suoritettava `start.sh`-lähdekoodikäynnistin.
- **Automaattinen monialustainen paketointi ja CI 4 käyttöjärjestelmällä (`packaging/make_icon.py`, `packaging/build.py`, `.github/workflows/tests.yml`, `.github/workflows/release.yml`):**
  - Pelkkää vakiokirjastoa käyttävä kuvakegeneraattori, joka tuottaa tiedostot `assets/icon.ico`, `assets/icon.png` (256×256) ja Applen `assets/icon.icns` (16–512 px).
  - Jokainen julkaisu koostaa, koekäyttää ja julkaisee nyt **8 tiedostoa** 4 natiivilla GitHub Actions -koneella (`windows-latest`, `macos-latest`, `ubuntu-latest`, `ubuntu-24.04-arm`):
    - **Windows x64:** `SteamIdleAutomation-v0.3.8-portable.exe` ja `SteamIdleAutomation-v0.3.8-setup.exe`
    - **macOS Apple Silicon (ARM64):** `SteamIdleAutomation-v0.3.8-macos-arm64.dmg` (ad hoc -allekirjoitettu `.app`-paketti + `Applications`-symlinkki + ensikäynnistyksen ohje)
    - **Linux x86_64:** `SteamIdleAutomation-v0.3.8-linux-x86_64.tar.gz` (Portable + `install.sh` / `uninstall.sh` / `.desktop`) ja `SteamIdleAutomation-v0.3.8-linux-amd64.deb`
    - **Linux ARM64:** `SteamIdleAutomation-v0.3.8-linux-arm64.tar.gz` (Portable + `install.sh` / `uninstall.sh` / `.desktop`) ja `SteamIdleAutomation-v0.3.8-linux-arm64.deb`
    - **Lähdekoodin ZIP ja GHCR-paketti:** `steam-idle-automation-0.3.8.zip` ja `ghcr.io/rheinwolf/steam-idle-automation:0.3.8`

## [0.3.7] – 2026-12-14

### Korjattu
- **Saavutustaulukko ja käynnistysjono vastaavat nyt toisiaan 1:1 (ei hyppimistä, kun napsautat Käynnistä) (`src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Ennen pelit, jotka olivat jo tiedostossa `achievements_done.json` mutta joilla oli vielä jäljellä palvelimen suojaamia / DLC-saavutuksia (esim. `244 / 1001`), näkyivät yhä tilassa **`○ avoinna`** **🏆 Saavutukset**-taulukon kärjessä ennen Käynnistä-painikkeen napsauttamista — ja ne ohitettiin käynnistettäessä, jolloin koko luettelo hyppäsi aivan toisiin peleihin ja pysäytettäessä takaisin.
  - Nämä jo käsitellyt nimikkeet saavat nyt oman selkeän tilansa **`✔ tarkistettu (suojattu)`** (`ROW_CHECKED`) heti aidosti avoimien nimikkeiden alle, joten ennen käynnistystä näkyvät avoimet rivit vastaavat funktiota `select_achievement_games()` 1:1 (täsmälleen valitussa järjestyksessä) eivätkä koskaan hypi käynnistettäessä tai pysäytettäessä, ja **Valmis**-tunnuslukukortti vastaa täsmälleen jäljellä olevaa määrää.
- **Oikean napsautuksen valikko yleiskatsauksen taulukossa (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`):**
  - Minkä tahansa pelin, jonka tila on **`✔ tarkistettu (suojattu)`** / **`✔ valmis`**, oikea napsautus kohdassa **🏆 Saavutukset** tarjoaa vaihtoehdon **↻ Tarkista saavutukset uudelleen** (poistaa sen tiedostosta `achievements_done.json` ja lisää sen jonoon, jos Saavutukset on käynnissä) sekä **🌐 Avaa Steam-kaupan sivu** ja **📋 Kopioi AppID**.

## [0.3.6] – 2026-12-14

### Lisätty
- **Säädettävä saavutusten avaus- ja yleiskatsausjärjestys (`src/steam_idle/config.py`, `src/steam_idle/scheduler.py`, `src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Uusi **Järjestys**-pudotusvalikko aivan **🏆 Saavutukset**-taulukon yläpuolella (ja synkronoituna kohdassa **Asetukset → Lisät**), tallennettu nimellä `achievements_order` tiedostoon `config.json`, tukee **7 lajittelutapaa**:
    - **📈 Edistyminen (lähimpänä 100 %:a)** *(oletus)*
    - **🏆 Eniten saavutuksia ensin (suuri → pieni)** — peleistä, joissa on eniten palkintoja, niihin, joissa on vähiten
    - **🏆 Vähiten saavutuksia ensin (pieni → suuri)**
    - **🎯 Eniten avaamattomia saavutuksia ensin**
    - **🔤 Nimi (A → Ö)** ja **🔤 Nimi (Ö → A)**
    - **🎲 Satunnainen** — pysyy samana päivitysten yli; oma painike **🔀 Sekoita uudelleen** luo napsautettaessa uuden satunnaisen järjestyksen
  - **Jonon elävä uudelleenjärjestys ja täsmällinen taulukon synkronointi:** Järjestyksen muuttaminen (tai painikkeen **🔀 Sekoita uudelleen** napsauttaminen) päivittää heti yleistaulukon, jonon esikatselun ja minkä tahansa **käynnissä olevan** Saavutukset-jonon (`Scheduler.reorder_pending`) keskeyttämättä aktiivisia pelejä; juuri lunastetut/löydetyt pelit asettuvat automaattisesti valittuun järjestykseen, ja odottavat rivit näkyvät täsmälleen suoritusjärjestyksessä.

## [0.3.5] – 2026-12-14

### Korjattu
- **Epäonnistuneet satunnaiset järkevyys- ja odotusajan koettelut palaavat heti alkuperäiselle sijalleen (ei jumittuneita vihreitä rivejä) (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Ennen funktion `run_deep_sanity_probe()` satunnaiset koettelut lähettivät tilan `CLAIM_CLAIMING` (kiinnittäen paketin vihreänä **🎁 Ilmaispaketit**-luettelon kärkeen) eivätkä koskaan palauttaneet sitä koettelun epäonnistuessa, joten hylättyjä satunnaisia koetteluja kasautui pysyvästi luettelon kärkeen odotusaikojen yli.
  - Epäonnistuneet satunnaiset koettelut (`CLAIM_ERROR` / `CLAIM_RATE_LIMITED`) ja epäonnistuneet taustan odotusajan koettelut syvältä luettelosta lähettävät nyt heti tilan `"waiting"`, jolloin jokainen hylätty koettelu palaa täsmälleen alkuperäiselle lajitellulle sijalleen (`○ Odottaa`) kiinnittymättä kärkeen.
  - Poistettiin apuprosessin ja käyttöliittymän kilpailutilanne funktiosta `_upsert_free_row(..., update_state=False)`, joten jonossa oleva `CLAIM_CLAIMING`-piirto ei voi enää korvata tilaa, jonka apuprosessi on jo palauttanut arvoon `"waiting"`, ja tyhjennettiin jäljelle jääneet `CLAIM_CHECKING` / `CLAIM_CLAIMING` -tilat, kun odotusajan jälkeen käynnistetään uudelleen tai ketju pysäytetään.
- **Selkeämmät tilavärit Ilmaispaketit-taulukossa (`src/steam_idle/app.py`):**
  - **Lämmin meripihka (`#f0b429`)** on nyt käynnissä oleville pyynnöille (`⏳ Tarkistetaan…` / `▶ Lisätään…`), kun taas **vihreä (`#a4d007`)** on varattu vain paketeille, jotka **todella lisättiin** (`✔ Lisätty`) — näin käynnissä olevat koettelut eivät näytä lisätyiltä paketeilta.

## [0.3.4] – 2026-12-14

### Parannettu
- **Satunnainen koettelu koko luettelosta vähintään 3 estetyn ilmaispaketin ryppäitä vastaan (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Ennen kuin 3 peräkkäisen Steamin hylkäyksen (`HTTP 500`) jälkeen siirrytään 50/h-odotusaikaan, lunastaja kokeilee nyt enintään **2 uutta satunnaista pakettia** **koko** jäljellä olevasta luettelosta (joka yrityksellä aivan uusi satunnainen paketti, ei koskaan aiemmin kokeiltuja).
  - Jos satunnainen paketti onnistuu (`CLAIM_OK`), on 100-prosenttisen varmaa, että Steam **ei** ole odotusajassa: kaikki 3 peräkkäistä epäonnistumista lasketaan heti kohti niiden 3 kerran automaattisen ohituksen rajaa, ja lunastus jatkuu ilman väärää odotusaikaa — vaikka 3, 10 tai useampi aluelukittu / ikärajoitettu paketti olisi peräkkäin aivan luettelon kärjessä (ja vaikka satunnainen koettelu nro 1 sattuisi huonolla onnella toiseen estettyyn!).
  - Myös odotusajan automaattiset koettelut ottavat satunnaisnäytteitä koko odottavasta luettelosta, joten mikään kärjen rypäs ei voi enää viivyttää odotusajan varhaista päättymisen havaitsemista.
- **Siistimpi `debug_log.py`:n asetusyhteenveto:** Tarkennettiin `sessionid=` / `steamLoginSecure=` -peittämisen säännöllistä lauseketta, joten siistittyjä paikkamerkkejä, kuten `free_sessionid=<set len=24>`, ei kirjoiteta kahdesti uudelleen, mutta jokainen oikea tunnistetieto peitetään edelleen.

## [0.3.3] – 2026-12-14

### Lisätty
- **Ilmaispakettien ohitus käsin oikean napsautuksen valikosta (`src/steam_idle/app.py`, `src/steam_idle/virtual_table.py`, `src/steam_idle/freepackages.py`):**
  - Minkä tahansa rivin oikea napsautus kohdassa **🎁 Ilmaispaketit** valitsee sen heti ja avaa tumman Steam-tyylisen valikon, jossa on **⏭ Ohita paketti** (tai **↻ Kumoa ohitus**, jos se on jo ohitettu), **🌐 Avaa Steam-kaupan sivu** ja **📋 Kopioi AppID / SubID**.
  - **Toimii elävästi myös odotusajan ollessa käynnissä:** Säieturvallinen kerros synkronoi käsin tehdyt ohitukset suoraan käynnissä olevaan Ilmaispaketit-ketjuun / odotusajan koettelusilmukkaan, joten jumittunut paketti ohitetaan heti seuraavassa koettelussa ilman pysäyttämistä tai uudelleenkäynnistystä.
  - **Oma luokka ”👤 Ohitettu käsin” (`SKIP_CAT_MANUAL`):** Tallennetaan tiedostoon `claimed_free.json`, näytetään päätaulukossa oikein muodossa *Ohitettu – Ohitettu käsin* (myös uudelleenkäynnistyksen jälkeen) ja luetellaan omassa värillisessä luokassaan ja suodattimessaan napsautettavassa **`X ohitettu ↗`** -tietoikkunassa (jossa yhden napsautuksen **↻ Yritä valittua uudelleen**).

## [0.3.2] – 2026-12-14

### Parannettu
- **Aina näkyvät, suuremmat ja kontrastikkaat vierityspalkit jättiläisluetteloille (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`):**
  - **Vetimen vähimmäiskoko 10 % (`MIN_THUMB_FRACTION = 0.10`):** Vaikka kohdassa **🎁 Ilmaispaketit** olisi 25 000–100 000 riviä tai enemmän, vedettävä kahva pysyy reilun kokoisena (noin 35–45 px) sen sijaan, että kutistuisi mikroskooppiseksi 1–2 px:n siivuksi, ja kattaa koko luettelon tasaisesti riviltä 1 aivan viimeiseen riviin.
  - **Pysyvä, leveämpi (noin 19 px) ja kontrastikas tyyli:** Teräksensininen kahva (`#5a84ab`, 3 tartuntaviivaa, kirkastuu sävyihin `#7cc7f4` / `#66c0f4` osoitettaessa/vedettäessä) tummalla `#12161d`-uralla — ei koskaan sulaudu paneeliin tai piiloudu itsestään.
  - **Leikkautumaton asettelu kaikkialla:** Pystyvierityspalkit asetellaan ensin (`side="right"`) kohdissa `VirtualTable`, Asetukset, Ohitettu-ikkuna ja jonoikkunat, ja Loki-välilehden itsestään piiloutuva `ScrolledText`-vierityspalkki korvattiin samalla pysyvällä `ttk.Scrollbar`-palkilla.

## [0.3.1] – 2026-12-14

### Lisätty
- **Lunastuskelvottomien / aluelukittujen ilmaispakettien automaattinen ohitus 3 vahvistetun hylkäyksen jälkeen (`src/steam_idle/freepackages.py`):**
  - Jos yksittäinen ilmaispaketti epäonnistuu itsekseen Steam-virheeseen (esim. `HTTP 500` aluerajoituksen, ikärajan tai rikkinäisen lisenssin takia) **3 kertaa** (säädettävissä kohdassa `Ohita automaattisesti epäonnistumisten jälkeen`, `0 = pois`, **Asetukset → Ilmaispaketit**), se ohitetaan automaattisesti ja tallennetaan tiedostoon `claimed_free.json`, joten se ei enää tuki jonon kärkeä.
  - **100-prosenttisesti turvallinen odotusajan suhteen:** Hylkäyksiä lasketaan **vain**, kun myöhempi lunastus samassa ajossa onnistuu (`CLAIM_OK`), mikä todistaa, ettei Steam ole 50/h-odotusajassa — todellisen odotusajan aikana yhdessä hylättyjä kelvollisia paketteja ei koskaan ohiteta väärin. Yksittäisten epäonnistumisten uusintayritykset lomitetaan turvallisesti toimivien pakettien kanssa, ja odotusajan koettelut kiertävät aiemmin epäonnistuneiden ohi, joten mikään rikkinäinen paketti ei voi viivyttää varhaista havaitsemista.
- **Napsautettava ”Ohitettu ↗” -tietoikkuna kohdan ”Lisätty” alla (`src/steam_idle/app.py`):**
  - **`X ohitettu ↗`** -kohdan napsauttaminen suoraan **Lisätty**-kortin alla kohdassa **🎁 Ilmaispaketit** avaa haettavan ja luokittain suodatettavan yleiskatsauksen, joka luettelee **jokaisen** ohitetun paketin sekä sen AppID:n/SubID:n, luokan (**✖ Hylätty (3×)**, **🔒 Peruspeli puuttuu**, **– Ei ilmaista SubID:tä**, **● Jo omistettu**), tarkan syyn ja aikaleiman.
  - Mukana **kaksoisnapsautus / `Enter`** paketin Steam-kaupan sivun avaamiseen sekä yhden napsautuksen painikkeet **↻ Yritä valittua uudelleen** ja **↻ Yritä kaikkia hylättyjä uudelleen**.

## [0.3.0] – 2026-12-14

### Lisätty
- **Säädettävä jatkuva virheenkorjausloki (`src/steam_idle/debug_log.py`):**
  - **Kolme lokitasoa** valittavissa kohdassa **Asetukset → Lisät** ja suoraan **📜 Loki**-välilehden työkalupalkissa (tulee voimaan heti ja säilyy tiedostossa `config.json`):
    - **Pois (`off`):** Ei kirjoita levylle yhtään mitään (lokitiedostoa ei luoda).
    - **Vain tärkeät (`important`, oletus):** Kirjaa istunnon alun ja lopun, asetusten/tallennuksen muutokset, kirjaston lataukset, käynnistykset/pysäytykset/valmiustilat/yhteenvedot, varoitukset, virheet ja käsittelemättömät poikkeukset.
    - **Kaikki (`all`):** Täysi diagnostiikka jokaisesta alijärjestelmästä (`app`, `config`, `ui`, `lib`, `sched`, `pool`, `worker --debug`, `login` CDP, `free` kaupan HTTP/uusinnat/429/SubID/lunastus/odotusajan koettelut, `cleanup`, `crash`/`tk` poikkeuskoukut).
  - **Yksi jatkuva tiedosto, istunnot tyhjin rivein erotettuina:** Kaikki lokit jatkuvat tiedostossa `steam_idle.log` (ei koskaan korvata uudelleenkäynnistyksessä); jokainen uusi käynnistys lisää **3 tyhjää riviä** ja selkeän istunto-otsikon (versio, PID, käyttöjärjestelmä, Python, taso, datakansio).
  - **Salaisuuksien automaattinen peittäminen:** Steam Web API -avaimet, `sessionid`, `steamLoginSecure` ja Steamin raa’at käyttötunnukset poistetaan aina (`<REDACTED>`) ennen levylle kirjoittamista tai käyttöliittymässä näyttämistä.
  - **Parannettu 📜 Loki-välilehden työkalupalkki:** Elävä tasonvaihdin, valinnainen valintaruutu **Näytä virheenkorjauksen tiedot tässä** (`[DEBUG/...]`-rivien seuraamiseen ikkunassa), tiedoston polku ja koko elävästi sekä yhden napsautuksen painikkeet **📄 Avaa lokitiedosto**, **📂 Avaa kansio**, **🧹 Tyhjennä ikkuna** ja **🗑 Tyhjennä tiedosto**.

## [0.2.9] – 2026-12-14

### Korjattu
- **Miniselaimen kirjautumisevästeiden talteenotto Windows 11:n Microsoft Edgessä (`src/steam_idle/steam_login.py`):**
  - Windows 11:ssä Edgen yhteensopivuuskerroksen uudelleenkäynnistin loi lapsiprosessin (`--edge-skip-compat-layer-relaunch`) ja päätti alkuperäisen käynnistimen PID:n noin 0,3 sekunnin kuluttua, minkä takia `capture_steam_login()` ilmoitti ”peruttu”, vaikka kirjautumisikkuna oli yhä auki, eikä koskaan ottanut evästeitä talteen kirjautumisen jälkeen.
  - Nyt se välittää valitsimet `--edge-skip-compat-layer-relaunch`, `--disable-background-mode` ja `--no-service-autorun`, seuraa miniselaimen elossaoloa CDP:n kautta (`/json/list` ja WebSocket) käynnistimen PID:hen luottamisen sijaan, sulkee eristetyn ilmentymän hallitusti CDP:n komennolla `Browser.close` (ei jäänneprosesseja, evästeet kirjoitetaan siististi), poistaa vanhentuneen `steam_login_profile`-lukituksen ennen käynnistystä ja avaa tavallisen Steam-kaupan etusivun sivun `/account/licenses/` sijaan ennen automaattista sulkeutumista.

## [0.2.8] – 2026-12-14

### Lisätty
- **Sisäänrakennettu Steam-kirjautuminen miniselaimella ja istunnon automaattinen uusiminen 24 tunnin välein (`src/steam_idle/steam_login.py`):**
  - **Yhden napsautuksen `🌐 Steam-kirjautuminen`-painike** suoraan kohdassa **🎁 Ilmaispaketit** ja kohdassa **Asetukset → Ilmaispaketit** – ei enää `sessionid`- ja `steamLoginSecure`-arvojen kaivamista käsin selaimen kehittäjätyökaluista (F12)!
  - Avaa siistin kehyksettömän miniselaimen (Windowsin esiasennetulla Microsoft Edgellä tai Chromella/Bravella) suoraan Valven viralliselle `store.steampowered.com/login/`-sivulle eristetyllä profiililla (`Documents\Steam Idle Automation\steam_login_profile`). Toimii salasanalla, Steam Guardilla ja Steam-mobiilisovelluksen QR-koodilla; ottaa talteen ja tarkistaa molemmat evästeet automaattisesti vain paikallisen CDP:n kautta ja sulkee miniselaimen itse.
  - **Evästeiden automaattinen uusiminen yön yli 24 tunnin välein:** Kun rastitat kerran miniselaimessa Steamin ruudun *”Remember me”*, Ilmaispaketit-ketju uusii vanhentuneet 24 tunnin `steamLoginSecure`-tunnukset hiljaa taustalla (`--headless=new`) ja jatkaa keskeytyksettä kellon ympäri. Mukana asetusten painike **✖ Tyhjennä kirjautumisprofiili**, jolla kirjaudut ulos siististi milloin tahansa.

## [0.2.7] – 2026-12-14

### Lisätty
- **Koko rivin korostus ja Steam-kaupan linkki kaksoisnapsautuksella kaikissa yleistaulukoissa (`VirtualTable`):**
  - Minkä tahansa rivin napsauttaminen kohdassa **🎁 Ilmaispaketit**, **⏱ Peliaika** tai **🏆 Saavutukset** korostaa koko rivin vasemmalta oikealle (`#2e5c8a`) ja pitää valinnan kiinni juuri siinä pelissä myös vierityksen tai elävän uudelleenlajittelun aikana.
  - Rivin kaksoisnapsautus (tai `Enter`) avaa pelin tai paketin Steam-kaupan sivun suoraan selaimeesi (`store.steampowered.com/app/<appid>/` tai `/sub/<subid>/`).

### Korjattu
- **Apuprosessin `UnicodeEncodeError: 'charmap'` -kaatuminen paketoidussa `.exe`-tiedostossa (`entry.py` ja `worker.py`):** Pakotettiin UTF-8 asetuksella `errors="replace"` virtoihin `stdout`/`stderr`, lisättiin UTF-8-puskuri varalle funktioon `say()` ja suojattiin `--worker`-käynnistys, joten muut kuin latinalaiset / emojeja sisältävät saavutusten nimet eivät enää koskaan avaa PyInstallerin poikkeusikkunaa.
- **Ilmaispakettien luettelon täysi 100 %:n kattavuus (`29,082 / 29,082` arvon `20,704 / 29,082` sijaan):** Koko luettelon sivutus Osuvuus-/Eniten saavutuksia -hauissa vaihdettiin Valven deterministiseen `Released_DESC`-järjestykseen (poistaa noin 15–35 % sivujen välisistä kaksoiskappaleista, jotka johtuivat Steamin siirtyilevästä osuvuusindeksistä), ja epätäydelliset vanhat välimuistimerkinnät päivitetään automaattisesti säilyttäen kaikki tallennetut saavutusmäärät.
- **Estämätön Steam-istunnon yön yli vanheneminen ja automaattinen `sessionid`-päivitys:** Ennen pysähtymistä virheeseen `CLAIM_AUTH_ERROR` `claim_free_license` tarkistaa nyt `verify_session()`-funktion kerran uudelleen päivittääkseen vaihtuneet `sessionid`-evästeet tai sulkeakseen pois hetkelliset häiriöt; jos evästeet todella vanhenevat yön aikana (Steamin noin 24 h:n raja), Ilmaispaketit näyttää varoituksen tilarivillä/merkissä sen sijaan, että jäädyttäisi käyttöliittymän ponnahdusikkunaan, ja Peliaika ja Saavutukset jatkavat.

## [0.2.6] – 2026-12-14

### Korjattu
- **Ilmaispakettien haku ei enää pysähdy muutaman tuhannen kohteen jälkeen (`src/steam_idle/freepackages.py`):**
  - **Kärsivällinen automaattinen jatkaminen `HTTP 429`:n jälkeen elävällä lähtölaskennalla:** Valven kauppahaku rajoittaa nopeita pyyntöjä noin 20–30 sivun jälkeen 1–3 minuutiksi (mikä ylitti ennen 30 s:n odotuskaton ja keskeytti haun). Haku tallentaa nyt välimuistin heti, hidastaa sivutahtia mukautuvasti (`0.4 s` perustahti, 429:n jälkeen hellävaraisesti hidastuen), odottaa Valven rajan automaattisesti loppuun (`15 s → 30 s → 60 s …`) elävällä tilan lähtölaskennalla ja jatkaa saumattomasti, kunnes kaikki 100 % on valmista (tai pysäytät sen käsin).
  - **Toipuminen hetkellisistä verkkohäiriöistä, `IncompleteRead`-virheestä ja luettelon keskellä olevista tyhjistä sivuista:** Nyt se ottaa kiinni `http.client.HTTPException`-poikkeuksen (esim. `IncompleteRead`), yrittää automaattisesti uudelleen `5xx`- / aikakatkaisu- / katkenneen JSONin vastaukset, yrittää uudelleen luettelon keskellä saadut tyhjät sivut sen sijaan, että merkitsisi haun liian aikaisin valmiiksi, ja ottaa kiinni kaikki odottamattomat hakupoikkeukset käyttöliittymän apuprosessissa, joten haut eivät koskaan pääty hiljaa.

## [0.2.5] – 2026-12-14

### Lisätty
- **Automaattinen päivitys käynnistettäessä ja käynnissä ollessa + valmius-/vahtitila uusille peleille:**
  - **Tuore kirjasto käynnistettäessä:** Painikkeen **▶ Käynnistä** napsauttaminen kohdassa **⏱ Peliaika** tai **🏆 Saavutukset** hakee nyt aina ensin uusimman Steam-kirjastosi (Saavutuksille myös ajantasaisen saavutusten edistymisen), joten juuri lisätyt pelit otetaan heti mukaan.
  - **Elävä säännöllinen päivitys (`auto_refresh_minutes`, oletus `3 min`, `0 = pois`):** Kun Peliaika tai Saavutukset on käynnissä tai valmiustilassa, kirjasto päivittyy automaattisesti taustalla (turvallisella erojen yhdistämisellä, joten edistymistä ei koskaan lasketa kahdesti eikä se välky taaksepäin) ja lisää juuri löydetyt pelit heti käynnissä oleviin jonoihin.
  - **Ilmaispaketit herättää heti:** Kun **🎁 Ilmaispaketit** lunastaa uusia pelejä, viivästetty taustapäivitys herättää automaattisesti kohdat **🏆 Saavutukset** ja **⏱ Peliaika**, joten uudet pelit avataan ja idlataan saumattomasti.
  - **Valmius-/taukotila (`watch_for_new_games`, oletuksena päällä):** Kun Peliaika tai Saavutukset saa kaikki avoimet pelit valmiiksi (tai käynnistyy ilman avoimia pelejä), se jää valmiuteen tilaan **⏸ Valmiustila** (meripihkanvärinen merkki ylhäällä + elävä lähtölaskenta seuraavaan tarkistukseen) ja odottaa uusia pelejä, kunnes napsautat itse **■ Pysäytä**. **Lataa uudelleen** toimii nyt myös ajojen ja valmiustilan aikana.

## [0.2.4] – 2026-12-14

### Lisätty
- **Virtualisoidut koko luettelon taulukot (`src/steam_idle/virtual_table.py`) – KAIKKI paketit vieritettävissä 60 kuvan sekuntinopeudella:**
  - **🎁 Ilmaispaketit:** Vanha 450 rivin näyttöraja (`active`/`pending`/`done`-rajat) poistettiin kokonaan. Jokainen ladattu ja tuotu paketti (10 000–66 000 merkintää tai enemmän) on nyt vieritettävässä luettelossa – järjestyksessä Aktiiviset → kaikki avoimet/odottavat → kaikki lisätyt/ohitetut → kaikki jo omistetut – uuden **`#`**-sijasarakkeen ja elävän näkymäilmaisimen kanssa (`Rivit 1–18 / 66 122`).
  - **⏱ Peliaika ja 🏆 Saavutukset:** Myös kirjaston yleistaulukko siirrettiin `VirtualTable`-pohjalle, joten yli 10 000 nimikkeen kirjastot pysyvät sulavina ilman viivettä.
  - **Nopea omistustietojen haku välimuistista:** Steamin paikallisen `packageinfo.vdf`-tiedoston omistustiedot säilyvät välimuistissa (30 s, mitätöidään kirjaston uudelleenlatauksessa), joten yli 66 000 paketin reaaliaikainen virta ei koskaan jumita käyttöliittymän säiettä.

## [0.2.3] – 2026-12-14

### Lisätty
- **Mukautuva aika-arvio kaikissa 3 tilassa (`src/steam_idle/eta.py` + pysyvä `eta_stats.json`):**
  - **⏱ Peliaika:** Näyttää jäljellä olevan keston ja odotetun valmistumispäivän/-ajan (`Tänään HH:MM`, `Huomenna HH:MM`, viikonpäivä tai päivämäärä) sekä etukäteen että elävästi ajon aikana ja ottaa huomioon yhteiset 32 paikkaa ja mitatun apuprosessien lisäajan (tai `∞` loputtomassa tilassa).
  - **🏆 Saavutukset:** Käyttää pelikohtaista tunnettua avoimien saavutusten määrää + asetettua viivettä + opittua pelikohtaista Steam-asiakasohjelman lisäaikaa ja näyttää arvioidun keston, valmistumisajan, pelejä/tunti-nopeuden ja tarkkuustason (`karkea` → `opettelee` → `tarkka`).
  - **🎁 Ilmaispaketit:** Oma **Aika-arvio (kaikki avoimet)** -tunnuslukukortti, jossa on heti alussa karkea suuruusluokka, suojaus alkuryöpyltä ensimmäisen 90 sekunnin 50/h-ikkunan aikana ja empiirisellä Bayes-menetelmällä tarkentuva rytmi tuntien ja monipäiväisten ajojen yli, tallennettuna tiedostoon `Documents\Steam Idle Automation\eta_stats.json` (joten vähintään 2 päivän käytön jälkeen arvio vastaa täsmälleen pitkän aikavälin rytmiäsi myös uudelleenkäynnistysten yli), sekä elävä **haun aika-arvio** toiminnon `⚡ Lataa KAIKKI` aikana.

## [0.2.2] – 2026-12-13

### Lisätty
- **Yhteiset 32 Steam-paikkaa (`SteamSlotPool`) ja täysin itsenäinen käynnistys/pysäytys:**
  - **⏱ Peliaika**, **🏆 Saavutukset** ja **🎁 Ilmaispaketit** voidaan nyt käynnistää ja pysäyttää täysin itsenäisesti – yhden pysäyttäminen ei enää pysäytä muita, ja Peliaika + Saavutukset voivat olla käynnissä yhtä aikaa jakaen Valven kovan 32 prosessin rajan ilman AppID-törmäyksiä.
  - Elävä **32 paikan varoitus** sekä asetuksissa että ylhäällä olevassa merkissä aina, kun yhteismäärä saavuttaa arvon `32 / 32` (esim. `31 Peliaika + 1 Saavutukset`), varoittaa, ettei mikään Steamissä lisäksi käynnistetty oikea peli kerrytä peliaikaa.
- **Rajattomat tunnit ajoa kohti (`hours_per_game = 0`) ja loputon tila:**
  - Arvon **Tunteja ajoa kohti enintään** asettaminen arvoon `0` poistaa ajokohtaisen rajan, joten vain **Tavoitepeliaika** pätee (jokainen peli on käynnissä suoraan tavoitteeseen + 6 min asti).
  - Sekä **Tunteja ajoa kohti enintään** että **Tavoitepeliaika** arvossa `0` ottaa käyttöön loputtoman idlauksen (`∞`) pysäyttämiseen asti, ja asetuksissa on selkeä varoitus, etteivät pelit vaihdu automaattisesti.
- **Lataa KAIKKI ilmaispaketit reaaliajassa + pysyvä levyvälimuisti (`Documents\Steam Idle Automation\free_cache.json`):**
  - Hakee **kaikki** sopivat ilmaispaketit (ei 250 kohteen rajaa!) 100 kohteen sivuina, hakee saavutukset elävästi, lajittelee taulukon laskevasti uudelleen sitä mukaa kuin enemmän saavutuksia sisältäviä nimikkeitä saapuu, täyttyy välimuistista heti uudelleenkäynnistyksen/suodattimen vaihdon jälkeen ja tukee taukoa/jatkamista (`⚡ Lataa KAIKKI` / `🔄 Hae uudelleen`).
  - Lunastus jatkuu nyt keskeytyksettä (`free_batch_size = 0` oletus) suoraan elävästi lajitellusta luettelosta, kun uusia sivuja virtaa sisään, ja tekstin `Erä x/50` korvaa kokonaisedistymispalkki kaikille sopiville paketeille.

### Muutettu
- **Vanha ”Avaa saavutukset” -valintaruutu poistettu kohdasta Asetukset → Lisät:** Peliajan idlaus ja saavutusten avaaminen ovat nyt 100-prosenttisesti erillään omissa yleiskatsauksen alanäkymissään.

## [0.2.1] – 2026-12-13

### Lisätty
- **Automaattinen odotusajan koettelu (`free_cooldown_probe_enabled`, oletuksena 60 s:n välein):**
  - Säädettävissä kohdassa **Asetukset → 🎁 Ilmaispaketit – automaattinen ketju ja odotusaika**: kokeilee ensimmäistä hylättyä pakettia N sekunnin välein (oletus 60 s) Valven liukuvan 50/tunti-odotusajan aikana. Jos paikkoja vapautuu aikaisin (esim. kun olet aiemmin lisännyt paketteja selaimessa tai SteamDB:ssä), lunastus jatkuu heti täyden 61 minuutin odottamisen sijaan.
- **Häviötön uusi aloitus alusta odotusajan jälkeen (`probe_cooldown_ready` ja `rejected_items`):**
  - Jokainen odotusajan aikana tai juuri ennen sitä hylätty paketti (joko nimenomainen raja tai peräkkäiset HTTP 500 -hylkäykset) säilytetään, ja sitä yritetään odotusajan päätyttyä uudelleen indeksistä 0 laskevassa saavutusjärjestyksessä – yksikään peli ei koskaan jää jälkeen.

### Muutettu
- **🎁 Ilmaispaketit siirretty yleiskatsaukseen kolmanneksi alanäkymäksi (`⏱ Peliaika` | `🏆 Saavutukset` | `🎁 Ilmaispaketit`):**
  - Siistimpi ylätason valikko (`Yleiskatsaus`, `Asetukset`, `Loki`) ja tyylikäs, tiivis Ilmaispaketit-yleiskatsaus + haku-/suodatinosa, joka jättää mahdollisimman paljon tilaa elävälle 6 sarakkeen taulukolle.
- **Verkkoistunnon ja automaattisen ketjun asetukset siirretty asetuksiin:**
  - `sessionid` / `steamLoginSecure`, `✔ Testaa istunto`, evästeiden tallennus, erä-/odotus-/viiverajat, automaattisen koettelun väli ja ketjun vaiheet ovat nyt siististi kohdassa **Asetukset**, yhden napsautuksen päässä kohdasta **⚙ Istunto ja vaiheet**.

## [0.2.0] – 2026-12-13

### Lisätty
- **Tarkka elävä yleiskatsaus 🎁 Ilmaispaketit-välilehdellä:**
  - Täysi 6 sarakkeen värikoodattu yleistaulukko (`Peli / paketti`, `App / SubID`, `🏆 Saavutukset`, `Lähde`, `Tila`, `Tarkenne / syy`), joka päivittyy paikallaan elävästi (`○ Odottaa` → `⏳ Tarkistetaan…` → `▶ Lisätään…` → `✔ Lisätty` / `● Omistettu` / `⏸ Odotusaika` / `– Ohitettu` / `✖ Virhe`), sekä erän edistymispalkki ja näkyvä odotusajan lähtölaskenta.
- **🏆 Eniten saavutuksia ensin -lajittelu (`achievements_desc`, oletus saavutusesivalinnoille):**
  - Hakee omistamattomien ilmaispakettien tarkat saavutusmäärät noin 2 sekunnissa (`IPlayerService/GetTopAchievementsForGames/v1` 100:n erissä API-avaimella tai rinnakkain julkinen `GetGlobalAchievementPercentagesForApp/v2` ilman avainta) ja järjestää ehdokkaat tiukasti laskevasti, joten eniten saavutuksia sisältävät pelit lunastetaan ensin.
- **✔ Testaa istunto -painike ja automaattinen käynnistystarkistus (`verify_session`):** Vahvistaa `sessionid`- ja `steamLoginSecure`-evästeesi sivulta `store.steampowered.com/account/licenses/`, näyttää kirjautuneen tilisi nimen ja päivittää `g_sessionID`-arvon automaattisesti.

### Korjattu
- **CookieJar-istunnonhallinta (korjaa 302-uudelleenohjaussilmukan, jonka takia kaikki kauppasivut ohitettiin):** `SteamWebSession` käyttää nyt aitoa `http.cookiejar.CookieJar`-säiliötä, joten Steamin `Set-Cookie`-uudelleenohjaukset onnistuvat siististi ja jokainen kirjautuneena avattu ilmaiseksi pelattavan pelin kauppasivu selvittää tarkan `AddFreeLicense(subid)`-arvonsa.
- **Steamin 50/tunti-odotusajan tarkka tunnistus:** Tunnistaa odotusajaksi vastaukset HTTP 429, JSON `success == 84`, `purchaseresultdetail` / `purchase_result_detail == 53`, englannin- ja saksankieliset rajaviestit sekä 3 peräkkäistä hylkäystä (esim. HTTP 500) – eikä koskaan hautaa rajoitettuja tai virheellisiä kohteita pysyvästi tiedostoon `claimed_free.json`.

## [0.1.9] – 2026-12-13

### Lisätty
- **🎁 Ilmaispaketit ja automaattinen ketju -välilehti (toimii jatkuvasti taustalla – ei koskaan keskeydy selaimen välilehden tavoin):**
  - **Yksityiskohtainen Steam-kaupan ilmaispakettien haku ja suodattimet:**
    - Yhden napsautuksen esivalinnat: **📦 KAIKKI paketit** (noin 66 000+), **🎮 Kaikki ilman demoja** (noin 29 000+), **🏆 Ei demoja + saavutukset** (noin 10 000+) ja **🎯 Pelit + saavutukset** (noin 7 600+).
    - Tarkat tyyppien valintaruudut (`Pelit`, `Demot`, `DLC:t`, `Ohjelmistot / työkalut`, `Soundtrackit`, `Modit`), ominaisuussuodattimet (`Vain Steam-saavutuksia sisältävät`, `Vain keräilykortteja sisältävät`, `Ohita jo omistetut`), valinnainen hakusana, lajittelu (`Osuvuus`, `Uusimmat ensin`, `Parhaiten arvioidut`) ja elävä esikatselutaulukko.
  - **SteamDB-/SubID-tuonti:** Liitä SubID:t tai skripti osoitteesta `https://steamdb.info/freepackages/` – poimii SubID:t siististi ja ohittaa jo omistetut paketit suoraan tiedoston `appcache/packageinfo.vdf` avulla (<10 ms).
  - **Rajan huomioiva `AddFreeLicense`-lunastaja:** Noudattaa Valven 50 ilmaispaketin tuntirajaa; eräkoko (oletus 45), odotusaika (oletus 61 min) ja pyyntöjen viive säädettävissä, HTTP 429 -käsittely ja tallennus tiedostoon `claimed_free.json`.
  - **Automaattinen ketju alusta loppuun:** Ketjuttaa saumattomasti vaiheet **1. Lisää ilmaispaketit → 2. Lataa kirjasto uudelleen → 3. Avaa saavutukset → 4. Idlaa peliaikaa**, valinnaisena **jatkuva kierto**, joka odottaa tuntirajan taustalla ja hakee automaattisesti seuraavan erän.
  - **Yksityisyys edellä kulkeva Steam-verkkoistunnon käsittely:** `sessionid` ja `steamLoginSecure` pysyvät oletuksena vain RAM-muistissa (ei koskaan lokissa, ei koskaan tiedostossa `config.json`, ellei käyttäjä nimenomaan ota käyttöön kohtaa *Tallenna evästeet*).

## [0.1.8] – 2026-12-13

### Lisätty
- **Steam-jäänteiden automaattinen siivous (`cleanup_steam_leftovers`, oletuksena päällä):**
  - Kun apuprosessi on saanut valmiiksi pelin, jota **ei ole asennettu** (ei `appmanifest_<appid>.acf` missään Steam-kirjastossa), sovellus siivoaa automaattisesti tyhjän `steamapps/shadercache/<appid>`-kansiorungon (0 tiedostoa) ja Steamin luoman orvon rekisteriavaimen `HKCU\Software\Valve\Steam\Apps\<appid>` – todella asennettuihin peleihin ja ei-tyhjiin välimuisteihin ei koskaan kosketa.
- **Yhden napsautuksen Steam-huoltopainikkeet asetuksissa:**
  - **🧹 Siivoa Steam-jäänteet nyt** siivoaa kaikki aiemmin kertyneet tyhjät varjostinvälimuistikansiot ja orvot rekisteriavaimet kaikista Steam-kirjastoista.
  - **🔄 Käynnistä Steam uudelleen** käynnistää Steam-asiakasohjelman hallitusti uudelleen (`steam.exe -shutdown` → uusi käynnistys ilman uloskirjautumista) poistaakseen heti Steamin muistissa olevan ”asennettu”-näyttöoikun.
- Selkeä vinkki käyttöliittymässä (yleiskatsauksessa, asetuksissa ja lokissa ajon jälkeen), joka selittää, että Steamissä hetkellisesti ”asennettuina” näkyvät asentamattomat pelit vievät 0 tavua levyltä ja palautuvat heti, kun Steam käynnistetään uudelleen.

### Muutettu
- Apuprosessit eivät enää aseta muuttujaa `SteamOverlayGameId`, joten Steamin peliylätaso ei turhaan kiinnity näkymättömään taustaprosessiin.

## [0.1.7] – 2026-12-13

### Lisätty
- **API-avain ja SteamID64 valinnaisia (toimii heti ilman asetuksia):**
  - Kun Steam Web API -avainta ei ole syötetty, sovellus tunnistaa aktiivisen Steam-tilin automaattisesti tiedostosta `config/loginusers.vdf` (varalla `userdata/`), lataa koko kirjaston suoraan paikallisen Steam-asiakasohjelman välimuistista ja lukee paikallisesti tallennetut saavutusmäärät tiedostoista `appcache/stats/*.bin` nopealla ohittavalla jäsentimellä (<1 s sadoille peleille).
  - Kun API-avain on asetettu, se pysyy käytössä **hybriditilassa** (Steam Web API + paikallinen välimuisti), jolloin saat täydet pilven peliajat kaikilta laitteilta ja 100-prosenttisesti täydelliset saavutusmäärät etukäteen.
- Elävä **Aktiivinen tila** -ilmaisin ja **ℹ️ Edut ja haitat** -vertailuikkuna kohdassa **Asetukset → Steam-tili (valinnainen)** sekä yksityiskohtainen vertailutaulukko tiedostossa `README.md`.

### Muutettu
- Ensimmäinen käynnistys ei enää pakota Asetukset-välilehdelle, kun API-avainta ei ole asetettu – kirjasto latautuu heti paikallisesta Steam-asiakasohjelmasta.

## [0.1.6] – 2026-12-13

### Lisätty
- Erillinen **Pelejä kerralla (1–32)** -asetus Saavutukset-tilalle (`achievements_max_parallel`, oletus: **1**), täysin riippumaton peliajan idlauksen rinnakkaisten pelien rajasta.
- Tahdin elävä esikatselu, vahvistusikkuna ja **Käynnissä nyt** -kortti (`0 / 1` Saavutukset-näkymässä, `0 / 30` Peliaika-näkymässä) vastaavat nyt Saavutusten omaa rajaa.

## [0.1.5] – 2026-12-13

### Korjattu
- Painikkeen **Käynnistä** napsauttaminen **🏆 Saavutukset**-yleiskatsauksessa käynnistää nyt suoraan Saavutukset-tilan (sen sijaan, että palaisi Peliaikaan), ja painikkeen teksti mukautuu automaattisesti (**▶ Käynnistä (Peliaika)** / **▶ Käynnistä (Saavutukset)**).
- Lisättiin elävä selkokielinen esikatselu kohtaan **Asetukset → Saavutusten tahti**, joten `Enintään peliä kohti (0 = kaikki)` ja `Viive (s)` aukeavat heti yhdellä silmäyksellä.
- Peliajan idlaus saavutusten kanssa ei enää kysy tilastoja peleistä, joissa ei ole avoimia saavutuksia, eivätkä palvelimen suojaamat saavutukset enää pidä pelejä ikuisesti keskeneräisinä.

## [0.1.4] – 2026-12-13

### Lisätty
- Täydellinen **Saavutusten yleiskatsaus** peliajan yleiskatsauksen rinnalla, vaihdetaan suoraan Yleiskatsaus-välilehdellä (**⏱ Peliaika** | **🏆 Saavutukset**):
  - Näyttää kirjastosi jokaisen nimikkeen – ensin käynnissä olevat pelit, sitten pelit, joissa on avoimia saavutuksia (lähimpänä 100 %:a ensin), valmiit pelit (100 %), pelit ilman saavutuksia, poissuljetut ja suodatetut – tiedoin `avattu / yhteensä`, pelikohtaisin edistymispalkein ja tiloin.
  - Saavutusten kokonaisedistymispalkki kaikille lasketuille peleille, joissa on saavutuksia; se näyttää sekä valmiit pelit että saavutukset muodossa `avattu / yhteensä`.
  - Saavutusmäärien automaattinen lataus taustalla koko kirjastolle Steamin erä-API:n kautta (`IPlayerService/GetTopAchievementsForGames/v1/`) sekä taulukon ja edistymisen elävät päivitykset jokaisen saavutuksen avautuessa.
- **Näytä lista** mukautuu nyt aktiiviseen yleiskatsaustilaan (näyttää joko peliaikajonon tai pelit, joissa on avoimia saavutuksia, jäljellä olevine määrineen).

### Muutettu
- **🏆 Vain saavutukset** ohittaa automaattisesti pelit, joiden saavutukset ovat jo 100 % (ja pelit, joissa on 0 saavutusta), käynnistämättä turhia apuprosesseja, asettaa etusijalle lähimpänä 100 %:a olevat pelit ja vaihtaa yleiskatsauksen kohtaan **🏆 Saavutukset**.

## [0.1.3] – 2026-12-13

### Lisätty
- Saavutusten tahdin asetukset (sekä **Vain saavutukset** -tilalle että peliajan idlaukselle):
  - **Enintään peliä kohti** (`--achievements-max`, `0 = all`): rajaa, montako saavutusta peliä kohti avataan yhdessä ajossa. Pelejä, joissa on vielä lukittuja saavutuksia, ei merkitä valmiiksi tiedostoon `achievements_done.json`, joten seuraava ajo jatkaa siististi.
  - **Viive (s)** (`--achievements-delay`, `0 = instant`): odottaa asetetun määrän sekunteja jokaisen avatun saavutuksen välillä ja kutsuu `StoreStats()`-funktiota jokaisen yksittäisen avaamisen jälkeen, joten Steam kirjaa eri aikaleimat ja Pysäytä reagoi silti heti.
- Valittava yhteinen **Datakansio** asetuksissa (oletus: `Documents\Steam Idle Automation` – yhteinen asennusohjelmalle, Portable-`.exe`:lle ja lähdekoodiajoille), vaihdettavissa vaihtoehtojen **Tiedostot (yhteinen)**, **Ohjelman vieressä (Portable)**, **AppData** ja **Oma kansio…** välillä painikkeilla **Selaa…** ja **Avaa**. Olemassa olevat tiedostot `config.json` / `done.json` / `achievements_done.json` tuodaan automaattisesti ensimmäisellä käynnistyksellä poistamatta alkuperäisiä.

### Muutettu
- Asetukset-välilehteä voi nyt vierittää, joten Tallenna ja Palauta ovat tavoitettavissa myös pienillä näytöillä tai suurella Windowsin DPI-skaalauksella.

## [0.1.2] – 2026-12-13

### Korjattu
- Saavutukset toimivat nyt SDK 1.35–1.49:n `steam_api64.dll`-kopioilla, jotka eivät vie funktioita `SteamAPI_SteamUserStats_v011` tai `SteamUserStats()`: kääre hankkii nyt `ISteamUserStats`-rajapinnan reittiä `SteamClient()` → `SteamAPI_ISteamClient_GetISteamUserStats` käyttäen täsmälleen DLL:n vienneistä tunnistettua ABI-versiota (estää vtable-ristiriidat).
- `load_stats()` odottaa nyt, kunnes käyttäjän saavutustila on todella saatu Steamiltä (ei vain skeeman määrää), yrittää `StoreStats()`-kutsua tarvittaessa kerran uudelleen takaisinkutsujen käsittelyn jälkeen ja ohittaa automaattisessa DLL-haussa ikivanhat, versiota 1.24 edeltävät DLL:t, joissa ei ole litteitä saavutusvientejä.

## [0.1.1] – 2026-12-13

### Korjattu
- Windowsin julkaisutyönkulku suorittaa nyt ohjelmatiedostojen koekäytön komennolla `python packaging/build.py --smoke-test` (`subprocess.run`) PowerShellin sijaan, joten Portable-`.exe` ja Setup-`.exe` ladataan luotettavasti GitHubin julkaisuihin.

## [0.1.0] – 2026-12-13

### Lisätty
- Paikallisen Steam-asiakasohjelman kirjastonlukija (`appcache/appinfo.vdf`, `appcache/packageinfo.vdf` ja `userdata/<id>/config/localconfig.vdf`): löytää ilmaiset lisenssit, vähän pelatut tai pelaamattomat pelit sekä omistetut sovellukset/työkalut, jotka Steamin Web API jättää pois, todellisine paikallisine peliaikoineen ja saavutusmerkintöineen.
- Käyttövalmiit Windows-ohjelmatiedostot – Python-asennusta ei tarvita:
  - **Portable** (`SteamIdleAutomation-v0.1.0-portable.exe`): yksi itsenäinen `.exe`, joka tallentaa asetukset, edistymisen ja lokit aivan viereensä.
  - **Asennusohjelma** (`SteamIdleAutomation-v0.1.0-setup.exe`): Inno Setup -asennusohjelma, jossa on Käynnistä-valikon kohta, valinnainen työpöydän pikakuvake, asennuksen poisto ja siisti käyttäjätietojen tallennus kansioon `%APPDATA%\Steam Idle Automation`.
- `steam_api64.dll`-tiedoston automaattinen haku asennetuista Steam-peleistäsi (suosii uudehkoa 64-bittistä DLL:ää, jossa on saavutustuki; käsin ohjelman viereen pantu DLL on edelleen etusijalla).
- Sovelluskuvake (`assets/icon.ico`), paikallinen koontiskripti (`packaging/build.py`) ja automaattiset Windows-julkaisukoonnit GitHub Actionsissa.

### Muutettu
- Paketoidut ohjelmatiedostot suorittavat taustaprosessit valitsimella `--worker` eivätkä komennolla `python -m steam_idle.worker`.
- Lokin kirjastoyhteenveto laskee nyt kaikki paikallisesti löydetyt sovellukset ja työkalut, ei vain asennettuja.

## [0.0.9] – 2026-12-13

### Lisätty
- Lisää lähteitä: ilmaiset lisenssit (`include_free_sub`), nimikkeet, joita Valve ei ole vielä tarkistanut, jokainen missä tahansa Steam-kirjastokansiossa asennettu sovellus/työkalu/ohjelmisto sekä omat AppID:si.
- Suodattimet yleiskatsauksessa: Pelit, Ilmaiset, Sovellukset ja työkalut, Omat AppID:t sekä nimihaku. Vain suodattimet läpäisevät nimikkeet idlataan.
- 🔄 Lataa uudelleen -painike; kirjasto latautuu automaattisesti ikkunan avautuessa.

### Muutettu
- Yleiskatsaus näyttää aina koko kirjaston: tyyppi, tunnit (pelattu / tavoite), edistyminen prosentteina ja tila (käynnissä, odottaa, avoinna, valmis, poissuljettu, suodatettu pois) jokaiselle nimikkeelle. Käynnissä olevat nimikkeet luetellaan ensin.
- Kokonaisedistymispalkki kattaa nyt koko kirjaston (poissuljettuja ja suodatettuja nimikkeitä ei lasketa).

### Korjattu
- Virheilmoitus kirjastoa ladattaessa saattoi kaataa ikkunan sen sijaan, että se olisi näytetty.

## [0.0.8] – 2026-12-13

### Lisätty
- ”🏆 Vain saavutukset” -painike: avaa jokaisen saavutuksia sisältävän pelin kaikki saavutukset ilman peliajan idlausta. Kukin peli on auki vain muutaman sekunnin, enintään asetettu määrä yhtä aikaa. Poissulkulista pätee edelleen; pelit ilman saavutuksia ohitetaan.
- Erillinen edistymistiedosto `achievements_done.json`; valmiiden lista näyttää pelikohtaisesti avatut saavutukset, ja loki näyttää ajon kokonaismäärän.
- Apuprosessin valitsin `--achievements-only`.

## [0.0.7] – 2026-12-13

### Muutettu
- ”Ohita pelit, joilla on yli” on nyt **tavoitepeliaika**: jokainen peli on käynnissä vain juuri tavoitteen yli (+6 minuutin varaa), esim. 12,5 h pelattu ja tavoite 13 h → käynnissä 0,6 h. ”Tunteja peliä kohti” on nyt yhden ajon yläraja.
- Jono alkaa lähimpänä tavoitetta olevista peleistä. Listanäkymä näyttää, kuinka kauan kukin peli on käynnissä, ja jäljellä olevan ajan arvio käyttää kunkin pelin omaa käyntiaikaa.
- Ylärajan katkaisemaa peliä ei merkitä valmiiksi, joten seuraava ajo jatkaa sitä.

## [0.0.6] – 2026-12-13

### Lisätty
- Elävä yleiskatsaus: taulukko käynnissä olevista peleistä tiloineen, käyntiaikoineen, jäljellä olevine aikoineen ja edistymispalkkeineen; kortit käynnissä oleville, odottaville, valmiille ja jäljellä olevalle kokonaisajalle; kokonaisedistymispalkki; luettelot ”Seuraavaksi” ja ”Valmistuneet tässä ajossa”.
- Moderni tumma ulkoasu välilehtineen (Yleiskatsaus, Asetukset, Loki).

### Muutettu
- Asetukset on ryhmitelty ja selitetty; testi-AppID-kenttä on selvästi merkitty vain Testaa-painikkeelle, ja yleiskatsaus kertoo, että Käynnistä lataa koko kirjaston automaattisesti.

## [0.0.5] – 2026-12-13

### Lisätty
- Graafinen käyttöliittymä (`start.bat`): kentät API-avaimelle (piilotettu), SteamID64:lle, tunneille peliä kohti, samanaikaisille peleille, peliaikarajalle, poissulkulistalle, saavutuksille ja kielelle; painikkeet Testaa, Näytä lista, Käynnistä, Pysäytä ja Nollaa valmiiden lista; elävä loki ja tilarivi.
- Kirjaston lataus `IPlayerService/GetOwnedGames`-rajapinnan kautta, myös pelatut ilmaiseksi pelattavat pelit, selkein viestein väärästä avaimesta tai yksityisestä profiilista.
- Jono, jossa on enintään 32 rinnakkaista peliä ja joka ohittaa valmiit, poissuljetut ja pitkään pelatut pelit; edistyminen tallennetaan tiedostoon `done.json`, asetukset tiedostoon `config.json`.
- Arvioitu kokonaiskesto listanäkymässä.
- Kaikkien pelien siisti sammutus Pysäytä-painikkeella ja ikkunaa suljettaessa.
- Lokitiedostot `steam_idle.log` (käyttöliittymä) ja `test_worker.log` (testiskripti).

## [0.0.4] – 2026-12-13

### Lisätty
- Taustaprosessi `steam_idle.worker`: rekisteröityy Steamiin pelin AppID:llä `steam_api64.dll`:n kautta (ctypes), on käynnissä asetetun ajan ja sammuu siististi.
- Tuki eri SDK-versioille (`SteamAPI_InitFlat`, `SteamAPI_Init`, `SteamInternal_SteamAPI_Init`; ISteamUserStats v010–v013 ja vanha hakufunktio; valinnainen `RequestCurrentStats`).
- Kaikkien saavutusten valinnainen avaaminen (`--achievements`, oletuksena pois käytöstä).
- Pysäytys pysäytystiedostolla, pääprosessin vahdilla tai näppäimillä Ctrl+C.
- `test_worker.bat`: kaksoisnapsautustesti AppID:llä 480 (Spacewar) 2 minuutin ajan.
- Automaattiset testit väärennetyillä Steam-kirjastoilla ja testityönkulku.

## [0.0.3] – 2026-12-13

### Korjattu
- Julkaisutyönkulku hakee koodin nyt tavallisella gitillä, koska `actions/checkout` ei tue SHA-256-tietovarastoja.

## [0.0.2] – 2026-12-13

### Lisätty
- Projektin runko: README, MIT-lisenssi, `.gitignore`, muutosloki.
- Automaattinen julkaisu- ja pakettityönkulku (GitHub Actions).
- Asennusopas ja tiekartta.
- README:n ja muutoslokin käännökset 16 kielelle (`docs/i18n/`).

## [0.0.1] – 2026-12-13

### Lisätty
- Ensimmäinen commit: tietovarasto ja sen README.
