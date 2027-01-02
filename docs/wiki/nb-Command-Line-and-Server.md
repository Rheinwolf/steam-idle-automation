# Kommandolinje og servermodus ⌨️

Start, stopp og følg alt ved å skrive kommandoer, eller la programmet kjøre uten vindu, for eksempel på en hjemmeserver. Steam må kjøre der og være logget inn. Bare denne datamaskinen og brukerkontoen din kan bruke det.

Tenk på vinduet som dashbordet i en bil. Kommandolinjen er fjernkontrollnøkkelen, og servermodusen er den samme motoren uten dashbord.

> Bare Python-programmet (siden 1.5.5), Windows, macOS og Linux. Den bruker de samme innstillingene og den samme fremdriften som vinduet.

## Hvor er kommandoen?

*Innstillinger → Kommandolinje og servermodus* viser den nøyaktige linjen for datamaskinen din. Generelt:

| | Kommando |
|---|---|
| Windows (i programmappen) | `steam-idle.cmd status` |
| Windows PowerShell | `& "C:\…\steam-idle.cmd" status` |
| Linux (.deb, .tar.gz) | `steam-idle status` |
| Linux (.AppImage) | `./SteamIdleAutomation-….AppImage --cli status` |
| macOS | `"/Applications/SteamIdleAutomation.app/Contents/MacOS/SteamIdleAutomation" --cli status` |
| Python (fra kildekoden) | `python -m steam_idle.cli status` |

## Kommandoer

| Kommando | Hva det gjør |
|---|---|
| `steam-idle status` | viser hva som kjører, hvor langt det er kommet, og når det blir ferdig |
| `steam-idle start playtime` | starter spilletiden |
| `steam-idle start achievements --yes` | begynner å låse opp prestasjoner, bare med `--yes` |
| `steam-idle stop` | stopper én funksjon eller alt |
| `steam-idle game 220` | starter et enkelt spill, eller stopper det når det kjører |
| `steam-idle slots 10` | idler 10 spill samtidig |
| `steam-idle list` | lister opp spillene; også `running`, `open`, `done`, `checked` |
| `steam-idle log` | viser de siste logglinjene |
| `steam-idle remote on` | slår på telefonfjernkontrollen, viser adresse, kode og QR-kode |
| `steam-idle relay show` | telefonfjernkontroll på farten: også `setup`, `test`, `on`, `off`, `remove` |
| `steam-idle relay pair` (2.7.2) | QR-kode som kobler til en telefon hvor som helst fra (`--no-qr`: bare lenken) |
| `steam-idle notify-test` | testmelding til Discord, Telegram, Home Assistant eller din egen adresse (`discord`, `telegram`, `home`, `web`) |
| `steam-idle phones` | lister opp de sammenkoblede telefonene; også `role`, `rename` og `remove` for en enkelt |
| `steam-idle config list` · `steam-idle config set KEY VALUE` | lister opp innstillinger, eller endrer én |
| `steam-idle check` | kontrollerer Steam, innlogging og datamappe |
| `steam-idle quit` | avslutter servermodusen og lukker spillene pent |

`--json` skriver svaret for skript, `--help` forklarer hver kommando.

## Avslutningskoder for skript

| Kode | Betydning |
|---|---|
| 0 | ferdig |
| 1 | avslått, eller det oppsto en feil |
| 2 | feil kommando |
| 3 | verken vinduet eller servermodusen kjører |
| 4 | Steam er ikke der, eller ingen er logget inn |
| 5 | programmet kjører allerede |

## Servermodus: ikke noe vindu i det hele tatt

Steam må være åpen og logget inn på denne datamaskinen. Deretter:

```bash
steam-idle serve playtime
```

Alt annet kommer fra innstillingene; `steam-idle serve --help` lister opp valgene for en enkelt kjøring. Lukkes Steam eller logges den av, tar serveren pause og fortsetter av seg selv etterpå. *Ctrl+C* eller `steam-idle quit` avslutter den pent.

`steam-idle serve playtime --playlist "Name"` starter en spilleliste med navnet sitt. `paid` tar bare betalte spill, `library` hele biblioteket. (2.0.8) `free` tar bare gratisspill, `free-first` og `paid-first` den ene typen etter den andre. `touch` spiller hvert spill i noen minutter. (3.0.3)

Start av seg selv på Linux: lagre dette som `~/.config/systemd/user/steam-idle.service`, og kjør så `systemctl --user enable --now steam-idle`.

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

1. Last ned [compose.yml](https://github.com/Rheinwolf/steam-idle-automation/blob/main/packaging/server/compose.yml) og start den med `docker compose up -d`.
2. `docker compose logs` viser passordet til nettleservinduet.
3. Åpne `http://localhost:6080/vnc.html`, godta installasjonen av Steam og logg inn selv, med «Husk meg». Programmet gjør aldri disse trinnene for deg og ser aldri passordet ditt.
4. Fra nå av virker det av seg selv. Se etter med `docker compose exec steam-idle steam-idle status`.
5. Oppdatering: `docker compose pull && docker compose up -d`. Steam, innlogging og fremdrift blir i volumet.

## Hva som ikke virker

- **Ikke testet med en ekte konto:** start, Steam-vindu, innloggingsside og ren stopp er testet i containeren. Innlogging og idling der er ikke det, fordi utviklernes testmaskin ikke har noen Steam-konto.
- Uten Steam virker ingenting: selve Steam må kjøre og være logget inn, også på en server. Noen ganger vil Steam ha en ny innlogging, og da må trinn 3 gjøres igjen.
- Gratispakker og samlekort trenger vinduet, fordi de bruker en innlogging i nettleseren.
- Bildet trenger en x86-64-prosessor. En Raspberry Pi kan ikke kjøre det.
- Steam bygger sin egen sandkasse, så containeren trenger `seccomp=unconfined` (på Ubuntu 24.04 også `apparmor=unconfined`). Det gjør veggene i containeren litt tynnere.

## Trygghet

- Bare denne datamaskinen og brukerkontoen din kan bruke kommandolinjen.
- Å låse opp prestasjoner krever `--yes` hver gang og kan forbys helt i innstillingene.
- Åpne aldri port 6080 mot internett: den som kommer inn, sitter foran Steam-kontoen din. Fra en annen datamaskin bruker du `ssh -L 6080:localhost:6080 user@server`.
- Nøkler og passord vises aldri. Skriv inn en med `steam-idle config set KEY --stdin`, så havner den ikke i kommandohistorikken.
