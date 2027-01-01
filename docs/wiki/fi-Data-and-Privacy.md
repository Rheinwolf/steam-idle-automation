# Tiedot ja yksityisyys

## Missä tietoni ovat?

Oletuksena kansiossa **`Documents/Steam Idle Automation`** – yhteinen kaikille versioille. Kohdassa *Asetukset → Datakansio* voit vaihtaa: ohjelman viereen (portable), järjestelmän sovellustietokansioon tai mihin tahansa valitsemaasi kansioon. Olemassa olevat tiedostot kopioidaan, mitään ei poisteta.

## Tiedostot

| Tiedosto | Sisältö |
|---|---|
| `config.json` | kaikki asetukset |
| `done.json` / `achievements_done.json` | valmiit pelit (jotta voit pysäyttää ja jatkaa) |
| `claimed_free.json` | lunastetut ja ohitetut ilmaispaketit, aktivointilaskuri |
| `free_cache.json`, `appdetails_cache.json`, `license_kinds_cache.json`, `store_tags_cache.json`, `prices_cache.json` | Steam-kaupan tietojen välimuistit; `free_cache.json` ja `appdetails_cache.json` tallennetaan luettavina, yksi merkintä riviä kohti (0.9.5) |
| `steam_catalog.json` (1.1.9) | kaikki välimuistit omassa kansiossaan (oletus `<data folder>\cache`, muutettavissa asetuksissa); uutta versiossa 1.1.9: `steam_catalog.json` = jokainen Steamin sovellus saavutusmäärineen |
| `steam_cache.db` (1.3.1) | jokainen välimuisti yhdessä SQLite-tiedostossa välimuistikansiossa (luettelo, profiilin tarkistus, ilmaispakettien haku, kauppatiedot, hinnat, tunnisteet, lisenssilajit); yllä olevat JSON-välimuistit siirretään kerran ja poistetaan sitten. *Asetukset → Välimuistin hallinta*: päivitä, poista, vie JSON-muodossa, vain muistissa |
| `store_pictures.db` (2.1.4) | Pelien kuvat (Steam, SteamGridDB) |
| `library_cache`, `family`, `wishlist_cache`, `inventory_cache`, `market_prices`, `trade_stock`, `mod_releases` / `steam_cache.db` (2.1.4) | Peliluettelo, Steam-perhe, Toivelista, Tavaraluettelo, Kauppapaikan hinnat, Vaihtobotin varasto, Uusimmat modiversiot |
| `ping_history` / `steam_cache.db` (2.3.3) | Ping-historia. Kuinka kauan puhelin ja tietokone tarvitsivat vastatakseen toisilleen. Puhelinsovellus näyttää sen. Se on olemassa vain täällä, joten ”Päivitä” ei muuta mitään ja poistaminen on lopullista. |
| `net_history` / `steam_cache.db` (2.8.5) | Internetkatkokset: alku, loppu, kesto ja se, mitä vertailu Steamiin paljasti. Ne ovat olemassa vain täällä, joten poistaminen on lopullista. |
| `store_pictures.db` (1.7.4) | Koko Steam-kaupan kuvat, vain jos otit ne käyttöön |
| `family.json` (1.6.9) | Steam-perhe: jäsenet, jaetut pelit, viimeksi pelattu |
| `changelog_cache` / `steam_cache.db` (2.1.3) | Muutosloki, ladattu GitHubista |
| `steam_packages` / `steam_cache.db` (2.1.9) | Pakettiluettelo: jokainen Steamin paketti: nimi, hinta, sisältö, myös kaupan ulkopuoliset. Päivitys kysyy hinnat ja muutokset eikä poista mitään. |
| `price_history` / `steam_cache.db` (2.3.8) | Hintahistoriat: mitä esineet ovat aiemmin maksaneet ja minkä arvoinen tavaraluettelosi oli. Päivitys merkitsee ne vanhoiksi, ja seuraava katselu kysyy Steamiltä uudelleen; mitään ei katoa. |
| `inventory_log` / `steam_cache.db` (2.4.0) | Tavaraluettelon historia: Kuinka monta kappaletta kutakin esinettä sinulla oli ja milloin, hintoineen. Se on olemassa vain täällä, joten ”Päivitä” ei muuta mitään ja poistaminen on lopullista. |
| `market_catalog` / `steam_cache.db` (2.3.8) | Steam-markkinat: jokainen kauppapaikan esine hintoineen ja tarjouksineen. Päivitys käy kauppapaikan uudelleen läpi eikä poista mitään. |
| `market_history.db` (2.4.4) | Kauppapaikan hintahistoriat: Mitä jokainen Steamin kauppapaikan esine on aiemmin maksanut, omassa tiedostossaan (market_history.db). Päivitys jatkaa puuttuvien lataamista. |
| `card_swaps` / `steam_cache.db` (2.6.5) | Kaverilistasi ja niiden ihmisten keräilykortit, joihin vertasit. |
| `friend_hours` / `steam_cache.db` (3.1.2) | Kaverilistasi ja kaveriesi tunnit peleissään, sellaisina kuin Steam näyttää ne kaikille. Kavereidesi nimet ja tunnit kulkevat silloin tältä tietokoneelta puhelimeen, aina salattua yhteyttä pitkin. Puhelin ei tallenna niistä mitään. (3.2.1) |
| `friend_achievements` / `steam_cache.db` (3.2.6) | Kuinka monta saavutusta kavereillasi on peleissään, sellaisena kuin Steam näyttää ne kaikille. Kavereidesi nimet ja saavutukset kulkevat silloin tältä tietokoneelta puhelimeen, aina salattua yhteyttä pitkin. Steam näyttää molemmat joka tapauksessa kaikille, eikä puhelin tallenna niistä mitään. |
| `ng_groups`, `ng_people` / `config.json` (3.6.7) | Peli-iltaa varten tallentamasi ryhmät: nimi ja ryhmään kuuluvien kavereiden SteamID:t sekä se, kenet valittiin viimeksi. Se, mitä kauppa sanoo pelistä, säilytetään muutaman tunnin. Se pysyy tällä tietokoneella. Kavereidesi nimet ja heidän pelinsä kulkevat silloin tältä tietokoneelta puhelimeen, aina salattua yhteyttä pitkin. Steam näyttää molemmat joka tapauksessa kaikille, eikä puhelin tallenna niistä mitään. |
| `purchases.json` (3.3.0) | Steam-ostoksesi: päivä, nimi, hinta ja tapahtuman numero sekä se, minkä pelin valitsit nimelle. Ei maksutietoja. Se pysyy tällä tietokoneella. |
| `card_watch.json` (3.3.1) | Jokaiselle Steam-tilille: milloin Korttivahti katsoi viimeksi, missä peleissä oli vielä kortteja jäljellä ja mitkä pysäytit käsin. Se pysyy tällä tietokoneella. |
| `wish_prices.json` (3.3.3) | Jokaiselle Steam-tilille: toivehintasi, toivelistasi pelien alimmat hinnat ja mistä tarjouksista sinulle on kerrottu. Se pysyy tällä tietokoneella. |
| `steam_level.json` (3.3.5) | Jokaiselle Steam-tilille: tasosi, XP:si päivä päivältä ja merkkiesi määrä. Se pysyy tällä tietokoneella. |
| `steam_check.json` (3.3.7) | Mitä kullekin Steamille esitetylle kysymykselle tapahtui, kuinka kauan vastaus kesti, milloin se viimeksi onnistui ja mille Steam-tilille. Ei koskaan sitä, mitä vastauksissa lukee. Se pysyy tällä tietokoneella. |
| `shot_guard.json` (3.3.8) | Mitkä kuvakaappaukset kopioitiin, millä nimillä, ja kunkin pelin kansio. Ei kuvia. Se pysyy tällä tietokoneella. |
| `room_guard.json` (3.4.0) | Mitkä levyasemat ilmoitettiin lähes täysiksi ja milloin. Se pysyy tällä tietokoneella. |
| `play_diary.json` (3.4.1) | Mitä pelejä pelasit itse, mistä mihin. Se pysyy tällä tietokoneella; pariksi liitetyt puhelimet voivat katsoa sitä, ellet poista sitä käytöstä. |
| `trophies.json` (3.4.3) | Avaamasi saavutukset nimineen ja harvinaisuuksineen, yksi luettelo Steam-tiliä kohti. Se pysyy tällä tietokoneella; pariksi liitetyt puhelimet voivat katsoa sitä, ellet poista sitä käytöstä. |
| `shame_pile.json` (3.4.4) | Käsin asettamasi tilat ja pinon korkeus kunakin päivänä, Steam-tileittäin. Se pysyy tällä tietokoneella; pariksi liitetyt puhelimet voivat katsoa sitä, ellet poista sitä käytöstä. |
| `gone_games.json` (3.4.7) | Mitä Steamin kauppa viimeksi sanoi kustakin pelistäsi, mistä lähtien peli on ollut poissa, ja viimeisimmät muutokset, Steam-tileittäin. Se pysyy tällä tietokoneella; pariksi liitetyt puhelimet voivat katsoa luetteloa, ellet poista sitä käytöstä. |
| `addons.json` (3.4.9) | Peliesi DLC:t, niiden viimeksi tiedetyt hinnat, mitkä niistä omistat ja mitkä ovat uusia, Steam-tileittäin. Se pysyy tällä tietokoneella; pariksi liitetyt puhelimet voivat katsoa luetteloita, ellet poista sitä käytöstä. |
| `launch_options.json` (3.5.0) | Steamin käynnistysasetukset sellaisina kuin ohjelma ne viimeksi luki, kirjoittamista odottavat muutokset ja viime vuoden muutokset, Steam-tileittäin. Vieressä olevassa kansiossa `launch_backups` ovat Steamin tiedoston kopiot ajalta ennen jokaista kirjoitusta. Kumpikin voi sisältää salasanoja, jos olet pannut niitä käynnistysasetuksiin. Ne pysyvät tällä tietokoneella. |
| `players_now.json` (3.5.2) | Kuinka moni pelasi kutakin peliäsi: viimeisin luku, kunkin päivän paras luku, korkein nähty ja niistä lähetetyt viestit. Steamiltä kysytään vain pelin lukua, ei koskaan tililläsi. |
| `cloud_saves.json` (3.5.3) | Millä peleilläsi on tiedostoja Steam Cloudissa, kuinka monta ja kuinka suuria, ja mitkä niistä kopioitiin milloin. Itse kopiot ovat valitsemassasi kansiossa. Ohjelma kysyy Steamin omalta sivulta verkkokirjautumisellasi, eikä kukaan muu saa tietää siitä. |
| `jotter.json` (3.5.5) | Mitä kirjoitit kustakin pelistä, arvosanasi, onko se kiinnitetty ja milloin muutit sitä viimeksi. Poistetuista muistiinpanoista jää vain aika, jottei vanhempi kopio tuo niitä takaisin. Mitään siitä ei mene Steamiin eikä minnekään muualle. |
| `other_shops.json` (3.5.6) | Muiden kauppojen pelit sellaisina kuin ne viimeksi luettiin: nimi, kauppa, onko asennettu, tuntisi siellä ja mistä osumista sinulle on jo kerrottu. Ei kansioita eikä kirjautumisia. Mitään siitä ei mene Steamiin, kauppoihin eikä minnekään muualle. |
| `companions.json` (3.5.8) | Lisäämäsi ohjelmat: nimi, tiedosto, käynnistysvalinnat, kansio, pelit ja mitä lopussa tapahtuu, sekä käynnistysten ja lopetusten historia. Pysyy tällä tietokoneella; puhelimet saavat vain nimet ja tilat. |
| `mod_watch.json` (3.5.9) | Workshop-modisi: numero, nimi, peli, koko, viimeisin muutos, mistä lähtien jokin on ollut kadoksissa ja mistä on kopio. Pysyy tällä tietokoneella; Steamiltä kysytään vain modien numeroilla. Kopiot ovat valitsemassasi kansiossa. |
| `languages/` (3.6.0) | Myöhemmin hakemasi kielet. Ohjelma lataa ne GitHubista. Voit panna sinne omia kielitiedostojasi, eivätkä päivitykset koske niihin (3.6.5). |
| `downloads.json` (3.4.6) | Mitä pelejä Steam on ladannut, kokoineen, kestoineen ja nopeuksineen, vuoden ajan, ellet valitse toisin. Se pysyy tällä tietokoneella; pariksi liitetyt puhelimet voivat katsoa sitä, ellet poista sitä käytöstä. |
| `friend_status.json` (3.2.9) | Steam-tilasi ajoa edeltävältä ajalta jokaiselle Steam-tilille, jotta se palaa kaatumisenkin jälkeen. Se pysyy tällä tietokoneella. |
| `card_buy` / `steam_cache.db` (3.2.7) | Merkkisi, niiden kortit ja mitä puuttuvat kortit maksavat kauppapaikalla. |
| `game_news` / `steam_cache.db` (3.2.4) | uusimpien peleistäsi kertovien julkaisujen otsikot ja ensimmäiset sanat. Tyhjennettynä se täyttyy itsestään uudelleen; lukumerkinnät ja tähdet säilyvät. |
| `market_watch.json` (2.6.1) | Seurantalista / Hintahälytys |
| `own_games.json` (1.7.2) | omat pelisi viime minuuteilta, jottei seuraava ohjelma luule niitä toiseksi laitteeksi |
| `eta_stats.json` | mitä aika-arvio on oppinut |
| `window_python.json` | missä ikkuna viimeksi oli (näyttö, sijainti, koko, suurennettu / koko näyttö) |
| `first_seen.json` | milloin peli ilmestyi ensimmäisen kerran (Hyvityssuoja) |
| `own_prices.json` | omat hintasi (tuntihintatavoite) |
| `own_times.json` (1.6.4) | omat läpipeluuaikasi |
| `rank_hunter.json` (1.9.5) | mitattu kokonaispeliaika ja Steam Ladderin viimeisin vastaus; sijoituksesi jokaisella katselukerralla (2.9.2) |
| `free_watch.json`, `wishlist_alerts.json` | vahdin ja tarjoushälytyksen muisti |
| `release_calendar.json` (2.8.1) | julkaisukalenterin päivämäärät, mitä on jo ilmoitettu, mykistetyt pelit |
| `news_marks.json` (3.2.4) | Peliesi uutiset: mitkä julkaisut olet lukenut, tähdellä merkityt pelit ja piilotetut pelit |
| `perfect_games.json` (3.2.0) | 100 prosentin pelit saavutusmäärineen ja mitkä niistä menettivät sen |
| `free_live.json` (1.8.4) | tuoreet löydöt ja ilmaispaketit, jotka eivät ole vielä ilmestyneet (Steamin muutosluettelo) |
| `phone_push.json` (1.8.8) | vielä odottavat push-viestit, tämän päivän määrä ja yhteyshälytyksen aika |
| `morning_report.json` (1.9.6) | Tilannekuva kirjastostasi Huomenta-raporttia varten sekä viimeisin raportti |
| `messenger.json`, `messenger_post.json` (2.5.8) | Viestin: tämän tietokoneen avaimet ja keskustelut, salattuina, sekä sinetöidyt kirjeet, jotka vielä odottavat lukijaansa |
| `rgb_restore.json` (2.0.9) | Tietokoneen vanha valaistus, jotta se voi palata; olemassa vain, kun ohjelma ohjaa sitä |
| `steam_login_profile/phone_login.json` (2.0.3) | Steam-kirjautuminen puhelimella: Säilytä tämä kirjautuminen salattuna ja uusi se itsestään |
| `keys_redeemed.json` | lunastetut avaimet, **peitettyinä** |
| `remote_tls_cert.pem`, `remote_tls_key.pem`, `remote_tls.json` | puhelinkaukosäätimen varmenne |
| `steam_idle.log` (+ osat) | lokitiedosto |
| `self_destruct_….log` (2.6.6) | Itsetuhotila: kaatumislokit, yksi ajoa kohti |
| `self_destruct_backup/` (2.6.6) | Itsetuhotila: kopiot asetuksista, luetteloista ja tietokannoista ajalta ennen kolmea viimeistä käynnistystä |
| `accounts/` (1.5.9) | niiden tilien luettelot ja asetukset, jotka eivät ole käytössä, yksi kansio tiliä kohti, salaisuudet salattuina; `steam_backup/` sisältää Steamin asetusten varmuuskopiot. Siirtopaketissa ovat vain käytössä olevan tilin kirjautumistiedot |
| `version_backups/`, `version_back_*.json` (2.2.0) | Paluu vanhempaan versioon: Kopioi asetukset ja luettelot ennen paluuta |
| `screenshots/` (1.6.3) | poistettujen kuvakaappausten varmuuskopiot (`shots_backup_dir` vaihtaa kansion). Workshop-kohteiden nimet kysytään Steamiltä ilman tiliäsi ja tallennetaan välimuistiin |
| `control_….json` (1.5.5) | kuinka komentorivi löytää käynnissä olevan ohjelman (portti ja kertakäyttöinen avain, vain sinun luettavissasi, poistetaan ohjelman päättyessä) |
| `savegames/`, `collections_backup/` | varmuuskopiot, myös automaattiset (3.3.4) |
| `location.json` (käyttäjäkohtainen) | mikä datakansio on käytössä |

## Luettavat, lajitellut tiedostot (1.1.7)

Kaikki JSON-tiedostot tallennetaan luettavina, yksi merkintä riviä kohti, ja niiden merkinnät lajitellaan A:sta Z:aan ja nollasta äärettömään (AppID:t arvon mukaan: 9, 10, 100). Uusi merkintä, esimerkiksi juuri tarkistettu peli, sijoitetaan paikalleen eikä loppuun. Luettelot, joiden järjestyksellä on merkitystä (kokoelmasäännöt, hakutulokset, aikajanat), säilyttävät järjestyksensä. Lokitiedostoa ei muuteta.

## Turvallinen tallennus ja palautus (1.0.2)

- Jokainen tiedosto kirjoitetaan ensin yksilöllisesti nimettyyn väliaikaistiedostoon, tarkistetaan ja vasta sitten vaihdetaan paikalleen. Kaatuminen, sähkökatko tai täysi levy jättää edellisen version koskemattomaksi.
- Ennen jokaista tallennusta viimeisin toimiva versio säilytetään nimellä `<file>.bak`. Jos tiedosto on vaurioitunut käynnistettäessä, ohjelma palauttaa sen automaattisesti `.bak`-tiedostosta, säilyttää vaurioituneen nimellä `<file>.corrupt` ja kertoo siitä sinulle.
- Jos tallennus epäonnistuu (levy täynnä, ei kirjoitusoikeutta), näet selkeän viestin – sitä ei koskaan näytetä tallennettuna.

## Mikä menee minne

- Ohjelma keskustelee **vain** Steamin (kauppa, yhteisö, Web API) ja – jos käytät niitä – palveluiden IsThereAnyDeal/SteamGridDB/SteamCardExchange/IGDB/ProtonDB/Steam Ladder sekä GitHubin (päivitystarkistus) kanssa.
- Jos valitset päivityksille push-ilmoitukset (1.8.5), myös palvelun ntfy.sh kanssa: se näkee IP-osoitteesi ja ohjelman version. Muuta se ei ohjelmalta saa.
- Ei telemetriaa, ei tiliä meillä, ei pilveä.
- Puhelinkaukosäädin: puhelin ↔ tietokone suoraan, salattuna.
- Puhelinkaukosäädin liikkeellä (2.1.6, vain jos otat sen käyttöön): sinetöidyt viestit kulkevat oman Cloudflare-tilisi kautta. Cloudflare näkee internetosoitteet, ajan ja koon, mutta ei sisältöä.
- Internet ja IP-osoitteet (2.8.5): Kysyy Cloudflarelta, mistä osoitteesta tämä tietokone tulee, ja vain silloin, kun joku katsoo yleiskatsausta tietokoneella tai puhelimella. Muuta ei lähetetä.
- Ilmoitukset – suoraan puhelinsovelluksesta (2.3.7): Ilmoitukset ovat valinnaisia. Sovellus kysyy uutisia tietokoneeltasi itse. Vain jos panet Applen push-avaimen omaan Cloudflare-postilaatikkoosi, tämä postilaatikko säilyttää tämän iPhonen push-osoitteen ja Apple toimittaa lyhyen yleisluonteisen viestin; pelien nimiä siinä ei ole. Erillinen ntfy-sovellus on toinen tapa, jolla on omat sääntönsä.
- Viestin (2.5.8): Jokainen viesti sinetöidään lähettävällä laitteella ja avautuu vain vastaanottavilla (HPKE, X25519 ja AES-256, allekirjoitus Ed25519). Sitä ei voi lukea Cloudflare eikä kahden puhelimen välillä edes keskellä oleva tietokone. Tietokone näkee, kuka kirjoittaa kenelle ja milloin sekä suunnilleen kuinka paljon. Cloudflare näkee vain, että jotain kulkee ohi.
- Ohjelman asetukset puhelimessa (2.9.8): **Edelleen vain tietokoneella:** taulukot, kirjautumiset, painikkeet, ulkoasu ja muutama asia, joka voisi lukita sinut ulos. Salasanat ja avaimet eivät koskaan matkusta, puhelin näkee vain, onko sellainen tallennettu. Lisää seuraa askel askeleelta.
- Viestin (2.9.5): Kun kaikilla laitteilla on samat asetukset, mukana olevat laitteet kertovat toisilleen asetuksensa, sinetöityinä kuten jokainen viesti. Kukaan ei ole mukana ilman itse laitteella annettua suostumusta. Mukana oleva voi myös muuttaa muiden asetuksia, esimerkiksi sitä, milloin vanhat viestit poistetaan.
- Uutiset Discordiin, Telegramiin, Home Assistantiin tai omaan osoitteeseesi (2.6.0, vain jos otat sen käyttöön): viesti menee sinne suoraan tietokoneeltasi. Discord ja Telegram voivat lukea sen ja näkevät IP-osoitteesi. Pelien nimet voi jättää pois.
- Ilmaiset pelit Epicissä, GOGissa ja Prime Gamingissa (2.6.4, voidaan poistaa käytöstä): sovellus lukee Epicin, GOGin ja Amazonin julkisia sivuja kirjautumatta ja ilman evästeitä. Kaupat näkevät IP-osoitteesi; Epic ja GOG saavat myös maasi kaksikirjaimisen tunnuksen.
- Steam Replay (2.6.8, voidaan poistaa käytöstä): kun avaat vuosikatsauksen, sovellus pyytää Steamiltä Replaysi Steam-kirjautumisellasi tai Web API -avaimellasi. Pyyntö menee vain Steamille, eikä vastauksesta tallenneta mitään.
- Kirjasimen lataaminen (3.6.1): ohjelma hakee tiedoston Googlelta (fonts.gstatic.com ja fonts.google.com, jos se on siirtynyt) vain, kun painat ”Lataa”. Google näkee silloin IP-osoitteesi ja sen, mistä kirjasimesta on kyse. Ilman tätä napsautusta keneltäkään ei kysytä mitään.

## Salaisuudet

- **Steam-salasana:** ei koskaan tarvita, ei koskaan tallenneta.
- **Kaikki muut salaisuudet** (API-avain, puhelimen pariliitos, tekoälyavain, IsThereAnyDeal-/SteamGridDB-avain, muistettu Steam-kirjautuminen): tiedostossa `config.json`, salattuna AES-256-GCM:llä (`sia1:…`). Pääavain on järjestelmän holvissa (Windows DPAPI, macOS:n avainnippu, Linux Secret Service) tai, jos sellaista ei ole, avaintiedostossa, jota vain sinä voit lukea (`master_key.json`). Loki piilottaa avaimet, evästeet ja koodit automaattisesti.
- **Uusi tietokone tai tili (1.3.6):** *Asetukset → Salaus ja siirto → Luo siirtopaketti*, valitse salasana, kopioi datakansio ja paketti, ja sitten *Tuo siirtopaketti* uudella tietokoneella.
- Älä jaa `config.json`-tiedostoa tai kuvakaappauksia asetuksista.

## Poista kaikki

Poista ohjelman asennus, sitten `Documents/Steam Idle Automation` ja pääavaimen kansio: Windows `%LOCALAPPDATA%\SteamIdleAutomation`, macOS `~/Library/Application Support/SteamIdleAutomation` (sekä avainnipun kohta `SteamIdleAutomation`), Linux `~/.config/SteamIdleAutomation`.

## Kurkistus steam_cache.db-tiedostoon (1.3.1)

`steam_cache.db` on tavallinen SQLite-tiedosto, joten mikä tahansa SQLite-katseluohjelma voi avata sen. Ilmainen [DB Browser for SQLite](https://sqlitebrowser.org) toimii hyvin:

1. Asenna DB Browser for SQLite, valitse *File → Open Database Read Only…* ja sitten `steam_cache.db` välimuistikansiostasi (*Asetukset → Välimuistikansio → Avaa*). Vain luku on turvallista, kun sovellus on käynnissä.
2. Välilehti *Browse Data*, taulu `docs`: `doc` on välimuisti (esimerkiksi `steam_catalog`), `key` merkintä (usein AppID) ja `value` merkintä JSON-muodossa. Hae kirjoittamalla sarakkeen yläpuoliselle suodatinriville, esimerkiksi `steam_catalog` kohtaan `doc` ja `620` kohtaan `key`.
3. Taulu `doc_info` näyttää, milloin kukin välimuisti viimeksi muuttui, ja taulu `meta` muodon version sekä kunkin välimuistin viimeisimmän päivityksen ajan.
4. Välilehti *Execute SQL* vastaa kysymyksiin, esimerkiksi `SELECT key, value FROM docs WHERE doc='prices_cache' LIMIT 50;`.
5. Haluatko mieluummin yhden tavallisen tiedoston? *Asetukset → Välimuistin hallinta → Vie JSON-muodossa* kirjoittaa valitun välimuistin tiedostoon `<cache folder>\export\<cache>.json`. Älä muokkaa tietokantaa sovelluksen ollessa käynnissä.
