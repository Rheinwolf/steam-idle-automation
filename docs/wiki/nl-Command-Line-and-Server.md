# Opdrachtregel en servermodus ⌨️

Start, stop en volg alles met tekstopdrachten, of laat het programma zonder venster draaien, bijvoorbeeld op een thuisserver. Steam moet daar draaien en ingelogd zijn. Alleen deze computer en jouw gebruikersaccount kunnen dit gebruiken.

Zie het venster als het dashboard van een auto. De opdrachtregel is de afstandsbediening, en de servermodus is dezelfde motor zonder dashboard.

> Alleen het Python-programma (sinds 1.5.5), Windows, macOS en Linux. Instellingen en voortgang zijn dezelfde als in het venster.

## Waar is de opdracht?

*Instellingen → Opdrachtregel en servermodus* toont de precieze regel voor jouw computer. In het algemeen:

| | Opdracht |
|---|---|
| Windows (in de programmamap) | `steam-idle.cmd status` |
| Windows PowerShell | `& "C:\…\steam-idle.cmd" status` |
| Linux (.deb, .tar.gz) | `steam-idle status` |
| Linux (.AppImage) | `./SteamIdleAutomation-….AppImage --cli status` |
| macOS | `"/Applications/SteamIdleAutomation.app/Contents/MacOS/SteamIdleAutomation" --cli status` |
| Python (vanuit de broncode) | `python -m steam_idle.cli status` |

## Opdrachten

| Opdracht | Wat hij doet |
|---|---|
| `steam-idle status` | toont wat er draait, hoe ver het is en wanneer het klaar is |
| `steam-idle start playtime` | start speeltijd |
| `steam-idle start achievements --yes` | start het ontgrendelen van prestaties, alleen met `--yes` |
| `steam-idle stop` | stopt één functie of alles |
| `steam-idle game 220` | start één spel, of stopt het als het draait |
| `steam-idle slots 10` | 10 spellen tegelijk |
| `steam-idle list` | toont de spellen; ook `running`, `open`, `done`, `checked` |
| `steam-idle log` | toont de laatste logregels |
| `steam-idle remote on` | zet de telefoonbediening aan, toont adres, code en QR-code |
| `steam-idle relay show` | telefoonbediening onderweg: ook `setup`, `test`, `on`, `off`, `remove` |
| `steam-idle relay pair` (2.7.2) | QR-code die een telefoon vanaf elke plek koppelt (`--no-qr`: alleen de link) |
| `steam-idle notify-test` | testbericht naar Discord, Telegram, Home Assistant of je eigen adres (`discord`, `telegram`, `home`, `web`) |
| `steam-idle phones` | toont de gekoppelde telefoons; voor één telefoon ook `role`, `rename` en `remove` |
| `steam-idle config list` · `steam-idle config set KEY VALUE` | toont instellingen of wijzigt er één |
| `steam-idle check` | controleert Steam, aanmelding en gegevensmap |
| `steam-idle quit` | beëindigt de servermodus en sluit zijn spellen netjes |

`--json` geeft het antwoord voor scripts, `--help` legt elke opdracht uit.

## Afsluitcodes voor scripts

| Code | Betekenis |
|---|---|
| 0 | klaar |
| 1 | geweigerd, of er ging iets mis |
| 2 | verkeerde opdracht |
| 3 | noch het venster noch de servermodus draait |
| 4 | Steam is er niet of niemand is aangemeld |
| 5 | het programma draait al |

## Servermodus: helemaal zonder venster

Steam moet op deze computer open en aangemeld zijn. Daarna:

```bash
steam-idle serve playtime
```

De rest komt uit de instellingen; `steam-idle serve --help` toont de opties voor één keer. Sluit Steam of meldt het zich af, dan pauzeert de server en gaat hij daarna vanzelf verder. *Ctrl+C* of `steam-idle quit` stopt hem netjes.

`steam-idle serve playtime --playlist "Name"` start een playlist op naam. `paid` neemt alleen betaalde games, `library` de hele bibliotheek. (2.0.8) `free` neemt alleen gratis games, `free-first` en `paid-first` de ene soort na de andere. `touch` speelt elke game kort. (3.0.3)

Vanzelf starten op Linux: bewaar dit als `~/.config/systemd/user/steam-idle.service` en voer `systemctl --user enable --now steam-idle` uit.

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

1. Download [compose.yml](https://github.com/Rheinwolf/steam-idle-automation/blob/main/packaging/server/compose.yml) en start met `docker compose up -d`.
2. `docker compose logs` toont het wachtwoord van het browservenster.
3. Open `http://localhost:6080/vnc.html`, ga akkoord met de installatie van Steam en meld je zelf aan, met "Onthoud mij". Het programma doet deze stappen nooit voor je en ziet je wachtwoord nooit.
4. Vanaf nu werkt het vanzelf. Kijk met `docker compose exec steam-idle steam-idle status`.
5. Bijwerken: `docker compose pull && docker compose up -d`. Steam, aanmelding en voortgang blijven in het volume.

## Wat niet werkt

- **Niet getest met een echt account:** start, Steam-venster, aanmeldpagina en netjes stoppen zijn in de container getest. Aanmelden en idlen daar niet, omdat de testmachine van de ontwikkelaars geen Steam-account heeft.
- Zonder Steam werkt niets: Steam zelf moet draaien en aangemeld zijn, ook op een server. Soms wil Steam een nieuwe aanmelding; doe dan stap 3 opnieuw.
- Free Packages en ruilkaarten hebben het venster nodig, omdat ze een aanmelding in de browser gebruiken.
- De image heeft een x86-64-processor nodig. Op een Raspberry Pi werkt hij niet.
- Steam bouwt zijn eigen sandbox, daarom heeft de container `seccomp=unconfined` nodig (op Ubuntu 24.04 ook `apparmor=unconfined`). De muren van de container worden daardoor iets dunner.

## Veiligheid

- Alleen deze computer en jouw gebruikersaccount kunnen de opdrachtregel gebruiken.
- Prestaties ontgrendelen vraagt elke keer `--yes` en kan in de instellingen helemaal worden verboden.
- Zet poort 6080 nooit open naar internet: wie binnenkomt, zit voor jouw Steam-account. Gebruik vanaf een andere computer `ssh -L 6080:localhost:6080 user@server`.
- Sleutels en wachtwoorden worden nooit getoond. Voer ze in met `steam-idle config set KEY --stdin`, dan komen ze niet in de opdrachtgeschiedenis.
