# Kommandolinje og servertilstand ⌨️

Start, stop og følg alt ved at skrive kommandoer, eller lad programmet køre uden vindue, for eksempel på en hjemmeserver. Steam skal køre dér og være logget på. Kun denne computer og din brugerkonto kan bruge det.

Tænk på vinduet som instrumentbrættet i en bil. Kommandolinjen er fjernbetjeningen til nøglen, og servertilstanden er den samme motor uden et instrumentbræt.

> Kun Python-programmet (siden 1.5.5), Windows, macOS og Linux. Det bruger de samme indstillinger og det samme fremskridt som vinduet.

## Hvor er kommandoen?

*Indstillinger → Kommandolinje og servertilstand* viser den præcise linje til din computer. Generelt:

| | Kommando |
|---|---|
| Windows (i programmappen) | `steam-idle.cmd status` |
| Windows PowerShell | `& "C:\…\steam-idle.cmd" status` |
| Linux (.deb, .tar.gz) | `steam-idle status` |
| Linux (.AppImage) | `./SteamIdleAutomation-….AppImage --cli status` |
| macOS | `"/Applications/SteamIdleAutomation.app/Contents/MacOS/SteamIdleAutomation" --cli status` |
| Python (fra kildekoden) | `python -m steam_idle.cli status` |

## Kommandoer

| Kommando | Hvad det gør |
|---|---|
| `steam-idle status` | viser, hvad der kører, hvor langt det er, og hvornår det er færdigt |
| `steam-idle start playtime` | starter Spilletid |
| `steam-idle start achievements --yes` | begynder at låse præstationer op, kun med `--yes` |
| `steam-idle stop` | stopper én funktion eller alt |
| `steam-idle game 220` | starter et enkelt spil eller stopper det, når det kører |
| `steam-idle slots 10` | idler 10 spil på samme tid |
| `steam-idle list` | viser spillene; også `running`, `open`, `done`, `checked` |
| `steam-idle log` | viser de nyeste loglinjer |
| `steam-idle remote on` | slår telefonfjernbetjeningen til, viser adresse, kode og QR-kode |
| `steam-idle relay show` | telefonfjernbetjening på farten: også `setup`, `test`, `on`, `off`, `remove` |
| `steam-idle relay pair` (2.7.2) | QR-kode, der parrer en telefon hvor som helst fra (`--no-qr`: kun linket) |
| `steam-idle notify-test` | testbesked til Discord, Telegram, Home Assistant eller din egen adresse (`discord`, `telegram`, `home`, `web`) |
| `steam-idle phones` | viser de parrede telefoner; også `role`, `rename` og `remove` for en enkelt |
| `steam-idle config list` · `steam-idle config set KEY VALUE` | viser indstillinger eller ændrer en |
| `steam-idle check` | kontrollerer Steam, login og datamappe |
| `steam-idle quit` | afslutter servertilstanden og lukker dens spil rent |

`--json` udskriver svaret til scripts, `--help` forklarer hver kommando.

## Afslutningskoder til scripts

| Kode | Betydning |
|---|---|
| 0 | færdig |
| 1 | afvist, eller der skete en fejl |
| 2 | forkert kommando |
| 3 | hverken vinduet eller servertilstanden kører |
| 4 | Steam er der ikke, eller ingen er logget på |
| 5 | programmet kører allerede |

## Servertilstand: slet intet vindue

Steam skal være åbent og logget på på denne computer. Derefter:

```bash
steam-idle serve playtime
```

Alt andet kommer fra indstillingerne; `steam-idle serve --help` viser valgmulighederne for en enkelt kørsel. Hvis Steam lukker eller logger af, holder serveren pause og fortsætter bagefter af sig selv. *Ctrl+C* eller `steam-idle quit` afslutter den rent.

`steam-idle serve playtime --playlist "Name"` starter en spilleliste ved dens navn. `paid` tager kun betalte spil, `library` hele biblioteket. (2.0.8) `free` tager kun gratis spil, `free-first` og `paid-first` den ene slags efter den anden. `touch` spiller hvert spil i nogle få minutter. (3.0.3)

Start af sig selv på Linux: Gem dette som `~/.config/systemd/user/steam-idle.service`, og kør så `systemctl --user enable --now steam-idle`.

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

1. Hent [compose.yml](https://github.com/Rheinwolf/steam-idle-automation/blob/main/packaging/server/compose.yml), og start den med `docker compose up -d`.
2. `docker compose logs` viser adgangskoden til browservinduet.
3. Åbn `http://localhost:6080/vnc.html`, sig ja til installationen af Steam, og log selv på med »Remember me«. Programmet udfører aldrig disse trin for dig og ser aldrig din adgangskode.
4. Fra nu af virker det af sig selv. Kig med `docker compose exec steam-idle steam-idle status`.
5. Opdatering: `docker compose pull && docker compose up -d`. Steam, login og fremskridt bliver i volumenet.

## Det virker ikke

- **Ikke afprøvet med en rigtig konto:** Start, Steam-vindue, loginside og rent stop er afprøvet i containeren. Login og idling dér er ikke, fordi udviklernes testmaskine ikke har en Steam-konto.
- Uden Steam virker intet: Steam selv skal køre og være logget på, også på en server. Nogle gange vil Steam have et nyt login, så er det tid til trin 3 igen.
- Gratispakker og byttekort kræver vinduet, fordi de bruger et login i browseren.
- Billedet kræver en x86-64-processor. En Raspberry Pi kan ikke køre det.
- Steam bygger sin egen sandkasse, så containeren kræver `seccomp=unconfined` (på Ubuntu 24.04 også `apparmor=unconfined`). Det gør containerens vægge lidt tyndere.

## Sikkerhed

- Kun denne computer og din brugerkonto kan bruge kommandolinjen.
- At låse præstationer op kræver `--yes` hver gang og kan forbydes helt i indstillingerne.
- Åbn aldrig port 6080 til internettet: Den, der kommer ind, sidder foran din Steam-konto. Fra en anden computer bruger du `ssh -L 6080:localhost:6080 user@server`.
- Nøgler og adgangskoder vises aldrig. Indtast en med `steam-idle config set KEY --stdin`, så den ikke ender i kommandohistorikken.
