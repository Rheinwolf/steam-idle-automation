# Alkuun pääseminen

## Ensimmäinen käynnistys 4 vaiheessa

1. **Käynnistä Steam** ja kirjaudu sisään.
2. **Käynnistä Steam Idle Automation.** Tilisi löytyy automaattisesti (`loginusers.vdf`), ja kirjastosi latautuu Steamin paikallisesta välimuistista – API-avainta ei tarvita.
3. **Testaa:** napsauta **Testaa (2 min)**. Steamin kaverilistallasi pitäisi nyt lukea, että pelaat peliä Spacewar (AppID 480, Valven ilmainen testipeli). Jos lukee, kaikki toimii.
4. **Käynnistä:** valitse ⏱ **Peliaika** tai 🏆 **Saavutukset** ja napsauta **▶ Käynnistä**.

Voit sulkea ikkunan milloin vain. Käynnissä olevat pelit pysähtyvät siististi, ja seuraava käynnistys jatkaa siitä, mihin jäit.

## Käyttöönottoavustaja: askel askeleelta tärkeimpien asetusten läpi (2.9.1)

- **Ensimmäisellä käynnistyksellä** se kysyy yhden kysymyksen kerrallaan, yhdeksässä lyhyessä vaiheessa: kieli, Steam-tili, peliaika, ilme, puhelin, tekoäly, kuvat ja mitä ikkunan sulkeminen tekee. Hyvät ehdotukset on jo valittu tai merkitty sanalla ”suositus”.
- **Mikään ei ole pakollista:** ”Ohita” sulkee sen milloin vain, ja kaiken voi muuttaa myöhemmin asetuksissa. Ohjelmaa jo käyttäviä ei häiritä. Löydät sen milloin vain uudelleen asetusten kohdasta ”Yleiset”.

## Välilehdet

| Välilehti | Mitä siellä on |
|---|---|
| 📊 Yleiskatsaus | Peliajan ja Saavutusten luettelot, edistyminen, jäljellä oleva aika, käynnistys/pysäytys |
| 🎁 Ilmaispaketit | etsi ja lunasta ilmaispaketteja, toivelista, avaimet |
| ⚙ Asetukset | kaikki säädettävä sekä työkalut (pelitallennukset, levytila, kokoelmat …) |
| 📜 Loki | mitä ohjelma juuri nyt tekee, lokitiedosto, lokin rajat |

## API-avaimella vai ilman?

| | ilman avainta (paikallinen) | avaimella *(suositus)* |
|---|---|---|
| Asennus | ei ole | ilmainen avain, 1 minuutti |
| Yksityinen profiili | toimii | *Pelien tietojen* on oltava julkisia |
| Peliajat | tälle tietokoneelle synkronoidut | tarkat pilven peliajat kaikilta tietokoneilta |
| Saavutusmäärät | vain pelit, jotka Steam on tallentanut välimuistiin | jokainen peli, heti |
| Idlaus / avaaminen | sama | sama |

**Avaimen hankkiminen:** avaa <https://steamcommunity.com/dev/apikey>, kirjaudu sisään, kirjoita verkkotunnukseksi `localhost`, rastita ruutu ja napsauta **Register**. Kopioi 32-merkkinen avain kohtaan *Asetukset → API-avain* ja napsauta **Tallenna**. 17-numeroinen SteamID64 täyttyy itsestään.

> 🔐 Kohtele avainta kuin salasanaa: älä koskaan julkaise sitä keskustelussa tai kuvakaappauksessa.

## Hyvät ensimmäiset asetukset

- **Tavoitepeliaika:** montako tuntia kunkin pelin pitäisi saavuttaa (esim. 26). Pelit, joilla on jo enemmän, ohitetaan.
- **Pelejä kerralla:** enintään 30 (Steam sallii 32 tiliä kohti; ohjelma pitää 2 vapaana sinulle).
- **Poissulkulista:** jätä huijauksenestoa käyttävät pelit sille.

Jokaisen kentän yksityiskohdat: [Asetusten yleiskatsaus](fi-Settings-Reference).

## Elävä solmu yleisnäkymässä (4.0.0)

- **Yksi vilkaisu kertoo, mitä on käynnissä:** jokainen käynnissä oleva peli on valopiste, joka kulkee teräslankoja pitkin, oranssi tunneille ja sininen saavutuksille. Vihreä piste on matkalla, kun ilmaispaketteja lisätään. Kun jotain on käynnissä, solmu itse keinuu tilassa; kun mitään ei ole, se seisoo paikallaan kylmänä teräksenä eikä käytä laskentatehoa.
- **Uutuudet valona:** jokainen uusi saavutus lähettää sinisen valorenkaan koko solmun läpi, jokainen uusi ilmaispaketti vihreän.
- **Sinä valitset:** asetusten kohdassa ”Teema” solmu voi liikkua, pysyä paikallaan tai olla pois päältä. Pienessä ikkunassa se siirtyy ruutuun ”Käynnissä nyt”, joten luettelo ei menetä yhtään riviä.

## Uusi ikkuna toimii sulavasti (2.0.7)

- **Ulkoasut ja sivut:** uusi ulkoasu ei enää jumita ikkunaa. Näkemäsi muuttuu heti, loput seuraavat. Sivut ja valikot avautuvat ilman hidasta animaatiota, ja suuret asetusryhmät rakentuvat vähitellen.
- **Kiertovalo:** hidas komeetta liukuu nyt tasaisesti nykimisen sijaan.
- **Luettelot:** kaikki käynnissä olevat pelit ovat vihreitä. Tyhjään kohtaan napsauttaminen poistaa valinnan, ja valinta pysyy pelissään, kun luettelo lyhenee tai pitenee. Enter avaa valitun pelin, pelin valikko kertoo, kun käyttöoikeus puuttuu, ja AppID:n kopiointi vahvistetaan.
