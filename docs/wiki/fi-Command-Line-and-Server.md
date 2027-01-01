# Komentorivi ja palvelintila ⌨️

Käynnistä, pysäytä ja seuraa kaikkea kirjoittamalla komentoja tai anna ohjelman olla käynnissä ilman ikkunaa, esimerkiksi kotipalvelimella. Steamin on oltava siellä käynnissä ja kirjautuneena. Vain tämä tietokone ja käyttäjätilisi voivat käyttää sitä.

Ajattele ikkunaa auton kojelautana. Komentorivi on kaukoavain, ja palvelintila on sama moottori ilman kojelautaa.

> Vain Python-ohjelma (versiosta 1.5.5 alkaen), Windows, macOS ja Linux. Se käyttää samoja asetuksia ja samaa edistymistä kuin ikkuna.

## Missä komento on?

*Asetukset → Komentorivi ja palvelintila* näyttää tarkan rivin juuri sinun tietokoneellesi. Yleisesti:

| | Komento |
|---|---|
| Windows (ohjelmakansiossa) | `steam-idle.cmd status` |
| Windows PowerShell | `& "C:\…\steam-idle.cmd" status` |
| Linux (.deb, .tar.gz) | `steam-idle status` |
| Linux (.AppImage) | `./SteamIdleAutomation-….AppImage --cli status` |
| macOS | `"/Applications/SteamIdleAutomation.app/Contents/MacOS/SteamIdleAutomation" --cli status` |
| Python (lähdekoodista) | `python -m steam_idle.cli status` |

## Komennot

| Komento | Mitä se tekee |
|---|---|
| `steam-idle status` | näyttää, mikä on käynnissä, miten pitkällä se on ja milloin se valmistuu |
| `steam-idle start playtime` | käynnistää Peliajan |
| `steam-idle start achievements --yes` | aloittaa saavutusten avaamisen, vain valitsimella `--yes` |
| `steam-idle stop` | pysäyttää yhden toiminnon tai kaiken |
| `steam-idle game 220` | käynnistää yksittäisen pelin tai pysäyttää sen, jos se on käynnissä |
| `steam-idle slots 10` | idlaa 10 peliä yhtä aikaa |
| `steam-idle list` | luettelee pelit; myös `running`, `open`, `done`, `checked` |
| `steam-idle log` | näyttää lokin uusimmat rivit |
| `steam-idle remote on` | ottaa puhelinkaukosäätimen käyttöön, näyttää osoitteen, koodin ja QR-koodin |
| `steam-idle relay show` | puhelinkaukosäädin liikkeellä: myös `setup`, `test`, `on`, `off`, `remove` |
| `steam-idle relay pair` (2.7.2) | QR-koodi, joka liittää puhelimen pariksi mistä tahansa (`--no-qr`: vain linkki) |
| `steam-idle notify-test` | testiviesti Discordiin, Telegramiin, Home Assistantiin tai omaan osoitteeseesi (`discord`, `telegram`, `home`, `web`) |
| `steam-idle phones` | luettelee pariksi liitetyt puhelimet; yksittäiselle myös `role`, `rename` ja `remove` |
| `steam-idle config list` · `steam-idle config set KEY VALUE` | luettelee asetukset tai muuttaa yhden |
| `steam-idle check` | tarkistaa Steamin, kirjautumisen ja datakansion |
| `steam-idle quit` | lopettaa palvelintilan ja sulkee sen pelit siististi |

`--json` tulostaa vastauksen skripteille, `--help` selittää jokaisen komennon.

## Poistumiskoodit skripteille

| Koodi | Merkitys |
|---|---|
| 0 | valmis |
| 1 | torjuttu, tai tapahtui virhe |
| 2 | väärä komento |
| 3 | ei ikkunaa eikä palvelintilaa käynnissä |
| 4 | Steamiä ei ole tai kukaan ei ole kirjautunut |
| 5 | ohjelma on jo käynnissä |

## Palvelintila: ei ikkunaa lainkaan

Steamin on oltava auki ja kirjautuneena tällä tietokoneella. Sitten:

```bash
steam-idle serve playtime
```

Kaikki muu tulee asetuksista; `steam-idle serve --help` luettelee yksittäisen ajon valitsimet. Jos Steam sulkeutuu tai kirjautuu ulos, palvelin jää tauolle ja jatkaa sen jälkeen itse. *Ctrl+C* tai `steam-idle quit` lopettaa sen siististi.

`steam-idle serve playtime --playlist "Name"` käynnistää soittolistan sen nimellä. `paid` ottaa vain maksulliset pelit, `library` koko kirjaston. (2.0.8) `free` ottaa vain ilmaiset pelit, `free-first` ja `paid-first` lajin kerrallaan. `touch` pelaa jokaista peliä muutaman minuutin. (3.0.3)

Automaattinen käynnistys Linuxissa: tallenna tämä tiedostoksi `~/.config/systemd/user/steam-idle.service` ja suorita sitten `systemctl --user enable --now steam-idle`.

```ini
[Unit]
Description=Steam Idle Automation

[Service]
ExecStart=%h/.local/bin/steam-idle serve playtime
Restart=on-failure
TimeoutStopSec=60

[Install]
WantedBy=default.target
```

## Docker 🐳

1. Lataa [compose.yml](https://github.com/Rheinwolf/steam-idle-automation/blob/main/packaging/server/compose.yml) ja käynnistä se komennolla `docker compose up -d`.
2. `docker compose logs` näyttää selainikkunan salasanan.
3. Avaa `http://localhost:6080/vnc.html`, hyväksy Steamin asennus ja kirjaudu itse sisään valinnalla ”Muista minut”. Ohjelma ei koskaan tee näitä vaiheita puolestasi eikä koskaan näe salasanaasi.
4. Tästä eteenpäin se toimii itsestään. Katso tilanne komennolla `docker compose exec steam-idle steam-idle status`.
5. Päivitys: `docker compose pull && docker compose up -d`. Steam, kirjautuminen ja edistyminen säilyvät taltiossa.

## Mikä ei toimi

- **Ei testattu oikealla tilillä:** käynnistys, Steam-ikkuna, kirjautumissivu ja siisti pysäytys on testattu kontissa. Kirjautumista ja idlausta siellä ei, koska kehittäjien testikoneella ei ole Steam-tiliä.
- Ilman Steamiä mikään ei toimi: Steamin itsensä on oltava käynnissä ja kirjautuneena, myös palvelimella. Joskus Steam haluaa uuden kirjautumisen, silloin vaihe 3 on taas edessä.
- Ilmaispaketit ja keräilykortit tarvitsevat ikkunan, koska ne käyttävät selaimessa tehtyä kirjautumista.
- Levykuva tarvitsee x86-64-suorittimen. Raspberry Pi ei voi suorittaa sitä.
- Steam rakentaa oman hiekkalaatikkonsa, joten kontti tarvitsee asetuksen `seccomp=unconfined` (Ubuntu 24.04:ssä myös `apparmor=unconfined`). Se tekee kontin seinistä hieman ohuemmat.

## Turvallisuus

- Vain tämä tietokone ja käyttäjätilisi voivat käyttää komentoriviä.
- Saavutusten avaaminen vaatii joka kerta valitsimen `--yes`, ja sen voi kieltää kokonaan asetuksissa.
- Älä koskaan avaa porttia 6080 internetiin: se, joka pääsee sisään, istuu Steam-tilisi edessä. Toiselta tietokoneelta käytä komentoa `ssh -L 6080:localhost:6080 user@server`.
- Avaimia ja salasanoja ei koskaan näytetä. Syötä ne komennolla `steam-idle config set KEY --stdin`, niin ne eivät päädy komentohistoriaan.
