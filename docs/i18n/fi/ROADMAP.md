# Tiekartta

> 🌍 [English](../../ROADMAP.md) · [Deutsch](../de/ROADMAP.md) · [Français](../fr/ROADMAP.md) · [Español](../es/ROADMAP.md) · [Italiano](../it/ROADMAP.md) · [Português (BR)](../pt-BR/ROADMAP.md) · [Nederlands](../nl/ROADMAP.md) · [Polski](../pl/ROADMAP.md) · [Русский](../ru/ROADMAP.md) · [Українська](../uk/ROADMAP.md) · [Türkçe](../tr/ROADMAP.md) · [日本語](../ja/ROADMAP.md) · [简体中文](../zh-CN/ROADMAP.md) · [繁體中文](../zh-TW/ROADMAP.md) · [한국어](../ko/ROADMAP.md) · [العربية](../ar/ROADMAP.md) · [हिन्दी](../hi/ROADMAP.md) · [Bahasa Indonesia](../id/ROADMAP.md) · [Tiếng Việt](../vi/ROADMAP.md) · [ไทย](../th/ROADMAP.md) · [বাংলা](../bn/ROADMAP.md) · [اردو](../ur/ROADMAP.md) · [Español (Latinoamérica)](../es-419/ROADMAP.md) · [Português (Portugal)](../pt-PT/ROADMAP.md) · [Bahasa Melayu](../ms/ROADMAP.md) · [Čeština](../cs/ROADMAP.md) · [Magyar](../hu/ROADMAP.md) · [Română](../ro/ROADMAP.md) · [Svenska](../sv/ROADMAP.md) · [Ελληνικά](../el/ROADMAP.md) · [Български](../bg/ROADMAP.md) · [Dansk](../da/ROADMAP.md) · **Suomi** · [Norsk bokmål](../nb/ROADMAP.md) · [Hrvatski](../hr/ROADMAP.md) · [Slovenčina](../sk/ROADMAP.md) · [Lietuvių](../lt/ROADMAP.md) · [Slovenščina](../sl/ROADMAP.md) · [Latviešu](../lv/ROADMAP.md) · [Eesti](../et/ROADMAP.md) · [Gaeilge](../ga/ROADMAP.md)

[← Takaisin etusivulle](README.md)

Jokainen versio ja mitä se toi. Yksityiskohdat ovat [muutoslokissa](CHANGELOG.md).

| Versio | Sisältö | Tila |
|---|---|---|
| 0.0.1 | Ensimmäinen commit: tietovarasto ja sen README | ✅ |
| 0.0.2 | Projektin runko, lisenssi, dokumentaatio, käännökset | ✅ |
| 0.0.3 | Korjaus: julkaisun työnkulku SHA-256-tietovarastolle | ✅ |
| 0.0.4 | Taustaprosessi (`steam_api64.dll` `ctypes`-kirjaston kautta, useita SDK-versioita, valinnaiset saavutukset) | ✅ |
| 0.0.5 | Tkinter-käyttöliittymä, kirjaston lataaminen, suodattimet, jono, edistymistiedosto, `start.bat` | ✅ |
| 0.0.6 | Moderni tumma käyttöliittymä ja live-yleiskatsaus: käynnissä olevat pelit, jäljellä oleva aika, edistymispalkit | ✅ |
| 0.0.7 | Tavoitepeliaika: jokainen peli on käynnissä vain juuri tavoitteen yli, lyhin ensin | ✅ |
| 0.0.8 | Tila ”Vain saavutukset”: avaa saavutuksia idlaamatta peliaikaa | ✅ |
| 0.0.9 | Koko kirjasto: ilmaiset lisenssit, asennetut sovellukset/työkalut, omat AppID:t, suodattimet, koko kirjaston edistyminen | ✅ |
| 0.1.0 | Täydellinen paikallinen Steam-kirjasto (`appinfo.vdf` / `packageinfo.vdf` / `localconfig.vdf`), automaattinen `steam_api64.dll`, Portable- ja asennus-`.exe` | ✅ |
| 0.1.1 | Korjaus: Windows-julkaisun savutesti GitHub Actionsissa | ✅ |
| 0.1.2 | Korjaus: saavutukset Steam SDK 1.35–1.49:n DLL-tiedostoilla (ISteamClientin kautta) | ✅ |
| 0.1.3 | Saavutusten tahti (enintään peliä kohti + viive sekunteina) ja valittava yhteinen tietokansio (`Documents\Steam Idle Automation`) | ✅ |
| 0.1.4 | Täydellinen saavutusten yleiskatsaus (`avattu / yhteensä`, edistymispalkit, avoimet ja valmiit pelit, live-päivitykset) | ✅ |
| 0.1.5 | Käynnistyspainike, joka tuntee nykyisen tilan, saavutusten tahdin esikatselu | ✅ |
| 0.1.6 | Saavutusten erillinen yhtäaikaisuus (`Pelejä kerralla`, oletus 1), riippumaton peliajan idlauksesta | ✅ |
| 0.1.7 | Valinnainen API-avain (välitön paikallinen Steam-sovellustila + etujen ja haittojen vertailu, yhdistetty API-tila pysyy käytössä) | ✅ |
| 0.1.8 | Steam-jäänteiden automaattinen siivous (poistettujen pelien tyhjä varjostinvälimuisti ja orvot rekisterimerkinnät), vihje käyttöliittymässä ja Steamin uudelleenkäynnistys yhdellä napsautuksella | ✅ |
| 0.1.9 | **🎁 Ilmaispaketit ja automaattinen ketju:** Yksityiskohtainen ilmaispakettien haku ja suodattimet (KAIKKI / Ei demoja / Saavutukset / SteamDB-tuonti) → Lunastus (50/h taustasilmukka) → Uudelleenlataus → Saavutukset → Peliaika | ✅ |
| 0.2.0 | **🎁 Ilmaispakettien live-yleiskatsaus ja lajittelu eniten saavutuksia ensin:** 6-sarakkeinen värikoodattu live-taulukko, järjestys `🏆 Eniten saavutuksia ensin`, CookieJar-istunnon korjaus, `✔ Testaa istunto` ja luotettava 50/h-odotusajan tunnistus | ✅ |
| 0.2.1 | **🎁 Ilmaispaketit yleiskatsauksessa, asetusten siivous ja odotusajan automaattinen kokeilu:** Tiivis ilmaispakettinäkymä yleiskatsauksessa (`⏱` / `🏆` / `🎁`), istunnon ja ketjun asetukset siirretty Asetuksiin, säädettävä 60 s:n automaattinen odotusajan testi ja häviötön uudelleenaloitus alusta | ✅ |
| 0.2.2 | **Yhteinen 32 paikan varanto, itsenäinen käynnistys/pysäytys, `0 = pois` / loputon tila ja KAIKKIEN ilmaispakettien live-virta + välimuisti:** Peliajan / saavutusten / ilmaispakettien itsenäiset ajot `32/32`-varoituksella, vanha Lisät-välilehden saavutusvalintaruutu poistettu, reaaliaikainen virta ja `free_cache.json`-levyvälimuisti KAIKILLE ilmaispaketeille ilman `x/50`-erärajaa | ✅ |
| 0.2.3 | **Oppiva aika-arvio kaikissa 3 tilassa (`eta_stats.json`):** Kesto ja valmistumisen päivä/kellonaika peliajassa, saavutuksissa ja ilmaispaketeissa (ryöpyiltä suojattu monen päivän rytmin oppiminen, joka tarkentuu ajan myötä) + haun live-aika-arvio | ✅ |
| 0.2.4 | **Virtualisoidut koko luettelon taulukot (`VirtualTable`, 60 FPS yli 66 000 rivillä):** 450 rivin näyttöraja poistettu, joten jokainen ladattu ilmaispaketti on vieritettävissä, mukana `#`-sijasarake ja live-aluenäyttö (`Rivit 1–18 / 66 122`), lisäksi virtualisoidut peliaika- ja saavutustaulukot ja välimuistiin tallennettu `packageinfo.vdf`-haku | ✅ |
| 0.2.5 | **Automaattinen päivitys (käynnistyksessä ja livenä) + valmiustila / vahtitila:** Päivittää kirjaston aina käynnistyksessä, säännöllisesti ajon aikana (säädettävä, oletus 3 min) ja automaattisesti, kun Ilmaispaketit lunastaa uusia pelejä – valmiit peliaika-/saavutusajot jäävät tilaan **⏸ Valmiustila** odottamaan uusia pelejä, kunnes ne pysäytetään käsin | ✅ |
| 0.2.6 | **Sitkeä 100 %:n ilmaispakettihaku:** Kärsivällinen automaattinen jatkaminen `HTTP 429` -vastauksen jälkeen, live-lähtölaskenta ja mukautuva tahti, automaattiset uudet yritykset `5xx`-virheille / aikakatkaisuille / `IncompleteRead`-virheille ja luettelon keskellä oleville tyhjille sivuille, joten 10 000–66 000 kohteen haut etenevät 100 %:iin asti pysähtymättä kesken | ✅ |
| 0.2.7 | **Rivin korostus + Steam-linkit kaksoisnapsautuksella, taustaprosessin UTF-8-korjaus ja deterministinen 100 %:n haku:** Napsauta mitä tahansa riviä, niin se korostuu kaikissa sarakkeissa, ja kaksoisnapsauta (`Enter`) avataksesi sen Steam-kauppasivun; korjattu `cp1252`-kaatuminen Unicode-merkkejä sisältävissä saavutusten nimissä; deterministinen `Released_DESC`-luettelohaku (ei noin 30 %:n Relevance-kaksoiskappaleita) + estämätön varoitus istunnon yöllisestä vanhenemisesta | ✅ |
| 0.2.8 | **Sisäänrakennettu Steam-miniselainkirjautuminen ja automaattinen 24 h:n istunnon uusiminen (`steam_login.py`):** Yhdellä napsautuksella avautuva kehyksetön ikkuna `🌐 Steam-kirjautuminen` (Edge/Chrome/Brave) poimii ja tarkistaa automaattisesti `sessionid`- ja `steamLoginSecure`-evästeet ilman F12-kehittäjätyökaluja, lisäksi äänetön evästeiden automaattinen uusiminen taustalla 24 h:n välein, kun ”Muista minut” on käytössä | ✅ |
| 0.2.9 | **Miniselaimen Windows 11 Edge -uudelleenkäynnistyksen korjaus:** Korjaa ennenaikaisen peruutuksen, jonka aiheutti Edgen yhteensopivuuskerroksen uudelleenkäynnistäjä (`--edge-skip-compat-layer-relaunch`), seuraa selaimen elossaoloa CDP:n kautta, sulkeutuu siististi `Browser.close`-komennolla ilman yhtään orpoa prosessia ja ohjaa Steam-kaupan etusivulle osoitteen `/account/licenses/` sijaan | ✅ |
| 0.3.0 | **Säädettävä jatkuva virheenkorjausloki (`debug_log.py`):** 3 valittavaa tiedostolokin tasoa (**Pois** / **Vain tärkeät** / **Kaikki** eli täysi jäljitys, mukana `worker --debug`, HTTP-/CDP-/varanto-/kaatumiskoukut), jotka kirjoittavat yhteen jatkuvaan `steam_idle.log`-tiedostoon tyhjillä riveillä erotetuin käynnistyksin, salaisuuksien automaattinen peittäminen ja **📜 Loki**-välilehden pikatyökalurivi | ✅ |
| 0.3.1 | **Odotusajan kestävä automaattinen ohitus 3 yrityksen jälkeen ja napsautettava ohitettujen tietoikkuna:** Ohittaa automaattisesti yksittäiset ilmaispaketit, joita ei voi lunastaa tai jotka on aluelukittu, 3 vahvistetun muun kuin odotusajasta johtuvan hylkäyksen jälkeen (kokeilut kiertävät, joten mikään ei jumitu), tallentaa tarkat ohitussyyt `claimed_free.json`-tiedostoon ja tekee kohdan **Lisätty** alla olevasta tekstistä **`X ohitettu ↗`** napsautettavan, mukana luokkasuodatin, haku, Steam-kauppalinkki ja **↻ Yritä uudelleen** | ✅ |
| 0.3.2 | **Aina näkyvät, suuremmat ja kontrastiset vierityspalkit:** Pakottaa liukusäätimen vähintään 10 %:n korkuiseksi (`virtual_table.py`), joten yli 25 000–100 000 rivin luettelot eivät enää kutista sitä 1 pikseliin, nostaa kaikki vierityspalkit pysyvään noin 19 pikselin teräksensiniseen Steam-tyyliin tartuntaviivoin, sijoittaa ne ensin, jotta ne eivät koskaan leikkaudu, ja korvaa Loki-välilehden itsestään piiloutuvan vierityspalkin | ✅ |
| 0.3.3 | **Ilmaispakettien ohitus käsin hiiren oikean painikkeen valikosta:** Napsauta mitä tahansa pakettiriviä oikealla ohittaaksesi sen (tai peruaksesi ohituksen), avataksesi sen Steam-sivun tai kopioidaksesi sen AppID:n/SubID:n — vaikuttaa heti, jopa odotusajan ollessa käynnissä, ja näkyy kohdassa **👤 Ohitettu käsin** napsautettavassa **`X ohitettu ↗`** -ikkunassa | ✅ |
| 0.3.4 | **Satunnainen koko luettelon järkevyyskoe vähintään 3 estetyn ryvästä vastaan:** Ennen kuin 3 peräkkäistä `HTTP 500` -vastausta tulkitaan odotusajaksi, testaa enintään 2 uutta satunnaista pakettia koko luettelosta — purkaa jumit siististi jopa silloin, kun kärjessä on yli 10 peräkkäistä aluelukittua peliä (ja satunnaistaa myös odotusajan kokeilut) | ✅ |
| 0.3.5 | **Epäonnistuneiden satunnaiskokeiden siivous ja selkeämmät taulukon värit:** Epäonnistuneet satunnaiset järkevyys- ja odotusaikakokeet palaavat heti tilaan `"waiting"` alkuperäiselle sijalleen (ei jumiin jääneitä vihreitä rivejä) ja käyttöliittymä päivittyy ilman kilpailutilanteita; lämmin meripihka käynnissä oleville pyynnöille, vihreä vain lisätyille paketeille | ✅ |
| 0.3.6 | **Säädettävä saavutusten avaus- ja yleiskatsausjärjestys (7 tilaa + live-uudelleensekoitus):** Valittava järjestysvalikko kohdassa **🏆 Saavutukset** ja Asetuksissa (`Edistyminen`, `Eniten saavutuksia ensin`, `Vähiten ensin`, `Eniten avoinna ensin`, `Nimi A→Z`, `Nimi Z→A`, `Satunnainen + uudelleensekoitus`), jono järjestyy livenä uudelleen | ✅ |
| 0.3.7 | **Saavutustaulukon ja jonon 1:1-synkronointi ja uudelleenjonotus hiiren oikealla painikkeella:** Jo tarkistetut pelit, joiden saavutukset palvelin suojaa, näkyvät siististi merkinnällä `✔ tarkistettu (suojattu)` aidosti avointen pelien alla (ei hyppimistä käynnistettäessä/pysäytettäessä), ja hiiren oikealla painikkeella saa **↻ Tarkista saavutukset uudelleen** | ✅ |
| 0.3.8 | **Alustariippumaton vakaa julkaisu (Windows x64, macOS Apple Silicon ARM64, Linux x86_64 ja ARM64):** Täydellinen macOS-/Linux-Steamworks (`libsteam_api.dylib` Universal2/ARM64 ja `libsteam_api.so` ELF64), Steam-kansiot (myös Flatpak/Snap), macOS-/Linux-käyttöliittymän viimeistely, paketit `.dmg` / `.tar.gz` / `.deb` ja 4 käyttöjärjestelmän CI-/julkaisuketju | ✅ |
| 0.3.9 | **Tumma Windows-otsikkopalkki myös ilman kohdistusta, siistit pudotusvalikot ja yhden kohteen käynnistys/lunastus hiiren oikealla painikkeella:** Natiivi tumma Windows 10/11:n DWM-otsikkopalkki, joka pysyy tummana kohdistuksen poistuttua, ei jumiin jäävää sinistä tekstikorostusta valintaruuduissa, ja yksittäisen pelin/paketin käynnistys ja lunastus hiiren oikealla painikkeella kaikissa 3 tilassa (**⏱ Peliaika**, **🏆 Saavutukset**, **🎁 Ilmaispaketit**) | ✅ |
| 0.4.0 | Ilmaispaketit työntää uudet pelit livenä peliaikaan ja saavutuksiin | ✅ |
| 0.4.1 | Korjaus: suurennetun ikkunan sulkeminen ei enää napsauta läpi takana olevaan ikkunaan | ✅ |
| 0.4.2 | Uusi laitos: natiivi Flutter/Dart-työpöytäsovellus | ✅ |
| 0.4.3 | Flutter-laitos: kaikki Python-sovelluksen ominaisuudet sekä regressiotestit | ✅ |
| 0.4.4 | Flutter-laitos: kaikki asetukset, kansikuvien välimuisti, täydellinen virheenkorjausloki ja Windows-asennusohjelma | ✅ |
| 0.4.5 | Ilmaispaketit: live-tilastot, hakuasetukset paikan päällä, 8 lajittelujärjestystä | ✅ |
| 0.4.6 | Ilmaispakettien luettelo korjattu: saavutukset, lajittelu, taukojen syyt, nimet, AppID ja valinta | ✅ |
| 0.4.7 | Flutter: asetukset, jotka vain tallennettiin, toimivat nyt todella, varmistuskysymykset, ”Näytä lista” ja ”Testaa istunto” | ✅ |
| 0.4.8 | Flutter: hiiren oikean painikkeen valikot, ohitettujen täydellinen luettelo, selitykset, oma tietokansio, kaupan hakujärjestys | ✅ |
| 0.4.9 | Flutter-sovellus englanniksi ja saksaksi, kielenvaihtajan kera | ✅ |
| 0.5.0 | Python-sovellus: ilmaispakettien luettelon järjestys, tilavälilehdet ja napsautettavat ruudut | ✅ |
| 0.5.1 | Pelit, joista Steam kieltäytyy, ohitetaan saavutusajon aikana | ✅ |
| 0.5.2 | Erilliset asennusohjelmat Pythonille ja Flutterille, oikeat versiomerkinnät | ✅ |
| 0.5.3 | Python/Tkinter ja Flutter/Dart muuttuvat kahdeksi erilliseksi ohjelmaksi | ✅ |
| 0.5.4 | Koko kirjasto löytyy taas (Steamin uusi jaettu appinfo-välimuisti) | ✅ |
| 0.5.5 | Peliajan järjestys (vähiten jäljellä ensin) ja luotettava pysähtyminen tavoitteeseen | ✅ |
| 0.5.6 | Yksi luettelo käynnistysjärjestyksessä, saavutusten välilehdet, Flutter Portable yhtenä EXE-tiedostona | ✅ |
| 0.5.7 | 📱 Puhelinkaukosäädin molemmille ohjelmille | ✅ |
| 0.5.8 | Yhdistelmäasennusohjelma molemmille ohjelmille; jokainen asennusohjelma on myös päivittäjä | ✅ |
| 0.5.9 | Hakukenttä jokaisessa taulukon sarakkeessa | ✅ |
| 0.6.0 | Steamin todellinen ilmaislisenssien raja, HTTP 403 -korjaus, kaikki 84 tuloskoodia | ✅ |
| 0.6.1 | Siirrettävät versiot Linuxille (AppImage) ja macOS:lle (ZIP) | ✅ |
| 0.6.2 | Omistetut pelit Steam-tililtä, tarkistus ennen lunastusta, ohitettujen ja toivelistan suodattimet | ✅ |
| 0.6.3 | Suojatut saavutukset ohitetaan, hyvityssuoja | ✅ |
| 0.6.4 | Steam-kirjautumisevästeet säilytetään Windowsin tunnistetietojen hallinnassa | ✅ |
| 0.6.5 | 📱 Puhelinsovellus Androidille ja iPhonelle | ✅ |
| 0.6.6 | Ilmaispaketit: vain lahjoitukset, demot todella pois | ✅ |
| 0.6.7 | Saavutusnäkymä jokaiselle pelille: avaa tai lukitse yksittäisiä saavutuksia | ✅ |
| 0.6.8 | Saavutusten luonnollinen avaaminen: yleisimmät ensin, satunnaiset tauot | ✅ |
| 0.6.9 | Vahtitila: lunastaa määräaikaiset lahjoitukset automaattisesti | ✅ |
| 0.7.0 | Siivoa ilmaiset lisenssit | ✅ |
| 0.7.1 | Kerää keräilykortteja | ✅ |
| 0.7.2 | Idlaus pysähtyy, kun pelaat itse | ✅ |
| 0.7.3 | Käyttää Steamin omaa steamclient64.dll-tiedostoa | ✅ |
| 0.7.4 | Lunasta monta Steam-avainta yhdellä kertaa | ✅ |
| 0.7.5 | Toivelista ja tarjoushälytys | ✅ |
| 0.7.6 | Levytila ja asennukset | ✅ |
| 0.7.7 | Salattu puhelinkaukosäädin (TLS ja varmenteen kiinnitys) | ✅ |
| 0.7.8 | Pelitallennusten hallinta | ✅ |
| 0.7.9 | Käynnissä olevat pelit eivät enää näytä nykyistä ajoa kahdesti | ✅ |
| 0.8.0 | Valinnainen kirjaston siivous, älykkäämpi ilmaislisenssien siivous | ✅ |
| 0.8.1 | Älykkäämpi monivaiheinen jäljellä olevan ajan arvio, joka oppii rytmisi | ✅ |
| 0.8.2 | Varmenteet hyväksi todetuista kirjastoista (ei omaa salausta) | ✅ |
| 0.8.3 | Idlaustavoite ”tuntihinta” | ✅ |
| 0.8.4 | Varmennetut päivitykset, turvallisempi puhelinkaukosäädin, kooditarkistus käyty läpi | ✅ |
| 0.8.5 | Tilastojen kojelauta ja tilin arvo | ✅ |
| 0.8.6 | Yhteisöstandardit, mallipohjat ja wiki 17 kielellä | ✅ |
| 0.8.7 | Täydellinen wiki: 12 sivua 17 kielellä | ✅ |
| 0.8.8 | Wiki vedetty toistaiseksi takaisin | ✅ |
| 0.8.9 | Ilmaispaketit jatkaa internetkatkoksen jälkeen | ✅ |
| 0.9.0 | Täydellinen wiki: 12 sivua 17 kielellä | ✅ |
| 0.9.1 | Automaattikäynnistys tietokoneen mukana, jatkaminen uudelleenkäynnistyksen jälkeen, puhelimen hälytys yhteyden katketessa | ✅ |
| 0.9.2 | DLC:t ja modit ilman peruspeliään tunnistetaan | ✅ |
| 0.9.3 | Ilmaiset peruspelit ensin, maksulliset pelit ohitetaan, ”Yritä ohitettuja uudelleen” korjattu | ✅ |
| 0.9.4 | Suojattujen saavutusten uusi yritys, ilmaispakettien uudelleenlatausikkuna | ✅ |
| 0.9.5 | Ilmaispakettien välimuisti tallennetaan luettavana (yksi merkintä riviä kohti) | ✅ |
| 0.9.6 | Suojattujen saavutusten uusi yritys valikosta omalla välilehdellään | ✅ |
| 0.9.7 | Rehelliset laskurit haun aikana, ikkunat avautuvat sovellusikkunan päälle | ✅ |
| 0.9.8 | Selkeä syy jokaiselle kauppasivulle, jolla ei ole ilmaislisenssiä | ✅ |
| 0.9.9 | Asennusohjelma sulkee ensin käynnissä olevan ohjelman, säilyttää työpöydän pikakuvakkeen, Design Alpha -ulkoasu | ✅ |
| 1.0.0 | Early Access tunnistetaan, Steam päättää aktivointirajasta | ✅ |
| 1.0.1 | Design Alpha -asennusohjelma näyttää kopioitujen tiedostojen live-luettelon | ✅ |
| 1.0.2 | Kaatumisen kestävä tallennus molemmissa sovelluksissa, julkaisuportti | ✅ |
| 1.0.3 | Paketit lunastetaan siinä järjestyksessä, jonka luettelo näyttää | ✅ |
| 1.0.4 | Jokainen julkaisu rakentaa täsmälleen sen commitin, joka käynnisti sen | ✅ |
| 1.0.5 | Ei enää väärää ilmoitusta ”istunto vanhentunut” Steamin rajalla | ✅ |
| 1.0.6 | Asetussivu jopa kolmessa sarakkeessa leveillä näytöillä | ✅ |
| 1.0.7 | Jäljellä oleva kokonaisaika kaikille kolmelle tilalle | ✅ |
| 1.0.8 | Yhdistetty tavoite, tavoitteen vaihtaminen livenä ajon aikana | ✅ |
| 1.0.9 | Saavutusmäärä kuten Steam-profiilissa (vaihdettavissa) | ✅ |
| 1.1.0 | 🤖 Tekoälyavustajat (MCP): Claude, ChatGPT/Codex, Gemini CLI, Cursor … voivat lukea ja (valinnaisesti) ohjata ohjelmaa | ✅ |
| 1.1.1 | ”Yhdistä Claude Desktop” löytää Clauden uuden tietokansion | ✅ |
| 1.1.2 | Jatkaa toimintaansa kellon vieressä (ilmaisinalueen kuvake ja yleiskatsaus), muistaa ikkunan | ✅ |
| 1.1.3 | Steam-profiilin tarkistus selitetty asetuksissa ja voidaan aloittaa alusta; profiilin luku korjattu | ✅ |
| 1.1.4 | Täydellinen tiekartta taas, jokaisesta julkaisusta tulee GitHub-käyttöönotto | ✅ |
| 1.1.5 | Windowsin .exe omalla käynnistyslataimella ja tiedoston tiedoilla (julkaisija Rheinwolf), vähemmän Defenderin vääriä hälytyksiä | ✅ |
| 1.1.6 | Jokainen julkaisu saa myös pakettinsa; vanhat julkaisut kirjattu käyttöönottoina | ✅ |
| 1.1.7 | Jokainen JSON-tiedosto luettava ja järjestetty A–Z / 0–∞, uudet merkinnät omille paikoilleen | ✅ |
| 1.1.8 | Natiivit Windows ARM64 -lataukset molemmille ohjelmille (Steam-taustaprosessi pysyy x64:nä) | ✅ |
| 1.1.9 | Koko Steam-luettelon välimuisti (päivitä / rakenna uudelleen) ja oma välimuistikansio | ✅ |
| 1.2.0 | Luettelo indeksoi jokaisen sovelluksen (demot, DLC:t, modit …) kauppatietoineen, mukana tilastoikkuna | ✅ |
| 1.2.1 | Yksi yhteinen muutosloki: yhteiset muutokset kirjoitetaan kerran | ✅ |
| 1.2.2 | Puhelimen pariliitos salattu Windowsilla, kertakäyttökoodit, tietokone löytyy uudelleen, oma TOTP-salasana, sovelluksen aloitusnäyttö | ✅ |
| 1.2.3 | Flutter-korjaus: vanhojen asetusten salaaminen ei enää estä config.json-tiedostoa | ✅ |
| 1.2.4 | Yksi animoitu Windows-asennusohjelma molemmille ohjelmille (x64/ARM64), yksittäiset tiedostot yhdessä ZIP-paketissa | ✅ |
| 1.2.5 | Päivitys sekunneissa ilman asennusohjelmaa: lataus taustalla, yksi napsautus, käynnissä olevat pelit jatkavat | ✅ |
| 1.2.6 | Flutter-ohjelma Linuxissa ja macOS:ssä, oma asennusohjelma Linuxille (.run) ja macOS:lle (.dmg) | ✅ |
| 1.2.7 | Steam-kirjautuminen kestää päivitykset, kirjautumisikkunan sulkeminen ei enää jumita painiketta | ✅ |
| 1.2.8 | Steam-profiilin tarkistus kattaa taas koko luettelon (määrät ensin, 429 hidastaa) | ✅ |
| 1.2.9 | Steamin oma steamclient64.dll on oletus kaikkialla (pelin DLL = virheenkorjausvalinta) | ✅ |
| 1.3.0 | Jokainen käyttöönotto nimeää versionsa, ei enää aukkoja | ✅ |
| 1.3.1 | Kaikki välimuistit yhdessä SQLite-tiedostossa (steam_cache.db), välimuistin hallinta asetuksissa | ✅ |
| 1.3.2 | Version 1.3.1 täydellinen Windows-julkaisu (Flutter-testit myös Windowsissa) | ✅ |
| 1.3.3 | Aina uusin SQLite molemmissa ohjelmissa, versio näkyy välimuistin hallinnassa | ✅ |
| 1.3.4 | Välimuistin hallinta livenä ja oikein, ilmaispakettien välimuisti kaikkine lajeineen | ✅ |
| 1.3.5 | Windows-asennusohjelman esiversio jokaiselle pull requestille (kokeile ennen julkaisua) | ✅ |
| 1.3.6 | Kaikkien salaisuuksien AES-256-salaus jokaisessa järjestelmässä + siirtopaketti (Argon2id) | ✅ |
| 1.3.7 | Tilastojen ja saavutusten muokkain (muokkaa arvoja kuten SAM/SGI, varmuuskopiot, 20 valintaa) | ✅ |
| 1.3.8 | Idlausaikataulut: milloin kukin toiminto saa olla käynnissä (säännöt, toiminnoittain, päivämääräväli) | ✅ |
| 1.3.9 | Tallennuspaikat Steam Cloudin ulkopuolella Ludusavi-tietokannasta | ✅ |
| 1.4.0 | Python-käyttöliittymä 17 kielellä, seuraa järjestelmän kieltä | ✅ |
| 1.4.1 | Pelitallennusten muokkain (JSON/INI/XML/plist/SQLite/rekisteri/heksa, varmuuskopio ennen jokaista muutosta, 22 valintaa) | ✅ |
| 1.4.2 | Natiivi iPhone-sovellus ja Liquid Glass (iOS 26), uudet sovelluskuvakkeet, 26 ulkoasuvalintaa | ✅ |
| 1.4.3 | Flutter-käyttöliittymä 17 kielellä, seuraa järjestelmän kieltä | ✅ |
| 1.4.4 | Korjaus: Python-ikkuna jumittui kohtaan ”Tarkista päivitykset” | ✅ |
| 1.4.5 | Korjaus: Ilmaispaketit ei enää luettele julkaisemattomia (”Tulossa pian”) pelejä | ✅ |
| 1.4.6 | Välimuisti ja Steam-luettelo yhdessä paikassa, profiilin tarkistus ei enää ala alusta kirjastosta | ✅ |
| 1.4.7 | Oma Pelitallennukset-välilehti: hae koko kirjastosta, muokkaa, varmuuskopioi tai avaa tallennukset yhdellä napsautuksella; hiiren oikea painike → Muokkaa tallennusta | ✅ |
| 1.4.8 | Korjaus: hiiren rulla vieritti myös valintaikkunan takana olevaa ikkunaa | ✅ |
| 1.4.9 | Kauppahaku-välilehti: koko Steam-luettelo, suodattimet, esiasetukset, omistettujen pelien piilotus | ✅ |
| 1.5.0 | Päivitysikkuna näyttää yhteiset muutokset; päivitys yhdellä napsautuksella kaikille käyttäjille tehdyissä asennuksissa | ✅ |
| 1.5.1 | Ilmaispaketit: tarkka suodatin arvosanan, tunnisteiden ja kielen mukaan, pelitestit, tauko pelatessasi | ✅ |
| 1.5.2 | Idlaus pysähtyy, kun pelaat toisella laitteella (esim. Steam Deckillä) | ✅ |
| 1.5.3 | Kokoelmat täyttyvät itsestään säännöillä (demot, 100 %, lajityyppi, tunnisteet, arvosana …), mukana esikatselu ja varmuuskopio | ✅ |
| 1.5.4 | Avaustahti kuin läpipeluussa: järjestys ja tauot maailmanlaajuisista osuuksista tai kaverin julkisesta profiilista | ✅ |
| 1.5.5 | Komentorivi ja palvelintila ilman ikkunaa sekä Docker-levykuva, jossa on Steam | ✅ |
| 1.5.6 | Tekoälyavustajat myös Flutter-ohjelmassa; oikea Claude-liitännäinen jokaisessa julkaisussa; yhteysikkuna merkkivaloineen | ✅ |
| 1.5.7 | Pelitallennukset selkokielellä, huijausvalikko 20 pelille, modit niiden omasta GitHub-tietovarastosta (vain offline-pelit) | ✅ |
| 1.5.8 | Uusi Python-ikkuna (Qt) teemoineen, kiertovalo ja sulava vieritys; klassinen ikkuna pysyy saatavilla | ✅ |
| 1.5.9 | Vaihda omien Steam-tiliesi välillä ilman salasanaa; jokaisella tilillä omat luettelot ja asetukset | ✅ |
| 1.6.0 | Yksi animoitu asennusohjelma Linuxille: molemmat ohjelmat, x86_64 ja ARM64 yhdessä tiedostossa | ✅ |
| 1.6.1 | Keräilykortit, tavaraluettelo ja yhteisön kauppapaikka yhdessä ikkunassa: hinnat, jalokiviarvot, puuttuvat kortit, myynti vasta kyllä-vastauksesi jälkeen | ✅ |
| 1.6.2 | Steam-tapahtumien apuri: mitä ale antaa ilmaiseksi, mikä on vielä avoinna, päivämäärät ja muistutukset; löytöjono pyynnöstä | ✅ |
| 1.6.3 | Hallitse kuvakaappauksia (varmuuskopioi, palauta, vie, lisää) ja Workshop-tiedostoja, myös poistettujen pelien jäänteitä | ✅ |
| 1.6.4 | Idlaustavoite ”niin kauan kuin ihmiset tarvitsevat pelin läpipeluuseen” (IGDB tai omat aikasi) ja kirjaston sarake | ✅ |
| 1.6.5 | Kirjastosi nopein 100 %, oppaiden haku jokaiselle saavutukselle, kaavio avauksistasi ajan mittaan | ✅ |
| 1.6.6 | Käytä vapaat saavutuspaikat peliaikaan | ✅ |
| 1.6.7 | Flutter-ohjelma: käytettävissä heti päivityksen jälkeen, käynnissä olevat pelit pysyvät näkyvissä, ikkuna avautuu oikealle näytölle | ✅ |
| 1.6.8 | Puuttuvat pelikuvat täydennetään Steamistä ja SteamGridDB:stä, kuvat Python-kirjastoluettelossa | ✅ |
| 1.6.9 | Steam-perhe: lainatut pelit omistajineen ja varovaiset säännöt niiden idlaukseen | ✅ |
| 1.7.0 | Kaikki uudet toiminnot testattu yhdessä: yhteiset paikat, pienet ikkunat ja jäljelle jääneet saksankieliset tekstit korjattu | ✅ |
| 1.7.1 | Päivitysikkuna ja koko muutosloki omalla kielelläsi; keskeneräiset julkaisut ohitetaan | ✅ |
| 1.7.2 | Uusi ikkuna: sulava vieritys, suodattimet odottamatta, kuvat luetaan ennakkoon; pelit jatkavat, kun vaihdat ikkunaa | ✅ |
| 1.7.3 | Asennusohjelma päivittää pelien ollessa käynnissä | ✅ |
| 1.7.4 | Koko Steam-kaupan kuvat etukäteen, jos haluat: koko mitataan ensin, tauko ja jatkaminen | ✅ |
| 1.7.5 | Pelit ilman lisenssiä lasketaan tarkistetuiksi eivätkä jää ikuisesti avoimiksi | ✅ |
| 1.7.6 | Rivinumerot jokaisen peliluettelon vasemmassa reunassa, vain avuksi vieritettäessä | ✅ |
| 1.7.7 | Automaattiset päivitykset: pois, vain lataus tai asennus itsestään, omat hakuajat eikä Windowsin kyselyä | ✅ |
| 1.7.8 | Kaupan kuvat latautuvat taas Steamin siirrettyä kuvapalvelimensa, ja virheet kertovat todellisen syyn | ✅ |
| 1.7.9 | Uusi ikkuna on järjestetty ja tiivis: omat valikkokohdat, keskitetyt asetukset, luetteloiden ja ikkunan zoomaus | ✅ |
| 1.8.0 | Automaattiset päivitykset eivät enää odota Ilmaispaketteja, jotka jatkaa sen jälkeen siitä, mihin jäi | ✅ |
| 1.8.1 | Ilmaispaketit jatkaa päivityksen jälkeen myös silloin, kun Steam-kirjautumista ei ole tallennettu | ✅ |
| 1.8.2 | Peliaika lasketaan kerran: oikeat tunnit päivityksen, pysäytyksen tai tauon jälkeen | ✅ |
| 1.8.3 | Kaikki kansiot yhdessä yleiskatsauksessa: siirrä kukin omaan paikkaansa, turvallisesti kopioituna ja vertailtuna | ✅ |
| 1.8.4 | Uudet ilmaispaketit saapuvat livenä Steamin muutosluettelosta ja menevät jonon kärkeen | ✅ |
| 1.8.5 | Päivitykset voidaan ilmoittaa push-viestillä sen sijaan, että niitä haettaisiin; kiinteä hakuaika on poissa | ✅ |
| 1.8.6 | Päivityksen jälkeen ikkuna palaa suurennettuna ja omalle näytölleen, vaikka se olisi ollut pienennettynä | ✅ |
| 1.8.7 | Kellon vieressä oleva kuvake on paikallaan niin kauan kuin ohjelma on käynnissä | ✅ |
| 1.8.8 | Push-viestit puhelimeen, vaikka puhelinsovellus olisi suljettu, sekä hälytys, kun tietokone hiljenee | ✅ |
| 1.8.9 | Korttimarkkinat: korkein ostotarjous, uudet hinnat omille myynti-ilmoituksille, lisäkorttipakkojen teko ja avaaminen, yhteisökirjautuminen korjattu | ✅ |
| 1.9.0 | Läpipeluuaika, Steam Deck ja ProtonDB kauppahaussa ja kokoelmasäännöissä, mallipohjat ”Hallittu” ja ”Kesken jätetyt” | ✅ |
| 1.9.1 | Merkit näyttävät, mitä puuttuvia kortteja SteamCardExchangen botilla on varastossa, linkin kera (vaihtotarjouksia ei lähetetä) | ✅ |
| 1.9.2 | Steam Deck: Decky-liitännäinen näyttää idlauksen tilan pelitilassa ja käynnistää tai pysäyttää tietokoneen | ✅ |
| 1.9.3 | Tavaraluettelo pääsivuna: suodata, suojaa ja myy kaikki, mitä et koskaan käytä | ✅ |
| 1.9.4 | Ansalanka: sovellus huomaa itse, kun Steam ei lisää peliaikaa tai näyttää muita tunteja | ✅ |
| 1.9.5 | Sijametsästäjä tilastosivulla: peliaika yhteensä, live-lähtölaskenta seuraavaan tavoitteeseen, oma arvonimi | ✅ |
| 1.9.6 | Raportti joka aamu puhelimeesi: tunnit, uudet ilmaiset pelit, saavutukset ja virheet eilisestä alkaen | ✅ |
| 1.9.7 | Yksi painike pysäyttää kaiken, toinen myös sulkee ohjelman kokonaan | ✅ |
| 1.9.8 | Vuosikatsaus: tietokoneesi henkilöstökansio tunteineen, työvuoroineen ja työtodistuksineen, vain kirjatuista tiedoista | ✅ |
| 1.9.9 | Ilmoitus, kun käynnistät itse 33. pelin; idlaava peli voi väistyä | ✅ |
| 2.0.0 | Steam-kirjautuminen uusii itsensä ajoissa; jos se silti vanhenee, vain Ilmaispaketit odottaa | ✅ |
| 2.0.1 | Sijametsästäjä myös klassisessa ikkunassa, sama kokonaispeliaika kaikkialla, Steamin raja selitetty kielelläsi | ✅ |
| 2.0.2 | Paljon vähemmän muistia: Steam-luettelo on RAM-muistissa vain kerran tai halutessasi vain sen aktiivinen osa | ✅ |
| 2.0.3 | Kirjaudu Steamiin puhelimesta: yksi napautus avaa Steam-sovelluksen, Ilmaispaketit jatkaa | ✅ |
| 2.0.4 | Python-ohjelman nopeampi käynnistys: ikkuna, yleiskatsaus ja käynnissä olevat pelit ensin, loput yksi kerrallaan | ✅ |
| 2.0.5 | iPhone-sovellus: jokainen kortti ja jokainen peli avaa sivun, iOS 27 -ulkoasu, live-aktiviteetti, widgetit, Siri; samat sivut Androidissa | ✅ |
| 2.0.6 | iPhone-sovelluksen nimi on nyt *Idle Remote*, demo ilman tietokonetta, valmisteltu TestFlightille ja AltStore PALille | ✅ |
| 2.0.7 | Python-ohjelman sulava uusi ikkuna: teemat, sivut ja luettelot reagoivat heti, käynnissä olevat pelit ovat vihreitä | ✅ |
| 2.0.8 | Jopa 32 suosikkipelin soittolistat, jotka pyörivät kunnes pysäytät ne, ja tila vain maksullisille peleille | ✅ |
| 2.0.9 | Tietokoneen valaistus (RGB): näppäimistö, hiiri ja tuulettimet näyttävät ikkunan kiertovalon | ✅ |
| 2.1.0 | Peliaikaluettelo välilehtineen Kaikki, Avoinna, Valmiit ja Ohitetut, aina livenä | ✅ |
| 2.1.1 | Kauppahaku edullisille pelipaketeille hintoineen uutta peliä kohti, ja merkityt pelit menevät yhdessä Steam-ostoskoriin | ✅ |
| 2.1.2 | Steam Ladder sijametsästäjässä: sijasi maailmassa, alueella ja maassa sekä kenet ohitat seuraavaksi | ✅ |
| 2.1.3 | Kansioiden siirto: palkki liikkuu koko ajan; ponnahdusikkunat avautuvat siellä, missä ohjelma on; koko muutosloki säilytetään offline-tilassa | ✅ |
| 2.1.4 | Yksi kuvavarasto kaikille ikkunoille; peliluettelo, toivelista, tavaraluettelo ja hinnat ovat paikalla heti käynnistyksen jälkeen; kaikki välimuistit yhdessä taulukossa | ✅ |
| 2.1.5 | Liitä vanha tietokansio uuden Windowsin jälkeen: tunnistetaan ja yhdistetään, mitään ei korvata | ✅ |
| 2.1.6 | Puhelinkaukosäädin liikkeellä ilman VPN:ää: omalla ilmaisella Cloudflare-tililläsi olevan postilaatikon kautta; Tailscale pysyy vaihtoehtona vaiheittaisine ohjeineen | ✅ |
| 2.1.7 | Idlaavat pelit väistyvät itsestään, kun käynnistät pelin, joten määrä pysyy 32:ssa; ei enää 33 peliä päivityksen jälkeen | ✅ |
| 2.1.8 | Saavutukset lasketaan kerran ajon aikana; peliaika ja tilarivi seuraavat avointa näkymää; klassinen ikkuna piirtyy viiveettä | ✅ |
| 2.1.9 | Pakettiluettelo: jokainen Steamin paketti välimuistitietokannassa, tuoreena Steamin muutosluettelon avulla | ✅ |
| 2.2.0 | Muutoslokin ikkuna: keskeneräiset versiot on merkitty, ja jokaisen vanhemman version voi palauttaa | ✅ |
| 2.2.1 | Taulukko saavutusvälilehdellä: kirjasto, ilmaispaketit ja jokainen Steamin peli, kunkin kohdalla se, mitä Steam-profiili laskee | ✅ |
| 2.2.2 | Puhelinkaukosäädin: osoiteluettelo kertoo, miten Cloudflare liittyy asiaan ja onko se määritetty | ✅ |
| 2.2.3 | Puhelinkaukosäädin: yksi kortti kotiin ja liikkeelle, kiinteä osoite ja tieto käytössä olevasta tiestä | ✅ |
| 2.2.4 | Puhelinsovellus: avautuu suoraan päätietokoneeseen, yleiskatsauksen voi poistaa käytöstä, yhteyden tie näytetään | ✅ |
| 2.2.5 | Uusi README: merkit, sovelluskuvake ja kuvat | ✅ |
| 2.2.6 | Puhelinsovellus: ping-painike, joka näyttää millisekunnit tietokoneelle ja takaisin, muutosloki napauttamalla sovelluksen versiota | ✅ |
| 2.2.7 | Yhteiset paikat: kauimpana tavoitteestaan oleva peli pitää tauon, lähes valmis ei enää odota uudelleenkäynnistyksen jälkeen | ✅ |
| 2.2.8 | Yksi ikkuna tietokoneohjelmalle, Qt-ikkuna; klassinen ikkuna ja tietokoneen Flutter-ohjelma saavat jäähyväisjulkaisun | ✅ |
| 2.2.9 | Yksi ohjelma tietokoneelle, osa 1: Flutter-ohjelmaa ei enää rakenneta | ✅ |
| 2.3.0 | Yksi ohjelma tietokoneelle, osa 2: lähdekoodi poistettu | ✅ |
| 2.3.1 | Yksi ohjelma tietokoneelle, osa 3: loput poistettu | ✅ |
| 2.3.2 | Yksi ohjelma tietokoneelle: Flutter-ohjelma ei ole enää mukana, puhelinsovellukset pysyvät | ✅ |
| 2.3.3 | Pingin historia: jokainen mittaus säilytetään tietokoneella, molempiin suuntiin, ja näytetään puhelinsovelluksessa | ✅ |
| 2.3.4 | Uudet kuvat READMEssä: yksi ohjelma tietokoneelle | ✅ |
| 2.3.5 | Päivitykset näkyvillä: painikkeet otsikkopalkissa, Windows-ilmoitus lähtölaskentoineen ja kortti, kun ikkuna on poissa | ✅ |
| 2.3.6 | Vikoja arjen käytöstä: käytössä olevat tiedostot, pelit, joista Steam kieltäytyy, ja kauppapaikan kirjautuminen | ✅ |
| 2.3.7 | Ilmoitukset suoraan puhelinsovelluksesta ilman ntfy-palvelua: Androidissa heti, iPhonelle valmisteltu | ✅ |
| 2.3.8 | Tavaraluettelo säilyy pysyvästi: sisältö, hinnat, hintahistoria ja halutessasi koko Steam-markkinat | ✅ |
| 2.3.9 | Ikkuna ei enää jumitu, kun avaat muutoslokin | ✅ |
| 2.4.0 | Tavaraluettelon jokaisen esineen historia: montako sinulla oli, mitä se maksoi ja milloin | ✅ |
| 2.4.1 | Vain kaksi nimeä jäljellä: työpöytäsovellus ja puhelinsovellus | ✅ |
| 2.4.2 | Ikkuna ei enää jumitu tavaraluettelon latautuessa; Steam-markkinat kertoo, mitä se odottaa | ✅ |
| 2.4.3 | Koko sovelluksen kaikki välimuistiasetukset ovat järjestettyinä yhdessä paikassa asetuksissa | ✅ |
| 2.4.4 | Halutessasi jokaisen Steam-markkinoiden esineen hintahistoria ja erilliset päivitysvälit omille esineillesi ja koko markkinoille | ✅ |
| 2.4.5 | Puuttuvan DLC:n saavutukset eivät enää estä ajoa, ja ohjelma näyttää, missä DLC:ssä loput ovat ja mitä se maksaa | ✅ |
| 2.4.6 | Ilmaispaketit etsii jokaisen pelin ilmaiset DLC:t ja lisää ne heti pelin jälkeen | ✅ |
| 2.4.7 | Ilmaispaketit laskee taas oikein: ei enää ”vielä lataamattomia” paketteja, jotka ovat jo luettelossa | ✅ |
| 2.4.8 | Puhelinsovellus: loki pienenä päätteenä | ✅ |
| 2.4.9 | Sijametsästäjä: vertaa vain maksullisia pelejä, live-tunnit iPhonessa | ✅ |
| 2.5.0 | Android-sovellus: rakennettu alusta asti uudelleen Pixel-ulkoasuun | ✅ |
| 2.5.1 | Internetkatkos: pelit jatkavat, sen jälkeen sovellus vertaa Steamiin, ja puhelimen infotaulu näyttää tuloksen | ✅ |
| 2.5.2 | Android-sovellus päivittää itsensä, aivan muutoslokin vieressä; iPhone-sovellus kertoo, kun uusi versio on tullut | ✅ |
| 2.5.3 | Vähemmän jumituksia: ilmaispaketit, tavaraluettelo ja tilastot eivät enää pidättele ikkunaa | ✅ |
| 2.5.4 | Avaustahti oikeiden profiilien mukaan: useita profiileja, esikatselu peliä kohti, oma profiili peliä kohti, rauhalliset yöt | ✅ |
| 2.5.5 | Muiden kuin Steam-pelien tallennukset ja turvallisemmat varmuuskopiot Windowsin rekisterissä olevista tallennuksista | ✅ |
| 2.5.6 | Nopea käynnistys: ikkuna avautuu heti, kun yleiskatsaus on valmis, muut sivut seuraavat rauhallisella hetkellä | ✅ |
| 2.5.7 | Hallitse puhelimia: luettelo kaikista pariksi liitetyistä puhelimista, kullekin omat oikeudet (vain katselu, ohjaus, ylläpitäjä), yksittäisten puhelinten uloskirjaus | ✅ |
| 2.5.8 | Viestin tietokoneen ja puhelinten välillä: yksityis- ja ryhmäkeskustelut, päästä päähän salattuna | ✅ |
| 2.5.9 | Saavutussarjat palkkeineen ja omine tavoitteineen; käsin avaaminen ohittaa sen, mikä ei ole ulottuvilla | ✅ |
| 2.6.0 | Uutiset Discordiin, Telegramiin, Home Assistantiin tai omaan osoitteeseesi, kullekin oma viestivalikoima ja testipainike | ✅ |
| 2.6.1 | Seurantalista Steam-markkinoiden esineille ja hintahälytys tietokoneella ja puhelimessa | ✅ |
| 2.6.2 | Ei enää harvinaista kaatumista ikkunan avautuessa tai sulkeutuessa | ✅ |
| 2.6.3 | iPhone-sovellus: viestin toimii demossa ja kertoo, kun avainnippu on lukossa | ✅ |
| 2.6.4 | Näyttää ja ilmoittaa ilmaiset pelit Epicissä, GOGissa ja Prime Gamingissa, mukana päättymispäivä ja linkki kauppasivulle | ✅ |
| 2.6.5 | Vaihda ylimääräisiä keräilykortteja yksi yhteen kavereiden kanssa | ✅ |
| 2.6.6 | Itsetuhotila: koko kirjasto yhdellä kertaa | ✅ |
| 2.6.7 | Korjattu: väärät otsikot asetuksissa | ✅ |
| 2.6.8 | Vuosikatsaus ja Steam Replay -sivu: Steamin omat luvut sovelluksen lukujen vieressä | ✅ |
| 2.6.9 | Korjattu: itsetuhotila Macissa | ✅ |
| 2.7.0 | Korjattu: yksi merkintä Windowsin tehtäväpalkissa ja Käynnistä-valikossa | ✅ |
| 2.7.1 | Korjattu: asennusohjelma ei enää luovuta jo päättyneen ohjelman takia | ✅ |
| 2.7.2 | Liitä puhelin pariksi mistä tahansa, mobiilidatalla ja VPN:n ollessa päällä | ✅ |
| 2.7.3 | iPhone näyttää oman nimensä, ja valitsemasi desimaalit ovat voimassa kaikkialla | ✅ |
| 2.7.4 | Puhelimen loki on live ja niin pitkä kuin haluat | ✅ |
| 2.7.5 | Android-sovellus: takaisin vanhempaan versioon ja uusi nimi | ✅ |
| 2.7.6 | Peliaika yhteensä jopa 20 desimaalilla, attosekunteihin asti jaettuna | ✅ |
| 2.7.7 | Vuosikatsaus on nyt myös puhelimessa | ✅ |
| 2.7.8 | Selainlaajennus, joka näyttää Steamin sivuilla, kuinka pitkällä peli on täällä | ✅ |
| 2.7.9 | Tietokone pysyy hereillä idlatessaan ja voi mennä nukkumaan, kun kaikki on valmista | ✅ |
| 2.8.0 | Noppa valitsee omasta kirjastostasi, mitä pelaat tänään | ✅ |
| 2.8.1 | Julkaisukalenteri näyttää, milloin toivelistasi pelit ilmestyvät | ✅ |
| 2.8.2 | Puhelinsovellus: Android 7.0 tavoittaa taas GitHubin | ✅ |
| 2.8.3 | Puhelinsovellus: loki ei enää katkea latautuessaan | ✅ |
| 2.8.4 | Sijametsästäjä: pelkistetyt lähtölaskennat, toinen tavoite ja kokonaissumma päivinä | ✅ |
| 2.8.5 | Kuittaa internetkatkokset, katso ne myöhemmin uudelleen ja näe kaikki IP-osoitteet | ✅ |
| 2.8.6 | Ansalanka: kuinka paljon puuttuu, miksi ja miten sen voi korjata | ✅ |
| 2.8.7 | Puhelinsovellus: Android-puhelimet näyttävät mallinsa | ✅ |
| 2.8.8 | Puhelin voi tuoda mukaan toisen puhelimen | ✅ |
| 2.8.9 | Puhelinkaukosäädin: kaikki yhdellä selkeällä sivulla, yhdellä QR-koodilla | ✅ |
| 2.9.0 | Android-sovellus: demo ilman tietokonetta, valmis Google Playhin | ✅ |
| 2.9.1 | Käyttöönottoavustaja: askel askeleelta tärkeimpien asetusten läpi | ✅ |
| 2.9.2 | Sijametsästäjä: jokainen seuraava sija, myös kaukana 100 parhaan alapuolella | ✅ |
| 2.9.3 | Puhelinsovellus: pitkät arvot eivät enää litistä tekstiä | ✅ |
| 2.9.4 | Puhelinluettelo: kuinka vanha Androidin tietoturvapäivitys on? | ✅ |
| 2.9.5 | Viestin: samat asetukset kaikilla laitteilla | ✅ |
| 2.9.6 | Ilmoitukset: yksi viesti 29:n sijaan ja siistimmät asetukset | ✅ |
| 2.9.7 | Samat asetukset kaikilla laitteilla, ei vain viestimessä | ✅ |
| 2.9.8 | Ohjelman asetukset puhelimessa | ✅ |
| 2.9.9 | Puhelinsovellus: demo ei enää sekoitu oikeaan tietokoneeseesi | ✅ |
| 3.0.0 | Kysy Steam Ladderilta uudelleen yhdellä napautuksella, puhelimessa ja tietokoneella | ✅ |
| 3.0.1 | Sijametsästäjä: sijat ja tunnit yhdessä luettelossa ja lukukortit ylimpänä | ✅ |
| 3.0.2 | Itsetuhotila: asennetut pelit oikeasti, eikä mikään puhelin saa käynnistää sitä | ✅ |
| 3.0.3 | Ilmaiset ja maksulliset pelit idlaavat peräkkäin, ja sinä valitset ensimmäisen luettelon | ✅ |
| 3.0.4 | Kaikki avoinna olevat keräilykortit yhdellä kierroksella ja viesti, kun kortti on saapunut | ✅ |
| 3.0.5 | Samankokoiset luettelot jokaisessa tilassa ja vain kokonaisia rivejä | ✅ |
| 3.0.6 | Yksi numero jokaiselle muutokselle ja sivu apua ja yhteydenottoa varten | ✅ |
| 3.0.7 | Pienet juhlat, kun kokonaispeliaikasi saavuttaa tavoitteen, tietokoneella ja puhelimessa | ✅ |
| 3.0.8 | Takaa-ajolaskin pelin peliaikarankingille | ✅ |
| 3.0.9 | Mitä idlaus maksaa sähkönä | ✅ |
| 3.1.0 | Android: widget aloitusnäytölle | ✅ |
| 3.1.1 | Kerro tietokoneellesi, mitä tehdä: äänikomennot puhelinsovelluksessa | ✅ |
| 3.1.2 | Vertaa peliaikaasi Steam-kavereihisi | ✅ |
| 3.1.3 | iPhone: widget saa Androidin kiinni | ✅ |
| 3.1.4 | Android- ja iPhone-sovellukset samalla viivalla | ✅ |
| 3.1.5 | Puhelimen asetukset uudessa järjestyksessä, alusta alkaen samat kaikkialla | ✅ |
| 3.1.6 | Tallenna-painike sen sijaan, että kaikki muuttuisi heti | ✅ |
| 3.1.7 | Peliaika rakennetaan lohkoista, omalla sivullaan | ✅ |
| 3.1.8 | Tietoturvalöydökset tarkistettu ja aukot suljettu | ✅ |
| 3.1.9 | Korjauksia peliaikasuunnitelmiin ja puhelinsovelluksiin | ✅ |
| 3.2.0 | Menetetyt 100 %: valmiit pelit, jotka saivat uusia saavutuksia | ✅ |
| 3.2.1 | Vertaa peliaikaasi kavereihin myös puhelimessa | ✅ |
| 3.2.2 | Piilota yksittäisiä pelejä jokaisesta luettelosta | ✅ |
| 3.2.3 | Selainlaajennus: hinta ja alin hinta kauppasivuilla | ✅ |
| 3.2.4 | Omien peliesi uutiset ja päivitystiedot | ✅ |
| 3.2.5 | Myy koko tavaraluettelo omaan tahtiisi | ✅ |
| 3.2.6 | Vertaa saavutuksiasi Steam-kavereihisi | ✅ |
| 3.2.7 | Osta puuttuvat keräilykortit yhtenä pakettina | ✅ |
| 3.2.8 | Korjauksia myyntiin, kavereihin, uutisiin ja piilotettuihin peleihin | ✅ |
| 3.2.9 | Näkymätön kavereille | ✅ |
| 3.3.0 | Maksetut hinnat | ✅ |
| 3.3.1 | Korttivahti | ✅ |
| 3.3.2 | Korjauksia korttivahtiin, pysäyttämiseen ja tilin vaihtoon | ✅ |
| 3.3.3 | Toivehinnat toivelistallesi | ✅ |
| 3.3.4 | Pelitallennukset varmuuskopioituvat itsestään | ✅ |
| 3.3.5 | Steam-tasosi ja halvin tie ylöspäin | ✅ |
| 3.3.6 | Turvallisemmat pelitallennusten varmuuskopiot, korjauksia toivehintoihin ja Steam-tasoon | ✅ |
| 3.3.7 | Steam-tarkistus huomaa, kun Steam muuttaa jotakin | ✅ |
| 3.3.8 | Kuvakaappaukset kopioituvat itsestään omaan kansioosi | ✅ |
| 3.3.9 | Turvallisemmat kuvakaappausten kopiot ja hellävaraisempi Steam-tarkistus | ✅ |
| 3.4.0 | Mitkä pelit voivat lähteä, kun asema on täynnä | ✅ |
| 3.4.1 | Päiväkirja siitä, mitä todella pelasit | ✅ |
| 3.4.2 | ”Vapauta tilaa” ja ”Pelipäiväkirja” kertovat samaa, eikä mitään lähde kysymättä | ✅ |
| 3.4.3 | Palkintokaappi harvinaisimmille saavutuksillesi | ✅ |
| 3.4.4 | Pura häpeäpinosi | ✅ |
| 3.4.5 | ”Palkintokaappi” täyttyy ilman saavutustilaa, ja ”Häpeäpino” tuntee todellisen tahtisi | ✅ |
| 3.4.6 | Steamin lataukset yhdellä silmäyksellä | ✅ |
| 3.4.7 | Näe, mitä pelejäsi ei voi enää ostaa | ✅ |
| 3.4.8 | Idlaus palaa aina latauksen jälkeen, ja ”Pysäytä kaikki” tavoittaa jokaisen Steamille esitetyn kysymyksen | ✅ |
| 3.4.9 | Näe, mitä DLC:itä peleistäsi puuttuu ja mitä ne maksavat | ✅ |
| 3.5.0 | Näe, muuta ja palauta kaikkien peliesi käynnistysasetukset | ✅ |
| 3.5.1 | Käynnistysasetukset pysyvät ehjinä, salasanat piilossa, eikä yksikään DLC jää pois | ✅ |
| 3.5.2 | Kuinka moni pelaa pelejäsi juuri nyt | ✅ |
| 3.5.3 | Katso Steam Cloudissasi olevat pelitallennukset ja kopioi ne tietokoneellesi | ✅ |
| 3.5.4 | Steam Cloud kopioidaan todella, ja pelaajamäärät tietävät, mikä on tavallista | ✅ |
| 3.5.5 | Omat muistiinpanot, arvosanat ja tilat jokaiselle pelille | ✅ |
| 3.5.6 | Muiden kauppojen pelisi verrattuna Steamiin | ✅ |
| 3.5.7 | Muistiinpanoja ei koskaan korvata, eikä yksikään käynnistinohjelma menetä pelejään | ✅ |
| 3.5.8 | Ohjelmia, jotka käynnistyvät ja sulkeutuvat peliesi mukana | ✅ |
| 3.5.9 | Tarkkaile ja tallenna Workshop-modejasi | ✅ |
| 3.6.0 | Jokainen kieli on oma tiedostonsa | ✅ |
| 3.6.1 | Valitse kirjasimesi: 60 mukana, yli 1 800 lisää pyynnöstä | ✅ |
| 3.6.2 | Kielet pysyvät, irrotetun aseman modit eivät katoa, ohjelmat käynnistyvät luotettavasti | ✅ |
| 3.6.3 | Viisi uutta kieltä: indonesia, vietnam, thai, bengali ja urdu | ✅ |
| 3.6.4 | Selainlaajennus: markkina-arvot Steamin sivuilla | ✅ |
| 3.6.5 | Kielet ja kirjasimet asuvat vain omissa kansioissaan | ✅ |
| 3.6.6 | Kirjasinnoppa: uusi kirjasin muutaman minuutin, tunnin, päivän, viikon tai kuukauden välein | ✅ |
| 3.6.7 | Peli-ilta Steam-kavereidesi kanssa | ✅ |
| 3.6.8 | Äänettömät päivitykset säilyttävät työpöydän pikakuvakkeen, epäonnistunut asennusohjelma kertoo siitä | ✅ |
| 3.6.9 | Kolme murretta: baijeri, alasaksa ja sveitsinsaksa | ✅ |
| 3.7.0 | Peli-ilta tuntee uudet kaverit, selain kysyy rauhallisesti, murretta käyttävät järjestelmät saavat saksan | ✅ |
| 3.7.1 | Koko puhelinsovellus reaaliajassa | ✅ |
| 3.7.2 | Molemmat ajat puhelimessa: nykyisille peleillesi ja kaikkien ilmaispakettien kanssa | ✅ |
| 3.7.3 | Steam-kirjautuminen puhelimella toimii taas, ja ennen sen päättymistä varoitetaan | ✅ |
| 3.7.4 | Uusi etusivu GitHubissa, luettavissa yhdellä silmäyksellä | ✅ |
| 3.7.5 | Steam-taso ja keräilykortit löytävät taas merkkisi | ✅ |
| 3.7.6 | Jokainen luettelo täyttää ikkunan, oli sen koko mikä tahansa | ✅ |
| 3.7.7 | Koko näytön tilasta on näkyvä ulospääsy, eikä toinen käynnistys avaa toista ohjelmaa | ✅ |
| 3.7.8 | Uusi banneri: loputon teräslankasolmu | ✅ |
| 3.7.9 | Etusivun merkit ovat taas järjestyksessä | ✅ |
| 3.8.0 | Banneri liikkuu nyt | ✅ |
| 3.8.1 | Murteet muuttavat etusivulta wikiin | ✅ |
| 3.8.2 | Uusi kieli: espanja (Latinalainen Amerikka) | ✅ |
| 3.8.3 | Yksi hylätty paketti ei enää pysäytä kaikkia muita ilmaispaketteja | ✅ |
| 3.8.4 | Sinä päätät, montako satunnaista pakettia tarkistetaan kieltäytymisen jälkeen | ✅ |
| 3.8.5 | Kaksitoista pikkuasiaa vanhasta ikkunasta on palannut | ✅ |
| 3.8.6 | Uusi kieli: portugali (Portugali) | ✅ |
| 3.8.7 | Uusi kieli: malaiji | ✅ |
| 3.8.8 | Uusi kieli: tšekki | ✅ |
| 3.8.9 | Uusi kieli: unkari | ✅ |
| 3.9.0 | Uusi kieli: romania | ✅ |
| 3.9.1 | Uusi kieli: ruotsi | ✅ |
| 3.9.2 | Uusi kieli: kreikka | ✅ |
| 3.9.3 | Uusi kieli: bulgaria | ✅ |
| 3.9.4 | Ikkuna pysyy ulottuvilla, kun näyttöjä sammutetaan ja käynnistetään | ✅ |
| 3.9.5 | Uusi kieli: tanska | ✅ |
| 3.9.6 | Uusi kieli: suomi | ✅ |
| 3.9.7 | Uusi kieli: norjan bokmål | ✅ |
| 3.9.8 | Osta puuttuvat kortit: tietokone lukee kaikkien sarjojen hinnat | ✅ |
| 3.9.9 | Vain yksi live-aktiviteetti tietokonetta kohti iPhonessa | ✅ |
| 4.0.0 | Elävä solmu yleisnäkymässä ja uusi sovelluskuvake | ✅ |
| 4.0.1 | Osta puuttuvat kortit: viimeistele aloitetut sarjat ja katso, mitä se tekee Steam-tasollesi | ✅ |
| 4.0.2 | Puhelinsovellus kertoo uusista versioista | ✅ |
| 4.0.3 | Puhelimen kääntäminen ei enää hävitä mitään | ✅ |
| 4.0.4 | 404: uutuuksia ei löytynyt | ✅ |
| 4.0.5 | Ohjelma ei enää jäädy | ✅ |
| 4.0.6 | Demot jäävät ulkopuolelle ja saavat oman valintaruudun | ✅ |
| 4.0.7 | Steam Ladder: kytkin tukijoille ja koko rankinglista | ✅ |
| 4.0.8 | Uusi kieli: kroatia | ✅ |
| 4.0.9 | Uusi kieli: slovakki | ✅ |
| 4.1.0 | Uusi kieli: liettua | ✅ |
| 4.1.1 | Uusi kieli: sloveeni | ✅ |
| 4.1.2 | Uusi kieli: latvia | ✅ |
| 4.1.3 | Uusi kieli: viro | ✅ |
| 4.1.4 | Uusi kieli: iiri | ✅ |
