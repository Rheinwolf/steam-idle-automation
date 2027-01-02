# Usein kysyttyä ja vianetsintä

## Kysymykset

**Voinko saada porttikiellon?**
Kyllä, niin voi käydä. [Steamin tilaajasopimuksen](https://store.steampowered.com/subscriber_agreement/) kohta 4 kieltää automatisoidut ohjelmat ja mainitsee väärennetyn peliajan esimerkkinä. Valve voi siis rajoittaa tiliä tai sulkea sen, jopa ilman varoitusta. Yksittäisillä peleillä voi lisäksi olla omia sääntöjään. Käytä ohjelmaa siksi vain **omalla** tililläsi ja **älä koskaan peleissä, joissa on huijauksenesto**: niissä se voi johtaa porttikieltoon. Saavutusten avaaminen on oletuksena pois käytöstä.

**Onko pelin oltava asennettuna?**
Ei. Vain *yksi* asennettu peli on hyödyksi, koska sen `steam_api64.dll` lainataan – eikä sitäkään enää tarvita versiosta 0.7.3 alkaen (Steamin oma `steamclient64.dll`).

**Voinko pelata sillä välin normaalisti?**
Kyllä. Versiosta 0.7.2 alkaen idlaus on tauolla, kun pelaat itse. Steam saattaa näyttää idlattavan pelin kavereille tilassa ”pelaa”. Versiosta 1.5.2 alkaen myös, kun pelaat toisella laitteella, esim. Steam Deckillä.

**Voinko käyttää useita Steam-tilejä?**
Kyllä, versiosta 1.5.9 alkaen: *Asetukset → Steam-tilit* vaihtaa Steamin jo muistamien tilien välillä ilman salasanaa. Vain yksi tili on kirjautuneena kerrallaan, joten vain yksi idlaa kerrallaan.

**Miksi 30 peliä eikä enempää?**
Steam sallii 32 yhtä aikaa tiliä kohti. 30 jättää tilaa sinulle.

**Onko tietokoneen oltava päällä?**
Kyllä, peliaikaa kertyy vain ohjelman ollessa käynnissä. Pysäytä ja jatka milloin vain – edistyminen on tallessa.

**Tietokoneen Flutter-ohjelma on päättynyt**
Sen viimeinen versio on v2.2.8, ja se on edelleen saatavilla [omalla sivullaan](https://github.com/Rheinwolf/steam-idle-automation/releases/tag/v2.2.8). Asennettu ohjelma toimii edelleen mutta ei enää saa päivityksiä. Asetukset ja edistyminen ovat yhteisiä: asenna ohjelma tästä julkaisusta ja jatka. Puhelinsovellukset säilyvät ja tulevat jokaisen julkaisun mukana.

**Mihin ohjelma katosi, kun suljin sen?**
Asetuksella *Ikkunan X-painike: Jatka kellon vieressä* se idlaa edelleen ja on pienenä kuvakkeena ilmaisinalueella tehtäväpalkin oikeassa alakulmassa (ehkä ^-nuolen takana). Napsauta sitä, niin näet yleiskatsauksen; valikosta voit avata ikkunan uudelleen tai valita *Lopeta*. Muuta tätä kohdassa *Asetukset → Lisät*.

**Löysin virheen / tietoturvaongelman.**
Virheet: kirjoita meille, katso [Apu ja yhteystiedot](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/fi/SUPPORT.md). Tietoturvaongelmat: ilmoita niistä yksityisesti, katso [tietoturvakäytäntö](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/fi/SECURITY.md).

**Voinko kysyä edistymisestä Claudelta, ChatGPT:ltä tai muulta tekoälyltä?**
Kyllä: *Asetukset → Tekoälyavustajat (MCP)*, katso [Tekoälyavustajat](fi-AI-Assistants).

**Mitä kieliä ohjelma puhuu?**
Python-ohjelma puhuu 17:ää: englantia, saksaa, ranskaa, espanjaa, italiaa, portugalia (Brasilia), hollantia, puolaa, venäjää, ukrainaa, turkkia, japania, kiinaa (yksinkertaistettu ja perinteinen), koreaa, arabiaa ja hindiä (1.4.0). Asetuksella *Asetukset → Kieli: Auto / Järjestelmä* se seuraa Windowsin näyttökieltä ja käyttää englantia, jos kyseinen kieli puuttuu. Muutos tulee voimaan uudelleenkäynnistyksen jälkeen. **Muuta mielesi milloin vain:** kohdassa ”Asetukset → Kielet → Hallitse kieliä” haet lisää kieliä yhdellä napsautuksella tai poistat ne, joita et tarvitse, ilman uutta asennusohjelmaa ja ilman järjestelmänvalvojaa. Valittu mutta puuttuva kieli haetaan itsestään; sen voi poistaa käytöstä. (3.6.0) **35 kieltä 17:n sijaan:** ohjelma puhuu nyt myös näitä: Bahasa Indonesia, Tiếng Việt, ไทย, বাংলা, اردو. Samoin Androidin ja iPhonen sovellukset ja selainlaajennus, ja jokaisella kielellä on oma README. (3.6.3) **Pudota se sisään, ja se on siellä:** pane kielitiedosto kansioon `languages` tai kirjasin kansioon `fonts`, niin voit valita sen seuraavan käynnistyksen jälkeen. Poista se, ja se on poissa. Mitään muuta ei tarvitse muuttaa. (3.6.5)

## Ongelmat

| Ongelma | Ratkaisu |
|---|---|
| iPhonessa on kaksi live-aktiviteettia, ja toinen on jähmettynyt | Avaa sovellus kerran, niin vanha katoaa. (3.9.9) |
| Osta puuttuvat kortit: hinta ei tiedossa | Tietokone lukee nyt vähitellen kaikkien sopivien sarjojen hinnat, oli puhelin auki tai ei. Se kysyy Steamilta riittävän hitaasti, joten pitkä luettelo kestää muutaman tunnin. Uudelleenkäynnistyksen jälkeen se jatkaa siitä, mihin jäi. (3.9.8) |
| Ikkunaa ei voi siirtää sen jälkeen, kun näyttö on käynnistetty | Se palaa itsestään noin kolmen sekunnin kuluttua. Jos ei palaa: Esc, sitten Windows + vasen nuolinäppäin. (3.9.4) |
| Ikkuna peittää koko näytön | **Poistu koko näytöstä** – Takaisin ikkunaan: tämä painike, F11, Esc, otsikkorivin kaksoisnapsautus tai otsikkorivin vetäminen. (3.7.7) |
| Testi ei näytä Steamissä mitään | Onko Steam käynnissä ja kirjautuneena? Sama Windows-käyttäjä? Katso välilehdeltä 📜 Loki. |
| ”Steamin alustus epäonnistui” (poistumiskoodi 3) | Steam ei ole käynnissä, tai tämä peli torjuu sen (jotkin pelit). Se ohitetaan. |
| ”DLL-ongelma” (poistumiskoodi 2) | Steamin `steamclient64.dll` ei löydy → tarkista Steam-kansio asetuksista, tai vaihda `steam_library` arvoon `game` ja asenna jokin pieni Steam-peli. |
| Vain ~600 peliä kaikkien sijaan | Päivitä versioon 0.5.4 tai uudempaan (Steamin uudet appinfo-osat). Lisää API-avain täyttä tarkkuutta varten. |
| Peliajat näyttävät liian suurilta | Vain näyttövirhe – korjattu versiossa 0.7.9. Steamin oma luku on oikea. |
| Ilmaispaketit: ”raja saavutettu” | Steamin raja (≈30 per 90 min). Ohjelma odottaa itse. |
| Ilmaispaketit: HTTP 403 | Paketti on estetty tililtäsi/alueeltasi; se ohitetaan. Jos *kaikki* epäonnistuvat: kirjaudu uudelleen. |
| Kirjautumisikkuna sulkeutuu heti | Edgen/Chromen päivitys; yritä uudelleen tai käytä toista selainta. |
| Ikkuna jumittuu kohtaan *Etsi päivityksiä* (Python, 1.2.5–1.4.3) | Korjattu versiossa 1.4.4. Asenna 1.4.4 kerran julkaisusivun Windows Setupilla (ei päivitysikkunan kautta). |
| Steam-profiilin tarkistus alkaa kirjastostani yhä uudelleen | Korjattu versiossa 1.4.6: vastaukset pysyvät tuoreina vähintään 7 päivää. *Ulkoasut ja asetukset → Välimuisti ja Steam-luettelo* ③ näyttää molemmat vaiheet. |
| Saavutusmäärä liian suuri ajon aikana (Python, versioon 2.1.7 asti) | Korjattu versiossa 2.1.8. Väärä luku vain näytettiin, mitään ylimääräistä ei avattu. |
| ”Sovellustiedot”-välimuistissa on vain muutama kymmenen merkintää | Normaalia: se täyttyy vain tarvittaessa ilmaispaketteja lunastettaessa, sovelluksista, joista Steam-luettelo ei osaa vastata. |
| Puhelin ei saa yhteyttä | Sama Wi-Fi? Salliiko palomuuri? Onko kaukosäädin päällä? Oikea osoite (ei 127.0.0.1)? Liikkeellä: *Liikkeellä: Cloudflaren kautta (ilman VPN:ää)* / Tailscale. |
| Selain varoittaa varmenteesta | Odotettua (itse tehty varmenne). Jatka kerran. |
| Defender / SmartScreen / virustorjunta varoittaa (”Trojan”, ”Wacatac”) | Väärä hälytys: ohjelmaa ei ole koodiallekirjoitettu, ja se on pakattu PyInstallerilla. Lataa vain viralliselta julkaisusivulta ja vertaa siellä näkyvää SHA-256:ta. Valitse sitten *Salli* Windowsin suojauksessa ja ilmoita siitä osoitteessa [microsoft.com/wdsi/filesubmission](https://www.microsoft.com/en-us/wdsi/filesubmission) (*Incorrectly detected*). |
| macOS: ”app is damaged” | `xattr -cr /Applications/SteamIdleAutomation.app` |

## Lokit

Välilehti 📜 Loki → *Avaa lokitiedosto*. Aseta tasoksi *Kaikki* (`debug_log_level: all`), niin näet jokaisen vaiheen. Salaisuudet piilotetaan automaattisesti, joten voit lähettää lokin otteita mukana, katso [Apu ja yhteystiedot](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/fi/SUPPORT.md).
